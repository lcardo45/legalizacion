"""Flujos de la app de validación (HU-07, HU-08, HU-19; D-08, D-21, D-22, D-23). Hija 15, 2026-12-15.

«Flow - Servicios - Configuracion Validacion» (lo llama la app al abrir):
  Identifica la cuenta (encabezado x-ms-user-email) y responde si es auditora y de qué ciudades:
  - nacional: miembro del grupo de SharePoint cuyo nombre está en nut_SRV_GrupoAuditores → todas las ciudades
    de nut_SRV_CiudadesHabilitadas;
  - de ciudad: miembro del grupo «Auditores - <Ciudad>» de cada ciudad habilitada (mismo patrón que
    «Vehículos - <Ciudad>», D-32). El grupo de auditores es distinto de la lista Auxiliares (R-02).

«Flow - Servicios - Dictaminar Legalizacion» (lo llama la app al confirmar el dictamen):
  1. Relee la cabecera (odata=verbose para tener el ETag) y comprueba, en este orden:
     acceso (auditor de la ciudad de la legalización o nacional; CA-08.6, CA-08.9), propia cédula (CA-08.7),
     concurrencia (Estado PENDIENTE y Vigente Sí al releer; CA-08.5, RG-08.1) y datos
     (casilla, motivo de catálogo activo de tipo Legalización con comentario, comprobantes; CA-08.2, 08.3, 08.10,
     19.3, 19.5).
  2. Escribe el dictamen con MERGE e IF-MATCH = ETag leído (control optimista real, D-08 opción 2): si otro
     auditor escribió entre la lectura y la escritura, SharePoint responde 412 y el flujo responde CONFLICTO.
  3. Guarda estado y observación de cada comprobante y un evento VALIDACION_COMPROBANTE por cada uno (CA-19.4).
  4. Evento APROBACION o RECHAZO (RG-08.3); un intento denegado deja DICTAMEN_DENEGADO.
  5. CA-06.7: si el motivo es «Envío no válido o suplantación» y hay una versión PENDIENTE marcada «Posible
     duplicado» del mismo manifiesto, esa versión pasa a Vigente Sí, la rechazada a Vigente No y queda el evento
     CAMBIO_VIGENCIA (el manifiesto queda libre para el envío legítimo).
  Responde {estado: OK | DENEGADO | CONFLICTO | INVALIDO | ERROR, mensaje}.

Solo el conector estándar de SharePoint (D-26). Los auditores solo leen las listas: escribe la conexión del flujo
(RG-19.1). Nombres de grupos y listas por variables nut_SRV_*; ningún correo ni Id literal.
"""
from __future__ import annotations

from flujo_recepcion import correo_y_ciudades, disparador_app
from flujo_registrar import E, P, compose, crear_en_carpeta, definicion, esc, http, ok, respuesta

PREFIJO_AUDITORES = "Auditores - "  # convención de nombre de los grupos por ciudad (como «Vehículos - »)
SUPLANTACION = "Envío no válido o suplantación"  # motivo del catálogo que libera el manifiesto (RG-08.4)

MSG_SIN_CONFIRMAR = "Confirme la identidad del conductor y los soportes físicos para autorizar."
MSG_SIN_MOTIVO = "Para rechazar seleccione un motivo e indique un comentario."
MSG_CONFLICTO = "Esta legalización ya fue dictaminada o fue reemplazada por otra versión. Actualice la bandeja."
MSG_DENEGADO = "No tiene permiso para dictaminar legalizaciones de esta ciudad."
MSG_PROPIA = "No puede dictaminar legalizaciones de su propia cédula."
MSG_COMPROBANTES = "Valide todos los comprobantes de pago antes de autorizar."
MSG_OBS_COMPROBANTE = "Indique la observación de cada comprobante no válido."
MSG_MOTIVO_INVALIDO = "El motivo seleccionado no está activo en el catálogo de legalización."
MSG_DECISION = "La decisión debe ser Autorizar o Rechazar."
MSG_ERROR = "No se pudo guardar el dictamen. Intente de nuevo en unos minutos; si persiste, avise a soporte."

