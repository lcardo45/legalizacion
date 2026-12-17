# Backlog de historias de usuario

19 historias · 156 criterios de aceptación · prioridad: 15 Alta, 3 Media, 1 Baja

| ID | Historia | Prioridad | Tamaño | Componente | # CA | Dependencias | Origen en Google |
|---|---|---|---|---|---|---|---|
| HU-01 | Capturar la legalización en la app de lienzo con la cuenta del vehículo | Alta | L | App | 11 | HU-02, HU-12, HU-13 | Portal «Legalización 2.0» (Apps Script, proyecto 1): pantalla «Ingresar Legalización» de cliente.html (datos del manifiesto, pestañas 1 a 5, «Agregar», balance CUADRADO/SOBRA/FALTA, borradores) y guardarLegalizacion; Definición v1.4 §1, §3, §4 y §5 |
| HU-02 | Validar datos generales y registrar la legalización en el flujo común | Alta | L | Flujo | 10 | HU-12, HU-13 | guardarLegalizacion y «Validaciones al guardar» (Código.gs, proyecto 1); hoja Legalización Cali › Historial_Legalizaciones; Catálogo v1.2 §1 y §6 |
| HU-03 | Validar los componentes de contado y las novedades | Alta | L | Flujo | 8 | HU-02 | Validaciones al guardar y reglas de cálculo (resumen-codigo.md, proyecto 1); Catálogo v1.2 §2, §3 y §5; Definición v1.4 §4 y §5.1 |
| HU-04 | Validar los componentes de crédito | Alta | M | Flujo | 6 | HU-02 | Reglas de cálculo de crédito (resumen-codigo.md, proyecto 1); Catálogo v1.2 §4; Definición v1.4 §3 y §5 |
| HU-05 | Calcular los balances y aplicar la tolerancia de más o menos mil pesos | Alta | L | Flujo | 7 | HU-03, HU-04 | Reglas de cálculo y obtenerTodosManifiestos (resumen-codigo.md, proyecto 1); Definición v1.4 §6; Catálogo v1.2 §6 |
| HU-06 | Versionar la legalización tras un rechazo | Alta | L | Flujo | 8 | HU-02, HU-08 | buscarLegalizacionPorManifiesto y guardarLegalizacion (Código.gs, proyecto 1: cada guardado era una fila nueva y la búsqueda devolvía la última); Resumen ejecutivo §2 y §7 |
| HU-07 | Revisar la bandeja de pendientes y el detalle completo | Alta | M | App | 11 | HU-02, HU-05, HU-17 | Módulo de Validación (Apps Script, proyecto 2: IndexInventarios.html, getManifiestosConNovedad, getHistorialAprobados) y registrarAprobacionInventario; Catálogo v1.2 VAL-AUD-005 |
| HU-08 | Aprobar o rechazar con motivo de catálogo y control de concurrencia | Alta | L | App | 10 | HU-07, HU-13 | registrarAprobacionInventario (Código.gs, proyecto 2) y el panel «Decisión del auxiliar de control» (Autorizar / Rechazar) de IndexInventarios.html; Definición v1.4 §7; Resumen ejecutivo §5 y §7 |
| HU-09 | Consultar legalizaciones por manifiesto con todas sus versiones | Alta | M | App | 9 | HU-02, HU-06 | buscarLegalizacionPorManifiesto y obtenerTodosManifiestos (Código.gs, proyecto 1) y la pantalla «Consultar y Generar Impresión de Legalizaciones» de cliente.html; Definición v1.4 §8; Catálogo v1.2 VAL-QRY |
| HU-10 | Imprimir los formatos de contado F-0073 y de crédito F-0092 | Alta | L | Flujo | 9 | HU-09 | poblarPlantillaImpresion y la hoja Plantilla del formato F-0073 (Código.gs, proyecto 1); Definición v1.4 §8; Resumen ejecutivo §2 y §6 |
| HU-12 | Administrar el personal activo de auxiliares | Alta | M | Lista | 9 | — | Pestaña Configuracion (auxiliares: columna A cédula, B nombre) y obtenerConfiguracion (Código.gs, proyecto 1) |
| HU-15 | Registrar la auditoría completa y controlar el acceso por rol | Alta | L | Flujo | 10 | HU-02, HU-08 | Nueva (no existía en Google): el portal era público dentro del dominio y la hoja se compartía por correo; riesgos R-01 y R-02 |
| HU-17 | Registrar y avisar los envíos rechazados por validación | Alta | M | Flujo | 6 | HU-02, HU-15 | Nueva (no existía en Google): el portal guardaba lo que pasaba la validación y el resto se perdía al cerrar la pantalla; riesgo R-10 y hallazgo H-03 del dictamen de C1-HU |
| HU-18 | Adjuntar comprobantes de pago en la legalización | Alta | M | App | 8 | HU-01, HU-02 | Nueva (no existía en Google): pedido de las ciudades en la reunión de validación del 25/11/2026 «Formato de Legalización - NutreFrios»; el dueño del proceso decidió incluir solo los comprobantes de pago en esta versión (D-23) |
| HU-19 | Validar los comprobantes de pago en el dictamen | Alta | M | App | 8 | HU-07, HU-08, HU-18 | Nueva (no existía en Google): pedido de las ciudades en la reunión de validación del 25/11/2026; el dueño del proceso decidió que el auxiliar valide los comprobantes de pago (D-23) |
| HU-11 | Ver el tablero informativo de legalizaciones | Media | L | Reporte | 8 | HU-02, HU-08 | Proyecto 3 «Indicadores» (web app doGet independiente) y proyecto 2; Resumen ejecutivo §2; RN-10 |
| HU-13 | Disponer de los catálogos de rutas, clientes, causales y tipos de consignación | Media | S | Lista | 6 | — | Pestaña Configuracion (rutas autorizadas columna D, tipos de consignación columna F) y obtenerConfiguracion (Código.gs, proyecto 1); Resumen ejecutivo §5 (catálogo de motivos) |
| HU-14 | Migrar el histórico de legalizaciones con trazabilidad | Media | L | Flujo | 8 | HU-02, HU-12 | Legalización Cali › Historial_Legalizaciones (3.782 filas desde 07/2026, columna V con el JSON de detalle y columnas H a Q de respaldo) |
| HU-16 | Notificar pendientes y rechazos _(propuesta)_ | Baja | M | Flujo | 4 | HU-02, HU-08 | Nueva (no existía en Google) |

