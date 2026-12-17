# Incremento 2 · Cierre (revisión ligera)

**Iniciativa:** SD-2026-0015 · Liquidador y Legalización de Caja - Cali · Unidad SRV
**Fecha de cierre:** 2026-12-14 · **Sesión:** hija 9 «Cierre incremento 2»
**Entorno de construcción:** personal PowerPagesDeveloper-113026-155638 (datos sintéticos) · Solución «Sol - SRV - Liquidador y Legalización de Caja - Cali» (`SolSRVLiquidadorLegalizacionCaja` 1.0.0.1, no administrada)
**HU del incremento:** HU-02, HU-03, HU-04, HU-13 (todas validadas por las hijas 4, 6, 7 y 8)

## 1. HU y criterios de aceptación

| HU | CA | Resultado | Casos / evidencia |
|---|---|---|---|
| HU-02 Validar datos generales y registrar | CA-02.1 | Cumple | Casos 03, 04 |
| | CA-02.2 | Cumple | Casos 05, 06 |
| | CA-02.3 | Cumple | Caso 07 |
| | CA-02.4 | Cumple | Caso 08 |
| | CA-02.5 | Cumple | Casos 20, 21, 22 |
| | CA-02.6 | Cumple | Caso 23 |
| | CA-02.7 | Cumple | Casos 01, 02, 22, 23 |
| | CA-02.8 | **Pendiente** (probar desde la app: sin cabecera huérfana y evento ERROR_PROCESO) | Compensación construida en la hija 4 |
| | CA-02.9 | **Pendiente** (probar desde la app: cuenta del vehículo por identidad) | — |
| | CA-02.10 | Cumple | Casos 09, 24, 25 |
| HU-03 Componentes de contado y novedades | CA-03.1 | Cumple | Casos 26, 28 |
| | CA-03.2 | Cumple | Casos 15, 29 |
| | CA-03.3 | Cumple | Caso 30 |
| | CA-03.4 | Cumple | Casos 26, 31 |
| | CA-03.5 | Cumple | Casos 26, 32 |
| | CA-03.6 | Cumple | Casos 01, 17, 27, 33, 34 |
| | CA-03.7 | Cumple | Casos 26, 35, 36 |
| | CA-03.8 | Cumple | Casos 15, 28–32, 34, 35 |
| HU-04 Componentes de crédito | CA-04.1 | Cumple | Casos 38, 39 |
| | CA-04.2 | Cumple | Casos 38, 39 |
| | CA-04.3 | Cumple | Casos 37, 38, 39 |
| | CA-04.4 | Cumple | Casos 01, 37 |
| | CA-04.5 | Cumple | Casos 01, 18, 37, 38, 39 |
| | CA-04.6 | Cumple | Caso 40 |
| HU-13 Catálogos | CA-13.1 | Cumple | Leer_ruta con `nut_SRV_ListaRutas`; caso H13-A1 |
| | CA-13.2 | Cumple (catálogo); la pantalla del dictamen va con la HU-08 | Consulta TipoCausal = 'Legalización' y Activa |
| | CA-13.3 | Cumple (datos); la pantalla del dictamen va con la HU-08 | Legalización 47 con causal desactivada |
| | CA-13.4 | Cumple | H13-A1 acepta / H13-B1 rechaza el tipo de consignación |
| | CA-13.5 | Cumple (lista); mostrarlo en el detalle va con la HU-07 (D-31) | Consulta CodigoCliente C0003 |
| | CA-13.6 | Cumple | Casos 01 y 24 |

Corrida de referencia de los 40 casos de contrato: `08584043285846574085353143541CU23` (2026-12-14 14:58, 0 fallidos). HU-13: corridas fase A `…CU16` (1/1) y fase B `…CU10` (2/2).

## 2. Evidencias

