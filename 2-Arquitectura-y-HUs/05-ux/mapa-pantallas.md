# Mapa de pantallas y prueba de viabilidad — Apps de Captura y de Validación de Legalización de Caja Cali

Versión del prototipo: **v4** (2026-11-25, sesión 2: ajustes a la v3; la v3, la v2 y la v1 se conservan en sus carpetas) · Compuerta: C1-PROTO (pendiente; la aprueba el dueño del proceso y los usuarios clave, nunca el plugin).
Fuentes: HU-01 a HU-17 (119 CA), `data-model.json` (6 listas), `decisiones.md` D-02, D-07 a D-10, D-14, D-15 y D-17, `dictamen-arquitectura.md` (M-02: la identidad del auditor sale del flujo, no de la app) y `variables-y-referencias.json`.

## Versión 5 (2026-11-25) · alcance nacional y comprobantes de pago

Cambios sobre la v4 (detalle en `cambios.md`, D-22 y D-23):

| Pantalla | Cambio | HU |
|---|---|---|
| Captura · encabezado | Muestra la ciudad del grupo de la cuenta del vehículo (no se elige ni se escribe) | HU-01 CA-01.10 |
| Captura · Datos del manifiesto | Conductores activos y rutas solo de la ciudad del vehículo | HU-01, HU-12 CA-12.9, HU-13 CA-13.6 |
| Captura · «3. Transacciones» y «Control Créditos» | «📷 Adjuntar comprobante» por fila (cámara o archivo), «Quitar», límites por variable | HU-18 |
| Captura · Revisar y enviar | Cantidad de comprobantes adjuntos | HU-18 CA-18.6 |
| Validación · encabezado y filtros | Ciudad del usuario; el grupo nacional elige «Todas» | HU-07 CA-07.10, HU-09 CA-09.9 |
| Validación · Detalle | «Consignaciones y comprobantes de pago»: «📎 Ver», estado, observación y contador; bloqueo de «Autorizar» con pendientes | HU-19, HU-08 CA-08.10 |

**Viabilidad en lienzo:** ciudad desde el flujo «Roles» (grupos del usuario) y filtro delegable `Ciudad = varCiudad`; adjunto con el control de cámara (fotos) y el control moderno de datos adjuntos (PDF, `MaxAttachments`, `MaxAttachmentSize`) [VERIFICAR en el teléfono]; el archivo viaja al flujo dentro del contrato; el visor usa un control de imagen sobre el adjunto de la línea (PDF: abrir con `Launch` sobre el adjunto) [VERIFICAR]; el estado del comprobante se guarda con el flujo Dictaminar, no con `Patch`.

### Preguntas nuevas de la v5 (para el dueño del proceso)

| # | Pregunta | Opción recomendada |
|---|---|---|
| P21 | ¿Qué ciudad sale primero el 15/12 y en qué orden entran las demás? | **Cali** primero (tiene el origen y el histórico); las demás cuando tengan auxiliares, rutas, grupos y cuentas |
| P22 | ¿Algún tipo de consignación o pago exige comprobante obligatorio? | **Opcional** en esta versión; obligatorio por tipo solo si lo pide Caja |
| P23 | ¿Un comprobante «No válido» obliga a rechazar o el auditor puede autorizar con observación? | **Decide el auditor** con advertencia y motivo sugerido |
| P24 | ¿El número de manifiesto es único en todo el país o puede repetirse entre ciudades? | Si se repite, la versión se identifica por manifiesto y ciudad |
| P25 | ¿Las seis ciudades usan el mismo F-0073 v4 y F-0092 v3? | **Sí**, un solo formato nacional |
| P26 | ¿Hay jefes o coordinadores nacionales que deban ver todas las ciudades en el tablero y la consulta? | **Sí**, por un grupo nacional |

## Versión 3 (2026-11-24) · qué reemplaza a qué

Decisiones del dueño del proceso (D-19, D-20, D-21): la **parte A deja de ser Microsoft Forms** y pasa a la app de lienzo de captura con la cuenta del vehículo; la **parte B conserva la estructura del módulo de validación actual** y el módulo de impresión del portal; los **formatos son los del formato aprobado actual**. Las secciones de este documento sobre Forms (parte A de la v1/v2, P1, P6, P14) quedan **sustituidas**; las de bandeja, detalle, consulta y vista previa se leen con los ajustes de abajo. Tablero, envíos rechazados y auxiliares no cambian.

Abrir `prototipo/index.html` (igual a `prototipo/v4/index.html`). Ajustes de la v4: subtotal debajo de cada tabla, pestaña «6. Créditos», «Historial auditado» que abre la legalización en solo lectura y módulo de impresión solo para el auxiliar de información (el auditor no imprime). Selector **Ver como**: conductor (app de captura), auditor, auxiliar de información, cuenta sin grupo de vehículos y usuario sin rol. Vistas directas para revisar: `#vista=captura-detalle`, `#vista=captura-creditos`, `#vista=historial-detalle`, `#vista=captura-error`, `#vista=captura-envio`, `#vista=detalle`, `#vista=historial`, `#vista=f0073`, `#vista=f0092`, `#vista=f0073-aprobado`.

```mermaid
flowchart LR
  subgraph Captura[App - Captura Legalización · teléfono del vehículo]
    C0{¿Cuenta en el grupo de vehículos?} -- no --> CX[capSinGrupo]
    C0 -- sí --> C1[capInicioDatos<br/>conductor + manifiesto] --> C2[capDetalle<br/>pestañas 1-5 / 6. Créditos · subtotales · balance en vivo] --> C3[capResumen<br/>Ley 1581 · enviar]
    C2 <--> CB[(Borrador local)]
    C3 -- rechazo con motivos --> C2
  end
  subgraph Validacion[App - Validación Legalización]
    V1[scrBandeja · Pendientes por validar] --> V2[scrDetalle · categorías + decisión]
    V3[scrHistorial · Historial auditado] --> V3b[Legalización en solo lectura]
    V4[scrConsulta · Imprimir legalización] --> V5[scrVistaPrevia · F-0073 / F-0092]
    V6[Envíos rechazados · Tablero · Auxiliares<br/>sin cambios v2]
  end
  C3 -- contrato --> F[[Recepción Captura → Registrar]] --> V1
  V2 -- Autorizar / Rechazar --> D[[Dictaminar]]
  V5 -- PDF --> G[[Generar Formato]]
```

### Viabilidad en lienzo · App de captura (teléfono, vertical)

