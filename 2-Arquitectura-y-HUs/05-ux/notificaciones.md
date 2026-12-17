# Notificaciones — SD-2026-0015 · Liquidador y Legalización de Caja - Cali

Versión del diseño: v1 (2026-11-23). Fuentes: HU-01, HU-16, HU-17, D-12, D-14. Canal único: **Outlook a grupos** (`Office 365 Outlook › Enviar un correo (V2)`, conexión `nut_SRV_Outlook`). No se usan tarjetas de Teams ni Aprobaciones: el dictamen exige pantalla de detalle y control de concurrencia propio (D-12). Los destinatarios son siempre variables de entorno, nunca correos escritos. Los auxiliares de distribución no tienen correo corporativo: la única «notificación» que reciben es el mensaje de Forms (N-06).

## 1. Inventario

| ID | Disparador | Destinatario (variable) | Canal | Propósito | Acción esperada | Plazo | Reemplaza en Google |
|---|---|---|---|---|---|---|---|
| N-01 | Legalización registrada en PENDIENTE (HU-16 CA-16.1) | Auditores (`nut_SRV_CorreoAuditores`) | Correo | Decidir | Abrir la bandeja y dictaminar | Sin plazo definido (por confirmar con el dueño) | Nada: el auditor revisaba la bandeja a mano |
| N-02 | Legalización RECHAZADA al confirmar el dictamen (HU-16 CA-16.2) | Auditores e Información (`nut_SRV_CorreoAuditores`, `nut_SRV_CorreoInformacion`) | Correo | Informar y accionar | Información avisa al auxiliar de distribución para que reenvíe | Mismo día | Nada: no existía aviso |
| N-03 | Envío rechazado por validación (HU-17 CA-17.2) | Auditores (`nut_SRV_CorreoAuditores`); propuesta: también Información (pregunta P10) | Correo | Accionar | Avisar al auxiliar para que corrija y reenvíe | Mismo día | El portal de Google bloqueaba en el navegador y no dejaba rastro |
| N-04 | Una misma cédula supera `nut_SRV_MaxEnviosDiaCedula` envíos en un día (HU-17 CA-17.6) | Auditores | Correo | Alertar (no bloquea) | Revisar si hay suplantación | Mismo día | Nada |
| N-05 | Cada `nut_SRV_DiasDepuracionFormulario` días (HU-01 RG-01.4, D-14) | Dueños del formulario (`nut_SRV_CorreoDuenosFormulario`) | Correo programado | Recordar | Depurar en Forms las respuestas ya registradas | 30 días | Nada |
| N-06 | El auxiliar envía el formulario (HU-01 CA-01.5) | Auxiliar de distribución | Mensaje de Forms en pantalla | Informar | Esperar el aviso de su coordinador si algo falla | — | Mensaje de éxito del portal |

**Volumen.** Con hasta 25 rutas por día, N-01 puede llegar a 25 correos diarios al grupo de auditores, por encima de las 5 notificaciones por persona recomendadas. Se deja un correo por legalización, como pide HU-16, y se mide en el piloto; si pasa de 5 al día por auditor, se cambia por un resumen cada hora con el mismo contenido. N-02 a N-05 son esporádicos.

**Lo que ningún correo lleva** (CA-16.3): cédulas completas ni valores monetarios. Solo manifiesto, ruta, estado, motivo, tipo de detalle y número de fila. La excepción propuesta es N-04, que lleva la cédula enmascarada (CA-17.6; pregunta P10).

## 2. Plantilla común de correo (One Nutresa)

