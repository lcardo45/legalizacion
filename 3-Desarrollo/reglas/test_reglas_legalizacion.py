"""
Pruebas de las reglas de referencia, una o más por criterio de aceptación.
Ejecutar:  python -I -m unittest discover -s 3-Desarrollo/reglas -v
Estos mismos casos son los que se repiten contra el flujo en DEV (ver casos-flujo.md).
"""
import copy
import json
import pathlib
import sys
import unittest
from decimal import Decimal

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from reglas_legalizacion import Catalogos, Configuracion, Contexto, validar_y_calcular  # noqa: E402

EJEMPLO = json.loads((AQUI.parent / "contrato" / "ejemplo-contado-mixto.json").read_text(encoding="utf-8"))

CFG = Configuracion()
CAT = Catalogos(
    auxiliares_activos={
        "900000001": {"nombre": "Conductor Sintético Uno", "ciudad": "Cali"},
        "900000002": {"nombre": "Conductor Sintético Dos", "ciudad": "Bogotá"},
    },
    rutas={
        "RUTA PRUEBA CALI 01": {"ciudad": "Cali", "activa": True},
        "RUTA PRUEBA BOGOTA 01": {"ciudad": "Bogotá", "activa": True},
    },
    tipos_consignacion={"BANCOLOMBIA", "DAVIVIENDA"},
)
CTX = Contexto(cuenta_en_grupo_vehiculos=True, ciudad_vehiculo="Cali")


def envio(**cambios_cabecera):
    e = copy.deepcopy(EJEMPLO)
    e["cabecera"].update(cambios_cabecera)
    return e


def solo_contado(detalles, manifiesto_contado, **cab):
    e = envio(tieneCreditoMixto=False, valorManifiestoContado=manifiesto_contado,
              valorManifiestoCredito=None, **cab)
    e["detalles"] = detalles
    return e


def correr(e, cfg=CFG, cat=CAT, ctx=CTX):
    return validar_y_calcular(e, cfg, cat, ctx)


class EjemploValido(unittest.TestCase):
    def test_ejemplo_del_contrato_cuadra(self):
        r = correr(envio())
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["ResultadoContado"], "CUADRADO")
        self.assertEqual(r["cabecera"]["ResultadoCredito"], "CUADRADO")
        self.assertFalse(r["cabecera"]["FueraTolerancia"])
        self.assertEqual(len(r["lineas"]), 9)


class HU02DatosGenerales(unittest.TestCase):
    def test_ca_02_1_sin_fecha(self):
        self.assertIn("Fecha de operación obligatoria", correr(envio(fechaOperacion=""))["errores"])

    def test_ca_02_1_manifiesto_8_digitos(self):
        self.assertIn("El manifiesto debe tener 9 dígitos", correr(envio(manifiesto="73020517"))["errores"])

    def test_ca_02_2_cedula_inactiva_o_no_entera(self):
        for ced in ("123", "90000000A"):
            self.assertIn("Cédula no corresponde a un auxiliar activo",
                          correr(envio(cedulaAuxiliar=ced))["errores"])

    def test_ca_02_3_ruta_no_autorizada(self):
        self.assertIn("Ruta no autorizada", correr(envio(ruta="NO EXISTE"))["errores"])

    def test_ca_02_4_credito_con_mixto(self):
        self.assertIn("Tipo de ruta no válido", correr(envio(tipoRuta="CREDITO", tieneCreditoMixto=True))["errores"])

    def test_ca_02_5_contado_cero_y_credito_cero_aceptado(self):
        self.assertIn("El valor de manifiesto de contado debe ser mayor que 0",
                      correr(envio(valorManifiestoContado=0))["errores"])
        e = envio(tipoRuta="CREDITO", tieneCreditoMixto=False, valorManifiestoContado=None,
                  valorManifiestoCredito=0, control10M=None)
        e["detalles"] = [{"tipoLinea": "CREDITO", "numeroFila": 1, "tipoComponenteCredito": "CREDITO_SOPORTADO",
                          "codigoCliente": "C1", "factura": "F1", "valor": 0}]
        r = correr(e)
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["ResultadoCredito"], "CUADRADO")

    def test_ca_02_6_observaciones_vacias(self):
        self.assertTrue(correr(envio(observaciones=None))["valido"])

    def test_ca_02_9_cuenta_fuera_del_grupo(self):
        r = correr(envio(), ctx=Contexto(False, "Cali"))
        self.assertEqual(r["errores"], ["Cuenta no autorizada para registrar legalizaciones"])

    def test_ca_02_10_ciudad(self):
        self.assertIn("El conductor no pertenece a la ciudad del vehículo",
                      correr(envio(cedulaAuxiliar="900000002"))["errores"])
        self.assertIn("Ruta no autorizada para la ciudad",
                      correr(envio(ruta="RUTA PRUEBA BOGOTA 01"))["errores"])
        r = correr(envio(), ctx=Contexto(True, "Bogotá"))
        self.assertIn("La ciudad aún no está habilitada", r["errores"])