| Pantalla / elemento | Controles de lienzo | Datos | Nota |
|---|---|---|---|
| Inicio y cuenta | `App.OnStart`: `User().Email`; el flujo «Roles» o «Recepción Captura» confirma el grupo | `nut_SRV_GrupoVehiculos` | La cuenta oficial la toma el flujo del encabezado del desencadenador, no la app (CA-02.9) |
| Selector de conductor | `TextInput` de búsqueda + `Gallery` vertical (nombre · CC) | `Filter(Auxiliares, Activo = true)` con `StartsWith` en Title o Documento (delegable) | ≈150 filas; el elegido va a una variable con cédula y nombre |
| Datos del manifiesto | `DatePicker`, `TextInput` numérico (9 dígitos), `ComboBox` de rutas, `Dropdown` tipo, `Dropdown` crédito en la ruta, valores | Rutas filtradas por `nut_SRV_OperacionPiloto` | Los campos se muestran u ocultan según el tipo, como el portal |
| Pestañas | `TabList` (moderno) o botones en un contenedor horizontal | — | Títulos cambian con el tipo de ruta |
| Tablas con «Agregar» y subtotal | Una colección por tipo de detalle + `Gallery` con `TextInput`/`Dropdown` por fila y botón quitar; etiqueta de subtotal con `Sum(col, Valor)` debajo de cada galería | Opciones de `TipoConsignacion` con `Choices()` | Tope técnico `nut_SRV_MaxFilasDetalle` |
| Efectivo | 12 `TextInput` numéricos en contenedor de 2 columnas | — | Total = Σ cantidad × denominación |
| Balance en vivo | Contenedor fijo inferior con etiquetas calculadas | Fórmulas con nombre (`App.Formulas`) | Vista previa; el flujo es la fuente |
| Borrador | `SaveData(colBorrador,"borrador")` / `LoadData` / `ClearData` | Almacenamiento local de Power Apps Mobile | No funciona en navegador ni en Studio: se prueba en el teléfono (D-19) |
| Enviar | `Flow.Run(JSON(colContrato, JSONFormat.Compact))` con `IfError` | Adaptador «Recepción Captura» | Muestra versión o motivos; conserva datos si falla |
| Sin conexión | `Connection.Connected` | — | Ofrece guardar el borrador |

### Viabilidad en lienzo · App de validación (tableta/computador, horizontal)

| Pantalla / elemento | Controles | Nota |
|---|---|---|
| Encabezado del portal | Contenedor con título, «Sede: CALI», fecha | Componente compartido con la app de captura |
| Pestañas del módulo | Botones de navegación por rol (flujo «Roles») | Pendientes, Historial, Imprimir; Envíos rechazados, Tablero y Auxiliares según rol |
| Pendientes por validar | Filtros (`TextInput`, `DatePicker`, `Dropdown`) + `Gallery` horizontal tipo tabla | Delegable: `Estado = "PENDIENTE" && Vigente` (índices) |
| Detalle por categoría | Galerías anidadas por tipo de línea con totales | Líneas por `Legalizacion.Id` (D-04) |
| Decisión | `TextInput` multilínea, `Checkbox`, `ComboBox` de causales, botones Autorizar / Rechazar | Escribe el flujo Dictaminar (ETag) |
| Historial auditado | `Gallery` + la misma pantalla de detalle en modo solo lectura | Estado distinto de PENDIENTE, 3 meses; sin botones de dictamen ni impresión |
| Imprimir legalización | Buscador + dos galerías (aprobados / pendientes y rechazados) | Solo grupo de información (el auditor no imprime); muestra versiones del manifiesto |
| Vista previa del formato | Control `HtmlText` con la misma plantilla HTML del flujo | La plantilla viene del flujo «Generar Formato» (una sola fuente) |
| Imprimir o guardar en PDF | Botón → flujo «Generar Formato» → `Download` del PDF | Marca de agua y firmas dentro del PDF |

### Preguntas nuevas de la v3 (para el dueño del proceso)

| # | Pregunta | Opción recomendada |
|---|---|---|
| P17 | ¿El selector de conductor muestra todos los auxiliares activos o solo los asignados a ese vehículo? | **Todos los activos** (como pidió el dueño); filtrar por vehículo exigiría mantener una asignación más |
| P18 | ¿Se agrega al F-0073 el número de versión junto al manifiesto (CA-10.8) y el recuadro de intercompañía con factura (CA-10.5), que el formato actual no tiene? | **Sí**, como agregados mínimos que aprueba el director de operaciones; el resto del formato no cambia |
| P19 | ¿Fuera de tolerancia se registra con marca (como hoy) o la app bloquea el envío (VAL-BAL-004)? | **Registrar con marca** (como el portal actual) y que el auditor decida |
| P20 | ¿Necesitan ver el módulo de validación actual en pantalla para afinar la distribución? El código del proyecto 2 no se extrajo completo | **Sí**: una captura de pantalla de «Validación Física de Soportes» con datos de prueba |

**Estado de las preguntas (2026-11-25):** siguen **pendientes** P2, P3, P4, P5, P9, P10, P11, P12, P13, P15, P16 y P17 a P20 (las responde el dueño del proceso; se registran aquí con nombre y fecha). Quedan **sin efecto** porque eran del formulario de Forms: P1, P6, P8 y P14; y P7, porque la app de captura lee la lista de rutas. Resuelta en la revisión de la v3: quién consulta e imprime (el auditor consulta en el historial en solo lectura y no imprime).

## Cómo abrir el prototipo (v1 y v2, histórico)

Abre `05-ux/prototipo/index.html` en el navegador (un solo archivo, sin conexión; solo datos sintéticos). Tiene dos partes:

- **A · Formulario de Microsoft Forms, versión 1 (temporal)** para el auxiliar de distribución, sin cuenta corporativa. Botones **Computador / Teléfono** para ver cómo se ve en cada uno. Llega hasta el mensaje de Forms y muestra después qué hace el flujo con el envío (válido o rechazado).
- **B · App interna de lienzo.** La barra punteada es solo del prototipo: **Ver como** (rol), **Escritorio / Teléfono**, **Estado de los datos** (cargando, vacío, error) y **Respuesta del flujo al dictaminar** (se registra, ya dictaminada, propia cédula, sin permiso, falla técnica).

