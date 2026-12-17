"""Genera los archivos de pasos que ejecuta «Flow - Servicios - Aprovisionar Listas».

Sin PnP ni ClientId (D-26): el flujo usa «Enviar una solicitud HTTP a SharePoint» (conector estándar)
con los permisos de quien lo ejecuta. Este script traduce data-model.json a solicitudes REST.

Salidas (en esta carpeta):
  solicitudes-aprovisionamiento.json  listas, columnas, vistas y carpetas por ciudad. Se puede repetir:
                                      lo que ya existe falla con «ya existe» y el flujo sigue.
  solicitudes-datos-sinteticos.json   datos sintéticos de prueba. Ejecutar UNA sola vez.

Marcadores que reemplaza el flujo:
  @@RUTA_SITIO@@  ruta relativa del sitio (/sites/<sitio>)
  @@ID_LISTA@@    Id de la lista indicada en "idDe" (para las columnas de búsqueda)

Uso:  python -I 3-Desarrollo/sharepoint/generar_solicitudes.py
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape, quoteattr

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
MODELO = RAIZ / "2-Arquitectura-y-HUs" / "04-analisis-solucion" / "data-model.json"

# En DEV la columna TipoConsignacion aún no tiene opciones reales (POR_CONFIRMAR en el modelo).
OPCIONES_DEV = {"TipoConsignacion": ["BANCOLOMBIA", "DAVIVIENDA", "BANCO DE BOGOTA", "NEQUI", "POR_CONFIRMAR"]}

MERGE = {"X-HTTP-Method": "MERGE", "IF-MATCH": "*"}


def url_lista(l: dict) -> str:
    return re.sub(r"[^A-Za-z0-9]", "", l["titulo"].replace("LST - Servicios - ", ""))


def api_lista(l: dict) -> str:
    return f"_api/web/lists/getbytitle('{quote(l['titulo'], safe='')}')"


def tipo_entidad(l: dict) -> str:
    return f"SP.Data.{url_lista(l)}ListItem"


def xml_campo(c: dict, por_clave: dict) -> tuple[str, str | None]:
    """SchemaXml de la columna y, si es búsqueda, el título de la lista destino."""
    a = {
        "Type": c["tipo"],
        "DisplayName": c["titulo"],
        "Name": c["interno"],
        "StaticName": c["interno"],
    }
    if c.get("requerida"):
        a["Required"] = "TRUE"
    if c.get("indexada") or c.get("unica"):
        a["Indexed"] = "TRUE"
    if c.get("unica"):
        a["EnforceUniqueValues"] = "TRUE"
    hijos, id_de = "", None
    t = c["tipo"]
    if t == "Currency":
        a["LCID"] = "9226"  # es-CO
        a["Decimals"] = "0"
    elif t == "Note":
        a.update(NumLines="6", RichText="FALSE", RichTextMode="Compatible")
    elif t == "DateTime":
        a["Format"] = "DateTime"
    elif t == "User":
        a.update(List="UserInfo", ShowField="ImnName", UserSelectionMode="PeopleOnly", UserSelectionScope="0")
    elif t == "Lookup":
        destino = por_clave[c["lista"]]
        id_de = destino["titulo"]
        a.update(List="{@@ID_LISTA@@}", ShowField=c.get("campo", "Title"))
    elif t == "Choice":
        a["Format"] = "Dropdown"
        opciones = OPCIONES_DEV.get(c["interno"], c.get("opciones") or [])
        hijos += "<CHOICES>" + "".join(f"<CHOICE>{escape(o)}</CHOICE>" for o in opciones) + "</CHOICES>"
    if c.get("defecto") is not None and t != "Lookup":
        hijos = f"<Default>{escape(str(c['defecto']))}</Default>" + hijos
    attrs = " ".join(f"{k}={quoteattr(v)}" for k, v in a.items())
    return (f"<Field {attrs}>{hijos}</Field>" if hijos else f"<Field {attrs} />"), id_de


def carpeta(l: dict, nombre: str, paso: str) -> dict:
    return {
        "paso": paso,
        "metodo": "POST",
        "uri": f"{api_lista(l)}/AddValidateUpdateItemUsingPath",
        "cuerpo": {
            "listItemCreateInfo": {
                "__metadata": {"type": "SP.ListItemCreationInformationUsingPath"},
                "FolderPath": {"__metadata": {"type": "SP.ResourcePath"}, "DecodedUrl": f"@@RUTA_SITIO@@/Lists/{url_lista(l)}"},
                "UnderlyingObjectType": 1,
                "LeafName": {"__metadata": {"type": "SP.ResourcePath"}, "DecodedUrl": nombre},
            },
            "formValues": [{"__metadata": {"type": "SP.ListItemFormUpdateValue"}, "FieldName": "Title", "FieldValue": nombre}],
            "bNewDocumentUpdate": False,
        },
    }


def aprovisionamiento(modelo: dict) -> list[dict]:
    listas = modelo["listas"]  # sitio propio: también las reutilizadas (Rutas, Clientes, Causales)
    por_clave = {l["clave"]: l for l in listas}
    pasos: list[dict] = []

    # Fase 1: listas (todas primero, para resolver las búsquedas)
    for l in listas:
        n = url_lista(l)
        pasos.append({
            "paso": f"Lista {l['titulo']}",
            "metodo": "POST",
            "uri": "_api/web/lists/add",
            "cuerpo": {"parameters": {
                "__metadata": {"type": "SP.ListCreationInformation"},
                "Title": l["titulo"], "Url": f"Lists/{n}", "TemplateType": 100,
                "Description": l["descripcion"][:250],
            }},
        })
        pasos.append({
            "paso": f"Configurar {n} (versiones y carpetas)",
            "metodo": "POST", "encabezados": MERGE, "uri": api_lista(l),
            "cuerpo": {"__metadata": {"type": "SP.List"}, "EnableVersioning": True, "EnableFolderCreation": True},
        })
        pasos.append({
            "paso": f"{n}: Title -> {l['titulo_columna_title']}",
            "metodo": "POST", "encabezados": MERGE,
            "uri": f"{api_lista(l)}/fields/getbyinternalnameortitle('Title')",
            "cuerpo": {"__metadata": {"type": "SP.Field"}, "Title": l["titulo_columna_title"]},
        })

    # Fase 2: columnas, ajustes, vistas y carpetas
    for l in listas:
        n = url_lista(l)
        for c in l["columnas"]:
            schema, id_de = xml_campo(c, por_clave)
            p = {
                "paso": f"{n}.{c['interno']} ({c['tipo']})",
                "metodo": "POST",
                "uri": f"{api_lista(l)}/fields/CreateFieldAsXml",
                # 8 = usar Name como nombre interno; 16 = agregar a la vista por omisión
                "cuerpo": {"parameters": {"__metadata": {"type": "SP.XmlSchemaFieldCreationInformation"},
                                          "SchemaXml": schema, "Options": 24}},
            }
            if id_de:
                p["idDe"] = id_de
            pasos.append(p)
            if c.get("formato"):
                ruta = AQUI / "formatos" / c["formato"]
                if ruta.exists():
                    pasos.append({
                        "paso": f"{n}.{c['interno']}: formato {c['formato']}",
                        "metodo": "POST", "encabezados": MERGE,
                        "uri": f"{api_lista(l)}/fields/getbyinternalnameortitle('{c['interno']}')",
                        "cuerpo": {"__metadata": {"type": "SP.Field"}, "CustomFormatter": ruta.read_text(encoding="utf-8")},
                    })

        if l["clave"] == "auxiliares":  # D-13, CA-12.5
            pasos.append({
                "paso": "Auxiliares.Documento: solo dígitos",
                "metodo": "POST", "encabezados": MERGE,
                "uri": f"{api_lista(l)}/fields/getbyinternalnameortitle('Documento')",
                "cuerpo": {"__metadata": {"type": "SP.Field"},
                           "ValidationFormula": '=AND(LEN([Documento])>=5,ISNUMBER(VALUE([Documento])),ISERROR(FIND(".",[Documento])),ISERROR(FIND(",",[Documento])),ISERROR(FIND("-",[Documento])),ISERROR(FIND("+",[Documento])),ISERROR(FIND(" ",[Documento])))',
                           "ValidationMessage": "El documento debe tener solo dígitos (sin puntos, comas ni espacios)."},
            })

        for v in l.get("vistas", []):
            campos = ["LinkTitle" if f == "Title" else f for f in v["campos"]]
            pasos.append({
                "paso": f"{n}: vista {v['nombre']}",
                "metodo": "POST",
                "uri": f"{api_lista(l)}/views/add",
                "cuerpo": {"parameters": {
                    "__metadata": {"type": "SP.ViewCreationInformation"},
                    "Title": v["nombre"],
                    "ViewFields": {"__metadata": {"type": "Collection(Edm.String)"}, "results": campos},
                    "Query": v["caml"], "RowLimit": 100, "Paged": True, "PersonalView": False,
                    "SetAsDefaultView": bool(v.get("predeterminada")), "ViewTypeKind": 1,
                }},
            })

        ciudad = next((c for c in l["columnas"] if c["interno"] == "Ciudad" and c.get("requerida")), None)
        if ciudad:  # D-22: una carpeta por ciudad
            for nombre in ciudad["opciones"]:
                pasos.append(carpeta(l, nombre, f"{n}: carpeta {nombre}"))
    return pasos


def valor_form(v: str) -> dict:
    return {"__metadata": {"type": "SP.ListItemFormUpdateValue"}, "FieldName": v[0], "FieldValue": v[1]}


def datos_sinteticos(modelo: dict) -> list[dict]:
    por_clave = {l["clave"]: l for l in modelo["listas"]}
    pasos: list[dict] = []

    def item(clave: str, campos: dict, paso: str) -> None:
        l = por_clave[clave]
        pasos.append({"paso": paso, "metodo": "POST", "uri": f"{api_lista(l)}/items",
                      "cuerpo": {"__metadata": {"type": tipo_entidad(l)}, **campos}})

    # Catálogos reutilizados (solo existen en el sitio propio)
    item("rutas", {"Title": "RUTA PRUEBA CALI 01", "CodigoOperacion": "OPE-CALI", "Activa": True, "Ciudad": "Cali"}, "Ruta 1")
    item("rutas", {"Title": "RUTA PRUEBA CALI 02", "CodigoOperacion": "OPE-CALI", "Activa": True, "Ciudad": "Cali"}, "Ruta 2")
    item("rutas", {"Title": "RUTA PRUEBA BOGOTA 01", "CodigoOperacion": "OPE-BOG", "Activa": True, "Ciudad": "Bogotá"}, "Ruta 3")
    for i in range(1, 9):
        item("clientes", {"Title": f"Cliente Sintético {i:02d} SAS", "CodigoCliente": f"C{i:04d}", "Ciudad": "Cali", "Activo": True}, f"Cliente C{i:04d}")
    for causal in ("Faltante sin soporte", "Comprobante ilegible", "Valor no coincide con el manifiesto"):
        item("causales", {"Title": causal, "TipoCausal": "Legalización", "Activa": True}, f"Causal {causal}")

    # Manifiestos precargados (D-25)
    with open(AQUI / "datos-sinteticos" / "manifiestos.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            campos = {k: r[k] for k in ("Title", "Placa", "Entregador", "Ciudad", "Figura")}
            campos["FechaCarga"] = r["FechaCarga"] + "-05:00"
            for k in ("ValorContado", "ValorCredito", "ValorRecogidas", "ValorCobros", "ValorCobrosNoProgramados"):
                campos[k] = float(r[k])
            campos["Legalizado"] = r["Legalizado"] == "1"
            item("manifiestos", campos, f"Manifiesto {r['Title']}")

    # Auxiliares en la carpeta de su ciudad (D-22)
    aux = por_clave["auxiliares"]
    with open(AQUI / "datos-sinteticos" / "auxiliares.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            pasos.append({
                "paso": f"Auxiliar {r['Documento']} ({r['Ciudad']})",
                "metodo": "POST",
                "uri": f"{api_lista(aux)}/AddValidateUpdateItemUsingPath",
                "cuerpo": {
                    "listItemCreateInfo": {
                        "__metadata": {"type": "SP.ListItemCreationInformationUsingPath"},
                        "FolderPath": {"__metadata": {"type": "SP.ResourcePath"},
                                       "DecodedUrl": f"@@RUTA_SITIO@@/Lists/{url_lista(aux)}/{r['Ciudad']}"},
                        "UnderlyingObjectType": 0,
                    },
                    "formValues": [valor_form((k, r[k])) for k in
                                   ("Title", "Documento", "TipoDocumento", "Cargo", "Ciudad", "Operacion", "Empleador", "Activo")],
                    "bNewDocumentUpdate": False,
                },
            })
    return pasos


def escribir(nombre: str, pasos: list[dict], modelo: dict, nota: str) -> None:
    salida = {"generado_desde": f"data-model.json v{modelo['version']}", "nota": nota, "total": len(pasos), "pasos": pasos}
    (AQUI / nombre).write_text(json.dumps(salida, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{nombre}: {len(pasos)} pasos")


def main() -> None:
    modelo = json.loads(MODELO.read_text(encoding="utf-8"))
    escribir("solicitudes-aprovisionamiento.json", aprovisionamiento(modelo), modelo,
             "Se puede ejecutar varias veces: lo que ya existe se reporta como EXISTE.")
    escribir("solicitudes-datos-sinteticos.json", datos_sinteticos(modelo), modelo,
             "Ejecutar UNA sola vez, después del aprovisionamiento. Solo datos sintéticos.")


if __name__ == "__main__":
    main()