- `3-Desarrollo/evidence/HU-02/prueba-contrato-2026-12-14.json` (25 casos) · `HU-03/…` (36) · `HU-04/…` (40) · `HU-13/prueba-catalogos-2026-12-14.json`
- Casos: `3-Desarrollo/contrato/casos-prueba-flujo.json` (40), `casos-hu13-a.json`, `casos-hu13-b.json` (datos sintéticos, esperado calculado con `reglas_legalizacion.py`)
- Gobierno del cierre: `3-Desarrollo/evidence/validacion-politicas-2026-12-14.json`, `secretos-2026-12-14.json`, `lint-flujos-2026-12-14.json`
- Revisión ligera: `3-Desarrollo/evidence/revision-gobierno-inc2-2026-12-14.json` (revisor-gobierno) y `qa-cierre-ligero-inc2-2026-12-14.json` (qa-pruebas)
- Respaldo: `3-Desarrollo/solucion/empaquetado/respaldo-inc2-20261214-nogestionada.zip` (exportación no administrada del estado validado, antes de los cambios de nomenclatura)

## 3. Decisiones nuevas

- **D-31** · HU-13: catálogos leídos en tiempo de ejecución; las pantallas del dictamen (HU-08) y del detalle (HU-07) muestran los catálogos con sus HU.

## 4. Correcciones del cierre

- **Nomenclatura de flujos** (11 errores heredados de `lint_flujos.py`): las variables `Resultados`, `IdLista` y `Ciudades` pasan a `arr_Resultados`, `str_IdLista` y `arr_Ciudades` (5 errores L-NOMBRE-VAR corregidos) en `construir_solucion.py`, `flujo_registrar.py`, `flujo_recepcion.py` y `3-Desarrollo/flujos/`. Las referencias de conexión siguen en minúscula (`nut_srv_*`), como decidió D-30 (ajuste del 2026-12-14); los 6 L-NOMBRE-REF se aceptan. Lint final: 6 errores aceptados y 8 avisos.
- **Reimportación** al entorno personal (solo cambian 4 definiciones de flujo); apagado y encendido de Registrar, Prueba Contrato y Configuracion Captura; **regresión 40/40** (corrida `08584043259034443725398348096CU04`, 2026-12-14 15:43, 0 fallidos) → `3-Desarrollo/evidence/regresion-inc2-2026-12-14.json`.
- **Guarda de solo DEV** en `3-Desarrollo/sharepoint/aprovisionar-listas.ps1` y `cargar-datos-sinteticos.ps1` (H-004).
- Ajuste documental de **D-30** (H-006).

### Resultado de la revisión ligera

| Hallazgo | Severidad | Dueño | Estado |
|---|---|---|---|
| H-002 Fuente de flujos desalineada del entorno | Alta | revisor-gobierno | Corregido (reimportado, regresión 40/40) |
| H-003 App: Manifiestos y Rutas con variables `new_shared_sharepointonline_<hash>` fuera de la solución | Alta | revisor-gobierno | **Abierto**: requiere Power Apps Studio (volver a ligar a `nut_SRV_DatosManifiestos` / `nut_SRV_DatosRutas`) |
| H-004 Scripts PnP sin guarda de solo DEV | Alta | revisor-gobierno | Corregido |
| H-001 4 flujos auxiliares sin Terminate en Failed (GOB-09) | Media | qa-pruebas | Lote: abierto |
| H-005 Scripts PnP sin try/finally, Disconnect, `#Requires 7.4` | Media | revisor-gobierno | Lote: abierto (scripts alternativos; D-28 construye sin PnP) |
| H-006 D-30 sin el ajuste de nombres | Media | revisor-gobierno | Corregido |
| H-007 `shared_office365ra` en un .pyc | Baja | revisor-gobierno | Descartado (falso positivo; la guarda no permite borrar `__pycache__`) |

Verificación del dueño (revisor-gobierno): H-002 y H-004 **conformes** (git diff sin `nut_SRV_sharepoint/outlook`; regresión 40/40; `lint_pnp.py` sin SP-GUARDA-DEV; salidas en `3-Desarrollo/pruebas/revisiones/verif-H004-*.json`). En `ciclo-qa.json` siguen como «corregido»: `hallazgos.py` solo acepta «verificado» desde el JSON de ronda del revisor, y el permiso para que lo registre fue bloqueado en esta sesión. No se autoverificaron: hay que registrar la verificación en la próxima ronda del revisor. Observación del revisor: la regresión no ejecuta «Recepcion Captura» (arr_Ciudades), que solo se comprobó en la definición importada.

QA cierre-ligero: 28 casos pasan, 0 fallan y 2 quedan pendientes (CP-02.8 y CP-02.9, desde la app). Pasan GOB-01, 02, 04 y 08; GOB-03, 05, 06, 07, 09 y 10 quedan sin evidencia en esta ronda.