Enlaces directos para revisar sin recorrer todo: `?parte=b&rol=aud&pant=detalle&id=2` (dictamen con una legalización fuera de tolerancia), `?parte=b&rol=inf&pant=previa&id=2&f=F-0073&volver=consulta` (vista previa del formato), `?parte=a&tel=1&pag=r_DEV_1` (fila de devoluciones en teléfono), `?parte=a&fin=1` (mensaje de Forms y flujo).

## Mapa

```mermaid
flowchart LR
  subgraph Captura["Captura v1 (sin cuenta corporativa)"]
    F1["Microsoft Forms<br/>59 secciones · 185 preguntas"] --> F2["Mensaje de Forms"]
    F2 -. "flujo común valida" .-> L1[("Legalizaciones y Líneas")]
    F2 -. "no pasa la validación" .-> L2[("Envíos rechazados (evento)")]
  end
  subgraph App["App de lienzo (cuentas corporativas)"]
    C["scrCarga<br/>flujo Roles"] --> N{"menuApp por rol"}
    N -->|Auditor| B["scrBandeja"]
    B --> D["scrDetalle<br/>dictamen"]
    N -->|Auditor e Información| R["scrRechazados"]
    N -->|Auditor e Información| Q["scrConsulta"]
    Q --> D
    D -->|Información| P["scrVistaPrevia<br/>F-0073 / F-0092"]
    Q -->|Información| P
    N -->|Información, Coordinador, Jefe| T["scrTablero"]
    N -->|Administrador| X["scrAuxiliares<br/>alta · edición · inactivar"]
    N -->|Sin rol| S["scrSinAcceso"]
  end
  L1 --> B
  L2 --> R
```

Navegación por rol (`menuApp`; cada rol ve solo lo suyo, CA-15.3):

| Rol (grupo) | Opciones del menú | Pantalla de inicio |
|---|---|---|
| Auditor de control (`nut_SRV_GrupoAuditores`) | Bandeja de pendientes · Envíos rechazados por validación · Consulta | scrBandeja |
| Auxiliar de información (`nut_SRV_GrupoInformacion`) | Consulta e impresión · Envíos rechazados por validación · Tablero | scrConsulta |
| Coordinador o jefe (`nut_SRV_GrupoTablero`) | Tablero | scrTablero |
| Administrador del personal (`nut_SRV_GrupoAdministracion`, disjunto del grupo de auditores) | Personal de auxiliares | scrAuxiliares |
| Sin rol (Caja, auxiliar de distribución) | Ninguna | scrSinAcceso |

## Prueba de viabilidad por pantalla (controles de lienzo y lista de origen)

Convenciones: controles modernos del catálogo (`ModernButton`, `ModernText`, `ModernCombobox`, `ModernDatePicker`, `ModernCheckbox`, `TextInput`, `Gallery`, `GroupContainer`, `TabList`, `PDFViewer`, `HtmlViewer`, `Rectangle`, `Form`) y componentes `cmpEncabezado`, `cmpNavegacion`, `cmpMensaje`, `cmpCargando`, `cmpFondoModal`, `cmpBienvenida`. Cada pantalla lleva la raíz `cntRaiz<Pantalla>` (GridLayout) con `cmpNavegacion` y el contenido en contenedores AutoLayout. Nada requiere PCF, Dataverse, conectores premium ni HTTP. `[VERIFICAR]` = se confirma con una prueba en DEV antes de dar la pantalla por terminada.

### scrCarga · Cargando (HU-15)
- **Plantilla:** bienvenida. **Controles:** `cmpBienvenida`, `cmpCargando`.
- **Origen:** flujo `Flow - Servicios - Roles Usuario Legalizacion` (Power Apps V2). Devuelve los grupos del usuario; la app guarda `varRol` y navega con `pantallaInicial` según el rol. No hay datos en listas.
- **Viabilidad:** la identidad la toma el flujo del encabezado del desencadenador, nunca de un parámetro (M-02).

### scrBandeja · Bandeja de pendientes (HU-07; plantilla «bandeja de aprobación»)
- **Controles:** filtros en `cntFiltrosBandeja` (AutoLayout horizontal): `txtManifiestoBandeja` (TextInput), `drpTipoRutaBandeja` (ModernCombobox: Todos, CONTADO, CREDITO), `dtpDesdeBandeja` y `dtpHastaBandeja` (ModernDatePicker), `tabMarcasBandeja` (TabList: Todas, Fuera de tolerancia, Posible duplicado), `btnActualizarBandeja` (ModernButton).
- Resultado en `galPendientesBandeja` (Gallery vertical, una fila por legalización): `lblManifiestoBandeja`, `lblVersionBandeja`, `lblOperacionRutaBandeja`, `lblAuxiliarBandeja`, `lblDifContadoBandeja`, `lblDifCreditoBandeja`, chips `cntChipTolerancia`, `cntChipDuplicado`, `cntChipControl10M` (GroupContainer con `ModernText`) y `btnRevisarBandeja`.
- Vacío: `cntVacioBandeja` con `lblVacioBandeja` y `btnLimpiarFiltrosBandeja`. Estados: `cmpCargando`, `cmpMensaje`.
- **Origen:** `LST - Servicios - Legalizaciones` (`nut_SRV_ListaLegalizaciones`).
- **Delegación:** `SortByColumns(Filter(Legalizaciones, Estado.Value = "PENDIENTE" && (Vigente = true || PosibleDuplicado = true) && StartsWith(Manifiesto, txt) && FechaOperacion >= desde && FechaOperacion <= hasta [&& TipoRuta.Value = tipo] [&& FueraTolerancia = true]), "FechaRegistro", SortOrder.Ascending)`. Todas las columnas del filtro están indexadas (Estado, Vigente, PosibleDuplicado, Manifiesto, FechaOperacion, TipoRuta, FueraTolerancia, FechaRegistro). `StartsWith` en lugar de «contiene» para que sea delegable. `[VERIFICAR]` la combinación `||` de dos booleanos en DEV.
- **Ajuste:** el prototipo incluye las versiones PENDIENTE marcadas «Posible duplicado» aunque no sean vigentes; CA-07.1 dice «solo vigentes», pero CA-06.5 y CA-06.7 exigen que el auditor las vea para rechazarlas (pregunta abierta P2).
- «Actualizar bandeja» es un botón (CA-07.6); no hay actualización en vivo.

