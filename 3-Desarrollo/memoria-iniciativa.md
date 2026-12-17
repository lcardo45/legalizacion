# Memoria de la iniciativa SD-2026-0015 · Liquidador y Legalización de Caja - Cali

> Generado por `memoria.py` desde `3-Desarrollo/memoria.json` (2026-12-15 16:21:40-0500). **No editar** fuera de «Notas manuales»: usa `memoria.py paso | hu | bloqueo | incremento`.

## Dónde quedamos

- Fase: Fase 2 · Desarrollo por incrementos
- Incremento en curso: 2 (HU-02, HU-03, HU-04, HU-13; 9 puntos)
- HU en curso: HU-08 · paso 5/9 (Construir con generadores y scripts) · falta: Solución importada (7 flujos activos) y 4 variables nut_SRV_Datos* con Id de lista; pantallas scrCargaVal, scrSinAccesoVal, scrBandejaVal, scrDetalleVal escritas (validar_pa_yaml --strict ok). Falta: la persona crea la app en Studio con listas y flujos, coautoría, compilar con MCP, publicar y probar HU-07, HU-08 (CA-06.7) y HU-19
- Calidad (desde ciclo-qa.json): abiertos Media 3, Alta 3 · casos pendiente 134, pasa 32

## Siguiente paso

- `/implementar-hu HU-08` — Retoma la HU-08 en el paso 5 (Construir con generadores y scripts). Falta: Solución importada (7 flujos activos) y 4 variables nut_SRV_Datos* con Id de lista; pantallas scrCargaVal, scrSinAccesoVal, scrBandejaVal, scrDetalleVal escritas (validar_pa_yaml --strict ok). Falta: la persona crea la app en Studio con listas y flujos, coautoría, compilar con MCP, publicar y probar HU-07, HU-08 (CA-06.7) y HU-19

## Historias de usuario

| HU | Título | Tamaño | Estado | Componentes | Evidencia | Versión | Fecha |
|---|---|---|---|---|---|---|---|
| HU-01 | Capturar la legalización en la app de lienzo con la cuenta del vehículo | L | validada | App - Servicios - Captura Legalización | 3-Desarrollo/evidence/HU-01-18/ |  | 2026-12-14 |
| HU-02 | Validar datos generales y registrar la legalización en el flujo común | L | validada | Flow - Servicios - Registrar Legalizacion, Flow - Servicios - Recepcion Captura Legalizacion | 3-Desarrollo/evidence/HU-02/ |  | 2026-12-14 |
| HU-03 | Validar los componentes de contado y las novedades | L | validada | Flow - Servicios - Registrar Legalizacion | 3-Desarrollo/evidence/HU-03/ |  | 2026-12-14 |
| HU-04 | Validar los componentes de crédito | M | validada | Flujo | 3-Desarrollo/evidence/HU-04/ |  | 2026-12-14 |
| HU-05 | Calcular los balances y aplicar la tolerancia de más o menos mil pesos | L | validada | Flow - Servicios - Registrar Legalizacion | 3-Desarrollo/evidence/HU-05/ |  | 2026-12-15 |
| HU-06 | Versionar la legalización tras un rechazo | L | en_construccion | Flow - Servicios - Registrar Legalizacion | 3-Desarrollo/evidence/HU-06/ |  | 2026-12-15 |
| HU-07 | Revisar la bandeja de pendientes y el detalle completo | M | pendiente | App |  |  |  |
| HU-08 | Aprobar o rechazar con motivo de catálogo y control de concurrencia | L | en_construccion | App |  |  | 2026-12-15 |
| HU-09 | Consultar legalizaciones por manifiesto con todas sus versiones | M | pendiente | App |  |  |  |
| HU-10 | Imprimir los formatos de contado F-0073 y de crédito F-0092 | L | pendiente | Flujo |  |  |  |
| HU-11 | Ver el tablero informativo de legalizaciones | L | pendiente | Reporte |  |  |  |
| HU-12 | Administrar el personal activo de auxiliares | M | pendiente | Lista |  |  |  |
| HU-13 | Disponer de los catálogos de rutas, clientes, causales y tipos de consignación | S | validada | LST - Servicios - Rutas, LST - Servicios - Clientes, LST - Servicios - Causales, Flow - Servicios - Registrar Legalizacion, Flow - Servicios - Configuracion Captura | 3-Desarrollo/evidence/HU-13/ |  | 2026-12-14 |
| HU-14 | Migrar el histórico de legalizaciones con trazabilidad | L | pendiente | Flujo |  |  |  |
| HU-15 | Registrar la auditoría completa y controlar el acceso por rol | L | en_construccion | Flujo |  |  | 2026-12-15 |
| HU-16 | Notificar pendientes y rechazos | M | pendiente | Flujo |  |  |  |
| HU-17 | Registrar y avisar los envíos rechazados por validación | M | validada | Flow - Servicios - Registrar Legalizacion | 3-Desarrollo/evidence/HU-17/ |  | 2026-12-14 |
| HU-18 | Adjuntar comprobantes de pago en la legalización | M | validada | App - Servicios - Captura Legalización | 3-Desarrollo/evidence/HU-01-18/ |  | 2026-12-14 |
| HU-19 | Validar los comprobantes de pago en el dictamen | M | pendiente | app |  |  | 2026-11-25 |