- HTML de tablas con estilos en línea, ancho máximo de 600 px, fuente Segoe UI, colores de `tokens.json`: encabezado con el logo (texto alternativo «One Nutresa») sobre fondo blanco con franja verde oscuro; botón principal en verde oscuro `#375738` con texto blanco (8,13:1) y texto real, no imagen; avisos con fondo amarillo y texto negro (14,88:1). Legible con las imágenes bloqueadas.
- Remitente con nombre reconocible: «Servicios – Legalización de caja».
- Un solo botón por correo con verbo y vínculo profundo `nut_SRV_UrlApp` más la pantalla y el manifiesto como parámetros, que abre la app en la pantalla correspondiente. `nut_SRV_UrlApp` ya existe en `variables-y-referencias.json`; es una variable de entorno, nunca un enlace escrito.
- Pie fijo: «Recibes este correo porque perteneces al grupo {grupo} de la solución Legalización de caja. Si no te corresponde, escribe a la mesa de ayuda.»
- Fechas y horas en zona horaria de Bogotá (`nut_SRV_ZonaHoraria`), formato `23/11/2026 8:40 a. m.`; sin valores monetarios.
- Si el correo falla, el registro o el dictamen ya guardados **no se revierten**; el error queda en el historial de ejecuciones y en la bitácora con `ERROR_PROCESO` (CA-16.4, CA-17.5).

## 3. Especificación de cada notificación

#### N-01 Legalización pendiente (HU-16)
Canal: correo · Destinatario: grupo de auditores (`nut_SRV_CorreoAuditores`)
Asunto: `Legalización pendiente · manifiesto 420100231` y, si aplica, ` · Fuera de tolerancia` (≤ 70 caracteres)
Primer párrafo: «Llegó una legalización por validar. Revísala en la bandeja de pendientes.»
Datos principales: **Manifiesto** 420100231 · **Ruta** Ruta 03 · **Fecha de operación** 23/11/2026 · **Versión** 1 · **Estado** PENDIENTE · **Marcas** «Fuera de tolerancia» y «Posible duplicado», solo si aplican.
Botón: «Abrir la bandeja»
Aviso adicional si es posible duplicado: «Ya existe otra versión de este manifiesto. Revisa cuál corresponde.»
Errores: si falla el envío, no se revierte el registro; queda en el historial de ejecuciones.

#### N-02 Legalización rechazada (HU-16)
Canal: correo · Destinatario: auditores e Información
Asunto: `Rechazado: legalización del manifiesto 420100301`
Primer párrafo: «La legalización del manifiesto 420100301 fue rechazada. Avisa al auxiliar de distribución para que envíe la corrección.»
Datos principales: **Manifiesto** · **Ruta** · **Versión** · **Estado** RECHAZADO · **Motivo** (el del catálogo de Causales, por ejemplo «Soportes incompletos»). Sin comentario del auditor ni valores.
Botón: «Ver la legalización»
Tras la corrección: el reenvío entra como una versión nueva y dispara N-01.

#### N-03 Envío rechazado por validación (HU-17)
Canal: correo · Destinatario: auditores (propuesta: también Información)
Asunto: `Envío rechazado por validación · manifiesto 420100228` (si el manifiesto no es válido, se escribe tal como llegó)
Primer párrafo: «Un envío del formulario no pasó la revisión automática y no se registró. Avisa al auxiliar para que lo corrija y lo reenvíe.»
Datos principales: **Manifiesto escrito** · **Enviado** 23/11/2026 8:20 a. m. · **Id del envío en Forms** Respuesta 302 · **Errores**, uno por línea, con tipo de detalle y número de fila: «Devoluciones, fila 2: falta el código de cliente.», «Notas crédito, fila 1: falta el número de factura.» Sin cédula ni valores.
Botón: «Ver envíos rechazados»
Tras el reenvío válido: la entrada pasa a «Atendido» con el identificador de la legalización resultante (CA-17.4).

#### N-04 Alerta por envíos repetidos de una cédula (HU-17)
Canal: correo · Destinatario: auditores
Asunto: `Alerta: 4 envíos hoy con la cédula terminada en 0003`
Primer párrafo: «Una misma cédula envió más formularios de los esperados hoy. No se bloqueó ningún envío; revisa si corresponde.»
Datos principales: **Cédula** terminada en 0003 (enmascarada) · **Envíos hoy** 4 · **Límite de alerta** 3 (`nut_SRV_MaxEnviosDiaCedula`) · **Fecha** 23/11/2026.
Botón: «Abrir la consulta»
Motivo de rechazo útil en el dictamen: «Envío no válido o suplantación».