### scrDetalle · Detalle y dictamen (HU-07, HU-08, HU-09; plantilla «lista y detalle»)
- **Controles:** `btnVolverDetalle`; `lblTituloDetalle` y chips (versión, Vigente, estado, Fuera de tolerancia, Posible duplicado); tarjetas `cntDatosGenerales`, `cntBalanceContado` y `cntBalanceCredito` (visibles según `TipoRuta` y `TieneCreditoMixto`), `cntControl10M` (respuesta SÍ/NO destacada y, si es SÍ, `galClientes10M`); `tabComponentesDetalle` (TabList: Resumen y un componente por tipo con filas y su conteo) y `galLineasDetalle` (Gallery con columnas por tipo mediante `Switch(TipoLinea.Value, …)`); `lblObservacionesAuxiliar`.
- **Panel de dictamen** `cntDictamen` (visible solo para el rol Auditor y `Estado = "PENDIENTE"`): `chkConfirmacionDictamen` (ModernCheckbox, «Confirmo la identidad del auxiliar y los soportes físicos»), `drpMotivoDictamen` (ModernCombobox), `txtComentarioDictamen` (TextInput multilínea), `lblErrorDictamen`, `btnAprobar`, `btnRechazar`. Confirmación en ventana: `cmpFondoModal` + `cntConfirmarDictamen` con `btnCancelarDictamen` y `btnConfirmarDictamen`. Resultado con `cmpMensaje`; la concurrencia y la segregación se muestran en `lblErrorDictamen` con `btnActualizarBandejaDictamen`.
- Información: `cntAccionesImpresion` con `btnImprimirContado` y `btnImprimirCredito` (ver scrVistaPrevia). Los auditores no imprimen (CA-15.3).
- **Origen:** `LST - Servicios - Legalizaciones`; `LST - Servicios - Legalizacion Lineas`; `LST - Servicios - Causales` (`TipoCausal = "Legalización"` y `Activa`); flujo `Flow - Servicios - Dictaminar Legalizacion`.
- **Delegación:** las filas se cargan una vez al abrir con la búsqueda indexada de D-04: `ClearCollect(colLineas, Filter(LegalizacionLineas, Legalizacion.Id = legalizacion.ID))`; `Legalizacion` está indexada y no depende de la convención de `IdOrigen` (migración de Google, contingencia D-17). Trae menos de 100 filas por legalización (límite de 500 de la app). El conteo por componente y el filtro por `TipoLinea` se hacen sobre esa colección, y las filas EVENTO se excluyen allí. `[VERIFICAR]` en DEV, con más de 5.000 elementos en Líneas, que el filtro por `.Id` de la búsqueda se delegue; si no, plan B: `Filter(…, Manifiesto = legalizacion.Manifiesto)` (indexado) y filtrar por versión en la colección.
- **Dictamen:** `Dictaminar.Run(IdLegalizacion, Decision, MotivoId, Comentario, Confirmacion, Modified)` dentro de `IfError`; **nunca** se envía el correo ni el nombre del usuario (M-02). El flujo responde Registrada, YaDictaminada, PropiaCedula, SinPermiso. `[VERIFICAR]` si el conector expone el ETag (B-02); plan: enviar `Modified` y que el flujo relea y compare.
- **Teléfono:** el panel de dictamen queda debajo del contenido; un botón fijo inferior `btnIrDictamen` («Ir al dictamen») lleva el foco a `chkConfirmacionDictamen`. Sin conexión, `btnAprobar` y `btnRechazar` quedan deshabilitados con `DisplayMode = If(Connection.Connected, DisplayMode.Edit, DisplayMode.Disabled)` y se muestra «Sin conexión. Intenta de nuevo cuando tengas señal; lo que escribiste sigue aquí.» No se promete trabajo sin conexión.
- **Textos de error:** ver la tabla de textos literales.

### scrRechazados · Envíos rechazados por validación (HU-07 CA-07.8, HU-17 CA-17.3)
- **Controles:** `txtManifiestoRechazados`, `dtpDesdeRechazados`, `dtpHastaRechazados`, `chkSoloPorAtender` (ModernCheckbox), `galRechazados` (Gallery: fecha, manifiesto, motivos en `lblMotivosRechazado` multilínea, Id del envío de Forms, chip Atendido o Por atender con el LegalizacionId resultante), `cntVacioRechazados`.
- **Origen:** `LST - Servicios - Legalizacion Lineas`, vista «Envíos rechazados por validación».
- **Delegación:** `Filter(LegalizacionLineas, Accion.Value = "ENVIO_RECHAZADO_VALIDACION" && StartsWith(Manifiesto, txt) && FechaEvento >= desde && Atendido = false)` con `SortByColumns(…, "FechaEvento", Descending)`. Accion, Manifiesto, FechaEvento y Atendido están indexadas. Solo lectura.

### scrConsulta · Consulta e impresión (HU-09, HU-10, HU-14 CA-14.7)
- **Controles:** `tabModoConsulta` (TabList: Por manifiesto, Con filtros); por manifiesto: `txtManifiestoConsulta`, `btnBuscarConsulta`, `lblErrorManifiestoConsulta`; con filtros: `dtpDesdeConsulta`, `dtpHastaConsulta`, `drpRutaConsulta`, `txtCedulaConsulta`, `drpEstadoConsulta`; resultado `galVersionesConsulta` (una fila por versión: versión con chip «Vigente», estado, registrada, auditor, validada, motivo) con `btnVerDetalleConsulta`, y solo para Información `btnImprimirContadoConsulta` y `btnImprimirCreditoConsulta` por fila.
- **Origen:** `LST - Servicios - Legalizaciones`; `LST - Servicios - Rutas` para el desplegable de ruta (Información tiene lectura de catálogos).
- **Delegación:** `Filter(Legalizaciones, Manifiesto = txt)` (exacto, indexado); con filtros `FechaOperacion` dentro de la ventana `nut_SRV_VentanaConsultaMeses` (3 meses), `StartsWith(CedulaAuxiliar, txt)`, `Estado.Value = …`, `Ruta.Value = …` `[VERIFICAR]` la igualdad por valor en una columna de búsqueda con Rutas. Cada consulta queda bajo el umbral de 5.000 elementos.
- **Ajuste:** el filtro «Auxiliar» es la **cédula** (texto), no un desplegable con nombres: el rol Información no tiene lectura de `Auxiliares` (matriz D-07). El nombre se muestra desde la columna de búsqueda de la propia legalización.
- Mensajes: «El manifiesto debe tener 9 dígitos.» (`IsMatch(txt, "^\d{9}$")`) y «No se encontró una legalización con ese manifiesto.».