### Conformidad de arquitectura (arquitecto-pp)

**Conforme con observaciones.** No hay premium, HTTP, Dataverse ni literales. Las variables `nut_SRV_*` existen en `variables-y-referencias.json` y los catálogos de D-31 cuadran con `data-model.json`.
1. *Media, corregida:* `variables-y-referencias.json` ahora registra el nombre lógico en minúscula de las referencias (`nombre_logico`, D-30).
2. *Alta, abierta (H-003):* las variables de origen de datos de la app (`nut_SRV_DatosSitio`, `nut_SRV_DatosManifiestos`, `nut_SRV_DatosRutas`, `nut_SRV_DatosAuxiliares`) están en la solución (`construir_solucion.py › DATOS_APP`) pero no en `variables-y-referencias.json`. Hay que registrarlas con una decisión antes de volver a ligar la app.
3. *Alta, sin decisión:* falta una D-NN sobre el destino del entorno personal, que se suspende el 2026-12-15 (convertirlo en administrado con el CoE o pasar la solución a NUT-PP-SRV-DEV con `/acelerador-nutresa:empaquetar`).
4. Arrastre que ya cubre D-31: Recepcion Captura en Draft, CA-02.8/02.9, HU-07 y HU-08.

## 5. Pendientes y riesgos

**Pendientes para las HU siguientes**
- HU-08: el dictamen filtra Causales por tipo «Legalización» y activas (CA-13.2 y CA-13.3 en pantalla).
- HU-07: el detalle muestra la razón social del cliente (CA-13.5 en pantalla, D-31).
- CA-02.8 y CA-02.9: probarlos desde la app de captura.
- CA-17.3 y CA-17.4: confirmar la vista «Envíos rechazados por validación» y Atendido/LegalizacionResultante.
- H-003: volver a ligar Manifiestos y Rutas de la app a las variables de origen de datos de la solución.
- Lote: H-001 (Terminate en Failed en los 4 flujos auxiliares) y H-005 (scripts PnP), en la Fase 3 o antes.

**Riesgos**
- **El entorno personal no es administrado: Microsoft lo suspende desde el 2026-12-15 y lo elimina desde el 2027-01-15.** Hay que pedir al CoE convertirlo en administrado o pasar la solución a NUT-PP-SRV-DEV. Hay respaldos en `3-Desarrollo/solucion/empaquetado/`.
- «Flow - Servicios - Recepcion Captura Legalizacion» sigue **apagado** (Draft). La app de captura lo llama para registrar: hay que encenderlo (y revisar por qué quedó así) antes de probar CA-02.8/02.9 y de cualquier prueba de punta a punta.
- H-003: si el paquete se lleva a otro entorno, la app puede quedar sin Manifiestos ni Rutas.
- B-01 (acelerador, dueño del proceso): falta el código del Apps Script de «Legalización Cali» y sus activadores.
- Nada de las hijas 6 a 9 está confirmado en git.

## 6. Pasos manuales para QA

1. Importar la solución no administrada y enlazar las referencias de conexión `nut_srv_sharepoint` y `nut_srv_outlook` (nombre en minúscula, D-30) con conexiones del entorno.
2. Asignar los valores de las variables de entorno `nut_SRV_*` del entorno (sitio, Id de listas, correos de auditores y soporte, grupos por ciudad); nada va literal en los flujos.
3. Encender los cinco flujos, en este orden: Registrar Legalizacion, Configuracion Captura, Recepcion Captura Legalizacion, Prueba Contrato Legalizacion (Aprovisionar Listas solo si se crean las listas). Después de importar, apagar y encender cada flujo para que tome las referencias.
4. Cargar `casos-prueba-flujo.json` en la biblioteca que dispara «Prueba Contrato Legalizacion» y comprobar en la acción Resumen `total = 40, fallidos = 0`.
5. HU-13: repetir las fases A y B con `casos-hu13-a.json` y `casos-hu13-b.json` tras agregar y retirar una ruta, una causal y un tipo de consignación de prueba.
6. Desde la app de captura (cuenta de vehículo sintética): probar CA-02.8 (forzar error en líneas → sin cabecera huérfana) y CA-02.9 (cuenta del vehículo por identidad).
