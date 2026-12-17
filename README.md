# Iniciativa SD-2026-0015 — Liquidador y Legalización de Caja - Cali

> **Desde el 30/11/2026 la iniciativa la lleva un nuevo equipo, sin el plugin acelerador-nutresa.** Empieza por [PLAN-EJECUCION.md](PLAN-EJECUCION.md): alcance del producto mínimo del 15/12, ruta crítica, cronograma y comandos. Las decisiones nuevas son D-25 (precarga Celuweb) y D-26 (solo estándar y entorno propio). La lista «CONTENIDO ACTUAL» de abajo es del plugin y ya no se actualiza.

| Campo | Valor |
|---|---|
| Unidad de negocio | Servicios (`SRV`) |
| Entorno de construcción | `NUT-PP-SRV-DEV` (único entorno en el que construye el plugin) |
| Categoría funcional | Automatización |
| Origen en Google Workspace | Apps Script + Google Sheets (URLs por determinar) |
| Dueño del proceso | Jose Ramiro Cardona Perez |
| Acelerador a cargo | por determinar (digital-master) |
| Creada | 2026-11-19 con el plugin Acelerador One To Leap v0.8.1 · paquete de políticas v1.3.3 |

## Objetivo

_Qué problema de negocio resuelve la transformación (se completa en el entendimiento de la Fase 1, con el dueño del proceso)._

## Cómo se trabaja esta carpeta

- `1-Entendimiento/` — insumos de origen (código de Apps Script, hojas, definiciones de AppSheet, consultas de Looker Studio, transcripciones). **Solo lectura**: el plugin no modifica ni borra nada aquí. Los extractos de Google que haga el plugin quedan en `1-Entendimiento/extraccion-google/` sin sobrescribir.
- `2-Arquitectura-y-HUs/` — salidas de entendimiento, historias de usuario (un archivo por HU en `03-requerimientos/hu/`, con su Word), Análisis de Solución, prototipo, evidencias de compuertas y, si se pidió, clasificación.
- `3-Desarrollo/` — fuentes de la solución (no administrada), listas, flujos, app, agente, pruebas, documentación, traspaso y la memoria reanudable (`memoria.json` → `memoria-iniciativa.md`).
- `config/DEV.json` — datos del entorno DEV de la unidad (sin secretos).
- `estado.json` y `bitacora.md` — los mantienen el plugin y sus guardas; no se editan a mano.

Fases (plugin 0.6.0): **1** Entendimiento y diseño inicial · **2** Desarrollo por incrementos · **3** Pruebas y correcciones · **4** Traspaso y documentación. Comandos: `/acelerador-nutresa:estado` muestra la fase, lo que falta, las compuertas y quién aprueba; `memoria.py retomar` dice el siguiente comando exacto.

## CONTENIDO ACTUAL

<!-- CONTENIDO-ACTUAL:INICIO (lo mantiene el plugin; no editar a mano) -->

_Actualizado: 2026-12-15 16:41:32-0500_

**(raíz)**

- `.gitattributes`
- `.gitignore`
- `CLAUDE.md` — Contexto e instrucciones para Claude en esta iniciativa
- `PLAN-EJECUCION.md`
- `README.md` — Resumen de la iniciativa y contenido actual
- `bitacora.md` — Bitácora de acciones (la escriben las guardas)
- `estado.json` — Fase, compuertas y clasificación (lo escribe estado.py)

**.claude**

- `.claude/commands/cerrar-desarrollo.md`
- `.claude/commands/cerrar-incremento.md`
- `.claude/commands/implementar-hu.md`
- `.claude/commands/iniciar-jornada.md`
- `.claude/commands/verificar-gobierno.md`

**1-Entendimiento**