### scrVistaPrevia · Vista previa del F-0073 o F-0092 (HU-10)
- **Controles:** `btnVolverPrevia`, `pdfFormato` (PDFViewer), `btnDescargarPdf`, `btnCambiarFormato` (solo ruta mixta: salen las dos), `cmpCargando` («Generando el formato…»), `cmpMensaje` para errores.
- **Origen:** flujo `Flow - Servicios - Generar Formato Legalizacion` (HTML + «Convertir archivo» de OneDrive a PDF, D-09). El flujo lee `Legalizaciones`, `Legalizacion Lineas` y `Clientes`, y devuelve el PDF. La marca «PENDIENTE DE VALIDACIÓN» o «RECHAZADO» en cada página, el número de versión impresa, el auditor y la fecha de validación y el espacio «Recibido por Caja» **van dentro del PDF** que arma el flujo, no en la app. El prototipo muestra una maqueta HTML de ese PDF, con todas las filas y sin el tope de 16 de la hoja.
- **Autorización (A-01, M-02):** `Generar Formato` toma la identidad (UPN) del encabezado del desencadenador, nunca de un parámetro, y valida en el propio flujo que pertenezca a `nut_SRV_GrupoInformacion`. Atiende **solo a Información**: los auditores y el grupo Tablero no imprimen (CA-15.3) aunque llamen al flujo. Si quien llama no pertenece al grupo, el flujo responde `SinPermiso` **sin datos**, deja un evento `DICTAMEN_DENEGADO` o `ERROR_PROCESO` en la bitácora y la app muestra `cmpMensaje` («No tienes permiso para imprimir este formato. Si crees que es un error, escribe a la mesa de ayuda.»). Ocultar el botón es solo comodidad.
- **Viabilidad:** `PDFViewer.Document` con la salida del flujo `[VERIFICAR tipo de salida «Archivo» o base64, D-09]`. Plan B (RA-06): `HtmlViewer` con la plantilla HTML y `Print()` desde una pantalla limpia. El archivo no se almacena (RG-10.2): `Download()` entrega el PDF a quien lo pidió `[VERIFICAR con datos del flujo]`.

### scrTablero · Tablero (HU-11; plantilla «tablero de seguimiento»)
- **Controles:** filtros `drpPeriodoTablero` (Hoy, Ayer, 7 días, 30 días, Mes actual, Rango), `dtpDesdeTablero` y `dtpHastaTablero` (solo en Rango), `drpRutaTablero`, `drpAuxiliarTablero`, `drpEstadoTablero`, `drpOperacionTablero`, `btnActualizarTablero`. Tarjetas `cntKpiRutas`, `cntKpiAuxiliares`, `cntKpiClientes`, `cntKpiPendientes`, `cntKpiAprobadas`, `cntKpiRechazadas` (GroupContainer con `ModernText`). Tiempo de validación: `galTiempoValidacion` (auditor, mañana, tarde). Rechazo: `lblPorcentajeRechazo` y `galRechazoMotivo` con una barra `shpBarraMotivo` (Rectangle cuyo `Width` = `Parent.Width * porcentaje / 100`) y el valor en texto. Ranking: `galRankingAuxiliar` con el rótulo «Solo informativo» (`lblSoloInformativo`).
- **Origen:** flujo `Flow - Servicios - Indicadores Legalizacion` (Power Apps V2, conexión de servicio). La app **no lee las listas**: el grupo del tablero no tiene acceso a ellas (D-07). Las opciones de los filtros salen de la respuesta del flujo.
- **Autorización (A-01, M-02):** `Indicadores` toma la identidad del encabezado del desencadenador, nunca de un parámetro, y solo responde si pertenece a `nut_SRV_GrupoTablero`, `nut_SRV_GrupoInformacion` o `nut_SRV_GrupoAuditores`. Si no, responde sin datos con `SinPermiso`, deja un evento en la bitácora y la app muestra `cmpMensaje`. Lo mismo vale para `Roles` y `Dictaminar`: cada flujo valida el grupo, no solo el último.
- **Viabilidad:** el flujo devuelve un texto JSON y la app lo convierte con `ParseJSON` y `ForAll` `[VERIFICAR que ParseJSON esté disponible sin funciones experimentales en el entorno]`. **No hay gráficos de línea ni de torta**: el catálogo de Nutresa no trae controles de gráfico y no se usan PCF. Las barras son rectángulos con su valor en texto, y el color nunca es el único portador de la cifra. Sin semáforos, metas ni los umbrales de 2 %, 5 % y 15 % del origen (CA-11.5).

### scrAuxiliares · Personal de auxiliares (HU-12)
- **Controles:** `txtBuscarAuxiliar`, `chkMostrarInactivos`, `btnNuevoAuxiliar`, `galAuxiliares` (nombre, documento, empleador, operación, usuario auditor vinculado, chip Activo o Inactivo, `btnEditarAuxiliar`, `btnInactivarAuxiliar` o `btnReactivarAuxiliar`). Ventana `cmpFondoModal` + `frmAuxiliar` (Form con TypedDataCard): `txtNombreAuxiliar`, `txtDocumentoAuxiliar`, `drpTipoDocumentoAuxiliar`, `txtCargoAuxiliar`, `txtOperacionAuxiliar` (precargada con `nut_SRV_OperacionPiloto`), `txtEmpleadorAuxiliar`, `lblAuditorVinculado` (ModernText de **solo lectura**: el vínculo con un usuario auditor se mantiene únicamente desde la lista por un rol distinto del administrador, M-02 del dictamen C1-PROTO), `chkActivoAuxiliar`, `btnGuardarAuxiliar`, `btnCancelarAuxiliar`. Confirmación al inactivar: `cntConfirmarInactivar`.
- **Origen:** `LST - Servicios - Auxiliares` (`nut_SRV_ListaAuxiliares`).
- **Delegación:** `Filter(Auxiliares, Activo = true && (StartsWith(Documento, txt) || StartsWith(Title, txt)))`; con «Mostrar inactivos» se usa la rama sin el filtro de `Activo`. `Documento` es único e indexado; el chequeo de duplicado usa `LookUp(Auxiliares, Documento = txt)`. La validación «solo dígitos» se hace con `IsMatch(txt, "^\d+$")` antes de enviar y con la validación de columna.
- **Escritura:** `SubmitForm`/`Patch` con `IfError` y `cmpMensaje`, **con los permisos del propio administrador** (Contribuir en Auxiliares; sin eliminar si TI crea ese nivel). Inactivar es poner `Activo = No`; nunca se borra. **Excepción pendiente de decisión del arquitecto (D-18, propuesta):** contradice «la app no escribe en las listas» (`variables-y-referencias.json` › app), la descripción de Auxiliares y CA-12.2. La validación `IsMatch` del cliente se puede saltar, así que el control real es del servidor: columna `Documento` única y validación de columna «solo dígitos» (D-13). Los grupos de administración y de auditores deben ser disjuntos (lo comprueba TI) y se prueba en la Fase 3. **Segregación (M-02):** si el administrador también fuera auditor, podría desvincularse y dictaminar sus propias cédulas; por eso el campo del auditor vinculado es de solo lectura en la app (CA-12.7 cambia, P16). Pregunta P4. Plan B sin excepción: botón «Abrir en la lista» (`Launch` a la lista por variable) con la vista «Activos», como dice HU-12.