class HU03Contado(unittest.TestCase):
    def test_ca_03_1_denominacion_y_cantidad(self):
        for d in ({"tipoDenominacion": "BILLETE", "denominacion": 30000, "cantidad": 1},
                  {"tipoDenominacion": "MONEDA", "denominacion": 50000, "cantidad": 1},
                  {"tipoDenominacion": "BILLETE", "denominacion": 50000, "cantidad": 1.5},
                  {"tipoDenominacion": "BILLETE", "denominacion": 50000, "cantidad": -1}):
            e = solo_contado([{"tipoLinea": "EFECTIVO", "numeroFila": 1, **d}], 50000)
            self.assertFalse(correr(e)["valido"], d)

    def test_ca_03_1_valor_efectivo_lo_calcula_el_flujo(self):
        e = solo_contado([{"tipoLinea": "EFECTIVO", "numeroFila": 1, "tipoDenominacion": "MONEDA",
                           "denominacion": 500, "cantidad": 7, "valor": 999999}], 3500)
        r = correr(e)
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["lineas"][0]["Valor"], Decimal(3500))

    def test_ca_03_2_devolucion_y_consignacion(self):
        e = solo_contado([
            {"tipoLinea": "DEVOLUCION", "numeroFila": 1, "codigoCliente": "C1", "estadoMercancia": "REGULAR", "valor": 10},
            {"tipoLinea": "CONSIGNACION", "numeroFila": 2, "codigoCliente": "C1", "tipoConsignacion": "OTRO", "valor": 10},
        ], 20)
        err = correr(e)["errores"]
        self.assertTrue(any(x.startswith("DEVOLUCION fila 1") for x in err))
        self.assertTrue(any(x.startswith("CONSIGNACION fila 2") for x in err))

    def test_ca_03_3_nota_credito_sin_factura(self):
        e = solo_contado([{"tipoLinea": "NOTA_CREDITO", "numeroFila": 1, "codigoCliente": "C1", "valor": 10}], 10)
        self.assertIn("NOTA_CREDITO fila 1: falta la factura", correr(e)["errores"])

    def test_ca_03_4_faltante_sk_y_sobrante_resta(self):
        e = solo_contado([{"tipoLinea": "FALTANTE_SK", "numeroFila": 1, "codigoCliente": "C1", "valor": 10}], 10)
        self.assertIn("FALTANTE_SK fila 1: falta el número SK", correr(e)["errores"])
        e = solo_contado([
            {"tipoLinea": "RETENCION", "numeroFila": 1, "codigoCliente": "C1", "valor": 100},
            {"tipoLinea": "SOBRANTE_DINERO", "numeroFila": 1, "codigoCliente": "C1", "factura": "F", "valor": 40}], 60)
        self.assertEqual(correr(e)["cabecera"]["TotalLegalizadoContado"], Decimal(60))

    def test_ca_03_6_control_efectivo(self):
        base = [{"tipoLinea": "RETENCION", "numeroFila": 1, "codigoCliente": "C1", "valor": 100}]
        self.assertFalse(correr(solo_contado(base, 100, control10M=None))["valido"])
        self.assertFalse(correr(solo_contado(base, 100, control10M="SI"))["valido"])
        bajo = base + [{"tipoLinea": "CONTROL_10M", "numeroFila": 1, "codigoCliente": "C1",
                        "nombreCliente": "X", "valor": 9_999_999}]
        self.assertFalse(correr(solo_contado(bajo, 100, control10M="SI"))["valido"])
        ok = base + [{"tipoLinea": "CONTROL_10M", "numeroFila": 1, "codigoCliente": "C1",
                      "nombreCliente": "X", "valor": 10_000_000}]
        r = correr(solo_contado(ok, 100, control10M="SI"))
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["TotalLegalizadoContado"], Decimal(100))  # no modifica el balance

    def test_ca_03_7_sobrante_mercancia(self):
        base = [{"tipoLinea": "RETENCION", "numeroFila": 1, "codigoCliente": "C1", "valor": 100}]
        malo = base + [{"tipoLinea": "SOBRANTE_MERCANCIA", "numeroFila": 3, "cantidad": 2.5}]
        err = correr(solo_contado(malo, 100))["errores"]
        self.assertIn("SOBRANTE_MERCANCIA fila 3: falta la referencia", err)
        self.assertIn("SOBRANTE_MERCANCIA fila 3: la cantidad debe ser un entero", err)

    def test_ca_03_8_lista_todas_las_filas(self):
        e = solo_contado([
            {"tipoLinea": "RETENCION", "numeroFila": 1, "valor": 0},
            {"tipoLinea": "RETENCION", "numeroFila": 2, "valor": 0},
        ], 10)
        err = correr(e)["errores"]
        self.assertTrue(any("fila 1" in x for x in err) and any("fila 2" in x for x in err))


