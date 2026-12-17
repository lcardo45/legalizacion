# Decisiones de arquitectura — Iniciativa SD-2026-0015 · Liquidador y Legalización de Caja - Cali

Unidad Servicios (SRV) · Formato D-NN (documentacion-nutresa › registro-decisiones). Todas en estado **propuesta** hasta C1-ARQ: las acepta el Arquitecto de Power Platform (nombre y fecha los registra la persona con `estado.py compuerta C1-ARQ`). Sesión 3 (2026-11-25): D-22 (alcance nacional), D-23 (comprobantes de pago) y D-24 (producto mínimo antes del 15/12/2026); D-20 actualizada (dominio de las cuentas sin definir). Las desviaciones de construcción irán aparte como DES-NN en `desviaciones/`.

Fuentes Microsoft Learn citadas al final de cada decisión; lo no confirmado queda `[VERIFICAR]`.

---

## D-01 · Entorno de construcción y paso final (2026-11-23) — Estado: propuesta
**Contexto:** regla 0.10.0 del programa y decisión de la persona: las Fases 1 a 3 se construyen en el entorno personal de desarrollador del acelerador; `NUT-PP-SRV-DEV` solo recibe la solución terminada. El sitio de SharePoint DEV es el del tablero de informes diarios de la regional sur (`config/DEV.json › sitio_sharepoint_dev`).
**Opciones evaluadas:**
1. Construir en el entorno personal y pasar en el paso final a NUT-PP-SRV-DEV — conforme a 0.10.0; aísla el trabajo en curso.
2. Construir directo en NUT-PP-SRV-DEV — es lo que dice la Política v6.0 escrita, pero el programa la cambió (2026-11-17).
**Decisión:** opción 1. Solución no administrada «Sol - SRV - Liquidador y Legalización de Caja - Cali», publicador `nut`. El sitio va siempre por `nut_SRV_SitioUrl`.
**Regla relacionada:** gobierno-nutresa principio 2 (0.10.0); RNF-01.
**Consecuencias:** las conexiones del entorno personal son de prueba; en el paso final se rehacen con la cuenta de servicio mediante referencias de conexión. La app no se comparte desde el entorno personal. Sin costo adicional.
**Verificado en Microsoft Learn:** no aplica (decisión del programa).