### scrSinAcceso · Sin acceso (HU-15 CA-15.3, CA-15.4)
- **Controles:** `cntSinAcceso`, `lblSinAccesoTitulo`, `lblSinAccesoTexto`; `cmpNavegacion` con `menuApp` vacío.
- **Origen:** la respuesta vacía del flujo Roles. Caja y los auxiliares de distribución no tienen acceso a ninguna función interna.

### Parte A · Formulario de Microsoft Forms, versión 1 (D-02, D-14, D-15) — **sustituida en la v3 por la app de captura (D-19)**
Prueba de viabilidad sobre lo que Forms admite hoy `[VERIFICAR]` en el tenant. No es una app de lienzo: se construye en Forms y la recepción la hace `Flow - Servicios - Recepcion Formulario Legalizacion`.

| Elemento del prototipo | Cómo se construye en Forms | Verificación |
|---|---|---|
| Aviso Ley 1581 y aceptación obligatoria | Encabezado con el aviso y una pregunta de opción **obligatoria** como primera sección (CA-01.8) | Texto definitivo: Seguridad de la información (M-04) |
| Fecha, manifiesto, cédula | Fecha; texto con restricción de número: manifiesto entre 100000000 y 999999999 y cédula entera | Restricciones `[VERIFICAR]`; la validación definitiva está en el flujo (HU-02) |
| Ruta | Lista desplegable con opciones fijas (hoy 10 de prueba; en producción las del catálogo, actualizadas a mano) | Pregunta P7 |
| Tipo de ruta y ramificación | Opción única con ramificación por respuesta: CREDITO salta las secciones de contado | Forms ramifica solo con preguntas de opción y solo hacia adelante |
| «¿Tiene crédito mixto?» | Opción única al **final del bloque de contado**, porque Forms no recuerda respuestas anteriores: decide si sigue con el crédito (pregunta P1) | Cambia el orden de CA-01.1 |
| Efectivo por denominación | 12 preguntas de número (7 billetes y 5 monedas), opcionales | — |
| Filas por tipo de detalle | Una entrada por tipo («¿Tienes devoluciones?») y una sección por fila; «¿Agregar otra fila?» ramifica a la fila siguiente o al próximo tipo. Máximos de D-15: devoluciones 8, consignaciones 4, retenciones 3, notas crédito 3, desasignados 3, faltantes SK 3, sobrantes de dinero 2, intercompañía 2, control de $ 10.000.000 2, crédito 8, sobrante de mercancía 2 | Cantidad y tope de secciones `[VERIFICAR]` |
| Control de $ 10.000.000 | Entrada SÍ/NO obligatoria y hasta 2 filas (código, nombre, monto) | El umbral está escrito en el texto: cambiar `nut_SRV_UmbralControlEfectivoCOP` exige editar el formulario (procedimiento documentado) |
| Sin totales ni «CUADRADO / SOBRA / FALTA» | No se muestra ningún cálculo (CA-01.4) | Limitación de Forms (S-04) |
| Observaciones y confirmación | Texto largo opcional y una opción obligatoria de confirmación | — |
| Mensaje al enviar | Mensaje de agradecimiento personalizado; Forms no deja insertar datos de la respuesta ni garantiza recibo al respondiente anónimo | Texto en la tabla de textos literales |
| Teléfono | Forms es responsivo de forma nativa; el prototipo lo simula a 390 px | Probar en un teléfono real en DEV |

**Tamaño:** 185 preguntas y 59 secciones (límite de Forms: 200 preguntas; D-15 estimó 195). El prototipo deja una holgura de 15 preguntas para campos que la Definición v1.4 §4 y §5 pida y que las HU no detallan. Cálculo: 10 generales (aceptación, fecha, manifiesto, cédula, ruta, tipo, crédito mixto, valor de contado, valor de crédito, observaciones) + 1 de confirmación + 12 de efectivo + 11 de entrada por tipo + 151 de filas (campos de cada fila más «¿Agregar otra fila?» salvo la última).

## Ajustes por viabilidad (lo que se pidió o existía en Google frente a lo que se construye)

| # | Pedido o existente en Google | Lo que se construye | Motivo |
|---|---|---|---|
| 1 | Diez gráficos (barras, líneas, torta) con Chart.js | Barras horizontales con rectángulos, tarjetas de cifras y tablas | El catálogo de Nutresa no trae gráficos y los PCF están fuera; D-10 ya lo anticipaba |
| 2 | Vista previa del formato en la hoja | `PDFViewer` con el PDF del flujo; plan B `HtmlViewer` + `Print()` | D-09; `PDF()` de Power Apps es experimental |
| 3 | Marca de agua y numeración de versión en pantalla | Van dentro del PDF que genera el flujo | La app no dibuja la marca |
| 4 | Botón «Imprimir» directo | «Descargar PDF» y se imprime desde el equipo | El documento no se almacena y `Download()` es lo nativo `[VERIFICAR]` |
| 5 | Filtro por auxiliar con nombre | Filtro por cédula | Información no lee `Auxiliares` (D-07) |
| 6 | Administrar auxiliares desde la lista de SharePoint (HU-12) | Pantalla en la app con escritura por permisos del administrador (vínculo de auditor solo lectura) | Pedido en este diseño; excepción pendiente de decisión del arquitecto (D-18, propuesta) |
| 7 | Lista de pendientes solo con novedades (Google) | Todas las pendientes, con marcas y filtros | HU-07 |
| 8 | Actualización continua | Botón «Actualizar bandeja» | Sin notificaciones en vivo en lienzo |
| 9 | Filas en tabla con desplazamiento | `Gallery` con columnas por tipo (no hay tabla de datos en el catálogo) | Catálogo de controles |
| 10 | Tipografía Galano/Poppins | Segoe UI | Pendiente de licencia y disponibilidad en los equipos |
| 11 | Efectos (sombras complejas, animaciones, hover enriquecido, arrastrar y soltar) | No se usan | Prototipo solo con lo nativo |
| 12 | Totales en vivo en el formulario | No existen en Forms; el resultado llega después en la app | S-04 |

