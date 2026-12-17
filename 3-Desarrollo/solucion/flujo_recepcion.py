"""Flujos que llama la app de captura (D-03, D-27). Guía: 3-Desarrollo/flujos/guia-flujos-captura-y-registro.md › 1.

«Flow - Servicios - Recepcion Captura Legalizacion» (adaptador):
  1. Desencadenador Power Apps (V2) con una entrada de texto `contrato` (JSON v1.3 con comprobantes).
  2. Cuenta que invoca: encabezado x-ms-user-email (o su versión base64 x-ms-user-email-encoded).
  3. Ciudad: por cada ciudad de nut_SRV_CiudadesHabilitadas, permisos efectivos de la cuenta sobre la carpeta
     <Ciudad> de Auxiliares (bit ViewListItems). Una ciudad → esa; varias → vacía (cuenta nacional: Registrar
     la deriva del manifiesto o del conductor); ninguna → «Cuenta no autorizada…». Registrar recibe además la
     lista (ciudadesCuenta) y rechaza una ciudad deducida que no esté en ella (hija 12).
  4. Ejecuta Registrar (flujo secundario) con canal APP_CAPTURA y responde a la app con su resultado.
«Flow - Servicios - Configuracion Captura»: lo llama la app al abrir (autorización, ciudad, opciones y límites).

Solo SharePoint estándar (D-26). Sin control de simultaneidad: Power Automate no lo admite con respuesta síncrona a
Power Apps (InvalidConcurrencyConfiguration). Los duplicados los cubre la comprobación posterior de Registrar (D-08).
"""
from __future__ import annotations

from flujo_registrar import P, compose, definicion, http, ok, respuesta

NO_AUTORIZADA = "Cuenta no autorizada para registrar legalizaciones. Avisa a tu coordinador."
SIN_CUENTA = "No se pudo identificar la cuenta que registra. Avisa a soporte."
ERROR = "No se pudo registrar la legalización. Intenta de nuevo en unos minutos; si persiste, avisa a soporte."
CAMPOS = ["estado", "legalizacionId", "version", "motivos", "avisos", "comprobantes"]
CIUDAD_UNICA = "@{if(equals(length(variables('arr_Ciudades')), 1), first(variables('arr_Ciudades')), '')}"


def correo_y_ciudades() -> dict:
    """Acciones Ciudades (variable) y Correo (cuenta que invoca, desde los encabezados del desencadenador)."""
    encabezados = "triggerOutputs()?['headers']"
    correo = (f"@{{toLower(trim(coalesce({encabezados}?['x-ms-user-email'], "
              f"if(empty({encabezados}?['x-ms-user-email-encoded']), '', "
              f"base64ToString({encabezados}?['x-ms-user-email-encoded'])))))}}")
    return {
        "Ciudades": {"type": "InitializeVariable", "runAfter": {},
                     "inputs": {"variables": [{"name": "arr_Ciudades", "type": "array", "value": []}]}},
        "Correo": compose(correo, ok("Ciudades")),
    }


def cada_ciudad() -> dict:
    """Foreach sobre nut_SRV_CiudadesHabilitadas: anota las ciudades cuya carpeta de Auxiliares lee la cuenta."""
    c = "items('Cada_ciudad')"
    permisos_uri = (f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaAuxiliares')}, "
                    f"''')/RootFolder/Folders/GetByUrl(@f)/ListItemAllFields/getusereffectivepermissions(@u)?@f=''', "
                    f"encodeUriComponent(replace(trim({c}), '''', '''''')), '''&@u=''', "
                    f"encodeUriComponent(concat('i:0#.f|membership|', outputs('Correo'))), '''')}}")
    acciones = {
        "Permisos": http(permisos_uri),
        "Puede_leer": {"type": "If", "runAfter": ok("Permisos"),
                       "expression": {"equals": ["@mod(int(coalesce(body('Permisos')?['Low'], '0')), 2)", 1]},
                       "actions": {"Anotar_ciudad": {"type": "AppendToArrayVariable", "runAfter": {},
                                                     "inputs": {"name": "arr_Ciudades", "value": f"@trim({c})"}}},
                       "else": {"actions": {}}},
    }
    return {"type": "Foreach", "runAfter": {},
            "foreach": f"@split(replace({P('nut_SRV_CiudadesHabilitadas')}, '; ', ';'), ';')",
            "runtimeConfiguration": {"concurrency": {"repetitions": 1}}, "actions": acciones}


def disparador_app(propiedades: dict) -> dict:
    return {"manual": {"type": "Request", "kind": "PowerAppV2", "inputs": {"schema": {
        "type": "object", "required": list(propiedades), "properties": propiedades}}}}