#### N-05 Recordatorio de depuración (HU-01 RG-01.4, D-14)
Canal: correo programado (Recurrence, cada `nut_SRV_DiasDepuracionFormulario` días) · Destinatario: dueños del formulario
Asunto: `Recordatorio: depura las respuestas del formulario de legalización`
Primer párrafo: «Hay respuestas del formulario que ya quedaron registradas y deben borrarse de Forms porque contienen datos personales.»
Datos principales: **Respuestas por depurar** 38 (conteo de las ya registradas, por `IdOrigenEnvio`) · **Última depuración** hace 30 días.
Pasos (3 líneas): 1. Abre el formulario en Microsoft Forms. 2. Confirma que el conteo coincide con el registro. 3. Elige «Eliminar todas las respuestas».
Botón: «Abrir Forms»
Si no se depura, el recordatorio se repite a los 7 días.

#### N-06 Mensaje de Forms al enviar (HU-01)
Canal: mensaje de agradecimiento de Microsoft Forms (sin correo; el respondiente es anónimo)
Texto: «Recibimos tu envío. Un flujo automático lo revisa en los próximos minutos y después un auditor valida tus soportes. **Este mensaje no significa que tu legalización esté aprobada.** Si algo no pasa la revisión automática, tu coordinador o el auxiliar de información te avisarán y podrás volver a enviar el formulario con el mismo manifiesto.»
Notas: Forms no permite insertar datos de la respuesta ni garantiza un recibo, por eso el mensaje no repite el manifiesto. Se deja visible «Enviar otra respuesta» porque un auxiliar con varias rutas reutiliza el mismo enlace.

## 4. Errores: usuario frente a soporte

| Para | Contenido | Canal |
|---|---|---|
| Auxiliar de distribución | Solo lo que ve en Forms (N-06). Si su envío falla en la validación, no se entera por sí mismo: lo avisa el auxiliar de información con apoyo de N-03 | Coordinador o información |
| Auditor o información | Mensajes de la app en lenguaje claro (tabla de textos del mapa) | App |
| Soporte | Flujo, ejecución, acción fallida, mensaje técnico e Id de negocio | Historial de ejecuciones y bitácora `ERROR_PROCESO`. Además, aviso al buzón de soporte de `nut_SRV_CorreoSoporte` |

## 5. Revisión contra la lista de notificaciones (`checklist_ux.py notificaciones`)

| ID | Resultado | Nota |
|---|---|---|
| UX-NOT-01 | Cumple | Asuntos de ≤ 70 caracteres con acción, contexto e identificador |
| UX-NOT-02 | Cumple | Primer párrafo con lo que pasó y lo que se espera |
| UX-NOT-03 | Cumple en diseño | Un botón por correo con `nut_SRV_UrlApp` |
| UX-NOT-04 | No aplica | No hay aprobación por correo |
| UX-NOT-05, UX-NOT-06 | No aplica | No hay tarjetas de Teams |
| UX-NOT-07 | Cumple en diseño | Plantilla One Nutresa, texto alternativo del logo |
| UX-NOT-08 | Parcial | N-05 tiene recordatorio; N-01 no tiene plazo (por confirmar) |
| UX-NOT-09 | Cumple en diseño | Soporte recibe el detalle en `nut_SRV_CorreoSoporte` |
| UX-NOT-10 | Cumple | Destinatarios por variable de entorno |
| UX-NOT-11 | Riesgo | Volumen de N-01 (ver arriba) |
| UX-NOT-12 | Cumple | Hora de Bogotá |
| UX-NOT-13 | Cumple | Sin cédulas completas ni valores; N-04 con cédula enmascarada |
