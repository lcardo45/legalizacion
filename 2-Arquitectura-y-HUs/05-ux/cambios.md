# Cambios del prototipo — SD-2026-0015 · Liquidador y Legalización de Caja - Cali

Cada ronda es una versión en `prototipo/vN/` (HTML, `pantallas.json` y capturas). C1-PROTO aprueba **una versión concreta**; la que se apruebe es la que construye la Fase 2. El plugin nunca aprueba esta compuerta.

## Estado de la compuerta C1-PROTO

| Versión aprobada | Fecha | Aprobó (dueño del proceso y usuarios clave) | Registro |
|---|---|---|---|
| — | — | — | Pendiente. Cuando el acelerador declare la aprobación, anotar aquí versión, fecha y nombre de quien aprobó, y registrar `estado.py compuerta C1-PROTO` |

## Ronda v5 — 2026-11-25 (reunión de validación «Formato de Legalización - NutreFrios» · sesión 3)

**Qué pidió el negocio.** En la reunión participaron Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali. El dueño del proceso decidió:
1. **Alcance nacional** con las mismas reglas en todas las ciudades (D-22).
2. Solo el **adjunto de comprobantes de pago** (fotos o archivos de consignaciones y pagos), validado por el auxiliar de control (D-23). Cupones, notas y documentos de la ruta quedan para una versión posterior; devoluciones certificadas, saldos en cartera y cambios a la validación no aplican.
3. **Producto mínimo** a partir de este prototipo, listo antes del 15/12/2026 (D-24).

**Qué cambió (por eso hay v5).**
- Barra del prototipo: selector «Ciudad del grupo» para simular la cuenta de vehículo o el usuario de cada ciudad; «Todas (grupo nacional)» solo para los roles de la app de validación.
- App de captura: el encabezado muestra la ciudad de la cuenta del vehículo; el selector de conductores y la lista de rutas solo traen los de esa ciudad (CA-01.10, CA-13.6). En «3. Transacciones» (consignaciones) y en «1. Control Créditos» / «6. Créditos» (facturas) cada fila tiene «📷 Adjuntar comprobante» (cámara o archivo JPG, PNG o PDF, máximo 5 MB y 10 por legalización) y «Quitar» (HU-18). El resumen y la respuesta del registro dicen cuántos comprobantes se adjuntaron.
- App de validación: el encabezado muestra la ciudad en lugar de «Sede: CALI»; pendientes, historial e impresión solo muestran la ciudad del usuario; el grupo nacional ve todas con la ciudad delante de la ruta (CA-07.10, CA-09.9). La bandeja marca con 📎 las legalizaciones con comprobantes. En el detalle, «Consignaciones y comprobantes de pago» muestra «📎 Ver» (visor con la imagen y los datos de la fila), el estado Pendiente / Válido / No válido con observación obligatoria si no es válido y el contador «validados X de N» (HU-19). «Autorizar» se bloquea si queda un comprobante pendiente y advierte si hay alguno no válido; se agrega el motivo «Comprobante de pago no válido». El historial muestra los estados en solo lectura.
- Los formatos F-0073 y F-0092 **no cambian** (los comprobantes no se imprimen).

**HU ajustadas:** HU-01 (CA-01.10, CA-01.11), HU-02 (CA-02.10), HU-07 (CA-07.10, CA-07.11), HU-08 (CA-08.9, CA-08.10), HU-09 (CA-09.9), HU-11 (CA-11.8), HU-12 (CA-12.9), HU-13 (CA-13.6), HU-14 (CA-14.8), HU-15 (CA-15.9, CA-15.10), HU-17; nuevas **HU-18** (adjuntar comprobantes) y **HU-19** (validar comprobantes).

**Preguntas nuevas:** P21 a P26 en `mapa-pantallas.md`.

**Archivos de la v5:** `prototipo/v5/index.html`, `prototipo/v5/pantallas.json`, `prototipo/v5/capturas/` (4: ciudad Bogotá en la captura, comprobante adjunto, detalle con visor y bloqueo de «Autorizar», pendientes del grupo nacional). `prototipo/index.html` es idéntico a `v5/index.html`. La v4 se conserva sin cambios. **Hay que volver a presentar C1-PROTO con la v5.**

