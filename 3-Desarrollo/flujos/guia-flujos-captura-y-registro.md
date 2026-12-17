# Guía de construcción: flujos de captura y registro

HU-02, HU-03, HU-04, HU-05, HU-06, HU-17 y HU-18. Todo con conectores estándar (D-26). Todas las listas, el sitio, los umbrales y los grupos se leen de variables `nut_SRV_*`; no hay literales.

**Referencia obligatoria:** [reglas_legalizacion.py](../reglas/reglas_legalizacion.py). Para los mismos datos, el flujo debe devolver los mismos errores, totales, diferencias y marcas. Cada caso de [test_reglas_legalizacion.py](../reglas/test_reglas_legalizacion.py) se repite contra el flujo con «Flow - Servicios - Prueba Contrato Legalizacion».

## 1. Flow - Servicios - Recepcion Captura Legalizacion (adaptador)

| # | Acción | Detalle |
|---|---|---|
| 1 | Desencadenador **Power Apps (V2)** | Una entrada de texto `contrato` (el JSON v1.3 completo, comprobantes incluidos). |
| 2 | Componer `CorreoCuenta` | `triggerOutputs()?['headers']?['x-ms-user-email']` **[VERIFICAR en DEV]**. Plan B: `Office 365 Users › Obtener mi perfil (V2)` con la conexión del invocador. |
| 3a | **Cuenta genérica (D-27)** | Mientras dure, las cuentas del grupo de vehículos son genéricas. Si es una por ciudad, el paso 3 da la ciudad. Si es una sola nacional (tiene lectura en todas las carpetas), la ciudad se pasa vacía y el flujo común la toma del manifiesto Celuweb y, si no hay, del conductor. Ver `Contexto` en `reglas_legalizacion.py`. |
| 3 | Resolver la ciudad del vehículo | Por cada ciudad de `nut_SRV_CiudadesHabilitadas`: «Enviar una solicitud HTTP a SharePoint» con `GET _api/web/GetFolderByServerRelativeUrl('<ruta>/Lists/Auxiliares/<Ciudad>')/ListItemAllFields/getusereffectivepermissions(@u)?@u='i%3A0%23.f%7Cmembership%7C<correo>'`. La ciudad es la carpeta donde la cuenta tiene `ViewListItems` (bit 0x1 de `Low`): los grupos de vehículos de cada ciudad solo leen su carpeta (D-22). Ninguna → «Cuenta no autorizada para registrar legalizaciones». Solo usa SharePoint estándar; evita el conector Office 365 Groups, excluido por la DLP. **[VERIFICAR en DEV]** |
| 4 | Ejecutar flujo secundario | «Flow - Servicios - Registrar Legalizacion» con `contrato`, `correoCuenta` y `ciudad`. |
| 5 | Responder a Power Apps | `estado` (REGISTRADA / RECHAZADA / ERROR), `legalizacionId`, `version`, `motivos` (texto con un motivo por línea), `comprobantes` (número). |

Configuración: tiempo de espera de 120 s (límite del flujo secundario) y la política de reintento por omisión.

## 2. Flow - Servicios - Registrar Legalizacion (flujo común, secundario)

Desencadenador manual con las entradas `contrato`, `correoCuenta`, `ciudad` y `canal`. Termina siempre con «Responder a una aplicación de Power Apps o a un flujo».

### 2.1 Alcance «Leer» (en paralelo)
- `Analizar JSON` del contrato con [contrato-legalizacion-v1.3.schema.json](../contrato/contrato-legalizacion-v1.3.schema.json). Quitar `$schema`, `$id` y `pattern`, que el analizador no usa.
- `Obtener elementos` de Auxiliares con el filtro `Documento eq '<cedula>' and Activo eq 1`, en la carpeta de la ciudad, con `Top 1`.
- `Obtener elementos` de Rutas con `Title eq '<ruta>'`.
- `Obtener elementos` de Manifiestos con `Title eq '<manifiesto>'` (D-25).
- Opciones de `TipoConsignacion`: `GET _api/web/lists/getbytitle('LST - Servicios - Legalizacion Lineas')/fields/getbyinternalnameortitle('TipoConsignacion')?$select=Choices`.
- `Obtener elementos` de Legalizaciones con `Manifiesto eq '<m>' and Vigente eq 1` (para HU-06).
- `Obtener elementos` de Legalizaciones con `IdOrigen eq '<id>'`: si ya existe, se devuelve ese resultado sin volver a crear nada (reproceso, CA-02.8).

### 2.2 Alcance «Validar»: errores como arreglos, sin bucles
El patrón es armar cada grupo de errores con **Filtrar matriz** y **Seleccionar**, y unirlos al final. Así el flujo es rápido y cada regla se lee en una sola acción.

Errores generales (un `Componer` con un arreglo y después un filtro de nulos):
```
createArray(
  if(empty(body('Analizar')?['cabecera']?['fechaOperacion']), 'Fecha de operación obligatoria', null),
  if(not(and(equals(length(string(body('Analizar')?['cabecera']?['manifiesto'])), 9),
             isInt(body('Analizar')?['cabecera']?['manifiesto']))), 'El manifiesto debe tener 9 dígitos', null),
  if(equals(length(body('Aux')?['value']), 0), 'Cédula no corresponde a un auxiliar activo', null),
  ...
)
```
El mensaje de cada regla está en la función equivalente de `reglas_legalizacion.py`. Los textos deben ser **idénticos**.

