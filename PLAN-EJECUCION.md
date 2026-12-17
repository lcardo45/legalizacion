# Plan de ejecución: producto mínimo antes del 15/12/2026

SD-2026-0015 · Liquidador y Legalización de Caja · **Alcance nacional**: Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali, con las mismas reglas (D-22) · Versión 1.1 del plan, 30/11/2026.

La solución es una sola para las seis ciudades. Una ciudad empieza a operar cuando se agrega a `nut_SRV_CiudadesHabilitadas`, sin cambiar la app ni los flujos. Para eso necesita sus cuentas de vehículo, sus grupos, sus auxiliares y sus rutas.

**Regla del plan:** solo herramientas estándar del grupo (D-26): SharePoint, Power Apps, Power Automate, Outlook y OneDrive. Sin premium ni aplicativos externos. Cada día termina con algo **funcionando en DEV**, no con documentos.

## 1. Qué entra y qué no

Hay 10 jornadas hábiles (30/11 al 14/12, sin el festivo del 8/12). El backlog completo del mínimo (39 puntos) no cabe, así que se recorta:

| Entra (15/12) | Se simplifica | Después del 15/12 |
|---|---|---|
| HU-12, HU-13 · listas, catálogos y datos | HU-09: imprimir desde la consulta, **sin** el módulo de vista previa (CA-09.8) | HU-11 · tablero |
| HU-02 a HU-05 · flujo común con reglas y balances | HU-15: permisos por carpeta de ciudad y bitácora en los flujos; sin pantallas de auditoría | HU-14 · migración del histórico |
| HU-01 + HU-18 · app de captura con comprobantes | HU-17: evento y respuesta en la app; el aviso por correo, si da el tiempo | HU-16 · notificaciones |
| D-25 · precarga del manifiesto Celuweb | HU-06: versión nueva tras un rechazo; sin pantalla de historial de versiones | Adjuntos de cupones, notas y documentos de la ruta |
| HU-07, HU-08, HU-19 · bandeja, dictamen y comprobantes | | Ciudades que no tengan cuentas o datos el 14/12 |
| HU-10 · formatos F-0073 y F-0092 | | |
| Las 6 ciudades habilitables desde el día 1 | | |

## 2. Ruta crítica: hay que pedirlo HOY (30/11)

Ninguna de estas cosas la puede resolver el equipo de construcción solo. Si alguna no llega en la fecha, aplica el plan B.

| # | Qué | A quién | Lo necesitamos | Plan B si no llega |
|---|---|---|---|---|
| 0 | **Qué ciudades deben operar el 15/12.** ¿Solo Cali dependía de Google, o las seis? | Dueño del proceso | 01/12 | Se prepara todo para las seis y se habilitan las que estén listas |
| 1 | **Cuentas genéricas temporales (D-27):** una por ciudad (6), con licencia M365 que incluya Power Apps, en el grupo de vehículos, con permisos mínimos. Enviar D-27 por escrito a Seguridad o al Arquitecto del CoE con los riesgos aceptados | TI / Seguridad | 07/12 | Una sola cuenta nacional (la solución ya lo soporta) |
| 1b | Cotización de licencias Frontline (F1/F3) con modo de dispositivo compartido, para salir de la cuenta genérica antes del 31/03/2027 | TI | Enero 2027 | — |
| 2 | **Aprobación conjunta C1-HU, C1-ARQ y C1-PROTO** con este plan, D-25 y D-26 | Dueño del proceso, Arquitecto PP | 02/12 | Construir igual (las compuertas se registran, no frenan) y dejar el riesgo escrito |
| 3 | **Quién opera la conexión con Celuweb** y las 4 preguntas de [integracion-celuweb](3-Desarrollo/integracion-celuweb/README.md) | Dueño del proceso | 02/12 | Valores digitados con aviso (`OrigenManifiesto = MANUAL`) |
| 4 | ~~Entorno Developer propio~~ **listo (02/12):** `PowerPagesDeveloper-113026-155638` (`https://orgc18482b9.crm.dynamics.com/`, tipo Developer, región EE. UU.), ya seleccionado en `pac`. **Falta:** acceso de edición al sitio SharePoint DEV + registro de aplicación de PnP (ClientId) | Tú / CoE | 01/12 | Sin ClientId: crear las listas con un flujo «Enviar una solicitud HTTP a SharePoint» (estándar, con tus permisos) |
| 5 | Acceso y fecha para importar en **NUT-PP-SRV-DEV** (el entorno Developer se suspende el 15/12) | CoE | 11/12 | Pedir al CoE que convierta el Developer en administrado |
| 6 | Grupos por cada una de las 6 ciudades: vehículos, auditores, información y administración (24 grupos) | TI | 07/12 | Grupos de SharePoint del sitio con usuarios de prueba |
| 7 | Datos reales **por ciudad**: auxiliares activos, rutas con su ciudad (acuerdo con el dueño de Rutas, RA-10), tipos de consignación y causales «Legalización» | Dueño del proceso de cada ciudad / dueño de las listas regionales | 10/12 | La ciudad sin datos no se habilita |
| 9 | **Almacenamiento de comprobantes:** fotos de todas las ciudades en el sitio. Estimado de 100 a 200 GB al año sin compresión | TI (cuota del sitio) | 07/12 | La app reduce la resolución de las fotos |
| 8 | Logo vigente para los formatos | Dueño del proceso | 09/12 | El logo del formato actual |

