"""Genera casos-prueba-flujo.json para «Flow - Servicios - Prueba Contrato Legalizacion».

El resultado esperado de cada caso lo calcula la referencia (reglas_legalizacion.py) con los MISMOS
catálogos sintéticos que se cargaron en SharePoint (datos-sinteticos/*.csv y generar_solicitudes.py) y
la configuración de las variables de DEV. Si el flujo y la referencia difieren, el caso falla.

Uso:  python -I 3-Desarrollo/contrato/generar_casos.py
"""
from __future__ import annotations

import base64
import copy
import csv
import json
import sys
from decimal import Decimal
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
sys.path.insert(0, str(RAIZ / "3-Desarrollo" / "reglas"))
sys.path.insert(0, str(RAIZ / "3-Desarrollo" / "sharepoint"))
from reglas_legalizacion import Catalogos, Configuracion, Contexto, validar_y_calcular  # noqa: E402
from generar_solicitudes import OPCIONES_DEV  # noqa: E402

SINTETICOS = RAIZ / "3-Desarrollo" / "sharepoint" / "datos-sinteticos"
COMPROBANTE = base64.b64encode(b"COMPROBANTE SINTETICO DE PRUEBA").decode()


def catalogos() -> Catalogos:
    with open(SINTETICOS / "auxiliares.csv", encoding="utf-8") as f:
        aux = {r["Documento"]: {"nombre": r["Title"], "ciudad": r["Ciudad"]} for r in csv.DictReader(f) if r["Activo"] == "1"}
    with open(SINTETICOS / "manifiestos.csv", encoding="utf-8") as f:
        man = {r["Title"]: {"contado": r["ValorContado"], "credito": r["ValorCredito"], "placa": r["Placa"], "ciudad": r["Ciudad"]}
               for r in csv.DictReader(f)}
    rutas = {"RUTA PRUEBA CALI 01": {"ciudad": "Cali", "activa": True}, "RUTA PRUEBA CALI 02": {"ciudad": "Cali", "activa": True},
             "RUTA PRUEBA BOGOTA 01": {"ciudad": "Bogotá", "activa": True}}
    # Datos sintéticos que la hija 11 cargó directo en el sitio DEV (no están en los CSV)
    for ciudad, clave in (("Medellín", "MEDELLIN"), ("Barranquilla", "BARRANQUILLA"), ("Cartagena", "CARTAGENA")):
        rutas[f"RUTA PRUEBA {clave} 01"] = {"ciudad": ciudad, "activa": True}
    aux.setdefault("900000301", {"nombre": "Conductor Sintético Barranquilla", "ciudad": "Barranquilla"})
    aux.setdefault("900000401", {"nombre": "Conductor Sintético Cartagena", "ciudad": "Cartagena"})
    man.setdefault("730205201", {"contado": "1200000", "credito": "600000", "placa": "SIN201", "ciudad": "Medellín"})
    man.setdefault("730205101", {"contado": "1800000", "credito": "0", "placa": "SIN101", "ciudad": "Bogotá"})
    man.setdefault("730205302", {"contado": "900000", "credito": "400000", "placa": "SIN302", "ciudad": "Barranquilla"})
    man.setdefault("730205401", {"contado": "700000", "credito": "0", "placa": "SIN401", "ciudad": "Cartagena"})
    return Catalogos(auxiliares_activos=aux, rutas=rutas, tipos_consignacion=set(OPCIONES_DEV["TipoConsignacion"]),
                     manifiestos_celuweb=man)


def base() -> dict:
    e = json.loads((AQUI / "ejemplo-contado-mixto.json").read_text(encoding="utf-8"))
    for dt in e["detalles"]:
        if dt.get("comprobante"):
            dt["comprobante"]["contenidoBase64"] = COMPROBANTE
    return e


def con(cab=None, detalles=None, quitar=(), agregar=()) -> dict:
    e = base()
    e["cabecera"].update(cab or {})
    if detalles is not None:
        e["detalles"] = detalles
    e["detalles"] = [x for i, x in enumerate(e["detalles"]) if i not in quitar] + list(agregar)
    return e


