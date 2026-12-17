# Documento de entendimiento — Liquidador y Legalización de Caja - Cali (SRV)

Versión 0.2 · 2026-11-23 · generado desde `entendimiento.json` (no editar a mano: cambie el JSON y regenere).

Estado: 0 errores · 0 avisos · 6 campos «Por confirmar».

## 1. Negocio

- **Problema:** Inferido de la extracción (validar con el dueño del proceso): al cierre de cada ruta el auxiliar de distribución declara el dinero y los soportes (efectivo por denominación, consignaciones, devoluciones, desasignados, retenciones, faltantes) contra el valor del manifiesto. El registro, la validación física del control de inventarios y el seguimiento viven en una hoja de Google con JSON en una celda y tres web apps de Apps Script sin concurrencia, sin segregación de funciones verificable y con una web app accesible sin inicio de sesión.
- **Objetivo:** Por validar: legalizar cada manifiesto en Microsoft 365 con registro tipado, validación física por un rol distinto, trazabilidad de aprobación, tablero de seguimiento y escalamiento a otras ciudades de la regional, antes del apagado de Google (15/12/2026).

| KPI | Línea base | Meta | Cómo se mide |
|---|---|---|---|
|  | Sin línea base | Sin meta definida (Q-08) | Tablero: % aprobadas a la primera, % rechazo por motivo, tiempo de validación |

**Incluye:** Registro de legalización de caja por manifiesto (rutas contado, mixtas y crédito exclusiva); Validación física y dictamen (autorizar o rechazar) por el auxiliar de control; Consulta por manifiesto e impresión de los formatos contado y crédito con todas las filas; Tablero de seguimiento con SLA de validación; Catálogos de auxiliares, rutas, clientes y tipos de consignación; Versionamiento de legalizaciones rechazadas (nueva versión vinculada, mismo manifiesto); PDF por estado: formato contado (F-0073, Caja) y formato crédito (F-0092, Cartera); ruta mixta con las dos salidas; Migración del histórico con trazabilidad de origen y marca de reconstrucción; Piloto Nutrefríos Cali con la operación como dato (preparado para sumar operaciones); Motivos de rechazo de catálogo en la primera versión; Histórico detallado consultable de al menos 3 meses

**No incluye:** Integración con SAP (evolución posterior; captura manual) — Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §2; Umbrales de semáforo 2/5/15 % y ranking por auxiliar como indicador de desempeño (no aprobados); Libro y formulario «formato legalizacion abonos» y su proceso (no relacionado con la iniciativa); Canal de registro con identidad para externos (Power Pages o cuentas genéricas): versión 2, sujeto a respuesta del CoE

## 2. Stakeholders y actores

| Rol | Cargo | Área | Participa en |
|---|---|---|---|
| dueno_proceso | Dueño del proceso de legalización de caja Cali | Operaciones de distribución Cali (SRV) | entendimiento, C1-HU, C1-PROTO |
| champion | Por confirmar | Servicios | C4-TRASPASO |
| usuario_clave | Auxiliar de control / auditoría de inventarios | Control de inventarios Cali | entendimiento, C1-PROTO, Fase 3 |
| usuario_clave | Analista / jefatura de operaciones | Operaciones Cali | C1-PROTO, Fase 3 |

