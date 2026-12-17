# Requisitos de gobierno · SD-2026-0015 Liquidador y Legalización de Caja - Cali

Unidad: Servicios (SRV) · Solución: `Sol - SRV - Liquidador y Legalización de Caja - Cali` · Propietario funcional: dueño del proceso de legalización de caja (alcance nacional) · Versión: 3 · Fecha: 2026-11-25 (sesión 3: alcance nacional y comprobantes de pago; versión 2: captura por app de lienzo con cuenta por vehículo)

Plantilla RNF-01 a RNF-15 ajustada a la iniciativa. Los requisitos de gobierno por historia están en cada `hu/HU-NN.md` (RG-NN.n).

## Contexto que condiciona los requisitos

- Usuarios que registran: hasta 25 rutas por día; conductores (auxiliares de distribución, algunos de un empleador tercero) sin cuenta personal. Decisión del dueño del proceso (2026-11-24): cada teléfono corporativo asignado a un vehículo tiene una cuenta corporativa propia con licencia, con la que se abre la app de captura; el conductor se elige de la lista de auxiliares activos (D-19, D-20).
- Usuarios internos con cuenta corporativa: auditores, auxiliares de información, coordinadores y jefes de Opperar y Nutrefríos. Caja no tiene acceso.
- Datos personales: cédula y nombre de auxiliares, correo de validadores. Datos financieros: recaudos en efectivo y control de $10M.
- Volumen: unas 650 legalizaciones al mes; 3.782 filas históricas desde 07/2026.
- Alcance (sesión 3, 2026-11-25, D-22): **nacional** — Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali, con las mismas reglas; la ciudad y la operación se guardan como dato y el acceso se separa por grupos de cada ciudad. Adjuntos: solo comprobantes de pago (D-23). Fuera: abonos, integración con SAP, adjuntos de cupones, notas y documentos de la ruta (versión posterior), devoluciones certificadas, saldos en cartera y cambios a la validación.
- Datos de los comprobantes de pago: fotos o PDF que pueden mostrar datos bancarios o personales; se guardan solo como adjuntos de las líneas, con los permisos de la ciudad.

## Requisitos

| ID | Requisito ajustado | Verificación | Compuerta |
|---|---|---|---|
| RNF-01 | La solución vive en `Sol - SRV - Liquidador y Legalización de Caja - Cali`, se construye en el entorno personal de desarrollador y pasa terminada a `NUT-PP-SRV-DEV`; se promueve a QA y PRD solo por Azure DevOps | Estado de la solución; bitácora | C3-CALIDAD |
| RNF-02 | Solo conectores del grupo Business de la DLP vigente NUT-PP-DLP-BASE, con NUT-PP-DLP-NEGOCIO como referencia (SharePoint, Power Apps, Outlook, OneDrive para la conversión a PDF); sin HTTP, premium, personalizados, Google ni AI Builder; la app de captura usa solo conectores estándar | `validar_politicas.py` sin críticos | C1-ARQ, C3-CALIDAD |
| RNF-03 | Origen de datos: listas de SharePoint Online, 6 como máximo (3 propias: Legalizaciones, Legalizacion Lineas y Auxiliares; 3 reutilizadas del sitio regional: Rutas, Clientes y Causales) | `data-model.json`; validador | C1-ARQ |
| RNF-04 | Ningún valor literal: sitio, listas, correos, grupos, operación, tolerancia y máximo de filas en variables `nut_SRV_*` (por ejemplo `nut_SRV_SitioUrl`, `nut_SRV_GrupoVehiculos`, `nut_SRV_MaxFilasDetalle`, `nut_SRV_ToleranciaCOP`, `nut_SRV_CiudadesHabilitadas`, `nut_SRV_GruposPorCiudad`, `nut_SRV_MaxComprobantes`, `nut_SRV_CorreoAuditores`) y referencias de conexión | Validador de literales | C3-CALIDAD |
| RNF-05 | Sin credenciales embebidas ni cédulas reales en el repositorio | `escanear_secretos.py` | C3-CALIDAD |
| RNF-06 | Nomenclatura: listas `LST - Servicios - <Nombre>`, flujos `Flow - Servicios - <Nombre>`, app `App - Servicios - <Nombre>` | Validador de nomenclatura | C3-CALIDAD |
| RNF-07 | Solo datos sintéticos o anonimizados en DEV (cédulas, nombres, clientes, valores); el histórico se anonimiza antes de cargarse | Revisión de listas DEV | C3-CALIDAD |
| RNF-08 | Compartición solo por grupos de seguridad de cada ciudad (vehículos, auditores, consulta e impresión, tablero, administrador del personal) anidados en grupos nacionales; cada ciudad lee solo la carpeta de su ciudad en las listas propias (D-22); sin vínculos para cualquier persona | Revisión de compartición | C3-CALIDAD |
| RNF-09 | La app de captura, la app de validación y el tablero cumplen WCAG 2.1 AA; comprobador de accesibilidad sin errores | Informe de accesibilidad | C1-PROTO, C3-CALIDAD |
| RNF-10 | Manejo de errores y reproceso en todos los flujos: el envío de la app de captura se reprocesa sin duplicar (IdOrigen único) y los errores quedan en el historial | Caso de prueba GOB-09 | C3-CALIDAD |
| RNF-11 | Rendimiento: consultas delegables y columnas indexadas (Manifiesto, FechaOperacion, Estado, Vigente, IdOrigen) para listas con más de 5.000 elementos (histórico y crecimiento) | Revisión técnica | C3-CALIDAD |
| RNF-12 | Documentación fija: documento técnico, manual funcional y HU en Word; traspaso técnico, funcional y operativo | Checklist Fase 4 | C4-TRASPASO |
| RNF-13 | Verificador de soluciones sin hallazgos críticos | `revisar_solucion.ps1` | C3-CALIDAD |
| RNF-14 | Propietario funcional y Champion designados (el Champion está por confirmar) | Ficha de la solución | C1-ARQ, C4-TRASPASO |
| RNF-15 | Usuarios que registran: cuenta corporativa por vehículo con su licencia (Microsoft 365 con Power Apps y Power Automate estándar), MFA y acceso condicional en el teléfono, uso compartido por grupo de seguridad y trazabilidad por conductor elegido; la cédula del conductor se valida contra el personal activo en el flujo común. Lo confirma Seguridad de la información o el Arquitecto del CoE (D-20) | Análisis de Solución; decisiones.md | C1-ARQ |

