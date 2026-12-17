# Extracción · Hoja y formulario «formato legalizacion abonos»

- Fuente: unidad compartida de Drive; hoja «formato legalizacion abonos» (modificada 2026-11-19) y Formulario de Google del mismo nombre (modificado 2026-11-18).
- Extraído: 2026-11-19 con el conector de Google Sheets (solo lectura); alcance confirmado por la persona en la sesión hija 1.
- **Anonimizado**: sin cédulas, nombres ni números de abono reales; ejemplos sintéticos.
- La estructura del formulario se infiere de las columnas de respuesta (el conector no lee formularios). **Pendiente**: captura del formulario (secciones, validaciones, obligatoriedad).

## Pestañas

| Pestaña | Filas × columnas | Rol aparente |
|---|---|---|
| Respuestas de formulario 16 | 1.001 × 27 | Respuestas de una versión nueva del formulario (casi vacía: «Marca temporal», «Pregunta sin título») |
| Respuestas de formulario 15 | 1.001 × 27 | Versión anterior de respuestas (por confirmar) |
| Plantilla | 1.004 × 27 | Formato imprimible (similar a F-0073, por confirmar) |
| aux. distri2 | 2.148 × 48 | Respuestas históricas del formulario de recaudo de auxiliares |
| Abonos | 1.029 × 11 | Relación de abonos y valor |
| base auxiliares | 916 × 23 | Maestro de personal: cédula, nombres, cargo, operación, empleador |
| dinamicas | 12.507 × 39 | Tablas dinámicas / análisis |

## aux. distri2 (respuestas del formulario) — columnas

Marca temporal · MANIFIESTO · CEDULA · RUTA · VALOR RECAUDO · BILLETES 100.000 · BILLETES 50.000 · BILLETES 20.000 · BILLETES 10.000 · BILLETES 5.000 · BILLETES 2.000 · BILLETES 1.000 · MONEDAS 1.000 · MONEDAS 500 · MONEDAS 200 · MONEDAS 100 · MONEDAS 50 · Observaciones · RELACIÓN DE ABONOS · Columna 19 · RELACIÓN DE ABONOS [Fila 2..n] (cuadrícula)

Ejemplo sintético: 21/06/2025 12:26 · 730000001 · 1000000002 · CAL056 · 10.000 · (1 billete de 10.000) · «RECAUDO ABONO S/N» · A0000000000000000000000001

## Abonos — columnas

RELACIÓN DE ABONOS (código `A<cédula><aaaammddhhmmss…>`, por confirmar) · VALOR (COP).

## base auxiliares — columnas

CEDULA · NOMBRES · CARGO (p. ej., CONDUCTOR DE DISTRIBUCION) · OPERACIÓN (p. ej., AC CALI) · EMPLEADOR (tercero contratista).

## Preguntas abiertas de esta fuente

1. ¿El formulario sigue en uso o fue reemplazado por la hoja «Legalización Cali» (Respuestas 16 casi vacía)?
2. ¿Qué es un «abono» y cómo se relaciona con la legalización del manifiesto?
3. ¿«base auxiliares» y Configuracion (A–B) son el mismo maestro? ¿Cuál es la fuente oficial?
4. ¿Quién usa «dinamicas» y qué indicadores salen de ahí?
