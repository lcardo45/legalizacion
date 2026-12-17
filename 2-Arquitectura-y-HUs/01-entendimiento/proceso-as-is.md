# Proceso actual (AS-IS)

_Texto fuera de las marcas: lo escribe el analista. Entre las marcas: lo genera entendimiento.py desde entendimiento.json._

## Narrativa del analista

_Fuentes: extracciones en `1-Entendimiento/extraccion-google/`. Anonimizado: roles, sin nombres ni documentos._

**Disparador y entradas.** Al cerrar la ruta, el auxiliar de distribución legaliza el manifiesto: cabecera (fecha, manifiesto, ruta, auxiliar, valor de ruta), arqueo de efectivo por denominación y soportes (devoluciones buen y mal estado, consignaciones por tipo, notas crédito, desasignados, retenciones, faltantes SK, sobrantes). Las rutas pueden ser contado, mixta (contado más créditos) o crédito exclusiva. Frecuencia observada: 3.782 registros en cuatro meses (~650 al mes; ~30 por día hábil, por confirmar).

**Pasos manuales.** Conteo del dinero, reunión de soportes físicos, digitación de códigos de cliente y valores, impresión y firma del F-0073 (por confirmar si sigue vigente). La validación física de devoluciones y mercancía la hace el auxiliar de control.

**Excepciones.** Filas incompletas bloquean el envío; en crédito exclusiva el arqueo va en cero y las devoluciones y faltantes de crédito son informativos; si hay recaudos de cliente de 10 millones de COP o más se registra el control normativo; un rechazo no tiene flujo de corrección documentado.

**Si falla.** No hay control de concurrencia ni de manifiesto duplicado; los borradores quedan solo en el navegador del auxiliar; las web apps 2 y 3 dependen del identificador literal de la hoja.

**Salidas.** Fila en Historial_Legalizaciones con estado PENDIENTE y luego APROBADO o RECHAZADO; formato F-0073 poblado; tablero con KPI, rankings y SLA de validación.

**Puntos de dolor.** Hoja como base de datos con JSON en una celda (lectura completa en cada consulta); sin segregación de funciones verificable (el validador sale del correo de sesión y puede re-dictaminar); web app del portal accesible sin inicio de sesión; maestro de auxiliares duplicado entre dos archivos; formulario de abonos sin validación numérica y con opciones regeneradas por un script no localizado.

**Qué no se sabe aún.** Ver la ronda vigente `preguntas-ronda-3.md` (abonos fuera de alcance desde 2026-11-20; fórmula, tolerancia e intercompañía resueltas por la Definición v1.4).

<!-- generado:entendimiento:inicio -->
## Procesos (generado)

### P1 · Legalización de caja en ruta y validación física

1. **Auxiliar de distribución** — Cierra la ruta y debe legalizar el manifiesto
2. **Auxiliar de distribución** — Cuenta el efectivo por denominación y reúne soportes (consignaciones, devoluciones, desasignados, retenciones, faltantes) · _fuente: resumen-codigo.md › Reglas de cálculo_ · ⚠ dolor: Conteo y digitación manual
3. **Auxiliar de distribución** — Diligencia el portal: cabecera, efectivo, devoluciones, novedades, sobrantes, soportes; puede guardar borrador en el navegador · _fuente: resumen-codigo.md › Proyecto 1 (index.html, localStorage)_ · ⚠ dolor: Borradores solo en el equipo del navegador
4. **Hoja + Apps Script (web apps)** — El portal valida (campos obligatorios, filas incompletas) y calcula total declarado y diferencia · _fuente: resumen-codigo.md › Reglas de cálculo / validaciones al guardar_
5. **Hoja + Apps Script (web apps)** — guardarLegalizacion agrega una fila (22 columnas + JSON) con estado PENDIENTE y llena la Plantilla F-0073 · _fuente: resumen-codigo.md › guardarLegalizacion_ · ⚠ dolor: Sin bloqueo de concurrencia ni control de manifiesto duplicado
6. **Auxiliar de control / auditoría** — Abre la bandeja de validación y revisa físicamente los soportes de los pendientes con novedad · _fuente: resumen-codigo.md › Proyecto 2 getManifiestosConNovedad_
7. **Auxiliar de control / auditoría** — ¿Los soportes cuadran? · _fuente: resumen-codigo.md › registrarAprobacionInventario_ · ⚠ dolor: Nada impide que quien registra también dictamine; se puede re-dictaminar
8. **Hoja + Apps Script (web apps)** — Escribe APROBADO, validador (correo de sesión), fecha y observaciones en la fila · _fuente: resumen-codigo.md › registrarAprobacionInventario_
9. **Hoja + Apps Script (web apps)** — Escribe RECHAZADO con comentario; el flujo de corrección no está definido · _fuente: resumen-codigo.md › registrarAprobacionInventario_ · ⚠ dolor: Por confirmar qué pasa tras un rechazo
10. **Auxiliar de distribución** — Consulta o reimprime el formato F-0073 por manifiesto o ID (portal o celda D8 de la Plantilla) para firma · _fuente: resumen-codigo.md › onEdit / buscarLegalizacionPorManifiesto_ · ⚠ dolor: Impresión desde el navegador o desde la hoja
11. **Analista / jefatura de operaciones** — Revisa el tablero con indicadores, rankings y SLA de validación · _fuente: resumen-codigo.md › Proyecto 3 obtenerDatosDashboard_

Diagrama: [procesos/asis-p1.svg](procesos/asis-p1.svg) · [Mermaid](procesos/asis-p1.md)

### P2 · Seguimiento analítico y SLA de validación

1. **Analista / jefatura de operaciones** — Necesita seguimiento de legalizaciones, diferencias y productividad de la validación
2. **Analista / jefatura de operaciones** — Abre el dashboard y filtra por período, ruta, auxiliar, tipo de ruta y estado · _fuente: resumen-codigo.md › Proyecto 3 filtros_
3. **Hoja + Apps Script (web apps)** — obtenerDatosDashboard lee toda Historial_Legalizaciones y el mapa de clientes y calcula KPI y 10 gráficos en el cliente · _fuente: resumen-codigo.md › obtenerDatosDashboard_ · ⚠ dolor: Rendimiento decrece con el volumen (~3.800 filas en 4 meses)
4. **Analista / jefatura de operaciones** — Identifica rechazos, faltantes, desasignados y SLA por validador · _fuente: resumen-codigo.md › KPI_

Diagrama: [procesos/asis-p2.svg](procesos/asis-p2.svg) · [Mermaid](procesos/asis-p2.md)
<!-- generado:entendimiento:fin -->