## D-02 · Canal de captura de la versión 1: Microsoft Forms de grupo, temporal (2026-11-23) — Estado: sustituida por D-19
> **Sustituida por D-19 (sesión 2, 2026-11-24).** El dueño del proceso decidió capturar en una app de lienzo con cuenta corporativa por vehículo. Se conserva el texto como historia de la decisión.
**Contexto:** los auxiliares de distribución (hasta 25 rutas por día, hasta 6 externos) no tienen cuenta corporativa; el CoE no ha respondido sobre Power Pages ni cuentas genéricas (R-08, R-10). HU-01.
**Opciones evaluadas:**
1. **Microsoft Forms con «Cualquiera puede responder»**, propiedad de un grupo de Microsoft 365 del proceso — estándar, sin licencia para quien responde; sin filas repetibles, sin cálculo en vivo, sin catálogos dinámicos y sin identidad.
2. App de lienzo con cuentas corporativas o genéricas — exige cuenta de trabajo por persona; las cuentas genéricas compartidas rompen la trazabilidad y dependen del CoE.
3. Power Pages + Dataverse — captura con identidad externa; premium y excepción de Dataverse (ver D-16).
**Decisión:** opción 1 para la versión 1, con el formulario como **solo captura**: entrega un contrato JSON al flujo común (D-03) y no escribe en listas.
**Regla relacionada:** tabla maestra de homologación (Forms para población F1); estándar primero; RNF-15, RNF-16, RNF-23.
**Consecuencias:** el enlace se comparte solo por el coordinador y se rota cambiando `nut_SRV_UrlFormulario` (en la práctica, un formulario nuevo o restablecer el enlace [VERIFICAR mecanismo de rotación sin recrear el formulario]); controles compensatorios RNF-24; desviaciones S-04 y S-05. «Cualquiera puede responder» depende del ajuste del tenant «Enviar un vínculo al formulario y recopilar respuestas» del centro de administración de Microsoft 365 (activo por omisión) [VERIFICAR estado en el tenant con TI]. El formulario no puede tener preguntas de carga de archivos (las desactiva para respuestas anónimas). Formulario de grupo: el desencadenador exige pegar el Id a mano (`nut_SRV_FormularioId`). Costo: cero.
**Verificado en Microsoft Learn:** [Administrator settings for Microsoft Forms](https://learn.microsoft.com/microsoft-forms/administrator-settings-microsoft-forms) · [Microsoft Forms connector — Known issues](https://learn.microsoft.com/connectors/microsoftforms/) · [Forms service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-forms-service-description).

## D-03 · Flujo común con contrato de datos JSON versionado (2026-11-23) — Estado: propuesta
**Contexto:** la versión 2 debe cambiar el canal sin tocar listas, reglas ni la app (RNF-16, CA-01.7). En Google la validación vivía en el cliente HTML y el guardado en `guardarLegalizacion`.
**Opciones evaluadas:**
1. **Flujo hijo «Flow - Servicios - Registrar Legalizacion»** (desencadenador manual con una entrada de texto `Contrato`, responde con «Respond to a Power App or flow») llamado por un flujo adaptador por canal — estándar, viaja en la solución, se enlaza solo al importar.
2. Un solo flujo con el desencadenador de Forms — acopla reglas al canal; la versión 2 obligaría a rehacerlo.
3. Desencadenador HTTP — premium y la URL con firma es un secreto.
**Decisión:** opción 1. Adaptador «Flow - Servicios - Recepcion Captura Legalizacion» (desencadenador de Power Apps V2 con el contrato como texto → toma la cuenta del vehículo de los encabezados del desencadenador → «Ejecutar un flujo secundario» → responde a la app con el resultado). _Actualizado en la sesión 2: antes era el adaptador de Forms (D-02, sustituida)._ Contrato `VersionContrato` 1.1: `canal` (APP_CAPTURA), `idEnvio` (GUID de la app), `fechaEnvio`, `cuentaVehiculo` (la pone el adaptador, nunca la app), `cabecera{fechaOperacion, manifiesto, cedula, nombreConductor, ruta, tipoRuta, tieneCreditoMixto, valorManifiestoContado, valorManifiestoCredito, control10M, observaciones}`, `detalles[{tipoLinea, fila, campos…}]`. El flujo común valida (HU-02 a HU-04), calcula balances y tolerancia (HU-05), versiona (HU-06), escribe cabecera, líneas y eventos (HU-15, HU-17) y llama a «Notificar». Prueba de contrato (CA-01.7): un segundo flujo manual de prueba invoca el mismo hijo con canal `PRUEBA_CONTRATO`.
**Regla relacionada:** separar captura de análisis; lógica en flujos auditables; P-HTTP.
**Consecuencias:** el hijo usa conexiones **incrustadas** (no del usuario que lo ejecuta); padre e hijo se crean en la misma solución; el hijo debe responder en menos de 120 s (25 envíos al día: holgado). Sin costo adicional.
**Verificado en Microsoft Learn:** [Create child flows](https://learn.microsoft.com/power-automate/create-child-flows) · [Use asynchronous responses (120 s)](https://learn.microsoft.com/power-automate/guidance/coding-guidelines/asychronous-flow-pattern).

## D-04 · Modelo de 6 listas: 3 propias y 3 reutilizadas (2026-11-23) — Estado: propuesta
**Contexto:** el Modelo físico v1.2 tiene 13 entidades (R-09); la regla A9 limita a 6 listas relacionadas; el sitio regional ya tiene Rutas, Clientes y Causales (S-01).
**Opciones evaluadas:**
1. **Cabecera + una lista de líneas con `TipoLinea` y `AfectaBalance` + Auxiliares propia + 3 catálogos reutilizados** — 6 listas.
2. Una lista por entidad del modelo físico — 13+ listas: regla de corte A9 (Rojo) y joins de búsqueda por encima del umbral.
3. Dataverse — premium/excepción sin necesidad (no hay seguridad por registro ni más de 6 entidades tras consolidar).
**Decisión:** opción 1. Operación como código de texto (igual que `Rutas.CodigoOperacion`) en vez de búsqueda a Operaciones; tipos de consignación y denominaciones como `Choice`; Auxiliares propia porque el sitio no tiene maestro de auxiliares. Rutas, Clientes y Causales en solo lectura, sin crearlas ni modificarlas sin acuerdo con su dueño (falta la opción «Legalización» en `TipoCausal` y la carga de ~1.300 clientes).
**Regla relacionada:** A9; sharepoint-datos › modelo-datos (una lista por entidad, catálogos con búsqueda); P-DATAVERSE.
**Consecuencias:** la integridad cabecera-líneas la garantiza el flujo (escribe líneas solo si la cabecera existe y, si falla, marca el error y reprocesa por `IdOrigen`). La app lee las líneas filtrando por la búsqueda indexada `Legalizacion`. Dependencia organizacional con el dueño de las listas regionales (riesgo RA-05).
**Verificado en Microsoft Learn:** [SharePoint limits](https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits).

## D-05 · Bitácora de auditoría y envíos rechazados dentro de 6 listas (2026-11-23) — Estado: propuesta
**Contexto:** HU-15 (cada acción con usuario, fecha, acción, estado anterior y nuevo, versión; no editable) y HU-17 (todo envío rechazado se guarda con IdOrigen, manifiesto y motivos, sin crear la legalización). No cabe una séptima lista.
**Opciones evaluadas:**
1. Historial de versiones de SharePoint — gratis y automático, pero no registra eventos sin elemento (envíos rechazados), no se consulta de forma delegable desde la app y los propietarios del sitio pueden borrar versiones.
2. Columna de bitácora (texto multilínea con anexado) en la cabecera — no cubre envíos rechazados (no hay cabecera) y no es filtrable.
3. **Filas `TipoLinea = EVENTO` en Legalizacion Lineas**, con `Accion`, `FechaEvento`, `UsuarioAccion`, `Actor`, `EstadoAnterior`, `EstadoNuevo`, `VersionEvento`, `IdOrigenEnvio`, `MotivosValidacion`, `Atendido`; búsqueda `Legalizacion` vacía para los envíos rechazados — consultable, delegable e indexada.
4. Biblioteca de documentos con un archivo JSON por evento — sería la séptima lista.
**Decisión:** opción 3, complementada con el historial de versiones (50 versiones mayores) en las 3 listas propias como segunda evidencia. Los usuarios finales solo leen; escriben los flujos con la cuenta de servicio (D-07), lo que cumple CA-15.2 para usuarios finales.
**Regla relacionada:** RN-21; RNF-18, RNF-25; ≤ 6 listas.
**Consecuencias:** la lista de líneas crece más (~3 eventos por legalización) y mezcla detalle y auditoría: todo filtro debe empezar por una columna indexada (`Legalizacion`, `Accion`, `FechaEvento`). Riesgo residual: los propietarios del sitio regional pueden editar o borrar filas; mitigación: propietarios mínimos y, si Seguridad lo exige, etiqueta de retención de Microsoft Purview que declare registro sobre los elementos EVENTO (lo aplica TI) [VERIFICAR disponibilidad de etiquetas de registro en el tenant].
**Verificado en Microsoft Learn:** [Learn about records management](https://learn.microsoft.com/purview/records-management#records) · [Retention for SharePoint (list items with retention labels)](https://learn.microsoft.com/purview/retention-policies-sharepoint).

## D-06 · Volumetría, índices y conservación de más de 3 meses (2026-11-23) — Estado: propuesta (Q-12 abierta)
**Contexto:** ~650 cabeceras al mes + 3.782 del histórico (≈ 12.000 al cierre del primer año); ~15 líneas y eventos por cabecera (≈ 10.000 al mes; ≈ 160.000 al año). El umbral de vista es 5.000 elementos y no se puede cambiar en SharePoint Online.
**Opciones para conservar más de 3 meses (Q-12):**
1. **Todo en las listas, sin archivo**, con consultas que siempre filtran primero por columna indexada y ventana máxima (`nut_SRV_VentanaConsultaMeses` = 3) — capacidad holgada (30 millones de elementos por lista); sin trabajo adicional.
2. Archivo anual: un flujo programado exporta lo mayor a N años como CSV/JSON a una biblioteca y lo retira de las listas — exige una séptima lista (biblioteca) o la biblioteca de otro dueño; agrega operación.
3. Política o etiqueta de retención de Purview (retener N años y eliminar) — la define TI/Seguridad; complementa la 1.
**Decisión propuesta:** opción 1 + opción 3 cuando Seguridad fije los años de retención. Índices: Legalizaciones (15 de 20): `IdOrigen` (única), `Manifiesto`, `RegistroOrigen`, `Vigente`, `PosibleDuplicado`, `Operacion`, `FechaOperacion`, `FechaRegistro`, `CedulaAuxiliar`, `Auxiliar`, `Ruta`, `TipoRuta`, `FueraTolerancia`, `Estado`, `Auditor`. Líneas (10 de 20): `IdOrigen` (única), `Legalizacion`, `Manifiesto`, `TipoLinea`, `CodigoCliente`, `Accion`, `FechaEvento`, `IdOrigenEnvio`, `CedulaEnvio`, `Atendido`. Los índices se crean **antes** de cargar datos (agregar o quitar un índice se bloquea por encima de 20.000 elementos).
**Regla relacionada:** sharepoint-datos regla 3; RNF-11; delegación en Power Apps.
**Consecuencias:** en la app solo filtros delegables (`=`, rangos de fecha, `And`) sobre columnas indexadas; `IsBlank` y `Not` no delegan en SharePoint. Las vistas filtran primero por el índice más selectivo (p. ej., bitácora de 30 días). El tablero no agrega en la app (D-10).
**Verificado en Microsoft Learn:** [List view threshold 5.000](https://learn.microsoft.com/troubleshoot/sharepoint/lists-and-libraries/items-exceeds-list-view-threshold) · [Index limit 20.000 al agregar índice](https://learn.microsoft.com/troubleshoot/sharepoint/lists-and-libraries/fails-filtering-sharepoint-column) · [SharePoint limits (30 millones)](https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits) · [Delegación SharePoint](https://learn.microsoft.com/power-apps/maker/canvas-apps/connections/connection-sharepoint-online#power-apps-delegable-functions-and-operations-for-sharepoint). Máximo de 20 índices por lista: [VERIFICAR en la documentación de SharePoint Online] (la referencia hallada es de SharePoint Server).

## D-07 · Seguridad, permisos propios y segregación (2026-11-23) — Estado: propuesta
**Contexto:** el sitio es compartido con el tablero regional; los datos son financieros y personales (R-01, R-02, HU-15). Caja no tiene acceso.
**Opciones evaluadas:**
1. Permisos heredados del sitio — expone los datos a todos los miembros del tablero regional.
2. **Permisos propios en las 3 listas propias por grupos**, escritura solo por flujos con la cuenta de servicio — mínimo privilegio.
3. Seguridad por registro — no se necesita en el piloto (una sola operación); sería excepción.
**Decisión:** opción 2. Grupos de SharePoint con grupos de seguridad de Entra anidados (los crea TI): Auditores (lectura de Legalizaciones, Líneas y Auxiliares), Información (lectura de Legalizaciones y Líneas), Tablero (sin acceso a listas: los indicadores los calcula un flujo con la conexión de servicio), Vehículos (lectura de Auxiliares, vista de activos, y de Rutas; sin acceso a Legalizaciones ni Líneas; D-20), Administración del personal (Contribuir en Auxiliares; propuesto un nivel «Contribuir sin eliminar» si TI lo crea), cuenta de servicio (Contribuir en las 3 propias, lectura en las reutilizadas). Autorización en flujos: el adaptador de captura verifica que la cuenta del vehículo pertenezca a `nut_SRV_GrupoVehiculos`; el dictamen verifica pertenencia al grupo de auditores con «Enviar una solicitud HTTP a SharePoint» (estándar) y la segregación con `Auxiliares.UsuarioAuditorVinculado`; la app consulta los roles al abrir con el flujo «Roles».
**Regla relacionada:** sharepoint-datos regla 8 (permisos propios con justificación); RNF-08, RNF-17; Office 365 Groups no es Business en BASE (no se usa).
**Consecuencias:** romper herencia en listas vacías (no hay límite práctico con < 100.000 elementos). Riesgo residual R-02 aceptado por el PO (casilla de confirmación, motivo «Envío no válido o suplantación», alerta por envíos por cédula) y riesgo de la cuenta compartida por vehículo (D-20). La lectura de Rutas por el grupo Vehículos se acuerda con el dueño de la lista regional. Sin compartir por enlace. Sin costo.
**Verificado en Microsoft Learn:** [SharePoint limits (romper herencia > 100.000)](https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits) · [Create child flows — conexiones incrustadas](https://learn.microsoft.com/power-automate/create-child-flows).

## D-08 · Concurrencia: registro serializado y dictamen con control optimista (2026-11-23) — Estado: propuesta
**Contexto:** CA-06.6 (dos envíos simultáneos del mismo manifiesto) y CA-08.5 (dos auditores sobre la misma legalización). En Google no había bloqueo.
**Opciones evaluadas:**
1. **Registro:** control de simultaneidad del adaptador de captura (o del hijo) con grado 1 (serializa ~25 envíos/día) + comprobación posterior en el hijo (si quedan dos vigentes, la más reciente pasa a «Posible duplicado»).
2. **Dictamen:** el flujo relee el elemento y escribe con «Enviar una solicitud HTTP a SharePoint» con `If-Match` (ETag recibido de la app); si cambió, responde «ya dictaminada» — control optimista real.
3. Bloqueo con columna «EnProceso» — frágil si el flujo falla.
**Decisión:** 1 + 2.
**Regla relacionada:** RG-06.2, RG-08.1; patrón cola con reproceso.
**Consecuencias:** el control de simultaneidad es irreversible en el desencadenador (recrear el desencadenador para quitarlo); con simultaneidad activa caben 10 + grado ejecuciones en espera. En la versión 2 el adaptador nuevo repite el grado 1 o el hijo aplica la comprobación. Simultaneidad en el desencadenador manual del hijo y de Power Apps: **verificado en DEV (hija 14, 2026-12-15): no se admite** («InvalidConcurrencyConfiguration»: un desencadenador Request con acción de respuesta síncrona no acepta control de simultaneidad). Se aplica solo la comprobación posterior en Registrar: tras crear la cabecera relee las versiones del manifiesto y, si otra con la misma versión tiene Id menor, renumera la suya a mayor + 1 como «Posible duplicado» y no vigente (CA-06.6 probado).
**Verificado en Microsoft Learn:** [Limits — concurrency](https://learn.microsoft.com/power-automate/limits-and-config#concurrency-looping-and-debatching-limits) · [Optimize triggers — concurrency control](https://learn.microsoft.com/power-automate/guidance/coding-guidelines/optimize-power-automate-triggers#use-trigger-concurrency-control) · [Forms connector known issues](https://learn.microsoft.com/connectors/microsoftforms/).

## D-09 · Formatos F-0073 y F-0092 en PDF (2026-11-23) — Estado: propuesta
**Contexto:** HU-10: todas las filas (sin el límite de 16 de la hoja), marca «PENDIENTE DE VALIDACIÓN»/«RECHAZADO», versión impresa, constancia física «Recibido por Caja»; el documento no se almacena (RG-10.2).
**Opciones evaluadas:**
1. **Plantilla HTML en el flujo «Generar Formato» + «Convertir archivo» de OneDrive for Business a PDF** — estándar; filas con `Select` + `join()` en una tabla HTML (crece sin límite); marca por CSS; archivo HTML temporal en el OneDrive de la cuenta de servicio, se borra al terminar; el PDF se devuelve a la app.
2. «Rellenar una plantilla de Microsoft Word» (Word Online Business) + convertir a PDF — el conector Word Online (Business) es **premium**; requeriría aprobación y licencia Power Automate Premium para quienes lo ejecutan.
3. Función `PDF()` de Power Apps — **experimental**, no apta para producción.
4. `Print()` desde una pantalla de la app — estándar, pero la paginación de muchas filas depende del navegador y no garantiza el formato A5.
**Decisión:** opción 1. **Actualizado en la sesión 2:** la plantilla HTML es la del formato aprobado actual (`print-area` y `print-area-credito` de cliente.html del portal: F-0073 versión 4 y F-0092 versión 3 - CONTROL CARTERA), con las clases de Tailwind pasadas a estilos en línea (la conversión no carga hojas externas), la misma marca de agua y los mismos textos; el logo sale de `nut_SRV_LogoFormatoUrl`. La app de validación muestra la misma plantilla como vista previa (control de texto HTML) con las pestañas «Formato de Caja (Contado)» y «Formato de Cartera (Crédito)» y el botón «Imprimir o guardar en PDF». La plantilla se guarda versionada en la solución (acción Redactar del flujo); alternativa si el director de operaciones pide editarla sin desplegar: un archivo en la biblioteca predeterminada del sitio, con acuerdo del dueño del sitio.
**Regla relacionada:** homologacion-google › plantillas-docs (HTML por omisión, Word premium); RG-10.1; estándar primero.
**Consecuencias:** OneDrive for Business es Business en BASE pero **no** figura en NEGOCIO (referencia): si se aplica NEGOCIO, pedir al CoE incluirlo. Fidelidad de CSS de la conversión (marca en cada página, saltos de página) [VERIFICAR con prueba en DEV]; devolver el PDF a la app como archivo o base64 en «Respond to a Power App or flow» [VERIFICAR tipo de salida «Archivo»]. Sin costo de licencias.
**Verificado en Microsoft Learn:** [Word Online (Business) en la lista de conectores premium](https://learn.microsoft.com/connectors/connector-reference/connector-reference-premium-connectors) · [Convert file (OneDrive)](https://learn.microsoft.com/power-automate/forms/how-to#convert-an-attachment-on-a-form-to-pdf-or-another-file-type) · [Conversión a PDF admite htm/html](https://learn.microsoft.com/graph/api/driveitem-get-content-format?view=graph-rest-1.0#query-parameters) · [PDF function (experimental)](https://learn.microsoft.com/power-platform/power-fx/reference/function-pdf).

## D-10 · Tablero informativo (2026-11-23) — Estado: propuesta
**Contexto:** HU-11: conteos, estados, tiempo de validación por corte y auditor, rechazos por motivo, rankings «Solo informativo», filtros, cifras iguales a la lista; coordinadores y jefes solo lectura.
**Opciones evaluadas:**
1. **Pantalla «Tablero» en la app + flujo «Indicadores»** (Power Apps V2): recibe el periodo y filtros, lee con paginación filtrando por `FechaOperacion` indexada, agrega en el flujo y devuelve JSON; la app pinta tarjetas y gráficos estándar — sin licencia adicional; los coordinadores no necesitan acceso a las listas; cifras exactas (sin límite de 500/2.000 filas de la app).
2. **Power BI** sobre las listas — mejor analítica; cada lector necesita Power BI Pro o PPU salvo capacidad Premium/Fabric F64 o mayor; actualización programada hasta 8 veces al día con Pro.
3. Vistas de lista con agrupaciones — no calcula tiempos ni porcentajes.
**Decisión propuesta:** opción 1 en la versión 1. Opción 2 queda como alternativa si el CoE confirma que los lectores ya tienen Pro/PPU o capacidad F64 [VERIFICAR licencias del tenant]; en ese caso se construye con powerbi-analitica (fuente: las mismas listas; modelo: hechos Legalizaciones y Líneas, dimensiones Ruta, Auxiliar, Causal, Fecha; seguridad: área de trabajo restringida al grupo del tablero; RLS por operación cuando se sumen sedes).
**Regla relacionada:** separar captura de análisis; estándar primero; RG-11.x.
**Consecuencias:** el flujo consume solicitudes de Power Platform del usuario que lo invoca (6.000 al día con licencia de Microsoft 365); con 3 meses (~2.000 cabeceras) cabe holgado. Los gráficos de la app son básicos.
**Verificado en Microsoft Learn:** [Licencias para ver contenido compartido](https://learn.microsoft.com/power-bi/explore-reports/end-user-shared-with-me) · [Scheduled refresh (8/día Pro)](https://learn.microsoft.com/power-bi/connect-data/refresh-scheduled-refresh#scheduled-refresh) · [Request limits (6.000 Microsoft 365)](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#office-365-license-questions) · [Data row limit 500/2.000](https://learn.microsoft.com/power-apps/maker/canvas-apps/working-with-data-sources#working-with-tables).

## D-11 · Migración del histórico (2026-11-23) — Estado: propuesta
**Contexto:** HU-14: 3.782 filas con «JSON Detalle» (col. V) y respaldo en H–Q; valores de relleno («S/N», «HISTÓRICO»); varias filas por manifiesto; extracción antes del 15/12/2026.
**Opciones evaluadas:**
1. **Proceso por script**: extracción de solo lectura a `1-Entendimiento/extraccion-google/` → transformación Python (parsea JSON; si falla, reconstruye desde H–Q y marca `Reconstruido`; limpia rellenos; ordena versiones por fecha y deja vigente la última; genera eventos `MIGRACION`; anonimiza en DEV) → carga reanudable con `aprovisionar.ps1 -CargarDatos` (lotes, `Retry-After`, sin duplicar por `IdOrigen`) → informe de conciliación (migradas + excluidas = origen).
2. Flujo de Power Automate que lee un Excel — más lento, consume solicitudes y el Excel sería un puente transaccional.
3. Conector de Google Sheets — prohibido.
**Decisión:** opción 1. En QA/PRD la carga con datos reales la ejecuta el CoE con el mismo script.
**Regla relacionada:** RG-14.1 a 14.3; sin puente con Google; datos anonimizados en DEV.
**Consecuencias:** el histórico migrado entra con `Canal = MIGRACION` y `ResultadoValidacion` MIGRADO o RECONSTRUIDO; no se revalida contra las reglas v1.4. Riesgo de fecha (R-06).
**Verificado en Microsoft Learn:** no aplica (herramientas del plugin); throttling de SharePoint con `Retry-After` [VERIFICAR límites vigentes].

## D-12 · Notificaciones por Outlook a grupos (2026-11-23) — Estado: propuesta
**Contexto:** HU-16 (propuesta) y HU-17 (alta); los auxiliares no tienen correo.
**Decisión:** «Office 365 Outlook › Enviar un correo (V2)» desde la cuenta de servicio o un buzón compartido, a `nut_SRV_CorreoAuditores` y `nut_SRV_CorreoInformacion`; sin cédulas ni valores; fallo del correo no revierte el registro. Opciones descartadas: Teams (los auditores trabajan por correo, por confirmar) y Approvals (el dictamen exige pantalla de detalle y concurrencia propia).
**Regla relacionada:** RG-16.1 a 16.3; sin destinatarios externos.
**Consecuencias:** sin costo; límites de envío de Outlook muy por encima del volumen (≤ 50 correos/día) [VERIFICAR límite vigente].
**Verificado en Microsoft Learn:** [VERIFICAR]

## D-13 · Catálogos y reglas de captura (2026-11-23) — Estado: propuesta
**Contexto:** HU-12, HU-13 (actualizado en la sesión 2: la captura es una app de lienzo); la cédula debe ser entera; los tipos de consignación deben actualizarse sin editar el flujo.
**Decisión:** Auxiliares propia (no existe maestro en el sitio regional) con `Documento` único; la validación «solo dígitos» se configura como validación de columna en el aprovisionamiento [VERIFICAR soporte en el generador; si no, se aplica con PnP]. Tipos de consignación como `Choice` de la columna `TipoConsignacion`: el flujo lee las opciones vigentes de la columna con «Enviar una solicitud HTTP a SharePoint» y valida contra ellas; la app de captura muestra las opciones vigentes de la columna (función `Choices`), sin publicar otra versión de la app. Clientes: el flujo valida contra Clientes solo si el dueño confirma la carga (por confirmar en HU-03).
**Regla relacionada:** RG-13.1 a 13.3.
**Consecuencias:** cambiar opciones de la columna es un cambio de configuración de lista, no de la solución (RG-13.3).
**Verificado en Microsoft Learn:** no aplica.

## D-14 · Datos personales en Microsoft Forms (2026-11-23) — Estado: sustituida por D-19 y RNF-23 v2
> **Sustituida por D-19 (sesión 2, 2026-11-24).** El dueño del proceso decidió capturar en una app de lienzo con cuenta corporativa por vehículo. Se conserva el texto como historia de la decisión.
**Contexto:** H-04 del dictamen C1-HU; Ley 1581 de 2012; RNF-23.
**Decisión:** formulario creado o movido a un grupo de Microsoft 365 del proceso (dueños = coordinador y suplente; miembro = cuenta de servicio); sin libro de Excel vinculado ni coautores individuales; aviso de tratamiento de datos en el encabezado con pregunta obligatoria de aceptación. **No existe acción del conector para borrar respuestas** (solo «Obtener detalles del formulario» y «Obtener los detalles de la respuesta»): la depuración la hace un dueño del grupo desde Forms («Eliminar todas las respuestas») tras verificar que todas quedaron registradas (conciliación por `IdOrigenEnvio`), cada `nut_SRV_DiasDepuracionFormulario` días; el flujo «Recordatorio Depuración» (Recurrence) envía el recordatorio con el conteo pendiente.
**Regla relacionada:** RG-01.3, RG-01.4; RNF-23.
**Consecuencias:** paso manual operativo (se documenta en la guía de operación). Si el grupo se elimina, sus datos se conservan 30 días en eliminación temporal. Plazo por confirmar con Seguridad de la información.
**Verificado en Microsoft Learn:** [Forms connector — acciones](https://learn.microsoft.com/connectors/microsoftforms/) · [Form ownership transfer / Move to group](https://learn.microsoft.com/microsoft-forms/admin-information#form-ownership-transfer) · [Forms y cuentas de usuario (30 días)](https://learn.microsoft.com/microsoft-forms/microsoft-forms-user-accounts).

## D-15 · Presupuesto de preguntas del formulario v1 (2026-11-23) — Estado: sustituida por D-19 (la app no tiene límite de preguntas; nut_SRV_MaxFilasDetalle queda como tope técnico)
> **Sustituida por D-19 (sesión 2, 2026-11-24).** El dueño del proceso decidió capturar en una app de lienzo con cuenta corporativa por vehículo. Se conserva el texto como historia de la decisión.
**Contexto:** Forms admite hasta 200 preguntas por formulario y no tiene filas repetibles; hay 11 tipos de detalle con filas y el efectivo tiene 12 denominaciones (H-07).
**Opciones evaluadas:**
1. **Filas fijas por tipo con la pregunta «¿Agregar otra fila?» como ramificación**, máximo por tipo en `nut_SRV_MaxFilasDetalle`: 10 generales + 12 efectivo + 11 de entrada por tipo + 162 de filas = 195 de 200 con la distribución propuesta (devoluciones 8, crédito 8, consignaciones 4, retenciones 3, notas crédito 3, desasignados 3, faltantes SK 3, sobrantes de dinero 2, intercompañía 2, control 10M 2, sobrante de mercancía 2).
2. Pregunta de texto largo «filas adicionales» con formato fijo por línea, que el flujo interpreta — sin tope, pero más errores de digitación.
3. Dos formularios (contado y crédito) enlazados por manifiesto — duplica la conciliación y el riesgo de envíos incompletos.
**Decisión propuesta:** opción 1; la 2 solo si el percentil 95 del histórico supera la distribución (decisión del dueño). Más de 16 devoluciones MAL no caben en v1: CA-10.4 se prueba con histórico migrado.
**Regla relacionada:** CA-01.3; R-10.
**Consecuencias:** el formulario es largo; las ramificaciones se prueban camino por camino. Restricción «Número» en preguntas de texto para manifiesto y cédula [VERIFICAR]; la validación definitiva está en el flujo.
**Verificado en Microsoft Learn:** límite de 200 preguntas: [respuesta de Microsoft Q&A](https://learn.microsoft.com/answers/a/12185965) y artículo de soporte «Form, question, response, and character limits» enlazado desde [Set up Microsoft Forms](https://learn.microsoft.com/microsoft-forms/set-up-microsoft-forms#faq) [VERIFICAR en el artículo de soporte]; ramificación disponible en todos los planes ([service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-forms-service-description#feature-availability)); 50.000 respuestas por formulario.

## D-16 · Ruta de la versión 2 (alternativa documentada, NO aprobada) (2026-11-23) — Estado: sustituida por D-19 (se eligió una variante de la opción 2: cuenta por vehículo + app de lienzo)
> **Sustituida por D-19 (sesión 2, 2026-11-24).** El dueño del proceso decidió capturar en una app de lienzo con cuenta corporativa por vehículo. Se conserva el texto como historia de la decisión.
**Contexto:** la versión 2 debe dar identidad a quien registra, borrador local (S-05), cálculo en vivo y bloqueo de tolerancia (S-04), sin tocar listas, reglas ni app interna.
**Opciones:**
1. **Power Pages + Dataverse** (usuarios externos autenticados) — Power Pages exige Dataverse y licencias por capacidad (usuario autenticado por sitio y mes, paquetes de 100); los auxiliares necesitan un correo único por contacto (R-08). Requiere **aprobación premium** (`powerpages`, `dataverse`) registrada con `estado.py aprobar-premium` y **excepción de Dataverse** del CoE. El sitio llamaría al flujo común con el mismo contrato.
2. **Cuentas corporativas (o genéricas por ruta) + app de lienzo** sobre SharePoint — estándar si las cuentas tienen licencia de Microsoft 365; cuentas genéricas pierden trazabilidad individual (no recomendado sin control compensatorio).
**Decisión:** ninguna; se documenta. La versión 1 queda preparada (contrato versionado, `Canal = CANAL_V2`).
**Regla relacionada:** premium con aprobación; P-DATAVERSE (solo contenedor salvo excepción).
**Consecuencias:** costo de la opción 1: capacidad de Power Pages autenticados [VERIFICAR precio vigente y licencias del tenant] + capacidad Dataverse; la opción 2 depende de TI (alta de cuentas para externos).
**Verificado en Microsoft Learn:** [Power Platform licensing FAQs — Power Pages](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-pages).

## D-17 · Plan completo con contingencia ante el apagado de Google (2026-11-23) — Estado: decidida por la persona
**Contexto:** el dictamen C1-ARQ (A-02) estima entre 30 y 40 jornadas para 6 incrementos. Hasta el apagado de Google Workspace (2026-12-15) quedan unas 16 jornadas hábiles.
**Opciones evaluadas:**
1. MVP con los incrementos 1 a 4 antes del apagado.
2. **Plan completo (6 incrementos) con una contingencia operativa para el periodo sin Google.**

**Decisión (2026-11-23):** opción 2, según la elección de la persona. La contingencia tiene tres partes:
- **a. Antes del apagado.**
  - La persona descarga el histórico completo de la hoja como Excel y lo guarda en una ubicación corporativa protegida (contiene datos personales). Esto atiende A-01.
  - La copia sirve como fuente de HU-14 en el incremento 5.
- **b. Hito de continuidad.** Los incrementos 1 y 2 (listas, auxiliares, flujo común, formulario y validaciones) se priorizan para que la captura por formulario opere antes del 2026-12-15.
  - Si el dictamen en la app (incremento 4) todavía no existe, las legalizaciones quedan PENDIENTES.
  - El auditor valida físicamente sobre el formato impreso, como hoy.
  - El dictamen digital se registra cuando la app esté disponible.
- **c. Si el hito b no se logra.**
  - Se usa una plantilla de Excel en la biblioteca del grupo de Microsoft 365 del proceso, con las columnas del contrato JSON: una fila por detalle y la cabecera repetida.
  - El auxiliar de información la diligencia a partir del formato físico.
  - Después se carga con el mismo script de transformación de la migración (HU-14), con `Canal = CONTINGENCIA` y la marca de registro reconstruido.
  - Para imprimir en ese periodo se usa una plantilla de Excel del F-0073 y del F-0092.

**Regla relacionada:** HU-14 y HU-01; riesgo R-06.
**Consecuencias:**
- Hay que agregar el valor `CONTINGENCIA` a la columna Canal.
- La plantilla y el procedimiento de contingencia se documentan en la guía de operación.
- Lo cargado por contingencia queda marcado y se concilia contra los formatos físicos.
- El orden de los incrementos no cambia: el 1 y el 2 ya cubren el hito.

## D-18 · Administración de auxiliares desde la app con permisos del administrador (2026-11-24) — Estado: propuesta
**Contexto:** el prototipo C1-PROTO v1 incluye una pantalla para dar de alta, editar e inactivar auxiliares (HU-12). La nota de `variables-y-referencias.json` («la app no escribe en las listas»), la descripción de Auxiliares («desde la vista de la lista») y CA-12.2 suponían la edición en la lista. Dictamen C1-PROTO M-01 y M-02.
**Opciones evaluadas:**
1. **Pantalla en la app con `SubmitForm`/`Patch` bajo los permisos del propio administrador** (Contribuir en Auxiliares, sin eliminar; D-07 ya lo otorga) — menos pasos, validación de duplicado y de dígitos antes de enviar; no amplía permisos. La validación del cliente se puede saltar, así que el control real queda en el servidor: columna `Documento` única y validación de columna «solo dígitos» (D-13).
2. Botón «Abrir en la lista» (`Launch` a la lista por variable, vista «Activos») — cumple CA-12.2 y la nota actual; más pasos y sin validación previa en la app.
**Decisión propuesta:** opción 1, con estas condiciones: (a) inactivar es `Activo = No`, nunca se borra; (b) `IfError` y `cmpMensaje` en toda escritura; (c) el campo `UsuarioAuditorVinculado` es de **solo lectura en la app** y se mantiene únicamente desde la lista por un rol distinto del administrador del personal (segregación, CA-08.7; M-02 del dictamen C1-PROTO); (d) el grupo `nut_SRV_GrupoAdministracion` y el de auditores deben ser disjuntos, lo comprueba TI en la revisión de compartición, y queda como caso de prueba de permisos en la Fase 3; (e) si se acepta, se actualizan la nota de la app y la descripción de Auxiliares. Si el arquitecto no la acepta, se aplica la opción 2.
**Regla relacionada:** RNF-17 (segregación); HU-12 CA-12.2 y CA-12.7; D-07; D-13.
**Consecuencias:** CA-12.7 cambia: el administrador ve el vínculo pero no lo completa desde la app. Sin costo de licencias.
**Verificado en Microsoft Learn:** no aplica (decisión de diseño sobre permisos propios).

## D-19 · Captura en una app de lienzo con cuenta corporativa por vehículo (2026-11-24) — Estado: decidida por el dueño del proceso; arquitectura propuesta para C1-ARQ
**Contexto:** al validar el prototipo v2, el dueño del proceso pidió cambiar la captura: el formulario de varias páginas (D-02, D-15) no era práctico de diligenciar. Cada teléfono corporativo asignado a un vehículo tendrá una cuenta corporativa propia; el conductor (nombre y cédula) se elige de una lista. HU-01, HU-02, HU-12, HU-15, HU-17.
**Opciones evaluadas:**
1. **App de lienzo «App - Servicios - Captura Legalización Cali»** (diseño de teléfono) con la cuenta del vehículo — estándar con licencia de Microsoft 365; filas repetibles, balance en vivo, borrador local, catálogos dinámicos y validación previa; reproduce la pantalla «Ingresar Legalización» del portal actual.
2. Seguir con Microsoft Forms — rechazada por el dueño del proceso.
3. Power Pages con identidad externa — premium y excepción de Dataverse; innecesaria si cada vehículo tiene cuenta (D-16, sustituida).
**Decisión:** opción 1. Pantallas: inicio (cuenta y conductor), datos del manifiesto, pestañas 1 a 5 según el tipo de ruta (mismas del portal), resumen con aviso Ley 1581 y resultado. La app lee Auxiliares (activos) y Rutas, guarda el borrador con `SaveData`/`LoadData` (solo en el teléfono) y envía el contrato al adaptador de captura (D-03). No lee Legalizaciones ni Líneas y no escribe en listas. Se separa de la app de validación (D-21) para que las cuentas de vehículo no tengan nada más.
**Regla relacionada:** estándar primero; separar captura de análisis; RNF-15, RNF-16, RNF-23; tabla maestra de homologación (HtmlService → app de lienzo).
**Consecuencias:** desaparecen el adaptador de Forms, la depuración de respuestas (D-14), el presupuesto de preguntas (D-15), el ajuste de tenant de Forms (RA-02) y la desviación S-05. `nut_SRV_MaxFilasDetalle` queda como tope técnico. Cada cuenta de vehículo necesita licencia de Microsoft 365 con Power Apps estándar (D-20). Sin trabajo sin conexión: el borrador protege lo diligenciado, pero el envío requiere señal. `SaveData` en Power Apps Mobile no tiene límite fijo (30 a 70 MB de memoria disponible; 1 MB solo en navegador o Teams): un borrador es texto de pocos KB. No funciona en el navegador ni en Studio, por eso la app de captura se usa en Power Apps Mobile y las pruebas del borrador se hacen en un teléfono. Como el teléfono lo comparte una misma cuenta, el borrador lo puede abrir el siguiente conductor: la app muestra de quién es el borrador y lo borra al registrar. Encabezados del desencadenador de Power Apps V2 con el correo del usuario (`x-ms-user-email`) [VERIFICAR en DEV].
**Verificado en Microsoft Learn:** [SaveData y LoadData](https://learn.microsoft.com/power-platform/power-fx/reference/function-savedata-loaddata) · [Power Apps y Power Automate con licencias de Microsoft 365](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#office-365-license-questions) · [Choices](https://learn.microsoft.com/power-platform/power-fx/reference/function-choices).

## D-20 · Cuenta por vehículo compartida por varios conductores: riesgo y controles (2026-11-24) — Estado: propuesta · **requiere confirmación de Seguridad de la información o del Arquitecto del CoE**
**Contexto:** una cuenta corporativa por teléfono de vehículo la usan varios conductores (algunos de un empleador tercero). La identidad corporativa es del vehículo; la del conductor es declarada al elegirlo de la lista. Riesgos R-08 y R-10. Esta decisión no la aprueba Claude: se registra con nombre y fecha de quien la confirme.
**Controles propuestos (para confirmar):**
1. **Licenciamiento:** cada cuenta de vehículo con su propia licencia de Microsoft 365 que incluya Power Apps y Power Automate con conectores estándar (sin licencias compartidas ni cuentas sin licencia); alta y baja de cuentas por TI con el inventario de vehículos.
2. **MFA y acceso condicional:** MFA de la cuenta ligado al teléfono corporativo (autenticador en el propio equipo) y política de acceso condicional que solo permita iniciar sesión desde el dispositivo corporativo administrado (Intune) asignado al vehículo; sin acceso desde otros equipos ni navegadores personales.
3. **Uso compartido por grupo de seguridad:** las cuentas pertenecen al grupo `nut_SRV_GrupoVehiculos`; la app de captura se comparte solo con ese grupo; el grupo lee Auxiliares (activos) y Rutas, sin acceso a Legalizaciones, Líneas ni a la app de validación; el adaptador rechaza cuentas fuera del grupo.
4. **Trazabilidad por conductor elegido:** cada legalización y su evento `ENVIO_RECIBIDO` guardan la cuenta del vehículo (tomada por el flujo de la identidad de la invocación, no de la app) y el conductor elegido (cédula, nombre y vínculo a Auxiliares). El auditor confirma la identidad del conductor con los soportes físicos (CA-08.2); alerta por envíos por cédula y día (CA-17.6).
**Opciones evaluadas:** (a) cuenta por vehículo con los controles 1 a 4 — decisión del dueño del proceso; (b) cuenta por conductor — trazabilidad individual, pero más licencias y alta de externos (descartada por el dueño del proceso por rotación); (c) cuenta genérica sin dispositivo ni MFA — no aceptable.
**Decisión propuesta:** (a) con los cuatro controles.
**Regla relacionada:** Política de Gobierno v6.0 (identidad y acceso); RNF-08, RNF-15, RNF-24; R-02, R-08, R-10.
**Consecuencias:** riesgo residual: un conductor puede elegir a otro de la lista; lo detectan el auditor (revisión física) y la alerta por cédula. Costo: una licencia por vehículo (por confirmar número de vehículos y la licencia que asigne TI). Pendiente: **confirmación de Seguridad de la información o del Arquitecto del CoE** (nombre y fecha), y de TI para el acceso condicional y la creación del grupo.
**Actualización de la sesión 3 (2026-11-25, reunión de validación «Formato de Legalización - NutreFrios»):**
- **El dominio de las cuentas de vehículo no está definido.** Crearlas en el dominio de Opperar tiene costo; no se sabe si las cuentas genéricas actuales (de Google) migran a Microsoft ni con qué dominio. La solución no depende del dominio: el grupo `nut_SRV_GrupoVehiculos` (y los grupos de vehículos por ciudad de D-22) y la identidad de la invocación funcionan igual con cualquier dominio del tenant.
- **Siguen abiertos la identidad y el despliegue:** costo de las cuentas y licencias (ahora en las seis ciudades), migración o creación de las cuentas, seguridad (MFA, acceso condicional, dispositivo administrado) y las **condiciones mínimas para instalar Power Apps Mobile en los teléfonos corporativos** (sistema operativo, administración con Intune, quién instala). Los confirman **Seguridad de la información o el Arquitecto del CoE**; esta decisión sigue en estado propuesta y no la aprueba Claude.
- Mientras se definen, en el entorno personal se prueba con cuentas de prueba del tenant; el producto mínimo del 15/12/2026 (D-24) depende de que existan al menos las cuentas de la primera ciudad que salga (riesgo RA-09).
**Verificado en Microsoft Learn:** [Acceso condicional: requerir dispositivo conforme](https://learn.microsoft.com/entra/identity/conditional-access/policy-all-users-device-compliance) · [Compartir una app de lienzo con un grupo de seguridad](https://learn.microsoft.com/power-apps/maker/canvas-apps/share-app#share-an-app-with-microsoft-entra-groups).

## D-21 · Dos apps: captura y validación; la de validación conserva el módulo actual (2026-11-24) — Estado: decidida por el dueño del proceso; diseño propuesto para C1-ARQ y C1-PROTO
**Contexto:** el dueño del proceso pidió que la app de validación quede lo más parecida posible a la actual de Apps Script (proyecto 2, «Validación Física de Soportes») y que solo el módulo de impresión pueda cambiar un poco; los formatos deben ser iguales al formato aprobado actual. El prototipo v2 tenía una sola app con pantallas por rol y un diseño propio.
**Decisión:** dos apps de lienzo en la misma solución:
1. **App - Servicios - Captura Legalización Cali** (D-19).
2. **App - Servicios - Validación Legalización Cali**: encabezado con la sede y la fecha como el portal; pestañas «Pendientes por validar» e «Historial auditado» (este abre cada legalización completa en solo lectura); filtros por manifiesto, fecha de operación y tipo de ruta; tabla de pendientes; detalle por categoría con totales; «Observaciones y hallazgos de la verificación»; «Decisión del auxiliar de control» con Autorizar / Rechazar (más la casilla y el motivo de catálogo de HU-08). Módulo «Imprimir legalización», solo para el auxiliar de información (el auditor no imprime; revisión de la v3, 2026-11-25), como en el portal (buscador, «Manifiestos aprobados», «Pendientes y rechazados», pestañas de formato y «Imprimir o guardar en PDF»). El tablero (HU-11), envíos rechazados (HU-17) y la administración de auxiliares (HU-12, D-18) se mantienen como en el prototipo v2, como pestañas adicionales según el rol.
**Regla relacionada:** la homologación no es traducción componente a componente: se conserva la experiencia que el negocio aprobó, pero la lógica sigue en flujos auditables (dictamen, formato, indicadores) y los datos en listas.
**Consecuencias:** se usan los colores del tema One Nutresa (verde corporativo cercano al del portal) con la distribución del módulo actual; el componente de encabezado se comparte entre las dos apps. Pendiente: una captura de pantalla del módulo de validación actual para afinar la distribución (el código del proyecto 2 no se extrajo completo; OAuth de Google sin configurar).
**Verificado en Microsoft Learn:** [Control de texto HTML](https://learn.microsoft.com/power-apps/maker/canvas-apps/controls/control-html-text).

## D-22 · Alcance nacional: la ciudad como dato del registro, de los catálogos y de la seguridad (2026-11-25) — Estado: alcance decidido por el dueño del proceso; diseño propuesto para C1-ARQ
**Contexto:** en la reunión de validación del 25/11/2026 («Formato de Legalización - NutreFrios») participaron Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali, con variaciones en su forma de legalizar. El dueño del proceso decidió que la solución **deja de ser solo para Cali y tiene alcance nacional**. No se pidió ninguna regla distinta por ciudad: las 80 VAL, la tolerancia de ±$1.000, los formatos F-0073/F-0092 y los catálogos son los mismos en todas. El nombre de la iniciativa en el tracker (SD-2026-0015 «… - Cali») **no cambia**; el cambio de alcance se anota para los trámites de Priorización Soluciones Digitales y Soluciones Migradas. La Solución sigue siendo `Sol - SRV - Liquidador y Legalización de Caja - Cali` (dato fijo de la iniciativa).
**Opciones evaluadas (dónde vive la ciudad y cómo se separa el acceso):**
1. **Columna `Ciudad` en los registros y catálogos + carpeta por ciudad en las listas propias con permisos por grupo de la ciudad** — cada lista propia tiene una carpeta por ciudad (6 ámbitos de permisos por lista, muy por debajo del límite recomendado de 5.000); los grupos de la ciudad leen solo su carpeta; los grupos nacionales leen todas. Seguridad real por ciudad sin pasar de 6 listas.
2. **Columna `Ciudad` y filtro en la app y en los flujos, sin carpetas** — más simple, pero un auditor de una ciudad podría leer las legalizaciones de otra abriendo la lista; quedaría como riesgo aceptado por Seguridad.
3. **Permisos únicos por elemento** — ≈ 12.000 cabeceras y ≈ 160.000 líneas al año superan el límite recomendado de 5.000 ámbitos únicos por lista (50.000 como máximo): descartada.
4. **Una lista o un sitio por ciudad** — multiplica listas (regla A9) y flujos: descartada.

**Decisión propuesta:** opción 1, con la opción 2 como respaldo si la prueba en DEV de la escritura en carpeta no resulta. Detalle:
- **Dato:** columna `Ciudad` (Choice: Bogotá, Medellín, Pereira, Cartagena, Barranquilla, Cali; indexada) en Legalizaciones, Legalizacion Lineas (detalles y eventos) y Auxiliares. Agregar una ciudad es agregar una opción, una carpeta y sus grupos: no es un cambio de la solución. La operación (`Operacion`) se conserva como dato (una ciudad puede tener más de una operación).
- **Origen de la ciudad del registro:** la toma el flujo común de la **identidad**, no de la app: la cuenta del vehículo pertenece al grupo de vehículos de una ciudad. El flujo comprueba que el conductor elegido (Auxiliares.Ciudad) y la ruta (Rutas.Ciudad) sean de esa ciudad; si no, rechaza con «El conductor no pertenece a la ciudad del vehículo» o «Ruta no autorizada para la ciudad».
- **Catálogos:** Auxiliares (propia) con `Ciudad`; Rutas (reutilizada) necesita la columna `Ciudad` y las rutas de las seis ciudades, por acuerdo con su dueño; Clientes (reutilizada) ya tiene `Ciudad`; Causales y tipos de consignación son nacionales (iguales para todas). Si el dueño de Rutas no acepta el alcance nacional, Rutas pasa a lista propia de la solución (siguen 6 listas).
- **Grupos por ciudad** en la variable JSON `nut_SRV_GruposPorCiudad` (por ciudad: vehículos, auditores, información, tablero y administración del personal; los crea y entrega TI). Las variables `nut_SRV_GrupoVehiculos`, `nut_SRV_GrupoAuditores`, `nut_SRV_GrupoInformacion`, `nut_SRV_GrupoTablero` y `nut_SRV_GrupoAdministracion` pasan a ser los grupos **nacionales** que anidan a los de cada ciudad (permiso de lista y lectura nacional para quien la tenga). Las apps se comparten con los grupos de cada ciudad.
- **Acceso:** el auditor dictamina solo legalizaciones de su ciudad (el flujo Dictaminar lo comprueba); la bandeja, el historial, la impresión y el tablero filtran por las ciudades del usuario (flujo Roles), con la ciudad como filtro delegable; los usuarios nacionales (jefes y coordinadores nacionales) eligen la ciudad o «Todas».
- **Habilitación gradual:** `nut_SRV_CiudadesHabilitadas` (texto con las ciudades que ya operan) reemplaza a `nut_SRV_OperacionPiloto`; el flujo común rechaza envíos de ciudades no habilitadas con «La ciudad aún no está habilitada». No crea reglas distintas por ciudad.
- **Variaciones por ciudad:** no se construye ninguna mientras nadie la pida formalmente; si aparece, se evalúa como cambio (hija nueva) y, en lo posible, como dato de catálogo.
- **Nombres de las apps:** se proponen sin la ciudad: `App - Servicios - Captura Legalización` y `App - Servicios - Validación Legalización` (aún no existen).

**Regla relacionada:** A9 (≤ 6 listas); sharepoint-datos regla 8 (permisos propios por grupos); nada literal; RNF-08, RNF-17; D-07 (se amplía por ciudad).
**Consecuencias:** el flujo crea cada legalización y sus líneas dentro de la carpeta de su ciudad con «Enviar una solicitud HTTP a SharePoint» (`AddValidateUpdateItemUsingPath`, estándar) [VERIFICAR en DEV]; la app lee las listas sin indicar carpeta (los elementos de las carpetas aparecen en la consulta) [VERIFICAR delegación con carpetas en DEV]; las carpetas se crean con el aprovisionamiento antes de cargar datos (la herencia no se puede romper por encima de 100.000 elementos). Volumen: con seis ciudades crece (por confirmar las legalizaciones al mes de cada ciudad); los índices y la ventana de 3 meses siguen igual y la ciudad entra como índice (Legalizaciones 16 de 20; Líneas 11 de 20). Riesgos RA-10 (acuerdo con el dueño de Rutas) y RA-11 (grupos por ciudad a tiempo). El histórico migrado (HU-14) entra con `Ciudad = Cali`. Hay que volver a presentar C1-HU, C1-ARQ y C1-PROTO.
**Verificado en Microsoft Learn:** [SharePoint limits — unique security scopes (50.000; recomendado 5.000)](https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits#unique-security-scopes-per-list-or-library) · [Manage permission scopes](https://learn.microsoft.com/sharepoint/manage-permission-scope#permission-scope-and-permission-inheritance) · [Romper herencia por encima de 100.000 elementos](https://learn.microsoft.com/troubleshoot/sharepoint/lists-and-libraries/error-share-break-inheritance) · [Compartir una app con grupos de Microsoft Entra](https://learn.microsoft.com/power-apps/maker/canvas-apps/share-app#share-an-app-with-microsoft-entra-groups).

## D-23 · Adjunto de comprobantes de pago en la legalización, validado por el auxiliar de control (2026-11-25) — Estado: alcance decidido por el dueño del proceso; diseño propuesto para C1-ARQ y C1-PROTO
**Contexto:** en la reunión del 25/11 las ciudades pidieron adjuntar soportes al formato de legalización. El dueño del proceso decidió que **en esta versión solo se agrega el adjunto de comprobantes de pago** (fotos o archivos de consignaciones y pagos), con validación por el auxiliar de control. Los demás adjuntos (cupones, notas, documentos de la ruta) van al backlog como «versión posterior» (`03-requerimientos/backlog-mvp-2026-12-15.md`). Los otros temas de la reunión (devoluciones certificadas, saldos en cartera, cambios a la validación) **no aplican**. HU-18 y HU-19.
**Opciones evaluadas (dónde se guarda el archivo):**
1. **Adjunto del elemento de la línea** (la fila de consignación o de pago en Legalizacion Lineas), escrito por el flujo común con «Agregar datos adjuntos» del conector SharePoint (estándar) — no agrega listas; el archivo hereda los permisos de la carpeta de la ciudad (D-22); el auditor lo ve en el detalle.
2. Biblioteca de documentos de comprobantes — sería la séptima lista (regla A9) y otro esquema de permisos.
3. OneDrive de la cuenta de servicio — fuera de las listas, sin permisos por ciudad y dependiente de una cuenta.

**Decisión propuesta:** opción 1.
- **Captura (HU-18):** en la pestaña «3. Transacciones» (consignaciones y pagos) y en «1. Control Créditos» cuando el pago tenga soporte, cada fila tiene «Adjuntar comprobante» (cámara del teléfono o archivo). Formatos JPG, PNG y PDF; máximo `nut_SRV_MaxComprobantes` archivos por legalización y `nut_SRV_MaxTamanoComprobanteMB` por archivo (valores propuestos 10 y 5 MB). El adjunto es **opcional** por omisión (por confirmar si alguna consignación lo exige). La app los envía dentro del contrato (`comprobantes[{fila, tipoLinea, nombreArchivo, tipoContenido, contenido}]`, contrato 1.2) y el borrador local los conserva.
- **Registro:** el flujo común valida tipo, tamaño y cantidad, agrega cada archivo como adjunto de su línea y marca `ComprobanteAdjunto = Sí` y `EstadoComprobante = PENDIENTE`. Un comprobante inválido rechaza el envío con su motivo (HU-17).
- **Validación (HU-19):** en el detalle de la app de validación, cada fila con comprobante muestra «Ver comprobante» y el auxiliar de control lo marca «Válido» o «No válido» (con observación obligatoria si no es válido). Para «Autorizar» no puede quedar ningún comprobante pendiente; si alguno es «No válido», la app lo advierte y ofrece el motivo de rechazo «Comprobante de pago no válido» (la decisión sigue siendo del auditor). El flujo Dictaminar escribe `EstadoComprobante`, `ObservacionComprobante` y un evento `VALIDACION_COMPROBANTE` en la bitácora.
- **Formatos:** F-0073 y F-0092 no cambian (los comprobantes no se imprimen).

**Regla relacionada:** estándar primero; A9; RNF-23 (datos personales: un comprobante puede mostrar datos bancarios); separar captura de análisis.
**Consecuencias:** sin costo de licencias. La lista de líneas usa adjuntos (habilitados por omisión en las listas personalizadas) [VERIFICAR que el aprovisionamiento no los desactive]. El contrato crece con las fotos: la app reduce la resolución de la cámara y el flujo debe responder dentro de 120 s [VERIFICAR con 10 fotos en DEV]; si no alcanza, los archivos se envían en una segunda llamada por fila. Envío de archivos desde la app al flujo (JSON con datos binarios o entrada de tipo archivo del desencadenador de Power Apps V2) [VERIFICAR en DEV]. La cámara solo da fotos; los PDF se eligen con el control de datos adjuntos [VERIFICAR en el teléfono]. En DEV solo imágenes sintéticas, nunca comprobantes reales. Los comprobantes no van en correos.
**Verificado en Microsoft Learn:** [Control moderno de datos adjuntos (tipos, cantidad y tamaño máximos)](https://learn.microsoft.com/power-apps/maker/canvas-apps/controls/modern-controls/modern-control-attachments#key-properties) · [Create child flows (120 s)](https://learn.microsoft.com/power-automate/create-child-flows).

## D-24 · Producto mínimo antes del 15/12/2026 y priorización del backlog (2026-11-25) — Estado: fecha acordada en la reunión de validación; priorización propuesta
**Contexto:** en la reunión del 25/11 se acordó un **producto mínimo construido a partir del prototipo, listo antes del 15/12/2026** (apagado de Google Workspace). Quedan unas 12 jornadas hábiles (26/11 al 14/12, sin el festivo del 8/12). D-17 (plan completo con contingencia) sigue vigente; esta decisión fija qué entra en el mínimo.
**Decisión propuesta (detalle en `03-requerimientos/backlog-mvp-2026-12-15.md`):**
- **Producto mínimo (antes del 15/12):** HU-12, HU-13, HU-02, HU-03, HU-04, HU-05, HU-01, HU-18, HU-17, HU-06, HU-07, HU-08, HU-19, HU-15 (permisos por ciudad y bitácora), HU-09 (módulo de impresión) y HU-10: el ciclo captura → registro → validación física → impresión para Caja, ya con la ciudad como dato.
- **Después del 15/12:** HU-11 (tablero), HU-14 (migración del histórico: la extracción ya está hecha y se carga después) y HU-16 (notificaciones, propuesta).
- **Versión posterior:** adjuntos de cupones, notas y documentos de la ruta.
- **Ciudades:** el modelo nace nacional; la primera ciudad que opera es la que confirme el dueño del proceso (por omisión Cali, donde está el origen) y las demás se habilitan con `nut_SRV_CiudadesHabilitadas` cuando tengan auxiliares, rutas, grupos y cuentas de vehículo.

**Consecuencias:** el mínimo suma 39 de 47 puntos; con la estimación del análisis (S ≈ 0,5–1 d, M ≈ 1–2 d, L ≈ 2–3 d) son ≈ 24 a 39 jornadas y **no cabe completo en 12 jornadas** si se construye en secuencia: el riesgo de fecha es alto (R-06). Si el 10/12 no está el dictamen en la app, aplica la contingencia de D-17 (validación física sobre el formato impreso y dictamen digital después). Qué recortar lo deciden el dueño del proceso y el Product Owner.
**Verificado en Microsoft Learn:** no aplica (decisión de planeación).

## D-25 · Precarga del manifiesto desde Celuweb (2026-11-30) — Estado: propuesta del nuevo equipo; **requiere confirmar el mecanismo de conexión**
**Contexto:** el equipo que recibe la iniciativa decidió cargar el manifiesto con la conexión que ya existe hacia Celuweb, para que el conductor no digite el número ni los valores del manifiesto. La API «Entregadores» (documento del 30/05/2025, fuera del repositorio) expone `service_effectiveness_deliverer` con, por vehículo y en una ventana de 24 h: `user_code` (placa), `deliverer`, `number_travel_main` (transporte = manifiesto de 9 dígitos), `total_cash_invoice`, `total_credit_invoice`, `total_return`, `total_scheduled_account` y `total_not_scheduled_account`. Autenticación por token bearer (24 h) con usuario y contraseña.
**Restricción de gobierno:** llamar una API externa desde Power Automate exige el conector **HTTP (premium)** o un **conector personalizado** (premium y prohibido por la regla 2 del CLAUDE.md). Con la directiva de «solo estándar» (D-26), el flujo de la solución **no** llama a Celuweb directamente.
**Opciones evaluadas:**
1. **Reutilizar la integración existente con Celuweb** (si otro proceso del programa ya consume la API con su propia licencia): ese proceso escribe cada 2 a 4 horas en `LST - Servicios - Manifiestos` (o deja un archivo en la biblioteca «Cargas diarias» del sitio regional). Sin premium en esta solución.
2. **Reporte programado por correo o archivo** (Celuweb o TI envían el reporte diario): flujo estándar (Outlook «Cuando llega un correo» o SharePoint «Cuando se crea un archivo» + análisis de CSV con expresiones o Excel Online (Business)) que hace *upsert* en Manifiestos. Todo estándar.
3. **Flujo propio con HTTP** (premium): una licencia premium para la cuenta de servicio, aprobación premium registrada y la contraseña en una variable de entorno de tipo secreto (Azure Key Vault). Más lento de aprobar.
**Decisión propuesta:** 1 si la integración existe; si no, 2 para el producto mínimo. La 3 queda documentada para después del 15/12. En los tres casos la solución solo **lee** `LST - Servicios - Manifiestos`, que es el contrato estable.
**Comportamiento:**
- **App de captura:** al digitar los 9 dígitos, busca el manifiesto en la lista (consulta delegable por Title). Si existe, precarga y bloquea los valores de manifiesto («Valores cargados desde Celuweb»). Si no existe, permite digitarlos con un aviso.
- **Flujo común:** si existe precarga y los valores no coinciden, rechaza («El valor de manifiesto … no coincide con Celuweb»). Si no existe, registra con `OrigenManifiesto = MANUAL`. Al registrar la versión 1 marca `Legalizado = Sí` en el manifiesto.
- **Ciudad del manifiesto:** se resuelve con la placa en `LST - Servicios - Vehiculos` del sitio regional.
**Por confirmar (dueño del proceso):**
- Qué figura de Celuweb corresponde a NutreFríos (`deliverers` = SIFC, `meals_deliverers` o `zenu_deliverers`).
- Si el «valor de manifiesto de contado» es `total_cash_invoice` o debe sumar cobros no programados o recogidas.
- Si sin precarga se permite registrar o se bloquea.
**Regla relacionada:** estándar primero; nada literal; A9.
**Consecuencias:**
- Quedan 7 listas (4 propias y 3 reutilizadas): se supera la regla A9 (6), que solo se registra y no condiciona nada. La alternativa es guardar la precarga en la biblioteca «Cargas diarias», que existe pero no se puede consultar desde la app.
- Nueva variable `nut_SRV_ListaManifiestos`. El contrato pasa a 1.3 (`origenManifiesto`).
- **Seguridad:** el documento de la API contiene usuario y contraseña de producción en texto plano. No se copian al repositorio, a flujos, a variables de texto ni a correos. Se pide a Celuweb una cuenta de servicio dedicada y la rotación si el documento circuló.
**Verificado en Microsoft Learn:** [HTTP connector es premium](https://learn.microsoft.com/power-automate/connectors#premium-connectors) · [Variables de entorno de tipo secreto (Key Vault)](https://learn.microsoft.com/power-apps/maker/data-platform/environmentvariables-azure-key-vault-secrets).

## D-26 · Solo herramientas estándar del grupo y entorno del nuevo equipo (2026-11-30) — Estado: directiva del equipo que recibe la iniciativa
**Contexto:** el equipo que recibe la iniciativa (30/11) necesita una aprobación rápida y debe cumplir el 15/12/2026.
**Decisión:**
1. **Solo componentes estándar** ya permitidos en NUT-PP-DLP-BASE: SharePoint, Power Apps de lienzo, Power Automate con conectores estándar, Outlook y OneDrive. Sin premium, Dataverse, HTTP, conectores personalizados ni aplicativos externos. Esto confirma D-19 (app de lienzo) y D-23 (comprobantes como adjuntos de la línea, con el conector SharePoint estándar) y obliga a la opción 1 o 2 de D-25.
2. **Construcción en el entorno Developer del nuevo responsable.** El de la persona anterior (`Entorno_Ramiro_DEV`) no se usa. Al ser un entorno de desarrollador no administrado, Microsoft lo suspende desde el 15/12/2026: la solución se exporta y se importa en NUT-PP-SRV-DEV **antes del 14/12**, o se pide al CoE convertir el entorno en administrado.
3. **Sin el plugin acelerador-nutresa**, los scripts del plugin (`estado.py`, `memoria.py`, generadores) no están disponibles. Se reemplazan por los de `3-Desarrollo/` (aprovisionamiento PnP, reglas de referencia con pruebas, contrato) y por el plan `PLAN-EJECUCION.md`. `estado.json` y `bitacora.md` quedan como historia.
**Consecuencias:**
- D-20 (cuenta por vehículo) **sigue siendo la ruta crítica**: el estándar no elimina la necesidad de cuentas con licencia de Microsoft 365 en los teléfonos.
- Plan B para el 15/12, si las cuentas no están: el auxiliar de información captura en la misma app con su cuenta corporativa a partir del formato físico (`Canal = CONTINGENCIA`, D-17), y los conductores pasan a la app cuando existan las cuentas.
**Verificado en Microsoft Learn:** [Entornos de desarrollador](https://learn.microsoft.com/power-platform/developer/create-developer-environment).

## D-27 · Cuenta genérica temporal para la captura (2026-12-01) — Estado: decidida por el responsable de la iniciativa; **riesgo aceptado por él, pendiente de conocimiento y aceptación de Seguridad de la información**
**Contexto:** las cuentas con licencia por vehículo (D-20) tienen costo alto para seis ciudades y no estarán antes del 15/12. El responsable descartó que los auxiliares de información capturen en nombre de los conductores (plan B de D-26).
**Decisión:** temporalmente, los conductores registran en la app de captura con una **cuenta genérica**. Se recomienda **una por ciudad** (6 cuentas): reparte el límite diario de solicitudes de Power Platform por usuario (~6.000 con licencia M365 [VERIFICAR]) y da la ciudad desde la cuenta. Con una sola cuenta nacional la solución también funciona: la ciudad sale del manifiesto Celuweb o, si no lo hay, del conductor.
**Controles compensatorios (obligatorios mientras dure):**
1. **Mínimo privilegio:** la cuenta genérica solo tiene la app de captura y lectura de Auxiliares (activos), Rutas y Manifiestos. Sin acceso a Legalizaciones, Líneas, la app de validación ni otros sitios o buzones. Sin correo ni Teams, si TI lo permite.
2. **Identidad del conductor por datos:** cédula elegida de la lista + placa + manifiesto. La placa y el manifiesto se contrastan con Celuweb (D-25). `nut_SRV_ExigirPrecargaCeluweb` rechaza los manifiestos que no existan en Celuweb.
3. **Comprobantes ligados:** el flujo nombra cada adjunto `<manifiesto>_<placa>_<cédula>_<tipo>_<fila>`.
4. **Verificación humana:** el auditor confirma la identidad con los soportes físicos (CA-08.2), y se mantiene la alerta de envíos por cédula y día (CA-17.6).
5. **Contraseña:** la custodia TI, se configura solo en los teléfonos corporativos y se rota mensualmente y cada vez que sale un conductor con acceso a ella.
6. **Fecha de salida:** migrar a cuentas individuales (licencias Frontline F1/F3 con modo de dispositivo compartido de Intune) a más tardar el **31/03/2027**. La app y los flujos no cambian, porque la identidad ya no depende de la cuenta.
**Riesgos aceptados:**
- Una licencia usada por varias personas no cumple los términos de licenciamiento de Microsoft.
- Sin MFA por dispositivo.
- Si la contraseña se filtra, cualquiera puede registrar legalizaciones (no verlas ni aprobarlas).

Lo debe conocer por escrito **Seguridad de la información o el Arquitecto del CoE**. Claude no lo aprueba.
**Consecuencias:** `CuentaVehiculo` pasa a llamarse «Cuenta que registró». Nueva columna `Placa` en Legalizaciones y nuevo campo `placa` en el contrato 1.3. Nueva variable `nut_SRV_ExigirPrecargaCeluweb`. D-20 queda en suspenso hasta la migración del punto 6.
**Verificado en Microsoft Learn:** [Límites de solicitudes de Power Platform](https://learn.microsoft.com/power-platform/admin/api-request-limits-allocations) · [Modo de dispositivo compartido](https://learn.microsoft.com/entra/identity-platform/msal-shared-devices).

## D-28 · Construcción en el sitio SharePoint propio y aprovisionamiento por flujo, sin PnP (2026-12-02) — Estado: decidida por el responsable de la iniciativa
**Contexto:** el responsable no tiene acceso al sitio DEV de la regional sur ni un registro de aplicación (ClientId) para PnP, y no hay tiempo de esperarlos. Quiere depender lo menos posible de otras áreas.
**Decisión:**
1. Se construye en el **sitio SharePoint propio** del responsable y en su entorno Developer `PowerPagesDeveloper-113026-155638`. Se crean también las listas que en producción se reutilizan (Rutas, Clientes, Causales), con datos sintéticos.
2. Las listas no se crean con PnP. Las crea **«Flow - Servicios - Aprovisionar Listas»**, que usa «Enviar una solicitud HTTP a SharePoint» (estándar) con los permisos de quien lo ejecuta. Los pasos se generan desde `data-model.json` con `3-Desarrollo/sharepoint/generar_solicitudes.py`.
3. La solución se arma como código con `3-Desarrollo/solucion/construir_solucion.py` y se importa con `pac solution import`.
**Consecuencias:** al pasar a NUT-PP-SRV-DEV o QA solo cambian `nut_SRV_SitioUrl` y las variables de lista. En ese sitio las listas reutilizadas ya existen, así que solo se ejecutan los pasos de las propias. `aprovisionar-listas.ps1` (PnP) queda como alternativa para quien tenga un ClientId.
**Ajuste (2026-12-02):** el responsable no puede crear sitios ni equipos de Teams sin pedir permiso. Por eso las listas de DEV se crean en **su OneDrive**, que es un sitio personal de SharePoint. Allí no se pueden probar ni compartir con cuentas de prueba ni los permisos por carpeta de ciudad (HU-15). Antes del 10/12 hay que pedir un sitio de grupo y volver a ejecutar el mismo flujo allí.

## D-29 · Flujo común generado como código y variables de lista de tipo texto (2026-12-03) — Estado: decisión técnica de construcción
- «Flow - Servicios - Registrar Legalizacion» se genera con `3-Desarrollo/solucion/flujo_registrar.py`, que traduce `reglas_legalizacion.py` regla por regla y con los mismos mensajes. Solo usa SharePoint estándar: solicitudes HTTP, AddValidateUpdateItemUsingPath en la carpeta de la ciudad y Agregar datos adjuntos.
- Las variables `nut_SRV_Lista*` se crean como **texto con el GUID de la lista**, porque las usan los flujos. Cuando se construya la app, Power Apps crea sus propias variables de origen de datos, y al pasar a otro ambiente se configuran ambas.
- Pruebas: `3-Desarrollo/contrato/generar_casos.py` calcula con la referencia el resultado esperado de 19 casos. «Flow - Servicios - Prueba Contrato Legalizacion» los ejecuta contra el flujo y reporta las diferencias.
- Simplificaciones del corte del 15/12: el aviso por correo a los auditores (HU-17) y el aviso a soporte cuando hay error todavía no están. El rechazo queda como evento en Líneas y la respuesta lleva los motivos.
**Ajuste (2026-12-07):** ya existe el sitio de grupo `sites/opperar_legalizacion`, que reemplaza al OneDrive. Se ejecuta allí el mismo flujo de aprovisionamiento, se actualizan `nut_SRV_SitioUrl` y los Id de lista, y las listas del OneDrive quedan sin uso. Se pueden borrar cuando se confirme el cambio.

## D-30 · Avisos de HU-17 por correo estándar y destinatario por ciudad (2026-12-14) — Estado: aprobada por el responsable de la iniciativa (puede cambiar)
- Los avisos (rechazo por validación, más de `nut_SRV_MaxEnviosDiaCedula` envíos de una cédula en el día y error técnico a soporte) se envían desde «Flow - Servicios - Registrar Legalizacion» con Office 365 Outlook › Enviar un correo (V2), conector estándar, por la referencia de conexión `nut_srv_outlook`.
- **Destinatario por ciudad:** cada una de las 6 ciudades lleva el correo de su líder en `nut_SRV_GruposPorCiudad` (`{"Cali": {"correoAuditores": "..."}}`). Si una ciudad no lo tiene, se usa `nut_SRV_CorreoAuditores`. Soporte usa `nut_SRV_CorreoSoporte`. Cambiar un destinatario es editar la variable, no el flujo (después, apagar y encender el flujo).
- Los correos no llevan valores de dinero. La alerta por cédula la muestra enmascarada (`******` + últimos 3 dígitos).
- En DEV los destinatarios son el responsable de la iniciativa, puestos como valor por omisión del paquete con `construir_solucion.py --correo-auditores/--correo-soporte` (la carpeta del paquete no se versiona, así que el correo no queda en el repositorio).
- Los nombres lógicos de las referencias de conexión (`nut_srv_outlook`, `nut_srv_sharepoint`) quedan en minúscula porque así los guarda Dataverse; el aviso L-NOMBRE-REF del lint se acepta por eso.
- Si falla la bitácora o un aviso después de los reintentos, la ejecución queda en error (`AvisoFallido`) sin cambiar la respuesta a la app.
- **Ajuste (2026-12-14, cierre del incremento 2):** se mantiene el nombre en minúscula de las referencias (`nut_srv_sharepoint`, `nut_srv_outlook`); un intento de renombrarlas a `nut_SRV_*` se revirtió en el generador para no separar la fuente de lo importado en el entorno. Los 6 avisos L-NOMBRE-REF de `lint-flujos-2026-12-14.json` se aceptan por esta decisión. Las variables de los flujos sí se renombraron a `arr_Resultados`, `str_IdLista` y `arr_Ciudades` (solo nombre; misma lógica). Evidencia: `3-Desarrollo/evidence/lint-flujos-2026-12-14.json` e `3-Desarrollo/incrementos/Incremento_2.md`.

## D-31 · HU-13: catálogos leídos en tiempo de ejecución; pantallas del dictamen y del detalle con sus HU (2026-12-14) — Estado: decidida por el responsable de la iniciativa
**Contexto:** la HU-13 pide que rutas, clientes, causales y tipos de consignación salgan de catálogos mantenidos. El dictamen (HU-08) y el detalle de la app de validación (HU-07) todavía no están construidos, y la app de captura no se vuelve a publicar antes del 15/12.
**Decisión:**
- Rutas, Clientes y Causales se leen por `nut_SRV_ListaRutas`, `nut_SRV_ListaClientes` y `nut_SRV_ListaCausales`. Los tipos de consignación son las opciones de `LegalizacionLineas.TipoConsignacion` (D-13): las leen el flujo común (VAL-CON-002) y «Configuracion Captura», que se los entrega a la app. Un cambio de catálogo no exige editar flujos, publicar la app ni promover la solución (RG-13.3).
- Catálogo del dictamen = Causales con `TipoCausal = 'Legalización'` y `Activa = Sí`. `MotivoRechazo` es una búsqueda, así que una causal desactivada se conserva en las legalizaciones ya rechazadas. La HU-08 debe usar ese filtro.
- CA-13.5: la lista Clientes informa el código y la razón social. Mostrarlos en el detalle queda para la app de validación (HU-07), que busca la razón social por `CodigoCliente`. La app de captura sigue pidiendo el código y, en los recaudos de más de $10M, el nombre.
**Por confirmar (no bloquean):** la carga de los ~1.300 clientes y su dueño; el catálogo inicial de causales con los auxiliares de control; los tipos de consignación vigentes (hoy POR_CONFIRMAR en DEV) y quién los mantiene; la columna Ciudad y las rutas de las seis ciudades con el dueño de Rutas (D-22).

## D-32 · Cuentas genéricas regionales y grupos de SharePoint por ciudad; app compartida por usuario de forma temporal (2026-12-15) — Estado: decidida por el responsable de la iniciativa; **desviación temporal frente a CA-15.7 y D-22**
**Contexto:** TI entregó 4 cuentas genéricas **regionales**, no 6 por ciudad (D-27): Antioquia/Eje Cafetero, Costa/Santander, Oriente/Altillanos y Sur/Suroccidente. Los correos no se guardan en el repositorio (solo en el archivo de entrada, fuera de él). Aún no hay grupos de seguridad de Entra por ciudad (`nut_SRV_GruposPorCiudad` = `{}`).
**Decisión:**
- **Grupos de SharePoint por ciudad** («Vehículos - <Ciudad>»), como en D-22: cada cuenta regional entra al grupo de cada ciudad del modelo que cubre (Antioquia/Eje Cafetero → Medellín y Pereira; Costa/Santander → Barranquilla y Cartagena; Oriente/Altillanos → Bogotá; Sur/Suroccidente → Cali). El grupo lee la carpeta de su ciudad en Auxiliares, Rutas y Manifiestos; nunca Legalizaciones ni Líneas (CA-15.5). Los genera `3-Desarrollo/sharepoint/generar_permisos_vehiculos.py` y los aplica «Aprovisionar Listas» (nuevo marcador `@@ID@@` con `idDesde`).
- **Solo para las ciudades de `nut_SRV_CiudadesHabilitadas`** (hoy Cali, Medellín, Bogotá, Barranquilla y Cartagena; Pereira pendiente). Una cuenta con una sola ciudad habilitada da esa ciudad (CA-02.9); con varias, la ciudad queda vacía y Registrar la deriva del manifiesto o del conductor (D-27).
- **App de captura compartida con las 4 cuentas como usuarios** (sin grupo): desviación temporal de CA-15.7 y D-22 (las apps se comparten con grupos) hasta que TI cree los grupos de Entra; entonces se comparte con el grupo y se retiran los usuarios.
**Por confirmar (no bloquea el producto mínimo):** las regiones cubren 17 ciudades que no están en el modelo (p. ej. Pasto, Ibagué y Neiva en Sur/Suroccidente; Manizales y Armenia en Antioquia/Eje Cafetero; Bucaramanga y Cúcuta en Costa/Santander; Tunja y Villavicencio en Oriente/Altillanos). Mientras no se agreguen, un conductor de esas ciudades que registre con la cuenta de Sur/Suroccidente queda con ciudad Cali. Ampliar las ciudades cambia D-22 (opciones de `Ciudad`, carpetas y grupos): va en una hija nueva.
**Verificado:** permisos efectivos en `3-Desarrollo/evidence/HU-15/permisos-vehiculos-verificacion-2026-12-15.json`. Hija 11 (15/12): grupos «Vehículos - Medellín / Bogotá / Barranquilla / Cartagena» y prueba en celular en `permisos-4-ciudades-verificacion-2026-12-15.json` y `prueba-celular-4-ciudades-2026-12-15.json`; la cuenta Costa/Santander (dos ciudades) deja la ciudad vacía y Registrar la deriva del manifiesto (rechaza conductor o ruta de otra ciudad). Mejora propuesta: que Registrar compruebe que la ciudad derivada esté entre las de la cuenta (hoy lo impide la app, que solo muestra conductores legibles). [Compartir una app de lienzo](https://learn.microsoft.com/power-apps/maker/canvas-apps/share-app).