| Id | Actor | Qué hace | Cantidad | Canal |
|---|---|---|---|---|
| A1 | Auxiliar de distribución | Registra la legalización del manifiesto al cerrar la ruta; consulta e imprime la suya; población mixta de internos y externos (empleados de transportistas), no todos con correo individual (RE §1 y §8) | Hasta 25 rutas por día; ninguno con cuenta corporativa (hasta 6 externos) | Versión 1: formulario temporal sin inicio de sesión corporativo; versión 2: canal con identidad (Power Pages o cuentas, según el CoE) |
| A2 | Auxiliar de control / auditoría | Valida físicamente soportes de devoluciones y mercancía; autoriza o rechaza con comentario | Auxiliares de control de Nutrefríos (pocos; con cuenta corporativa) | App interna con cuenta corporativa |
| A3 | Coordinadores y jefes de Opperar y Nutrefríos | Consultan el tablero (solo visualización, informativo) | Por confirmar (pocos; con cuenta corporativa) | Web app del dashboard |
| A5 | Caja (recepción) | Solo recibe el formato impreso; «Recibido por Caja» es constancia física. Sin acceso a la solución. | No aplica (sin acceso) | Formato impreso |
| A6 | Auxiliar de información | Consulta e imprime la legalización (formatos contado y crédito) para Caja; ve el tablero | Por confirmar (pocos; con cuenta corporativa) | App interna con cuenta corporativa |

## 3. Procesos

### P1 · Legalización de caja en ruta y validación física

Disparador: Cierre de ruta con manifiesto · Frecuencia: ~30 legalizaciones por día hábil (3.782 filas desde 07/2026; por confirmar)

![AS-IS](procesos/asis-p1.svg)

**AS-IS**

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

Dolores: Hoja como base de datos con JSON en una celda; Sin control de concurrencia ni de duplicados; Sin segregación de funciones verificable; Web app accesible sin inicio de sesión; Rechazo sin flujo de corrección definido

**TO-BE preliminar** (se confirma en la Fase 1 · arquitectura)

1. **Auxiliar de distribución** — Cierra la ruta y debe legalizar
2. **Auxiliar de distribución** — Registra la legalización en la app (captura): catálogos desde listas, cálculos en pantalla
3. **App y flujos** — Flujo crea el elemento en la lista de legalizaciones y sus líneas de detalle; control de duplicado por manifiesto; estado Pendiente
4. **Auxiliar de control / auditoría** — ¿Valida los soportes? (rol distinto del que registra)
5. **App y flujos** — Registra dictamen, validador, fecha y comentario; genera el F-0073 imprimible; notifica
6. **App y flujos** — Registra rechazo y devuelve al auxiliar para corrección (por definir)
7. **Analista / jefatura de operaciones** — Consulta el tablero de análisis (Power BI o vista de lista) separado de la captura

Excepciones: Filas incompletas bloquean el envío; Ruta crédito exclusiva: arqueo en cero; Ruta mixta: créditos mixtos y devoluciones de crédito informativas; Control de recaudos en efectivo de cliente mayores o iguales a 10 millones de COP

### P2 · Seguimiento analítico y SLA de validación

Disparador: Consulta del analista o la jefatura · Frecuencia: Por confirmar

![AS-IS](procesos/asis-p2.svg)

**AS-IS**

1. **Analista / jefatura de operaciones** — Necesita seguimiento de legalizaciones, diferencias y productividad de la validación
2. **Analista / jefatura de operaciones** — Abre el dashboard y filtra por período, ruta, auxiliar, tipo de ruta y estado · _fuente: resumen-codigo.md › Proyecto 3 filtros_
3. **Hoja + Apps Script (web apps)** — obtenerDatosDashboard lee toda Historial_Legalizaciones y el mapa de clientes y calcula KPI y 10 gráficos en el cliente · _fuente: resumen-codigo.md › obtenerDatosDashboard_ · ⚠ dolor: Rendimiento decrece con el volumen (~3.800 filas en 4 meses)
4. **Analista / jefatura de operaciones** — Identifica rechazos, faltantes, desasignados y SLA por validador · _fuente: resumen-codigo.md › KPI_

Dolores: Lectura completa de la hoja en cada consulta

**TO-BE preliminar** (se confirma en la Fase 1 · arquitectura)

1. **Analista / jefatura de operaciones** — Necesita seguimiento
2. **Power BI o vista de lista** — Tablero sobre las listas con filtros y SLA calculado
3. **Analista / jefatura de operaciones** — Decide sobre rechazos y productividad

## 4. Reglas de negocio

