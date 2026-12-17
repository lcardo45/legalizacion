# Informe de contraste (WCAG 2.1 AA)

| Par | Frente | Fondo | Contraste | Mínimo | Resultado |
|---|---|---|---|---|---|
| Texto principal sobre fondo | `#000000` | `#FFFFFF` | 21,0:1 | 4,5:1 | ✅ cumple |
| Texto secundario sobre fondo | `#5B5E60` | `#FFFFFF` | 6,53:1 | 4,5:1 | ✅ cumple |
| Texto principal sobre superficie | `#000000` | `#F3F6EE` | 19,23:1 | 4,5:1 | ✅ cumple |
| Texto secundario sobre superficie | `#5B5E60` | `#F3F6EE` | 5,98:1 | 4,5:1 | ✅ cumple |
| Botón primario | `#FFFFFF` | `#375738` | 8,13:1 | 4,5:1 | ✅ cumple |
| Botón primario (hover) | `#FFFFFF` | `#2C462D` | 10,39:1 | 4,5:1 | ✅ cumple |
| Botón primario (presionado) | `#FFFFFF` | `#223623` | 12,96:1 | 4,5:1 | ✅ cumple |
| Enlace / texto verde sobre fondo | `#375738` | `#FFFFFF` | 8,13:1 | 4,5:1 | ✅ cumple |
| Aviso (texto negro sobre amarillo) | `#000000` | `#F5D940` | 14,88:1 | 4,5:1 | ✅ cumple |
| Texto sobre acento verde claro | `#000000` | `#94BB20` | 9,39:1 | 4,5:1 | ✅ cumple |
| Error sobre fondo | `#B3261E` | `#FFFFFF` | 6,54:1 | 4,5:1 | ✅ cumple |
| Error sobre fondo de error | `#B3261E` | `#FBE9E7` | 5,58:1 | 4,5:1 | ✅ cumple |
| Indicador de foco sobre fondo (no textual) | `#375738` | `#FFFFFF` | 8,13:1 | 3,0:1 | ✅ cumple |
| Borde de control sobre fondo (no textual) | `#C9D1C2` | `#FFFFFF` | 1,57:1 | 1,3:1 | ✅ cumple |
| Éxito sobre fondo de éxito (chip) | `#375738` | `#E9F1D3` | 6,96:1 | 4,5:1 | ✅ cumple |
| Información sobre fondo de información (chip) | `#375738` | `#F3F6EE` | 7,44:1 | 4,5:1 | ✅ cumple |
| Neutro sobre fondo neutro (chip borrador) | `#5B5E60` | `#E6E8E3` | 5,29:1 | 4,5:1 | ✅ cumple |
| Texto principal sobre selección (menú activo) | `#375738` | `#E9F1D3` | 6,96:1 | 4,5:1 | ✅ cumple |
| Texto blanco sobre error (mensaje emergente) | `#FFFFFF` | `#B3261E` | 6,54:1 | 4,5:1 | ✅ cumple |

Paleta base sobre blanco (referencia):

- verde-oscuro `#375738`: 8,13:1 — Color primario: encabezados, botones principales y texto sobre blanco (8,13:1).
- verde-medio `#628A38`: 4,03:1 — Texto grande (≥ 18,66 px negrita / 24 px), íconos y estados. NO apto para texto normal sobre blanco (4,03:1).
- verde-claro `#94BB20`: 2,24:1 — Rellenos y acentos con texto oscuro encima (2,24:1 sobre blanco).
- verde-lima `#D2DE00`: 1,48:1 — Solo acento decorativo; nunca texto ni borde de foco (1,48:1).
- amarillo `#F5D940`: 1,41:1 — Destacados y avisos con texto negro (14,9:1). Nunca texto sobre blanco.
- gris `#5B5E60`: 6,53:1 — Texto secundario (6,53:1).
- negro `#000000`: 21,0:1 — Texto principal.
- blanco `#FFFFFF`: 1,0:1 — Fondos y texto sobre verde oscuro.

## Resultado del contraste

- **19 de 19 pares del tema** cumplen WCAG 2.1 AA (`verificar_contraste.py`). El tema se generó con `generar_tema.py --salida 05-ux/tema` (tokens, `app-formulas.fx` con `nfTemaHex` y `nfTema`, rampa Fluent de 16 tonos y `variables.css`).
- No se usa verde lima ni amarillo como color de texto o de foco; el amarillo solo es relleno con texto negro. El verde medio `#628A38` (4,03:1) no se usa en el prototipo. Los errores usan el rojo funcional y siempre llevan texto.

### Pares adicionales que usa el prototipo (medidos con `--par`)