Errores por fila, con un par de acciones por tipo. Ejemplo para devoluciones:
- `Filtrar matriz` sobre `detalles`, con `@and(equals(item()?['tipoLinea'],'DEVOLUCION'), or(empty(item()?['codigoCliente']), not(contains(createArray('BUENO','MAL'), item()?['estadoMercancia'])), lessOrEquals(float(coalesce(item()?['valor'],0)),0)))`.
- `Seleccionar` → `concat('DEVOLUCION fila ', item()?['numeroFila'], ': revisar código de cliente, estado de mercancía y valor')`.

Si se quiere el mensaje exacto por campo, como en la referencia, se usa un filtro por condición; es más largo pero se copia y pega por tipo.

Unión: `union(outputs('ErroresGenerales'), body('SelDevolucion'), body('SelConsignacion'), ...)`. Si `length(...) > 0`, se ejecuta el alcance **Rechazar** (2.5).

### 2.3 Alcance «Calcular»: balances (HU-05)
- `Seleccionar` el valor efectivo de cada fila de contado: en EFECTIVO es `mul(denominacion, cantidad)`; en SOBRANTE_DINERO es `mul(valor, -1)`; en los demás tipos que suman es `valor`.
- Suma sin bucles: `xpath(xml(json(concat('{"r":{"v":', string(body('SelContado')), '}}'))), 'sum(/r/v)')`. Si el arreglo está vacío, se usa 0.
- Diferencia = total − valor de manifiesto. Resultado: `if(equals(dif,0),'CUADRADO',if(greater(dif,0),'SOBRA','FALTA'))`.
- Fuera de tolerancia: `greater(abs(dif), variables('nut_SRV_ToleranciaCOP'))`. `abs` no existe en Power Automate: usar `max(dif, mul(dif,-1))`.

### 2.4 Alcance «Registrar» (Try) + «Compensar» (Catch)
1. **Versión (HU-06):** si existe una vigente RECHAZADA, versión = anterior + 1, `RegistroOrigen` = el de la v1 y `RegistroAnterior` = el Id anterior. Si existe una vigente PENDIENTE o APROBADA, se marca `PosibleDuplicado = Sí`.
2. **Cabecera en la carpeta de la ciudad:** «Enviar una solicitud HTTP a SharePoint» con `POST _api/web/lists/getbytitle('<lista>')/AddValidateUpdateItemUsingPath`, cuerpo `listItemCreateInfo.FolderPath.DecodedUrl = <sitio>/Lists/Legalizaciones/<Ciudad>` y `formValues` con los campos calculados. La acción «Crear elemento» no permite elegir la carpeta. **[VERIFICAR en DEV]**
3. **Líneas:** «Aplicar a cada uno» sobre las líneas calculadas con simultaneidad 10, por el mismo método y en la carpeta de la ciudad. `IdOrigen` = `<idOrigen>-<TipoLinea>-<fila>`.
4. **Comprobantes (HU-18):** en las líneas con comprobante, «Agregar datos adjuntos» (SharePoint estándar) con `base64ToBinary(item()?['comprobante']?['contenidoBase64'])`. Nombre del archivo (D-27): `<manifiesto>_<placa>_<cédula>_<tipo>_<fila>.<ext>`, igual que `NombreComprobante` en la referencia.
5. **Vigencia:** la versión anterior pasa a `Vigente = No`.
6. **Manifiesto:** `Legalizado = Sí` en Manifiestos (D-25).
7. **Bitácora:** eventos `ENVIO_RECIBIDO` y `REGISTRO` (o `NUEVA_VERSION`) en Líneas con `TipoLinea = EVENTO`.
- **Catch** (se ejecuta si el Try falla o agota el tiempo): borra la cabecera y las líneas creadas con ese `IdOrigen`, escribe el evento `ERROR_PROCESO`, avisa a `nut_SRV_CorreoSoporte` y responde ERROR. Nunca queda una cabecera sin líneas (CA-02.8).

### 2.5 Alcance «Rechazar» (HU-17)
- Evento `ENVIO_RECHAZADO_VALIDACION` en Líneas, sin Legalización, con Manifiesto, `IdOrigenEnvio`, `MotivosValidacion` (`join(errores, decodeUriComponent('%0A'))`) y la ciudad.
- Aviso al grupo de auditores de la ciudad (HU-17; Outlook estándar).
- Respuesta RECHAZADA con los motivos, que la app muestra por pestaña y fila (CA-01.8).

## 3. Flow - Servicios - Prueba Contrato Legalizacion
Desencadenador manual con la entrada `contrato` (texto). Llama al flujo común con `canal = PRUEBA_CONTRATO` y una ciudad fija de prueba. Sirve para correr los casos de prueba sin teléfono. Se elimina antes de QA.

## 4. Orden de construcción y prueba
1. El adaptador y el flujo común **solo con datos generales** (HU-02). Probar con el ejemplo y con los casos de `HU02DatosGenerales`.
2. Agregar contado (HU-03) y crédito (HU-04): casos `HU03Contado` y `HU04Credito`.
3. Agregar balances (HU-05): casos `HU05Balances`. Los valores deben coincidir al peso.
4. Agregar comprobantes (HU-18) y la precarga Celuweb (D-25): casos `HU18Comprobantes` y `D25Celuweb`.
5. Agregar versiones (HU-06) y rechazos (HU-17).