VARS_EXTRA = {"nut_SRV_GrupoAuditores": "String", "nut_SRV_ListaCausales": "String"}

VERBOSE = {"Accept": "application/json;odata=verbose"}
MERGE_JSON = {"Accept": "application/json;odata=nometadata", "Content-Type": "application/json;odata=nometadata",
              "X-HTTP-Method": "MERGE"}


def lista(var: str) -> str:
    return f"'_api/web/lists(guid''', {P(var)}"


def miembro_uri(grupo_expr: str) -> str:
    """200 si la cuenta (Correo) es miembro del grupo de SharePoint; 404 si no o si el grupo no existe."""
    return (f"@{{concat('_api/web/sitegroups/getbyname(@g)/users/getByLoginName(@u)?@g=''', "
            f"encodeUriComponent(replace({grupo_expr}, '''', '''''')), '''&@u=''', "
            f"encodeUriComponent(concat('i:0#.f|membership|', outputs('Correo'))), '''')}}")


def es_miembro(accion: str) -> str:
    return f"equals(actions('{accion}')?['status'], 'Succeeded')"


# ---------------------------------------------------------------------------
# Configuracion Validacion
# ---------------------------------------------------------------------------
def flujo_configuracion_validacion() -> dict:
    c = "items('Cada_ciudad')"
    cada = {"type": "Foreach", "runAfter": {"Grupo_nacional": ["Succeeded", "Failed"]},
            "foreach": f"@split(replace({P('nut_SRV_CiudadesHabilitadas')}, '; ', ';'), ';')",
            "runtimeConfiguration": {"concurrency": {"repetitions": 1}},
            "actions": {
                "Grupo_ciudad": http(miembro_uri(f"concat('{PREFIJO_AUDITORES}', trim({c}))")),
                "Es_auditor_ciudad": {"type": "If", "runAfter": {"Grupo_ciudad": ["Succeeded", "Failed"]},
                                      "expression": {"or": [{"equals": [f"@{es_miembro('Grupo_ciudad')}", True]},
                                                            {"equals": [f"@{es_miembro('Grupo_nacional')}", True]}]},
                                      "actions": {"Anotar_ciudad": {"type": "AppendToArrayVariable", "runAfter": {},
                                                                    "inputs": {"name": "arr_Ciudades", "value": f"@trim({c})"}}},
                                      "else": {"actions": {}}}}}

    def config(autorizada: bool, run_after: dict) -> dict:
        return respuesta({
            "autorizada": "1" if autorizada else "0",
            "nacional": f"@{{if({es_miembro('Grupo_nacional')}, '1', '0')}}" if autorizada else "0",
            "ciudades": "@{join(variables('arr_Ciudades'), ';')}" if autorizada else "",
            "usuario": "@{outputs('Correo')}",
            "tolerancia": f"@{{string({P('nut_SRV_ToleranciaCOP')})}}",
            "motivoSuplantacion": SUPLANTACION,
        }, run_after)

    acciones = correo_y_ciudades() | {
        "Hay_cuenta": {"type": "If", "runAfter": ok("Correo"),
                       "expression": {"not": {"equals": ["@outputs('Correo')", ""]}},
                       "actions": {
                           "Grupo_nacional": http(miembro_uri(P("nut_SRV_GrupoAuditores"))),
                           "Cada_ciudad": cada,
                           "Autorizada": {"type": "If", "runAfter": {"Cada_ciudad": ["Succeeded", "Failed"]},
                                          "expression": {"greater": ["@length(variables('arr_Ciudades'))", 0]},
                                          "actions": {"Responder_configuracion": config(True, {})},
                                          "else": {"actions": {"Responder_no_autorizada": config(False, {})}}},
                       },
                       "else": {"actions": {"Responder_sin_cuenta": config(False, {})}}},
    }
    return definicion(disparador_app({}), acciones, extra=VARS_EXTRA)


