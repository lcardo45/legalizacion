"""Definiciones de «Flow - Servicios - Registrar Legalizacion» y «Flow - Servicios - Prueba Contrato Legalizacion».

Registrar es la traducción a Power Automate de 3-Desarrollo/reglas/reglas_legalizacion.py: mismos mensajes y
mismos cálculos. Solo usa el conector estándar de SharePoint («Enviar una solicitud HTTP a SharePoint» y
«Agregar datos adjuntos»). Todo valor que cambia entre ambientes viene de variables nut_SRV_*.

Técnica de validación: cada regla produce 'mensaje|' o '' y todo se concatena; al final se separa por '|'.
Así no hay bucles ni variables, y cada regla es una línea legible en la definición.
"""
from __future__ import annotations

API_SP = "/providers/Microsoft.PowerApps/apis/shared_sharepointonline"
LECTURA = {"Accept": "application/json;odata=nometadata"}
ESCRITURA = {"Accept": "application/json;odata=nometadata", "Content-Type": "application/json;odata=verbose"}
BORRAR = {"Accept": "application/json;odata=nometadata", "X-HTTP-Method": "DELETE", "IF-MATCH": "*"}

# Tipos de variable en la definición del flujo
VARIABLES = {
    "nut_SRV_SitioUrl": "String", "nut_SRV_VersionContrato": "String", "nut_SRV_CiudadesHabilitadas": "String",
    "nut_SRV_ZonaHoraria": "String", "nut_SRV_ToleranciaCOP": "Int", "nut_SRV_UmbralControlEfectivoCOP": "Int",
    "nut_SRV_MaxComprobantes": "Int", "nut_SRV_MaxTamanoComprobanteMB": "Int", "nut_SRV_MaxFilasDetalle": "Object",
    "nut_SRV_ExigirPrecargaCeluweb": "Bool", "nut_SRV_ListaLegalizaciones": "String",
    "nut_SRV_ListaLegalizacionLineas": "String", "nut_SRV_ListaAuxiliares": "String", "nut_SRV_ListaRutas": "String",
    "nut_SRV_ListaManifiestos": "String",
    # HU-17: destinatarios y control por cédula
    "nut_SRV_GruposPorCiudad": "Object", "nut_SRV_CorreoAuditores": "String", "nut_SRV_CorreoSoporte": "String",
    "nut_SRV_MaxEnviosDiaCedula": "Int",
}
API_O365 = "/providers/Microsoft.PowerApps/apis/shared_office365"
REINTENTOS = {"type": "exponential", "count": 4, "interval": "PT10S"}

BILLETES = [100000, 50000, 20000, 10000, 5000, 2000, 1000]
MONEDAS = [1000, 500, 200, 100, 50]
CONTADO_SUMA = ["EFECTIVO", "DEVOLUCION", "CONSIGNACION", "RETENCION", "NOTA_CREDITO", "DESASIGNADO", "FALTANTE_SK", "DOC_CONTADO_ESPECIAL"]
TIPOS_CONTADO = CONTADO_SUMA + ["SOBRANTE_DINERO", "CONTROL_10M"]
TODOS = TIPOS_CONTADO + ["SOBRANTE_MERCANCIA", "CREDITO"]
CREDITO_SUMA = ["CREDITO_SOPORTADO", "DEVOLUCION_CREDITO_BUENA", "DESASIGNADO_CREDITO"]
COMPONENTES = CREDITO_SUMA + ["DEVOLUCION_CREDITO_MALA", "FALTANTE_CREDITO"]


# ---------------------------------------------------------------------------
# Utilidades de expresiones
# ---------------------------------------------------------------------------
def P(nombre: str) -> str:
    return f"parameters('{nombre} ({nombre})')"


def arr(valores) -> str:
    return "createArray(" + ", ".join(f"'{v}'" if isinstance(v, str) else str(v) for v in valores) + ")"


def esc(expr: str) -> str:
    """Valor seguro dentro de un literal OData entre comillas simples."""
    return f"replace(string(coalesce({expr}, '')), '''', '''''')"


def E(cond: str, mensaje: str) -> str:
    """Regla: si cond, 'mensaje|'. mensaje puede ser literal o expresión (prefijo '=')."""
    m = mensaje[1:] if mensaje.startswith("=") else f"'{mensaje}'"
    return f"if({cond}, concat({m}, '|'), '')"


def http(uri: str, metodo: str = "GET", cuerpo=None, encabezados=None, run_after=None) -> dict:
    p = {"dataset": f"@{P('nut_SRV_SitioUrl')}", "parameters/method": metodo, "parameters/uri": uri,
         "parameters/headers": encabezados or LECTURA}
    if cuerpo is not None:
        p["parameters/body"] = cuerpo
    return {"type": "OpenApiConnection", "runAfter": run_after or {},
            "inputs": {"host": {"connectionName": "shared_sharepointonline", "operationId": "HttpRequest", "apiId": API_SP},
                       "parameters": p, "authentication": "@parameters('$authentication')"}}


def enviar_correo(para: str, asunto: str, cuerpo: str, run_after) -> dict:
    """Office 365 Outlook › Enviar un correo (V2), con reintentos (HU-17, D-12). Valores = expresiones WDL."""
    return {"type": "OpenApiConnection", "runAfter": run_after,
            "inputs": {"host": {"connectionName": "shared_office365", "operationId": "SendEmailV2", "apiId": API_O365},
                       "parameters": {"emailMessage/To": f"@{{{para}}}", "emailMessage/Subject": f"@{{{asunto}}}",
                                      "emailMessage/Body": f"@{{{cuerpo}}}", "emailMessage/Importance": "Normal"},
                       "authentication": "@parameters('$authentication')", "retryPolicy": REINTENTOS}}


def compose(valor, run_after) -> dict:
    return {"type": "Compose", "inputs": valor, "runAfter": run_after}


def ok(nombre: str) -> dict:
    return {nombre: ["Succeeded"]}


def respuesta(cuerpo: dict, run_after: dict) -> dict:
    props = {k: {"title": k, "x-ms-dynamically-added": True, "type": "string"} for k in cuerpo}
    return {"type": "Response", "kind": "PowerApp", "runAfter": run_after,
            "inputs": {"statusCode": 200, "body": cuerpo, "schema": {"type": "object", "properties": props}}}


def items_de(var_lista: str, select: str, cond: str, top: int | None = None) -> str:
    """URI de lectura de elementos con $select y $filter (el filtro se codifica)."""
    t = f", '&$top={top}'" if top else ""
    return (f"@{{concat('_api/web/lists(guid''', {P(var_lista)}, ''')/items?$select={select}&$filter=', "
            f"encodeUriComponent({cond}){t})}}")


def form(campos: list[tuple[str, str]]) -> list[dict]:
    """formValues de AddValidateUpdateItemUsingPath / ValidateUpdateListItem. Valor = expresión WDL."""
    return [{"__metadata": {"type": "SP.ListItemFormUpdateValue"}, "FieldName": n, "FieldValue": f"@{{{v}}}"} for n, v in campos]


def crear_en_carpeta(var_lista: str, raiz_accion: str, carpeta: str, campos, run_after) -> dict:
    cuerpo = {
        "listItemCreateInfo": {
            "__metadata": {"type": "SP.ListItemCreationInformationUsingPath"},
            "FolderPath": {"__metadata": {"type": "SP.ResourcePath"},
                           "DecodedUrl": f"@{{concat(body('{raiz_accion}')?['ServerRelativeUrl'], if(empty({carpeta}), '', concat('/', {carpeta})))}}"},
            "UnderlyingObjectType": 0},
        "formValues": form(campos), "bNewDocumentUpdate": False}
    return http(f"@{{concat('_api/web/lists(guid''', {P(var_lista)}, ''')/AddValidateUpdateItemUsingPath')}}",
                "POST", cuerpo, ESCRITURA, run_after)


def actualizar(var_lista: str, id_expr: str, campos, run_after) -> dict:
    cuerpo = {"formValues": form(campos), "bNewDocumentUpdate": False}
    return http(f"@{{concat('_api/web/lists(guid''', {P(var_lista)}, ''')/items(', string({id_expr}), ')/ValidateUpdateListItem')}}",
                "POST", cuerpo, ESCRITURA, run_after)


def exigir_sin_excepciones(accion: str, run_after) -> dict:
    """Falla a propósito (y dispara la compensación) si SharePoint devolvió algún campo con excepción."""
    return compose(
        f"@if(contains(string(body('{accion}')), '\"HasException\":true'), "
        f"int(concat('SharePoint rechazó campos: ', string(body('{accion}')))), 'ok')", run_after)


def id_creado(accion: str) -> str:
    return f"first(xpath(xml(json(concat('{{\"r\":{{\"v\":', string(body('{accion}')?['value']), '}}}}'))), '/r/v[FieldName=\"Id\"]/FieldValue/text()'))"