class HU04Credito(unittest.TestCase):
    def credito(self, detalles, vm=0):
        e = envio(tipoRuta="CREDITO", tieneCreditoMixto=False, valorManifiestoContado=None,
                  valorManifiestoCredito=vm, control10M=None)
        e["detalles"] = detalles
        return e

    def test_ca_04_1_tipo_componente(self):
        e = self.credito([{"tipoLinea": "CREDITO", "numeroFila": 1, "tipoComponenteCredito": "OTRO",
                           "codigoCliente": "C", "factura": "F", "valor": 1}])
        self.assertFalse(correr(e)["valido"])

    def test_ca_04_2_y_04_3(self):
        e = self.credito([{"tipoLinea": "CREDITO", "numeroFila": 2, "tipoComponenteCredito": "CREDITO_SOPORTADO",
                           "valor": -1}])
        err = correr(e)["errores"]
        self.assertIn("CREDITO fila 2: falta el código de cliente", err)
        self.assertIn("CREDITO fila 2: falta la factura de referencia", err)
        self.assertIn("CREDITO fila 2: el valor no puede ser negativo", err)

    def test_ca_04_6_contado_sin_mixto_con_credito(self):
        e = solo_contado([{"tipoLinea": "CREDITO", "numeroFila": 1, "tipoComponenteCredito": "CREDITO_SOPORTADO",
                           "codigoCliente": "C", "factura": "F", "valor": 1}], 10)
        self.assertIn("CREDITO fila 1: La ruta no tiene crédito habilitado", correr(e)["errores"])


class HU05Balances(unittest.TestCase):
    def test_ca_05_1_total_contado(self):
        r = correr(envio())
        self.assertEqual(r["cabecera"]["TotalLegalizadoContado"], Decimal(1_520_000))

    def test_ca_05_2_total_credito_sin_informativos(self):
        self.assertEqual(correr(envio())["cabecera"]["TotalLegalizadoCredito"], Decimal(950_000))

    def test_ca_05_3_y_05_4_tolerancia(self):
        for vm, resultado, fuera in ((1_521_000, "FALTA", False), (1_519_000, "SOBRA", False),
                                     (1_521_001, "FALTA", True), (1_518_999, "SOBRA", True)):
            r = correr(envio(valorManifiestoContado=vm))
            # Sin precarga Celuweb para que no se compare el valor
            self.assertTrue(r["valido"], r["errores"])
            self.assertEqual(r["cabecera"]["ResultadoContado"], resultado, vm)
            self.assertEqual(r["cabecera"]["FueraTolerancia"], fuera, vm)

    def test_ca_05_6_mixta_cualquiera_fuera(self):
        r = correr(envio(valorManifiestoCredito=948_999))
        self.assertTrue(r["cabecera"]["FueraTolerancia"])
        self.assertEqual(r["cabecera"]["ResultadoContado"], "CUADRADO")


class HU18Comprobantes(unittest.TestCase):
    def test_ca_18_6_linea_con_comprobante_pendiente(self):
        lineas = correr(envio())["lineas"]
        consig = [l for l in lineas if l["TipoLinea"] == "CONSIGNACION"][0]
        self.assertTrue(consig["ComprobanteAdjunto"])
        self.assertEqual(consig["EstadoComprobante"], "PENDIENTE")

    def test_ca_18_7_tipo_tamano_y_cantidad(self):
        for comp in ({"nombreArchivo": "x.exe", "tamanoBytes": 10, "contenidoBase64": "A"},
                     {"nombreArchivo": "x.jpg", "tamanoBytes": 6 * 1024 * 1024, "contenidoBase64": "A"}):
            e = envio()
            e["detalles"][1]["comprobante"] = comp
            self.assertIn("Comprobante de pago no válido en la fila 1", correr(e)["errores"])
        e = envio()
        e["detalles"][2]["comprobante"] = {"nombreArchivo": "r.jpg", "tamanoBytes": 10, "contenidoBase64": "A"}
        self.assertIn("Comprobante de pago no válido en la fila 1", correr(e)["errores"])  # retención no admite
        cfg = Configuracion(max_comprobantes=0)
        self.assertIn("Llegó al máximo de comprobantes por legalización", correr(envio(), cfg=cfg)["errores"])