## Bloqueos

- B-01 · Falta el código del Apps Script vinculado a 'Legalización Cali' (y activadores) y captura del formulario 'formato legalizacion abonos'; estructura de hojas ya extraída en 1-Entendimiento/extraccion-google · responsable: **Acelerador (dueño del proceso)** · desde 2026-11-19

## Entorno

- DEV: `PowerPagesDeveloper-113026-155638` · https://orgc18482b9.crm.dynamics.com · perfil de pac: `por confirmar` · sitio: https://serviciosnutresa.sharepoint.com/sites/opperar_legalizacion

## Notas manuales

<!-- NOTAS:INICIO (se conservan al regenerar) -->
- 2026-11-19 · Decisión de la persona (acelerador, hija 1): mientras se levanta el bloqueo de acceso a NUT-PP-SRV-DEV (próxima actualización del plugin), construir en el **entorno personal Entorno_Ramiro_DEV** (Developer), en la Solución no administrada «Sol - SRV - Liquidador y Legalización de Caja - Cali», con datos sintéticos y nada literal (variables de entorno `nut_SRV_*`), dejándola lista para importarla en NUT-PP-SRV-DEV. Desviación de la regla 1 asumida por la persona; reportarla a la madre y al CoE.
- 2026-11-19 · Sitio SharePoint DEV: el del tablero de informes diarios regional sur (DEV), compartido con otras iniciativas para reutilizar listas y escalar a la regional (`config/DEV.json` › sitio_sharepoint_dev).
- Origen Google: hoja «Legalización Cali», hoja + formulario «formato legalizacion abonos» y 3 web apps de Apps Script (URLs /exec dadas por la persona).
- 2026-11-20 · P-LITERALES corregido: `memoria.json › entorno` ya no copia la URL (solo el nombre; las direcciones viven en `config/DEV.json`). Ojo: `memoria.py` vuelve a copiar `url_entorno` y `sitio_sharepoint_dev` al regenerar (defecto del plugin, a reportar con /acelerador-nutresa:mejorar); revalidar tras cada uso.
- 2026-11-23 · Decisión de la persona: versión 1 con **formulario temporal** para el registro (auxiliares sin cuenta corporativa; CoE sin respuesta sobre Power Pages o cuentas genéricas). Arquitectura pensada para la versión 2: el formulario solo captura y entrega a un flujo común con contrato de datos estable; listas, reglas y app interna no dependen del canal. Abonos fuera de alcance. Piloto: Nutrefríos Cali. Modelo: 6 listas (3 propias + Rutas, Clientes y Causales reutilizadas).
- 2026-11-23 · Decisión de la persona: **plan completo (6 incrementos) con contingencia** (D-17). Hito: incrementos 1 y 2 (captura por formulario + flujo común) operando antes del 2026-12-15; si no, plantilla Excel de contingencia cargada luego como Canal = CONTINGENCIA. Histórico de la hoja de Google descargado por la persona (2026-11-23) a una ubicación corporativa protegida, fuera de la carpeta de la iniciativa (A-01 atendido). Para HU-14 se pedirá la ruta en el incremento 5; en DEV solo se cargan datos anonimizados.
- 2026-11-23 · Q-09 cerrada: activadores de los 3 proyectos vacíos (no hay flujo programado que migrar). Prototipo v1 entregado (05-ux/prototipo/index.html); **pendiente de la persona: validarlo con el dueño del proceso y responder P1–P11** de mapa-pantallas.md. Dictamen C1-PROTO en curso. C1-HU, C1-ARQ y C1-PROTO pendientes de aprobación (nombre y fecha).
- 2026-11-20 · Aviso para C1-ARQ: `data-model.borrador.json` tiene 7 listas relacionadas y dispara la regla de corte A9=4 (Rojo). En la arquitectura: reutilizar Rutas/Clientes/Operaciones/Causales del sitio regional, unir catálogos propios (p. ej. auxiliares y tipos de consignación) en una lista de catálogos, o dejar la decisión justificada en decisiones.md.
- 2026-11-24 · Sesión 2 «Captura por app de lienzo» (decisiones del dueño del proceso al validar el prototipo v2): captura en **app de lienzo** con **cuenta corporativa por vehículo** y conductor elegido de Auxiliares (D-19); riesgo de cuenta compartida **D-20 por confirmar con Seguridad o el Arquitecto del CoE** (licencia, MFA y acceso condicional, grupo `nut_SRV_GrupoVehiculos`, trazabilidad por conductor); **dos apps**, la de validación conserva el módulo actual (D-21); formatos F-0073 v4 y F-0092 v3 = formato aprobado actual (plantilla tomada de `cliente.html`, D-09). D-02/D-14/D-15/D-16 sustituidas; S-05 retirado. data-model v2 (`CuentaVehiculo`, `NombreConductor`, Canal `APP_CAPTURA`), 126 CA, prototipo **v3** (`05-ux/prototipo/v3`). Hay que volver a presentar C1-HU, C1-ARQ y C1-PROTO. Entorno personal Entorno_Ramiro_DEV verificado el 2026-11-24.
- 2026-11-25 · Sesión 3 «Alcance nacional y comprobantes» (decisiones del dueño del proceso tras la reunión de validación «Formato de Legalización - NutreFrios», con Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali): **alcance nacional** con las mismas reglas (D-22: `Ciudad` en registros y catálogos, carpeta por ciudad con grupos por ciudad, `nut_SRV_GruposPorCiudad` y `nut_SRV_CiudadesHabilitadas`; se retira `nut_SRV_OperacionPiloto`); solo el adjunto de **comprobantes de pago** validado por el auxiliar de control (D-23, HU-18 y HU-19); cupones, notas y documentos de la ruta = versión posterior; devoluciones certificadas, saldos en cartera y cambios a la validación no aplican. D-20: el **dominio de las cuentas de vehículo no está definido** (Opperar tiene costo; no se sabe si las genéricas migran) y siguen abiertos identidad y despliegue en los teléfonos (Seguridad o Arquitecto del CoE). 19 HU / 156 CA, data-model v3, Análisis de Solución v3, prototipo **v5**. Hay que volver a presentar C1-HU, C1-ARQ y C1-PROTO.
- 2026-11-25 · **Fecha acordada: producto mínimo a partir del prototipo, listo antes del 2026-12-15** (D-24). Backlog priorizado en `2-Arquitectura-y-HUs/03-requerimientos/backlog-mvp-2026-12-15.md`: 16 HU en el mínimo (39 de 47 puntos), después del 15/12 HU-11, HU-14 y HU-16. No cabe completo en las ~12 jornadas: corte el 10/12 y contingencia de D-17. Primera ciudad por confirmar (por omisión Cali).
- 2026-11-25 · **Trámites:** el nombre de la iniciativa en el tracker NO cambia; anotar en Priorización Soluciones Digitales y en Soluciones Migradas que el alcance pasó a **nacional** (seis ciudades) y que la iniciativa cubre también el módulo de validación (proyecto 2). Solapamientos con el inventario del programa (lista «Priorización Soluciones Digitales», solo lectura): ninguna iniciativa de legalización de otra ciudad; propuestas en `01-entendimiento/solapamientos-propuesta-sesion3.md`, sin registrar.
<!-- NOTAS:FIN -->
