# Análisis de Solución — SD-2026-0015 · Liquidador y Legalización de Caja - Cali

Unidad: Servicios (SRV) · Solución: `Sol - SRV - Liquidador y Legalización de Caja - Cali` · Fecha: 2026-11-25 (versión 3, sesión 3: alcance nacional y comprobantes de pago) · Paquete de políticas v1.5.0
Estado para **C1-ARQ**: *Pendiente de validación de arquitectura* (lo aprueba el Arquitecto de Power Platform; Claude no aprueba). C1-HU sigue pendiente (19 HU, 156 CA). Con el cambio de alcance hay que volver a presentar C1-HU, C1-ARQ y C1-PROTO.

> **Cambio de la sesión 2 (2026-11-24).** Decisiones del dueño del proceso al validar el prototipo v2: (1) la captura pasa de Microsoft Forms a una **app de lienzo**; (2) cada teléfono corporativo de vehículo tiene una **cuenta corporativa propia** y el conductor se elige de la lista de auxiliares; (3) la **app de validación** conserva el módulo actual de Apps Script; (4) los **formatos F-0073 y F-0092** se conservan como el formato aprobado actual. Nuevas D-19, D-20 (riesgo de cuenta compartida, por confirmar con Seguridad o el Arquitecto del CoE) y D-21; D-02, D-14, D-15 y D-16 quedan sustituidas.

> **Cambio de la sesión 3 (2026-11-25), reunión de validación «Formato de Legalización - NutreFrios»** (Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali). Decisiones del dueño del proceso: (1) **alcance nacional** con las mismas reglas en todas las ciudades: la ciudad es dato del registro y de los catálogos y el acceso se separa por grupos de cada ciudad con una carpeta por ciudad (D-22); (2) solo se agrega el **adjunto de comprobantes de pago**, validado por el auxiliar de control (D-23); cupones, notas y documentos de la ruta quedan para una versión posterior; devoluciones certificadas, saldos en cartera y cambios a la validación no aplican; (3) **producto mínimo antes del 15/12/2026** (D-24); (4) el **dominio de las cuentas de vehículo** y las condiciones de despliegue en los teléfonos siguen abiertos (D-20). El nombre de la iniciativa en el tracker no cambia.

Documentos de este análisis: `homologacion.md` · `consulta-catalogo.md` · `data-model.json` · `variables-y-referencias.json` · `decisiones.md` (D-01 a D-24) · `requisitos-no-funcionales.md` (RNF-26 a RNF-40) · `diagramas/` (contexto, componentes, modelo de datos).

## 1. Resumen

El liquidador hoy es una hoja de Google con tres web apps de Apps Script (captura pública, validación y tablero) sin control de concurrencia, sin segregación y con datos expuestos (R-01, R-02, R-04, R-05). La arquitectura propuesta **separa captura, registro, dictamen y análisis**:

- **Captura**: app de lienzo de teléfono con la **cuenta corporativa del vehículo**; el conductor se elige de la lista de auxiliares de la ciudad del vehículo; balance en vivo, filas repetibles, **comprobantes de pago adjuntos** y borrador local; solo entrega un **contrato JSON versionado** (D-19, D-20, D-23).
- **Alcance nacional**: seis ciudades con las mismas reglas; la ciudad la toma el flujo del grupo de vehículos de la cuenta y queda en el registro; carpeta por ciudad con los grupos de esa ciudad (D-22).
- **Flujo común** (flujo hijo): valida las 80 VAL (salvo S-04), calcula balances y tolerancia, versiona, registra la bitácora (con la cuenta del vehículo y el conductor) y avisa.
- **Datos**: 6 listas de SharePoint (3 propias + 3 reutilizadas del sitio regional) con permisos propios por grupo y escritura solo por flujos.
- **Validación**: una segunda app de lienzo que conserva el módulo actual «Validación Física de Soportes» (pendientes, historial auditado, detalle por categoría, Autorizar / Rechazar) y el módulo de impresión con los formatos F-0073 y F-0092 **iguales al formato aprobado actual**; más tablero, envíos rechazados y administración de auxiliares por rol (D-21).
- **Todo estándar**: SharePoint, Power Apps, Power Automate, Outlook, OneDrive. Sin premium, sin HTTP, sin Google, sin Dataverse como origen. Cada cuenta de vehículo necesita su licencia de Microsoft 365.