class D25Celuweb(unittest.TestCase):
    def test_precarga_coincide(self):
        cat = copy.deepcopy(CAT)
        cat.manifiestos_celuweb = {"730205171": {"contado": 1_520_000, "credito": 950_000, "placa": "SIN001", "ciudad": "Cali"}}
        r = correr(envio(), cat=cat)
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["OrigenManifiesto"], "CELUWEB")

    def test_precarga_no_coincide(self):
        cat = copy.deepcopy(CAT)
        cat.manifiestos_celuweb = {"730205171": {"contado": 1_000_000, "credito": 950_000}}
        self.assertIn("El valor de manifiesto de contado no coincide con Celuweb", correr(envio(), cat=cat)["errores"])

    def test_sin_precarga_avisa_pero_registra(self):
        r = correr(envio())
        self.assertTrue(r["valido"])
        self.assertEqual(r["cabecera"]["OrigenManifiesto"], "MANUAL")
        self.assertTrue(r["avisos"])


class D27CuentaGenerica(unittest.TestCase):
    """Cuenta genérica temporal: nacional (sin ciudad en la cuenta) o una por ciudad."""
    NACIONAL = Contexto(cuenta_en_grupo_vehiculos=True, ciudad_vehiculo=None)

    def precarga(self, **extra):
        cat = copy.deepcopy(CAT)
        cat.manifiestos_celuweb = {"730205171": {"contado": 1_520_000, "credito": 950_000,
                                                 "placa": "SIN001", "ciudad": "Cali", **extra}}
        return cat

    def test_nacional_toma_ciudad_del_manifiesto(self):
        r = correr(envio(), cat=self.precarga(), ctx=self.NACIONAL)
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["Ciudad"], "Cali")
        self.assertEqual(r["cabecera"]["Placa"], "SIN001")

    def test_nacional_sin_precarga_toma_ciudad_del_conductor(self):
        r = correr(envio(), ctx=self.NACIONAL)
        self.assertTrue(r["valido"], r["errores"])
        self.assertEqual(r["cabecera"]["Ciudad"], "Cali")

    def test_manifiesto_de_otra_ciudad_que_el_conductor(self):
        r = correr(envio(), cat=self.precarga(ciudad="Bogotá"), ctx=self.NACIONAL)
        self.assertIn("El conductor no pertenece a la ciudad del vehículo", r["errores"])

    def test_placa_distinta_a_celuweb(self):
        r = correr(envio(placa="XYZ999"), cat=self.precarga(), ctx=self.NACIONAL)
        self.assertIn("La placa no coincide con el manifiesto en Celuweb", r["errores"])

    def test_ciudad_de_la_cuenta_hija_12(self):
        """La ciudad deducida (manifiesto o conductor) debe ser una de las ciudades de la cuenta."""
        cfg = Configuracion(ciudades_habilitadas=("Cali", "Bogotá", "Barranquilla", "Cartagena"))
        costa = Contexto(True, None, ("Barranquilla", "Cartagena"))
        msg = "La ciudad {} no corresponde a la cuenta que envía"
        # Conductor de otra región sin precarga: la ciudad sale del conductor
        r = correr(envio(cedulaAuxiliar="900000002", ruta="RUTA PRUEBA BOGOTA 01"), cfg=cfg, ctx=costa)
        self.assertEqual(r["errores"], [msg.format("Bogotá")])
        # Manifiesto de otra región: la ciudad sale del manifiesto
        r = correr(envio(), cfg=cfg, cat=self.precarga(), ctx=costa)
        self.assertEqual(r["errores"], [msg.format("Cali")])
        # Ciudad de la cuenta: pasa; sin lista (None) no se restringe
        r = correr(envio(), cfg=cfg, cat=self.precarga(), ctx=Contexto(True, None, ("Cali", "Bogotá")))
        self.assertTrue(r["valido"], r["errores"])
        self.assertTrue(correr(envio(), cfg=cfg, cat=self.precarga(), ctx=self.NACIONAL)["valido"])

    def test_sin_precarga_exige_placa(self):
        self.assertIn("Placa obligatoria", correr(envio(placa=None))["errores"])

    def test_exigir_precarga(self):
        cfg = Configuracion(exigir_precarga=True)
        self.assertIn("El manifiesto no está cargado desde Celuweb", correr(envio(), cfg=cfg)["errores"])
        self.assertTrue(correr(envio(), cfg=cfg, cat=self.precarga())["valido"])

    def test_nombre_del_comprobante_liga_manifiesto_placa_y_cedula(self):
        lineas = correr(envio(), cat=self.precarga(), ctx=self.NACIONAL)["lineas"]
        consig = [l for l in lineas if l["TipoLinea"] == "CONSIGNACION"][0]
        self.assertEqual(consig["NombreComprobante"], "730205171_SIN001_900000001_CONSIGNACION_1.jpg")


if __name__ == "__main__":
    unittest.main()