| Id | Regla | Fuente | Proceso |
|---|---|---|---|
| RN-01 | Efectivo = suma de cantidad por denominación de billetes (100k a 1k) y monedas (1.000 a 50) | resumen-codigo.md › Reglas de cálculo | P1 |
| RN-02 | Total legalizado contado = efectivo + devoluciones + consignaciones + desasignados contado + notas crédito + retenciones + faltantes SK + intercompañía / salidas varias − sobrantes de dinero | resumen-codigo.md › Reglas de cálculo · Definición Funcional y Técnica v1.4 (1-Entendimiento) §6 | P1 |
| RN-03 | Total legalizado crédito = CREDITO_SOPORTADO + DEVOLUCION_CREDITO_BUENA + DESASIGNADO_CREDITO; DEVOLUCION_CREDITO_MALA y FALTANTE_CREDITO son informativos. Ruta CONTADO con TieneCreditoMixto = SI usa los mismos cinco componentes y calcula ambos balances | resumen-codigo.md › Reglas de cálculo · Definición Funcional y Técnica v1.4 (1-Entendimiento) §3 y §5 | P1 |
| RN-04 | Diferencia = total − valor del manifiesto, por balance: 0 CUADRADO, > 0 SOBRA, < 0 FALTA; registro permitido entre −$1.000 y $1.000 inclusive y bloqueado fuera, para contado y para crédito; en mixta ambos por separado | resumen-codigo.md › obtenerTodosManifiestos · Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §3 y §5 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §6; Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-BAL | P1 |
| RN-05 | Al registrar: fecha, manifiesto (entero de 9 dígitos), auxiliar desde maestro con cédula entera correspondiente y ruta autorizada; valor manifiesto contado > 0 en CONTADO; valor manifiesto crédito ≥ 0 en CREDITO o mixta; cada fila de detalle con sus campos obligatorios; si falla una validación no se crea registro, Id ni estado | resumen-codigo.md › Validaciones al guardar · Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-GEN, VAL-REG-004 | P1 |
| RN-06 | Todo registro nace PENDIENTE; el auxiliar de control lo pasa a APROBADO o RECHAZADO; la decisión es irreversible | resumen-codigo.md › guardarLegalizacion / registrarAprobacionInventario · Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §2 | P1 |
| RN-07 | Control normativo: si hay recaudos en efectivo de clientes mayores o iguales a 10 millones de COP se registra SI con cliente, código y monto (no aplica en ruta crédito) | resumen-codigo.md › Reglas de cálculo; cliente.html línea 990 | P1 |
| RN-08 | NO MIGRAR: los máximos de filas del F-0073 (16/6/4) eran límites de celdas; en destino todas las filas, sin omisiones | resumen-codigo.md › poblarPlantillaImpresion · Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §6 | P1 |
| RN-09 | Un solo identificador central LegalizacionId (se elimina IdRegistro «REG-»); la consulta es por manifiesto de 9 dígitos | resumen-codigo.md › buscarLegalizacionPorManifiesto / guardarLegalizacion · Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §5 y §6 · Modelo Físico y Matriz v1.2 (1-Entendimiento) §6; Definición Funcional y Técnica v1.4 (1-Entendimiento) RN-011 | P1 |
| RN-10 | SLA de validación medido en minutos, con corte mañana y tarde, por validador | resumen-codigo.md › Proyecto 3 indicadores | P2 |
| RN-11 | Versionamiento en la primera versión: una corrección tras un rechazo crea un nuevo registro vinculado (Versión, RegistroOrigen, RegistroAnterior, vigente) con el mismo manifiesto; nunca reemplaza el anterior | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §2 y §7 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §10 · Respuesta de la persona (dueño del proceso / responsable funcional), 2026-11-23 | P1 |
| RN-12 | Inmutabilidad y concurrencia: aprobado o rechazado no se edita; se impide doble dictamen o dictamen sobre una versión desactualizada | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §7 | P1 |
| RN-13 | Rechazo con motivo de catálogo y comentario obligatorios; aprobación con comentario opcional (motivos en la primera versión) | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §5 y §7 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §7 y §10 · Respuesta de la persona (dueño del proceso / responsable funcional), 2026-11-23 | P1 |
| RN-14 | El manifiesto tiene exactamente 9 dígitos; no es único (hay versiones) | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §5 | P1 |
| RN-15 | Control $10M (solo con componente contado): respuesta SI/NO obligatoria; si SI, al menos un detalle con código, nombre de cliente y monto ≥ $10.000.000; no afecta el balance; informativo para Caja; basta con que quede registrado en la legalización (solicitud de Cartera Nutrefríos) | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §4 y §5 · Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-10M-001 a 007 | P1 |
| RN-16 | Intercompañía / salida varia (DOCUMENTO_CONTADO_ESPECIAL): cliente, factura y valor > 0; suma al balance contado | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §4 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §4 | P1 |
| RN-17 | Notas crédito con número de factura o documento obligatorio por fila | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §5 | P1 |
| RN-18 | Sobrante de mercancía: referencia obligatoria, cantidad entera y observación opcional; sin cliente; no modifica balances | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §5 · Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-SME | P1 |
| RN-19 | Componentes crédito: CodigoCliente, NumeroFacturaReferencia y Valor ≥ 0 obligatorios por fila; tipo del catálogo de cinco valores | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §7 · Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-CRE | P1 |
| RN-20 | Borrador local: exige manifiesto válido de 9 dígitos para guardarse; el resto puede estar incompleto; abrir, actualizar y eliminar afectan solo la copia local; no genera Id ni estado. Mecanismo Microsoft pendiente técnico | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §2 y §7 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §2 y §10; Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-BOR | P1 |
| RN-21 | Auditoría completa: usuario, fecha y hora, acción, estado anterior y nuevo, versión, origen y cambios relevantes | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §7 | P1 |
| RN-22 | Impresión: formato contado si hay componente contado, formato crédito si hay componente crédito, ambos en ruta mixta; todas las filas; intercompañía conserva la factura. PDF por estado con marca: según el Resumen ejecutivo | Resumen ejecutivo AS-IS/TO-BE (1-Entendimiento/documentos-previos) §2 y §7 · Definición Funcional y Técnica v1.4 (1-Entendimiento) §8; Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-QRY | P1 |
| RN-23 | Valores de detalle contado > 0 y crédito ≥ 0; cantidades de efectivo enteras ≥ 0 sobre denominaciones del catálogo (billetes 100.000 a 1.000; monedas 1.000 a 50); valor total calculado, no editable | Definición Funcional y Técnica v1.4 (1-Entendimiento) §4 y RN-005; Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-EFE | P1 |
| RN-24 | Campos obligatorios por fila de detalle contado: devolución (cliente, estado BUENO/MAL, valor), consignación (cliente, tipo del maestro, valor), retención (cliente, valor), nota crédito (cliente, factura, valor), desasignado (cliente, valor), faltante SK (cliente, número SK, valor), sobrante de dinero (cliente, factura, valor) | Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-DEV a VAL-SDI | P1 |
| RN-25 | En PENDIENTE, auditor, fecha de validación y comentario quedan vacíos; al dictaminar se registran auditor y fecha; el auditor ve todos los componentes | Catálogo de Validaciones v1.2 (1-Entendimiento) VAL-REG-005, VAL-AUD-003 y 005 | P1 |
| RN-26 | ObservacionesLegalizacion del auxiliar es opcional e independiente del comentario del auditor | Definición Funcional y Técnica v1.4 (1-Entendimiento) §1 | P1 |
| RN-27 | El listado de auxiliares es el personal activo, de alta rotación: debe poder editarse fácilmente sin intervención técnica; solo auxiliares activos pueden registrar | Respuesta de la persona (dueño del proceso / responsable funcional), 2026-11-23 | P1 |

