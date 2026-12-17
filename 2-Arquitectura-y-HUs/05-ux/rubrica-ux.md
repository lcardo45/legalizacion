# Rúbrica UX — Prototipo v1 (2026-11-23)

Evaluación del diseñador sobre las capturas de `prototipo/v1/capturas/` (13 vistas: Forms en computador y teléfono, y la app por rol en escritorio y teléfono), la autoprueba del prototipo y la lista de revisión (`checklist_ux.py canvas`, `movil`, `notificaciones`, `sharepoint` y la transversal). Escala 0 a 2 por criterio. **Umbral para presentar a C1-PROTO: 12 de 16 y ningún criterio en 0.**

## Resultado: 14 de 16, sin ceros. Se puede presentar.

| Criterio | Puntos | Evidencia y reserva |
|---|---|---|
| Jerarquía | 2 | Una sola acción primaria por vista: «Aprobar» en el dictamen, «Buscar» en la consulta, «Descargar PDF» en la vista previa, «Guardar cambios» en el alta. «Rechazar» va con contorno rojo, no relleno. En la bandeja cada fila lleva «Revisar» como acción principal de la fila |
| Retroalimentación | 2 | Cada acción dice qué pasó y qué sigue («Legalización 420100231 aprobada. Ya no aparece en la bandeja.»); hay estados de carga, vacío, error y éxito; Forms termina en un mensaje que aclara que enviar no es estar aprobado |
| Prevención de errores | 2 | Casilla obligatoria antes de aprobar; motivo y comentario antes de rechazar; confirmación con resumen en aprobar, rechazar e inactivar; validación del manifiesto de 9 dígitos y del documento; Forms exige las respuestas obligatorias y lo demás lo valida el flujo y deja rastro en «Envíos rechazados por validación». Reserva: en Forms no hay totales en vivo (S-04) |
| Lenguaje del usuario | 2 | Términos del proceso (manifiesto, dictamen, fuera de tolerancia); sin jerga técnica ni nombres de columnas; glosario en `glosario.md`. Reserva: los CA usan «usted» y la interfaz tutea (P5) |
| Consistencia de marca | 2 | Tokens y tema generados (`tema/`), logo One Nutresa sin recolorear, componentes `cmp*`, chips con semántica de color y texto. En Forms solo se puede cambiar el color del tema, no los componentes |
| Accesibilidad | 1 | Contraste AA en todos los pares usados, etiquetas, foco visible y estados con texto (informe adjunto). **Falta** probar con lector de pantalla y teclado físico, el comprobador de Power Apps y devolver el foco al cerrar las ventanas; por eso no llega a 2 |
| Esfuerzo | 1 | Mejor que Google para el auditor (menos pasos y campos), la impresión (un paso menos) y el alta de auxiliares. **Peor para el auxiliar de distribución**: 23 pantallas de Forms frente a una página (límite de Forms, v1 temporal). Detalle en «Cómo mejora frente a Google» del mapa |
| Responsivo | 2 | La app se probó a 1.440 y 480 px sin desplazamiento horizontal, con objetivos de 44 a 48 px y botón fijo «Ir al dictamen»; el formulario se muestra a 390 px |

## Lista de revisión por superficie (estado en el prototipo)

Sobre el prototipo no se registran hallazgos en `revision-ux-<ronda>.json`: los ítems que fallaban se corrigieron antes de presentar (ver `informe-accesibilidad.md` y `cambios.md`). Lo que no se puede comprobar hasta construir queda como «A verificar en la app».

### Transversal

| ID | Estado | Nota |
|---|---|---|
| UX-TRA-01 | Cumple | Tokens One Nutresa; ninguna marca de Google |
| UX-TRA-02 | Cumple | 19 pares del tema y 12 adicionales medidos |
| UX-TRA-03 | Cumple | Todo estado lleva texto o ícono con texto |
| UX-TRA-04 | Cumple | El mensaje de Forms aclara que enviar no es aprobar |
| UX-TRA-05 | Cumple | El flujo principal de HU-01, 07, 08, 09, 10, 11, 12, 15 y 17 se completa; las HU de flujo (02 a 06, 13, 14, 16) se muestran en el panel «lo que pasa después» |
| UX-TRA-06 | Parcial | Tuteo en toda la interfaz; los CA están en «usted» (P5) |
| UX-TRA-07 | Cumple | `glosario.md` |
| UX-TRA-08 | Cumple | Errores con qué pasó y cómo seguir, sin códigos |
| UX-TRA-09 | Cumple | `23/11/2026`, `$ 1.250.000`, `8:40 a. m.` |
| UX-TRA-10 | Cumple | Menú por rol; Caja y distribución ven «Sin acceso» |
| UX-TRA-11 | Cumple | Aprobar, rechazar e inactivar piden confirmación con resumen |
| UX-TRA-12 | Cumple | Sin externos en la app; la excepción es el formulario anónimo de D-02 |
| UX-TRA-13 | Cumple | Datos sintéticos del proceso, sin texto de relleno |
| UX-TRA-14 | Parcial | Ver el criterio «Esfuerzo» |

