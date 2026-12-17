# Inventario del origen Google

_Preliminar. Los equivalentes son sugerencias de la tabla maestra de homologacion-google; la decisión es de Fase 1 · arquitectura. Nota: `inventario_origen.py` no analizó los .md de extracción (0 listas); este inventario se hizo a mano desde `1-Entendimiento/extraccion-google/` y el cliente HTML completo del portal. Ver `inventario-automatico.md`._

> **2026-11-20 · Fuera de alcance:** el libro y el formulario «formato legalizacion abonos» (OG-07, OG-08 y las alertas 4 y 8) se agregaron por error y no tienen relación con la iniciativa (decisión de la persona). Se conservan solo como registro de lo extraído.

## Alertas (leer primero)

| # | Alerta | Fuente | Acción |
|---|---|---|---|
| 1 | Web app del portal accesible sin inicio de sesión (se abrió de forma anónima) | resumen-codigo.md alerta 6 | El dueño técnico restringe el acceso al dominio ya; en destino, acceso por rol |
| 2 | Datos personales (cédula, nombre de auxiliares; correo de validadores; maestro de personal con empleador) | estructura-hoja.md; estructura-hoja-y-formulario.md | Datos sintéticos en DEV; sensibilidad personal |
| 3 | Datos financieros: recaudo por ruta y cliente; control de recaudos de 10 millones de COP o más (posible obligación de prevención de lavado de activos, por confirmar) | resumen-codigo.md | Confirmar norma y destino del reporte (Q-07) |
| 4 | Script de regeneración de opciones de abonos no encontrado (posible integración o fuente externa) | estructura-formulario.md | Q-02; si hay llamada externa, Equipo de Integraciones |
| 5 | Dependencia de una cuenta personal (hoja propiedad de la persona acelerador) | estructura-hoja.md | Traspaso a cuenta o sitio corporativo; propietario técnico de la hoja de abonos por confirmar |
| 6 | Identificador literal de la hoja en los proyectos 2 y 3 | resumen-codigo.md alerta 2 | Variable de entorno |
| 7 | Sin concurrencia (LockService) ni control de duplicados; sin segregación de funciones | resumen-codigo.md alertas 3 y 4 | Control en flujo y roles |
| 8 | Volumen: 3.782 filas (por debajo de 5.000) pero las hojas de abonos llegan a 12.507 | estructura-hoja-y-formulario.md | Índices y vistas filtradas |
| 9 | Dependencias externas del cliente: Tailwind y Font Awesome por CDN y logotipo alojado en Google | cliente.html líneas 8, 10, 116 | No aplican en destino (tema One Nutresa) |
| 10 | Secretos en el código: ninguno observado. IMPORTRANGE, UrlFetchApp y correos: ninguno observado en el resumen | resumen-codigo.md | Activadores programados por confirmar (Q-09) |

## Componentes

| ID | Componente | Qué hace | Quién lo usa | Datos que toca | Depende de | Equivalente sugerido (preliminar) |
|---|---|---|---|---|---|---|
| OG-01 | Proyecto 1 · Portal «Legalización 2.0» (Código.gs, index.html) | Registra legalizaciones, calcula totales y diferencia, llena la Plantilla, busca y reimprime; menú de ayuda y onEdit | Auxiliar de distribución | Historial_Legalizaciones, Configuracion, Plantilla | Hoja Legalización Cali; localStorage del navegador | App de lienzo (captura) + flujo que crea el registro y controla duplicados |
| OG-02 | Proyecto 2 · Módulo de Validación (Código.gs, IndexInventarios.html) | Bandeja de pendientes con novedad; dictamen Autorizar o Rechazar; historial auditado | Auxiliar de control / auditoría | Historial_Legalizaciones (columnas R a U) | ID literal de la hoja; correo de sesión | Pantalla con rol de control + flujo de aprobación con historial |
| OG-03 | Proyecto 3 · Dashboard de analítica (Código.gs, index.html) | KPI, rankings, SLA mañana y tarde por validador, 10 gráficos | Analista / jefatura | Historial_Legalizaciones, Configuracion (clientes) | ID literal; lectura completa de la hoja | Power BI (ruta analítica) o vista de lista |
| OG-04 | Hoja Historial_Legalizaciones (3.782 × 22 + JSON Detalle) | Base de legalizaciones | Los tres proyectos | Todo | — | Lista de legalizaciones (encabezado) + lista de líneas de detalle |
| OG-05 | Hoja Configuracion (auxiliares, rutas, tipos de consignación, clientes) | Catálogos | Portal y dashboard | Catálogos | Posible duplicado con base auxiliares | Listas de catálogo; reutilizar las del sitio regional sur |
| OG-06 | Plantilla F-0073 v3 | Formato imprimible poblado por script | Auxiliar de distribución, auxiliar de control | Una legalización | Historial | Documento generado por flujo o impresión de la app |
| OG-07 | Formulario «formato legalización abonos» | Captura de recaudo de abonos (18 preguntas, 4 secciones) | Auxiliar de distribución | Respuestas, relación de abonos | Script no localizado que regenera opciones | Formulario de la app con validación numérica y lista de abonos |
| OG-08 | Hoja «formato legalizacion abonos» (respuestas, aux. distri2, Abonos, base auxiliares, dinamicas) | Respuestas, abonos, maestro de personal, análisis | Responsable de abonos, analista | Abonos, personal | Formulario | Listas de SharePoint; análisis en Power BI |

## Pendiente de extraer

Pestaña Activadores de los tres proyectos; el script de abonos; confirmación de las pestañas Hoja 5 a 7 y respuestas 15 y 16.
