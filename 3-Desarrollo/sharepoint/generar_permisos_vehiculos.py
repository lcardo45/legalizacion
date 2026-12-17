"""Genera el archivo de pasos de permisos de las cuentas genéricas de vehículo (D-27, HU-15 parcial).

Lo ejecuta «Flow - Servicios - Aprovisionar Listas» (mismo formato que solicitudes-aprovisionamiento.json).
Por cada ciudad habilitada (valor de nut_SRV_CiudadesHabilitadas) que tenga cuentas:
  1. Crea el grupo de SharePoint «Vehículos - <Ciudad>» (solo sus miembros ven la membresía).
  2. Asegura cada cuenta en el sitio (ensureuser) y la agrega al grupo.
  3. Rompe la herencia de la carpeta <Ciudad> de Auxiliares COPIANDO los permisos actuales (no quita accesos)
     y da Lectura al grupo. Una cuenta en una sola ciudad habilitada lee exactamente una carpeta y el
     adaptador (flujo_recepcion.py) deriva esa ciudad (CA-02.9). Una cuenta regional puede estar en los
     grupos de varias ciudades: entonces la ciudad queda vacía y Registrar la deriva (D-27).
  4. Rompe la herencia de las listas Rutas y Manifiestos copiando los permisos actuales y da Lectura al grupo.
No toca Legalizaciones ni Líneas: las cuentas de vehículo no las leen (CA-15.5); solo escribe el flujo común.

Los correos NO van al repositorio: el archivo de cuentas y el de salida viven fuera de él (scratchpad).
  cuentas.json  {"Cali": "cuenta@dominio"}  o  {"Cali": ["cuenta1@dominio", "cuenta2@dominio"]}

Marcadores que reemplaza el flujo:
  @@ID@@  Id del grupo, obtenido con la consulta del campo "idDesde" del mismo paso.

Uso:
  python -I 3-Desarrollo/sharepoint/generar_permisos_vehiculos.py --cuentas <fuera-del-repo>/cuentas.json
         --ciudades "<valor de nut_SRV_CiudadesHabilitadas>" [--salida <fuera-del-repo>/solicitudes-permisos-vehiculos.json]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import quote

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
MODELO = RAIZ / "2-Arquitectura-y-HUs" / "04-analisis-solucion" / "data-model.json"

# Definición de rol integrada «Lectura» de SharePoint (constante de la plataforma, igual en todo inquilino).
ROL_LECTURA = 1073741826
PREFIJO_GRUPO = "Vehículos - "
LISTAS_LECTURA = ("rutas", "manifiestos")  # lectura nacional de catálogos (D-27, control 1)
LISTAS_PROHIBIDAS = ("legalizaciones", "legalizacion-lineas")  # CA-15.5
CORREO = re.compile(r"^[^@\s;,]+@[^@\s;,]+\.[^@\s;,]+$")


def api_lista(titulo: str) -> str:
    return f"_api/web/lists/getbytitle('{quote(titulo, safe='')}')"


def api_grupo(nombre: str) -> str:
    return f"_api/web/sitegroups/getbyname('{quote(nombre, safe='')}')"


def asignar_lectura(objeto: str, grupo: str, paso: str) -> dict:
    return {"paso": paso, "metodo": "POST",
            "uri": f"{objeto}/roleassignments/addroleassignment(principalid=@@ID@@,roledefid={ROL_LECTURA})",
            "idDesde": f"{api_grupo(grupo)}?$select=Id"}


def romper_herencia(objeto: str, paso: str) -> dict:
    # copyRoleAssignments=true: conserva todos los permisos actuales; clearSubscopes=false: no toca subcarpetas.
    return {"paso": paso, "metodo": "POST",
            "uri": f"{objeto}/breakroleinheritance(copyRoleAssignments=true,clearSubscopes=false)"}


def leer_cuentas(ruta: Path) -> dict[str, list[str]]:
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    cuentas: dict[str, list[str]] = {}
    for ciudad, valor in datos.items():
        lista = [valor] if isinstance(valor, str) else list(valor)
        cuentas[ciudad.strip()] = [c.strip().lower() for c in lista if c and c.strip()]
    return cuentas


def validar(cuentas: dict[str, list[str]], habilitadas: list[str], opciones: list[str]) -> tuple[list[str], list[str]]:
    errores, avisos = [], []
    vistos: dict[str, list[str]] = {}
    for ciudad, correos in cuentas.items():
        if ciudad not in opciones:
            errores.append(f"«{ciudad}» no es una opción de Ciudad del modelo ({', '.join(opciones)}).")
        if not correos:
            errores.append(f"«{ciudad}» no tiene cuentas.")
        for c in correos:
            if not CORREO.match(c):
                errores.append(f"Cuenta con formato inválido en «{ciudad}».")
            vistos.setdefault(c, []).append(ciudad)
    for c, suyas in vistos.items():
        activas = [x for x in suyas if x in habilitadas]
        if len(activas) > 1:
            # Cuenta regional: el adaptador ve varias carpetas, deja la ciudad vacía y Registrar la deriva
            # del manifiesto o del conductor (D-27). La validación de ciudad ya no viene de la cuenta.
            avisos.append(f"Una cuenta cubre varias ciudades habilitadas ({', '.join(activas)}): la ciudad se "
                          "derivará del manifiesto o del conductor, no de la cuenta.")
        if ciudad in opciones and ciudad not in habilitadas:
            avisos.append(f"«{ciudad}» no está en nut_SRV_CiudadesHabilitadas: se omite (sus cuentas quedarían "
                          "como «Cuenta no autorizada» hasta habilitarla).")
    for ciudad in habilitadas:
        if ciudad not in cuentas:
            avisos.append(f"«{ciudad}» está habilitada pero no tiene cuenta de vehículo en el archivo.")
    return errores, avisos


def pasos_permisos(cuentas: dict[str, list[str]], habilitadas: list[str], modelo: dict) -> list[dict]:
    por_clave = {l["clave"]: l for l in modelo["listas"]}
    aux = por_clave["auxiliares"]["titulo"]
    ciudades = [c for c in habilitadas if c in cuentas]
    pasos: list[dict] = []

    for ciudad in ciudades:
        grupo = PREFIJO_GRUPO + ciudad
        pasos.append({"paso": f"Grupo {grupo}", "metodo": "POST", "uri": "_api/web/sitegroups",
                      "cuerpo": {"__metadata": {"type": "SP.Group"}, "Title": grupo,
                                 "Description": f"Cuentas genéricas de vehículo de {ciudad} (D-27): solo app de captura.",
                                 "OnlyAllowMembersViewMembership": True, "AllowMembersEditMembership": False,
                                 "AllowRequestToJoinLeave": False}})
        for i, correo in enumerate(cuentas[ciudad], 1):
            login = f"i:0#.f|membership|{correo}"
            pasos.append({"paso": f"{grupo}: asegurar cuenta {i}", "metodo": "POST", "uri": "_api/web/ensureuser",
                          "cuerpo": {"logonName": login}})
            pasos.append({"paso": f"{grupo}: agregar cuenta {i}", "metodo": "POST", "uri": f"{api_grupo(grupo)}/users",
                          "cuerpo": {"__metadata": {"type": "SP.User"}, "LoginName": login}})

    for ciudad in ciudades:
        grupo = PREFIJO_GRUPO + ciudad
        carpeta = f"{api_lista(aux)}/RootFolder/Folders/GetByUrl('{quote(ciudad, safe='')}')/ListItemAllFields"
        pasos.append(romper_herencia(carpeta, f"Auxiliares/{ciudad}: herencia propia (copia permisos)"))
        pasos.append(asignar_lectura(carpeta, grupo, f"Auxiliares/{ciudad}: Lectura a {grupo}"))

    for clave in LISTAS_LECTURA:
        titulo = por_clave[clave]["titulo"]
        pasos.append(romper_herencia(api_lista(titulo), f"{titulo}: herencia propia (copia permisos)"))
        for ciudad in ciudades:
            grupo = PREFIJO_GRUPO + ciudad
            pasos.append(asignar_lectura(api_lista(titulo), grupo, f"{titulo}: Lectura a {grupo}"))

    prohibidas = {por_clave[k]["titulo"] for k in LISTAS_PROHIBIDAS}
    assert not any(any(quote(t, safe="") in p["uri"] for t in prohibidas) for p in pasos), "CA-15.5"
    return pasos


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--cuentas", required=True, type=Path, help="JSON ciudad → correo(s), fuera del repositorio")
    ap.add_argument("--ciudades", required=True, help="valor de nut_SRV_CiudadesHabilitadas (separado por ;)")
    ap.add_argument("--salida", type=Path, help="por omisión, junto al archivo de cuentas")
    a = ap.parse_args()

    salida = (a.salida or a.cuentas.with_name("solicitudes-permisos-vehiculos.json")).resolve()
    for ruta in (a.cuentas.resolve(), salida):
        if ruta.is_relative_to(RAIZ):
            print(f"Rechazado: {ruta.name} lleva correos y no puede quedar dentro del repositorio.", file=sys.stderr)
            return 2

    modelo = json.loads(MODELO.read_text(encoding="utf-8"))
    aux = next(l for l in modelo["listas"] if l["clave"] == "auxiliares")
    opciones = next(c for c in aux["columnas"] if c["interno"] == "Ciudad")["opciones"]
    habilitadas = [c.strip() for c in a.ciudades.split(";") if c.strip()]
    cuentas = leer_cuentas(a.cuentas)

    errores, avisos = validar(cuentas, habilitadas, opciones)
    for t in avisos:
        print("AVISO:", t)
    if errores:
        for t in errores:
            print("ERROR:", t, file=sys.stderr)
        return 1

    pasos = pasos_permisos(cuentas, habilitadas, modelo)
    salida.write_text(json.dumps({
        "generado_desde": f"data-model.json v{modelo['version']} + cuentas fuera del repositorio",
        "nota": "Se puede repetir: el grupo existente se reporta como EXISTE; romper herencia copia los permisos "
                "actuales y no quita accesos. No toca Legalizaciones ni Líneas (CA-15.5).",
        "total": len(pasos), "pasos": pasos}, ensure_ascii=False, indent=1), encoding="utf-8")
    grupos = [PREFIJO_GRUPO + c for c in habilitadas if c in cuentas]
    print(f"{salida}: {len(pasos)} pasos · grupos: {', '.join(grupos) or 'ninguno'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
