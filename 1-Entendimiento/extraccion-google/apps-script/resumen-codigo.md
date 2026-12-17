# Extracción · Código de Apps Script (3 proyectos)

- Leído 2026-11-19 desde el editor de Apps Script con Claude in Chrome (solo lectura; sin ejecutar, implementar ni editar), con autorización de la persona.
- Los IDs de hoja y de proyecto se sustituyen por marcadores (`<ID_HOJA_LEGALIZACION_CALI>`). El cliente HTML del portal está completo en `webapp-1-portal/cliente.html` (servido públicamente por la web app) y las funciones del servidor en `webapp-1-portal/funciones-servidor.json`.
- Activadores: el proyecto 1 usa los activadores simples `onOpen` y `onEdit`; los proyectos 2 y 3 son web apps independientes (`doGet`) sin activadores programados observados (por confirmar en la pestaña «Activadores»).
- **No encontrado**: el script que regenera las opciones de «RELACIÓN DE ABONOS» del formulario (pregunta abierta).

## Proyecto 1 · «Legalización 2.0» — Portal de Operaciones (vinculado a la hoja «Legalización Cali»)

Archivos: `Código.gs` (546 líneas) · `index.html` (~190 KB; SPA con Tailwind). Web app pública dentro del dominio (`/exec` 1).

| Función | Qué hace |
|---|---|
| `doGet()` | Sirve `index` con título «Liquidador y Legalización de Caja - Cali», `XFrameOptionsMode.ALLOWALL`. |
| `include(f)` | Incluye parciales HTML. |
| `cleanVal(v)` / `normalizarTexto(t)` | Normaliza fechas (yyyy-MM-dd), quita espacios y «.0»; normaliza encabezados sin tildes. |
| `obtenerConfiguracion()` | Lee `Configuracion`: auxiliares (A cédula, B nombre), rutas autorizadas (D), tipos de consignación (F). |
| `buscarLegalizacionPorManifiesto(criterio)` | Busca de abajo hacia arriba por ID Registro exacto y luego por Manifiesto; devuelve la última coincidencia. |
| `procesarFilaHistorial(row)` | Parsea «JSON Detalle» (col V); si falla, reconstruye el objeto desde las columnas H–Q. Estado por omisión `PENDIENTE`. |
| `guardarLegalizacion(formData)` | Crea la pestaña si no existe; `idRegistro = 'REG-' + epoch ms`; `appendRow` con 22 columnas, estado `PENDIENTE`, validador/fecha/comentario vacíos y el JSON completo; luego llena la Plantilla. **Sin bloqueo (LockService) ni control de duplicado por manifiesto.** |
| `poblarPlantillaImpresion(sheet, data)` | Limpia y escribe el formato F-0073: devoluciones MAL (C14:D29, máx. 16) y BUENO (I14:J29), billetes C35:C41, monedas I35:I39, consignaciones/notas/desasignados (filas 47–52, máx. 6 c/u), retenciones N35:O40, faltantes SK N47:P52, control ≥10M (K56, clientes C59:I62 máx. 4), observaciones N58 con bloques `[RUTA CRÉDITO - CONTROL CARTERA]` o `[RUTA MIXTA - CRÉDITOS]` + `[DEV. CRÉDITO (INF)]`, firma auxiliar D64 y validador J64 (usuario del correo). En ruta CRÉDITO el arqueo va en cero. |
| `obtenerTodosManifiestos()` | Lista registros con estado (APROBADO/PENDIENTE/RECHAZADO) y balance: diferencia > 0 «SOBRA DINERO», < 0 «FALTA DINERO», = 0 «CUADRADO». |
| `onOpen()` / `mostrarAyudaConsulta()` | Menú «Opperar Cali» › ayuda: escribir el manifiesto o ID en D8 de la Plantilla. |
| `onEdit(e)` | Si se edita `Plantilla!D8`, busca el registro y repuebla la plantilla (reimpresión histórica). |

### Reglas de cálculo (cliente `index.html`)

- Efectivo = Σ(cantidad × denominación) de billetes (100k, 50k, 20k, 10k, 5k, 2k, 1k) y monedas (1.000, 500, 200, 100, 50).
- **Ruta CONTADO** (incluye mixta): valor teórico = Valor Ruta (manifiesto contado).
  Total declarado = Efectivo + Devoluciones contado + Consignaciones + Desasignados + Notas crédito + Retenciones + Faltantes SK − Sobrantes de dinero.
- **Ruta CRÉDITO** (exclusiva): valor teórico = valor manifiesto crédito.
  Total declarado = Créditos entregados + Devoluciones crédito buen estado + Desasignados crédito. Devoluciones crédito mal estado y faltantes crédito son **informativos**.
- **Ruta mixta** (CONTADO + `tieneCreditoMixto = SI`): se registran créditos mixtos (cliente, factura, valor) y devoluciones de crédito informativas contra `valTeoricoCreditoMixto`.
- Diferencia = Total declarado − Valor teórico (positivo = sobra, negativo = falta).
- Validaciones al guardar: fecha, manifiesto, cédula, auxiliar y ruta obligatorios; Valor Ruta > 0 en contado; valor crédito > 0 en crédito; filas incompletas (código sin valor o al revés) bloquean el envío en todas las tablas.
- Control normativo: «¿recaudos en efectivo de clientes ≥ $10 millones?» (SI/NO + cliente, código, monto).