## 5. Origen en Google

| Id | Tipo | Archivo | Detalle | Equivalente preliminar |
|---|---|---|---|---|
| OG-01 | Apps Script | Proyecto 1 · Portal «Legalización 2.0» (Código.gs 546 líneas + index.html) | 13 funciones de servidor, activadores simples onOpen y onEdit, web app, SPA con Tailwind; sirve a auxiliares de distribución. Cliente en cliente.html (2.747 líneas) | App de lienzo (captura) + flujos de Power Automate (preliminar; lo decide Fase 1 · arquitectura) |
| OG-02 | Apps Script | Proyecto 2 · Módulo de Validación (Código.gs 423 líneas + IndexInventarios.html 1.351 líneas) | Bandeja de validación física y dictamen; ID de hoja literal en el código | Pantalla de la app de lienzo con rol de control + flujo de dictamen (preliminar) |
| OG-03 | Apps Script | Proyecto 3 · Dashboard de analítica (Código.gs 156 líneas + index.html 1.616 líneas) | KPI, rankings, SLA y 10 gráficos con Chart.js; lectura completa de la hoja | Power BI (ruta analítica) o vista de lista (preliminar) |
| OG-04 | Hoja de cálculo | Legalización Cali › Historial_Legalizaciones | 3.782 filas × 22 columnas + JSON Detalle | Lista de SharePoint de legalizaciones + lista de líneas de detalle (preliminar) |
| OG-05 | Hoja de cálculo | Legalización Cali › Configuracion | Catálogos: auxiliares, rutas, tipos de consignación, clientes (~1.300 filas) | Listas de catálogo reutilizando las del sitio regional sur donde existan (preliminar) |
| OG-06 | Plantilla | Legalización Cali › Plantilla (F-0073 v3, 23/05/2023) | Formato imprimible de legalización en ruta | Documento generado (HTML estándar) o impresión de la app (preliminar) |