## 2. Clasificación y entornos

- Clasificación: a voluntad; no se ha registrado color (no condiciona nada). Señales: conductores (algunos externos) con cuenta compartida por vehículo, datos financieros y personales, 6 listas (en el límite A9), control normativo de efectivo.
- Entornos (D-01): construcción en el **entorno personal de desarrollador** del acelerador (Fases 1 a 3, solución no administrada); paso final a **NUT-PP-SRV-DEV** con la solución terminada; QA y PRD solo por Azure DevOps. DLP vigente/destino: **NUT-PP-DLP-BASE**; NEGOCIO como referencia.
- Sitio SharePoint DEV: el del tablero de informes diarios de la regional sur (`config/DEV.json › sitio_sharepoint_dev`) → `nut_SRV_SitioUrl`. El plugin no crea sitios.

## 3. Arquitectura

Diagramas generados con diagramas-nutresa: `diagramas/contexto.svg|.drawio`, `diagramas/componentes.svg|.drawio`, `diagramas/modelo-datos.svg|.drawio|.mmd`.

```mermaid
flowchart LR
  subgraph Canales
    AUX[Conductor en el teléfono del vehículo<br/>cuenta del vehículo · grupo de su ciudad]
    CAP[App - Captura Legalización<br/>lienzo de teléfono · solo captura]
    INT[Auditores · Información · Tablero<br/>grupos de SharePoint/Entra]
  end
  subgraph Solucion[Sol - SRV - Liquidador y Legalización de Caja - Cali]
    REC[Flow - Recepcion Captura<br/>adaptador · cuenta del vehículo · simultaneidad 1]
    REG[[Flow - Registrar Legalizacion<br/>flujo común hijo · contrato JSON]]
    APP[App - Validación Legalización<br/>módulo actual + impresión]
    DIC[Flow - Dictaminar<br/>grupo · segregación · If-Match]
    FMT[Flow - Generar Formato<br/>HTML → PDF]
    IND[Flow - Indicadores / Roles]
    NOT[Flow - Notificar<br/>Outlook]
    LEG[(LST Legalizaciones<br/>carpeta por ciudad)]
    LIN[(LST Legalizacion Lineas<br/>detalles + EVENTO + comprobantes adjuntos)]
    AUXL[(LST Auxiliares<br/>carpeta por ciudad)]
  end
  CAT[(Rutas · Clientes · Causales<br/>reutilizadas, solo lectura)]
  OD[(OneDrive cuenta de servicio<br/>temporal)]
  AUX --> CAP -- contrato --> REC -- contrato --> REG
  CAP -. lee activos .-> AUXL & CAT
  REG --> LEG & LIN
  REG -. valida .-> AUXL & CAT
  REG -. avisos .-> NOT
  INT --> APP
  APP -. lee delegable .-> LEG & LIN
  APP --> DIC --> LEG
  DIC --> LIN
  DIC -. rechazo .-> NOT
  APP --> FMT --> OD
  APP --> IND
```

### Componentes y HU que atienden