## Ronda v4 — 2026-11-25 (revisión de la v3 por la persona · sesión 2)

**Qué pidió el negocio.** El formulario de ingreso de la v3 está bien, con estos ajustes:
1. Subtotales debajo de cada tabla de la captura.
2. La pestaña «6. Cartera» se llama **«6. Créditos»** (más claro).
3. El «Historial auditado» debe permitir ver la legalización en modo lectura.
4. El auditor no imprime.

**Qué cambió.**
- Captura: subtotal debajo de cada tabla, que se actualiza al digitar (efectivo: subtotal de billetes, de monedas y total; sobrantes de mercancía: total de unidades). Pestaña «6. Créditos»; en el balance inferior, «Total créditos» y «Diferencia créditos». La pestaña activa queda visible en la barra.
- Validación: al elegir una fila del «Historial auditado» se abre la legalización completa en solo lectura (cabecera, conductor, cuenta del vehículo, categorías, observaciones, dictamen y motivo), sin botones de autorizar, rechazar ni imprimir.
- El auditor ya no ve «Imprimir legalización»; ese módulo es solo del auxiliar de información (HU-09, HU-10 RG-10.3, HU-15 CA-15.3, D-21).
- Los formatos F-0073 y F-0092 **no cambian**: «Cartera» sigue en sus textos porque es el formato aprobado.

**HU ajustadas:** HU-01 CA-01.4 (subtotales y «6. Créditos»), HU-07 CA-07.9 (historial en solo lectura), HU-09 (resuelto el pendiente de quién consulta), HU-10 RG-10.3 y HU-15 CA-15.3 (auditor sin impresión).

**Sigue pendiente:** las preguntas P2, P3, P4, P5, P9 a P13, P15, P16 y P17 a P20 de `mapa-pantallas.md` (P1, P6, P7, P8 y P14 quedan sin efecto al dejar Forms), más la confirmación de D-20.

**Archivos de la v4:** `prototipo/v4/index.html`, `prototipo/v4/pantallas.json`, `prototipo/v4/capturas/` (12). `prototipo/index.html` es idéntico a `v4/index.html`. La v3 se conserva sin cambios.

## Ronda v3 — 2026-11-24 (pedido del dueño del proceso al validar la v2 · sesión 2)

**Qué pidió el negocio.** Al revisar la v2, el dueño del proceso pidió:
1. Capturar en una **app de lienzo**, no en el formulario de varias páginas (no era práctico de diligenciar).
2. Una **cuenta corporativa por teléfono de vehículo**; al diligenciar, el conductor (nombre y cédula) se **elige de una lista** y queda en el registro.
3. La **app de validación lo más parecida posible a la actual** de Apps Script; solo el módulo de impresión puede cambiar un poco.
4. Los **formatos de impresión iguales al formato aprobado actual** (la v2 los cambió mucho).

