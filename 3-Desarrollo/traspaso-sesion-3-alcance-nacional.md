# Sesión 3 · Alcance nacional y comprobantes — traspaso (2026-11-25)

Origen: reunión de validación del 25/11/2026 «Formato de Legalización - NutreFrios» (Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali) y decisiones del dueño del proceso.

## Qué cambió
- **Decisiones:** D-22 (alcance nacional: `Ciudad` en registros y catálogos, carpeta por ciudad con grupos por ciudad, ciudad tomada del grupo de vehículos de la cuenta, habilitación gradual con `nut_SRV_CiudadesHabilitadas`, sin reglas distintas por ciudad), D-23 (solo comprobantes de pago, como adjuntos de la línea, validados por el auxiliar de control), D-24 (producto mínimo antes del 15/12/2026). D-20 actualizada: dominio de las cuentas de vehículo sin definir; identidad y despliegue abiertos (Seguridad o Arquitecto del CoE).
- **HU:** 19 HU, 156 CA. Nuevas HU-18 (adjuntar comprobantes) y HU-19 (validar comprobantes). Ajustadas por ciudad HU-01, 02, 06, 07, 08, 09, 10, 11, 12, 13, 14, 15 y 17. Word regenerado. Requisitos de gobierno v3; RNF-39 y RNF-40.
- **Backlog:** `2-Arquitectura-y-HUs/03-requerimientos/backlog-mvp-2026-12-15.md` (mínimo, después del 15/12, versión posterior y temas que no aplican).
- **Análisis de Solución v3** y **data-model v3** (6 listas; `Ciudad` en Legalizaciones, Líneas y Auxiliares, y en Rutas por acuerdo; `ComprobanteAdjunto`, `EstadoComprobante`, `ObservacionComprobante`; acción `VALIDACION_COMPROBANTE`). Variables: + `nut_SRV_CiudadesHabilitadas`, `nut_SRV_GruposPorCiudad`, `nut_SRV_MaxComprobantes`, `nut_SRV_MaxTamanoComprobanteMB`; − `nut_SRV_OperacionPiloto`; contrato 1.2. Apps renombradas sin «Cali». Diagrama del modelo regenerado.
- **Prototipo v5:** `2-Arquitectura-y-HUs/05-ux/prototipo/v5/` (4 capturas); `prototipo/index.html` = v5. `cambios.md` y `mapa-pantallas.md` (P21 a P26).
- **Solapamientos:** `2-Arquitectura-y-HUs/01-entendimiento/solapamientos.md` y `solapamientos-propuesta-sesion3.md`, hecho con el inventario del programa (lista «Priorización Soluciones Digitales», solo lectura, 2026-11-25): ninguna iniciativa de legalización de caja de otra ciudad o unidad; se proponen descartado (registro propio, Mi Caja, liquidadores de concursos) y coordinar (SD-2026-0016 e informes de recaudo de cajas), sin registrar. Copia sin datos personales: `inventario-programa-2026-11-25.csv`.
- **Validadores:** políticas 0 críticos, 0 altos (`evidence/validacion-politicas-2026-11-25-sesion3.json`); secretos 0 (`evidence/secretos-2026-11-25-sesion3.json`); HU listas para C1-HU (solo avisos de cantidad de CA); data-model válido.

## Pendientes
1. Volver a presentar **C1-HU, C1-ARQ y C1-PROTO** (v5). Se registran con nombre y fecha de quien aprueba.
2. **Solapamientos:** que la persona confirme las decisiones propuestas y se registren con `solapamientos.py decidir`; registrar la fuente con `estado.py config --inventario 2-Arquitectura-y-HUs/01-entendimiento/inventario-programa-2026-11-25.csv` (no lo hice: cambia la configuración de la iniciativa y lo pidió otra sesión, no la persona).
3. D-20: dominio, costo, migración de cuentas y condiciones de instalación en los teléfonos (Seguridad o Arquitecto del CoE).
4. Acuerdo con el dueño de Rutas (columna `Ciudad` y rutas de las seis ciudades) y grupos de Entra por ciudad (TI).
5. Preguntas P21 a P26 (primera ciudad, comprobante obligatorio, comprobante no válido, manifiesto único nacional, formato único, grupo nacional) más las pendientes de la v4.
6. Trámites: anotar el cambio de alcance en Priorización Soluciones Digitales y en Soluciones Migradas (el nombre no cambia).
7. Fricción del plugin (para `/acelerador-nutresa:mejorar`): `memoria.py` vuelve a copiar las URLs del entorno y del sitio a `memoria.json` y a `memoria-iniciativa.md` cada vez que regenera (hubo que quitarlas dos veces en esta sesión).