# ---------------------------------------------------------------------------
# Expresiones del contrato
# ---------------------------------------------------------------------------
CAB = "outputs('Contrato')?['cabecera']"
ID_ORIGEN = "outputs('Contrato')?['idOrigen']"
B = "outputs('Base')"
D = "outputs('Derivados')"


def cab(campo: str) -> str:
    return f"{CAB}?['{campo}']"


def b(campo: str) -> str:
    return f"{B}?['{campo}']"


def d(campo: str) -> str:
    return f"{D}?['{campo}']"


def flujo_registrar() -> dict:
    tipo_t = "coalesce(item()?['tipoLinea'], '')"
    fila = "string(coalesce(item()?['numeroFila'], ''))"
    pref = f"concat({tipo_t}, ' fila ', {fila}, ': ')"

    def R(tipos, cond, msg):
        return f"if(and(contains({arr(tipos)}, {tipo_t}), {cond}), concat({pref}, '{msg}|'), '')"

    def vacio(campo):
        return f"empty(trim(string(coalesce(item()?['{campo}'], ''))))"

    positivo = "lessOrEquals(float(coalesce(item()?['valor'], 0)), 0)"
    no_entero = ("or(less(float(coalesce(item()?['cantidad'], -1)), 0), "
                 "not(equals(mod(float(coalesce(item()?['cantidad'], -1)), 1), 0)))")
    cliente = "falta el código de cliente"
    reglas_fila = [
        R(["EFECTIVO"], f"not(or(and(equals(item()?['tipoDenominacion'], 'BILLETE'), contains({arr(BILLETES)}, coalesce(item()?['denominacion'], -1))), "
                        f"and(equals(item()?['tipoDenominacion'], 'MONEDA'), contains({arr(MONEDAS)}, coalesce(item()?['denominacion'], -1)))))",
          "denominación no válida"),
        R(["EFECTIVO"], no_entero, "la cantidad debe ser un entero mayor o igual a 0"),
        R(["DEVOLUCION"], vacio("codigoCliente"), cliente),
        R(["DEVOLUCION"], f"not(contains({arr(['BUENO', 'MAL'])}, coalesce(item()?['estadoMercancia'], '')))", "el estado de mercancía debe ser BUENO o MAL"),
        R(["DEVOLUCION"], positivo, "el valor debe ser mayor que 0"),
        R(["CONSIGNACION"], vacio("codigoCliente"), cliente),
        R(["CONSIGNACION"], f"not(contains({d('tiposConsignacion')}, coalesce(item()?['tipoConsignacion'], '')))", "tipo de consignación no válido"),
        R(["CONSIGNACION"], positivo, "el valor debe ser mayor que 0"),
        R(["RETENCION", "DESASIGNADO"], vacio("codigoCliente"), cliente),
        R(["RETENCION", "DESASIGNADO"], positivo, "el valor debe ser mayor que 0"),
        R(["NOTA_CREDITO"], vacio("codigoCliente"), cliente),
        R(["NOTA_CREDITO"], vacio("factura"), "falta la factura"),
        R(["NOTA_CREDITO"], positivo, "el valor debe ser mayor que 0"),
        R(["FALTANTE_SK"], vacio("codigoCliente"), cliente),
        R(["FALTANTE_SK"], vacio("numeroSK"), "falta el número SK"),
        R(["FALTANTE_SK"], positivo, "el valor debe ser mayor que 0"),
        R(["SOBRANTE_DINERO", "DOC_CONTADO_ESPECIAL"], vacio("codigoCliente"), cliente),
        R(["SOBRANTE_DINERO", "DOC_CONTADO_ESPECIAL"], vacio("factura"), "falta la factura"),
        R(["SOBRANTE_DINERO", "DOC_CONTADO_ESPECIAL"], positivo, "el valor debe ser mayor que 0"),
        R(["CONTROL_10M"], f"and(equals({d('control10m')}, 'SI'), {vacio('codigoCliente')})", cliente),
        R(["CONTROL_10M"], f"and(equals({d('control10m')}, 'SI'), {vacio('nombreCliente')})", "falta el nombre del cliente"),
        R(["CONTROL_10M"], f"and(equals({d('control10m')}, 'SI'), less(float(coalesce(item()?['valor'], -1)), float({P('nut_SRV_UmbralControlEfectivoCOP')})))",
          "el monto es menor que el umbral del control de efectivo"),
        R(["SOBRANTE_MERCANCIA"], vacio("referencia"), "falta la referencia"),
        R(["SOBRANTE_MERCANCIA"], no_entero, "la cantidad debe ser un entero"),
        R(["CREDITO"], f"not(contains({arr(COMPONENTES)}, coalesce(item()?['tipoComponenteCredito'], '')))", "tipo de componente de crédito no válido"),
        R(["CREDITO"], vacio("codigoCliente"), cliente),
        R(["CREDITO"], vacio("factura"), "falta la factura de referencia"),
        R(["CREDITO"], "less(float(coalesce(item()?['valor'], -1)), 0)", "el valor no puede ser negativo"),
        f"if(not(contains({arr(TODOS)}, {tipo_t})), concat({pref}, 'tipo de detalle no válido|'), '')",
    ]
    nombre_comp = "toLower(string(coalesce(item()?['comprobante']?['nombreArchivo'], '')))"
    tam = "float(coalesce(item()?['comprobante']?['tamanoBytes'], 0))"
    regla_comprobante = (
        f"if(and(not(empty(item()?['comprobante'])), or(not(contains({arr(['CONSIGNACION', 'CREDITO'])}, {tipo_t})), "
        f"not(or(endsWith({nombre_comp}, '.jpg'), endsWith({nombre_comp}, '.jpeg'), endsWith({nombre_comp}, '.png'), endsWith({nombre_comp}, '.pdf'))), "
        f"lessOrEquals({tam}, 0), greater({tam}, mul(float({P('nut_SRV_MaxTamanoComprobanteMB')}), 1048576)))), "
        f"concat('Comprobante de pago no válido en la fila ', {fila}, '|'), '')")
    salto_credito = f"and(equals({tipo_t}, 'CREDITO'), not({d('aplicaCredito')}))"
    salto_contado = f"and(contains({arr(TIPOS_CONTADO)}, {tipo_t}), not({d('aplicaContado')}))"
    # Power Automate limita cada expresión a 8.192 caracteres: las reglas por fila se reparten en varias
    # «Seleccionar». La primera da el mensaje de fila no permitida; las demás solo corren si la fila sí aplica.
    salto = f"or({salto_credito}, {salto_contado})"
    selects_fila = {"Errores_fila_1": (
        f"@if({salto_credito}, concat('CREDITO fila ', {fila}, ': La ruta no tiene crédito habilitado|'), "
        f"if({salto_contado}, concat({tipo_t}, ' fila ', {fila}, ': detalle de contado no permitido en una ruta de crédito|'), ''))")}
    grupo: list[str] = []
    for regla in reglas_fila + [regla_comprobante]:
        if grupo and len(", ".join(grupo + [regla])) + len(salto) > 6500:
            selects_fila[f"Errores_fila_{len(selects_fila) + 1}"] = f"@if({salto}, '', concat({', '.join(grupo)}, ''))"
            grupo = []
        grupo.append(regla)
    selects_fila[f"Errores_fila_{len(selects_fila) + 1}"] = f"@if({salto}, '', concat({', '.join(grupo)}, ''))"

    max_filas = f"json(string({P('nut_SRV_MaxFilasDetalle')}))"
    conteo = lambda t: f"sub(length(split(concat(',', join(body('Tipos'), ',,'), ','), ',{t},')), 1)"  # noqa: E731
    topes = "@concat(" + ", ".join(
        f"if(and(not(equals({max_filas}?['{t}'], null)), greater({conteo(t)}, int(coalesce({max_filas}?['{t}'], 0)))), "
        f"concat('{t}: supera el máximo de ', string({max_filas}?['{t}']), ' filas|'), '')" for t in TODOS
    ) + f", if(greater(length(body('Con_comprobante')), int({P('nut_SRV_MaxComprobantes')})), 'Llegó al máximo de comprobantes por legalización|', ''))"

    generales = "@concat(" + ", ".join([
        E(f"not(equals(string(coalesce(outputs('Contrato')?['versionContrato'], '')), {P('nut_SRV_VersionContrato')}))",
          f"=concat('Versión de contrato no soportada (se espera ', {P('nut_SRV_VersionContrato')}, ')')"),
        E(f"empty(trim(string(coalesce({cab('fechaOperacion')}, ''))))", "Fecha de operación obligatoria"),
        E(f"not({b('manifiesto9')})", "El manifiesto debe tener 9 dígitos"),
        E(f"and(not(empty({d('ciudad')})), not(contains({d('habilitadas')}, {d('ciudad')})))", "La ciudad aún no está habilitada"),
        # Hija 12: la ciudad deducida debe ser de la cuenta que envía (text_4). Desde la app la lista es obligatoria:
        # si llega vacía, ninguna ciudad pasa. En pruebas de contrato sin lista no se restringe.
        E(f"and(not(empty({d('ciudad')})), or(not(empty({b('ciudadesCuenta')})), equals({b('canal')}, 'APP_CAPTURA')), "
          f"not(contains(split({b('ciudadesCuenta')}, ';'), {d('ciudad')})))",
          f"=concat('La ciudad ', {d('ciudad')}, ' no corresponde a la cuenta que envía')"),
        E(f"equals({b('aux')}, null)", "Cédula no corresponde a un auxiliar activo"),
        E(f"and(not(equals({b('aux')}, null)), not(equals({b('aux')}?['Ciudad'], {d('ciudad')})))", "El conductor no pertenece a la ciudad del vehículo"),
        E(f"and(not(equals({b('precarga')}, null)), not(empty({b('placaDeclarada')})), not(empty({d('placa')})), not(equals({b('placaDeclarada')}, {d('placa')})))",
          "La placa no coincide con el manifiesto en Celuweb"),
        E(f"and(equals({b('precarga')}, null), equals({P('nut_SRV_ExigirPrecargaCeluweb')}, true), {b('manifiesto9')})", "El manifiesto no está cargado desde Celuweb"),
        E(f"empty({d('placa')})", "Placa obligatoria"),
        E(f"or(equals({b('ruta')}, null), equals({b('ruta')}?['Activa'], false))", "Ruta no autorizada"),
        E(f"and(not(equals({b('ruta')}, null)), not(equals({b('ruta')}?['Activa'], false)), not(equals({b('ruta')}?['Ciudad'], {d('ciudad')})))",
          "Ruta no autorizada para la ciudad"),
        E(f"or(not(contains({arr(['CONTADO', 'CREDITO'])}, {b('tipoRuta')})), and(equals({b('tipoRuta')}, 'CREDITO'), {b('mixto')}))", "Tipo de ruta no válido"),
        E(f"and({d('aplicaContado')}, lessOrEquals(float(coalesce({cab('valorManifiestoContado')}, 0)), 0))",
          "El valor de manifiesto de contado debe ser mayor que 0"),
        E(f"and({d('aplicaCredito')}, less(float(coalesce({cab('valorManifiestoCredito')}, -1)), 0))",
          "El valor de manifiesto de crédito es obligatorio y no puede ser negativo"),
        E(f"and({d('aplicaContado')}, not(contains({arr(['SI', 'NO'])}, {b('control')})))",
          "La respuesta del control de recaudo en efectivo es obligatoria"),
        E(f"and({d('aplicaContado')}, equals({b('control')}, 'SI'), not(contains(body('Tipos'), 'CONTROL_10M')))",
          "El control de recaudo en efectivo es SI y no tiene detalle"),
        E(f"and(not(equals({b('precarga')}, null)), {d('aplicaContado')}, not(equals({cab('valorManifiestoContado')}, null)), "
          f"not(equals(float(coalesce({b('precarga')}?['ValorContado'], -1)), float(coalesce({cab('valorManifiestoContado')}, -2)))))",
          "El valor de manifiesto de contado no coincide con Celuweb"),
        E(f"and(not(equals({b('precarga')}, null)), {d('aplicaCredito')}, not(equals({cab('valorManifiestoCredito')}, null)), "
          f"not(equals(float(coalesce({b('precarga')}?['ValorCredito'], -1)), float(coalesce({cab('valorManifiestoCredito')}, -2)))))",
          "El valor de manifiesto de crédito no coincide con Celuweb"),
    ]) + ")"

    m = b("manifiesto")
    leer = {
        "Leer_auxiliar": http(items_de("nut_SRV_ListaAuxiliares", "Id,Title,Documento,Ciudad,Operacion,Activo",
                                       f"concat('Documento eq ''', {esc(cab('cedulaAuxiliar'))}, ''' and Activo eq 1')", 1)),
        "Leer_ruta": http(items_de("nut_SRV_ListaRutas", "Id,Title,Ciudad,Activa", f"concat('Title eq ''', {esc(cab('ruta'))}, '''')", 1)),
        "Leer_manifiesto": http(items_de("nut_SRV_ListaManifiestos", "Id,Title,Placa,Ciudad,ValorContado,ValorCredito",
                                         f"concat('Title eq ''', {esc(cab('manifiesto'))}, '''')", 1)),
        "Leer_tipos_consignacion": http(f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizacionLineas')}, ''')/fields/getbyinternalnameortitle(''TipoConsignacion'')?$select=Choices')}}"),
        # HU-06: todas las versiones del manifiesto (la nueva es la mayor + 1, sin repetir número)
        "Leer_versiones": http(items_de("nut_SRV_ListaLegalizaciones", "Id,Title,Version,Estado,RegistroOrigen,Vigente",
                                        f"concat('Manifiesto eq ''', {esc(cab('manifiesto'))}, '''')", 500)),
        "Leer_por_IdOrigen": http(items_de("nut_SRV_ListaLegalizaciones", "Id,Title,Version,Estado",
                                           f"concat('IdOrigen eq ''', {esc(ID_ORIGEN)}, '''')", 1)),
        "Leer_configuracion_regional": http("_api/web/RegionalSettings?$select=DateFormat"),
        "Leer_carpeta_legalizaciones": http(f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizaciones')}, ''')/RootFolder?$select=ServerRelativeUrl')}}"),
        "Leer_carpeta_lineas": http(f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizacionLineas')}, ''')/RootFolder?$select=ServerRelativeUrl')}}"),
    }

    base = {
        "manifiesto": f"@{{string(coalesce({cab('manifiesto')}, ''))}}",
        "manifiesto9": (f"@and(equals(length(string(coalesce({cab('manifiesto')}, ''))), 9), isInt(string(coalesce({cab('manifiesto')}, 'x'))), "
                        f"not(startsWith(string(coalesce({cab('manifiesto')}, '')), '-')), not(startsWith(string(coalesce({cab('manifiesto')}, '')), '+')))"),
        "cedula": f"@{{string(coalesce({cab('cedulaAuxiliar')}, ''))}}",
        "aux": "@first(body('Leer_auxiliar')?['value'])",
        "precarga": "@first(body('Leer_manifiesto')?['value'])",
        "ruta": "@first(body('Leer_ruta')?['value'])",
        "tipoRuta": f"@{{coalesce({cab('tipoRuta')}, '')}}",
        "mixto": f"@equals({cab('tieneCreditoMixto')}, true)",
        "placaDeclarada": f"@{{toUpper(trim(string(coalesce({cab('placa')}, ''))))}}",
        "ciudadVehiculo": "@{coalesce(triggerBody()?['text_2'], '')}",
        "ciudadesCuenta": "@{replace(trim(coalesce(triggerBody()?['text_4'], '')), '; ', ';')}",
        "canal": "@{coalesce(triggerBody()?['text_3'], outputs('Contrato')?['canal'], 'APP_CAPTURA')}",
        "control": f"@{{coalesce({cab('control10M')}, '')}}",
    }
    derivados = {
        "ciudad": (f"@{{coalesce(if(empty({b('ciudadVehiculo')}), null, {b('ciudadVehiculo')}), {b('precarga')}?['Ciudad'], "
                   f"{b('aux')}?['Ciudad'], '')}}"),
        "placa": f"@{{if(equals({b('precarga')}, null), {b('placaDeclarada')}, toUpper(string(coalesce({b('precarga')}?['Placa'], ''))))}}",
        "aplicaContado": f"@equals({b('tipoRuta')}, 'CONTADO')",
        "aplicaCredito": f"@or(equals({b('tipoRuta')}, 'CREDITO'), and(equals({b('tipoRuta')}, 'CONTADO'), {b('mixto')}))",
        "control10m": f"@{{if(equals({b('tipoRuta')}, 'CONTADO'), {b('control')}, 'NO_APLICA')}}",
        "habilitadas": f"@split(replace({P('nut_SRV_CiudadesHabilitadas')}, '; ', ';'), ';')",
        "tiposConsignacion": "@coalesce(body('Leer_tipos_consignacion')?['Choices'], createArray())",
        "formatoFecha": "@{if(equals(body('Leer_configuracion_regional')?['DateFormat'], 1), 'd/M/yyyy', if(equals(body('Leer_configuracion_regional')?['DateFormat'], 2), 'yyyy/M/d', 'M/d/yyyy'))}",
    }

    detalles = "@coalesce(outputs('Contrato')?['detalles'], createArray())"
    t = "item()?['tipoLinea']"
    lineas_map = {
        "TipoLinea": f"@{t}",
        "NumeroFila": "@item()?['numeroFila']",
        "Valor": (f"@if(equals({t}, 'EFECTIVO'), mul(float(coalesce(item()?['denominacion'], 0)), float(coalesce(item()?['cantidad'], 0))), "
                  "float(coalesce(item()?['valor'], 0)))"),
        "Componente": (f"@if(contains({arr(CONTADO_SUMA + ['SOBRANTE_DINERO', 'CONTROL_10M'])}, {t}), 'CONTADO', "
                       f"if(equals({t}, 'CREDITO'), 'CREDITO', 'TRANSVERSAL'))"),
        "AfectaBalance": (f"@if(contains({arr(CONTADO_SUMA)}, {t}), 'SUMA', if(equals({t}, 'SOBRANTE_DINERO'), 'RESTA', "
                          f"if(and(equals({t}, 'CREDITO'), contains({arr(CREDITO_SUMA)}, coalesce(item()?['tipoComponenteCredito'], ''))), 'SUMA', 'NO')))"),
        "NombreComprobante": (f"@{{if(empty(item()?['comprobante']), '', concat({m}, '_', {d('placa')}, '_', {b('cedula')}, '_', {t}, '_', "
                              f"string(item()?['numeroFila']), '.', last(split(toLower(string(coalesce(item()?['comprobante']?['nombreArchivo'], 'x.jpg'))), '.'))))}}"),
        "Contenido": "@{coalesce(item()?['comprobante']?['contenidoBase64'], '')}",
        "Detalle": "@item()",
    }

    def suma(nombre_select):
        return f"float(xpath(xml(json(concat('{{\"r\":{{\"v\":', string(body('{nombre_select}')), '}}}}'))), 'sum(/r/v)'))"

    tol = f"float({P('nut_SRV_ToleranciaCOP')})"
    totales = {
        "contado": f"@{suma('Aporte_contado')}",
        "credito": f"@{suma('Aporte_credito')}",
    }
    tc, tk = "outputs('Totales')?['contado']", "outputs('Totales')?['credito']"
    dc = f"sub({tc}, float(coalesce({cab('valorManifiestoContado')}, 0)))"
    dk = f"sub({tk}, float(coalesce({cab('valorManifiestoCredito')}, 0)))"

    def resultado(dif):
        return f"if(equals({dif}, 0), 'CUADRADO', if(greater({dif}, 0), 'SOBRA', 'FALTA'))"

    calculo = {
        "Ciudad": f"@{d('ciudad')}", "Manifiesto": f"@{m}", "Placa": f"@{d('placa')}", "TipoRuta": f"@{b('tipoRuta')}",
        "TieneCreditoMixto": f"@{b('mixto')}", "Control10M": f"@{d('control10m')}",
        "OrigenManifiesto": f"@if(equals({b('precarga')}, null), 'MANUAL', 'CELUWEB')",
        "CedulaAuxiliar": f"@{b('cedula')}", "NombreConductor": f"@{b('aux')}?['Title']",
        "TotalLegalizadoContado": f"@if({d('aplicaContado')}, {tc}, null)",
        "DiferenciaContado": f"@if({d('aplicaContado')}, {dc}, null)",
        "ResultadoContado": f"@if({d('aplicaContado')}, {resultado(dc)}, 'NO_APLICA')",
        "TotalLegalizadoCredito": f"@if({d('aplicaCredito')}, {tk}, null)",
        "DiferenciaCredito": f"@if({d('aplicaCredito')}, {dk}, null)",
        "ResultadoCredito": f"@if({d('aplicaCredito')}, {resultado(dk)}, 'NO_APLICA')",
        "FueraTolerancia": (f"@or(and({d('aplicaContado')}, greater(max({dc}, mul({dc}, -1)), {tol})), "
                            f"and({d('aplicaCredito')}, greater(max({dk}, mul({dk}, -1)), {tol})))"),
    }
    K = "outputs('Calculo')"
    V = "outputs('Version')"
    F = "outputs('Version_final')"

    def k(c):
        return f"{K}?['{c}']"

    def num(expr):
        return f"if(equals({expr}, null), '', string({expr}))"

    def si_no(expr):
        return f"if(equals({expr}, true), '1', '0')"

    fecha = lambda e: f"formatDateTime({e}, {d('formatoFecha')})"  # noqa: E731
    ahora = f"convertFromUtc(utcNow(), {P('nut_SRV_ZonaHoraria')}, concat({d('formatoFecha')}, ' HH:mm'))"
    correo = "coalesce(triggerBody()?['text_1'], '')"
    persona = f"if(empty({correo}), '', concat('[{{''Key'':''i:0#.f|membership|', {correo}, '''}}]'))"
    id_origen = "string(outputs('Contrato')?['idOrigen'])"
    canal = "coalesce(triggerBody()?['text_3'], outputs('Contrato')?['canal'], 'APP_CAPTURA')"
    titulo = f"concat({m}, '-', {d('placa')}, '-v', string({V}?['version']))"
    id_cab = "outputs('Id_cabecera')"

    campos_cab = [
        ("Title", titulo), ("IdOrigen", id_origen), ("Manifiesto", m), ("Placa", d("placa")),
        ("Version", f"string({V}?['version'])"), ("RegistroOrigen", f"{V}?['registroOrigen']"),
        ("RegistroAnterior", f"{V}?['registroAnterior']"), ("Vigente", f"if(equals({V}?['posibleDuplicado'], true), '0', '1')"),
        ("PosibleDuplicado", si_no(f"{V}?['posibleDuplicado']")), ("Ciudad", d("ciudad")),
        ("Operacion", f"coalesce({b('aux')}?['Operacion'], '')"), ("FechaOperacion", fecha(cab("fechaOperacion"))),
        ("FechaRegistro", ahora), ("CedulaAuxiliar", b("cedula")), ("Auxiliar", f"string({b('aux')}?['Id'])"),
        ("NombreConductor", f"coalesce({b('aux')}?['Title'], '')"), ("CuentaVehiculo", persona),
        ("Ruta", f"string({b('ruta')}?['Id'])"), ("RutaCapturada", f"coalesce({cab('ruta')}, '')"),
        ("TipoRuta", b("tipoRuta")), ("TieneCreditoMixto", si_no(b("mixto"))),
        ("ValorManifiestoContado", num(cab("valorManifiestoContado"))), ("ValorManifiestoCredito", num(cab("valorManifiestoCredito"))),
        ("OrigenManifiesto", k("OrigenManifiesto")), ("Control10M", d("control10m")),
        ("ObservacionesLegalizacion", f"coalesce({cab('observaciones')}, '')"),
        ("TotalLegalizadoContado", num(k("TotalLegalizadoContado"))), ("DiferenciaContado", num(k("DiferenciaContado"))),
        ("ResultadoContado", k("ResultadoContado")), ("TotalLegalizadoCredito", num(k("TotalLegalizadoCredito"))),
        ("DiferenciaCredito", num(k("DiferenciaCredito"))), ("ResultadoCredito", k("ResultadoCredito")),
        ("FueraTolerancia", si_no(k("FueraTolerancia"))), ("Estado", "'PENDIENTE'"), ("Canal", canal),
        ("VersionContrato", "string(outputs('Contrato')?['versionContrato'])"),
    ]
    det = "items('Cada_linea')?['Detalle']"
    li = "items('Cada_linea')"
    campos_linea = [
        ("Title", f"concat({li}?['TipoLinea'], ' fila ', string({li}?['NumeroFila']))"),
        ("IdOrigen", f"concat({id_origen}, '-', {li}?['TipoLinea'], '-', string({li}?['NumeroFila']))"),
        ("Legalizacion", id_cab), ("Manifiesto", m), ("Ciudad", d("ciudad")), ("TipoLinea", f"{li}?['TipoLinea']"),
        ("Componente", f"{li}?['Componente']"), ("AfectaBalance", f"{li}?['AfectaBalance']"),
        ("NumeroFila", f"string({li}?['NumeroFila'])"),
        ("TipoComponenteCredito", f"coalesce({det}?['tipoComponenteCredito'], '')"),
        ("TipoDenominacion", f"coalesce({det}?['tipoDenominacion'], '')"),
        ("Denominacion", num(f"{det}?['denominacion']")), ("Cantidad", num(f"{det}?['cantidad']")),
        ("CodigoCliente", f"coalesce({det}?['codigoCliente'], '')"), ("NombreCliente", f"coalesce({det}?['nombreCliente'], '')"),
        ("EstadoMercancia", f"coalesce({det}?['estadoMercancia'], '')"), ("TipoConsignacion", f"coalesce({det}?['tipoConsignacion'], '')"),
        ("Factura", f"coalesce({det}?['factura'], '')"), ("NumeroSK", f"coalesce({det}?['numeroSK'], '')"),
        ("Referencia", f"coalesce({det}?['referencia'], '')"), ("Valor", f"string({li}?['Valor'])"),
        ("Observacion", f"coalesce({det}?['observacion'], '')"),
        ("ComprobanteAdjunto", f"if(empty({li}?['NombreComprobante']), '0', '1')"),
        ("EstadoComprobante", f"if(empty({li}?['NombreComprobante']), '', 'PENDIENTE')"),
    ]

    rech = "body('Vigente_rechazada')"
    auditores = (f"coalesce(json(string({P('nut_SRV_GruposPorCiudad')}))?[coalesce({d('ciudad')}, '')]?['correoAuditores'], "
                 f"{P('nut_SRV_CorreoAuditores')})")

    def evento(accion_expr: str, sufijo: str):
        """accion_expr: expresión WDL con el valor de la columna Accion."""
        return [("Title", accion_expr), ("IdOrigen", f"concat({id_origen}, '-EVT-{sufijo}')"),
                ("Legalizacion", id_cab), ("Manifiesto", m), ("Ciudad", d("ciudad")), ("TipoLinea", "'EVENTO'"),
                ("Componente", "'AUDITORIA'"), ("AfectaBalance", "'NO'"), ("Accion", accion_expr),
                ("FechaEvento", ahora), ("Actor", correo), ("VersionEvento", f"string({F}?['version'])"),
                ("IdOrigenEnvio", id_origen), ("CedulaEnvio", b("cedula")), ("EstadoNuevo", "'PENDIENTE'")]
    activa = "body('Vigente_activa')"
    versiones = "coalesce(body('Leer_versiones')?['value'], createArray())"
    # HU-06 (RN-11): LegalizacionId = Title. v1 se apunta a sí misma; las siguientes heredan el origen de la v1.
    version = {
        "version": "@add(max(union(createArray(0), body('Numeros_version'))), 1)",
        "registroOrigen": (f"@{{coalesce(first(body('Con_origen'))?['RegistroOrigen'], first(body('Version_uno'))?['Title'], "
                           f"concat({m}, '-', {d('placa')}, '-v1'))}}"),
        "registroAnterior": (f"@{{if(greater(length({activa}), 0), first({activa})?['Title'], "
                             f"if(greater(length({rech}), 0), first({rech})?['Title'], ''))}}"),
        # CA-06.5: con una versión PENDIENTE o APROBADA vigente, la nueva entra marcada y no vigente
        "posibleDuplicado": f"@greater(length({activa}), 0)",
        "reemplazaRechazada": f"@and(greater(length({rech}), 0), equals(length({activa}), 0))",
    }

    perdio = "greater(length(body('Competidoras')), 0)"
    registrar = {
        "Vigente_rechazada": {"type": "Query", "runAfter": {},
                              "inputs": {"from": f"@{versiones}",
                                         "where": "@and(equals(item()?['Vigente'], true), equals(item()?['Estado'], 'RECHAZADO'))"}},
        "Vigente_activa": {"type": "Query", "runAfter": ok("Vigente_rechazada"),
                           "inputs": {"from": f"@{versiones}",
                                      "where": "@and(equals(item()?['Vigente'], true), contains(createArray('PENDIENTE', 'APROBADO'), item()?['Estado']))"}},
        "Numeros_version": {"type": "Select", "runAfter": ok("Vigente_activa"),
                            "inputs": {"from": f"@{versiones}", "select": "@int(coalesce(item()?['Version'], 0))"}},
        "Con_origen": {"type": "Query", "runAfter": ok("Numeros_version"),
                       "inputs": {"from": f"@{versiones}", "where": "@not(empty(coalesce(item()?['RegistroOrigen'], '')))"}},
        "Version_uno": {"type": "Query", "runAfter": ok("Con_origen"),
                        "inputs": {"from": f"@{versiones}", "where": "@equals(int(coalesce(item()?['Version'], 0)), 1)"}},
        "Version": compose(version, ok("Version_uno")),
        "Crear_cabecera": crear_en_carpeta("nut_SRV_ListaLegalizaciones", "Leer_carpeta_legalizaciones", d("ciudad"), campos_cab, ok("Version")),
        "Validar_cabecera": exigir_sin_excepciones("Crear_cabecera", ok("Crear_cabecera")),
        "Id_cabecera": compose(f"@{{{id_creado('Crear_cabecera')}}}", ok("Validar_cabecera")),
        # HU-06 (CA-06.6, D-08): si un envío simultáneo creó la misma versión con un Id menor, esta pasa a ser la
        # mayor + 1, «Posible duplicado» y no vigente (el desencadenador no admite simultaneidad con respuesta síncrona)
        "Releer_versiones": http(items_de("nut_SRV_ListaLegalizaciones", "Id,Title,Version",
                                          f"concat('Manifiesto eq ''', {esc(m)}, '''')", 500), run_after=ok("Id_cabecera")),
        "Competidoras": {"type": "Query", "runAfter": ok("Releer_versiones"),
                         "inputs": {"from": "@coalesce(body('Releer_versiones')?['value'], createArray())",
                                    "where": (f"@and(equals(int(coalesce(item()?['Version'], 0)), int({V}?['version'])), "
                                              f"less(int(item()?['Id']), int({id_cab})))")}},
        "Numeros_releidos": {"type": "Select", "runAfter": ok("Competidoras"),
                             "inputs": {"from": "@coalesce(body('Releer_versiones')?['value'], createArray())",
                                        "select": "@int(coalesce(item()?['Version'], 0))"}},
        "Version_final": compose({
            "perdio": f"@{perdio}",
            "version": f"@if({perdio}, add(max(union(createArray(0), body('Numeros_releidos'))), 1), {V}?['version'])",
            "posibleDuplicado": f"@or(equals({V}?['posibleDuplicado'], true), {perdio})",
            "reemplazaRechazada": f"@and(equals({V}?['reemplazaRechazada'], true), not({perdio}))",
            "registroAnterior": f"@{{if({perdio}, first(body('Competidoras'))?['Title'], {V}?['registroAnterior'])}}",
        }, ok("Numeros_releidos")),
        "Ajustar_version": {
            "type": "If", "runAfter": ok("Version_final"),
            "expression": {"equals": [f"@{F}?['perdio']", True]},
            "actions": {"Renumerar_cabecera": actualizar("nut_SRV_ListaLegalizaciones", id_cab, [
                ("Title", f"concat({m}, '-', {d('placa')}, '-v', string({F}?['version']))"),
                ("Version", f"string({F}?['version'])"), ("Vigente", "'0'"), ("PosibleDuplicado", "'1'"),
                ("RegistroAnterior", f"{F}?['registroAnterior']")], {})},
            "else": {"actions": {}},
        },
        "Cada_linea": {
            "type": "Foreach", "foreach": "@body('Lineas')", "runAfter": ok("Ajustar_version"),
            "runtimeConfiguration": {"concurrency": {"repetitions": 5}},
            "actions": {
                "Crear_linea": crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", d("ciudad"), campos_linea, {}),
                "Validar_linea": exigir_sin_excepciones("Crear_linea", ok("Crear_linea")),
                "Tiene_comprobante": {
                    "type": "If", "runAfter": ok("Validar_linea"),
                    "expression": {"not": {"equals": [f"@{li}?['NombreComprobante']", ""]}},
                    "actions": {"Adjuntar_comprobante": {
                        "type": "OpenApiConnection", "runAfter": {},
                        "inputs": {"host": {"connectionName": "shared_sharepointonline", "operationId": "CreateAttachment", "apiId": API_SP},
                                   "parameters": {"dataset": f"@{P('nut_SRV_SitioUrl')}", "table": f"@{P('nut_SRV_ListaLegalizacionLineas')}",
                                                  "itemId": f"@{id_creado('Crear_linea')}", "displayName": f"@{li}?['NombreComprobante']",
                                                  "body": f"@base64ToBinary({li}?['Contenido'])"},
                                   "authentication": "@parameters('$authentication')"}}},
                    "else": {"actions": {}},
                },
            },
        },
        "Evento_envio_recibido": crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", d("ciudad"),
                                                  evento("'ENVIO_RECIBIDO'", "ENVIO"), ok("Cada_linea")),
        # HU-06: NUEVA_VERSION cuando reemplaza una versión rechazada
        "Evento_registro": crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", d("ciudad"),
                                            evento(f"if(equals({F}?['posibleDuplicado'], true), 'MARCA_DUPLICADO', "
                                                   f"if(equals({F}?['reemplazaRechazada'], true), 'NUEVA_VERSION', 'REGISTRO'))", "REGISTRO"),
                                            ok("Evento_envio_recibido")),
        "Hay_version_anterior": {
            "type": "If", "runAfter": ok("Evento_registro"),
            "expression": {"equals": [f"@{F}?['reemplazaRechazada']", True]},
            # CA-06.3 / RG-06.3: de la versión rechazada solo cambia Vigente
            "actions": {"Cerrar_version_anterior": actualizar("nut_SRV_ListaLegalizaciones", f"first({rech})?['Id']", [("Vigente", "'0'")], {})},
            "else": {"actions": {}},
        },
        "Hay_precarga": {
            "type": "If", "runAfter": ok("Hay_version_anterior"),
            "expression": {"not": {"equals": [f"@{b('precarga')}", None]}},
            "actions": {"Marcar_manifiesto": actualizar("nut_SRV_ListaManifiestos", f"{b('precarga')}?['Id']", [("Legalizado", "'1'")], {})},
            "else": {"actions": {}},
        },
    }

    compensar = {
        "Creadas_cabecera": http(items_de("nut_SRV_ListaLegalizaciones", "Id", f"concat('IdOrigen eq ''', {esc(id_origen)}, '''')")),
        "Creadas_lineas": http(items_de("nut_SRV_ListaLegalizacionLineas", "Id", f"concat('startswith(IdOrigen,''', {esc(id_origen)}, ''')')")),
        "Borrar_lineas": {"type": "Foreach", "foreach": "@coalesce(body('Creadas_lineas')?['value'], createArray())", "runAfter": ok("Creadas_lineas"),
                          "actions": {"Borrar_linea": http(
                              f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizacionLineas')}, ''')/items(', string(items('Borrar_lineas')?['Id']), ')')}}",
                              "POST", None, BORRAR)}},
        "Borrar_cabeceras": {"type": "Foreach", "foreach": "@coalesce(body('Creadas_cabecera')?['value'], createArray())", "runAfter": ok("Creadas_cabecera"),
                             "actions": {"Borrar_cabecera": http(
                                 f"@{{concat('_api/web/lists(guid''', {P('nut_SRV_ListaLegalizaciones')}, ''')/items(', string(items('Borrar_cabeceras')?['Id']), ')')}}",
                                 "POST", None, BORRAR)}},
    }

    errores_join = "join(body('Errores'), decodeUriComponent('%0A'))"
    rechazar = {
        "Evento_rechazo": crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", d("ciudad"), [
            ("Title", "'ENVIO_RECHAZADO_VALIDACION'"),
            ("IdOrigen", f"concat({id_origen}, '-RECHAZO-', workflow()?['run']?['name'])"),
            ("Manifiesto", m), ("Ciudad", d("ciudad")), ("TipoLinea", "'EVENTO'"), ("Componente", "'AUDITORIA'"),
            ("AfectaBalance", "'NO'"), ("Accion", "'ENVIO_RECHAZADO_VALIDACION'"), ("FechaEvento", ahora),
            ("Actor", correo), ("IdOrigenEnvio", id_origen), ("CedulaEnvio", b("cedula")),
            ("MotivosValidacion", errores_join), ("Atendido", "'0'")], {}),
        "Responder_rechazo": respuesta({"estado": "RECHAZADA", "legalizacionId": "", "version": "", "motivos": f"@{{{errores_join}}}",
                                        "avisos": "", "comprobantes": "0", "calculo": ""},
                                       {"Evento_rechazo": ["Succeeded", "Failed"]}),
        # CA-17.2: correo al líder de auditoría de la ciudad (sin cédula ni valores; los motivos no los llevan)
        "Aviso_rechazo": enviar_correo(
            auditores,
            f"concat('Envío rechazado por validación · manifiesto ', string(coalesce({m}, '')))",
            "concat('<p>La validación rechazó un envío de la app de captura. No se creó la legalización; "
            "el conductor ya vio los motivos en la app.</p><ul>', "
            f"'<li>Ciudad: ', coalesce({d('ciudad')}, 'sin ciudad'), '</li>', "
            f"'<li>Manifiesto: ', string(coalesce({m}, '')), '</li>', "
            f"'<li>Cuenta del vehículo: ', {correo}, '</li>', "
            f"'<li>Fecha: ', {ahora}, '</li>', "
            f"'<li>IdOrigen: ', {id_origen}, '</li></ul><p>Motivos (tipo de detalle y fila):</p><ul><li>', "
            "join(body('Errores'), '</li><li>'), '</li></ul><p>Consulte la vista «Envíos rechazados por validación» "
            "de la lista de líneas.</p>')",
            ok("Responder_rechazo")),
    }

    aviso = f"@{{if(equals({b('precarga')}, null), 'Manifiesto sin precarga de Celuweb: valores digitados por el conductor', '')}}"
    valido = {
        "Lineas": {"type": "Select", "runAfter": {}, "inputs": {"from": detalles, "select": lineas_map}},
        "Aporte_contado": {"type": "Select", "runAfter": ok("Lineas"), "inputs": {"from": "@body('Lineas')", "select":
            "@if(and(equals(item()?['Componente'], 'CONTADO'), equals(item()?['AfectaBalance'], 'SUMA')), item()?['Valor'], "
            "if(equals(item()?['AfectaBalance'], 'RESTA'), mul(item()?['Valor'], -1), 0))"}},
        "Aporte_credito": {"type": "Select", "runAfter": ok("Aporte_contado"), "inputs": {"from": "@body('Lineas')", "select":
            "@if(and(equals(item()?['Componente'], 'CREDITO'), equals(item()?['AfectaBalance'], 'SUMA')), item()?['Valor'], 0)"}},
        "Totales": compose(totales, ok("Aporte_credito")),
        "Calculo": compose(calculo, ok("Totales")),
        "Registrar": {"type": "Scope", "runAfter": ok("Calculo"), "actions": registrar},
        "Responder_registro": respuesta({
            "estado": "REGISTRADA", "legalizacionId": f"@{{{id_cab}}}", "version": f"@{{string({F}?['version'])}}", "motivos": "",
            "avisos": aviso, "comprobantes": "@{string(length(body('Con_comprobante')))}", "calculo": f"@{{string({K})}}"},
            ok("Registrar")),
        # CA-17.4: los rechazos pendientes del mismo manifiesto quedan atendidos con la legalización resultante
        "Rechazos_previos": http(items_de("nut_SRV_ListaLegalizacionLineas", "Id",
                                          f"concat('Accion eq ''ENVIO_RECHAZADO_VALIDACION'' and Atendido eq 0 and Manifiesto eq ''', {esc(m)}, '''')"),
                                 run_after=ok("Responder_registro")),
        "Marcar_atendidos": {"type": "Foreach", "foreach": "@coalesce(body('Rechazos_previos')?['value'], createArray())",
                             "runAfter": ok("Rechazos_previos"),
                             "actions": {"Marcar_atendido": actualizar("nut_SRV_ListaLegalizacionLineas", "items('Marcar_atendidos')?['Id']",
                                                                       [("Atendido", "'1'"), ("LegalizacionResultante", f"string({id_cab})")], {})}},
        "Compensar": {"type": "Scope", "runAfter": {"Registrar": ["Failed", "TimedOut"]}, "actions": compensar},
        # CA-02.8: el error queda en la bitácora. El IdOrigen no empieza por el del envío para que la
        # compensación de un reproceso no lo borre; el envío queda en IdOrigenEnvio.
        "Evento_error": crear_en_carpeta("nut_SRV_ListaLegalizacionLineas", "Leer_carpeta_lineas", d("ciudad"), [
            ("Title", "'ERROR_PROCESO'"),
            ("IdOrigen", "concat('ERROR-', workflow()?['run']?['name'])"),
            ("Manifiesto", m), ("Ciudad", d("ciudad")), ("TipoLinea", "'EVENTO'"), ("Componente", "'AUDITORIA'"),
            ("AfectaBalance", "'NO'"), ("Accion", "'ERROR_PROCESO'"), ("FechaEvento", ahora),
            ("IdOrigenEnvio", id_origen), ("CedulaEnvio", b("cedula")),
            ("MotivosValidacion", "concat('Registro compensado. Ejecución ', workflow()?['run']?['name'])")],
            # H-13-01: la compensación se salta cuando el registro sale bien; solo se escribe si corrió
            {"Compensar": ["Succeeded", "Failed"]}),
        "Responder_error": respuesta({
            "estado": "ERROR", "legalizacionId": "", "version": "",
            "motivos": "@{concat('No se pudo registrar. Soporte: ejecución ', workflow()?['run']?['name'])}",
            "avisos": "", "comprobantes": "0", "calculo": ""}, {"Evento_error": ["Succeeded", "Failed"]}),
        # Relevo 5 / CA-17.5: aviso a soporte con el número de ejecución (sin datos personales)
        "Aviso_soporte": enviar_correo(
            P("nut_SRV_CorreoSoporte"),
            f"concat('Error al registrar legalización · manifiesto ', string(coalesce({m}, '')))",
            "concat('<p>«Flow - Servicios - Registrar Legalizacion» no pudo registrar un envío y compensó lo creado.</p>"
            "<ul><li>Ejecución: ', workflow()?['run']?['name'], '</li>', "
            f"'<li>Ciudad: ', coalesce({d('ciudad')}, 'sin ciudad'), '</li><li>Fecha: ', {ahora}, '</li></ul>"
            "<p>Revise el historial de ejecuciones del flujo.</p>')",
            ok("Responder_error")),
        "Terminar_con_error": {"type": "Terminate", "runAfter": {"Aviso_soporte": ["Succeeded", "Failed"]},
                               "inputs": {"runStatus": "Failed", "runError": {"code": "RegistroFallido", "message": "Se compensó el registro"}}},
    }

    acciones = {
        "Contrato": compose("@json(triggerBody()?['text'])", {}),
        "Leer": {"type": "Scope", "runAfter": ok("Contrato"), "actions": leer},
        "Ya_registrada": {
            "type": "If", "runAfter": ok("Leer"),
            "expression": {"greater": ["@length(coalesce(body('Leer_por_IdOrigen')?['value'], createArray()))", 0]},
            "actions": {
                "Responder_existente": respuesta({
                    "estado": "REGISTRADA", "legalizacionId": "@{first(body('Leer_por_IdOrigen')?['value'])?['Id']}",
                    "version": "@{first(body('Leer_por_IdOrigen')?['value'])?['Version']}", "motivos": "",
                    "avisos": "Envío ya registrado (reproceso)", "comprobantes": "0", "calculo": ""}, {}),
                "Terminar_reproceso": {"type": "Terminate", "runAfter": ok("Responder_existente"), "inputs": {"runStatus": "Succeeded"}},
            },
            "else": {"actions": {}},
        },
        "Base": compose(base, ok("Ya_registrada")),
        "Derivados": compose(derivados, ok("Base")),
        "Tipos": {"type": "Select", "runAfter": ok("Derivados"),
                  "inputs": {"from": detalles, "select": "@coalesce(item()?['tipoLinea'], '')"}},
        "Con_comprobante": {"type": "Query", "runAfter": ok("Tipos"),
                            "inputs": {"from": detalles, "where": "@not(empty(item()?['comprobante']))"}},
        "Errores_generales": compose(generales, ok("Con_comprobante")),
    }
    anterior = "Errores_generales"
    for nombre, expr in selects_fila.items():
        acciones[nombre] = {"type": "Select", "runAfter": ok(anterior), "inputs": {"from": detalles, "select": expr}}
        anterior = nombre
    juntar_filas = ", ".join(f"join(body('{n}'), '')" for n in selects_fila)
    acciones |= {
        "Errores_topes": compose(topes, ok(anterior)),
        "Errores": {"type": "Query", "runAfter": ok("Errores_topes"), "inputs": {
            "from": f"@split(concat(outputs('Errores_generales'), {juntar_filas}, outputs('Errores_topes')), '|')",
            "where": "@not(empty(item()))"}},
        "Es_valido": {"type": "If", "runAfter": ok("Errores"), "expression": {"equals": ["@length(body('Errores'))", 0]},
                      "actions": valido, "else": {"actions": rechazar}},
    }

    # CA-17.6: envíos de la misma cédula en el día (recibidos + rechazados) contra nut_SRV_MaxEnviosDiaCedula; solo avisa
    tz = P("nut_SRV_ZonaHoraria")
    ced = f"string(coalesce({b('cedula')}, ''))"
    inicio_dia = f"formatDateTime(convertToUtc(startOfDay(convertFromUtc(utcNow(), {tz})), {tz}), 'yyyy-MM-ddTHH:mm:ssZ')"
    enmascarada = f"concat('******', substring({ced}, max(sub(length({ced}), 3), 0), min(length({ced}), 3)))"
    acciones |= {
        "Control_cedula": {"type": "If", "runAfter": {"Es_valido": ["Succeeded", "Failed"]},
                           "expression": {"not": {"equals": [f"@{ced}", ""]}},
                           "actions": {
            "Envios_cedula": http(items_de("nut_SRV_ListaLegalizacionLineas", "Accion",
                                           f"concat('CedulaEnvio eq ''', {esc(ced)}, ''' and FechaEvento ge datetime''', {inicio_dia}, '''')", 500)),
            "Envios_dia": {"type": "Query", "runAfter": ok("Envios_cedula"), "inputs": {
                "from": "@coalesce(body('Envios_cedula')?['value'], createArray())",
                "where": "@contains(createArray('ENVIO_RECIBIDO', 'ENVIO_RECHAZADO_VALIDACION'), string(item()?['Accion']))"}},
            "Supera_maximo": {"type": "If", "runAfter": ok("Envios_dia"),
                              "expression": {"greater": ["@length(body('Envios_dia'))", f"@int({P('nut_SRV_MaxEnviosDiaCedula')})"]},
                              "actions": {"Aviso_cedula": enviar_correo(
                                  auditores,
                                  f"concat('Alerta: envíos repetidos de una cédula · ', coalesce({d('ciudad')}, 'sin ciudad'))",
                                  "concat('<p>Una misma cédula superó hoy el máximo de envíos por día (', "
                                  f"string({P('nut_SRV_MaxEnviosDiaCedula')}), '). El envío no se bloqueó.</p><ul>', "
                                  f"'<li>Cédula: ', {enmascarada}, '</li>', "
                                  "'<li>Envíos hoy: ', string(length(body('Envios_dia'))), '</li>', "
                                  f"'<li>Cuenta del vehículo: ', {correo}, '</li>', "
                                  f"'<li>Último manifiesto: ', string(coalesce({m}, '')), '</li></ul>')", {})},
                              "else": {"actions": {}}},
        }, "else": {"actions": {}}},
        # CA-17.5: si falló la bitácora o un aviso (ya con reintentos), la ejecución queda en error en el historial
        "Fallo_de_aviso": {"type": "If", "runAfter": {"Control_cedula": ["Succeeded", "Failed", "Skipped"]},
                           "expression": {"or": [{"equals": [f"@actions('{a}')?['status']", "Failed"]}
                                                 for a in ("Evento_rechazo", "Aviso_rechazo", "Marcar_atendidos", "Control_cedula")]},
                           "actions": {"Terminar_aviso_fallido": {"type": "Terminate", "runAfter": {}, "inputs": {
                               "runStatus": "Failed", "runError": {"code": "AvisoFallido",
                                                                    "message": "Falló la bitácora o un correo de aviso (HU-17)"}}}},
                           "else": {"actions": {}}},
    }

    disparador = {"manual": {"type": "Request", "kind": "Button", "inputs": {"schema": {
        "type": "object", "required": ["text"],
        "properties": {
            "text": {"title": "contrato", "type": "string", "x-ms-dynamically-added": True, "description": "JSON del contrato v1.3", "x-ms-content-hint": "TEXT"},
            "text_1": {"title": "correoCuenta", "type": "string", "x-ms-dynamically-added": True, "description": "Cuenta que registra", "x-ms-content-hint": "TEXT"},
            "text_2": {"title": "ciudad", "type": "string", "x-ms-dynamically-added": True, "description": "Ciudad del vehículo (vacía = se deriva, D-27)", "x-ms-content-hint": "TEXT"},
            "text_3": {"title": "canal", "type": "string", "x-ms-dynamically-added": True, "description": "APP_CAPTURA, PRUEBA_CONTRATO…", "x-ms-content-hint": "TEXT"},
            "text_4": {"title": "ciudadesCuenta", "type": "string", "x-ms-dynamically-added": True,
                       "description": "Ciudades de la cuenta separadas por ';' (permisos en Auxiliares; hija 12)", "x-ms-content-hint": "TEXT"},
        }}}}}
    return definicion(disparador, acciones, outlook=True)