**Qué cambió (por eso hay v3).**
- **Parte A · App de captura (teléfono).** Reemplaza el formulario de Forms. Selector de conductor con búsqueda por nombre o cédula; «Datos del Manifiesto» con los campos del portal; pestañas del portal («1. Efectivo», «2. Devoluciones/Ret.», «3. Transacciones», «4. Faltantes & Obs.», «5. Sobrantes», y «6. Cartera» si hubo pedidos a crédito; en crédito exclusiva «1. Control Créditos» a «5. Sobrantes Mercancía»); botón «Agregar» en cada tabla; balance en vivo «CUADRADO / SOBRA DINERO / FALTA DINERO»; «Guardar borrador», «Abrir borrador», «Borrar todo y reiniciar»; fila incompleta señalada en su pestaña; resumen con aviso Ley 1581; respuesta del flujo (registrada con versión, o motivos con los datos conservados); sin conexión; cuenta fuera del grupo de vehículos.
- **Parte B · App de validación.** Estructura del módulo actual «Validación Física de Soportes»: encabezado con sede y fecha; «Pendientes por validar» con filtros (manifiesto, fecha de operación, tipo de ruta) y columnas de novedades; detalle por categoría con totales; «Observaciones y hallazgos de la verificación»; «Decisión del auxiliar de control» con **Autorizar / Rechazar** (más casilla y motivo de catálogo de HU-08); «Historial auditado». Se agregan al detalle el **conductor elegido** y la **cuenta del vehículo**.
- **Módulo de impresión.** Como el portal: buscador, «Manifiestos aprobados», «Pendientes y rechazados», pestañas «Formato de Caja (Contado)» y «Formato de Cartera (Crédito)», «Imprimir o guardar en PDF». Cambio pequeño: muestra las versiones del manifiesto y la vigente.
- **Formatos F-0073 y F-0092.** Réplica del formato aprobado actual (`print-area` y `print-area-credito` de `cliente.html`): encabezado, cabecera, billetes y monedas, observaciones (con los sobrantes de mercancía como hoy), resumen de balance, rótulos («¡CUADRADO!», «¡SOBRA DINERO!», «¡OJO! FALTA DINERO»; en cartera «¡CARTERA VERIFICADA Y CUADRADA!» y demás), recuadros, pregunta de $10 millones, firmas y marca de agua («Pendiente de aprobación, no válido para legalización en caja» / «Legalización rechazada, no válida para legalización en caja»). **Agregados mínimos** (en recuadro punteado azul, para aprobación del director de operaciones): número de versión junto al manifiesto (CA-10.8) y recuadro de intercompañía con su factura cuando existe (CA-10.5). El logo es un marcador hasta definir `nut_SRV_LogoFormatoUrl`.

**Sin cambiar frente a la v2:** envíos rechazados, tablero y personal de auxiliares (se abren desde el enlace a la v2), estados de carga y error, D-18 propuesta.

**Para validar la v3 con el negocio.**
1. Conductor: elegir conductor, manifiesto 420100777, valor $1.000.000, efectivo y una consignación hasta ver «CUADRADO»; guardar y abrir borrador; dejar una fila incompleta; enviar. Repetir con 420100245 para ver un rechazo, y con «CRÉDITO EXCLUSIVA».
2. Auditor: filtrar, abrir 420100245 (fuera de tolerancia y $10M SI), intentar autorizar sin casilla, rechazar sin motivo, y las respuestas del flujo.
3. Información: imprimir 420100245 (pendiente, marca ámbar), 420100260 (mixta, dos formatos), 420100288 (crédito exclusiva), 420100301 (dos versiones, una rechazada) y 420100198 (aprobada, sin marca, con auditor y fecha).
4. Comparar los formatos impresos con un F-0073 y un F-0092 reales del portal.

**Preguntas nuevas (P17 a P20)** en `mapa-pantallas.md`.

**Archivos de la v3:** `prototipo/v3/index.html`, `prototipo/v3/pantallas.json`, `prototipo/v3/capturas/`. La v3 se conserva; la que se presenta ahora es la v4.

## Ronda v2 — 2026-11-24 (correcciones del dictamen C1-PROTO de gobierno)

**Qué pidió el negocio.** Nada todavía: la v1 no se ha presentado a los usuarios clave. La v2 incorpora el dictamen de gobierno `compuertas/dictamen-C1-PROTO.md` (favorable con observaciones). La v2 se conserva sin cambios; la versión que se presenta ahora es la v3.

**Qué cambió en lo visible (por eso hay v2):**
- En la ventana de alta y edición de auxiliares, «Usuario auditor vinculado» pasa a **solo lectura** con una nota (M-02): lo mantiene otro rol desde la lista, para que un administrador que también sea auditor no pueda desvincularse y dictaminar sus propias cédulas.
- `pantallas.json`: `scrCarga` es de tipo «bienvenida» y `scrSinAcceso` no lleva columnas (B-05). Captura `10-auxiliares-modal.png` actualizada.