# ---------------------------------------------------------------------------
# Dictaminar Legalizacion
# ---------------------------------------------------------------------------
ID = "int(triggerBody()?['text'])"
DECISION = "toUpper(trim(coalesce(triggerBody()?['text_1'], '')))"
MOTIVO_ID = "trim(coalesce(triggerBody()?['text_2'], ''))"
COMENTARIO = "trim(coalesce(triggerBody()?['text_3'], ''))"
CONFIRMA = "equals(trim(coalesce(triggerBody()?['text_4'], '')), '1')"
CAB = "body('Leer_cabecera')?['d']"
CIUDAD = f"coalesce({CAB}?['Ciudad'], '')"
CORREO = "outputs('Correo')"


def disparador_dictamen() -> dict:
    def t(titulo, desc):
        return {"title": titulo, "type": "string", "x-ms-dynamically-added": True, "description": desc,
                "x-ms-content-hint": "TEXT"}
    return disparador_app({
        "text": t("legalizacionId", "Id de la cabecera en Legalizaciones"),
        "text_1": t("decision", "APROBADO o RECHAZADO"),
        "text_2": t("motivoId", "Id del motivo en Causales (vacío al autorizar)"),
        "text_3": t("comentario", "Comentario del auditor"),
        "text_4": t("confirmacion", "1 si marcó la casilla de identidad y soportes"),
        "text_5": t("comprobantes", "JSON [{id, estado, observacion}] de las líneas con comprobante"),
    })


def evento(accion_expr: str, sufijo: str, estado_nuevo: str, observacion: str, run_after: dict,
           legalizacion: str = "string(triggerBody()?['text'])", version: str | None = None) -> dict:
    ahora = f"convertFromUtc(utcNow(), {P('nut_SRV_ZonaHoraria')}, concat(outputs('Formato_fecha'), ' HH:mm'))"
    campos = [("Title", accion_expr), ("IdOrigen", f"concat('DICT-', workflow()?['run']?['name'], '-{sufijo}')"),
              ("Legalizacion", legalizacion), ("Manifiesto", f"coalesce({CAB}?['Manifiesto'], '')"),
              ("Ciudad", CIUDAD), ("TipoLinea", "'EVENTO'"), ("Componente", "'AUDITORIA'"), ("AfectaBalance", "'NO'"),
              ("Accion", accion_expr), ("FechaEvento", ahora), ("Actor", CORREO),
              ("VersionEvento", version or f"string(coalesce({CAB}?['Version'], ''))"),
              ("CedulaEnvio", f"coalesce({CAB}?['CedulaAuxiliar'], '')"),
              ("EstadoAnterior", f"coalesce({CAB}?['Estado'], '')"), ("EstadoNuevo", estado_nuevo),
              ("Observacion", observacion)]
    return crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", CIUDAD, campos, run_after)