Lo que el negocio considere imprescindible de esta tabla (por ejemplo gráficos de línea o torta, o imprimir con un clic) se escala al arquitecto como excepción; hoy no se promete.

## Cómo mejora frente a Google (pasos y campos por tarea)

Referencia de Google: `resumen-codigo.md` y `webapp-1-portal/cliente.html` (22 campos fijos más filas dinámicas; sin inicio de sesión; sin versiones ni segregación). Los pasos de la columna «antes» se estiman del código; se confirman en una sesión con usuarios clave.

| Tarea | Antes (Google) | Después (esta solución) | Efecto |
|---|---|---|---|
| **Auxiliar de distribución registra su legalización** (contado, 3 devoluciones, 1 consignación, 2 retenciones) | 1 pantalla con 22 campos fijos más 6 filas; 5 acciones: abrir, llenar, agregar filas, revisar los totales en vivo, guardar. Sin aviso de datos personales | 23 pantallas de Forms con 54 preguntas en este ejemplo (23 «Siguiente»); sin totales; con aviso de la Ley 1581 y validación posterior en el flujo | **Peor en pasos** (límite de Forms, v1 temporal); igual en datos. Compensa con control: manifiesto de 9 dígitos, cédula activa y trazabilidad. La v2 cambia el canal |
| **Auditor dictamina una legalización** | Abrir el módulo, filtrar (3 filtros), abrir el detalle, escribir observaciones, elegir Autorizar o Rechazar: 6 pasos y 5 campos; sin confirmación ni segregación; se podía re-dictaminar | Abrir la app (inicia en la bandeja), Revisar, marcar la casilla, Aprobar, Confirmar: 5 pasos y 1 campo obligatorio. Rechazar: 6 pasos y 2 campos obligatorios (motivo y comentario) | **Menos pasos y menos campos**, con segregación, concurrencia y motivo de catálogo |
| **Auditor ve por qué falló un envío** | No existía (el portal bloqueaba en el navegador y no quedaba rastro) | Abrir la app, «Envíos rechazados por validación»: 2 pasos, 0 campos | **Nuevo**: ningún envío se pierde |
| **Auxiliar de información reimprime el F-0073 de un manifiesto** | Abrir la hoja, ir a Plantilla, escribir el manifiesto en D8, esperar que se llene, revisar, imprimir la hoja: 6 pasos y 1 campo; máximo 16 devoluciones; sin versiones | Abrir la app, escribir el manifiesto, Buscar, Imprimir contado, Descargar PDF: 5 pasos y 1 campo; todas las filas; ve todas las versiones | **Un paso menos**, sin tope de filas y con la versión vigente identificada |
| **Auxiliar de información imprime los dos formatos de una ruta mixta** | Repetir el procedimiento por formato | Un botón por formato en la misma fila | Un clic menos por formato |
| **Coordinador revisa el tablero** | Abrir el dashboard (carga toda la hoja en el navegador), elegir período y hasta 4 filtros | Abrir la app, elegir período: 2 pasos y 1 campo; cifras calculadas en el servidor | Igual en pasos, más rápido y con cifras iguales a la lista; sin metas ni semáforos |
| **Administrador da de alta a un auxiliar** | Abrir la hoja Configuracion, buscar la fila libre, escribir cédula y nombre, repetir en el segundo archivo (maestro duplicado): 5 pasos y 4 campos; sin validación | Abrir la app, Nuevo auxiliar, llenar nombre, documento y empleador, Guardar: 4 pasos y 3 campos obligatorios (la operación viene precargada) | Menos pasos, un solo lugar, validación de duplicado y de solo dígitos |

## Textos literales (los copia el constructor)

El tono es el de `tono.md`: tuteo en toda la interfaz. Los textos de los criterios de aceptación están escritos con «usted» (por ejemplo «Confirme…»); el prototipo usa la misma frase con tuteo. Qué texto manda es la pregunta P5.

| Situación | Texto | CA |
|---|---|---|
| Bandeja vacía | No hay legalizaciones pendientes. | CA-07.4 |
| Filtros sin resultado | No hay legalizaciones que coincidan con los filtros. · botón «Limpiar filtros» | tono |
| Error al cargar | No pudimos cargar la bandeja. Revisa tu conexión e inténtalo de nuevo. · botón «Reintentar» | tono |
| Fuera de tolerancia | Esta legalización está fuera de tolerancia. | CA-08.8 |
| Aprobar sin casilla | Confirma la identidad del auxiliar y los soportes físicos para aprobar. | CA-08.2 |
| Rechazar sin motivo o comentario | Para rechazar, selecciona un motivo y escribe un comentario. | CA-08.3 |
| Concurrencia | Esta legalización ya fue dictaminada o fue reemplazada por otra versión. Actualiza la bandeja. | CA-08.5 |
| Segregación | No puedes dictaminar legalizaciones de tu propia cédula. | CA-08.7 |
| Sin permiso | No tienes permiso para dictaminar. Si crees que es un error, escribe a la mesa de ayuda. | CA-08.6 |
| Falla técnica | No pudimos registrar el dictamen. Revisa tu conexión e inténtalo de nuevo; la legalización sigue pendiente. | tono |
| Confirmar aprobar | ¿Aprobar la legalización del manifiesto 420100231? · Quedará APROBADA con tu usuario y la fecha de hoy. No podrás cambiar esta decisión. · «Cancelar» y «Aprobar legalización» | UX-TRA-11 |
| Confirmar rechazar | ¿Rechazar la legalización del manifiesto 420100231? · Quedará RECHAZADA por «motivo». Se avisará a los auditores y a información, y el auxiliar podrá reenviar una versión corregida. No podrás cambiar esta decisión. · «Cancelar» y «Rechazar legalización» | CA-08.3 |
| Éxito al aprobar | Legalización 420100231 aprobada. Ya no aparece en la bandeja. | CA-07.6 |
| Éxito al rechazar | Legalización 420100231 rechazada. Se avisó a los auditores y a información. | CA-16.2 |
| Ya dictaminada (solo lectura) | Esta legalización ya fue dictaminada. Solo puedes consultarla. | CA-08.4 |
| Posible duplicado | Ya existe una versión vigente de este manifiesto. Rechaza la versión que no corresponda; si es una suplantación, usa el motivo «Envío no válido o suplantación». | CA-06.5, CA-06.7 |
| Manifiesto inválido | El manifiesto debe tener 9 dígitos. | CA-09.1 |
| Manifiesto sin resultado | No se encontró una legalización con ese manifiesto. | CA-09.2 |
| Formato | El archivo no se guarda en la solución. Descárgalo y ábrelo en tu equipo para imprimirlo. | RG-10.2 |
| Alta de auxiliar | Auxiliar de prueba 13 guardado. Puede registrar legalizaciones desde el próximo envío. | CA-12.1 |
| Documento con símbolos | El documento debe tener solo números, sin puntos ni letras. | CA-12.5 |
| Documento repetido | Ya existe un auxiliar con ese documento. | CA-12.4 |
| Inactivar | ¿Inactivar a Auxiliar de prueba 04? · No podrá enviar nuevas legalizaciones. Sus legalizaciones anteriores se conservan. Puedes reactivarlo cuando lo necesites. · «Cancelar» y «Inactivar auxiliar» | CA-12.3 |
| Sin acceso | No tienes acceso a esta aplicación. · Si crees que es un error, escribe a la mesa de ayuda. | CA-15.4 |
| Forms: campo vacío | Esta pregunta es obligatoria. (mensaje propio de Forms) | — |
| Forms: agradecimiento | Recibimos tu envío. Un flujo automático lo revisa en los próximos minutos y después un auditor valida tus soportes. Este mensaje no significa que tu legalización esté aprobada. Si algo no pasa la revisión automática, tu coordinador o el auxiliar de información te avisarán y podrás volver a enviar el formulario con el mismo manifiesto. | CA-01.5, HU-17 |