## 6. Integraciones

_Sin registros._

## 7. Datos y volumetría

| Entidad | Origen | Filas | Sensibilidad | Migración |
|---|---|---|---|---|
| Historial_Legalizaciones | Legalización Cali › Historial_Legalizaciones | 3782 | Confidencial (financiera; incluye datos personales de auxiliares y validadores) | Por confirmar (histórico desde 07/2026) |
| Configuracion (auxiliares, rutas, tipos de consignación, clientes) | Legalización Cali › Configuracion | 1311 | Personal (cédula y nombre de auxiliares) e interna (rutas, clientes) | Sí, como catálogos (sin cédulas reales en DEV) |
| Plantilla F-0073 | Legalización Cali › Plantilla | 1007 | Interna | No (se regenera como documento) |

- usuarios totales: Por confirmar (auxiliares de distribución de Cali, auxiliares de control, analistas)
- concurrentes: Por confirmar (cierre de rutas en la misma franja)
- picos: Por confirmar (probable cierre de ruta al final del día)
- transacciones mes: ~650 legalizaciones al mes (3.782 en 4 meses)
- crecimiento anual: Por confirmar (escalará a otras ciudades de la regional)

## 8. Seguridad

- datos personales: Sí: cédula y nombre de auxiliares, correo de validadores, maestro de personal con empleador (fuente: estructura-hoja.md, estructura-hoja-y-formulario.md)
- datos financieros o confidenciales: Sí: recaudo en efectivo por ruta y cliente, control de recaudos mayores o iguales a 10 millones de COP (posible obligación de prevención de lavado de activos, por confirmar)
- usuarios externos: Sí: quienes registran (auxiliares de distribución) no tienen cuenta corporativa; hasta 6 son de empleador tercero. Auditores, auxiliares de información, coordinadores y jefes sí tienen cuenta corporativa.
- compartido hoy con: Por confirmar (dominio Nutresa; portal accesible sin inicio de sesión)
- requisitos: Segregación: quien registra no dictamina; Acceso por rol (auxiliar, control, analista); Sin cédulas reales en DEV (datos sintéticos); Segregación entre registro, auditoría y Caja; Visibilidad por sede según rol y responsabilidad; Dictamen irreversible con auditoría completa y control de concurrencia; Versión 1: el registro llega por un formulario sin identidad corporativa; la persona se identifica con su cédula, validada contra el listado de personal activo; Funciones internas (bandeja, dictamen, consulta, impresión, tablero) solo con cuenta corporativa y por rol