CREDITO_PURO = [
    {"tipoLinea": "CREDITO", "numeroFila": 1, "tipoComponenteCredito": "CREDITO_SOPORTADO", "codigoCliente": "C0004", "factura": "F-3001", "valor": 4000000,
     "comprobante": {"nombreArchivo": "soporte.pdf", "tamanoBytes": 90000, "contenidoBase64": COMPROBANTE}},
    {"tipoLinea": "CREDITO", "numeroFila": 2, "tipoComponenteCredito": "DESASIGNADO_CREDITO", "codigoCliente": "C0005", "factura": "F-3002", "valor": 100000},
]
CAB_CREDITO = {"manifiesto": "730205173", "placa": "SIN003", "tipoRuta": "CREDITO", "tieneCreditoMixto": False,
               "valorManifiestoContado": None, "valorManifiestoCredito": 4100000, "control10M": None}

# HU-03: una fila válida de cada detalle de contado. Contado = 555.500 (CONTROL_10M y SOBRANTE_MERCANCIA
# no suman; SOBRANTE_DINERO resta): si el flujo marcara mal AfectaBalance, la diferencia dejaría de ser 0.
CONTROL_OK = {"tipoLinea": "CONTROL_10M", "numeroFila": 1, "codigoCliente": "C0010", "nombreCliente": "Cliente Sintético Diez",
              "valor": 12000000}
