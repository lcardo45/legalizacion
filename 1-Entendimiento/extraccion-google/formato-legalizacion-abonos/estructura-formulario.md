# Extracción · Formulario de Google «formato legalización abonos»

- Fuente: URL pública `viewform` dada por la persona; leído 2026-11-19 en el navegador integrado (solo lectura, sin enviar respuestas), desde la estructura publicada del formulario.
- Creado en el dominio de Grupo Nutresa. Anonimizado: los códigos reales de abono se omiten.

## Secciones y preguntas

| # | Sección / pregunta | Tipo | Obligatoria |
|---|---|---|---|
| 1 | MANIFIESTO | Texto corto | Sí |
| 2 | CEDULA | Texto corto | Sí |
| 3 | RUTA | Texto corto | Sí |
| 4 | VALOR RECAUDO | Texto corto | Sí |
| — | **Sección «DINERO»** | Salto de sección | — |
| 5–11 | BILLETES 100.000 · 50.000 · 20.000 · 10.000 · 5.000 · 2.000 · 1.000 (cantidad) | Texto corto | No |
| 12–16 | MONEDAS 1.000 · 500 · 200 · 100 · 50 (cantidad) | Texto corto | No |
| — | **Sección «RELACIÓN DE ABONOS»**: «marca cada uno de los abonos que recaudaste durante la ruta; los no recogidos no deben marcarse» | Salto de sección | — |
| 17 | RELACIÓN DE ABONOS | Casillas (selección múltiple) | Sí |
| — | **Sección «OBSERVACIONES DE RUTA»**: «Explica por qué no se realizó el recaudo de los abonos» | Salto de sección | — |
| 18 | Observaciones | Párrafo | No |

## Hallazgos

- Las opciones de «RELACIÓN DE ABONOS» son ~160 códigos con patrón `A<código cliente/vendedor><aaaammdd><hhmmss><ms>` (fechas del 24/10 al 17/11/2026). Se actualizan con frecuencia: es muy probable que un Apps Script las regenere desde la pestaña «Abonos» (por confirmar en el código).
- Sin validación numérica en cantidades ni en VALOR RECAUDO (texto libre) → errores de digitación posibles.
- La cédula y la ruta son texto libre (sin lista de valores) → no se valida contra el maestro de auxiliares ni de rutas.
- Las respuestas llegan a la hoja «formato legalizacion abonos» (pestañas de respuestas / «aux. distri2»).