## 3. Cronograma

| Día | Construcción (DEV) | Validación / gestión | Listo cuando… |
|---|---|---|---|
| **Lun 30/11** | Hecho: repositorio, reglas de referencia con 30 pruebas, contrato v1.3, scripts de SharePoint, guía de flujos, D-25 y D-26 | Enviar los 8 pedidos de la sección 2 | Pedidos enviados |
| **Mar 1/12** | Instalar `pac`. Crear la solución «Sol - SRV - Liquidador y Legalización de Caja - Cali» y las variables `nut_SRV_*`. Ejecutar `aprovisionar-listas.ps1` y `cargar-datos-sinteticos.ps1` | Agendar la reunión de compuertas | 4 listas creadas con datos sintéticos; `listas.generado.json` en las variables |
| **Mié 2/12** | Flujo común: datos generales y contado (HU-02, HU-03) + flujo de prueba de contrato | Reunión C1-HU / ARQ / PROTO | Pasan los casos HU-02 y HU-03 contra el flujo |
| **Jue 3/12** | Flujo común: crédito, balances, comprobantes y precarga (HU-04, HU-05, HU-18, D-25) + adaptador | | Pasan todos los casos de `test_reglas_legalizacion.py` contra el flujo |
| **Vie 4/12** | App de captura (HU-01, HU-18): pantallas desde el prototipo v5, borrador y envío | | Envío completo desde el navegador con una cuenta de prueba |
| **Lun 7/12** | App de captura en el teléfono (Power Apps Mobile, cámara, borrador). Versiones (HU-06) y rechazos (HU-17) | Prueba con 1 conductor real (datos sintéticos) | Ciclo captura → registro y rechazo → corrección → v2 |
| *Mar 8/12* | *Festivo* | | |
| **Mié 9/12** | App de validación: pendientes, detalle y dictamen (HU-07, HU-08, HU-19) + flujos Dictaminar y Roles | | Autorizar y rechazar con motivo y comprobantes |
| **Jue 10/12** | **Corte.** Permisos por carpeta de ciudad (HU-15). Consulta e impresión F-0073/F-0092 (HU-09 simplificada, HU-10) | Si la validación no está, se activa D-17 (validación física) | Formatos impresos iguales al aprobado |
| **Vie 11/12** | Regresión completa y correcciones. Exportar la solución sin administrar | Prueba de aceptación con el dueño del proceso | Lista de hallazgos cerrada o aceptada |
| **Lun 14/12** | Importar en NUT-PP-SRV-DEV, configurar las variables del entorno, cargar los datos reales de cada ciudad lista, habilitar esas ciudades y compartir las apps | Capacitación virtual por ciudad (auxiliares de control e información) | Las ciudades listas operan el 15/12 |

**Trabajo en paralelo (si hay dos personas):** la persona A hace los flujos (2/12 al 3/12) mientras la persona B hace la app de captura contra el contrato v1.3 (2/12 al 4/12). Las dos se integran el 4/12.