## Proyecto 2 · «Módulo de Validación legalizaciones - Cali» (web app independiente)

Archivos: `Código.gs` (423 líneas) · `IndexInventarios.html` (1.351 líneas). Abre la hoja por ID (`<ID_HOJA_LEGALIZACION_CALI>`, literal en el código) y la pestaña `Historial_Legalizaciones`.

| Función | Qué hace |
|---|---|
| `doGet(e)` | Sirve «Módulo de Validación de Inventarios - Opperar Cali». |
| `getUserEmail()` | Correo del auditor activo (`Session.getActiveUser`); respaldo `auditor_anonimo@…`. |
| `findColIdx(headers, claves, def)` | Localiza columnas por palabra clave sin tildes. |
| `obtenerArrayRobusto(obj, claves)` | Lee arreglos del JSON con varias claves alternativas (compatibilidad de versiones del JSON). |
| `getManifiestosConNovedad()` | Devuelve legalizaciones con estado vacío o `PENDIENTE` con devoluciones, devoluciones crédito, créditos, desasignados, faltantes SK/crédito y sobrantes de mercancía. |
| `getHistorialAprobados()` | Devuelve las `APROBADO`/`RECHAZADO` con validador, fecha de validación y comentario. |
| `registrarAprobacionInventario(auditoria)` | Ubica la fila por ID Registro (o manifiesto) y escribe R=dictamen, S=validador, T=ahora, U=observaciones. **Sin bloqueo ni verificación de que el validador sea distinto del auxiliar; se puede re-dictaminar.** |
| `buscarLegalizacionPorManifiesto(criterio)` | Consulta de detalle por ID o manifiesto (primera coincidencia). |

Pantalla: bandeja «Validación Física de Soportes» con filtros (manifiesto, fecha de operación, tipo de ruta Contado/Mixta o Crédito exclusiva), tabla de pendientes (devoluciones, faltantes SK, sobrantes de mercancía, desasignados), detalle por categoría con totales (devoluciones contado, dev. crédito mal/buen estado, créditos entregados, desasignados contado/crédito, faltantes SK y crédito, sobrantes de mercancía en cantidad), «Observaciones y Hallazgos de la Verificación» y «Decisión del Auxiliar de control» (Autorizar / Rechazar). Pestaña de historial auditado (Fecha Op., Estado, Aprobador, Fecha Validación, Comentario).

Rol: **Auxiliar de control / auditoría de inventarios** valida físicamente los soportes (devoluciones, mercancía) y aprueba o rechaza.

## Proyecto 3 · «Control de legalizaciones» — Dashboard de Analítica Operativa (web app independiente)

Archivos: `Código.gs` (156 líneas) · `index.html` (1.616 líneas; Tailwind + Chart.js).

| Función | Qué hace |
|---|---|
| `doGet()` | Sirve «Dashboard de Analítica Operativa - Opperar Cali». |
| `obtenerDatosDashboard()` | Lee todo `Historial_Legalizaciones` (22 columnas + JSON) y el mapa de clientes (`Configuracion` H código, I nombre); lo envía completo al navegador. |
| `obtenerMapaClientes(ss)` | Diccionario código → nombre de cliente. |
| `formatearFecha` / `formatearFechaHora` | Normaliza fechas (dd/mm/aaaa → aaaa-mm-dd). |

Indicadores y filtros observados en el cliente: períodos (Hoy, Ayer, 7 días, 30 días, Mes actual, rango por fecha de operación); filtros por ruta, auxiliar, tipo de ruta (CONTADO/MIXTA, CRÉDITO EXCLUSIVA) y estado de auditoría (APROBADO, RECHAZADO, PENDIENTE). KPI: Valor ruta, devoluciones buenas (N° y $), faltantes SK (N° y $), desasignados (N° y $), sobrantes (N°), % rechazo; rankings por auxiliar y por cliente (dev. buenas, desasignados, costo total); productividad por usuario validador (auditadas, aprobadas, rechazadas, **SLA promedio en minutos, SLA mañana y tarde**); detalle por manifiesto. 10 gráficos (barras, líneas, torta).

## Alertas para el entendimiento

1. Hoja como base de datos con JSON en una celda: ~3.800 filas en 4 meses; la lectura completa (`getDataRange`) crece sin límite → rendimiento.
2. ID literal de la hoja en los proyectos 2 y 3 (en la migración, a variables de entorno).
3. Sin concurrencia (no LockService) ni control de duplicados por manifiesto.
4. Segregación de funciones: no se impide que quien registra apruebe; el correo del validador se toma de la sesión.
5. Datos personales: cédula y nombre de auxiliares, correos de validadores; datos financieros de recaudo de clientes y control ≥ $10M (posible obligación SARLAFT).
6. Web app del portal accesible sin inicio de sesión (se pudo abrir de forma anónima): revisar exposición de datos.
7. El formulario «formato legalización abonos» y su hoja son un proceso paralelo (abonos de cartera) que no usa ninguno de los tres proyectos.