**Correcciones documentales (no cambian lo que ve el negocio):**
- A-01: `Generar Formato` solo atiende a Información, e `Indicadores` a Tablero, Información y Auditores; la identidad sale del encabezado del disparador, y si no pertenece al grupo el flujo responde sin datos y deja un evento en la bitácora (`mapa-pantallas.md`).
- M-01: la escritura de la administración de auxiliares con `Patch` queda como **excepción pendiente de decisión del arquitecto**, con plan B «Abrir en la lista»; se registró **D-18 (propuesta)** en `decisiones.md`.
- M-03: variable `nut_SRV_GrupoAdministracion` agregada en `variables-y-referencias.json` y citada en la tabla de roles.
- M-04: el detalle carga las filas con la búsqueda indexada `Legalizacion.Id` de D-04, no con `StartsWith`; con `[VERIFICAR]` en DEV con más de 5.000 elementos.
- M-05: preguntas P12 a P16 (cédula en CA-09.6, pantalla propia frente a CA-15.4, filas fijas frente a CA-01.3, descargar frente a imprimir en CA-10.1, y el vínculo de auditor frente a CA-12.7).
- B-01: `notificaciones.md` y `rubrica-ux.md` ya no dicen que faltan `nut_SRV_UrlApp` y `nut_SRV_CorreoSoporte` (existen). B-04: el glosario dice «tolerancia vigente».

**Sin cambiar (quedan abiertos):** B-02 (filtro «Atendido» según la opción que elija el arquitecto en M-03 de C1-ARQ), B-03 (lista definitiva de campos por fila antes de construir Forms), B-06 (accesibilidad pendiente pasa a casos de QA de la Fase 3) y B-07 (acuerdo sobre Rutas y Causales, y migración del entorno).

**Archivos de la v2:** `prototipo/v2/index.html`, `prototipo/v2/pantallas.json`, `prototipo/v2/capturas/`. `prototipo/index.html` es idéntico a `v2/index.html`.

## Ronda v1 — 2026-11-23 (primera versión para presentar)

**Qué pidió el negocio.** Todavía nada: es la primera presentación. El encargo del acelerador fue un prototipo con dos partes en un mismo HTML navegable:

1. El formulario de Microsoft Forms de la versión 1 (temporal), para el auxiliar de distribución sin cuenta corporativa: aviso de la Ley 1581, datos generales, efectivo, secciones por tipo de detalle según D-15, control de $ 10.000.000, observaciones, confirmación, vista en teléfono y la pantalla de envío con la explicación de que la validación llega después.
2. La app de lienzo interna, por rol: auditor (bandeja, envíos rechazados, detalle, dictamen), auxiliar de información (consulta, impresión F-0073 y F-0092), coordinadores y jefes (tablero informativo) y administración del personal; con navegación por rol y sin acceso para Caja.

**Qué contiene la v1.**

- Parte A: 59 secciones y 185 preguntas (límite de Forms: 200), con ramificación «¿Agregar otra fila?», vista en computador y teléfono, y el mensaje de Forms con el siguiente paso.
- Parte B: 9 pantallas (`scrCarga`, `scrBandeja`, `scrDetalle`, `scrRechazados`, `scrConsulta`, `scrVistaPrevia`, `scrTablero`, `scrAuxiliares`, `scrSinAcceso`) y 4 ventanas (confirmar aprobar, confirmar rechazar, alta o edición de auxiliar, inactivar).
- Estados principales: cargando, vacío, error de conexión, y cinco respuestas del flujo de dictamen (se registra, ya dictaminada, propia cédula, sin permiso, falla técnica).
- 48 verificaciones automáticas de flujo y ramas pasan (Forms, roles, validaciones, dictamen y administración).

**Decisiones de diseño que el negocio debe confirmar** (detalle y opción recomendada en `mapa-pantallas.md`, «Preguntas abiertas»):

| # | Decisión tomada en la v1 | Por qué |
|---|---|---|
| P1 | «¿Tiene crédito mixto?» va al final del bloque de contado | Forms no recuerda respuestas; es la única forma de preguntarla una sola vez. Cambia el orden de CA-01.1 |
| P2 | La bandeja incluye los posibles duplicados no vigentes | CA-06.5 y CA-06.7 los necesitan; CA-07.1 dice solo vigentes |
| P3 | «Aprobar» sigue disponible en una legalización fuera de tolerancia, con advertencia | S-04 y CA-08.8 no lo prohíben ni lo permiten con claridad |
| P4 | La administración del personal se hace en la app | Lo pidió el encargo; contradice «la app no escribe en las listas»: excepción pendiente de decisión del arquitecto (D-18, propuesta), con plan B «Abrir en la lista» |
| P5 | Interfaz con tuteo | Estándar de One Nutresa; los CA están en «usted» |
| P6 | Una pantalla de Forms por tipo de detalle | Forms ramifica por sección; son 23 pantallas en el ejemplo de 3 tipos con filas |
| P7 | La ruta es una lista desplegable con opciones fijas | Menos errores que el texto libre |
| P9 | Hora de corte de mañana y tarde a las 12:00 p. m.; el % de rechazo por motivo se calcula sobre las dictaminadas | Propuestas de HU-11 sin confirmar |
| P10 | N-03 también para información; la alerta por cédula lleva la cédula enmascarada | HU-16 y HU-17 no son concluyentes |

