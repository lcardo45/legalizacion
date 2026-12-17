# Listas existentes en el sitio SharePoint DEV (tablero de informes diarios, regional sur)

Leído 2026-11-19 con PnP (solo lectura, registro de la organización). Insumo para el Análisis de Solución: reutilizar en vez de duplicar.

| Lista | Ítems | Columnas (interno · tipo · obligatoria) | Uso posible en esta iniciativa |
|---|---|---|---|
| LST - Servicios - Rutas | 82 | Title (Nombre de la ruta) · Suplemento · TipoRuta (Choice, req) · CodigoOperacion (req) · Activa | Reemplaza `Configuracion!D` (rutas autorizadas); filtrar por operación |
| LST - Servicios - Clientes | 12 | Title (Razón social) · CodigoCliente (req) · Ciudad · Activo | Reemplaza `Configuracion!H:I` (~1.300 clientes; hoy 12 cargados) |
| LST - Servicios - Operaciones | 9 | Title · Codigo (req) · NombreCheckList · PuestoExpedicion · CentroSap · umbrales CxS/productividad · VigenciaDesde · ventanas check list · Activa · AplicaVolumen · MetaFacturasRuta | Dimensión de escalamiento regional (operación AC Cali, etc.) |
| LST - Servicios - Causales | 6 | Title (Causal) · TipoCausal (Choice) · Area (Choice) · Definicion · Activa | Posibles causales de devolución / rechazo (agregar tipo «Legalización») |
| LST - Servicios - Vehiculos | 96 | Title (Placa) · CodigoEquipo · TipoVehiculo · Proveedor · CapacidadVolumen · Ciudad · CodigoOperacion · AplicaCheckList · Activo | No aplica directamente |
| LST - Servicios - Cargas diarias | 2 | (biblioteca) | No aplica |

Faltan en el sitio (a crear por esta iniciativa): maestro de auxiliares de distribución (cédula, nombre, operación, empleador), legalizaciones (cabecera), detalle de legalización por concepto, tipos de consignación, abonos y su recaudo.
