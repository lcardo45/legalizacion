"""
Reglas de validación y balance de la legalización (implementación de referencia).

Para qué sirve:
- Es la especificación ejecutable de HU-02, HU-03, HU-04, HU-05 y HU-18 (y D-25, precarga Celuweb).
- El flujo «Flow - Servicios - Registrar Legalizacion» debe dar EXACTAMENTE el mismo resultado
  (errores, totales, diferencias, marcas) para los mismos datos: los casos de prueba del flujo se
  generan y se comparan contra esta función.
- La vista previa de la app de captura (CA-01.5) usa las mismas fórmulas de balance.

No se despliega en ningún entorno: no es parte de la solución de Power Platform.
Solo librería estándar de Python.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation

# ---------------------------------------------------------------------------
# Catálogos fijos (Definición v1.4 y Modelo físico v1.2)
# ---------------------------------------------------------------------------
BILLETES = {100000, 50000, 20000, 10000, 5000, 2000, 1000}
MONEDAS = {1000, 500, 200, 100, 50}

# Detalles de contado: efecto sobre el balance de contado (RN-02)
CONTADO_SUMA = {
    "EFECTIVO", "DEVOLUCION", "CONSIGNACION", "RETENCION", "NOTA_CREDITO",
    "DESASIGNADO", "FALTANTE_SK", "DOC_CONTADO_ESPECIAL",
}
CONTADO_RESTA = {"SOBRANTE_DINERO"}
CONTADO_INFORMATIVO = {"CONTROL_10M", "SOBRANTE_MERCANCIA"}  # no afectan balance (RN-15, RN-18)
TIPOS_CONTADO = CONTADO_SUMA | CONTADO_RESTA | {"CONTROL_10M"}

# Componentes de crédito (RN-03, CA-04.4)
CREDITO_SUMA = {"CREDITO_SOPORTADO", "DEVOLUCION_CREDITO_BUENA", "DESASIGNADO_CREDITO"}
CREDITO_INFORMATIVO = {"DEVOLUCION_CREDITO_MALA", "FALTANTE_CREDITO"}
COMPONENTES_CREDITO = CREDITO_SUMA | CREDITO_INFORMATIVO

# Filas que admiten comprobante de pago (D-23, CA-01.11, CA-18.1)
TIPOS_CON_COMPROBANTE = {"CONSIGNACION", "CREDITO"}
EXTENSIONES_COMPROBANTE = {".jpg", ".jpeg", ".png", ".pdf"}

TIPOS_LINEA_VALIDOS = TIPOS_CONTADO | {"SOBRANTE_MERCANCIA", "CREDITO"}


@dataclass
class Configuracion:
    """Valores que en Power Platform vienen de variables de entorno nut_SRV_* (nunca literales)."""
    tolerancia_cop: Decimal = Decimal("1000")                 # nut_SRV_ToleranciaCOP
    umbral_control_efectivo: Decimal = Decimal("10000000")    # nut_SRV_UmbralControlEfectivoCOP
    ciudades_habilitadas: tuple = ("Cali",)                   # nut_SRV_CiudadesHabilitadas
    max_filas_detalle: dict = field(default_factory=lambda: {})  # nut_SRV_MaxFilasDetalle (vacío = sin tope)
    max_comprobantes: int = 10                                # nut_SRV_MaxComprobantes
    max_tamano_comprobante_mb: Decimal = Decimal("5")         # nut_SRV_MaxTamanoComprobanteMB
    version_contrato: str = "1.3"                             # nut_SRV_VersionContrato
    exigir_precarga: bool = False                             # nut_SRV_ExigirPrecargaCeluweb (D-27: recomendado True con cuenta genérica)


@dataclass
class Catalogos:
    """Lo que el flujo lee de SharePoint antes de validar."""
    auxiliares_activos: dict   # cedula -> {"nombre":..., "ciudad":...}
    rutas: dict                # nombre ruta -> {"ciudad":..., "activa": bool}
    tipos_consignacion: set    # opciones vigentes de la columna TipoConsignacion
    # D-25: manifiestos precargados desde Celuweb.
    # manifiesto -> {"contado":..., "credito":..., "placa":..., "ciudad":...}
    manifiestos_celuweb: dict = field(default_factory=dict)


@dataclass
class Contexto:
    """Lo que el flujo toma de la invocación, no de la app (D-20, D-22, D-27).
    ciudad_vehiculo: ciudad del grupo de la cuenta que invoca. None cuando la cuenta genérica es
    nacional (D-27): la ciudad se toma entonces del manifiesto Celuweb o, si no hay, del conductor.
    ciudades_cuenta: ciudades habilitadas cuya carpeta de Auxiliares lee la cuenta (permisos efectivos,
    D-32). La ciudad deducida debe estar entre ellas (hija 12). None = sin restricción (pruebas de contrato
    que no simulan una cuenta)."""
    cuenta_en_grupo_vehiculos: bool
    ciudad_vehiculo: str | None
    ciudades_cuenta: tuple | None = None


# ---------------------------------------------------------------------------
# Utilidades
# ---------------------------------------------------------------------------
def _dec(v) -> Decimal | None:
    if v is None or v == "":
        return None
    try:
        return Decimal(str(v))
    except (InvalidOperation, ValueError):
        return None


def _es_entero(v) -> bool:
    d = _dec(v)
    return d is not None and d == d.to_integral_value()


def _vacio(v) -> bool:
    return v is None or (isinstance(v, str) and v.strip() == "")


def _resultado(diferencia: Decimal) -> str:
    if diferencia == 0:
        return "CUADRADO"
    return "SOBRA" if diferencia > 0 else "FALTA"


# ---------------------------------------------------------------------------
# Validación por fila
# ---------------------------------------------------------------------------
def _validar_fila(d: dict, cfg: Configuracion, cat: Catalogos, control10m: str | None) -> list[str]:
    t = d.get("tipoLinea")
    errores: list[str] = []
    valor = _dec(d.get("valor"))

    def req(campo, nombre):
        if _vacio(d.get(campo)):
            errores.append(f"falta {nombre}")

    def valor_positivo():
        if valor is None or valor <= 0:
            errores.append("el valor debe ser mayor que 0")

    if t == "EFECTIVO":
        den = _dec(d.get("denominacion"))
        tipo_den = d.get("tipoDenominacion")
        validas = BILLETES if tipo_den == "BILLETE" else MONEDAS if tipo_den == "MONEDA" else set()
        if den is None or int(den) not in validas or den != den.to_integral_value():
            errores.append("denominación no válida")
        cant = _dec(d.get("cantidad"))
        if cant is None or cant < 0 or cant != cant.to_integral_value():
            errores.append("la cantidad debe ser un entero mayor o igual a 0")
    elif t == "DEVOLUCION":
        req("codigoCliente", "el código de cliente")
        if d.get("estadoMercancia") not in ("BUENO", "MAL"):
            errores.append("el estado de mercancía debe ser BUENO o MAL")
        valor_positivo()
    elif t == "CONSIGNACION":
        req("codigoCliente", "el código de cliente")
        if d.get("tipoConsignacion") not in cat.tipos_consignacion:
            errores.append("tipo de consignación no válido")
        valor_positivo()
    elif t in ("RETENCION", "DESASIGNADO"):
        req("codigoCliente", "el código de cliente")
        valor_positivo()
    elif t == "NOTA_CREDITO":
        req("codigoCliente", "el código de cliente")
        req("factura", "la factura")
        valor_positivo()
    elif t == "FALTANTE_SK":
        req("codigoCliente", "el código de cliente")
        req("numeroSK", "el número SK")
        valor_positivo()
    elif t in ("SOBRANTE_DINERO", "DOC_CONTADO_ESPECIAL"):
        req("codigoCliente", "el código de cliente")
        req("factura", "la factura")
        valor_positivo()
    elif t == "CONTROL_10M":
        if control10m == "SI":
            req("codigoCliente", "el código de cliente")
            req("nombreCliente", "el nombre del cliente")
            if valor is None or valor < cfg.umbral_control_efectivo:
                errores.append("el monto es menor que el umbral del control de efectivo")
    elif t == "SOBRANTE_MERCANCIA":
        req("referencia", "la referencia")
        if not _es_entero(d.get("cantidad")) or _dec(d.get("cantidad")) < 0:
            errores.append("la cantidad debe ser un entero")
    elif t == "CREDITO":
        if d.get("tipoComponenteCredito") not in COMPONENTES_CREDITO:
            errores.append("tipo de componente de crédito no válido")
        req("codigoCliente", "el código de cliente")
        req("factura", "la factura de referencia")
        if valor is None or valor < 0:
            errores.append("el valor no puede ser negativo")
    else:
        errores.append("tipo de detalle no válido")
    return errores


def _validar_comprobante(d: dict, cfg: Configuracion) -> bool:
    c = d.get("comprobante")
    if not c:
        return True
    if d.get("tipoLinea") not in TIPOS_CON_COMPROBANTE:
        return False
    nombre = (c.get("nombreArchivo") or "").lower()
    if not any(nombre.endswith(ext) for ext in EXTENSIONES_COMPROBANTE):
        return False
    tam = _dec(c.get("tamanoBytes"))
    if tam is None or tam <= 0 or tam > cfg.max_tamano_comprobante_mb * 1024 * 1024:
        return False
    return True


# ---------------------------------------------------------------------------
# Función principal
# ---------------------------------------------------------------------------
def validar_y_calcular(envio: dict, cfg: Configuracion, cat: Catalogos, ctx: Contexto) -> dict:
    """
    Devuelve:
      {"valido": bool, "errores": [str], "avisos": [str],
       "cabecera": {...campos calculados...}, "lineas": [{...TipoLinea, Componente, AfectaBalance, Valor...}]}
    Si "valido" es False el flujo NO crea legalización y registra el evento ENVIO_RECHAZADO_VALIDACION (HU-17)
    con todos los motivos (CA-03.8).
    """
    errores: list[str] = []
    avisos: list[str] = []
    cab = envio.get("cabecera", {})
    detalles = envio.get("detalles", [])

    # --- Identidad y ciudad (D-20, D-22) -----------------------------------
    if not ctx.cuenta_en_grupo_vehiculos:
        return {"valido": False, "errores": ["Cuenta no autorizada para registrar legalizaciones"],
                "avisos": [], "cabecera": {}, "lineas": []}
    if envio.get("versionContrato") != cfg.version_contrato:
        errores.append(f"Versión de contrato no soportada (se espera {cfg.version_contrato})")

    # --- Datos generales (HU-02) ------------------------------------------
    if _vacio(cab.get("fechaOperacion")):
        errores.append("Fecha de operación obligatoria")
    manifiesto = str(cab.get("manifiesto") or "")
    if not re.fullmatch(r"\d{9}", manifiesto):
        errores.append("El manifiesto debe tener 9 dígitos")

    cedula = str(cab.get("cedulaAuxiliar") or "")
    aux = cat.auxiliares_activos.get(cedula) if cedula.isdigit() else None
    precarga = cat.manifiestos_celuweb.get(manifiesto)

    # Ciudad (D-22, D-27): cuenta por ciudad > manifiesto Celuweb > conductor elegido
    ciudad = ctx.ciudad_vehiculo or (precarga or {}).get("ciudad") or (aux or {}).get("ciudad")
    if ciudad and ciudad not in cfg.ciudades_habilitadas:
        errores.append("La ciudad aún no está habilitada")
    # Hija 12: la ciudad deducida (manifiesto o conductor) debe ser una de las ciudades de la cuenta que envía
    if ctx.ciudades_cuenta is not None and ciudad and ciudad not in ctx.ciudades_cuenta:
        errores.append(f"La ciudad {ciudad} no corresponde a la cuenta que envía")

    if aux is None:
        errores.append("Cédula no corresponde a un auxiliar activo")
    elif aux.get("ciudad") != ciudad:
        errores.append("El conductor no pertenece a la ciudad del vehículo")

    # Placa (D-27): liga la legalización y sus comprobantes al vehículo
    placa_declarada = str(cab.get("placa") or "").strip().upper()
    if precarga is not None:
        placa = str(precarga.get("placa") or "").upper()
        if placa_declarada and placa and placa_declarada != placa:
            errores.append("La placa no coincide con el manifiesto en Celuweb")
    else:
        placa = placa_declarada
        if cfg.exigir_precarga and re.fullmatch(r"\d{9}", manifiesto):
            errores.append("El manifiesto no está cargado desde Celuweb")
    if not placa:
        errores.append("Placa obligatoria")

    ruta = cat.rutas.get(cab.get("ruta"))
    if ruta is None or not ruta.get("activa", True):
        errores.append("Ruta no autorizada")
    elif ruta.get("ciudad") != ciudad:
        errores.append("Ruta no autorizada para la ciudad")

    tipo_ruta = cab.get("tipoRuta")
    mixto = bool(cab.get("tieneCreditoMixto"))
    if tipo_ruta not in ("CONTADO", "CREDITO") or (tipo_ruta == "CREDITO" and mixto):
        errores.append("Tipo de ruta no válido")

    aplica_contado = tipo_ruta == "CONTADO"
    aplica_credito = tipo_ruta == "CREDITO" or (tipo_ruta == "CONTADO" and mixto)

    vm_contado = _dec(cab.get("valorManifiestoContado"))
    vm_credito = _dec(cab.get("valorManifiestoCredito"))
    if aplica_contado and (vm_contado is None or vm_contado <= 0):
        errores.append("El valor de manifiesto de contado debe ser mayor que 0")
    if aplica_credito and (vm_credito is None or vm_credito < 0):
        errores.append("El valor de manifiesto de crédito es obligatorio y no puede ser negativo")

    # --- Control de efectivo (CA-03.6) -------------------------------------
    control10m = cab.get("control10M")
    if aplica_contado:
        if control10m not in ("SI", "NO"):
            errores.append("La respuesta del control de recaudo en efectivo es obligatoria")
        elif control10m == "SI" and not any(d.get("tipoLinea") == "CONTROL_10M" for d in detalles):
            errores.append("El control de recaudo en efectivo es SI y no tiene detalle")
    else:
        control10m = "NO_APLICA"

    # --- Precarga Celuweb (D-25, propuesta: por confirmar con el dueño del proceso) ----
    origen_manifiesto = "MANUAL"
    if precarga is not None:
        origen_manifiesto = "CELUWEB"
        if aplica_contado and vm_contado is not None and _dec(precarga.get("contado")) != vm_contado:
            errores.append("El valor de manifiesto de contado no coincide con Celuweb")
        if aplica_credito and vm_credito is not None and _dec(precarga.get("credito")) != vm_credito:
            errores.append("El valor de manifiesto de crédito no coincide con Celuweb")
    elif not errores:
        avisos.append("Manifiesto sin precarga de Celuweb: valores digitados por el conductor")

    # --- Detalles (HU-03, HU-04, HU-18) -----------------------------------
    conteo: dict[str, int] = {}
    comprobantes = 0
    lineas = []
    total_contado = Decimal(0)
    total_credito = Decimal(0)

    for i, d in enumerate(detalles, start=1):
        t = d.get("tipoLinea")
        fila = d.get("numeroFila") or i
        conteo[t] = conteo.get(t, 0) + 1

        if t == "CREDITO" and not aplica_credito:
            errores.append(f"CREDITO fila {fila}: La ruta no tiene crédito habilitado")
            continue
        if t in TIPOS_CONTADO and not aplica_contado:
            errores.append(f"{t} fila {fila}: detalle de contado no permitido en una ruta de crédito")
            continue

        for e in _validar_fila(d, cfg, cat, control10m):
            errores.append(f"{t} fila {fila}: {e}")

        if d.get("comprobante"):
            comprobantes += 1
            if not _validar_comprobante(d, cfg):
                errores.append(f"Comprobante de pago no válido en la fila {fila}")

        # Cálculo de la línea
        if t == "EFECTIVO":
            den, cant = _dec(d.get("denominacion")), _dec(d.get("cantidad"))
            valor = (den * cant) if den is not None and cant is not None else Decimal(0)
        else:
            valor = _dec(d.get("valor")) or Decimal(0)

        if t in CONTADO_SUMA:
            componente, afecta = "CONTADO", "SUMA"
            total_contado += valor
        elif t in CONTADO_RESTA:
            componente, afecta = "CONTADO", "RESTA"
            total_contado -= valor
        elif t == "CREDITO":
            componente = "CREDITO"
            if d.get("tipoComponenteCredito") in CREDITO_SUMA:
                afecta = "SUMA"
                total_credito += valor
            else:
                afecta = "NO"
        else:  # CONTROL_10M, SOBRANTE_MERCANCIA
            componente, afecta = ("CONTADO" if t == "CONTROL_10M" else "TRANSVERSAL"), "NO"

        nombre_comprobante = None
        if d.get("comprobante"):
            ext = "." + (d["comprobante"].get("nombreArchivo") or "x.jpg").rsplit(".", 1)[-1].lower()
            nombre_comprobante = f"{manifiesto}_{placa}_{cedula}_{t}_{fila}{ext}"   # D-27
        lineas.append({
            "TipoLinea": t, "NumeroFila": fila, "Componente": componente, "AfectaBalance": afecta,
            "Valor": valor, "ComprobanteAdjunto": bool(d.get("comprobante")),
            "EstadoComprobante": "PENDIENTE" if d.get("comprobante") else None,
            "NombreComprobante": nombre_comprobante,
        })

    for t, n in conteo.items():
        tope = cfg.max_filas_detalle.get(t)
        if tope is not None and n > tope:
            errores.append(f"{t}: supera el máximo de {tope} filas")
    if comprobantes > cfg.max_comprobantes:
        errores.append("Llegó al máximo de comprobantes por legalización")

    if errores:
        return {"valido": False, "errores": errores, "avisos": avisos, "cabecera": {}, "lineas": []}

    # --- Balances y tolerancia (HU-05) ------------------------------------
    cabecera = {
        "Ciudad": ciudad, "Manifiesto": manifiesto, "Placa": placa, "TipoRuta": tipo_ruta,
        "TieneCreditoMixto": mixto, "Control10M": control10m, "OrigenManifiesto": origen_manifiesto,
        "Estado": "PENDIENTE", "Canal": envio.get("canal", "APP_CAPTURA"),
        "CedulaAuxiliar": cedula, "NombreConductor": aux["nombre"],
        "TotalLegalizadoContado": None, "DiferenciaContado": None, "ResultadoContado": "NO_APLICA",
        "TotalLegalizadoCredito": None, "DiferenciaCredito": None, "ResultadoCredito": "NO_APLICA",
        "FueraTolerancia": False,
    }
    if aplica_contado:
        dif = total_contado - vm_contado
        cabecera.update(TotalLegalizadoContado=total_contado, DiferenciaContado=dif,
                        ResultadoContado=_resultado(dif))
        if abs(dif) > cfg.tolerancia_cop:
            cabecera["FueraTolerancia"] = True
    if aplica_credito:
        dif = total_credito - vm_credito
        cabecera.update(TotalLegalizadoCredito=total_credito, DiferenciaCredito=dif,
                        ResultadoCredito=_resultado(dif))
        if abs(dif) > cfg.tolerancia_cop:
            cabecera["FueraTolerancia"] = True

    return {"valido": True, "errores": [], "avisos": avisos, "cabecera": cabecera, "lineas": lineas}