def flujo_recepcion(id_registrar: str) -> dict:
    def responder(estado: str, motivos: str, run_after: dict) -> dict:
        return respuesta({"estado": estado, "legalizacionId": "", "version": "", "motivos": motivos,
                          "avisos": "", "comprobantes": "0"}, run_after)

    hijo = "body('Ejecutar_Registrar')"
    registrar = {
        "Ciudad": compose(CIUDAD_UNICA, {}),
        "Ejecutar_Registrar": {"type": "Workflow", "runAfter": ok("Ciudad"),
                               "inputs": {"host": {"workflowReferenceName": id_registrar},
                                          "body": {"text": "@triggerBody()?['text']", "text_1": "@outputs('Correo')",
                                                   "text_2": "@outputs('Ciudad')", "text_3": "APP_CAPTURA",
                                                   "text_4": "@{join(variables('arr_Ciudades'), ';')}"}}},
        "Responder_resultado": respuesta({k: f"@{{coalesce({hijo}?['{k}'], '')}}" for k in CAMPOS}, ok("Ejecutar_Registrar")),
        "Responder_error": responder("ERROR", ERROR, {"Ejecutar_Registrar": ["Failed", "TimedOut"]}),
    }
    acciones = correo_y_ciudades() | {
        "Hay_cuenta": {"type": "If", "runAfter": ok("Correo"),
                       "expression": {"not": {"equals": ["@outputs('Correo')", ""]}},
                       "actions": {
                           "Cada_ciudad": cada_ciudad(),
                           # Una ciudad sin permiso devuelve error de SharePoint: se ignora y se sigue
                           "Autorizada": {"type": "If", "runAfter": {"Cada_ciudad": ["Succeeded", "Failed"]},
                                          "expression": {"greater": ["@length(variables('arr_Ciudades'))", 0]},
                                          "actions": registrar,
                                          "else": {"actions": {"Responder_no_autorizada": responder("RECHAZADA", NO_AUTORIZADA, {})}}},
                       },
                       "else": {"actions": {"Responder_sin_cuenta": responder("ERROR", SIN_CUENTA, {})}}},
    }
    disparador = disparador_app({"text": {"title": "contrato", "type": "string", "x-ms-dynamically-added": True,
                                          "description": "JSON del contrato v1.3 (con comprobantes)",
                                          "x-ms-content-hint": "TEXT"}})
    return definicion(disparador, acciones)


def flujo_configuracion() -> dict:
    """«Flow - Servicios - Configuracion Captura»: lo llama la app al abrir (CA-01.1, CA-01.10, HU-18).

    La app de lienzo no lee variables de entorno sin Dataverse (premium): este flujo le entrega la autorización
    de la cuenta, su ciudad, los tipos de consignación vigentes (columna de Líneas, que la cuenta no puede leer)
    y los límites. Responde siempre; autorizada = "1" o "0".
    """
    opciones_uri = (f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizacionLineas')}, "
                    "''')/fields/getbyinternalnameortitle(''TipoConsignacion'')?$select=Choices')}")

    def config(autorizada: str, run_after: dict) -> dict:
        si = autorizada == "1"
        return respuesta({
            "autorizada": autorizada,
            "ciudad": CIUDAD_UNICA if si else "",
            "ciudades": "@{join(variables('arr_Ciudades'), ';')}" if si else "",
            "tiposConsignacion": "@{join(coalesce(body('Opciones')?['Choices'], createArray()), ';')}" if si else "",
            "maxComprobantes": f"@{{string({P('nut_SRV_MaxComprobantes')})}}",
            "maxTamanoMB": f"@{{string({P('nut_SRV_MaxTamanoComprobanteMB')})}}",
            "umbralControl": f"@{{string({P('nut_SRV_UmbralControlEfectivoCOP')})}}",
            "versionContrato": f"@{{{P('nut_SRV_VersionContrato')}}}",
        }, run_after)

    acciones = correo_y_ciudades() | {
        "Hay_cuenta": {"type": "If", "runAfter": ok("Correo"),
                       "expression": {"not": {"equals": ["@outputs('Correo')", ""]}},
                       "actions": {
                           "Cada_ciudad": cada_ciudad(),
                           "Autorizada": {"type": "If", "runAfter": {"Cada_ciudad": ["Succeeded", "Failed"]},
                                          "expression": {"greater": ["@length(variables('arr_Ciudades'))", 0]},
                                          "actions": {"Opciones": http(opciones_uri),
                                                      "Responder_configuracion": config("1", {"Opciones": ["Succeeded", "Failed"]})},
                                          "else": {"actions": {"Responder_no_autorizada": config("0", {})}}},
                       },
                       "else": {"actions": {"Responder_sin_cuenta": config("0", {})}}},
    }
    return definicion(disparador_app({}), acciones)