## 9. Restricciones, supuestos y riesgos

| Tipo | Descripción |
|---|---|
| Fecha | Apagado de Google Workspace el 15/12/2026: el origen debe quedar extraído y la solución en operación antes. |
| Fecha | Go-Live del programa One To Leap: 09/11/2026. |
| Gobierno | Política de Gobierno de Power Platform v6.0: solo conectores de NUT-PP-DLP-NEGOCIO, construcción en DEV, promoción por Azure DevOps. |
| Canal temporal | Decisión de la persona (2026-11-23): sin respuesta del CoE sobre Power Pages o cuentas genéricas y con premura de tiempo, la versión 1 registra las legalizaciones con un formulario temporal. La arquitectura se diseña para la versión 2: el formulario solo captura y entrega a un flujo común con un contrato de datos estable, de modo que cambiar el canal no toque listas, reglas ni app interna. |

| Id | Supuesto | Dueño | Validar antes de |
|---|---|---|---|
| S-01 | Las listas de catálogo del sitio DEV regional sur pueden reutilizarse (rutas, auxiliares, clientes) sin duplicar maestros | Arquitecto de Power Platform | 2026-11-26 |
| S-02 | El volumen (~650 al mes) cabe en listas de SharePoint con índices sin superar el umbral de vista | Arquitecto de Power Platform | 2026-11-26 |
| S-03 | La línea base funcional es la Definición v1.4 + Catálogo v1.2 + Modelo físico v1.2; el Resumen ejecutivo agrega versionamiento, motivos, sede y migración del histórico. Donde difieren manda la respuesta a Q-11; se ratifica en C1-HU | Dueño del proceso | 2026-11-26 |
| S-04 | Con el formulario temporal, las validaciones de balance y tolerancia se aplican en el flujo después del envío: un envío fuera de tolerancia queda PENDIENTE con marca «Fuera de tolerancia» y el auditor lo rechaza con motivo; la corrección entra como nueva versión. Desviación temporal de VAL-BAL-004 y VAL-REG-004, que se cumplen en la versión 2 | Dueño del proceso | 2026-11-27 |

