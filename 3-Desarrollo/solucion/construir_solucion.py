"""Construye el paquete de la solución (no administrada) para importarlo con pac.

Contenido:
  - Publicador Nutresa (prefijo nut) y la solución «Sol - SRV - Liquidador y Legalización de Caja - Cali».
  - Variables de entorno nut_SRV_* de variables-y-referencias.json. Las «Data source» de ese archivo van
    como texto (Id de lista, D-29) porque las usan los flujos.
  - Variables de origen de datos nut_SRV_Datos* (tipo 100000004) que enlazan la app de captura con su
    sitio y sus listas. Sin valor en la solución: el valor actual se fija en cada entorno.
  - Referencias de conexión nut_SRV_SharePoint y nut_SRV_Outlook (avisos de HU-17).
  - «Flow - Servicios - Aprovisionar Listas»: ejecuta los archivos solicitudes-*.json en un sitio.
  - «Registrar Legalizacion», «Prueba Contrato Legalizacion» y «Recepcion Captura Legalizacion» (adaptador de la app).

Uso:
  python -I 3-Desarrollo/solucion/construir_solucion.py
  pac solution import --path 3-Desarrollo/solucion/empaquetado/SolSRVLiquidadorLegalizacionCaja.zip
"""
from __future__ import annotations

import json
import uuid
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))  # python -I no agrega el directorio del script
import flujo_registrar as fr  # noqa: E402
import flujo_recepcion as frc  # noqa: E402
import flujo_dictamen as fd  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
VARIABLES = RAIZ / "2-Arquitectura-y-HUs" / "04-analisis-solucion" / "variables-y-referencias.json"
SALIDA = AQUI / "empaquetado" / "SolSRVLiquidadorLegalizacionCaja.zip"

NOMBRE_UNICO = "SolSRVLiquidadorLegalizacionCaja"
NOMBRE = "Sol - SRV - Liquidador y Legalización de Caja - Cali"
VERSION = "1.0.0.1"
LCID = "3082"
NS = uuid.UUID("6f1b8f0e-5d0e-4c55-9a51-5e1d2a7f0015")  # Ids estables entre compilaciones

REF_SP = "nut_srv_sharepoint"