**Ajustes por viabilidad frente a lo pedido** (12 en `mapa-pantallas.md`; los más visibles):

- Los gráficos de línea y torta de Google no se construyen; el tablero usa tarjetas, tablas y barras horizontales con el valor escrito.
- La marca de agua, la versión impresa y «Recibido por Caja» van dentro del PDF que genera el flujo; la app solo lo muestra y lo descarga.
- El filtro de auxiliar en la consulta es por cédula, porque Información no lee la lista de auxiliares.
- El alta, la edición y la inactivación de auxiliares escriben con los permisos del administrador (excepción por aprobar).

**Defectos corregidos antes de presentar.** Foco invisible sobre el fondo verde de Forms; botones de 40 px y textos de 12 a 13 px en teléfono; desbordamiento horizontal del detalle en teléfono; etiqueta repetida en la primera sección; bordes de campos con el token de divisor; los motivos de rechazo del tablero no sumaban las rechazadas (ahora sí); la pregunta del crédito mixto se movió para que Forms pueda ramificar.

**Limitaciones conocidas de la v1** (no se prometen en C1-PROTO): sin gráficos de línea ni torta; sin totales en vivo en Forms; sin borrador en Forms; sin trabajo sin conexión; tipografía Segoe UI en lugar de Galano y Poppins; las cifras del tablero son de ejemplo.

**Archivos de la v1:** `prototipo/v1/index.html`, `prototipo/v1/pantallas.json` y `prototipo/v1/capturas/` (13 imágenes). `prototipo/index.html` es siempre la versión que se está presentando (hoy la v2).

**Siguiente paso.** Presentar la v1 al dueño del proceso y a los usuarios clave (auditores, información, coordinación, administración del personal y un auxiliar de distribución). Anotar aquí lo que pidan como «v3: …» y generar `prototipo/v3/`.

## Cómo validar la v1 (para la sesión con el negocio)

1. **Formulario (parte A).** Hacer un envío completo de una ruta de contado con devoluciones; probar «¿Agregar otra fila?»; repetir con ruta de crédito y con crédito mixto; verlo en el teléfono; leer el mensaje final. Preguntas: ¿el orden y la cantidad de pantallas son aceptables para un auxiliar en campo? ¿Qué tipos de detalle son los más frecuentes?
2. **Auditor.** Abrir la bandeja, filtrar por «Fuera de tolerancia» y «Posible duplicado», abrir el manifiesto 420100245, revisar los componentes y probar aprobar sin casilla, rechazar sin comentario y las cinco respuestas del flujo.
3. **Información.** Buscar el manifiesto 420100301 (dos versiones, una rechazada), ver el detalle y abrir la vista previa de F-0073 y F-0092 (manifiesto 420100260, ruta mixta).
4. **Coordinación.** Revisar el tablero: ¿faltan indicadores? ¿El ranking informativo es aceptable sin metas?
5. **Administración.** Dar de alta, editar e inactivar un auxiliar; probar un documento con puntos y uno repetido.
6. **Caja.** Elegir «Sin rol» y confirmar que no ve nada.
7. **Desviaciones frente a las HU (P12 a P16).** Confirmar: filtro por cédula en la consulta (CA-09.6); pantalla propia de «Sin acceso» (CA-15.4); filas fijas por sección en Forms (CA-01.3); descargar el PDF en lugar de imprimir directo (CA-10.1); y quién mantiene el usuario auditor vinculado, que en la v2 es solo lectura en la app (CA-12.7).