def flujo_dictaminar() -> dict:
    lineas_uri = (f"@{{concat({lista('nut_SRV_ListaLegalizacionLineas')}, ''')/items?$select=Id,EstadoComprobante,"
                  f"ObservacionComprobante,TipoLinea,NumeroFila,Valor&$top=500&$filter=', encodeUriComponent(concat("
                  f"'LegalizacionId eq ', string({ID}), ' and ComprobanteAdjunto eq 1')))}}")
    cab_uri = (f"@{{concat({lista('nut_SRV_ListaLegalizaciones')}, ''')/items(', string({ID}), "
               "')?$select=Id,Title,Estado,Vigente,Ciudad,CedulaAuxiliar,Manifiesto,Version,FueraTolerancia,Modified')}")
    propia_uri = (f"@{{concat({lista('nut_SRV_ListaAuxiliares')}, ''')/items?$select=Id,UsuarioAuditorVinculado/Name"
                  f"&$expand=UsuarioAuditorVinculado&$filter=', encodeUriComponent(concat('Documento eq ''', "
                  f"{esc(CAB + "?['CedulaAuxiliar']")}, '''')))}}")
    motivo_uri = (f"@{{concat({lista('nut_SRV_ListaCausales')}, ''')/items(', {MOTIVO_ID}, "
                  "')?$select=Id,Title,TipoCausal,Activa')}")

    entrada = "coalesce(body('Comprobantes_entrada'), createArray())"
    lineas = "coalesce(body('Lineas_comprobante')?['value'], createArray())"
    sin_validar = "body('Sin_validar')"
    no_validos_sin_obs = "body('No_validos_sin_observacion')"
    motivo = "body('Leer_motivo')"
    motivo_ok = (f"and({es_miembro('Leer_motivo')}, equals({motivo}?['TipoCausal'], 'Legalización'), "
                 f"equals({motivo}?['Activa'], true))")

    lectura = {
        "Leer_cabecera": http(cab_uri, encabezados=VERBOSE, run_after=ok("Correo")),
        "Leer_configuracion_regional": http("_api/web/RegionalSettings?$select=DateFormat", run_after=ok("Correo")),
        "Formato_fecha": compose("@{if(equals(body('Leer_configuracion_regional')?['DateFormat'], 1), 'd/M/yyyy', "
                                 "if(equals(body('Leer_configuracion_regional')?['DateFormat'], 2), 'yyyy/M/d', 'M/d/yyyy'))}",
                                 ok("Leer_configuracion_regional")),
        "Leer_carpeta_lineas": http(f"@{{concat({lista('nut_SRV_ListaLegalizacionLineas')}, ''')/RootFolder?$select=ServerRelativeUrl')}}",
                                    run_after=ok("Correo")),
        "Grupo_ciudad": http(miembro_uri(f"concat('{PREFIJO_AUDITORES}', {CIUDAD})"), run_after=ok("Leer_cabecera")),
        "Grupo_nacional": http(miembro_uri(P("nut_SRV_GrupoAuditores")), run_after=ok("Correo")),
        "Auxiliar_vinculado": http(propia_uri, run_after=ok("Leer_cabecera")),
        "Propia_cedula": {"type": "Query", "runAfter": ok("Auxiliar_vinculado"),
                          "inputs": {"from": "@coalesce(body('Auxiliar_vinculado')?['value'], createArray())",
                                     "where": f"@endswith(toLower(string(coalesce(item()?['UsuarioAuditorVinculado']?['Name'], ''))), concat('|', {CORREO}))"}},
        "Leer_motivo": http(motivo_uri, run_after=ok("Correo")),
        "Lineas_comprobante": http(lineas_uri, run_after=ok("Correo")),
        "Comprobantes_entrada": {"type": "ParseJson", "runAfter": ok("Correo"),
                                 "inputs": {"content": "@json(if(empty(trim(coalesce(triggerBody()?['text_5'], ''))), '[]', triggerBody()?['text_5']))",
                                            "schema": {"type": "array", "items": {"type": "object"}}}},
        # Ids que el auditor revisó (VALIDO o NO_VALIDO) en esta pantalla, como '|id|'
        "Revisados": {"type": "Select", "runAfter": ok("Comprobantes_entrada"),
                      "inputs": {"from": f"@{entrada}",
                                 "select": "@if(contains(createArray('VALIDO', 'NO_VALIDO'), toUpper(string(coalesce(item()?['estado'], '')))), concat('|', string(item()?['id']), '|'), '')"}},
        "Sin_validar": {"type": "Query", "runAfter": {"Revisados": ["Succeeded"], "Lineas_comprobante": ["Succeeded"]},
                        "inputs": {"from": f"@{lineas}",
                                   "where": ("@and(not(contains(join(body('Revisados'), ''), concat('|', string(item()?['Id']), '|'))), "
                                             "not(contains(createArray('VALIDO', 'NO_VALIDO'), coalesce(item()?['EstadoComprobante'], ''))))")}},
        "No_validos_sin_observacion": {"type": "Query", "runAfter": ok("Comprobantes_entrada"),
                                       "inputs": {"from": f"@{entrada}",
                                                  "where": "@and(equals(toUpper(string(coalesce(item()?['estado'], ''))), 'NO_VALIDO'), empty(trim(string(coalesce(item()?['observacion'], '')))))"}},
        # Solo se escriben comprobantes que pertenecen a esta legalización
        "Ids_de_lineas": {"type": "Select", "runAfter": ok("Lineas_comprobante"),
                          "inputs": {"from": f"@{lineas}", "select": "@concat('|', string(item()?['Id']), '|')"}},
        "Comprobantes_a_guardar": {"type": "Query", "runAfter": {"Ids_de_lineas": ["Succeeded"], "Revisados": ["Succeeded"]},
                                   "inputs": {"from": f"@{entrada}",
                                              "where": ("@and(contains(join(body('Ids_de_lineas'), ''), concat('|', string(item()?['id']), '|')), "
                                                        "contains(createArray('VALIDO', 'NO_VALIDO'), toUpper(string(coalesce(item()?['estado'], '')))))")}},
    }
    todo_leido = {k: ["Succeeded"] for k in ("Formato_fecha", "Leer_carpeta_lineas", "Propia_cedula", "Sin_validar",
                                             "No_validos_sin_observacion", "Comprobantes_a_guardar")}
    todo_leido |= {"Grupo_ciudad": ["Succeeded", "Failed"], "Grupo_nacional": ["Succeeded", "Failed"],
                   "Leer_motivo": ["Succeeded", "Failed", "Skipped"]}

    denegado = ("@{concat(" + ", ".join([
        E(f"not(or({es_miembro('Grupo_ciudad')}, {es_miembro('Grupo_nacional')}))", MSG_DENEGADO),
        E("greater(length(body('Propia_cedula')), 0)", MSG_PROPIA),
    ]) + ")}")
    conflicto = f"@not(and(equals({CAB}?['Estado'], 'PENDIENTE'), equals({CAB}?['Vigente'], true)))"
    aprobar = f"equals({DECISION}, 'APROBADO')"
    rechazar = f"equals({DECISION}, 'RECHAZADO')"
    errores = ("@{concat(" + ", ".join([
        E(f"not(or({aprobar}, {rechazar}))", MSG_DECISION),
        E(f"and({aprobar}, not({CONFIRMA}))", MSG_SIN_CONFIRMAR),
        E(f"and({rechazar}, or(empty({MOTIVO_ID}), empty({COMENTARIO})))", MSG_SIN_MOTIVO),
        E(f"and(not(empty({MOTIVO_ID})), not({motivo_ok}))", MSG_MOTIVO_INVALIDO),
        E(f"and({aprobar}, greater(length({sin_validar}), 0))", MSG_COMPROBANTES),
        E(f"greater(length({no_validos_sin_obs}), 0)", MSG_OBS_COMPROBANTE),
    ]) + ")}")

    def responder(estado: str, mensaje: str, run_after: dict) -> dict:
        return respuesta({"estado": estado, "mensaje": mensaje}, run_after)

    def mensajes(accion: str) -> str:
        return f"@{{replace(substring(outputs('{accion}'), 0, sub(length(outputs('{accion}')), 1)), '|', ' ')}}"

    estado_nuevo = f"if({aprobar}, 'APROBADO', 'RECHAZADO')"
    obs_dictamen = (f"concat(if(empty({MOTIVO_ID}), '', concat('Motivo: ', coalesce({motivo}?['Title'], ''), '. ')), "
                    f"{COMENTARIO})")
    es_suplantacion = f"and({rechazar}, equals(coalesce({motivo}?['Title'], ''), '{SUPLANTACION}'))"

    versiones_uri = (f"@{{concat({lista('nut_SRV_ListaLegalizaciones')}, ''')/items?$select=Id,Version&$orderby=Version desc&$top=1&$filter=', "
                     f"encodeUriComponent(concat('Manifiesto eq ''', {esc(CAB + "?['Manifiesto']")}, "
                     f"''' and Estado eq ''PENDIENTE'' and Vigente eq 0 and PosibleDuplicado eq 1 and Version gt ', "
                     f"string(coalesce({CAB}?['Version'], 0)))))}}")
    item_uri = lambda var, id_expr: f"@{{concat({lista(var)}, ''')/items(', string({id_expr}), ')')}}"  # noqa: E731
    marcada = "first(coalesce(body('Version_marcada')?['value'], createArray()))"

    c = "items('Cada_comprobante')"
    escribir = {
        "Usuario_auditor": http("_api/web/ensureuser", "POST",
                                {"logonName": f"@{{concat('i:0#.f|membership|', {CORREO})}}"},
                                {"Accept": "application/json;odata=nometadata", "Content-Type": "application/json;odata=nometadata"}),
        # D-08 opción 2: IF-MATCH con el ETag leído; si cambió, SharePoint responde 412
        "Guardar_dictamen": http(item_uri("nut_SRV_ListaLegalizaciones", ID), "POST", {
            "Estado": f"@{{{estado_nuevo}}}",
            "AuditorId": "@body('Usuario_auditor')?['Id']",
            "FechaValidacion": "@{utcNow()}",
            "ComentarioAuditor": f"@{{{COMENTARIO}}}",
            "ConfirmacionIdentidad": f"@{CONFIRMA}",
            "MotivoRechazoId": f"@if(empty({MOTIVO_ID}), null, int({MOTIVO_ID}))",
        }, MERGE_JSON | {"IF-MATCH": f"@{{{CAB}?['__metadata']?['etag']}}"}, ok("Usuario_auditor")),
        "Cada_comprobante": {"type": "Foreach", "runAfter": ok("Guardar_dictamen"),
                             "foreach": "@body('Comprobantes_a_guardar')",
                             "runtimeConfiguration": {"concurrency": {"repetitions": 1}},
                             "actions": {
                                 "Guardar_comprobante": http(item_uri("nut_SRV_ListaLegalizacionLineas", f"int({c}?['id'])"), "POST", {
                                     "EstadoComprobante": f"@{{toUpper(string({c}?['estado']))}}",
                                     "ObservacionComprobante": f"@{{trim(string(coalesce({c}?['observacion'], '')))}}",
                                 }, MERGE_JSON | {"IF-MATCH": "*"}),
                                 "Evento_comprobante": evento("'VALIDACION_COMPROBANTE'", f"C', string({c}?['id']), '",
                                                              f"toUpper(string({c}?['estado']))",
                                                              f"concat('Línea ', string({c}?['id']), '. ', trim(string(coalesce({c}?['observacion'], ''))))",
                                                              ok("Guardar_comprobante")),
                             }},
        "Evento_dictamen": evento(f"if({aprobar}, 'APROBACION', 'RECHAZO')", "D", estado_nuevo, obs_dictamen,
                                  ok("Cada_comprobante")),
        # CA-06.7: rechazo por suplantación → la versión marcada «Posible duplicado» queda vigente
        "Suplantacion": {"type": "If", "runAfter": ok("Evento_dictamen"),
                         "expression": {"equals": [f"@{es_suplantacion}", True]},
                         "actions": {
                             "Version_marcada": http(versiones_uri),
                             "Hay_marcada": {"type": "If", "runAfter": ok("Version_marcada"),
                                             "expression": {"greater": ["@length(coalesce(body('Version_marcada')?['value'], createArray()))", 0]},
                                             "actions": {
                                                 "Quitar_vigencia_rechazada": http(item_uri("nut_SRV_ListaLegalizaciones", ID), "POST",
                                                                                   {"Vigente": False}, MERGE_JSON | {"IF-MATCH": "*"}),
                                                 "Dar_vigencia_marcada": http(item_uri("nut_SRV_ListaLegalizaciones", f"{marcada}?['Id']"), "POST",
                                                                              {"Vigente": True}, MERGE_JSON | {"IF-MATCH": "*"},
                                                                              ok("Quitar_vigencia_rechazada")),
                                                 "Evento_vigencia": evento("'CAMBIO_VIGENCIA'", "V", "'PENDIENTE'",
                                                                           f"concat('Rechazo por suplantación: la versión ', string({marcada}?['Version']), ' queda vigente.')",
                                                                           ok("Dar_vigencia_marcada"),
                                                                           legalizacion=f"string({marcada}?['Id'])",
                                                                           version=f"string({marcada}?['Version'])"),
                                             }, "else": {"actions": {}}},
                         }, "else": {"actions": {}}},
    }

    decidir = {
        "Denegado": compose(denegado, todo_leido),
        "Conflicto": compose(conflicto, ok("Denegado")),
        "Errores": compose(errores, ok("Conflicto")),
        "Resultado": {"type": "If", "runAfter": ok("Errores"),
                      "expression": {"not": {"equals": ["@outputs('Denegado')", ""]}},
                      "actions": {
                          "Evento_denegado": evento("'DICTAMEN_DENEGADO'", "N", f"coalesce({CAB}?['Estado'], '')",
                                                    f"concat({DECISION}, ': ', outputs('Denegado'))", {}),
                          "Responder_denegado": responder("DENEGADO", mensajes("Denegado"),
                                                          {"Evento_denegado": ["Succeeded", "Failed"]}),
                      },
                      "else": {"actions": {
                          "Sin_conflicto": {"type": "If", "runAfter": {},
                                            "expression": {"equals": ["@outputs('Conflicto')", False]},
                                            "actions": {
                                                "Datos_validos": {"type": "If", "runAfter": {},
                                                                  "expression": {"equals": ["@outputs('Errores')", ""]},
                                                                  "actions": {
                                                                      "Escribir": {"type": "Scope", "runAfter": {}, "actions": escribir},
                                                                      "Responder_ok": responder("OK", "@{if(" + aprobar + ", 'Legalización autorizada.', 'Legalización rechazada.')}",
                                                                                                ok("Escribir")),
                                                                      "Responder_conflicto_escritura": responder(
                                                                          "@{if(equals(outputs('Guardar_dictamen')?['statusCode'], 412), 'CONFLICTO', 'ERROR')}",
                                                                          f"@{{if(equals(outputs('Guardar_dictamen')?['statusCode'], 412), '{MSG_CONFLICTO}', '{MSG_ERROR}')}}",
                                                                          {"Escribir": ["Failed", "TimedOut"]}),
                                                                      # Un 412 es concurrencia esperada; cualquier otro fallo queda visible en el historial
                                                                      "Fallo_real": {"type": "If", "runAfter": ok("Responder_conflicto_escritura"),
                                                                                     "expression": {"not": {"equals": ["@outputs('Guardar_dictamen')?['statusCode']", 412]}},
                                                                                     "actions": {"Terminar_error": {"type": "Terminate", "runAfter": {},
                                                                                                                    "inputs": {"runStatus": "Failed", "runError": {"code": "DICTAMEN", "message": MSG_ERROR}}}},
                                                                                     "else": {"actions": {}}},
                                                                  },
                                                                  "else": {"actions": {"Responder_invalido": responder("INVALIDO", mensajes("Errores"), {})}}},
                                            },
                                            "else": {"actions": {"Responder_conflicto": responder("CONFLICTO", MSG_CONFLICTO, {})}}},
                      }}},
    }
    acciones = correo_y_ciudades() | lectura | decidir
    # Sin cabecera legible (Id inexistente o sin permiso de la conexión): ERROR controlado
    acciones["Responder_sin_cabecera"] = responder("CONFLICTO", MSG_CONFLICTO, {"Leer_cabecera": ["Failed"]})
    return definicion(disparador_dictamen(), acciones, extra=VARS_EXTRA)