| Componente | Tipo | HU | Notas |
|---|---|---|---|
| App - Servicios - Captura Legalización | App de lienzo (teléfono) | HU-01, HU-12 CA-12.8, HU-18 | D-19, D-20, D-22, D-23; cuenta del vehículo; comprobantes |
| Flow - Servicios - Recepcion Captura Legalizacion | Flujo (Power Apps V2) | HU-01, HU-02 CA-02.9 y CA-02.10 | Toma la cuenta del vehículo y la ciudad de su grupo, llama al hijo; simultaneidad 1 |
| Flow - Servicios - Registrar Legalizacion | Flujo hijo (común) | HU-02 a HU-06, HU-15, HU-17, HU-18 | Validación, balances, versiones, bitácora; escribe en la carpeta de la ciudad y adjunta los comprobantes |
| Flow - Servicios - Prueba Contrato Legalizacion | Flujo manual (DEV/QA) | HU-01, HU-02 | Segundo disparador del contrato (RNF-16) |
| Flow - Servicios - Dictaminar Legalizacion | Flujo (Power Apps V2) | HU-08, HU-06 CA-06.7, HU-15, HU-19 | Autorización por ciudad, segregación, ETag, estado de los comprobantes |
| Flow - Servicios - Generar Formato Legalizacion | Flujo (Power Apps V2) | HU-10 | F-0073 v4 y F-0092 v3 con la plantilla HTML del formato actual (D-09) |
| Flow - Servicios - Indicadores Legalizacion | Flujo (Power Apps V2) | HU-11 | Agrega y devuelve JSON |
| Flow - Servicios - Roles Usuario Legalizacion | Flujo (Power Apps V2) | HU-07, HU-15 | Grupos del usuario al abrir la app |
| Flow - Servicios - Notificar Legalizacion | Flujo hijo | HU-16, HU-17 | Outlook a grupos |
| App - Servicios - Validación Legalización | App de lienzo (tableta/computador) | HU-07 a HU-11, HU-12 (D-18), HU-17, HU-19 | Módulo de validación actual + impresión; tablero y envíos rechazados por rol (D-21) |
| Vista «Activos» de LST Auxiliares | Lista | HU-12 | Edición sin app |
| Listas (6) | SharePoint | HU-02, HU-12 a HU-15 | `data-model.json` |
| Script de migración (transformar + cargar) | Proceso | HU-14 | D-11 |

Cada HU (01 a 19) tiene al menos un componente y cada componente responde a una HU.

## 4. Origen de datos

SharePoint Online (por omisión), 6 listas — detalle en `data-model.json` y D-04/D-05/D-06:

| Lista | Tipo | Registros estimados | Notas |
|---|---|---|---|
| LST - Servicios - Legalizaciones | Propia | ≈ 12.000 al año 1 en Cali (× ciudades habilitadas, por confirmar) | Cabecera por versión; 16 índices (con `Ciudad`); carpeta por ciudad |
| LST - Servicios - Legalizacion Lineas | Propia | ≈ 160.000 al año 1 en Cali (× ciudades) | 12 detalles + `EVENTO` (bitácora y envíos rechazados); comprobantes de pago como adjuntos; 11 índices; carpeta por ciudad |
| LST - Servicios - Auxiliares | Propia | ≈ 150 por ciudad | Personal activo con `Ciudad`; `Documento` único; carpeta por ciudad |
| LST - Servicios - Rutas · Clientes · Causales | Reutilizadas | 82 · 12 (→ 1.300) · 6 (Cali; faltan las otras ciudades) | Solo lectura; acuerdos pendientes con su dueño: columna `Ciudad` y rutas de las seis ciudades (D-22) |

Umbral de 5.000: índices creados antes de cargar; filtros delegables; ventana de consulta de 3 meses. **Q-12** (más de 3 meses): propuesta = todo en listas + retención de Purview cuando Seguridad fije los años (D-06).

## 5. Estándar primero, premium y excepciones

| Necesidad | Opción estándar elegida | Premium descartado | Excepción necesaria |
|---|---|---|---|
| Comprobantes de pago | Adjuntos de la línea con «Agregar datos adjuntos» de SharePoint (D-23) | — | — |
| Separación por ciudad | Carpeta por ciudad con grupos de Entra por ciudad (D-22) | Dataverse con unidades de negocio | — |
| Captura en campo | App de lienzo con cuenta corporativa por vehículo (licencia de Microsoft 365) | Power Pages + Dataverse (D-16, sustituida) | Ninguna de Power Platform; confirmación de Seguridad sobre la cuenta compartida (D-20) |
| Lógica y reglas | Flujos con SharePoint, Power Apps, Outlook | HTTP | — |
| Llamadas REST a SharePoint (grupos, ETag, opciones de columna) | «Enviar una solicitud HTTP a SharePoint» (conector SharePoint) | HTTP premium | — |
| PDF F-0073/F-0092 | Plantilla HTML del formato actual + «Convertir archivo» de OneDrive | Word Online (Business) (premium) | Pedir al CoE OneDrive en NEGOCIO si se aplica esa DLP (hoy BASE lo permite) |
| Tablero | Pantalla de la app + flujo | Power BI Pro/PPU por lector (no es premium de Power Platform, pero tiene costo) | Ninguna si se queda en la app |
| Grupos del usuario | REST de SharePoint | Office 365 Groups (estándar pero **no** Business en BASE) | — |
| Inmutabilidad fuerte de la bitácora | Permisos de solo lectura + historial de versiones | — | Etiqueta de registro de Purview (TI) si Seguridad la exige |