| Uso | Frente | Fondo | Contraste | Resultado |
|---|---|---|---|---|
| Chip PENDIENTE y aviso de tolerancia | `#000000` | `#F5D940` | 14,88:1 | cumple |
| Chip «Vigente», botón primario | `#FFFFFF` | `#375738` | 8,13:1 | cumple |
| Chip APROBADO | `#375738` | `#E9F1D3` | 6,96:1 | cumple |
| Chip RECHAZADO y mensaje de error en campo | `#B3261E` | `#FBE9E7` | 5,58:1 | cumple |
| Chip neutro («Posible duplicado», «Solo informativo») | `#000000` | `#E6E8E3` | 17,02:1 | cumple |
| Texto de ayuda | `#5B5E60` | `#FFFFFF` / `#F3F6EE` / `#E6E8E3` | 6,53 / 5,98 / 5,29:1 | cumple |
| Error sobre blanco | `#B3261E` | `#FFFFFF` | 6,54:1 | cumple |
| Mensaje emergente de error | `#FFFFFF` | `#B3261E` | 6,54:1 | cumple |
| Botón «Siguiente» de Forms | `#000000` | `#94BB20` | 9,39:1 | cumple |
| Borde de campos de captura (componente de interfaz, 1.4.11) | `#5B5E60` | `#FFFFFF` | 6,53:1 | cumple (mínimo 3:1) |
| Texto de botón deshabilitado | `#6B6E70` | `#E6E8E3` | 4,16:1 | no cumple 4,5:1, pero los controles deshabilitados están exentos de 1.4.3 |
| Verde oscuro sobre verde claro | `#375738` | `#94BB20` | 3,63:1 | **no se usa**: sobre verde claro solo texto negro |

**Regla derivada.** El token `borde` (`#C9D1C2`, 1,57:1) solo sirve para divisores y tarjetas. Los bordes de los campos de captura usan el gris `#5B5E60`. El constructor lo aplica con el color de borde del tema y no con `borde`.

## Revisión de teclado, etiquetas y mensajes del prototipo

Revisión de la estructura del prototipo (elementos nativos, orden del documento, etiquetas, foco programado), autoprueba automática (48 verificaciones de flujo, ramas, validaciones y roles) y capturas a 1.440 px y a 480 px. **No se probó con un lector de pantalla ni con un teclado físico real**: eso queda para DEV con la app y el formulario construidos.

| Aspecto | Resultado |
|---|---|
| Orden de tabulación | Lógico: encabezado, menú, filtros, resultados, acciones. En el detalle, el panel de dictamen va después del contenido que se revisa |
| Foco visible | Anillo de 3 px en verde oscuro `#375738` sobre blanco (8,13:1). Sobre el fondo verde del formulario de Forms el anillo es blanco con contorno negro (corregido en esta ronda) |
| Acciones con teclado | Todo es `button`, `input`, `select` o `textarea` reales: Enter y Espacio. Sin acciones que dependan del puntero |
| Cambio de pantalla | El foco pasa al título de la pantalla; el menú marca la actual con `aria-current` |
| Ventanas de confirmación | Se abren con el foco en el primer control y cierran con Esc. **Pendiente en construcción:** devolver el foco al botón que las abrió y mantenerlo dentro (`SetFocus` en lienzo) |
| Etiquetas | Todo campo tiene etiqueta visible; los obligatorios llevan asterisco y el texto «(obligatorio)» para lectores. Los botones de fila dicen el manifiesto («Revisar manifiesto 420100245»). Los íconos decorativos están ocultos a lectores |
| Estado sin depender del color | PENDIENTE (⏳), APROBADO (✔), RECHAZADO (✖), «Fuera de tolerancia» (⚠ y borde grueso), FALTA y SOBRA (▼ y ▲); las barras del tablero llevan el valor escrito |
| Mensajes de error | Junto al campo, con ícono y texto que dice qué pasó y cómo seguir; los de proceso, en un aviso con `role="alert"`; los de éxito, en `role="status"` |
| Teléfono (390 a 480 px) | Sin desplazamiento horizontal; objetivos táctiles de 44 a 48 px; texto de apoyo de 14 px |
| Reducción de movimiento | El indicador de carga no gira si el sistema lo pide |
| Forms | El teclado y los lectores de pantalla son los nativos de Forms (no verificables en el prototipo); se prueban en DEV con el enlace real |

### Defectos encontrados y corregidos antes de presentar la v1

1. Foco invisible en los botones sobre el fondo verde del formulario.
2. Botones pequeños de 40 px en teléfono (ahora 48 px) y textos de apoyo de 12 y 13 px (ahora 13 y 14 px).
3. Desbordamiento horizontal del detalle en teléfono.
4. Etiqueta repetida en la primera sección del formulario.
5. Bordes de campos de captura con el token de divisor (1,57:1); ahora `#5B5E60`.

### Pendiente para la construcción (Fase 2)

- Comprobador de accesibilidad de Power Apps en 0 errores, con `AccessibleLabel` en `btnRevisarBandeja`, íconos y botones de la galería, y `TabIndex = -1` en lo decorativo.
- Orden de tabulación de la galería de la bandeja y de la lista de filas del detalle.
- Verificar con un lector de pantalla (NVDA) los chips y las barras del tablero.
- Probar el formulario real de Forms con zoom al 200 % y en un teléfono.