## Por confirmar

- **HU-01**: el valor de nut_SRV_MaxFilasDetalle por tipo de detalle; ya no lo limita el canal, es solo un tope técnico de seguridad que se fija desde el histórico de 3.782 filas (dueño del proceso).
- **HU-01**: tipos de documento de los auxiliares externos (cédula de extranjería, PPT o pasaporte pueden ser alfanuméricos); si aplica, se usa TipoDocumento (dueño del proceso).
- **HU-01**: licencia, MFA, acceso condicional y uso compartido de la cuenta por vehículo (D-20; lo confirma Seguridad de la información o el Arquitecto del CoE, nunca Claude).
- **HU-02**: qué ciudad sale primero y en qué orden se habilitan las demás en nut_SRV_CiudadesHabilitadas (dueño del proceso; por omisión Cali, D-24).
- **HU-02**: códigos de operación de cada ciudad, que se guardan como dato de Auxiliares y Rutas (dueño del proceso).
- **HU-03**: si el código de cliente debe existir en LST - Servicios - Clientes; el sitio regional tiene 12 clientes frente a unos 1.300 del origen (carga con el dueño de la lista, ver HU-13).
- **HU-03**: si el control $10M aplica también al componente de contado de una ruta mixta (se asume que sí porque tiene componente contado; en ruta CREDITO no aplica, RN-07).
- **HU-04**: si la factura de referencia de crédito se valida contra un maestro de facturas; no existe maestro en el origen y se asume solo obligatoriedad.
- **HU-05**: desviación S-04 respecto de VAL-BAL-004 y VAL-REG-004: con la app de captura ya es posible bloquear el envío fuera de tolerancia; se mantiene registrar con marca, como el portal actual, salvo que el dueño del proceso pida el bloqueo en C1-HU.
- **HU-05**: si un registro fuera de tolerancia puede aprobarse o solo rechazarse; S-04 dice que el auditor lo rechaza con motivo (ver HU-08).
- **HU-06**: CA-06.5 y CA-06.8 (versión marcada «Posible duplicado» y traspaso de la vigencia) son propuesta del analista según H-02 del dictamen; el dueño del proceso las ratifica en C1-HU.
- **HU-06**: si el número de manifiesto es único en todo el país; si dos ciudades pueden repetirlo, la versión se identifica por manifiesto y ciudad (D-22; dueño del proceso).
- **HU-07**: cantidad de auditores y si hay suplentes (dueño del proceso).
- **HU-08**: textos exactos de los mensajes con el dueño del proceso.
- **HU-08**: si el motivo «Fuera de tolerancia» existe en el catálogo inicial y la lista completa de motivos (dueño del proceso y auxiliares de control).
- **HU-08**: si un registro fuera de tolerancia puede aprobarse (S-04 dice que el auditor lo rechaza).
- **HU-09**: conservación y consulta del histórico de más de 3 meses, y años de retención (Q-12, abierta; dueño del proceso y Arquitecto de Power Platform).
- **HU-09**: si los conductores necesitan consultar sus legalizaciones desde la app de captura; hoy no está en el alcance (la cuenta del vehículo solo captura).
- **HU-10**: el logo que lleva el formato (hoy el de Opperar desde una URL de Google): se guarda en la biblioteca de la solución y se referencia por variable de entorno (dueño del proceso).
- **HU-10**: si Caja necesita alguna vez consultar en línea; hoy solo recibe el formato impreso (A5).
- **HU-10**: si las seis ciudades usan el mismo F-0073 versión 4 y F-0092 versión 3; se asume que sí y no se crean formatos por ciudad (D-22).
- **HU-11**: tecnología del tablero con el CoE y el Arquitecto de Power Platform (Definición v1.4 §10) [VERIFICAR en C1-ARQ]: puede requerir licencia de Power BI; se prefiere una opción estándar y, si no, aprobación registrada.
- **HU-11**: las horas de corte de mañana y tarde (RN-10) y la regla de qué versiones cuentan en cada indicador (se propone: rutas y estados sobre versiones vigentes; rechazos sobre todas las versiones RECHAZADO).
- **HU-12**: quién es el administrador del personal activo y con qué frecuencia actualiza (alta rotación, Q-06).
- **HU-12**: si la lista de auxiliares del sitio regional se reutiliza o se mantiene la propia (supuesto S-01; la decisión es del Arquitecto de Power Platform).
- **HU-12**: si se carga el personal actual desde la pestaña Configuracion; el origen tiene 1.311 filas entre auxiliares, rutas, tipos de consignación y clientes.
- **HU-12**: quién administra el personal en cada ciudad y si un mismo auxiliar puede trabajar en dos ciudades (se asume que no: si cambia de ciudad, el administrador cambia el dato).
- **HU-13**: la carga de unos 1.300 clientes en la lista Clientes (el sitio regional tiene 12 registros) y su dueño (dueño de la lista de clientes).
- **HU-13**: el catálogo inicial de motivos de rechazo con los auxiliares de control.
- **HU-13**: los tipos de consignación vigentes (hoy en la columna F de Configuracion) y quién los mantiene en el catálogo.
- **HU-13**: si el dueño de la lista de Rutas acepta agregar la columna Ciudad y las rutas de Bogotá, Medellín, Pereira, Cartagena y Barranquilla; si no, Rutas pasa a lista propia de la solución, sin superar 6 listas (D-22).
- **HU-14**: conservación del histórico mayor a 3 meses (archivo en lista o biblioteca, exportación o vistas filtradas) y años de retención (Q-12, abierta; dueño del proceso y Arquitecto de Power Platform).
- **HU-14**: si todo el histórico desde 07/2026 se migra o solo los últimos 3 meses con archivo del resto.
- **HU-14**: si las filas del origen con el mismo manifiesto se tratan como versiones (CA-14.6 es la propuesta del analista según RN-11).
- **HU-15**: en C1-ARQ, dónde vive la bitácora de auditoría sin superar 6 listas (campos de la cabecera, historial de versiones o biblioteca).
- **HU-15**: plazo de conservación de la auditoría (Q-12 y política de retención).
- **HU-16**: si el PO acepta esta mejora (Propuesta): no figura en la línea base ni en el origen.
- **HU-16**: si se agrega un flujo programado de resumen diario, solo si la revisión de activadores del origen (Q-09, no clara) encuentra un activador por tiempo.
- **HU-17**: el valor N de nut_SRV_MaxEnviosDiaCedula (hoy hay hasta 25 rutas por día en total; dueño del proceso).
- **HU-17**: dónde vive la entrada del envío rechazado dentro del límite de 6 listas (bitácora de HU-15; Arquitecto de Power Platform en C1-ARQ).
- **HU-17**: plazo de conservación de estas entradas (Seguridad de la información y CoE).
- **HU-18**: si alguna consignación o pago debe llevar comprobante obligatorio (hoy opcional; dueño del proceso).
- **HU-18**: los valores de nut_SRV_MaxComprobantes y nut_SRV_MaxTamanoComprobanteMB (propuestos 10 y 5 MB).
- **HU-19**: el motivo «Comprobante de pago no válido» en el catálogo de causales del dictamen (dueño de la lista de causales; HU-13).
- **HU-19**: si un comprobante No válido obliga a rechazar o el auditor puede autorizar con observación (se propone que decida el auditor, CA-19.6).