### Lienzo (`canvas`) y teléfono (`movil`)

| ID | Estado | Nota |
|---|---|---|
| UX-CAN-01 a UX-CAN-04 | A verificar en la app | El mapa nombra el control y el componente de cada elemento; el validador del YAML lo comprueba en Fase 2 |
| UX-CAN-05 | Cumple | Una acción primaria por pantalla |
| UX-CAN-06, UX-CAN-07 | A verificar en la app | Previsto: `AccessibleLabel` con el manifiesto en cada botón de fila e ícono |
| UX-CAN-08 | Cumple en prototipo | Orden de foco igual al visual |
| UX-CAN-09 | Cumple | Cargando, vacío con acción, error con «Reintentar» y éxito (selector «Estado de los datos») |
| UX-CAN-10 | Cumple | Etiqueta por campo, obligatorios marcados, mensaje junto al campo |
| UX-CAN-11 | Cumple | Verbos: Aprobar, Rechazar, Guardar cambios, Inactivar auxiliar, Descargar PDF |
| UX-CAN-12 | Cumple | 44 px en escritorio y 48 px en teléfono para botones de acción |
| UX-CAN-13 | A verificar en la app | Filtros delegables diseñados; cuatro `[VERIFICAR]` en el mapa |
| UX-CAN-14 | No aplica todavía | Se activa al aprobarse una versión en C1-PROTO |
| UX-MOV-01, UX-MOV-02, UX-MOV-04, UX-MOV-05 | Cumple | Sin desplazamiento horizontal, objetivos de 44 px o más, texto de 14 px, teclado numérico en manifiesto y cédula |
| UX-MOV-03 | Cumple | Botón fijo «Ir al dictamen» |
| UX-MOV-06 | Cumple en diseño | Acciones que escriben deshabilitadas sin conexión (`Connection.Connected`) y lo escrito se conserva |
| UX-MOV-07 | No aplica | Sin cámara ni ubicación |
| UX-MOV-08 | Cumple en diseño | Los correos llevan `nut_SRV_UrlApp` con pantalla y manifiesto |
| UX-MOV-09 | Cumple | Indicador de carga en las acciones largas |
| UX-MOV-10 | Cumple | «Volver» conserva los filtros |
| UX-MOV-11 | Cumple | El formulario va por secciones (límite de Forms; sin barra de progreso nativa con ramificación) |

### Notificaciones y SharePoint

- **Notificaciones:** ver la tabla de `notificaciones.md` §5. Queda abierto el volumen de N-01.
- **SharePoint:** UX-SPO-01 cumple: se generó `3-Desarrollo/sharepoint/formatos/estado-chip.json` (PENDIENTE amarillo con texto negro, APROBADO verde, RECHAZADO rojo, siempre con el texto) y `data-model.json` ya lo referencia en la columna `Estado`. UX-SPO-05 cumple con las vistas de `data-model.json` («Bandeja pendientes», «Fuera de tolerancia», «Posibles duplicados», «Envíos rechazados por validación», «Activos»). No hay fechas límite, por lo que no se genera `semaforo-fecha`. UX-SPO-02 a 04 y 06 a 09 no aplican: no hay sitio ni portal en esta iniciativa.

## Comparación de esfuerzo frente a Google

| Tarea | Google (pasos / campos) | Esta solución (pasos / campos) | Veredicto |
|---|---|---|---|
| Auxiliar de distribución registra una legalización (ejemplo de 54 preguntas) | 5 acciones en 1 página / 22 fijos + filas | 23 pantallas / 54 preguntas | Peor (Forms) |
| Auditor aprueba | 6 / 5 | 5 / 1 obligatorio | Mejor |
| Auditor rechaza | 6 / 5 | 6 / 2 obligatorios | Igual en pasos, menos campos |
| Información reimprime un formato | 6 / 1 | 5 / 1 | Mejor |
| Coordinador abre el tablero | 2 / hasta 4 filtros | 2 / 1 | Igual |
| Administrador da de alta un auxiliar | 5 / 4 (en dos archivos) | 4 / 3 obligatorios | Mejor |
| Ver por qué falló un envío | No existía | 2 / 0 | Nuevo |

Las cifras de «Google» se estiman del código (`resumen-codigo.md`, `cliente.html`) y se confirman con los usuarios clave en la presentación.