| Id | Riesgo | Impacto | Prob. | Mitigación | Dueño |
|---|---|---|---|---|---|
| R-01 | Web app del portal accesible sin inicio de sesión: exposición de datos financieros y personales hasta el apagado | Alto | Media | Alertar al dueño técnico para restringir el acceso al dominio ahora; en destino acceso por rol | Dueño del proceso |
| R-02 | Segregación de funciones no garantizada (quien registra podría dictaminar y re-dictaminar) | Alto | Media | Rol de control separado, dictamen único con historial en destino | Arquitecto de Power Platform |
| R-04 | Hoja como base de datos con JSON en una celda y lectura completa: degradación con el volumen y con más ciudades | Medio | Alta | Modelar encabezado y líneas en listas, con columna de operación para la regional | Arquitecto de Power Platform |
| R-05 | Identificadores literales de hoja en los proyectos 2 y 3; sin concurrencia ni duplicados | Medio | Alta | Variables de entorno; control de duplicado por manifiesto en el flujo | Arquitecto de Power Platform |
| R-06 | Tiempo: apagado de Google el 15/12/2026 con construcción temporal en entorno personal mientras se habilita DEV | Alto | Media | Priorizar el proceso P1; extraer lo pendiente de Google ya | Dueño del proceso |
| R-07 | Control de 10 millones de COP: obligación normativa sin dueño ni destino del reporte confirmados | Alto | Media | Confirmar con Cumplimiento y reflejarlo como regla auditada | Dueño del proceso |
| R-08 | Usuarios externos sin correo individual: ninguna alternativa de canal resuelve la identidad por sí sola (Power Pages exige correo único por contacto; las apps de lienzo exigen cuenta de trabajo) | Alto | Alta | Versión 1 con formulario temporal (decisión 2026-11-23); versión 2 según respuesta del CoE (Power Pages con aprobación premium y excepción de Dataverse, o cuentas) | Arquitecto de Power Platform |
| R-09 | El modelo físico v1.2 tiene 13 entidades: llevado 1:1 a SharePoint supera el límite de 6 listas (A9) y complica la integridad cabecera-detalle | Medio | Alta | Consolidar en C1-ARQ: cabecera + una lista de líneas con TipoDetalle y AfectaBalance + catálogos reutilizados del sitio regional; justificar en decisiones.md | Arquitecto de Power Platform |
| R-10 | Formulario sin identidad corporativa: cualquiera con el enlace puede enviar y suplantar una cédula; el formulario no tiene filas repetibles, cálculo en vivo ni catálogos dinámicos | Medio | Media | Enlace solo para los auxiliares; validar cédula activa, ruta y manifiesto en el flujo; validación física del auditor; secciones con número máximo de filas por componente basado en el histórico; versión 2 con identidad | Arquitecto de Power Platform |

## 10. Preguntas abiertas

| Id | Bloque | Pregunta | Para | Límite | Bloquea |
|---|---|---|---|---|---|
| Q-12 | datos | ¿Cómo se conserva el histórico de más de 3 meses: se archiva en una lista o biblioteca de histórico con consulta bajo demanda, se exporta a archivo, o se mantiene en la misma lista con vistas filtradas? ¿Y cuántos años debe conservarse? | Dueño del proceso y Arquitecto de Power Platform | 2026-11-27 | False |

## 11. Criterios de éxito y aceptación

- Cómo sabría que funcionó: Cada manifiesto de Nutrefríos Cali queda legalizado en Microsoft 365 sin la hoja de Google, con versiones trazables, dictamen con motivo por un rol distinto, formatos impresos para Caja y tablero informativo; el canal de registro se puede cambiar en la versión 2 sin rehacer listas, reglas ni app interna.
- Acepta: Dueño del proceso
- Legalizaciones de prueba con datos sintéticos en rutas contado, mixta y crédito: balances, etiquetas y bloqueo por tolerancia ±$1.000 correctos
- Validación por un rol distinto: aprobar sin comentario, rechazar con comentario; dictaminadas en solo lectura
- Formatos contado y crédito con todas las filas
- Tablero con SLA de validación
- Trazabilidad de cada validación del Catálogo v1.2 (VAL-*) a un caso de prueba

## 12. Evidencia para la clasificación (si se clasifica, a voluntad)

- usuarios: Hasta 25 rutas por día; registran auxiliares sin cuenta corporativa (hasta 6 externos); internos: auditores, auxiliares de información, coordinadores y jefes
- unidades: 1 (SRV) · piloto Nutrefríos Cali
- externos: Sí: auxiliares sin cuenta corporativa (hasta 6 de empleador tercero)
- sensibilidad: Datos personales (cédula, nombre, correo) y financieros (recaudo, control de 10 millones)
- integraciones: Ninguna observada; SAP como evolución posterior (viabilidad técnica pendiente)
- volumen: 3.782 filas en 4 meses (~650 legalizaciones al mes)
- tablas: 6 listas: 3 propias (Legalizaciones, Líneas, Auxiliares) + 3 reutilizadas del sitio regional (Rutas, Clientes, Causales)
- frecuencia: Diaria
- impacto si falla: Alto: sin legalización no se cierra la ruta ni se valida el dinero