- `1-Entendimiento/Catalogo_Validaciones_Funcionales_Legalizacion_Cali_v1.2.docx`
- `1-Entendimiento/Definicion_Funcional_Tecnica_Legalizacion_Cali_v1.4_consolidada.docx`
- `1-Entendimiento/Modelo_Fisico_y_Matriz_Campo_Regla_Pantalla_Entidad_Legalizacion_Cali_v1.2.docx`
- `1-Entendimiento/documentos-previos/Guia-legalizacion-de-ruta-en-Power-Pages.pdf`
- `1-Entendimiento/documentos-previos/Resumen_Ejecutivo_Solucion_Legalizacion_Cali_ASIS_TOBE.docx`
- `1-Entendimiento/extraccion-google/apps-script/` — carpeta
- `1-Entendimiento/extraccion-google/formato-legalizacion-abonos/` — carpeta
- `1-Entendimiento/extraccion-google/legalizacion-cali/` — carpeta

**2-Arquitectura-y-HUs**

- `2-Arquitectura-y-HUs/01-entendimiento/aporte-documentos-previos.md`
- `2-Arquitectura-y-HUs/01-entendimiento/documento-entendimiento.md`
- `2-Arquitectura-y-HUs/01-entendimiento/entendimiento.json`
- `2-Arquitectura-y-HUs/01-entendimiento/inventario-automatico.json`
- `2-Arquitectura-y-HUs/01-entendimiento/inventario-automatico.md`
- `2-Arquitectura-y-HUs/01-entendimiento/inventario-origen.md` — Inventario de la solución de origen en Google
- `2-Arquitectura-y-HUs/01-entendimiento/inventario-programa-2026-11-25.csv`
- `2-Arquitectura-y-HUs/01-entendimiento/listo.json`
- `2-Arquitectura-y-HUs/01-entendimiento/preguntas-abiertas.md` — Preguntas abiertas para el dueño del proceso
- `2-Arquitectura-y-HUs/01-entendimiento/preguntas-ronda-1.md`
- `2-Arquitectura-y-HUs/01-entendimiento/preguntas-ronda-2.md`
- `2-Arquitectura-y-HUs/01-entendimiento/preguntas-ronda-3.md`
- `2-Arquitectura-y-HUs/01-entendimiento/proceso-as-is.md` — Proceso actual (AS-IS)
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p1.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p1.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p1.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p1.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p2.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p2.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p2.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/asis-p2.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/asis-p3.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/asis-p3.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/asis-p3.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/asis-p3.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/tobe-p3.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/tobe-p3.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/tobe-p3.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/fuera-de-alcance/tobe-p3.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/indice-procesos.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/procesos.json`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p1.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p1.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p1.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p1.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p2.drawio`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p2.md`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p2.png`
- `2-Arquitectura-y-HUs/01-entendimiento/procesos/tobe-p2.svg`
- `2-Arquitectura-y-HUs/01-entendimiento/solapamientos-propuesta-sesion3.md`
- `2-Arquitectura-y-HUs/01-entendimiento/solapamientos.json`
- `2-Arquitectura-y-HUs/01-entendimiento/solapamientos.md`
- `2-Arquitectura-y-HUs/03-requerimientos/backlog-mvp-2026-12-15.md`
- `2-Arquitectura-y-HUs/03-requerimientos/backlog.csv` — Backlog priorizado
- `2-Arquitectura-y-HUs/03-requerimientos/backlog.md`
- `2-Arquitectura-y-HUs/03-requerimientos/criterios.csv`
- `2-Arquitectura-y-HUs/03-requerimientos/historias-usuario.md` — Consolidado generado de las HU (la fuente es hu/HU-xx.md)
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-01.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-01.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-02.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-02.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-03.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-03.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-04.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-04.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-05.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-05.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-06.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-06.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-07.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-07.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-08.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-08.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-09.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-09.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-10.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-10.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-11.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-11.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-12.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-12.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-13.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-13.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-14.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-14.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-15.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-15.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-16.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-16.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-17.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-17.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-18.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-18.md`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-19.docx`
- `2-Arquitectura-y-HUs/03-requerimientos/hu/HU-19.md`
- `2-Arquitectura-y-HUs/03-requerimientos/por-confirmar.md`
- `2-Arquitectura-y-HUs/03-requerimientos/requisitos-gobierno.md` — Requisitos no funcionales de gobierno
- `2-Arquitectura-y-HUs/03-requerimientos/trazabilidad-val.csv`
- `2-Arquitectura-y-HUs/03-requerimientos/trazabilidad.csv`
- `2-Arquitectura-y-HUs/04-analisis-solucion/analisis-solucion.md` — Análisis de Solución (C1-ARQ, vinculante)
- `2-Arquitectura-y-HUs/04-analisis-solucion/consulta-catalogo.md` — Resultado de la consulta al catálogo de componentes
- `2-Arquitectura-y-HUs/04-analisis-solucion/data-model.borrador.json`
- `2-Arquitectura-y-HUs/04-analisis-solucion/data-model.json` — Modelo de datos (fuente única de las listas)
- `2-Arquitectura-y-HUs/04-analisis-solucion/decisiones.md` — Registro de decisiones de arquitectura
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/componentes.drawio`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/componentes.json`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/componentes.png`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/componentes.svg`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/contexto.drawio`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/contexto.json`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/contexto.png`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/contexto.svg`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/modelo-datos.drawio`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/modelo-datos.mmd`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/modelo-datos.png`
- `2-Arquitectura-y-HUs/04-analisis-solucion/diagramas/modelo-datos.svg`
- `2-Arquitectura-y-HUs/04-analisis-solucion/homologacion.md` — Homologación Google → Microsoft 365
- `2-Arquitectura-y-HUs/04-analisis-solucion/requisitos-no-funcionales.md`
- `2-Arquitectura-y-HUs/04-analisis-solucion/variables-y-referencias.json` — Variables de entorno y referencias de conexión
- `2-Arquitectura-y-HUs/05-ux/cambios.md`
- `2-Arquitectura-y-HUs/05-ux/glosario.md`
- `2-Arquitectura-y-HUs/05-ux/informe-accesibilidad.md` — Informe de contraste y accesibilidad
- `2-Arquitectura-y-HUs/05-ux/mapa-pantallas.md` — Mapa de pantallas y navegación
- `2-Arquitectura-y-HUs/05-ux/notificaciones.md`
- `2-Arquitectura-y-HUs/05-ux/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/prototipo/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/01-forms-aviso.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/02-forms-datos.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/03-forms-fila-telefono.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/04-forms-mensaje-y-flujo.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/05-bandeja.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/06-detalle-dictamen.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/07-consulta-versiones.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/08-vista-previa-f0073.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/09-tablero.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/10-auxiliares-modal.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/11-rechazados.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/12-detalle-telefono.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/capturas/13-sin-acceso.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v1/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/01-forms-aviso.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/02-forms-datos.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/03-forms-fila-telefono.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/04-forms-mensaje-y-flujo.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/05-bandeja.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/06-detalle-dictamen.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/07-consulta-versiones.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/08-vista-previa-f0073.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/09-tablero.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/10-auxiliares-modal.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/11-rechazados.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/12-detalle-telefono.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/capturas/13-sin-acceso.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v2/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/01-captura-datos.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/02-captura-detalle.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/03-captura-error.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/04-captura-envio.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/05-sin-grupo.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/06-pendientes.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/07-detalle.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/08-historial.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/09-f0073.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/10-f0092.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/capturas/11-f0073-aprobado.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v3/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/01-captura-datos.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/02-captura-detalle.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/03-captura-creditos.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/04-captura-error.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/05-captura-envio.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/06-sin-grupo.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/07-pendientes.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/08-detalle.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/09-historial-detalle.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/10-f0073.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/11-f0092.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/capturas/12-f0073-aprobado.png`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v4/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/capturas/01-captura-ciudad-bogota.jpg`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/capturas/02-captura-comprobante.jpg`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/capturas/03-detalle-comprobante-bloqueo.jpg`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/capturas/04-pendientes-nacional.jpg`
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/index.html` — Prototipo navegable One Nutresa
- `2-Arquitectura-y-HUs/05-ux/prototipo/v5/pantallas.json`
- `2-Arquitectura-y-HUs/05-ux/rubrica-ux.md`
- `2-Arquitectura-y-HUs/05-ux/tema/app-formulas.fx`
- `2-Arquitectura-y-HUs/05-ux/tema/tema-fluent-rampa.json`
- `2-Arquitectura-y-HUs/05-ux/tema/tema-one-nutresa.json`
- `2-Arquitectura-y-HUs/05-ux/tema/variables.css`
- `2-Arquitectura-y-HUs/compuertas/dictamen-C1-HU.md`
- `2-Arquitectura-y-HUs/compuertas/dictamen-C1-PROTO.md`
- `2-Arquitectura-y-HUs/compuertas/dictamen-arquitectura.md`