## Requisitos propios de la iniciativa

| ID | Requisito | Verificación | Compuerta |
|---|---|---|---|
| RNF-16 | Separación de captura y registro: la app de captura solo entrega un contrato de datos versionado (`VersionContrato`) a un flujo común; cambiar el canal no modifica listas, reglas ni la app de validación | Prueba de contrato con el nuevo canal | C1-ARQ, C3-CALIDAD |
| RNF-17 | Segregación de funciones: quien registra no dictamina; el dictamen es irreversible, con control de concurrencia y registro de auditor y fecha | Casos de prueba de HU-08 y HU-15 | C3-CALIDAD |
| RNF-18 | Auditoría completa por acción: usuario, fecha y hora, acción, estado anterior y nuevo, versión; no editable por usuarios finales | Casos de prueba de HU-15 | C3-CALIDAD |
| RNF-19 | Versionamiento: una corrección crea una versión nueva vinculada con el mismo manifiesto y nunca reemplaza la anterior; solo una versión vigente por manifiesto | Casos de prueba de HU-06 | C3-CALIDAD |
| RNF-20 | Trazabilidad VAL a caso de prueba: cada una de las 80 validaciones del Catálogo v1.2 aparece en al menos un criterio (cada CA cita sus VAL y RN) y se prueba, salvo la desviación formal S-04 | `trazabilidad.csv`; casos de prueba | C1-HU, C3-CALIDAD |
| RNF-21 | Los formatos F-0073 y F-0092 conservan el diseño del formato aprobado actual (encabezado, recuadros, orden, títulos y firmas), muestran todas las filas sin límites de celdas y llevan la marca de agua actual en PENDIENTE y RECHAZADO | Casos de prueba de HU-10 | C3-CALIDAD |
| RNF-23 | Datos personales en la captura: la app no guarda datos fuera de las listas salvo el borrador local en el teléfono, que se borra al registrar o reiniciar; el grupo de vehículos solo lee nombre y cédula de los auxiliares activos para el selector; aviso de tratamiento de datos personales (Ley 1581 de 2012) antes del envío | Revisión de la app; casos de prueba de HU-01 | C1-ARQ, C3-CALIDAD |
| RNF-24 | Controles compensatorios de la cuenta compartida por vehículo: cuenta del vehículo tomada de la identidad de la invocación, conductor elegido en cada registro, confirmación obligatoria del auditor para autorizar, motivo «Envío no válido o suplantación», versión «Posible duplicado» y alerta por envíos por cédula y día (`nut_SRV_MaxEnviosDiaCedula`) | Casos de prueba de HU-06, HU-08 y HU-17 | C3-CALIDAD |
| RNF-25 | Ningún envío se pierde: todo envío rechazado por la validación queda en la bitácora con IdOrigen, manifiesto y motivos y se avisa al grupo de auditores | Casos de prueba de HU-17 | C3-CALIDAD |
| RNF-22 | Sin enlace con Google: la solución no se conecta a Google; el origen se extrae una sola vez antes del 15/12/2026 | `enlaces_google.py` | C3-CALIDAD |

## Desviaciones temporales registradas

- Supuesto S-05: **retirado** (sesión 2, 2026-11-24). La app de captura cumple VAL-BOR-001 a VAL-BOR-006 con el borrador local (CA-01.7).
- Supuesto S-04: la app muestra el balance en vivo (CA-01.5), pero un envío fuera de ±$1.000 se registra PENDIENTE con la marca «Fuera de tolerancia», como en el portal actual, en lugar del bloqueo de VAL-BAL-004 y VAL-REG-004. El bloqueo ya es posible en la app si el dueño del proceso lo pide. Se ratifica en C1-HU.