def flujo_prueba(id_registrar: str) -> dict:
    caso = "items('Cada_caso')"
    esperado = f"{caso}?['esperado']"
    calc = "json(coalesce(body('Ejecutar_Registrar')?['calculo'], '{}'))"

    def igual_num(campo):
        return f"equals(string(float(coalesce({calc}?['{campo}'], 0))), string(float(coalesce({esperado}?['calculo']?['{campo}'], 0))))"

    calculo_ok = ("@if(equals(" + esperado + "?['valido'], false), true, and(" + ", ".join([
        f"equals({calc}?['ResultadoContado'], {esperado}?['calculo']?['ResultadoContado'])",
        f"equals({calc}?['ResultadoCredito'], {esperado}?['calculo']?['ResultadoCredito'])",
        f"equals({calc}?['FueraTolerancia'], {esperado}?['calculo']?['FueraTolerancia'])",
        igual_num("DiferenciaContado"), igual_num("DiferenciaCredito"),
        igual_num("TotalLegalizadoContado"), igual_num("TotalLegalizadoCredito"),  # HU-05 (CA-05.1, CA-05.2)
    ]) + "))")
    obtenidos = "body('Motivos_obtenidos')"
    esperados = f"coalesce({esperado}?['errores'], createArray())"
    acciones = {
        "Resultados": {"type": "InitializeVariable", "runAfter": {},
                       "inputs": {"variables": [{"name": "arr_Resultados", "type": "array", "value": []}]}},
        "Casos": compose("@json(base64ToString(triggerBody()?['file']?['contentBytes']))", ok("Resultados")),
        "Cada_caso": {"type": "Foreach", "foreach": "@outputs('Casos')?['casos']", "runAfter": ok("Casos"),
                      "runtimeConfiguration": {"concurrency": {"repetitions": 1}},
                      "actions": {
                          "Contrato_del_caso": compose(f"@setProperty({caso}?['contrato'], 'idOrigen', guid())", {}),
                          # HU-06: simula el dictamen de rechazo del auditor (HU-08 aún no existe) sobre la versión vigente
                          "Preparar_rechazo": {"type": "If", "runAfter": ok("Contrato_del_caso"),
                                               "expression": {"not": {"equals": [f"@coalesce({caso}?['rechazarVigenteAntes'], '')", ""]}},
                                               "actions": {
                              "Vigente_a_rechazar": http(items_de("nut_SRV_ListaLegalizaciones", "Id",
                                                                  f"concat('Manifiesto eq ''', {caso}?['contrato']?['cabecera']?['manifiesto'], ''' and Vigente eq 1')")),
                              "Rechazar_vigente": {"type": "Foreach", "runAfter": ok("Vigente_a_rechazar"),
                                                   "foreach": "@coalesce(body('Vigente_a_rechazar')?['value'], createArray())",
                                                   "actions": {"Rechazar": actualizar("nut_SRV_ListaLegalizaciones", "items('Rechazar_vigente')?['Id']",
                                                                                      [("Estado", "'RECHAZADO'"),
                                                                                       ("ComentarioAuditor", f"{caso}?['rechazarVigenteAntes']")], {})}},
                          }, "else": {"actions": {}}},
                          # HU-06 (CA-06.6): segundo envío del mismo manifiesto en paralelo con el principal
                          "Envio_simultaneo": {"type": "If", "runAfter": ok("Preparar_rechazo"),
                                               "expression": {"equals": [f"@coalesce({caso}?['simultaneo'], false)", True]},
                                               "actions": {"Ejecutar_Registrar_2": {
                              "type": "Workflow", "runAfter": {},
                              "inputs": {"host": {"workflowReferenceName": id_registrar},
                                         "body": {"text": "@{string(setProperty(outputs('Contrato_del_caso'), 'idOrigen', guid()))}", "text_1": "",
                                                  "text_2": f"@{{coalesce({caso}?['ciudad'], '')}}", "text_3": "PRUEBA_CONTRATO",
                                                  "text_4": f"@{{coalesce({caso}?['ciudadesCuenta'], '')}}"}}}},
                                               "else": {"actions": {}}},
                          "Ejecutar_Registrar": {"type": "Workflow", "runAfter": ok("Preparar_rechazo"),
                                                 "inputs": {"host": {"workflowReferenceName": id_registrar},
                                                            "body": {"text": "@{string(outputs('Contrato_del_caso'))}", "text_1": "",
                                                                     "text_2": f"@{{coalesce({caso}?['ciudad'], '')}}", "text_3": "PRUEBA_CONTRATO",
                                                                     "text_4": f"@{{coalesce({caso}?['ciudadesCuenta'], '')}}"}}},
                          "Motivos_obtenidos": {"type": "Query", "runAfter": {"Ejecutar_Registrar": ["Succeeded", "Failed"],
                                                                             "Envio_simultaneo": ["Succeeded", "Failed", "Skipped"]},
                                                "inputs": {"from": "@split(coalesce(body('Ejecutar_Registrar')?['motivos'], ''), decodeUriComponent('%0A'))",
                                                           "where": "@not(empty(item()))"}},
                          "Comparar": compose({
                              "estadoOk": f"@equals(equals(body('Ejecutar_Registrar')?['estado'], 'REGISTRADA'), {esperado}?['valido'])",
                              "motivosOk": (f"@and(equals(length({obtenidos}), length({esperados})), "
                                            f"equals(length(intersection({obtenidos}, {esperados})), length({esperados})))"),
                              "calculoOk": calculo_ok}, ok("Motivos_obtenidos")),
                          "Anotar": {"type": "AppendToArrayVariable", "runAfter": ok("Comparar"), "inputs": {"name": "arr_Resultados", "value": {
                              "caso": f"@{caso}?['nombre']",
                              "ok": "@and(outputs('Comparar')?['estadoOk'], outputs('Comparar')?['motivosOk'], outputs('Comparar')?['calculoOk'])",
                              "estado": "@body('Ejecutar_Registrar')?['estado']",
                              "version": "@body('Ejecutar_Registrar')?['version']",
                              "versionSimultaneo": "@body('Ejecutar_Registrar_2')?['version']",
                              "motivosObtenidos": f"@{obtenidos}", "motivosEsperados": f"@{esperados}",
                              "calculo": "@body('Ejecutar_Registrar')?['calculo']"}}},
                          "Anotar_fallo": {"type": "AppendToArrayVariable", "runAfter": {"Ejecutar_Registrar": ["Failed", "TimedOut"]},
                                           "inputs": {"name": "arr_Resultados", "value": {
                                               "caso": f"@{caso}?['nombre']", "ok": False, "estado": "FALLO_FLUJO",
                                               "detalle": "@{take(string(body('Ejecutar_Registrar')), 600)}"}}},
                      }},
        "Fallidos": {"type": "Query", "runAfter": {"Cada_caso": ["Succeeded", "Failed"]},
                     "inputs": {"from": "@variables('arr_Resultados')", "where": "@equals(item()?['ok'], false)"}},
        # H-13-01: ningún caso de la corrida debe dejar un evento ERROR_PROCESO (Registrar sigue tras responder)
        "Esperar_cierre": {"type": "Wait", "runAfter": ok("Fallidos"), "inputs": {"interval": {"count": 1, "unit": "Minute"}}},
        "Errores_proceso": http(items_de("nut_SRV_ListaLegalizacionLineas", "Id,IdOrigenEnvio",
                                         "concat('Accion eq ''ERROR_PROCESO'' and Created ge datetime''', formatDateTime(trigger()?['startTime'], 'yyyy-MM-ddTHH:mm:ssZ'), '''')", 500),
                                run_after=ok("Esperar_cierre")),
        "Resumen": compose({"total": "@length(variables('arr_Resultados'))",
                            "fallidos": "@add(length(body('Fallidos')), length(coalesce(body('Errores_proceso')?['value'], createArray())))",
                            "detalleFallidos": "@body('Fallidos')",
                            "eventosErrorProceso": "@coalesce(body('Errores_proceso')?['value'], createArray())"}, ok("Errores_proceso")),
    }
    disparador = {"manual": {"type": "Request", "kind": "Button", "inputs": {"schema": {
        "type": "object", "required": ["file"],
        "properties": {"file": {"title": "Archivo de casos", "type": "object", "x-ms-dynamically-added": True,
                                "description": "3-Desarrollo/contrato/casos-prueba-flujo.json", "x-ms-content-hint": "FILE",
                                "properties": {"name": {"type": "string"}, "contentBytes": {"type": "string", "format": "byte"}}}}}}}}
    return definicion(disparador, acciones)  # variables: Preparar_rechazo lee y escribe Legalizaciones


