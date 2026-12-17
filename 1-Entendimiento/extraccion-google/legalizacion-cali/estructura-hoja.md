# Extracción · Hoja «Legalización Cali» (Google Sheets)

- Fuente: Drive, hoja «Legalización Cali» (propietario: la persona acelerador), modificada 2026-11-19.
- Extraído: 2026-11-19 con el conector de Google Sheets (solo lectura) por Claude, alcance confirmado por la persona en la sesión hija 1.
- **Anonimizado**: cédulas, nombres de auxiliares, correos y códigos de cliente reales se reemplazaron por valores sintéticos. Solo se conserva la estructura.
- Apps Script vinculado: **pendiente** (la persona entregará la URL o el código).

## Pestañas

| Pestaña | Filas × columnas | Rol aparente |
|---|---|---|
| Historial_Legalizaciones | 3.782 × 22 (encabezado congelado) | Registro de cada legalización enviada + aprobación |
| Plantilla | 1.007 × 29 | Formato imprimible F-0073 «Legalización en ruta» (v3, 23/05/2023) |
| Configuracion | 1.311 × 26 | Catálogos: auxiliares, rutas, tipos de consignación, clientes |
| Hoja 5, Hoja 6, Hoja 7 | 1.000 × 26 | Vacías / auxiliares (por confirmar) |

## Historial_Legalizaciones — columnas

| # | Columna | Tipo observado |
|---|---|---|
| A | Timestamp | fecha-hora (dd/mm/aaaa hh:mm:ss) |
| B | ID Registro | texto `REG-<epoch ms>` |
| C | Fecha de Operación | fecha ISO |
| D | Manifiesto | número (9 dígitos) |
| E | Cédula | número (dato personal) |
| F | Auxiliar de Distribución | nombre (dato personal) |
| G | Ruta | texto `CAFnnn - Ciudad` o `CALnnn` |
| H | Valor Ruta | moneda COP |
| I | Total Efectivo | moneda |
| J | Total Devoluciones | moneda |
| K | Total Consignaciones | moneda |
| L | Total Desasignados | moneda |
| M | Total Notas Crédito | moneda |
| N | Total Retenciones | moneda |
| O | Total Faltantes SK | moneda |
| P | Total Sobrantes | moneda |
| Q | Diferencia (Sobra / Falta) | moneda (± ) |
| R | Estado_Aprobacion | texto (observado: APROBADO; otros por confirmar) |
| S | Usuario_Validador | correo del validador (dato personal) |
| T | Fecha_Validacion | fecha |
| U | Comentario | texto del validador |
| V | JSON Detalle | JSON con todo el detalle de la legalización |

### Estructura de «JSON Detalle» (ejemplo sintético)

```json
{
  "fecha": "2026-07-15", "manifiesto": "750000001", "cedula": "1000000001",
  "auxiliar": "AUXILIAR SINTETICO 01", "ruta": "CAL051", "tipoRuta": "CONTADO",
  "valorRuta": 6428246,
  "efectivo": {"b100k":24,"b50k":48,"b20k":20,"b10k":20,"b5k":10,"b2k":34,"b1k":0,
               "m1000":0,"m500":0,"m200":0,"m100":0,"m50":0},
  "devoluciones": [{"codigo":"C0001","valor":36322,"estado":"MAL"}],
  "consignaciones": [{"codigo":"C0002","valor":314819,"tipo":"Transferencia"}],
  "notasCredito": [], "desasignados": [], "retenciones": [{"codigo":"C0003","valor":177752}],
  "faltantesSK": [{"codigo":"C0004","valor":25018,"sk":""}],
  "sobrantesDinero": [], "sobrantesMercancia": [],
  "creditos": [],
  "tieneCreditoMixto": "SI", "valTeoricoCreditoMixto": 674931,
  "creditosMixtos": [{"codigo":"C0005","valor":617770,"factura":"MP1-0000001"}],
  "devolucionesCreditoMixto": [],
  "control10m": "NO", "clientes10m": [],
  "observaciones": "",
  "totales": {"efectivo":5518000,"devoluciones":95080,"consignaciones":815158,"notasCredito":0,
              "desasignados":0,"retenciones":0,"faltantesSK":0,"sobrantesDinero":0,"diferencia":-8}
}
```

Observaciones del analista (para validar con el dueño del proceso):
- Diferencia = Valor Ruta − (efectivo + devoluciones + consignaciones + notas crédito + desasignados + retenciones + faltantes SK) ± sobrantes (por confirmar fórmula exacta en el Apps Script).
- Estados de devolución observados: `MAL` (mal estado); la plantilla muestra también «BUEN ESTADO».
- Rutas «mixtas» (contado + crédito) usan `creditosMixtos` con número de factura y un valor teórico.
- Control de recaudos en efectivo ≥ $10 millones por cliente (`control10m`, `clientes10m`) — control normativo (SARLAFT / UIAF, por confirmar).
- El validador aprueba y escribe comentario; el correo del validador queda en el registro.

## Plantilla (formato F-0073 «Legalización en ruta», v3)

Encabezado: Código F-0073 · Elaborado por Analista de mejora continua · Aprobado por Director(a) de operaciones · Fecha de revisión 23/05/2023 · Versión 3. Celda «NOMBRE ARCHIVO» = Ruta + día de la semana + nombre del auxiliar.

Secciones:
1. Cabecera: Fecha, Cédula, Ruta, Manifiesto, Aux. Distri., Valor.
2. Devoluciones mal estado (18 filas: Cod. Cliente, Valor) · Devoluciones buen estado (18 filas).
3. Resumen: Diferencia en manifiesto + rótulo «SOBRA DINERO / FALTA DINERO»; totales de retenciones, sobrantes, devoluciones, efectivo, consignaciones, notas crédito, desasignados, SK y Total.
4. Arqueo de efectivo: billetes (100.000, 50.000, 20.000, 10.000, 5.000, 2.000, 1.000) y monedas (1.000, 500, 200, 100, 50) con cantidad × denominación; total billetes, monedas y efectivo.
5. Retenciones (Cod. Cliente, Valor).
6. Consignaciones (Cod. Cliente, Valor, Tipo) · Notas crédito · Desasignados · Faltantes SK (Cod. Cliente, Valor, SK).
7. Pregunta: «¿Se tienen recaudos en efectivo de clientes igual o superior a $10 Millones?» (SI/NO) + tabla Nombre del cliente / Cod. cliente / Monto.
8. Observaciones (texto con bloques `[RUTA MIXTA - CRÉDITOS]`, `[DEV. CRÉDITO (INF)]`).

## Configuracion — catálogos (columnas)

| Columnas | Catálogo | Ejemplo sintético |
|---|---|---|
| A–B | Auxiliares: Cédula, Nombre Completo | 1000000001 · AUXILIAR SINTETICO 01 |
| D | Código Ruta (`CAFnnn - Ciudad`) | CAF008 - PALMIRA (rutas y ciudades no son datos personales) |
| F | Tipo Consignación | Consignación, Transferencia, PSE, QR Bancolombia |
| H–I | Clientes: Código, Nombre | C0001 · CLIENTE SINTETICO 01 |

Volumen: ~1.300 filas de catálogo (mayoría clientes); ~3.780 legalizaciones desde 07/2026 (~30/día hábil, por confirmar).