CONTADO_COMPLETO = [
    {"tipoLinea": "EFECTIVO", "numeroFila": 1, "tipoDenominacion": "BILLETE", "denominacion": 100000, "cantidad": 3},
    {"tipoLinea": "EFECTIVO", "numeroFila": 2, "tipoDenominacion": "MONEDA", "denominacion": 1000, "cantidad": 0},
    {"tipoLinea": "EFECTIVO", "numeroFila": 3, "tipoDenominacion": "MONEDA", "denominacion": 50, "cantidad": 10},
    {"tipoLinea": "DEVOLUCION", "numeroFila": 1, "codigoCliente": "C0001", "estadoMercancia": "BUENO", "valor": 20000},
    {"tipoLinea": "DEVOLUCION", "numeroFila": 2, "codigoCliente": "C0002", "estadoMercancia": "MAL", "valor": 10000},
    {"tipoLinea": "CONSIGNACION", "numeroFila": 1, "codigoCliente": "C0003", "tipoConsignacion": "DAVIVIENDA", "valor": 200000},
    {"tipoLinea": "RETENCION", "numeroFila": 1, "codigoCliente": "C0004", "valor": 5000},
    {"tipoLinea": "NOTA_CREDITO", "numeroFila": 1, "codigoCliente": "C0005", "factura": "F-5001", "valor": 7000},
    {"tipoLinea": "DESASIGNADO", "numeroFila": 1, "codigoCliente": "C0006", "valor": 8000},
    {"tipoLinea": "FALTANTE_SK", "numeroFila": 1, "codigoCliente": "C0007", "numeroSK": "SK-0001", "valor": 3000},
    {"tipoLinea": "SOBRANTE_DINERO", "numeroFila": 1, "codigoCliente": "C0008", "factura": "F-5002", "valor": 4000},
    {"tipoLinea": "DOC_CONTADO_ESPECIAL", "numeroFila": 1, "codigoCliente": "C0009", "factura": "F-5003", "valor": 6000},
    CONTROL_OK,
    {"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 1, "referencia": "REF-0001", "cantidad": 2},
]
CAB_MANUAL_H03 = {"manifiesto": "730205301", "placa": "MAN003", "tieneCreditoMixto": False, "valorManifiestoContado": 555500,
                  "valorManifiestoCredito": None, "control10M": "SI"}

def _cre(fila, tipo, cliente, factura, valor):
    return {"tipoLinea": "CREDITO", "numeroFila": fila, "tipoComponenteCredito": tipo, "codigoCliente": cliente,
            "factura": factura, "valor": valor}


CREDITO_CINCO = [
    _cre(1, "CREDITO_SOPORTADO", "C0011", "F-4001", 3400000), _cre(2, "DEVOLUCION_CREDITO_BUENA", "C0012", "F-4002", 500000),
    _cre(3, "DESASIGNADO_CREDITO", "C0013", "F-4003", 200000), _cre(4, "DEVOLUCION_CREDITO_MALA", "C0014", "F-4004", 150000),
    _cre(5, "FALTANTE_CREDITO", "C0015", "F-4005", 90000), _cre(6, "DEVOLUCION_CREDITO_BUENA", "C0016", "F-4006", 0),
]
CREDITO_INVALIDOS = [
    _cre(3, "CREDITO_OTRO", "C0001", "F-1", 1000), _cre(4, None, "C0001", "F-1", 1000),
    _cre(5, "CREDITO_SOPORTADO", "", "F-1", 1000), _cre(6, "FALTANTE_CREDITO", "C0001", " ", 1000),
    _cre(7, "DESASIGNADO_CREDITO", "C0001", "F-1", -1), _cre(8, "DEVOLUCION_CREDITO_MALA", "C0001", "F-1", None),
]

# Manifiestos manuales (sin precarga de Celuweb) de las pruebas de HU-06: deben estar sin registros antes de
# la corrida oficial; para repetirla, cambia el número (verificar_hu06.py usa los mismos).
M06, M06B = "730205161", "730205162"


def _man(manifiesto, contado, credito=950000):
    return {"manifiesto": manifiesto, "placa": "MAN" + manifiesto[-3:], "valorManifiestoContado": contado,
            "valorManifiestoCredito": credito}


COSTA = ("Barranquilla", "Cartagena")  # cuenta regional de Costa (D-32)
# Igual que nut_SRV_CiudadesHabilitadas en el entorno de construcción (hija 11)
HABILITADAS = ("Cali", "Medellín", "Bogotá", "Barranquilla", "Cartagena")

CASOS = [
    ("01 Ejemplo válido, cuenta nacional (ciudad derivada)", con(), ""),
    ("02 Ejemplo válido, cuenta de Cali", con(), "Cali"),
    ("03 HU-02 sin fecha de operación", con({"fechaOperacion": ""}), ""),
    ("04 HU-02 manifiesto de 8 dígitos", con({"manifiesto": "73020517"}), ""),
    ("05 HU-02 cédula que no existe", con({"cedulaAuxiliar": "123"}), ""),
    ("06 HU-02 conductor inactivo", con({"cedulaAuxiliar": "900000006"}), ""),
    ("07 HU-02 ruta inexistente", con({"ruta": "NO EXISTE"}), ""),
    ("08 HU-02 ruta de crédito marcada como mixta", con({"tipoRuta": "CREDITO"}), ""),
    ("09 D-27 conductor de otra ciudad", con({"cedulaAuxiliar": "900000101"}), ""),
    ("10 D-27 placa distinta a Celuweb", con({"placa": "SIN999"}), ""),
    ("11 D-25 contado distinto a Celuweb", con({"valorManifiestoContado": 1500000}), ""),
    ("12 D-25 manifiesto sin precarga (manual)", con({"manifiesto": "730205199", "placa": "MAN001"}), ""),
    ("13 HU-05 faltante fuera de tolerancia", con(detalles=None, quitar=(0,), agregar=[
        {"tipoLinea": "EFECTIVO", "numeroFila": 1, "tipoDenominacion": "BILLETE", "denominacion": 50000, "cantidad": 19}]), ""),
    ("14 HU-05 sobrante dentro de tolerancia", con(agregar=[
        {"tipoLinea": "EFECTIVO", "numeroFila": 2, "tipoDenominacion": "MONEDA", "denominacion": 500, "cantidad": 1}]), ""),
    ("15 HU-03 errores por fila", con(agregar=[
        {"tipoLinea": "DEVOLUCION", "numeroFila": 1, "codigoCliente": "", "estadoMercancia": "REGULAR", "valor": 0},
        {"tipoLinea": "CONSIGNACION", "numeroFila": 2, "codigoCliente": "C0001", "tipoConsignacion": "OTRO", "valor": 1000},
        {"tipoLinea": "EFECTIVO", "numeroFila": 2, "tipoDenominacion": "BILLETE", "denominacion": 3000, "cantidad": 1}]), ""),
    ("16 HU-18 comprobante con extensión no permitida", con(agregar=[
        {"tipoLinea": "CONSIGNACION", "numeroFila": 2, "codigoCliente": "C0002", "tipoConsignacion": "NEQUI", "valor": 1000,
         "comprobante": {"nombreArchivo": "virus.exe", "tamanoBytes": 1000, "contenidoBase64": COMPROBANTE}}]), ""),
    ("17 HU-03 control de efectivo SI sin detalle", con({"control10M": "SI"}), ""),
    ("18 HU-04 ruta de crédito válida", con(CAB_CREDITO, detalles=CREDITO_PURO), ""),
    ("19 HU-04 ruta de crédito con detalle de contado", con(CAB_CREDITO, detalles=CREDITO_PURO + [
        {"tipoLinea": "EFECTIVO", "numeroFila": 1, "tipoDenominacion": "BILLETE", "denominacion": 50000, "cantidad": 1}]), ""),
    # HU-02 (CA-02.5, CA-02.6, CA-02.10)
    ("20 HU-02 valor de manifiesto de contado en 0", con({"manifiesto": "730205199", "placa": "MAN001", "valorManifiestoContado": 0}), "Cali"),
    ("21 HU-02 valor de manifiesto de crédito negativo", con({"manifiesto": "730205199", "placa": "MAN001", "valorManifiestoCredito": -1}), "Cali"),
    ("22 HU-02 valor de manifiesto de crédito en 0 se acepta", con({"manifiesto": "730205199", "placa": "MAN001", "valorManifiestoCredito": 0}), "Cali"),
    ("23 HU-02 observaciones vacías", con({"observaciones": ""}), "Cali"),
    ("24 HU-02 ruta de otra ciudad", con({"ruta": "RUTA PRUEBA BOGOTA 01"}), "Cali"),
    ("25 HU-02 ciudad no habilitada", con(), "Pereira"),
    # HU-03 (CA-03.1 a CA-03.8)
    ("26 HU-03 todos los detalles de contado válidos", con(CAB_MANUAL_H03, detalles=CONTADO_COMPLETO), "Cali"),
    ("27 HU-03 control SI con detalle válido en ruta mixta", con({"control10M": "SI"}, agregar=[CONTROL_OK]), ""),
    ("28 HU-03 efectivo inválido (denominación y cantidad)", con(agregar=[
        {"tipoLinea": "EFECTIVO", "numeroFila": 2, "tipoDenominacion": "BILLETE", "denominacion": 3000, "cantidad": 1},
        {"tipoLinea": "EFECTIVO", "numeroFila": 3, "tipoDenominacion": "MONEDA", "denominacion": 2000, "cantidad": 1},
        {"tipoLinea": "EFECTIVO", "numeroFila": 4, "tipoDenominacion": "MONEDA", "denominacion": 100000, "cantidad": 1},
        {"tipoLinea": "EFECTIVO", "numeroFila": 5, "tipoDenominacion": "BILLETE", "denominacion": 20000, "cantidad": 1.5},
        {"tipoLinea": "EFECTIVO", "numeroFila": 6, "tipoDenominacion": "MONEDA", "denominacion": 500, "cantidad": -1}]), ""),
    ("29 HU-03 devolución y consignación inválidas", con(agregar=[
        {"tipoLinea": "DEVOLUCION", "numeroFila": 1, "codigoCliente": "", "estadoMercancia": "BUENO", "valor": 1000},
        {"tipoLinea": "DEVOLUCION", "numeroFila": 2, "codigoCliente": "C0001", "estadoMercancia": None, "valor": 1000},
        {"tipoLinea": "DEVOLUCION", "numeroFila": 3, "codigoCliente": "C0001", "estadoMercancia": "MAL", "valor": 0},
        {"tipoLinea": "CONSIGNACION", "numeroFila": 2, "codigoCliente": " ", "tipoConsignacion": "NEQUI", "valor": 1000},
        {"tipoLinea": "CONSIGNACION", "numeroFila": 3, "codigoCliente": "C0001", "tipoConsignacion": None, "valor": 1000},
        {"tipoLinea": "CONSIGNACION", "numeroFila": 4, "codigoCliente": "C0001", "tipoConsignacion": "NEQUI", "valor": -5}]), ""),
    ("30 HU-03 retención, nota crédito y desasignado inválidos", con(agregar=[
        {"tipoLinea": "RETENCION", "numeroFila": 2, "codigoCliente": "", "valor": 0},
        {"tipoLinea": "NOTA_CREDITO", "numeroFila": 1, "codigoCliente": "C0001", "factura": "", "valor": 1000},
        {"tipoLinea": "NOTA_CREDITO", "numeroFila": 2, "codigoCliente": "", "factura": "F-1", "valor": -1},
        {"tipoLinea": "DESASIGNADO", "numeroFila": 1, "codigoCliente": "C0001", "valor": 0},
        {"tipoLinea": "DESASIGNADO", "numeroFila": 2, "valor": 1000}]), ""),
    ("31 HU-03 faltante SK y sobrante de dinero inválidos", con(agregar=[
        {"tipoLinea": "FALTANTE_SK", "numeroFila": 1, "codigoCliente": "C0001", "numeroSK": "", "valor": 1000},
        {"tipoLinea": "FALTANTE_SK", "numeroFila": 2, "codigoCliente": "", "numeroSK": "SK-1", "valor": 0},
        {"tipoLinea": "SOBRANTE_DINERO", "numeroFila": 2, "codigoCliente": "C0001", "factura": "", "valor": 1000},
        {"tipoLinea": "SOBRANTE_DINERO", "numeroFila": 3, "codigoCliente": "", "factura": "F-1", "valor": 0}]), ""),
    ("32 HU-03 intercompañía o salida varia inválida", con(agregar=[
        {"tipoLinea": "DOC_CONTADO_ESPECIAL", "numeroFila": 1, "codigoCliente": "", "factura": "F-1", "valor": 1000},
        {"tipoLinea": "DOC_CONTADO_ESPECIAL", "numeroFila": 2, "codigoCliente": "C0001", "factura": "", "valor": 1000},
        {"tipoLinea": "DOC_CONTADO_ESPECIAL", "numeroFila": 3, "codigoCliente": "C0001", "factura": "F-1", "valor": 0}]), ""),
    ("33 HU-03 control de efectivo sin respuesta", con({"control10M": None}), ""),
    ("34 HU-03 control SI con detalle incompleto o bajo el umbral", con({"control10M": "SI"}, agregar=[
        {"tipoLinea": "CONTROL_10M", "numeroFila": 1, "codigoCliente": "", "nombreCliente": "Cliente Sintético", "valor": 12000000},
        {"tipoLinea": "CONTROL_10M", "numeroFila": 2, "codigoCliente": "C0001", "nombreCliente": "", "valor": 12000000},
        {"tipoLinea": "CONTROL_10M", "numeroFila": 3, "codigoCliente": "C0001", "nombreCliente": "Cliente Sintético", "valor": 9999999}]), ""),
    ("35 HU-03 sobrante de mercancía inválido", con(agregar=[
        {"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 1, "referencia": "", "cantidad": 2},
        {"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 2, "referencia": "REF-1", "cantidad": 1.5},
        {"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 3, "referencia": "REF-1", "cantidad": None}]), ""),
    ("36 HU-03 sobrante de mercancía en ruta de crédito no cambia el balance", con(CAB_CREDITO, detalles=CREDITO_PURO + [
        {"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 1, "referencia": "REF-77", "cantidad": 3}]), ""),
    # HU-04 (CA-04.1 a CA-04.6). Crédito = 4.100.000 solo si MALA y FALTANTE no suman (AfectaBalance NO).
    ("37 HU-04 ruta de crédito con los cinco componentes y valor 0", con(CAB_CREDITO, detalles=CREDITO_CINCO), ""),
    ("38 HU-04 componentes de crédito inválidos en ruta de crédito", con(CAB_CREDITO, detalles=CREDITO_PURO + CREDITO_INVALIDOS), ""),
    ("39 HU-04 componentes de crédito inválidos en ruta mixta", con(agregar=[dict(x, numeroFila=x["numeroFila"] + 5) for x in CREDITO_INVALIDOS]), ""),
    ("40 HU-04 ruta de contado sin crédito mixto con filas de crédito", con({"tieneCreditoMixto": False, "valorManifiestoCredito": None}), ""),
    # Hija 12 (HU-15, D-32): la ciudad deducida debe ser una de las ciudades de la cuenta (4.º elemento)
    ("41 HU-15 cuenta de Costa con conductor de Medellín (manifiesto manual)", con({
        "manifiesto": "730205198", "placa": "MAN041", "cedulaAuxiliar": "900000201", "ruta": "RUTA PRUEBA MEDELLIN 01"}),
     "", COSTA),
    ("42 HU-15 cuenta de Costa con manifiesto de Cali", con(), "", COSTA),
    ("43 HU-15 cuenta de Costa con conductor de Barranquilla (control positivo)", con({
        "manifiesto": "730205197", "placa": "MAN043", "cedulaAuxiliar": "900000301", "ruta": "RUTA PRUEBA BARRANQUILLA 01"}),
     "", COSTA),
    ("44 HU-15 cuenta de Cali con una sola ciudad", con(), "Cali", ("Cali",)),
    # HU-05 (CA-05.4, CA-05.6): límites de la tolerancia con manifiesto manual. Contado legalizado 1.520.000 y
    # crédito 950.000 (CA-05.1, CA-05.2, ya cubiertos por el caso 01); diferencia = total - valor de manifiesto.
    ("45 HU-05 contado con diferencia -1.000 (dentro)", con(_man("730205191", 1521000)), ""),
    ("46 HU-05 contado con diferencia +1.000 (dentro)", con(_man("730205192", 1519000)), ""),
    ("47 HU-05 contado con diferencia -1.001 (fuera)", con(_man("730205193", 1521001)), ""),
    ("48 HU-05 contado con diferencia +1.001 (fuera)", con(_man("730205194", 1518999)), ""),
    ("49 HU-05 mixta: contado cuadrado y crédito +1.001 (fuera)", con(_man("730205195", 1520000, 948999)), ""),
    ("50 HU-05 mixta: contado +1.000 y crédito -1.000 (dentro)", con(_man("730205196", 1519000, 951000)), ""),
    # HU-06: secuencia sobre manifiestos manuales nuevos (verificar_hu06.py revisa la lista después de la corrida)
    ("H06-1 HU-06 primera versión (CA-06.1)", con(_man(M06, 1520000)), ""),
    ("H06-2 HU-06 reenvío con la vigente PENDIENTE: posible duplicado (CA-06.5)", con(_man(M06, 1520000)), ""),
    ("H06-3 HU-06 corrección tras rechazo (CA-06.2, 06.3, 06.4)", con(_man(M06, 1520000)), "", None,
     {"rechazarVigenteAntes": "Prueba HU-06: valores mal digitados"}),
    ("H06-4 HU-06 dos envíos simultáneos tras rechazo (CA-06.6)", con(_man(M06, 1520000)), "", None,
     {"rechazarVigenteAntes": "Prueba HU-06: rechazo antes de envíos simultáneos", "simultaneo": True}),
    ("H06-5 HU-06 envío fuera de tolerancia (CA-06.8)", con(_man(M06B, 1530000)), ""),
    ("H06-6 HU-06 corrección del fuera de tolerancia (CA-06.8)", con(_man(M06B, 1520000)), "", None,
     {"rechazarVigenteAntes": "Prueba HU-06: fuera de tolerancia"}),
]


def numero(v):
    return float(v) if isinstance(v, Decimal) else v


# HU-13: los catálogos se cambian en SharePoint (no en el flujo) entre la fase A y la fase B.
# Fase A: se agrega la ruta «RUTA PRUEBA HU13» (Cali, activa) y la opción «PRUEBA HU13» de TipoConsignacion.
# Fase B: se desactiva la ruta y se retira la opción; el MISMO envío debe rechazarse.
RUTA_HU13, TIPO_HU13 = "RUTA PRUEBA HU13", "PRUEBA HU13"


def envio_hu13(ruta: str, tipo: str) -> dict:
    e = con({"ruta": ruta})
    for dt in e["detalles"]:
        if dt["tipoLinea"] == "CONSIGNACION":
            dt["tipoConsignacion"] = tipo
    return e


def casos_hu13() -> None:
    cfg = Configuracion()
    fases = {
        "a": (True, True, [("H13-A1 ruta y tipo nuevos del catálogo se aceptan sin cambiar el flujo (CA-13.1, 13.4, 13.6)", RUTA_HU13, TIPO_HU13)]),
        "b": (False, False, [("H13-B1 tipo retirado del catálogo se rechaza (CA-13.4)", "RUTA PRUEBA CALI 01", TIPO_HU13),
                             ("H13-B2 ruta desactivada en el catálogo se rechaza (CA-13.1)", RUTA_HU13, "BANCOLOMBIA")]),
    }
    for fase, (ruta_activa, con_tipo, lista) in fases.items():
        cat = catalogos()
        cat.rutas[RUTA_HU13] = {"ciudad": "Cali", "activa": ruta_activa}
        if con_tipo:
            cat.tipos_consignacion.add(TIPO_HU13)
        casos = []
        for nombre, ruta, tipo in lista:
            envio = envio_hu13(ruta, tipo)
            r = validar_y_calcular(copy.deepcopy(envio), cfg, cat, Contexto(True, "Cali"))
            esperado = {"valido": r["valido"], "errores": r["errores"]}
            if r["valido"]:
                c = r["cabecera"]
                esperado["calculo"] = {k: numero(c[k]) for k in ("ResultadoContado", "ResultadoCredito", "FueraTolerancia",
                                                                 "DiferenciaContado", "DiferenciaCredito")}
            casos.append({"nombre": nombre, "ciudad": "Cali", "contrato": envio, "esperado": esperado})
        salida = AQUI / f"casos-hu13-{fase}.json"
        salida.write_text(json.dumps({"generado_por": f"generar_casos.py --hu13 (fase {fase.upper()})", "casos": casos},
                                     ensure_ascii=False, indent=1), encoding="utf-8")
        for x in casos:
            print(f"  {salida.name} · {x['nombre']}: {'VÁLIDO' if x['esperado']['valido'] else x['esperado']['errores']}")


def main() -> None:
    if "--hu13" in sys.argv:
        casos_hu13()
        return
    cfg, cat = Configuracion(ciudades_habilitadas=HABILITADAS), catalogos()
    casos = []
    for nombre, envio, ciudad, *resto in CASOS:
        cuenta = resto[0] if resto else None
        extra = resto[1] if len(resto) > 1 else {}
        r = validar_y_calcular(copy.deepcopy(envio), cfg, cat, Contexto(True, ciudad or None, cuenta))
        c = r["cabecera"]
        esperado = {"valido": r["valido"], "errores": r["errores"]}
        if r["valido"]:
            esperado["calculo"] = {k: numero(c[k]) for k in ("ResultadoContado", "ResultadoCredito", "FueraTolerancia",
                                                             "DiferenciaContado", "DiferenciaCredito",
                                                             "TotalLegalizadoContado", "TotalLegalizadoCredito")}
        caso = {"nombre": nombre, "ciudad": ciudad, "contrato": envio, "esperado": esperado}
        if cuenta:
            caso["ciudadesCuenta"] = ";".join(cuenta)
        caso |= extra
        casos.append(caso)
    salida = AQUI / "casos-prueba-flujo.json"
    salida.write_text(json.dumps({"generado_por": "generar_casos.py (referencia: reglas_legalizacion.py)", "casos": casos},
                                 ensure_ascii=False, indent=1), encoding="utf-8")
    validos = sum(1 for x in casos if x["esperado"]["valido"])
    print(f"{salida.name}: {len(casos)} casos ({validos} válidos, {len(casos) - validos} con rechazo)")
    for x in casos:
        print(f"  {x['nombre']}: {'VÁLIDO' if x['esperado']['valido'] else x['esperado']['errores']}")


if __name__ == "__main__":
    main()