**Ningún componente premium** en la versión 1: no hay aprobación que pedir. La ruta con Power Pages (D-16) queda sustituida por la app de captura (D-19). Sin conectores de Google ni personalizados.

Licencias: usuarios internos, **cada cuenta de vehículo** y la cuenta de servicio con licencia de Microsoft 365 que incluye Power Apps/Power Automate con conectores estándar (número de vehículos por confirmar; D-20). Verificado: [Power Automate licensing FAQ — Office 365](https://learn.microsoft.com/power-platform/admin/power-automate-licensing/faqs#office-365-license-questions).

## 6. Criterios para quienes registran (cuenta por vehículo)

- Inician sesión con la cuenta corporativa del teléfono del vehículo (grupo de vehículos de su ciudad, anidado en `nut_SRV_GrupoVehiculos`; dominio de la cuenta por definir, D-20) y solo tienen la app de captura (CA-15.3, CA-15.5).
- El conductor se elige de la lista de auxiliares activos (nombre y cédula); el flujo guarda la cuenta del vehículo tomada de la identidad de la invocación y el conductor elegido (CA-02.9, CA-15.8).
- Controles de la cuenta compartida (D-20, **por confirmar con Seguridad o el Arquitecto del CoE**): licencia por cuenta, MFA y acceso condicional ligados al teléfono corporativo, uso por grupo de seguridad y trazabilidad por conductor; además la casilla del auditor, «Posible duplicado» y la alerta por cédula y día.
- El conductor ve el resultado del registro en la app al instante; el dictamen se lo comunica el auditor o el auxiliar de información.
- Aviso Ley 1581 antes de enviar; borrador solo en el teléfono, borrado al registrar.

## 7. Seguridad

Matriz de acceso (D-07, ampliada por ciudad en D-22): cada rol existe por ciudad y solo ve la carpeta de su ciudad; los grupos nacionales ven todas.

| Rol | Legalizaciones / Líneas | Auxiliares | Catálogos | App | Otro |
|---|---|---|---|---|---|
| Cuenta de vehículo (conductor) | — | Lectura (activos, para el selector) | Lectura de Rutas | Solo la app de captura | — |
| Auditor de control | Lectura (su ciudad) | Lectura (su ciudad) | Lectura | Pendientes, dictamen, validación de comprobantes, historial auditado (solo lectura), envíos rechazados; **sin impresión** | — |
| Auxiliar de información | Lectura | — | Lectura | Consulta, impresión, envíos rechazados, tablero | — |
| Coordinador / jefe | — | — | — | Tablero (datos vía flujo) | — |
| Administrador del personal | — | Contribuir (sin eliminar si TI crea el nivel) | — | — | — |
| Cuenta de servicio (flujos) | Contribuir | Lectura | Lectura | — | — |
| Caja | — | — | — | — | — |

Sin compartir por enlace; sin usuarios individuales en permisos; propietarios del sitio mínimos. Grupos: los crea TI (el plugin no administra identidades).

## 8. Propietario funcional

Dueño del proceso de legalización de caja, con alcance nacional (rol); un responsable por ciudad para auxiliares, rutas y grupos (por confirmar). Champion: por confirmar (RNF-14).

## 9. Riesgos

| ID | Riesgo | Impacto | Mitigación | Dueño (rol) |
|---|---|---|---|---|
| R-08/R-10 | Cuenta por vehículo compartida: un conductor puede elegir a otro de la lista o usar el teléfono fuera de turno | Alto | D-20: licencia por cuenta, MFA y acceso condicional en el teléfono, grupo de seguridad, conductor elegido en cada registro; casilla del auditor y alerta por cédula | Seguridad de la información / Arquitecto del CoE |
| R-02 | Segregación incompleta (solo coincidencias declaradas en `UsuarioAuditorVinculado`) | Alto | Casilla de confirmación + revisión física; aceptación del PO en C1-HU | Product Owner |
| R-06 | Apagado de Google el 15/12/2026: extracción del histórico pendiente (los formatos F-0073 y F-0092 ya están en `cliente.html`) | Alto | Extraer ya (solo lectura) a `1-Entendimiento/extraccion-google/`; migración en Inc 5 con datos ya extraídos | Dueño del proceso |
| RA-01 | Licencias y alta de una cuenta por vehículo a tiempo para el piloto | Alto | Inventario de vehículos y solicitud a TI antes del incremento 2; mientras tanto, cuentas de prueba en DEV | Dueño del proceso / TI |
| RA-02 | Señal débil en ruta: el envío requiere conexión | Medio | Borrador local (`SaveData`) y envío al tener señal; sin trabajo sin conexión | Constructor |
| RA-03 | El borrador de un conductor queda en el teléfono compartido hasta registrarse | Bajo | La app muestra de quién es el borrador y lo borra al registrar o reiniciar | Constructor |
| RA-04 | Bitácora editable por propietarios del sitio regional | Medio | Propietarios mínimos; etiqueta de registro de Purview si se exige (D-05) | TI |
| RA-05 | Dependencia del dueño de Rutas/Clientes/Causales (opción «Legalización», carga de 1.300 clientes) | Medio | Acuerdo escrito antes de Inc 1; validación de cliente solo si hay carga | Dueño de las listas regionales |
| RA-06 | Si se aplica NEGOCIO, OneDrive quedaría fuera del grupo Business y se rompería la generación de PDF | Medio | Solicitud al CoE; alternativa `Print()` desde la app | CoE |
| RA-07 | Control de simultaneidad irreversible en el desencadenador del adaptador | Bajo | Configurarlo desde la primera versión del flujo; documentado | Constructor |
| RA-08 | Crecimiento de Líneas (bitácora incluida) sobre el umbral de vista | Medio | Índices antes de la carga; filtros delegables; vistas acotadas (D-06) | Constructor |
| RA-09 | Dominio, costo y despliegue de las cuentas de vehículo sin definir (seis ciudades) | Alto | D-20: lo confirman Seguridad o el Arquitecto del CoE; pruebas con cuentas de prueba del tenant | Seguridad de la información / Arquitecto del CoE |
| RA-10 | El dueño de Rutas no acepta la columna `Ciudad` ni las rutas de las otras ciudades | Medio | Rutas pasa a lista propia (siguen 6 listas) | Dueño de las listas regionales |
| RA-11 | Grupos de Entra por ciudad y carpetas no creados a tiempo | Medio | Pedido a TI con el inventario de usuarios por ciudad antes del incremento 1 | Dueño del proceso / TI |
| RA-12 | Tamaño del envío con fotos de comprobantes (tiempo de respuesta, datos móviles) | Medio | Resolución reducida, máximos por variable, envío por fila si hace falta (D-23) | Constructor |
| RA-13 | Producto mínimo del 15/12 no cabe en las jornadas disponibles | Alto | Priorización D-24, trabajo en paralelo y contingencia de D-17 | Product Owner / dueño del proceso |
| R-07 | Control ≥ $10M sin dueño normativo confirmado | Alto | Confirmar con Cumplimiento; se registra y se muestra destacado (HU-07) | Dueño del proceso |

## 10. Esfuerzo estimado e incrementos

Puntos por tamaño de HU: S = 1, M = 2, L = 3 → **47 puntos** (10 L, 8 M, 1 S; sesión 3: + HU-18 y HU-19). Estimación de esfuerzo de construcción y prueba en DEV (supuesto: digital master con generadores del plugin): S ≈ 0,5–1 día, M ≈ 1–2 días, L ≈ 2–3 días → **≈ 30 a 46 jornadas** sin contar Fase 3 ni traspaso. **Producto mínimo antes del 15/12/2026 (D-24):** 16 HU, 39 puntos; ver `03-requerimientos/backlog-mvp-2026-12-15.md`. La tabla de incrementos siguiente es el plan completo; para el mínimo se ajusta así: el incremento 2 suma HU-18, el 4 suma HU-19 y HU-14 pasa del incremento 5 al 6 (después del 15/12).

| Incremento | HU (tamaño) | Puntos | Componentes | Jornadas estimadas |
|---|---|---|---|---|
| 1 (más pequeño) | HU-12 (M), HU-13 (S), HU-02 (L) | 6 | 6 listas/variables/permisos, vista Auxiliares, flujo común base con prueba de contrato | 4–6 |
| 2 | HU-01 (L), HU-03 (L), HU-04 (M) | 8 | App de captura, adaptador con cuenta del vehículo, validaciones de contado y crédito | 7–9 |
| 3 | HU-05 (L), HU-06 (L), HU-17 (M) | 8 | Balances y tolerancia, versionamiento y concurrencia, envíos rechazados + aviso | 6–8 |
| 4 | HU-07 (M), HU-08 (L), HU-15 (L) | 8 | App de validación (módulo actual): pendientes, historial, detalle, Autorizar/Rechazar; flujos Dictaminar y Roles; bitácora y permisos | 6–8 |
| 5 | HU-09 (M), HU-10 (L), HU-14 (L) | 8 | Módulo de impresión, Generar Formato con la plantilla actual (F-0073/F-0092), migración del histórico | 6–8 |
| 6 | HU-11 (L), HU-16 (M, propuesta) | 5 | Tablero + Indicadores, Notificar pendientes/rechazos | 3–5 |

Esfuerzo por componente (aprox.): listas y permisos 2 d · flujo común 8–10 d · app de captura y adaptador 4–5 d · app de validación 7–9 d · dictamen 2–3 d · formatos PDF 3–4 d · indicadores 2–3 d · migración 3–4 d · notificaciones y recordatorio 1–2 d.

## 11. `[VERIFICAR]` abiertos (para el Arquitecto de Power Platform)

1. Licencia de Microsoft 365 con Power Apps estándar para cada cuenta de vehículo y política de acceso condicional por dispositivo (TI; D-20).
2. Encabezado `x-ms-user-email` del desencadenador de Power Apps V2 disponible para tomar la cuenta del vehículo (prueba en DEV).
3. `SaveData` y `LoadData` del borrador en Power Apps Mobile (Android/iOS del teléfono corporativo).
4. Simultaneidad del desencadenador manual (flujo hijo) y del de Power Apps.
5. Fidelidad CSS de la conversión HTML → PDF de OneDrive (marca por página, saltos) y salida «Archivo» en «Respond to a Power App or flow».
6. Máximo de 20 índices por lista en SharePoint Online (referencia hallada para SharePoint Server).
7. Licencias Power BI (Pro/PPU o F64) de coordinadores y jefes, solo si se elige Power BI.
8. Etiquetas de retención con declaración de registro disponibles en el tenant (Purview).
9. Límite de envío de Outlook y throttling de SharePoint vigentes (holgados para el volumen).
10. Fidelidad de la plantilla HTML del formato actual (sin Tailwind, estilos en línea) en la conversión a PDF.
11. Soporte de validación de columna en el aprovisionamiento (Documento solo dígitos).
12. Escritura de elementos en la carpeta de la ciudad con «Enviar una solicitud HTTP a SharePoint» y lectura delegable desde la app con carpetas (D-22).
13. Envío de fotos y PDF desde la app al flujo, tiempo de respuesta con 10 comprobantes y uso del control de datos adjuntos en el teléfono (D-23).

## 12. Preguntas para C1-ARQ (una ronda)

1. ¿Acepta la bitácora y los envíos rechazados como filas `EVENTO` de Legalizacion Lineas (D-05) o prefiere superar 6 listas con una lista de bitácora propia?
2. ¿Acepta el tablero en la app con flujo de indicadores (D-10) para la v1, dejando Power BI condicionado a licencias?
3. Q-12: ¿cuántos años se conservan las legalizaciones y la bitácora, y quién define la etiqueta de retención?
4. ¿Confirma Seguridad de la información (o el Arquitecto del CoE) los controles de la cuenta por vehículo de D-20 (licencia, MFA y acceso condicional, grupo de seguridad, trazabilidad por conductor), y TI la creación de los grupos (vehículos, auditores, información, tablero, administración)?
5. ¿Hay un componente equivalente en CORE-PRD (consulta-catalogo.md) o el flujo común debe evaluarse para CORE?
6. ¿Acepta la carpeta por ciudad con grupos por ciudad (D-22, opción 1) o prefiere solo el filtro por ciudad con el riesgo de lectura entre ciudades aceptado por Seguridad (opción 2)?
7. ¿Acepta los comprobantes de pago como adjuntos de las líneas (D-23) sin una biblioteca propia?

## 13. Verificación en Microsoft Learn (fuentes principales)

- Forms: [connector (1 desencadenador, 2 acciones; formularios de grupo por Id)](https://learn.microsoft.com/connectors/microsoftforms/) · [admin settings](https://learn.microsoft.com/microsoft-forms/administrator-settings-microsoft-forms) · [service description](https://learn.microsoft.com/office365/servicedescriptions/microsoft-forms-service-description) · [50.000 respuestas](https://learn.microsoft.com/microsoft-forms/set-up-microsoft-forms#faq)
- Power Automate: [child flows](https://learn.microsoft.com/power-automate/create-child-flows) · [limits and concurrency](https://learn.microsoft.com/power-automate/limits-and-config) · [historial de 28 días](https://learn.microsoft.com/troubleshoot/power-platform/power-automate/flow-run-issues/missing-runs-or-triggers-history-for-a-flow) · [request limits](https://learn.microsoft.com/power-platform/admin/api-request-limits-allocations)
- SharePoint / Power Apps: [limits](https://learn.microsoft.com/office365/servicedescriptions/sharepoint-online-service-description/sharepoint-online-limits) · [umbral 5.000](https://learn.microsoft.com/troubleshoot/sharepoint/lists-and-libraries/items-exceeds-list-view-threshold) · [delegación SharePoint](https://learn.microsoft.com/power-apps/maker/canvas-apps/connections/connection-sharepoint-online)
- Documentos y analítica: [Word Online (Business) premium](https://learn.microsoft.com/connectors/connector-reference/connector-reference-premium-connectors) · [PDF() experimental](https://learn.microsoft.com/power-platform/power-fx/reference/function-pdf) · [Power BI licencias](https://learn.microsoft.com/power-bi/explore-reports/end-user-shared-with-me) · [Power Pages licencias](https://learn.microsoft.com/power-platform/admin/powerapps-flow-licensing-faq#power-pages) · [Purview records](https://learn.microsoft.com/purview/records-management)

## 14. Validación

- `generar_listas.py data-model.json --validar`: válido (6 listas; versión 3 del 2026-11-25 con `Ciudad` y las columnas de comprobantes).
- `validar_politicas.py <iniciativa>`: ver `3-Desarrollo/evidence/validacion-politicas-arq-2026-11-23.json`.
- Checklist de arquitectura (metodo-construccion): conformidad, trazabilidad, decisiones, datos y diagramas cubiertos; pendientes: consulta efectiva al catálogo CORE (CoE). Solapamientos: `01-entendimiento/solapamientos.md` y `solapamientos-propuesta-sesion3.md`, hecho con el inventario del programa (lista «Priorización Soluciones Digitales», solo lectura, 2026-11-25): ninguna iniciativa de legalización de caja de otra ciudad o unidad; se proponen descartado (registro propio, Mi Caja, liquidadores de concursos) y coordinar (SD-2026-0016 e informes de recaudo de cajas), sin registrar.