## 4. Cómo se trabaja cada HU (definición de terminado, versión corta)
1. Leer la HU: [2-Arquitectura-y-HUs/03-requerimientos/hu/](2-Arquitectura-y-HUs/03-requerimientos/hu/).
2. Construir en el entorno Developer, dentro de la solución y con variables `nut_SRV_*` (nada literal).
3. Probar cada criterio de aceptación con datos sintéticos. Para los flujos, los resultados deben coincidir con [reglas_legalizacion.py](3-Desarrollo/reglas/reglas_legalizacion.py).
4. Dejar la evidencia (captura o historial de ejecución) en `3-Desarrollo/evidence/HU-xx/` y marcar la HU en la tabla de la sección 6.
5. Hacer commit al final del día.

## 5. Comandos de arranque
```powershell
# Reglas de referencia (deben pasar siempre)
python -I -m unittest discover -s 3-Desarrollo/reglas -v

# SharePoint: simular, comparar contra el sitio y aplicar
pwsh -File 3-Desarrollo/sharepoint/aprovisionar-listas.ps1 -SitioUrl <sitio> -ClientId <app-id>
pwsh -File 3-Desarrollo/sharepoint/aprovisionar-listas.ps1 -SitioUrl <sitio> -ClientId <app-id> -Conectar
pwsh -File 3-Desarrollo/sharepoint/aprovisionar-listas.ps1 -SitioUrl <sitio> -ClientId <app-id> -Aplicar
pwsh -File 3-Desarrollo/sharepoint/cargar-datos-sinteticos.ps1 -SitioUrl <sitio> -ClientId <app-id> -Aplicar

# Power Platform CLI (falta en esta máquina)
winget install Microsoft.PowerAppsCLI
pac auth create --environment <url-de-tu-entorno-developer>
pac solution export --name <NombreUnico> --path 3-Desarrollo/solucion/<NombreUnico>.zip --managed false
```

## 6. Estado de las HU del mínimo
| HU | Qué | Día | Estado |
|---|---|---|---|
| HU-12, HU-13 | Listas y catálogos | 1/12 | **Hecho 02/12:** 7 listas creadas en el OneDrive (155/155 pasos, D-28); Id en `3-Desarrollo/sharepoint/listas.generado.json`. Falta cargar los datos sintéticos |
| HU-02, HU-03 | Flujo: datos generales y contado | 2/12 | **Hecho 10/12:** 19/19 casos pasan contra el flujo en `sites/opperar_legalizacion` (evidencia en `3-Desarrollo/evidence/HU-02-05/`) |
| HU-04, HU-05, HU-18, D-25 | Flujo: crédito, balances, comprobantes y Celuweb | 3/12 | **Hecho 10/12** (mismos 19 casos). Pendiente: correo a auditores (HU-17) y aviso a soporte |
| HU-01 | App de captura | 4/12 a 7/12 | Pendiente |
| HU-06, HU-17 | Versiones y rechazos | 7/12 | Pendiente |
| HU-07, HU-08, HU-19 | App de validación | 9/12 | Pendiente |
| HU-15 | Permisos por ciudad | 10/12 | Pendiente |
| HU-09, HU-10 | Consulta e impresión | 10/12 | Pendiente |

## 7. Dónde está cada cosa
- Diseño aprobable: [análisis de solución](2-Arquitectura-y-HUs/04-analisis-solucion/analisis-solucion.md) · [decisiones D-01 a D-26](2-Arquitectura-y-HUs/04-analisis-solucion/decisiones.md) · [data-model v4](2-Arquitectura-y-HUs/04-analisis-solucion/data-model.json) · [variables](2-Arquitectura-y-HUs/04-analisis-solucion/variables-y-referencias.json) · [prototipo v5](2-Arquitectura-y-HUs/05-ux/prototipo/index.html).
- Construcción: [reglas](3-Desarrollo/reglas/) · [contrato](3-Desarrollo/contrato/) · [SharePoint](3-Desarrollo/sharepoint/) · [flujos](3-Desarrollo/flujos/) · [Celuweb](3-Desarrollo/integracion-celuweb/).
- Historia de la Fase 1 (plugin acelerador, solo lectura): `estado.json`, `bitacora.md`, `3-Desarrollo/memoria-iniciativa.md`, `3-Desarrollo/traspaso-sesion-*.md`.
