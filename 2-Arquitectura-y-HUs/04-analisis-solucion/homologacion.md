# Homologación Google → Microsoft 365 / Power Platform — SD-2026-0015

Principio: **no es traducción componente a componente**. El patrón «hoja compartida + scripts + web apps públicas» (riesgo R-03) se reemplaza por captura separada, un flujo común auditable, listas tipadas y una app interna por rol. Fuente del origen: `1-Entendimiento/extraccion-google/` (solo lectura) y la línea base funcional (Definición v1.4, Catálogo v1.2, Modelo físico v1.2).

| # | Origen (Google) | Destino | Patrón | Justificación | Riesgo | Decisión |
|---|---|---|---|---|---|---|
| 1 | Hoja «Legalización Cali» › `Historial_Legalizaciones` (22 columnas, 3.782 filas) | `LST - Servicios - Legalizaciones` (cabecera por versión) | Hoja como BD → lista tipada con índices | Columnas tipadas, estado cerrado, versionamiento y auditoría; sin `getDataRange` completo (R-04) | Umbral de 5.000 (D-06) | Migrar (D-04, D-11) |
| 2 | Columna V «JSON Detalle» + respaldo H–Q | `LST - Servicios - Legalizacion Lineas` (`TipoLinea`, `AfectaBalance`) | JSON en celda → lista hija | Una fila por detalle, filtrable; los 12 detalles del Modelo físico en una lista (A9) | Registros reconstruidos (HU-14) | Migrar con marca `Reconstruido` |
| 3 | `Configuracion` A–B (auxiliares: cédula, nombre) | `LST - Servicios - Auxiliares` (propia) | Catálogo editable por el negocio | No existe maestro en el sitio regional; baja lógica, columna única | Datos personales | Crear (HU-12) |
| 4 | `Configuracion` D (rutas autorizadas) | `LST - Servicios - Rutas` (reutilizada) | Reutilizar catálogo | Ya existe con 82 rutas y código de operación (S-01) | Dueño externo | Reutilizar en solo lectura |
| 5 | `Configuracion` F (tipos de consignación) | `Choice` `TipoConsignacion` en Líneas; el flujo lee las opciones vigentes | Lista corta y estable → opción | Evita una séptima lista; actualización sin editar el flujo | Opciones fijas en Forms v1 | D-13 |
| 6 | `Configuracion` H–I (~1.300 clientes) | `LST - Servicios - Clientes` (reutilizada; hoy 12) | Reutilizar catálogo | Evita duplicar maestros | Carga pendiente con el dueño | Reutilizar; carga acordada (HU-13) |
| 7 | — (no existía) motivos de rechazo | `LST - Servicios - Causales` (reutilizada, `TipoCausal = Legalización`) | Catálogo de motivos | Dictamen analizable (RN-13) | Falta la opción «Legalización» | Reutilizar con acuerdo |
| 8 | Proyecto 1 «Legalización 2.0»: SPA `index.html` (captura) servida por `doGet` público | **App de lienzo de teléfono** «App - Servicios - Captura Legalización Cali» con cuenta corporativa por vehículo → flujo adaptador «Recepción Captura» | HtmlService → app de lienzo (se conservan pestañas, «Agregar», balance en vivo y borradores) | Experiencia que el negocio conoce; identidad corporativa del vehículo; conductor elegido de la lista (sesión 2) | Cuenta compartida por varios conductores (D-20); envío requiere conexión | D-19, D-20 |
| 9 | `guardarLegalizacion` + «Validaciones al guardar» del cliente | **Flujo común** «Registrar Legalizacion» (hijo) con contrato JSON | Lógica del cliente → flujo auditable | Reglas en una sola fuente (RG-03.3); independiente del canal (RNF-16); reproceso por `IdOrigen` | Tiempo de respuesta < 120 s | D-03 |
| 10 | Reglas de cálculo de balances (cliente `index.html`) | Flujo común (expresiones documentadas) | Cálculo en el servidor | La app de captura muestra una vista previa con las mismas reglas; el cálculo oficial y la tolerancia (en variable) están en el flujo | Desviación S-04 | HU-05 |
| 11 | `idRegistro = 'REG-' + epoch` y búsqueda «última fila» por manifiesto | `LegalizacionId` (Title) + `Version`, `RegistroOrigen`, `RegistroAnterior`, `Vigente` | Sobrescritura implícita → versionamiento explícito | RN-11; nunca reemplaza el registro anterior | Concurrencia (D-08) | HU-06 |
| 12 | Sin `LockService` ni control de duplicados | Simultaneidad grado 1 en el adaptador + `IdOrigen` único + «Posible duplicado» | Cola con reproceso | Evita duplicados y versiones repetidas | Irreversible en el desencadenador | D-08 |
| 13 | Proyecto 2 «Módulo de Validación» (web app): bandeja, detalle, decisión | **App de lienzo** «App - Servicios - Validación Legalización Cali» con la misma estructura del módulo actual (pendientes, historial auditado, detalle por categoría, Autorizar/Rechazar) + envíos rechazados | HtmlService → app de lienzo que conserva el módulo (D-21) | Acceso por grupo; delegable; WCAG 2.1 AA | Delegación (D-06) | HU-07 |
| 14 | `registrarAprobacionInventario` (sin bloqueo, re-dictaminable, sin segregación) | Flujo «Dictaminar Legalizacion» (Power Apps V2): grupo, segregación, `If-Match` | Escritura directa → flujo con controles | Dictamen irreversible (RN-12), concurrencia (CA-08.5), R-02 | Riesgo residual v1 (identidad) | D-07, D-08 |
| 15 | `getUserEmail()` / `auditor_anonimo@…` | Identidad de Entra ID del usuario de la app; `Auditor` (Persona) | Sesión de Google → cuenta corporativa | Trazabilidad real del auditor | — | HU-08 |
| 16 | `buscarLegalizacionPorManifiesto`, `obtenerTodosManifiestos` | Pantalla Consulta de la app (filtro delegable por `Manifiesto` y fechas) | Lectura completa → consulta indexada | Rendimiento y solo lectura | Ventana de 3 meses | HU-09 |
| 17 | Pestaña `Plantilla` F-0073 + `poblarPlantillaImpresion` (máx. 16 filas por bloque) + `onEdit` D8 | Flujo «Generar Formato» (HTML → PDF por OneDrive) con la plantilla del formato aprobado actual (`print-area` F-0073 v4 y `print-area-credito` F-0092 v3 de cliente.html) | Hoja como formato → plantilla HTML generada | Todas las filas, marca por estado, versión; sin reimpresión por edición de celda | Fidelidad de la conversión [VERIFICAR] | D-09 |
| 18 | `onOpen` (menú «Opperar Cali» y ayuda) | No se homologa | Descartado | Era ayuda para la reimpresión en la hoja | — | Retirar |
| 19 | Proyecto 3 «Dashboard de Analítica Operativa» (Chart.js, lee toda la hoja) | Pantalla Tablero + flujo «Indicadores» (alternativa Power BI) | Reporte → ruta analítica separada | Sin metas ni semáforos (RN-10); cifras exactas | Licencia Power BI si se elige | D-10 |
| 20 | `obtenerMapaClientes` | Búsqueda en Clientes reutilizada | Diccionario en memoria → lista | Fuente única | Carga pendiente | HU-13 |
| 21 | ID literal de la hoja en proyectos 2 y 3 | Variables `nut_SRV_*` y referencias de conexión | Nada literal | R-05 | — | `variables-y-referencias.json` |
| 22 | Web app pública (`XFrameOptionsMode.ALLOWALL`, accesible sin sesión) | Sin superficie pública: apps compartidas solo con grupos de seguridad; datos en listas con permisos propios | Exposición → mínimo privilegio | R-01 | Cuenta del vehículo usada fuera del teléfono (mitigado con acceso condicional, D-20) | D-07 |
| 23 | — (no existía) bitácora y envíos rechazados | Filas `EVENTO` en Legalizacion Lineas | Nuevo control | HU-15, HU-17 (H-03) | Propietarios del sitio | D-05 |
| 24 | — (no existía) avisos | Flujo «Notificar» (Outlook a grupos) | Nuevo | HU-16, HU-17 | — | D-12 |
| 25 | Formulario «formato legalización abonos» y su hoja | **Fuera de alcance** (proceso P3 de abonos) | No se migra | Decisión del entendimiento | Apagado de Google 15/12/2026 sin destino | Registrar; extraer copia de solo lectura si el dueño la necesita |
| 26 | Script que regenera opciones de «RELACIÓN DE ABONOS» | No encontrado / fuera de alcance | — | — | — | Sin acción |

## Antipatrones evitados

- No se replica la hoja: ni una lista por pestaña ni columna JSON.
- No hay puente con Google (ningún conector de Google; extracción única antes del 15/12/2026).
- La web app pública no se reemplaza por otra superficie pública con datos.
- La reimpresión por edición de celda (`onEdit`) se reemplaza por generación a demanda sin almacenar el documento.