# Valores por omisión de DEV. Vacío = se fija en el entorno (valor actual), no en la solución.
VALORES_DEV = {
    "nut_SRV_SitioUrl": "",
    "nut_SRV_CorreoAuditores": "",
    "nut_SRV_CorreoInformacion": "",
    "nut_SRV_GrupoVehiculos": "SRV Legalización Vehículos DEV",
    "nut_SRV_LogoFormatoUrl": "",
    "nut_SRV_UrlApp": "",
    "nut_SRV_CorreoSoporte": "",
    "nut_SRV_GruposPorCiudad": "{}",
}
# Origen de datos de la app de captura (Power Apps no se enlaza a variables de texto). Sitio primero.
DATOS_APP = [
    ("nut_SRV_DatosSitio", "dataset", None, "Sitio de SharePoint de la app de captura."),
    ("nut_SRV_DatosAuxiliares", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Auxiliares para la app de captura."),
    ("nut_SRV_DatosRutas", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Rutas para la app de captura."),
    ("nut_SRV_DatosManifiestos", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Manifiestos para la app de captura."),
    # Hija 15: app de validación (HU-07, HU-08, HU-19; hallazgo H-003)
    ("nut_SRV_DatosLegalizaciones", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Legalizaciones para la app de validación."),
    ("nut_SRV_DatosLegalizacionLineas", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Legalizacion Lineas para la app de validación."),
    ("nut_SRV_DatosCausales", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Causales (motivos de rechazo) para la app de validación."),
    ("nut_SRV_DatosClientes", "table", "nut_SRV_DatosSitio", "Lista LST - Servicios - Clientes (razón social) para la app de validación."),
]
TIPOS = {"Text": 100000000, "Number": 100000001, "Boolean": 100000002, "JSON": 100000003}


def a_texto(v) -> str:
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    return str(v)


def variables() -> list[dict]:
    datos = json.loads(VARIABLES.read_text(encoding="utf-8"))
    # D-29: los Id de lista van como texto (GUID) para los flujos; valor de DEV desde el aprovisionamiento
    ids = {}
    generado = RAIZ / "3-Desarrollo" / "sharepoint" / "listas.generado.json"
    if generado.exists():
        ids = {k: x["id"] for k, x in json.loads(generado.read_text(encoding="utf-8"))["listas"].items()}
    salida = []
    for v in datos["variables_entorno"]:
        if v["tipo"].startswith("Data source"):
            salida.append({"nombre": v["nombre"], "tipo": TIPOS["Text"], "descripcion": v["descripcion"],
                           "valor": ids.get(v["nombre"], "")})
            continue
        if v["tipo"] not in TIPOS:
            continue
        valor = VALORES_DEV.get(v["nombre"], a_texto(v.get("valor_dev", "")))
        salida.append({"nombre": v["nombre"], "tipo": TIPOS[v["tipo"]], "descripcion": v["descripcion"], "valor": valor})
    return salida


def xml_variable(v: dict) -> str:
    desc = escape(v["descripcion"][:1900])
    defecto = f"  <defaultvalue>{escape(v['valor'])}</defaultvalue>\n" if v["valor"] != "" else ""
    return (
        f'<environmentvariabledefinition schemaname="{v["nombre"]}">\n'
        f"{defecto}"
        f'  <description default="{desc}">\n    <label description="{desc}" languagecode="{LCID}" />\n  </description>\n'
        f'  <displayname default="{v["nombre"]}">\n    <label description="{v["nombre"]}" languagecode="{LCID}" />\n  </displayname>\n'
        "  <introducedversion>1.0.0.0</introducedversion>\n  <iscustomizable>1</iscustomizable>\n"
        "  <isrequired>0</isrequired>\n  <secretstore>0</secretstore>\n"
        f"  <type>{v['tipo']}</type>\n</environmentvariabledefinition>\n"
    )


# ---------------------------------------------------------------------------
# Flujo: Aprovisionar Listas
# ---------------------------------------------------------------------------
def http_sp(uri: str, metodo: str, cuerpo: str | None, run_after: dict, encabezados) -> dict:
    p = {"dataset": "@outputs('Sitio')", "parameters/method": metodo, "parameters/uri": uri,
         "parameters/headers": encabezados}
    if cuerpo is not None:
        p["parameters/body"] = cuerpo
    return {
        "type": "OpenApiConnection",
        "runAfter": run_after,
        "inputs": {"host": {"connectionName": "shared_sharepointonline", "operationId": "HttpRequest",
                            "apiId": "/providers/Microsoft.PowerApps/apis/shared_sharepointonline"},
                   "parameters": p, "authentication": "@parameters('$authentication')"},
    }


def flujo_aprovisionar() -> dict:
    lectura = {"Accept": "application/json;odata=nometadata"}
    base = "json('{\"Accept\":\"application/json;odata=nometadata\",\"Content-Type\":\"application/json;odata=verbose\"}')"
    encabezados = f"@union({base}, coalesce(items('Cada_paso')?['encabezados'], json('{{}}')))"
    cuerpo = ("@replace(replace(replace(if(empty(items('Cada_paso')?['cuerpo']), '', string(items('Cada_paso')?['cuerpo'])), "
              "'@@ID_LISTA@@', variables('str_IdLista')), '@@RUTA_SITIO@@', outputs('RutaSitio')), '@@ID@@', variables('str_Id'))")
    texto_resp = "@{take(string(body('Solicitud')), 500)}"
    estado_error = ("@if(or(contains(toLower(string(body('Solicitud'))), 'exist'), "
                    "contains(toLower(string(body('Solicitud'))), 'duplica'), "
                    "contains(toLower(string(body('Solicitud'))), 'ya se usa')), 'EXISTE', 'ERROR')")

    en_bucle = {
        "Necesita_Id_de_lista": {
            "type": "If",
            "expression": {"not": {"equals": ["@coalesce(items('Cada_paso')?['idDe'], '')", ""]}},
            "actions": {
                "Obtener_Id": http_sp("@{concat('_api/web/lists/getbytitle(''', encodeUriComponent(items('Cada_paso')?['idDe']), ''')?$select=Id')}",
                                      "GET", None, {}, lectura),
                "Guardar_Id": {"type": "SetVariable", "runAfter": {"Obtener_Id": ["Succeeded"]},
                               "inputs": {"name": "str_IdLista", "value": "@{body('Obtener_Id')?['Id']}"}},
            },
            "else": {"actions": {}},
            "runAfter": {},
        },
        # idDesde: consulta GET (relativa al sitio) cuya respuesta trae Id; reemplaza @@ID@@ en uri y cuerpo.
        # Sirve para el Id de un grupo del sitio (asignar permisos por grupo, HU-15).
        "Necesita_Id_de_consulta": {
            "type": "If",
            "expression": {"not": {"equals": ["@coalesce(items('Cada_paso')?['idDesde'], '')", ""]}},
            "actions": {
                "Obtener_Id_consulta": http_sp("@{items('Cada_paso')?['idDesde']}", "GET", None, {}, lectura),
                "Guardar_Id_consulta": {"type": "SetVariable", "runAfter": {"Obtener_Id_consulta": ["Succeeded"]},
                                        "inputs": {"name": "str_Id", "value": "@{body('Obtener_Id_consulta')?['Id']}"}},
            },
            "else": {"actions": {"Limpiar_Id_consulta": {"type": "SetVariable", "runAfter": {},
                                                         "inputs": {"name": "str_Id", "value": ""}}}},
            "runAfter": {"Necesita_Id_de_lista": ["Succeeded"]},
        },
        "Anotar_sin_id": {
            "type": "AppendToArrayVariable", "runAfter": {"Necesita_Id_de_consulta": ["Failed", "TimedOut"]},
            "inputs": {"name": "arr_Resultados", "value": {
                "paso": "@items('Cada_paso')?['paso']", "estado": "ERROR",
                "detalle": "@{concat('No se obtuvo el Id de ', items('Cada_paso')?['idDesde'])}"}},
        },
        "Cuerpo": {"type": "Compose", "inputs": cuerpo, "runAfter": {"Necesita_Id_de_consulta": ["Succeeded"]}},
        "Solicitud": http_sp("@{replace(replace(items('Cada_paso')?['uri'], '@@RUTA_SITIO@@', outputs('RutaSitio')), '@@ID@@', variables('str_Id'))}",
                             "@items('Cada_paso')?['metodo']", "@outputs('Cuerpo')", {"Cuerpo": ["Succeeded"]}, encabezados),
        "Anotar_resultado": {
            "type": "AppendToArrayVariable", "runAfter": {"Solicitud": ["Succeeded"]},
            "inputs": {"name": "arr_Resultados", "value": {
                "paso": "@items('Cada_paso')?['paso']",
                "estado": "@if(contains(string(body('Solicitud')), '\"HasException\":true'), 'ERROR', 'OK')",
                "detalle": "@if(contains(string(body('Solicitud')), '\"HasException\":true'), take(string(body('Solicitud')), 500), '')"}},
        },
        "Anotar_error": {
            "type": "AppendToArrayVariable", "runAfter": {"Solicitud": ["Failed", "TimedOut"]},
            "inputs": {"name": "arr_Resultados", "value": {
                "paso": "@items('Cada_paso')?['paso']", "estado": estado_error, "detalle": texto_resp}},
        },
    }

    acciones = {
        "Inicializar_Resultados": {"type": "InitializeVariable", "runAfter": {},
                                   "inputs": {"variables": [{"name": "arr_Resultados", "type": "array", "value": []}]}},
        "Inicializar_IdLista": {"type": "InitializeVariable", "runAfter": {"Inicializar_Resultados": ["Succeeded"]},
                                "inputs": {"variables": [{"name": "str_IdLista", "type": "string", "value": ""}]}},
        "Inicializar_Id": {"type": "InitializeVariable", "runAfter": {"Inicializar_IdLista": ["Succeeded"]},
                           "inputs": {"variables": [{"name": "str_Id", "type": "string", "value": ""}]}},
        "Sitio": {"type": "Compose", "runAfter": {"Inicializar_Id": ["Succeeded"]},
                  "inputs": "@{if(endsWith(trim(triggerBody()?['text']), '/'), substring(trim(triggerBody()?['text']), 0, sub(length(trim(triggerBody()?['text'])), 1)), trim(triggerBody()?['text']))}"},
        "RutaSitio": {"type": "Compose", "runAfter": {"Sitio": ["Succeeded"]}, "inputs": "@{uriPath(outputs('Sitio'))}"},
        "Pasos": {"type": "Compose", "runAfter": {"RutaSitio": ["Succeeded"]},
                  "inputs": "@json(base64ToString(triggerBody()?['file']?['contentBytes']))"},
        "Cada_paso": {"type": "Foreach", "foreach": "@outputs('Pasos')?['pasos']", "runAfter": {"Pasos": ["Succeeded"]},
                      "runtimeConfiguration": {"concurrency": {"repetitions": 1}}, "actions": en_bucle},
        "Errores": {"type": "Query", "runAfter": {"Cada_paso": ["Succeeded", "Failed"]},
                    "inputs": {"from": "@variables('arr_Resultados')", "where": "@equals(item()?['estado'], 'ERROR')"}},
        "Ids_de_listas": http_sp("_api/web/lists?$select=Title,Id&$filter=startswith(Title,'LST - Servicios')",
                                 "GET", None, {"Errores": ["Succeeded"]}, lectura),
        "Resumen": {"type": "Compose", "runAfter": {"Ids_de_listas": ["Succeeded", "Failed"]},
                    "inputs": {
                        "total": "@length(variables('arr_Resultados'))",
                        "errores": "@length(body('Errores'))",
                        "detalleErrores": "@body('Errores')",
                        "listas": "@body('Ids_de_listas')?['value']",
                    }},
    }

    disparador = {"manual": {"type": "Request", "kind": "Button", "inputs": {"schema": {
        "type": "object",
        "properties": {
            "text": {"title": "URL del sitio", "type": "string", "x-ms-dynamically-added": True,
                     "description": "https://<inquilino>.sharepoint.com/sites/<sitio>", "x-ms-content-hint": "TEXT"},
            "file": {"title": "Archivo de pasos", "type": "object", "x-ms-dynamically-added": True,
                     "description": "solicitudes-aprovisionamiento.json, solicitudes-datos-sinteticos.json o solicitudes-permisos-vehiculos.json",
                     "x-ms-content-hint": "FILE",
                     "properties": {"name": {"type": "string"}, "contentBytes": {"type": "string", "format": "byte"}}},
        },
        "required": ["text", "file"]}}}}

    return {
        "properties": {
            "connectionReferences": {"shared_sharepointonline": {
                "runtimeSource": "embedded", "connection": {"connectionReferenceLogicalName": REF_SP},
                "api": {"name": "shared_sharepointonline"}}},
            "definition": {
                "$schema": "https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#",
                "contentVersion": "1.0.0.0",
                "parameters": {"$connections": {"defaultValue": {}, "type": "Object"},
                               "$authentication": {"defaultValue": {}, "type": "SecureObject"}},
                "triggers": disparador,
                "actions": acciones,
            },
            "templateName": None,
        },
        "schemaVersion": "1.0.0.0",
    }


def id_flujo(nombre: str) -> str:
    return str(uuid.uuid5(NS, nombre)).upper()


REGISTRAR = "Flow - Servicios - Registrar Legalizacion"
FLUJOS = [
    ("Flow - Servicios - Aprovisionar Listas", "FlowServicios-AprovisionarListas", flujo_aprovisionar),
    (REGISTRAR, "FlowServicios-RegistrarLegalizacion", fr.flujo_registrar),
    ("Flow - Servicios - Prueba Contrato Legalizacion", "FlowServicios-PruebaContratoLegalizacion",
     lambda: fr.flujo_prueba(id_flujo(REGISTRAR).lower())),
    ("Flow - Servicios - Recepcion Captura Legalizacion", "FlowServicios-RecepcionCapturaLegalizacion",
     lambda: frc.flujo_recepcion(id_flujo(REGISTRAR).lower())),
    ("Flow - Servicios - Configuracion Captura", "FlowServicios-ConfiguracionCaptura", frc.flujo_configuracion),
    # Hija 15: app de validación (HU-07, HU-08, HU-19)
    ("Flow - Servicios - Configuracion Validacion", "FlowServicios-ConfiguracionValidacion", fd.flujo_configuracion_validacion),
    ("Flow - Servicios - Dictaminar Legalizacion", "FlowServicios-DictaminarLegalizacion", fd.flujo_dictaminar),
]


def xml_flujo(nombre: str, wid: str, archivo: str) -> str:
    return f"""    <Workflow WorkflowId="{{{wid}}}" Name={quoteattr(nombre)}>
      <JsonFileName>/Workflows/{archivo}</JsonFileName>
      <Type>1</Type>
      <Subprocess>0</Subprocess>
      <Category>5</Category>
      <Mode>0</Mode>
      <Scope>4</Scope>
      <OnDemand>0</OnDemand>
      <TriggerOnCreate>0</TriggerOnCreate>
      <TriggerOnDelete>0</TriggerOnDelete>
      <AsyncAutodelete>0</AsyncAutodelete>
      <SyncWorkflowLogOnFailure>0</SyncWorkflowLogOnFailure>
      <StateCode>1</StateCode>
      <StatusCode>2</StatusCode>
      <RunAs>1</RunAs>
      <IsTransacted>1</IsTransacted>
      <IntroducedVersion>1.0.0.0</IntroducedVersion>
      <IsCustomizable>1</IsCustomizable>
      <BusinessProcessType>0</BusinessProcessType>
      <IsCustomProcessingStepAllowedForOtherPublishers>1</IsCustomProcessingStepAllowedForOtherPublishers>
      <PrimaryEntity>none</PrimaryEntity>
      <LocalizedNames>
        <LocalizedName languagecode="{LCID}" description={quoteattr(nombre)} />
      </LocalizedNames>
    </Workflow>
"""


def xml_variable_datos(nombre: str, clave: str, padre: str | None, descripcion: str) -> str:
    desc = escape(descripcion)
    padre_xml = f"  <parentdefinitionid>\n    <schemaname>{padre}</schemaname>\n  </parentdefinitionid>\n" if padre else ""
    return (
        f'<environmentvariabledefinition schemaname="{nombre}">\n'
        "  <apiid>/providers/microsoft.powerapps/apis/shared_sharepointonline</apiid>\n"
        f'  <description default="{desc}">\n    <label description="{desc}" languagecode="{LCID}" />\n  </description>\n'
        f'  <displayname default="{nombre}">\n    <label description="{nombre}" languagecode="{LCID}" />\n  </displayname>\n'
        "  <introducedversion>1.0.0.1</introducedversion>\n  <iscustomizable>1</iscustomizable>\n"
        f"  <isrequired>0</isrequired>\n  <parameterkey>{clave}</parameterkey>\n{padre_xml}"
        "  <secretstore>0</secretstore>\n  <type>100000004</type>\n</environmentvariabledefinition>\n"
    )


def construir() -> Path:
    vars_ = variables()
    flujos = []
    for nombre, base, fabrica in FLUJOS:
        wid = id_flujo(nombre)
        flujos.append((nombre, wid, f"{base}-{wid}.json", fabrica()))

    raices = "".join(f'      <RootComponent type="29" id="{{{wid.lower()}}}" behavior="0" />\n' for _, wid, _, _ in flujos)
    raices += "".join(f'      <RootComponent type="380" schemaName="{v["nombre"]}" behavior="0" />\n' for v in vars_)
    raices += "".join(f'      <RootComponent type="380" schemaName="{d[0]}" behavior="0" />\n' for d in DATOS_APP)

    solucion = f"""<?xml version="1.0" encoding="utf-8"?>
<ImportExportXml version="9.2.0.0" SolutionPackageVersion="9.2" languagecode="{LCID}" generatedBy="CrmLive" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <SolutionManifest>
    <UniqueName>{NOMBRE_UNICO}</UniqueName>
    <LocalizedNames>
      <LocalizedName description={quoteattr(NOMBRE)} languagecode="{LCID}" />
    </LocalizedNames>
    <Descriptions>
      <Description description="SD-2026-0015 · Liquidador y Legalización de Caja (alcance nacional). Solo componentes estándar (D-26)." languagecode="{LCID}" />
    </Descriptions>
    <Version>{VERSION}</Version>
    <Managed>0</Managed>
    <Publisher>
      <UniqueName>Nutresa</UniqueName>
      <LocalizedNames>
        <LocalizedName description="Nutresa" languagecode="{LCID}" />
      </LocalizedNames>
      <Descriptions>
        <Description description="Nutresa" languagecode="{LCID}" />
      </Descriptions>
      <EMailAddress xsi:nil="true"></EMailAddress>
      <SupportingWebsiteUrl xsi:nil="true"></SupportingWebsiteUrl>
      <CustomizationPrefix>nut</CustomizationPrefix>
      <CustomizationOptionValuePrefix>37258</CustomizationOptionValuePrefix>
      <Addresses />
    </Publisher>
    <RootComponents>
{raices}    </RootComponents>
    <MissingDependencies />
  </SolutionManifest>
</ImportExportXml>
"""

    personalizaciones = f"""<?xml version="1.0" encoding="utf-8"?>
<ImportExportXml xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <Entities />
  <Roles />
  <Workflows>
{''.join(xml_flujo(n, w, a) for n, w, a, _ in flujos)}  </Workflows>
  <FieldSecurityProfiles />
  <Templates />
  <EntityMaps />
  <EntityRelationships />
  <OrganizationSettings />
  <optionsets />
  <CustomControls />
  <EntityDataProviders />
  <connectionreferences>
    <connectionreference connectionreferencelogicalname="{REF_SP}">
      <connectionreferencedisplayname>nut_SRV_SharePoint</connectionreferencedisplayname>
      <connectorid>/providers/Microsoft.PowerApps/apis/shared_sharepointonline</connectorid>
      <iscustomizable>1</iscustomizable>
      <promptingbehavior>0</promptingbehavior>
      <statecode>0</statecode>
      <statuscode>1</statuscode>
    </connectionreference>
    <connectionreference connectionreferencelogicalname="nut_srv_outlook">
      <connectionreferencedisplayname>nut_SRV_Outlook</connectionreferencedisplayname>
      <connectorid>/providers/Microsoft.PowerApps/apis/shared_office365</connectorid>
      <iscustomizable>1</iscustomizable>
      <promptingbehavior>0</promptingbehavior>
      <statecode>0</statecode>
      <statuscode>1</statuscode>
    </connectionreference>
  </connectionreferences>
  <Languages>
    <Language>{LCID}</Language>
  </Languages>
</ImportExportXml>
"""
    tipos = ('<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
             '<Default Extension="xml" ContentType="application/octet-stream" />'
             '<Default Extension="json" ContentType="application/octet-stream" /></Types>')

    SALIDA.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SALIDA, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", tipos)
        z.writestr("solution.xml", solucion)
        z.writestr("customizations.xml", personalizaciones)
        for _, _, archivo, definicion in flujos:
            z.writestr(f"Workflows/{archivo}", json.dumps(definicion, ensure_ascii=False))
        for v in vars_:
            # Sin declaración <?xml?>: el importador inserta el nodo raíz tal cual (0x80040216 si la lleva)
            z.writestr(f"environmentvariabledefinitions/{v['nombre']}/environmentvariabledefinition.xml", xml_variable(v))
        for d in DATOS_APP:
            z.writestr(f"environmentvariabledefinitions/{d[0]}/environmentvariabledefinition.xml", xml_variable_datos(*d))
    # Copia legible del flujo para revisión en el repositorio
    for nombre, _, archivo, definicion in flujos:
        (RAIZ / "3-Desarrollo" / "flujos" / f"{archivo.rsplit('-', 5)[0]}.definicion.json").write_text(
            json.dumps(definicion, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{SALIDA} · {len(flujos)} flujo(s) · {len(vars_) + len(DATOS_APP)} variables")
    return SALIDA


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--sitio", default="", help="URL del sitio de DEV para nut_SRV_SitioUrl (no se guarda en el repo)")
    ap.add_argument("--correo-auditores", default="", help="Destinatario de prueba de nut_SRV_CorreoAuditores en DEV (no se guarda en el repo)")
    ap.add_argument("--correo-soporte", default="", help="Destinatario de prueba de nut_SRV_CorreoSoporte en DEV (no se guarda en el repo)")
    args = ap.parse_args()
    sitio = args.sitio.rstrip("/")
    if sitio:
        VALORES_DEV["nut_SRV_SitioUrl"] = sitio
    if args.correo_auditores:
        VALORES_DEV["nut_SRV_CorreoAuditores"] = args.correo_auditores
    if args.correo_soporte:
        VALORES_DEV["nut_SRV_CorreoSoporte"] = args.correo_soporte
    construir()
