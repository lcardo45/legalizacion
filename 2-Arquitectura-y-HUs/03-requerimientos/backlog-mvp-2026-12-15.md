# Backlog priorizado para el producto mínimo del 15/12/2026

Iniciativa SD-2026-0015 · Sesión 3 (2026-11-25) · Decisiones D-22 (alcance nacional), D-23 (comprobantes de pago) y D-24 (producto mínimo). Propuesta para el Product Owner y el dueño del proceso: la priorización no la aprueba Claude.

**Acuerdo de la reunión de validación del 25/11/2026 («Formato de Legalización - NutreFrios»):** producto mínimo construido a partir del prototipo, listo antes del 15/12/2026 (apagado de Google Workspace). Quedan unas 12 jornadas hábiles (del 26/11 al 14/12, sin el 8/12 festivo).

## 1. Producto mínimo (antes del 15/12/2026), en orden de construcción

| Orden | HU | Historia | Tamaño | Por qué entra |
|---|---|---|---|---|
| 1 | HU-12 | Administrar el personal activo de auxiliares (con ciudad) | M | Catálogo de conductores por ciudad que usa la captura |
| 2 | HU-13 | Catálogos de rutas (con ciudad), clientes, causales y tipos de consignación | S | Rutas por ciudad y motivos de rechazo |
| 3 | HU-02 | Validar datos generales y registrar en el flujo común (ciudad del vehículo) | L | Núcleo del registro |
| 4 | HU-03 | Validar contado y novedades | L | Reglas que hoy aplica el portal |
| 5 | HU-04 | Validar crédito | M | Reglas que hoy aplica el portal |
| 6 | HU-05 | Balances y tolerancia ±$1.000 | L | Resultado oficial del balance |
| 7 | HU-01 | App de captura con la cuenta del vehículo | L | Reemplaza el portal de Google |
| 8 | HU-18 | Adjuntar comprobantes de pago | M | Decisión del dueño del proceso para esta versión |
| 9 | HU-17 | Envíos rechazados por validación | M | Ningún envío se pierde |
| 10 | HU-06 | Versionar tras un rechazo | L | El conductor corrige después de un rechazo |
| 11 | HU-07 | Bandeja de pendientes y detalle (por ciudad) | M | Validación física |
| 12 | HU-08 | Autorizar o rechazar con motivo | L | Dictamen |
| 13 | HU-19 | Validar los comprobantes de pago | M | Decisión del dueño del proceso para esta versión |
| 14 | HU-15 | Auditoría y acceso por rol y por ciudad | L | Seguridad mínima para operar con datos reales |
| 15 | HU-09 | Consulta y módulo de impresión (por ciudad) | M | Entrada a la impresión |
| 16 | HU-10 | Formatos F-0073 y F-0092 | L | Caja recibe el formato impreso |

Suma: 39 de 47 puntos (8 L, 7 M, 1 S) · estimación ≈ 24 a 39 jornadas en secuencia. **No cabe completo en 12 jornadas**: riesgo de fecha alto (R-06). Propuesta para decidir con el Product Owner:
- Construir en paralelo listas y flujo común (HU-12, HU-13, HU-02 a HU-05) mientras se arma la app de captura sobre el contrato (HU-01, HU-18).
- **Corte del 10/12/2026:** si la app de validación (HU-07, HU-08, HU-19) no está, aplica la contingencia de D-17: la captura opera, las legalizaciones quedan PENDIENTES, el auditor valida físicamente sobre el formato impreso y el dictamen digital se registra después.
- Si hay que recortar más, lo primero que sale del mínimo es el módulo de impresión con vista previa (HU-09 CA-09.8) a cambio de imprimir desde la consulta (HU-10 se conserva porque Caja necesita el formato).

## 2. Después del 15/12/2026

| HU | Historia | Tamaño | Nota |
|---|---|---|---|
| HU-11 | Tablero informativo (por ciudad y nacional) | L | Informativo; no bloquea la operación |
| HU-14 | Migrar el histórico de Cali | L | La extracción ya está hecha (A-01); la carga se hace después del apagado |
| HU-16 | Notificar pendientes y rechazos _(propuesta)_ | M | Mejora pendiente de aceptación del PO |

## 3. Versión posterior (fuera de esta versión)

Pedidos de la reunión del 25/11 que el dueño del proceso dejó para después (no tienen HU todavía; se redactan cuando se prioricen, en una hija nueva):
- **Adjunto de cupones** en la legalización.
- **Adjunto de notas** (notas crédito u otras notas soporte).
- **Adjunto de documentos de la ruta.**

## 4. No aplican (decisión del dueño del proceso, 25/11/2026)

- Devoluciones certificadas.
- Saldos en cartera.
- Cambios a la validación.

## 5. Ciudades

El modelo nace nacional (Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali) con las mismas reglas para todas. La primera ciudad que opera la confirma el dueño del proceso (por omisión Cali, donde está el origen); las demás se habilitan en `nut_SRV_CiudadesHabilitadas` cuando tengan auxiliares, rutas, grupos por ciudad y cuentas de vehículo (D-20, D-22).