## Preguntas abiertas para el dueño del proceso (con opción recomendada)

| # | Pregunta | Opción recomendada |
|---|---|---|
| P1 | CA-01.1 pide «¿Tiene crédito mixto?» en la primera sección. Forms no recuerda respuestas, así que la pregunta que decide si sigue el crédito tiene que ir al final del contado. ¿Se acepta ese orden? | **Sí, al final del bloque de contado** (una sola pregunta, sin contradicciones). La alternativa es preguntarla dos veces, al inicio y al final, y rechazar en el flujo si no coinciden |
| P2 | ¿La bandeja muestra también las versiones PENDIENTE marcadas «Posible duplicado» que no son vigentes? CA-07.1 dice solo vigentes; CA-06.5 y CA-06.7 las necesitan | **Sí, con la marca visible** |
| P3 | ¿Un auditor puede aprobar una legalización fuera de tolerancia? (S-04 dice que la rechaza; CA-08.8 solo advierte) | Dejar «Aprobar» disponible con la advertencia y **exigir comentario** |
| P4 | ¿La administración del personal se hace en la app (alta, edición, inactivar con los permisos del administrador) o desde la lista de SharePoint? Pendiente de decisión del arquitecto (D-18, propuesta) | **En la app**, con vínculo de auditor solo lectura y grupos disjuntos. Si el arquitecto no acepta la excepción, plan B: botón «Abrir en la lista» |
| P5 | Los textos de los CA usan «usted»; el estándar de One Nutresa es tuteo. ¿Se tutean? | **Sí**; se actualizan los CA en C1-HU con los textos de la tabla |
| P6 | El auxiliar pasa por una pantalla por cada tipo de detalle aunque no lo tenga (23 pantallas en el ejemplo). ¿Se agrupan y ordenan las entradas por frecuencia con el histórico de 3.782 filas, o se agrega una pregunta inicial «¿Tienes algún detalle además del efectivo?» que salte 8 entradas? | **Medir con el histórico** y ordenar por frecuencia; la pregunta inicial solo si más de la mitad de las rutas no trae detalles |
| P7 | ¿Ruta como lista desplegable fija (82 rutas, se actualiza a mano como los tipos de consignación) o texto libre que valida el flujo? | **Lista desplegable** |
| P8 | ¿Hay manifiestos que empiecen en 0? La restricción numérica de Forms los rechazaría | Si los hay, texto sin restricción y validación solo en el flujo |
| P9 | Tablero: la hora de corte (12:00 p. m. propuesta), el denominador del % de rechazo por motivo (dictaminadas, como en el prototipo) y qué versiones cuentan | Confirmar los tres con el dueño |
| P10 | Correos: ¿«Envío rechazado por validación» llega también al grupo de información? ¿La alerta por cédula lleva la cédula enmascarada (CA-16.3 dice que ningún correo lleva cédulas, CA-17.6 sí)? | Sí a información; cédula con solo los 4 últimos dígitos |
| P11 | Tipo de documento del auxiliar (H-12): el prototipo muestra CC, CE, PPT y PAS, pero la columna `Documento` solo acepta dígitos | Si solo hay cédulas, quitar el campo |
| P12 | CA-09.6 pide filtrar por auxiliar; el diseño filtra por **cédula** porque Información no lee la lista de Auxiliares (D-07). ¿Se acepta? | **Sí, por cédula**; ajustar CA-09.6 en C1-HU |
| P13 | CA-15.4 pide el mensaje de acceso denegado de SharePoint; el diseño muestra una pantalla propia `scrSinAcceso` con tono One Nutresa. ¿Se acepta? | **Sí**; el mensaje de SharePoint sigue valiendo para quien abre una lista directamente |
| P14 | CA-01.3 fija las filas por `nut_SRV_MaxFilasDetalle`, pero en Forms van fijas por sección (el crédito suma 8 filas para sus 5 componentes). ¿Se acepta que cambiar el máximo exija editar el formulario? | **Sí**, con el procedimiento documentado, igual que el umbral del control de efectivo; recontar las 200 preguntas al cambiar un campo por fila (cada campo extra en 8 filas suma 8 preguntas) |
| P15 | CA-10.1 dice «Imprimir»; el diseño ofrece «Imprimir contado (F-0073)» e «Imprimir crédito (F-0092)» que abren la vista previa y se **descarga** el PDF, que se imprime desde el equipo. ¿Se acepta? | **Sí**; la impresión directa queda como plan B (`Print()`) |
| P16 | CA-12.7 dice que el administrador completa el «Usuario auditor vinculado»; el diseño lo deja de solo lectura en la app (M-02). ¿Quién lo mantiene? | Un rol distinto del administrador, desde la lista, y los grupos de administración y auditores disjuntos |