**3-Desarrollo**

- `3-Desarrollo/GUIA-PASO-A-PASO.md`
- `3-Desarrollo/app-validacion/DISENO-APP-VALIDACION.md`
- `3-Desarrollo/app-validacion/Src/` — carpeta
- `3-Desarrollo/app-validacion/formulas-validacion.txt`
- `3-Desarrollo/app/DISENO-APP-CAPTURA.md`
- `3-Desarrollo/app/Src/` — carpeta
- `3-Desarrollo/app/formulas-captura.txt`
- `3-Desarrollo/contrato/casos-hu13-a.json`
- `3-Desarrollo/contrato/casos-hu13-b.json`
- `3-Desarrollo/contrato/casos-hu17.json`
- `3-Desarrollo/contrato/casos-prueba-flujo.json`
- `3-Desarrollo/contrato/contrato-legalizacion-v1.3.schema.json`
- `3-Desarrollo/contrato/ejemplo-contado-mixto.json`
- `3-Desarrollo/contrato/generar_casos.py`
- `3-Desarrollo/evidence/HU-01-18/` — carpeta
- `3-Desarrollo/evidence/HU-02-05/` — carpeta
- `3-Desarrollo/evidence/HU-02/` — carpeta
- `3-Desarrollo/evidence/HU-03/` — carpeta
- `3-Desarrollo/evidence/HU-04/` — carpeta
- `3-Desarrollo/evidence/HU-05/` — carpeta
- `3-Desarrollo/evidence/HU-06/` — carpeta
- `3-Desarrollo/evidence/HU-07/` — carpeta
- `3-Desarrollo/evidence/HU-08/` — carpeta
- `3-Desarrollo/evidence/HU-13/` — carpeta
- `3-Desarrollo/evidence/HU-15/` — carpeta
- `3-Desarrollo/evidence/HU-17/` — carpeta
- `3-Desarrollo/evidence/entorno/` — carpeta
- `3-Desarrollo/evidence/lint-flujos-2026-12-14.json`
- `3-Desarrollo/evidence/qa-cierre-ligero-inc2-2026-12-14.json`
- `3-Desarrollo/evidence/regresion-inc2-2026-12-14.json`
- `3-Desarrollo/evidence/revision-gobierno-inc2-2026-12-14.json`
- `3-Desarrollo/evidence/secretos-2026-11-20.json`
- `3-Desarrollo/evidence/secretos-2026-11-23-c1arq.json`
- `3-Desarrollo/evidence/secretos-2026-11-23.json`
- `3-Desarrollo/evidence/secretos-2026-11-24-sesion2.json`
- `3-Desarrollo/evidence/secretos-2026-11-25-sesion2-v4.json`
- `3-Desarrollo/evidence/secretos-2026-11-25-sesion3.json`
- `3-Desarrollo/evidence/secretos-2026-12-14.json`
- `3-Desarrollo/evidence/secretos-2026-12-15-hija11.json`
- `3-Desarrollo/evidence/secretos-2026-12-15-hija12.json`
- `3-Desarrollo/evidence/secretos-2026-12-15.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-20.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-23-arq-ux.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-23-c1arq.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-23.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-24-sesion2.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-24.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-25-sesion2-v4.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-11-25-sesion3.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-14.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-15-hija11.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-15-hija12.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-15-hija13.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-15-hija14.json`
- `3-Desarrollo/evidence/validacion-politicas-2026-12-15.json`
- `3-Desarrollo/evidence/validacion-politicas-arq-2026-11-23.json`
- `3-Desarrollo/evidence/validacion-politicas-req-2026-11-23.json`
- `3-Desarrollo/evidence/verificacion-publicacion-20261210.json`
- `3-Desarrollo/evidence/verificacion-publicacion-20261214.json`
- `3-Desarrollo/evidence/verificacion-publicacion-20261214b.json`
- `3-Desarrollo/flujos/FlowServicios-AprovisionarListas.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-ConfiguracionCaptura.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-ConfiguracionValidacion.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-DictaminarLegalizacion.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-PruebaContratoLegalizacion.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-RecepcionCapturaLegalizacion.definicion.json`
- `3-Desarrollo/flujos/FlowServicios-RegistrarLegalizacion.definicion.json`
- `3-Desarrollo/flujos/guia-flujos-captura-y-registro.md`
- `3-Desarrollo/herramientas-personales/filtro-correos/` — carpeta
- `3-Desarrollo/incrementos/Incremento_2.md`
- `3-Desarrollo/integracion-celuweb/README.md` — Resumen de la iniciativa y contenido actual
- `3-Desarrollo/lecciones-iniciativa.md`
- `3-Desarrollo/memoria-iniciativa.md` — Vista de la memoria generada desde memoria.json, con notas manuales
- `3-Desarrollo/memoria.json` — Memoria reanudable de la construcción (la escribe memoria.py)
- `3-Desarrollo/nota-colaboradores.md`
- `3-Desarrollo/pruebas/casos-prueba.csv` — Casos de prueba derivados de las HU
- `3-Desarrollo/pruebas/ciclo-qa.json`
- `3-Desarrollo/pruebas/contrato-prueba-adaptador.txt`
- `3-Desarrollo/pruebas/exportar_versiones.ps1`
- `3-Desarrollo/pruebas/revisiones/` — carpeta
- `3-Desarrollo/pruebas/verificar_hu06.py`
- `3-Desarrollo/reglas/reglas_legalizacion.py`
- `3-Desarrollo/reglas/test_reglas_legalizacion.py`
- `3-Desarrollo/relevo-2026-12-10.md`
- `3-Desarrollo/relevo-2026-12-15.md`
- `3-Desarrollo/retoma.md`
- `3-Desarrollo/sharepoint/aprovisionar-listas.ps1`
- `3-Desarrollo/sharepoint/cargar-datos-sinteticos.ps1`
- `3-Desarrollo/sharepoint/datos-sinteticos/` — carpeta
- `3-Desarrollo/sharepoint/formatos/` — carpeta
- `3-Desarrollo/sharepoint/generar_permisos_vehiculos.py`
- `3-Desarrollo/sharepoint/generar_solicitudes.py`
- `3-Desarrollo/sharepoint/listas-existentes-sitio-dev.md`
- `3-Desarrollo/sharepoint/listas.generado.json`
- `3-Desarrollo/sharepoint/permisos-auditores.ps1`
- `3-Desarrollo/sharepoint/solicitudes-aprovisionamiento.json`
- `3-Desarrollo/sharepoint/solicitudes-datos-sinteticos.json`
- `3-Desarrollo/solucion/construir_solucion.py`
- `3-Desarrollo/solucion/empaquetado/` — carpeta
- `3-Desarrollo/solucion/flujo_dictamen.py`
- `3-Desarrollo/solucion/flujo_recepcion.py`
- `3-Desarrollo/solucion/flujo_registrar.py`
- `3-Desarrollo/traspaso-sesion-2-captura-app-lienzo.md`
- `3-Desarrollo/traspaso-sesion-3-alcance-nacional.md`

**config**

- `config/DEV.json` — Entornos de la iniciativa: personal de construcción y NUT-PP-<COD>-DEV del paso final (sin secretos)

<!-- CONTENIDO-ACTUAL:FIN -->