LIMITE_EXPRESION = 8192


def verificar_longitud(nodo, ruta: str = "") -> None:
    """Falla al compilar si una expresión supera el límite de Power Automate (8.192 caracteres)."""
    if isinstance(nodo, dict):
        for k, v in nodo.items():
            verificar_longitud(v, f"{ruta}/{k}")
    elif isinstance(nodo, list):
        for i, v in enumerate(nodo):
            verificar_longitud(v, f"{ruta}[{i}]")
    elif isinstance(nodo, str) and nodo.startswith("@") and len(nodo) > LIMITE_EXPRESION:
        raise ValueError(f"Expresión de {len(nodo)} caracteres (> {LIMITE_EXPRESION}) en {ruta}")


def definicion(disparador: dict, acciones: dict, variables: bool = True, outlook: bool = False,
               extra: dict | None = None) -> dict:
    """extra: variables nut_SRV_* adicionales {nombre: tipo} solo para este flujo (no cambia los demás)."""
    verificar_longitud(acciones)
    parametros = {"$connections": {"defaultValue": {}, "type": "Object"},
                  "$authentication": {"defaultValue": {}, "type": "SecureObject"}}
    if variables:
        for n, tipo in (VARIABLES | (extra or {})).items():
            defecto = {"String": "", "Int": 0, "Bool": False, "Object": {}}[tipo]
            parametros[f"{n} ({n})"] = {"defaultValue": defecto, "type": tipo, "metadata": {"schemaName": n}}
    return {
        "properties": {
            "connectionReferences": {"shared_sharepointonline": {
                "runtimeSource": "embedded", "connection": {"connectionReferenceLogicalName": "nut_srv_sharepoint"},
                "api": {"name": "shared_sharepointonline"}}} | ({"shared_office365": {
                "runtimeSource": "embedded", "connection": {"connectionReferenceLogicalName": "nut_srv_outlook"},
                "api": {"name": "shared_office365"}}} if outlook else {}),
            "definition": {
                "$schema": "https://schema.management.azure.com/providers/Microsoft.Logic/schemas/2016-06-01/workflowdefinition.json#",
                "contentVersion": "1.0.0.0", "parameters": parametros, "triggers": disparador, "actions": acciones},
            "templateName": None},
        "schemaVersion": "1.0.0.0"}
