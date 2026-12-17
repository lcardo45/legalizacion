<!-- Generado por dividir_hu.py desde hu/HU-xx.md: no editar (edite hu/HU-xx.md y vuelva a consolidar) -->

# Historias de usuario — SD-2026-0015 · Liquidador y Legalización de Caja - Cali

## HU-01 · Capturar la legalización en la app de lienzo con la cuenta del vehículo
**Como** conductor (auxiliar de distribución) **quiero** diligenciar la legalización en la app del teléfono del vehículo, eligiéndome de la lista de conductores, **para** entregar los datos de mi manifiesto con el balance a la vista y que queden registrados a mi nombre.
- Prioridad: Alta · Tamaño: L · Componente: App
- Origen en Google: Portal «Legalización 2.0» (Apps Script, proyecto 1): pantalla «Ingresar Legalización» de cliente.html (datos del manifiesto, pestañas 1 a 5, «Agregar», balance CUADRADO/SOBRA/FALTA, borradores) y guardarLegalizacion; Definición v1.4 §1, §3, §4 y §5
- Dependencias: HU-02, HU-12, HU-13
### Precondiciones
- Decisión del dueño del proceso (2026-11-24, sesión 2): la captura se hace en una app de lienzo, no en el formulario de varias páginas; cada teléfono corporativo asignado a un vehículo tiene una cuenta corporativa propia con licencia (D-19, D-20).
- Las cuentas de vehículo pertenecen al grupo de seguridad de vehículos (variable nut_SRV_GrupoVehiculos) y solo tienen la app de captura.
- El contrato de datos con el flujo común (HU-02) está definido y versionado antes de construir la app.
- Alcance nacional (sesión 3, 2026-11-25): la app es la misma para Bogotá, Medellín, Pereira, Cartagena, Barranquilla y Cali; la ciudad sale del grupo de vehículos de la cuenta (D-22).
### Criterios de aceptación
- CA-01.1 · Dado un teléfono con la cuenta del vehículo, cuando el usuario abre la app, entonces la app inicia con esa cuenta corporativa y muestra la captura; si la cuenta no pertenece al grupo de vehículos, la app muestra «Esta cuenta no está habilitada para registrar legalizaciones.» y no deja capturar.
- CA-01.2 · Dado la pantalla de datos del manifiesto, cuando el conductor elige su nombre, entonces lo selecciona de la lista de auxiliares activos de LST - Servicios - Auxiliares, que muestra nombre y cédula y permite buscar por cualquiera de los dos; el nombre y la cédula no se escriben a mano y quedan en el registro junto con la cuenta del vehículo (VAL-GEN-003).
- CA-01.3 · Dado la pantalla de datos del manifiesto, cuando el conductor la completa, entonces se le piden fecha de operación (por omisión hoy), manifiesto, ruta (lista de rutas autorizadas), tipo de ruta (CONTADO / MIXTA o CRÉDITO EXCLUSIVA), «¿Se entregaron pedidos a crédito en esta ruta?» solo en CONTADO, y el valor de manifiesto de contado, de crédito o ambos según el caso, con los nombres de campo del portal actual (VAL-GEN-001 a VAL-GEN-008; RN-03).
- CA-01.4 · Dado el tipo de ruta, cuando el conductor avanza, entonces ve las pestañas del portal actual: en CONTADO «1. Efectivo», «2. Devoluciones/Ret.», «3. Transacciones», «4. Faltantes & Obs.» y «5. Sobrantes» (más «6. Créditos» si hubo pedidos a crédito), y en CRÉDITO EXCLUSIVA «1. Control Créditos», «2. Dev. Crédito», «3. Desasignados», «4. Faltantes Crédito» y «5. Sobrantes Mercancía»; cada tabla tiene el botón «Agregar» para sumar filas con los campos de la Definición v1.4 §4 y §5, incluida la factura en intercompañía, y debajo de cada tabla un subtotal que se actualiza al digitar (en efectivo: subtotal de billetes, de monedas y total; en sobrantes de mercancía, total de unidades) (VAL-DCE-002, VAL-NCR-002).
- CA-01.5 · Dado que el conductor diligencia valores, cuando cambia cualquier cifra, entonces la app muestra en vivo el total declarado, la diferencia y la etiqueta «CUADRADO», «SOBRA DINERO» o «FALTA DINERO» con las reglas del portal actual; es una vista previa y el resultado oficial lo calcula el flujo común (HU-05).
- CA-01.6 · Dado una fila incompleta (código sin valor o valor sin código) o un campo obligatorio vacío, cuando el conductor intenta enviar, entonces la app no envía, señala la pestaña y la fila con el error y conserva todo lo diligenciado (VAL-REG-004).
- CA-01.7 · Dado una legalización a medias, cuando el conductor elige «Guardar borrador» con un manifiesto de 9 dígitos, entonces se guarda solo en el teléfono, sin LegalizacionId ni estado; «Abrir borrador» restaura la cabecera y todas las tablas, y «Borrar todo y reiniciar» solo afecta la copia local (VAL-BOR-001 a VAL-BOR-006).
- CA-01.8 · Dado que el conductor envía, cuando la app invoca el flujo común con el contrato de datos (VersionContrato e IdOrigen generado en la app), entonces la app no escribe en las listas y muestra la respuesta del flujo: «Legalización registrada · manifiesto N · versión V» y limpia el borrador, o los motivos del rechazo con la pestaña y la fila de cada uno, conservando los datos para corregir (HU-02, HU-17).
- CA-01.9 · Dado que el conductor va a enviar, cuando abre el resumen final, entonces lee el aviso de tratamiento de datos personales conforme a la Ley 1581 de 2012 y no puede enviar sin marcar que lo leyó; si no hay conexión, la app lo informa y le ofrece guardar el borrador para enviar después.
- CA-01.10 · Dado que la cuenta del vehículo pertenece al grupo de vehículos de una ciudad, cuando el conductor abre la app, entonces la app muestra esa ciudad en el encabezado y ofrece solo los conductores activos y las rutas de esa ciudad; la ciudad no la elige ni la escribe el conductor (D-22).
- CA-01.11 · Dado la pestaña «3. Transacciones» o «1. Control Créditos», cuando el conductor registra una consignación o un pago, entonces la fila ofrece «Adjuntar comprobante» según HU-18.
### Requisitos de gobierno
- RG-01.1 · App de lienzo con conectores estándar (SharePoint y Power Automate); sin conectores de Google, personalizados ni premium.
- RG-01.2 · Sitio, listas, grupo de vehículos y número máximo de filas en variables de entorno nut_SRV_, nunca literales.
- RG-01.3 · La app solo lee las listas Auxiliares (activos) y Rutas para los selectores; no lee Legalizaciones ni Líneas y no escribe en ninguna lista: registra el flujo común.
- RG-01.4 · El borrador vive solo en el almacenamiento local de la app en el teléfono y se borra al registrar o al reiniciar.
- RG-01.5 · Aviso de tratamiento de datos personales (Ley 1581 de 2012) antes del envío.
- RG-01.6 · Cuenta por vehículo con licencia propia, MFA y acceso condicional en el teléfono corporativo según la decisión de Seguridad (D-20); la app se comparte solo con el grupo de vehículos.
- RG-01.7 · En DEV solo se prueba con datos sintéticos; sin cédulas reales.
### Observaciones
- **Por confirmar:** el valor de nut_SRV_MaxFilasDetalle por tipo de detalle; ya no lo limita el canal, es solo un tope técnico de seguridad que se fija desde el histórico de 3.782 filas (dueño del proceso).
- **Por confirmar:** tipos de documento de los auxiliares externos (cédula de extranjería, PPT o pasaporte pueden ser alfanuméricos); si aplica, se usa TipoDocumento (dueño del proceso).
- **Por confirmar:** licencia, MFA, acceso condicional y uso compartido de la cuenta por vehículo (D-20; lo confirma Seguridad de la información o el Arquitecto del CoE, nunca Claude).
- Cambio de la sesión 2 (2026-11-24): desaparecen las desviaciones S-05 (borrador local) y la ausencia de cálculo en vivo del formulario temporal; la ruta v2 con Power Pages (D-16) queda sustituida por esta app.
- Sin trabajo sin conexión: si no hay señal, el borrador local evita perder lo diligenciado, pero el envío requiere conexión.
- Cambio de la sesión 3 (2026-11-25): alcance nacional (D-22) y adjunto de comprobantes de pago (D-23, HU-18). El dominio de las cuentas de vehículo no está definido (D-20): no cambia la app.

## HU-02 · Validar datos generales y registrar la legalización en el flujo común
**Como** auditor de control **quiero** que un flujo común valide los datos generales y cree un único registro PENDIENTE **para** recibir solo legalizaciones íntegras y trazables.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: guardarLegalizacion y «Validaciones al guardar» (Código.gs, proyecto 1); hoja Legalización Cali › Historial_Legalizaciones; Catálogo v1.2 §1 y §6
- Dependencias: HU-12, HU-13
### Precondiciones
- Listas LST - Servicios - Legalizaciones, Legalizacion Lineas, Auxiliares y Rutas creadas en DEV con datos sintéticos.
- Contrato de datos de la app de captura (HU-01) acordado.
- La app de captura invoca el flujo común (desencadenador de Power Apps); el flujo escribe con la conexión de servicio resuelta por referencia de conexión.
### Criterios de aceptación
- CA-02.1 · Dado un envío sin fecha de operación o con manifiesto que no sea un entero de exactamente 9 dígitos, cuando el flujo lo procesa, entonces no crea registro, LegalizacionId ni estado PENDIENTE y el envío queda registrado según HU-17 con el motivo «Fecha de operación obligatoria» o «El manifiesto debe tener 9 dígitos» (VAL-GEN-001, VAL-GEN-002, VAL-BOR-002; RN-14).
- CA-02.2 · Dado un envío cuyo conductor elegido tiene una cédula que no es un entero, no existe en el personal activo de LST - Servicios - Auxiliares o fue inactivado después de abrir la app, cuando el flujo lo procesa, entonces rechaza el envío con el motivo «Cédula no corresponde a un auxiliar activo» y no crea registro (VAL-GEN-003; RN-07, RN-27).
- CA-02.3 · Dado un envío con una ruta que no existe en la lista de rutas autorizadas, cuando el flujo lo procesa, entonces rechaza el envío con el motivo «Ruta no autorizada» (VAL-GEN-004).
- CA-02.4 · Dado un envío con tipo de ruta distinto de CONTADO o CREDITO, o con crédito mixto SI en una ruta CREDITO, cuando el flujo lo procesa, entonces rechaza el envío con el motivo «Tipo de ruta no válido» (VAL-GEN-005, VAL-GEN-006; RN-01, RN-02).
- CA-02.5 · Dado un envío CONTADO con valor de manifiesto contado menor o igual a 0, o un envío CREDITO o CONTADO mixto con valor de manifiesto crédito menor que 0 o vacío, cuando el flujo lo procesa, entonces lo rechaza; un valor de manifiesto crédito igual a 0 se acepta (VAL-GEN-007, VAL-GEN-008; RN-05).
- CA-02.6 · Dado un envío válido con las observaciones vacías, cuando el flujo lo procesa, entonces las acepta como opcionales y las guarda independientes del comentario del auditor (VAL-GEN-009; RN-26).
- CA-02.7 · Dado un envío que cumple todas las validaciones bloqueantes, cuando el flujo lo registra, entonces crea una fila en Legalizaciones con un único LegalizacionId, Estado PENDIENTE, AuditorId, FechaValidacion y ComentarioAuditor vacíos, la ciudad y la operación del registro (D-22) y todas sus líneas en Legalizacion Lineas (VAL-REG-001, VAL-REG-002, VAL-REG-003, VAL-REG-005; RN-09, RN-25).
- CA-02.8 · Dado que falla una validación bloqueante o la creación de las líneas, cuando el flujo termina con error, entonces no queda cabecera sin líneas ni LegalizacionId asignado, el envío se reprocesa sin duplicar (el identificador del envío generado por la app es único en la columna IdOrigen) y el error queda en el historial de ejecuciones y en la bitácora de auditoría (HU-17) (VAL-REG-004; salvo la tolerancia, ver HU-05).
- CA-02.9 · Dado un envío de la app de captura, cuando el flujo lo registra, entonces guarda la cuenta del vehículo tomada de la identidad de quien invocó el flujo (no de un dato enviado por la app) y el conductor elegido (cédula, nombre y vínculo a Auxiliares); si la cuenta no pertenece al grupo de vehículos, rechaza el envío con el motivo «Cuenta no autorizada para registrar legalizaciones» (D-20).
- CA-02.10 · Dado un envío de la app de captura, cuando el flujo lo procesa, entonces toma la ciudad del grupo de vehículos de la cuenta que invocó el flujo, la guarda en la cabecera y en todas sus líneas, y rechaza el envío con el motivo «El conductor no pertenece a la ciudad del vehículo» si la ciudad del conductor elegido en Auxiliares es otra, «Ruta no autorizada para la ciudad» si la ruta es de otra ciudad, o «La ciudad aún no está habilitada» si la ciudad no está en nut_SRV_CiudadesHabilitadas; las reglas de validación son las mismas en todas las ciudades (D-22).
### Requisitos de gobierno
- RG-02.1 · El flujo escribe con una cuenta de conexión de servicio; las cuentas de vehículo no tienen acceso de escritura a las listas.
- RG-02.2 · Identificadores de listas, sitio, grupos por ciudad y ciudades habilitadas en variables nut_SRV_; sin literales.
- RG-02.6 · El flujo escribe la cabecera y las líneas en la carpeta de la ciudad, que tiene los permisos de los grupos de esa ciudad (D-22).
- RG-02.3 · Manejo de errores y reproceso en el flujo (alcance de error, sin reintentos infinitos).
- RG-02.4 · - Concurrencia controlada: un envío por IdOrigen; sin duplicados por reproceso.
- RG-02.5 · La lista Auxiliares contiene solo auxiliares de distribución; ninguna cédula que no esté activa en ella se registra.
### Observaciones
- **Por confirmar:** qué ciudad sale primero y en qué orden se habilitan las demás en nut_SRV_CiudadesHabilitadas (dueño del proceso; por omisión Cali, D-24).
- **Por confirmar:** códigos de operación de cada ciudad, que se guardan como dato de Auxiliares y Rutas (dueño del proceso).
- Todo envío que la validación rechaza se registra y se avisa al grupo de auditores (HU-17); el conductor ve los motivos en la app al instante (CA-01.8).
- Resuelto en la sesión 2: el conductor se elige de la lista (nombre y cédula juntos), por lo que ya no hay que cruzar un nombre escrito con la cédula.

## HU-03 · Validar los componentes de contado y las novedades
**Como** auditor de control **quiero** que cada fila de efectivo, devoluciones, consignaciones y demás detalles de contado se valide al registrar **para** revisar legalizaciones completas y consistentes.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: Validaciones al guardar y reglas de cálculo (resumen-codigo.md, proyecto 1); Catálogo v1.2 §2, §3 y §5; Definición v1.4 §4 y §5.1
- Dependencias: HU-02
### Precondiciones
- HU-02 construida: el flujo común recibe y registra la cabecera.
- Catálogo de tipos de consignación disponible (HU-13).
### Criterios de aceptación
- CA-03.1 · Dado un detalle de efectivo, cuando la denominación no es una de los billetes $100.000, $50.000, $20.000, $10.000, $5.000, $2.000, $1.000 o las monedas $1.000, $500, $200, $100, $50, o la cantidad es decimal o negativa, entonces el flujo rechaza el envío; con cantidad 0 o mayor el valor total de la fila es denominación por cantidad calculado por el flujo (VAL-EFE-001, VAL-EFE-002, VAL-EFE-003; RN-01, RN-23).
- CA-03.2 · Dado un detalle de devolución o de consignación, cuando falta el código de cliente, el estado de mercancía (solo BUENO o MAL), el tipo de consignación del maestro o el valor es menor o igual a 0, entonces el flujo rechaza el envío indicando el tipo de detalle y el número de fila (VAL-DEV-001 a VAL-DEV-003, VAL-CON-001 a VAL-CON-003; RN-24).
- CA-03.3 · Dado un detalle de retención, nota crédito o desasignado de contado, cuando falta el código de cliente, el valor es menor o igual a 0 o, en nota crédito, falta la factura, entonces el flujo rechaza el envío (VAL-RET-001, VAL-RET-002, VAL-NCR-001 a VAL-NCR-003, VAL-DES-001, VAL-DES-002; RN-17).
- CA-03.4 · Dado un detalle de faltante SK o de sobrante de dinero, cuando falta el código de cliente, el número SK (faltante), la factura (sobrante) o el valor es menor o igual a 0, entonces el flujo rechaza el envío; el sobrante de dinero queda marcado para restar al balance (VAL-FSK-001 a VAL-FSK-003, VAL-SDI-001 a VAL-SDI-003).
- CA-03.5 · Dado un detalle de intercompañía o salida varia, cuando falta el cliente, la factura o el valor es menor o igual a 0, entonces el flujo rechaza el envío; si es válido conserva la factura y queda marcado para sumar al balance de contado (VAL-DCE-001 a VAL-DCE-003; RN-16).
- CA-03.6 · Dado un envío con componente de contado, cuando la respuesta del control $10M falta, entonces el flujo lo rechaza; cuando es SI sin detalle, o con un detalle sin código, sin nombre de cliente o con monto menor que el umbral de la variable nut_SRV_UmbralControlEfectivoCOP, entonces lo rechaza; cuando es NO no exige detalle y registra; el control no modifica ningún balance (VAL-10M-001 a VAL-10M-007; RN-15).
- CA-03.7 · Dado un sobrante de mercancía, cuando falta la referencia o la cantidad no es entera, entonces el flujo rechaza el envío con un mensaje que nombra la fila afectada sin fallar la ejecución; la observación es opcional, no se pide cliente y el sobrante no cambia el balance de contado ni el de crédito (VAL-SME-001 a VAL-SME-004; RN-18).
- CA-03.8 · Dado un envío con varias filas inválidas, cuando el flujo lo rechaza, entonces el motivo registrado lista todas las filas con su tipo de detalle y número, de modo que quien lo revise pueda corregir en un solo intento.
### Requisitos de gobierno
- RG-03.1 · Los valores se tratan como numéricos con dos decimales como máximo y moneda COP; sin datos reales en DEV.
- RG-03.2 · Los tipos de detalle se registran en Legalizacion Lineas con TipoLinea y AfectaBalance.
- RG-03.3 · - Reglas de validación centralizadas en el flujo común (una sola fuente), no en la app de captura (la app solo muestra una vista previa).
- RG-03.4 · El umbral del control de efectivo va en la variable nut_SRV_UmbralControlEfectivoCOP (10.000.000 COP en el origen), no literal.
### Observaciones
- **Por confirmar:** si el código de cliente debe existir en LST - Servicios - Clientes; el sitio regional tiene 12 clientes frente a unos 1.300 del origen (carga con el dueño de la lista, ver HU-13).
- **Por confirmar:** si el control $10M aplica también al componente de contado de una ruta mixta (se asume que sí porque tiene componente contado; en ruta CREDITO no aplica, RN-07).

## HU-04 · Validar los componentes de crédito
**Como** auditor de control **quiero** que los cinco componentes de crédito se validen con los mismos campos en rutas de crédito y mixtas **para** que el balance de crédito sea confiable.
- Prioridad: Alta · Tamaño: M · Componente: Flujo
- Origen en Google: Reglas de cálculo de crédito (resumen-codigo.md, proyecto 1); Catálogo v1.2 §4; Definición v1.4 §3 y §5
- Dependencias: HU-02
### Precondiciones
- HU-02 construida.
- Catálogo de TipoComponente con los cinco valores y su efecto en el balance (Modelo físico v1.2 §3.1).
### Criterios de aceptación
- CA-04.1 · Dado una fila de crédito, cuando el TipoComponente no es CREDITO_SOPORTADO, DEVOLUCION_CREDITO_MALA, DEVOLUCION_CREDITO_BUENA, DESASIGNADO_CREDITO o FALTANTE_CREDITO, entonces el flujo rechaza el envío (VAL-CRE-001; RN-19).
- CA-04.2 · Dado una fila de crédito, cuando falta el código de cliente o el número de factura de referencia, entonces el flujo rechaza el envío indicando la fila (VAL-CRE-002, VAL-CRE-003; RN-04).
- CA-04.3 · Dado una fila de crédito con valor negativo, cuando el flujo la valida, entonces la rechaza; con valor 0 la acepta como registro documental válido (VAL-CRE-004; RN-05, RN-19).
- CA-04.4 · Dado una fila CREDITO_SOPORTADO, DEVOLUCION_CREDITO_BUENA o DESASIGNADO_CREDITO, cuando se registra, entonces AfectaBalance es Sí; en DEVOLUCION_CREDITO_MALA y FALTANTE_CREDITO es No y la fila se conserva solo como trazabilidad (VAL-CRE-005, VAL-CRE-006; RN-03).
- CA-04.5 · Dado una ruta CREDITO o una ruta CONTADO con crédito mixto SI, cuando se validan los componentes, entonces ambas usan los mismos cinco tipos y los mismos campos (RN-03; Definición v1.4 §3).
- CA-04.6 · Dado una ruta CONTADO con crédito mixto NO que trae filas de crédito, cuando el flujo la procesa, entonces rechaza el envío con el motivo «La ruta no tiene crédito habilitado» (Definición v1.4 §3).
### Requisitos de gobierno
- RG-04.1 · Lista de líneas única con TipoLinea y AfectaBalance (consolidación del modelo físico, riesgo R-09).
- RG-04.2 · Valores monetarios en COP; sin datos reales en DEV.
### Observaciones
- **Por confirmar:** si la factura de referencia de crédito se valida contra un maestro de facturas; no existe maestro en el origen y se asume solo obligatoriedad.

## HU-05 · Calcular los balances y aplicar la tolerancia de más o menos mil pesos
**Como** auditor de control **quiero** que el flujo calcule los balances de contado y de crédito y marque las diferencias fuera de tolerancia **para** revisar primero lo que no cuadra.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: Reglas de cálculo y obtenerTodosManifiestos (resumen-codigo.md, proyecto 1); Definición v1.4 §6; Catálogo v1.2 §6
- Dependencias: HU-03, HU-04
### Precondiciones
- HU-03 y HU-04 construidas.
- Supuesto S-04 vigente: la app de captura muestra el balance en vivo antes de enviar (CA-01.5) y el flujo aplica la tolerancia oficial al registrar.
### Criterios de aceptación
- CA-05.1 · Dado un envío de contado con efectivo $1.000.000, consignaciones $500.000, retenciones $50.000 y sobrantes de dinero $30.000, cuando el flujo calcula, entonces TotalLegalizadoContado es $1.520.000, es decir efectivo más devoluciones, consignaciones, desasignados, notas crédito, retenciones, faltantes SK e intercompañía menos sobrantes de dinero (VAL-BAL-001; RN-02).
- CA-05.2 · Dado un envío de crédito con CREDITO_SOPORTADO $800.000, DEVOLUCION_CREDITO_BUENA $100.000, DESASIGNADO_CREDITO $50.000, DEVOLUCION_CREDITO_MALA $30.000 y FALTANTE_CREDITO $20.000, cuando el flujo calcula, entonces TotalLegalizadoCredito es $950.000 sin sumar los dos informativos (VAL-BAL-002; RN-03).
- CA-05.3 · Dado la diferencia de cada balance como total menos valor de manifiesto, cuando se evalúa su signo, entonces el resultado es CUADRADO si es 0, SOBRA si es mayor que 0 y FALTA si es menor que 0, y se guardan Total, Diferencia y Resultado de cada balance en la cabecera (VAL-BAL-003; RN-04).
- CA-05.4 · Dado una diferencia de -$1.000 o de $1.000, cuando el flujo evalúa la tolerancia, entonces el registro queda permitido sin marca; con -$1.001 o $1.001 queda marcado «Fuera de tolerancia» (VAL-BAL-004, VAL-BAL-005; RN-04).
- CA-05.5 · Dado un envío fuera de tolerancia, cuando el flujo lo registra, entonces queda PENDIENTE con la marca «Fuera de tolerancia» visible en la bandeja y no se bloquea el registro; la app ya le mostró al conductor «SOBRA DINERO» o «FALTA DINERO» antes de enviar (S-04).
- CA-05.6 · Dado una ruta mixta, cuando el flujo evalúa los dos balances, entonces cada uno se compara con su propio valor de manifiesto y se marca «Fuera de tolerancia» si cualquiera de los dos supera ±$1.000 (VAL-BAL-006).
- CA-05.7 · Dado un envío con un valor de manifiesto de contado igual a la suma exacta de sus componentes, cuando se calcula, entonces la diferencia es $0 y el resultado es CUADRADO, sin marca.
### Requisitos de gobierno
- RG-05.1 · Cálculos oficiales en el flujo con expresiones documentadas; el cálculo de la app de captura es solo vista previa con las mismas reglas.
- RG-05.2 · El umbral de tolerancia (1.000) va en la variable nut_SRV_ToleranciaCOP, no literal.
- RG-05.3 · La marca «Fuera de tolerancia» queda en una columna de la cabecera para el tablero (HU-11).
### Observaciones
- **Por confirmar:** desviación S-04 respecto de VAL-BAL-004 y VAL-REG-004: con la app de captura ya es posible bloquear el envío fuera de tolerancia; se mantiene registrar con marca, como el portal actual, salvo que el dueño del proceso pida el bloqueo en C1-HU.
- **Por confirmar:** si un registro fuera de tolerancia puede aprobarse o solo rechazarse; S-04 dice que el auditor lo rechaza con motivo (ver HU-08).

## HU-06 · Versionar la legalización tras un rechazo
**Como** auxiliar de distribución **quiero** corregir un manifiesto rechazado enviándolo de nuevo **para** que la corrección quede como una versión nueva sin borrar la anterior.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: buscarLegalizacionPorManifiesto y guardarLegalizacion (Código.gs, proyecto 1: cada guardado era una fila nueva y la búsqueda devolvía la última); Resumen ejecutivo §2 y §7
- Dependencias: HU-02, HU-08
### Precondiciones
- Columnas de versionamiento en Legalizaciones: Version, RegistroOrigen, RegistroAnterior y Vigente.
- Decisión Q-11 (2026-11-23): el versionamiento entra en la primera versión y una corrección nunca reemplaza el registro anterior.
### Criterios de aceptación
- CA-06.1 · Dado un manifiesto sin registros previos, cuando el flujo lo registra, entonces la versión es 1, Vigente es Sí, RegistroOrigen es su propio LegalizacionId y RegistroAnterior queda vacío (RN-11).
- CA-06.2 · Dado que la versión vigente de un manifiesto está RECHAZADO, cuando llega un envío válido con el mismo manifiesto, entonces el flujo crea un registro nuevo PENDIENTE con versión n+1, RegistroOrigen igual al de la versión 1, RegistroAnterior igual al LegalizacionId rechazado y Vigente Sí (RN-11, RN-14).
- CA-06.3 · Dado que se crea la nueva versión, cuando el flujo termina, entonces la versión anterior pasa a Vigente No y conserva sin cambios estado, auditor, fecha de validación, motivo y comentario (RN-11, RN-12).
- CA-06.4 · Dado cualquier manifiesto con varias versiones, cuando se consulta la lista, entonces exactamente una versión tiene Vigente Sí.
- CA-06.5 · Dado que la versión vigente de un manifiesto está PENDIENTE o APROBADO, cuando llega un envío válido con el mismo manifiesto, entonces el flujo no lo descarta: registra una versión nueva PENDIENTE marcada «Posible duplicado», con Vigente No y sin cambiar la anterior, y el auditor rechaza la que no corresponda (R-05, R-10).
- CA-06.6 · Dado dos envíos simultáneos del mismo manifiesto rechazado, cuando el flujo los procesa, entonces uno crea la versión n+1 vigente y el otro se registra como versión n+2 marcada «Posible duplicado», sin repetir número de versión.
- CA-06.7 · Dado una versión vigente rechazada con el motivo «Envío no válido o suplantación» y otra versión PENDIENTE marcada «Posible duplicado» del mismo manifiesto, cuando se confirma el rechazo, entonces la versión marcada pasa a Vigente Sí y el manifiesto queda libre para el envío legítimo.
- CA-06.8 · Dado un envío rechazado por quedar fuera de tolerancia, cuando el auxiliar corrige y reenvía, entonces la corrección entra como nueva versión vinculada (S-04).
### Requisitos de gobierno
- RG-06.1 · El manifiesto no es único en Legalizaciones; la unicidad se controla por manifiesto y versión desde el flujo, no con una restricción de columna.
- RG-06.2 · Control de concurrencia en el flujo al crear la versión (un solo procesamiento por manifiesto a la vez).
- RG-06.3 · Ninguna acción del flujo modifica o borra un registro dictaminado, salvo la columna Vigente.
### Observaciones
- **Por confirmar:** CA-06.5 y CA-06.8 (versión marcada «Posible duplicado» y traspaso de la vigencia) son propuesta del analista según H-02 del dictamen; el dueño del proceso las ratifica en C1-HU.
- El conductor ve en la app de captura el resultado del registro; el rechazo del auditor se lo comunica el auditor o el auxiliar de información (HU-16).
- **Por confirmar:** si el número de manifiesto es único en todo el país; si dos ciudades pueden repetirlo, la versión se identifica por manifiesto y ciudad (D-22; dueño del proceso).
- Sesión 3 (2026-11-25): los comprobantes de pago se adjuntan de nuevo en la versión corregida; la versión rechazada conserva los suyos (HU-18).

## HU-07 · Revisar la bandeja de pendientes y el detalle completo
**Como** auditor de control **quiero** ver las legalizaciones pendientes con su detalle completo **para** validar físicamente los soportes antes de dictaminar.
- Prioridad: Alta · Tamaño: M · Componente: App
- Origen en Google: Módulo de Validación (Apps Script, proyecto 2: IndexInventarios.html, getManifiestosConNovedad, getHistorialAprobados) y registrarAprobacionInventario; Catálogo v1.2 VAL-AUD-005
- Dependencias: HU-02, HU-05, HU-17
### Precondiciones
- Auditores de control con cuenta corporativa en el grupo de seguridad de auditores.
- Legalizaciones en estado PENDIENTE con datos sintéticos en DEV.
### Criterios de aceptación
- CA-07.1 · Dado un auditor autenticado, cuando abre la bandeja, entonces ve solo las versiones vigentes en estado PENDIENTE, ordenadas de la más antigua a la más reciente por fecha de creación, con manifiesto, versión, fecha de operación, ruta, auxiliar, tipo de ruta, diferencia de contado, diferencia de crédito y marca «Fuera de tolerancia» cuando aplica.
- CA-07.2 · Dado que hay legalizaciones con la marca «Fuera de tolerancia», cuando el auditor filtra por esa marca, entonces la bandeja muestra solo esas legalizaciones.
- CA-07.3 · Dado una legalización de la bandeja, cuando el auditor abre el detalle, entonces ve la cabecera con el conductor elegido (nombre y cédula) y la cuenta del vehículo que registró, los balances de contado y de crédito con su etiqueta, y todas las filas de cada componente registrado: efectivo, devoluciones, consignaciones, retenciones, notas crédito, desasignados, faltantes SK, sobrantes de dinero, intercompañía, control $10M, crédito y sobrante de mercancía (VAL-AUD-005).
- CA-07.4 · Dado que no hay legalizaciones pendientes, cuando el auditor abre la bandeja, entonces ve el mensaje «No hay legalizaciones pendientes.».
- CA-07.5 · Dado un usuario que no pertenece al grupo de auditores, cuando intenta abrir la bandeja, entonces no ve la opción y no accede a la información de la lista.
- CA-07.6 · Dado una legalización que acaba de ser dictaminada, cuando el auditor actualiza la bandeja, entonces ya no aparece en ella.
- CA-07.7 · Dado una legalización con la respuesta del control $10M, cuando el auditor ve la bandeja o el detalle, entonces la respuesta SI o NO aparece destacada y, si es SI, el detalle muestra código, nombre y monto de cada cliente (VAL-10M-002; RN-15).
- CA-07.8 · Dado envíos rechazados por la validación, cuando el auditor abre la sección «Envíos rechazados por validación», entonces ve en solo lectura la fecha, el manifiesto, el motivo de cada error y si ya fue atendido, para informar al auxiliar (HU-17).
- CA-07.9 · Dado la decisión del dueño del proceso de conservar la app de validación actual (sesión 2), cuando el auditor abre la app, entonces encuentra la misma estructura del módulo «Validación Física de Soportes»: filtros por manifiesto, fecha de operación y tipo de ruta (Contado/Mixta o Crédito exclusiva); pestañas «Pendientes por validar» e «Historial auditado» (fecha de operación, estado, aprobador, fecha de validación y comentario), donde al elegir una legalización se abre completa en solo lectura, sin botones de dictamen ni de impresión; detalle por categoría con sus totales; el recuadro «Observaciones y hallazgos de la verificación» y la «Decisión del auxiliar de control».
- CA-07.10 · Dado un auditor del grupo de auditores de una ciudad, cuando abre la bandeja o el historial, entonces ve solo las legalizaciones de su ciudad y la ciudad aparece en el encabezado como la sede del portal actual; un usuario del grupo nacional elige la ciudad o «Todas» con un filtro delegable por Ciudad (D-22).
- CA-07.11 · Dado una legalización con comprobantes de pago, cuando el auditor abre el detalle, entonces cada fila con comprobante muestra «Ver comprobante» y su estado de validación, según HU-19.
### Requisitos de gobierno
- RG-07.1 · Vista de la lista filtrada por Estado y Vigente, con columnas indexadas; consultas delegables.
- RG-07.2 · Acceso por grupo de seguridad; sin compartir por enlace.
- RG-07.3 · App de lienzo con accesibilidad WCAG 2.1 AA; distribución y textos lo más parecidos posible al módulo actual, con los colores corporativos del tema.
### Observaciones
- Resuelto en la sesión 3 (2026-11-25): con el alcance nacional cada auditor ve solo las legalizaciones de su ciudad (CA-07.10, D-22).
- **Por confirmar:** cantidad de auditores y si hay suplentes (dueño del proceso).

## HU-08 · Aprobar o rechazar con motivo de catálogo y control de concurrencia
**Como** auditor de control **quiero** aprobar o rechazar una legalización con su motivo **para** dejar un dictamen definitivo y analizable.
- Prioridad: Alta · Tamaño: L · Componente: App
- Origen en Google: registrarAprobacionInventario (Código.gs, proyecto 2) y el panel «Decisión del auxiliar de control» (Autorizar / Rechazar) de IndexInventarios.html; Definición v1.4 §7; Resumen ejecutivo §5 y §7
- Dependencias: HU-07, HU-13
### Precondiciones
- Catálogo de motivos de rechazo disponible en la lista de causales con el tipo «Legalización» (HU-13).
- Grupo de seguridad de auditores definido; quien registra no pertenece a él.
### Criterios de aceptación
- CA-08.1 · Dado una legalización PENDIENTE, cuando el auditor marca la casilla «Confirmo la identidad del conductor y los soportes físicos», elige «Autorizar» sin comentario y confirma, entonces el estado pasa a APROBADO y se registran el auditor y la fecha y hora de validación (VAL-AUD-001, VAL-AUD-003; RN-12, RN-13).
- CA-08.2 · Dado una legalización PENDIENTE, cuando el auditor intenta aprobar sin marcar la casilla de confirmación, entonces la app lo bloquea con el mensaje «Confirme la identidad del conductor y los soportes físicos para autorizar.» y el estado no cambia (control compensatorio de la cuenta compartida por vehículo; D-20).
- CA-08.3 · Dado una legalización PENDIENTE, cuando el auditor rechaza sin motivo o sin comentario, entonces la app lo bloquea con el mensaje «Para rechazar seleccione un motivo e indique un comentario.»; con un motivo del catálogo (incluido «Envío no válido o suplantación») y un comentario, el estado pasa a RECHAZADO y se guardan motivo, comentario, auditor y fecha y hora (VAL-AUD-002, VAL-AUD-003; RN-13).
- CA-08.4 · Dado una legalización APROBADO o RECHAZADO, cuando el auditor la abre, entonces la ve en solo lectura, sin botones de aprobar, rechazar ni edición (VAL-AUD-004; RN-12).
- CA-08.5 · Dado dos auditores con la misma legalización abierta, cuando el segundo confirma su dictamen después del primero, entonces la app muestra «Esta legalización ya fue dictaminada o fue reemplazada por otra versión. Actualice la bandeja.» y no modifica el registro (RN-12).
- CA-08.6 · Dado un usuario que no es miembro del grupo de auditores, cuando intenta dictaminar por la app o directamente en la lista, entonces la app no ofrece los botones y el flujo de dictamen devuelve acceso denegado sin cambiar el registro; el grupo de auditores es distinto de la lista Auxiliares (R-02).
- CA-08.7 · Dado una cédula de la lista Auxiliares vinculada a un usuario auditor en la columna opcional de vínculo, cuando ese auditor intenta dictaminar una legalización registrada con esa cédula, entonces el flujo de dictamen lo impide con el mensaje «No puede dictaminar legalizaciones de su propia cédula.» y otro auditor sí puede hacerlo (R-02).
- CA-08.8 · Dado una legalización con la marca «Fuera de tolerancia», cuando el auditor abre el dictamen, entonces la app muestra la advertencia «Esta legalización está fuera de tolerancia» y el catálogo ofrece el motivo «Fuera de tolerancia» para rechazarla (S-04).
- CA-08.9 · Dado un auditor de una ciudad, cuando intenta dictaminar una legalización de otra ciudad, entonces el flujo de dictamen devuelve acceso denegado sin cambiar el registro (D-22).
- CA-08.10 · Dado una legalización con algún comprobante de pago sin validar, cuando el auditor elige «Autorizar», entonces la app lo bloquea con el mensaje «Valide todos los comprobantes de pago antes de autorizar.»; si algún comprobante es «No válido», la app lo advierte y ofrece el motivo «Comprobante de pago no válido» para rechazar (HU-19).
### Requisitos de gobierno
- RG-08.1 · El dictamen lo escribe un flujo invocado desde la app que verifica Estado PENDIENTE y Vigente Sí antes de escribir (control de concurrencia).
- RG-08.2 · Los grupos de seguridad de auditores se resuelven por variable de entorno, sin correos ni identificadores literales.
- RG-08.3 · - Cada dictamen genera su registro de auditoría (HU-15).
- RG-08.4 · El catálogo de motivos incluye «Envío no válido o suplantación», que libera el manifiesto para el envío legítimo (HU-06).
### Observaciones
- **Por confirmar:** textos exactos de los mensajes con el dueño del proceso.
- **Por confirmar:** si el motivo «Fuera de tolerancia» existe en el catálogo inicial y la lista completa de motivos (dueño del proceso y auxiliares de control).
- **Por confirmar:** si un registro fuera de tolerancia puede aprobarse (S-04 dice que el auditor lo rechaza).
- Riesgo residual: un auditor sin vínculo declarado en Auxiliares no queda detectado por CA-08.7, y la cuenta del vehículo la comparten varios conductores; lo compensan la casilla de CA-08.2, el conductor elegido en cada registro y la revisión física. El PO lo acepta por escrito en C1-HU (por confirmar).
- Los botones conservan los textos del módulo actual («Autorizar» y «Rechazar»); el estado guardado sigue siendo APROBADO o RECHAZADO.

## HU-09 · Consultar legalizaciones por manifiesto con todas sus versiones
**Como** auxiliar de información **quiero** buscar un manifiesto y ver todas sus versiones **para** responder a Caja y a Cartera con la versión vigente identificada.
- Prioridad: Alta · Tamaño: M · Componente: App
- Origen en Google: buscarLegalizacionPorManifiesto y obtenerTodosManifiestos (Código.gs, proyecto 1) y la pantalla «Consultar y Generar Impresión de Legalizaciones» de cliente.html; Definición v1.4 §8; Catálogo v1.2 VAL-QRY
- Dependencias: HU-02, HU-06
### Precondiciones
- Auxiliares de información con cuenta corporativa en el grupo de seguridad de consulta.
- Legalizaciones con varias versiones en DEV (datos sintéticos).
### Criterios de aceptación
- CA-09.1 · Dado un criterio de búsqueda que no es un entero de 9 dígitos, cuando el usuario busca, entonces la app muestra «El manifiesto debe tener 9 dígitos.» y no consulta (VAL-QRY-001).
- CA-09.2 · Dado un manifiesto de 9 dígitos sin registros, cuando el usuario busca, entonces la app muestra «No se encontró una legalización con ese manifiesto.» (VAL-QRY-002).
- CA-09.3 · Dado un manifiesto con varias versiones, cuando el usuario busca, entonces ve todas las versiones con número de versión, estado, fecha de creación, auditor, fecha de validación y motivo, y la versión vigente aparece identificada con la etiqueta «Vigente» (RN-11).
- CA-09.4 · Dado una versión seleccionada, cuando el usuario abre el detalle, entonces ve todas las filas registradas de cada componente, sin omitir ninguna (VAL-QRY-006).
- CA-09.5 · Dado cualquier legalización, cuando se consulta, entonces no existe un campo ni un estado «Recibido por Caja» y la consulta no modifica el registro (VAL-QRY-005).
- CA-09.6 · Dado el histórico migrado, cuando el usuario filtra por rango de fechas de operación, ruta, auxiliar o estado dentro de los últimos 3 meses, entonces obtiene el detalle de cada legalización con el mismo nivel de información que una legalización nueva.
- CA-09.7 · Dado un usuario sin rol de consulta, cuando intenta abrir la app, entonces no ve legalizaciones.
- CA-09.8 · Dado el módulo de impresión, cuando el usuario lo abre, entonces ve como en el portal actual el buscador por manifiesto y dos listas, «Manifiestos aprobados» y «Pendientes y rechazados», con manifiesto, diferencia, balance, comentario y usuario, de los últimos 3 meses; al elegir uno se abre la vista previa del formato (HU-10).
- CA-09.9 · Dado un auxiliar de información de una ciudad, cuando busca o abre el módulo de impresión, entonces solo encuentra legalizaciones de su ciudad; un usuario del grupo nacional filtra por ciudad (D-22).
### Requisitos de gobierno
- RG-09.1 · Acceso por grupo de seguridad de consulta; sin compartir por enlace.
- RG-09.2 · Consultas delegables con Ciudad, Manifiesto y FechaOperacion indexados (≈650 legalizaciones al mes).
- RG-09.3 · La consulta es de solo lectura.
### Observaciones
- **Por confirmar:** conservación y consulta del histórico de más de 3 meses, y años de retención (Q-12, abierta; dueño del proceso y Arquitecto de Power Platform).
- **Por confirmar:** si los conductores necesitan consultar sus legalizaciones desde la app de captura; hoy no está en el alcance (la cuenta del vehículo solo captura).
- Resuelto (revisión de la v3, 2026-11-25): el auditor consulta las legalizaciones dictaminadas en «Historial auditado» en solo lectura y **no imprime**; el módulo de impresión es solo del auxiliar de información. Los coordinadores ven el tablero.

## HU-10 · Imprimir los formatos de contado F-0073 y de crédito F-0092
**Como** auxiliar de información **quiero** generar los formatos imprimibles de una legalización **para** entregarlos a Caja y a Cartera con todas las filas registradas.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: poblarPlantillaImpresion y la hoja Plantilla del formato F-0073 (Código.gs, proyecto 1); Definición v1.4 §8; Resumen ejecutivo §2 y §6
- Dependencias: HU-09
### Precondiciones
- HU-09 construida: la consulta muestra la versión elegida.
- Plantillas HTML de F-0073 (versión 4, 27/07/2026) y F-0092 (versión 3 - CONTROL CARTERA, 15/09/2023) tomadas del formato aprobado actual (cliente.html del portal) y guardadas en la solución; cualquier cambio de diseño lo aprueba el director de operaciones.
### Criterios de aceptación
- CA-10.1 · Dado una legalización con componente de contado, cuando el usuario elige «Formato de Caja (Contado)» y luego «Imprimir o guardar en PDF», entonces el flujo genera el formato F-0073; si no tiene componente de contado, la opción no se ofrece (VAL-QRY-003).
- CA-10.2 · Dado una legalización con componente de crédito, cuando el usuario elige «Formato de Cartera (Crédito)» y luego «Imprimir o guardar en PDF», entonces el flujo genera el formato F-0092; si no tiene componente de crédito, la opción no se ofrece (VAL-QRY-004).
- CA-10.3 · Dado una ruta CONTADO con crédito mixto SI, cuando el usuario abre la impresión, entonces dispone de las dos salidas, F-0073 y F-0092, cada una con sus filas (VAL-QRY-007).
- CA-10.4 · Dado una legalización con más de 16 devoluciones MAL, cuando se genera el F-0073, entonces el formato muestra todas las filas en su recuadro, que crece sin partir un recuadro entre páginas, sin el límite de 16 de la hoja (VAL-QRY-006; RN-08).
- CA-10.5 · Dado una fila de intercompañía o salida varia, cuando se genera el F-0073, entonces la fila conserva el campo Factura (Definición v1.4 §8; RN-16).
- CA-10.6 · Dado una legalización PENDIENTE o RECHAZADO, cuando se genera el formato, entonces lleva la marca de agua del formato actual: «Pendiente de aprobación, no válido para legalización en caja» (ámbar) o «Legalización rechazada, no válida para legalización en caja» (rojo); en una APROBADO no hay marca y «Aprobado por» muestra el auditor y la fecha de validación (RN-22).
- CA-10.7 · Dado cualquier formato impreso, cuando se genera, entonces conserva las firmas del formato actual («Entregado por», «Aprobado por» y «Recibido por» en F-0073; «Entregado por (Aux. Dist.)», «Aprobado por» y «Recibido por (Auditor Cartera)» en F-0092) como constancia física, y no cambia ningún dato ni estado del registro (VAL-QRY-005).
- CA-10.8 · Dado una legalización con varias versiones, cuando el usuario imprime, entonces el formato muestra el número de versión impresa.
- CA-10.9 · Dado cualquier formato, cuando se compara con el formato aprobado actual, entonces conserva el encabezado (logo; «Elaborado por: Analista de mejora continua»; «Aprobado por: Director(a) de operaciones»; código, fecha de revisión y versión), la cabecera (Fecha, Manifiesto, Cédula, Aux. Distri., Ruta y Valor Ruta o Val. Crédito), los recuadros, su orden y sus títulos (F-0073: billetes y monedas, observaciones, «Resumen de Balance General», diferencia final y rótulo, Dev. mal estado, Dev. buen estado, Retenciones, Sobrantes dinero, Consignaciones, Notas crédito, Desasignados, Faltantes SK y la pregunta de recaudos de $10 millones; F-0092: planilla de control y entrega de documentos de cartera, novedades, «Resumen de Balance Cartera», diferencia cartera, facturas soportadas, desasignados crédito, devoluciones crédito informativas y buenas, y faltantes crédito informativos); «Aux. Distri.» es el conductor elegido en la captura.
### Requisitos de gobierno
- RG-10.1 · El documento se genera por un flujo con una alternativa estándar (por ejemplo HTML con conversión a PDF), sin servicios externos ni de Google; si se usa un componente premium se registra justificación, licencia y aprobación.
- RG-10.2 · El documento generado se entrega al usuario y no queda almacenado con datos financieros fuera de las listas, salvo decisión del dueño del proceso.
- RG-10.3 · Acceso por grupo de seguridad de consulta e impresión (auxiliares de información); el auditor no imprime (decisión de la revisión de la v3, 2026-11-25) y el flujo «Generar Formato» rechaza a quien no esté en ese grupo.
### Observaciones
- Mecanismo (D-09): la plantilla HTML del formato actual, con estilos en línea, se convierte a PDF con OneDrive (estándar) [VERIFICAR fidelidad en DEV]; la app muestra la misma vista previa antes de imprimir.
- Resuelto en la sesión 2: el diseño es el del formato aprobado actual (el prototipo v2 lo había cambiado; la v3 lo corrige). Solo el módulo de impresión que lo rodea puede cambiar un poco.
- **Por confirmar:** el logo que lleva el formato (hoy el de Opperar desde una URL de Google): se guarda en la biblioteca de la solución y se referencia por variable de entorno (dueño del proceso).
- **Por confirmar:** si Caja necesita alguna vez consultar en línea; hoy solo recibe el formato impreso (A5).
- **Por confirmar:** si las seis ciudades usan el mismo F-0073 versión 4 y F-0092 versión 3; se asume que sí y no se crean formatos por ciudad (D-22).
- Los comprobantes de pago no se imprimen en los formatos (D-23).

## HU-11 · Ver el tablero informativo de legalizaciones
**Como** coordinador o jefe de Opperar o Nutrefríos **quiero** un tablero de solo lectura con indicadores del proceso **para** conocer su efectividad sin fijar metas.
- Prioridad: Media · Tamaño: L · Componente: Reporte
- Origen en Google: Proyecto 3 «Indicadores» (web app doGet independiente) y proyecto 2; Resumen ejecutivo §2; RN-10
- Dependencias: HU-02, HU-08
### Precondiciones
- Legalizaciones, líneas y dictámenes en las listas, con datos sintéticos o anonimizados en DEV.
- Coordinadores, jefes y auxiliares de información con cuenta corporativa en el grupo del tablero.
### Criterios de aceptación
- CA-11.1 · Dado un usuario del grupo del tablero, cuando lo abre, entonces ve la cantidad de rutas legalizadas, de auxiliares con legalizaciones, de clientes con novedades y de legalizaciones por estado PENDIENTE, APROBADO y RECHAZADO del periodo elegido.
- CA-11.2 · Dado legalizaciones dictaminadas, cuando el usuario ve el tiempo de validación, entonces cada valor es la diferencia en minutos entre la fecha de creación y la fecha de validación, agrupada por corte mañana y tarde y por auditor (RN-10).
- CA-11.3 · Dado legalizaciones rechazadas, cuando el usuario ve el rechazo, entonces ve el porcentaje de rechazadas sobre dictaminadas y el porcentaje de rechazadas por cada motivo del catálogo.
- CA-11.4 · Dado el tablero, cuando el usuario filtra por rango de fechas, ciudad, ruta, auxiliar, estado u operación, entonces todos los indicadores se recalculan con el filtro.
- CA-11.5 · Dado el ranking por auxiliar, cuando se muestra, entonces lleva el rótulo «Solo informativo» y el tablero no muestra metas, semáforos ni los umbrales de 2 %, 5 % ni 15 % del origen.
- CA-11.6 · Dado un mismo periodo, cuando se compara el conteo del tablero con el conteo de la lista de legalizaciones, entonces ambas cifras coinciden.
- CA-11.7 · Dado un usuario del tablero, cuando intenta modificar un dato, entonces no puede: el acceso es solo de lectura.
- CA-11.8 · Dado un coordinador del grupo del tablero de una ciudad, cuando abre el tablero, entonces los indicadores se calculan solo con su ciudad; un jefe del grupo nacional ve el total nacional y cada ciudad por separado, con las mismas fórmulas para todas (D-22).
### Requisitos de gobierno
- RG-11.1 · La ruta analítica separa captura y análisis: el tablero lee las listas y no escribe en ellas.
- RG-11.2 · Acceso por grupo de seguridad; sin compartir por enlace público.
- RG-11.3 · Tema One Nutresa; los datos personales de auxiliares se muestran solo a los roles autorizados.
### Observaciones
- **Por confirmar:** tecnología del tablero con el CoE y el Arquitecto de Power Platform (Definición v1.4 §10) [VERIFICAR en C1-ARQ]: puede requerir licencia de Power BI; se prefiere una opción estándar y, si no, aprobación registrada.
- **Por confirmar:** las horas de corte de mañana y tarde (RN-10) y la regla de qué versiones cuentan en cada indicador (se propone: rutas y estados sobre versiones vigentes; rechazos sobre todas las versiones RECHAZADO).
- Sin metas definidas (Q-08, respondida): no hay objetivos de SLA; el tablero es informativo.

## HU-12 · Administrar el personal activo de auxiliares
**Como** administrador del personal activo **quiero** dar de alta, editar y dar de baja auxiliares de distribución sin ayuda técnica **para** que solo registren quienes están activos.
- Prioridad: Alta · Tamaño: M · Componente: Lista
- Origen en Google: Pestaña Configuracion (auxiliares: columna A cédula, B nombre) y obtenerConfiguracion (Código.gs, proyecto 1)
### Precondiciones
- Lista LST - Servicios - Auxiliares con las columnas Documento, Nombre, Cargo, Ciudad, Operacion, Empleador y Activo, y una carpeta por ciudad (D-22).
- Un rol interno designado como administrador del personal activo, con cuenta corporativa.
- La lista contiene solo auxiliares de distribución; los auditores son un grupo de SharePoint aparte con cuenta corporativa.
### Criterios de aceptación
- CA-12.1 · Dado un administrador, cuando agrega un auxiliar con cédula entera, nombre y empleador, entonces queda Activo Sí y puede registrar legalizaciones desde el siguiente envío (RN-27).
- CA-12.2 · Dado un auxiliar existente, cuando el administrador edita su nombre, empleador u operación, entonces el cambio se guarda desde la vista de la lista, sin pasos técnicos ni intervención del equipo de desarrollo (RN-27).
- CA-12.3 · Dado un auxiliar que ya no trabaja, cuando el administrador lo marca Activo No, entonces el flujo de registro rechaza sus nuevos envíos con el motivo «Cédula no corresponde a un auxiliar activo» y sus legalizaciones anteriores se conservan (VAL-GEN-003).
- CA-12.4 · Dado una cédula que ya existe en la lista, cuando el administrador intenta crear otra fila con la misma, entonces la lista lo impide por columna única.
- CA-12.5 · Dado una cédula con letras o decimales, cuando el administrador intenta guardarla, entonces se rechaza porque debe ser un número entero (RN-07).
- CA-12.6 · Dado un usuario que no es administrador, cuando intenta editar la lista, entonces solo puede leer o no accede.
- CA-12.7 · Dado un auxiliar que también es usuario auditor, cuando el administrador lo registra, entonces puede completar la columna opcional «Usuario auditor vinculado», que el flujo de dictamen usa para impedir que ese auditor dictamine sus propias cédulas (HU-08; R-02).
- CA-12.8 · Dado la lista de auxiliares activos, cuando un conductor abre la app de captura, entonces el selector de conductor muestra solo los activos con nombre y cédula; uno marcado Activo No deja de aparecer en la siguiente apertura de la app (HU-01).
- CA-12.9 · Dado un administrador del personal de una ciudad, cuando da de alta o edita un auxiliar, entonces la ciudad queda fija en la suya, solo ve y edita los auxiliares de su ciudad, y el auxiliar aparece en el selector solo para las cuentas de vehículo de esa ciudad (D-22).
### Requisitos de gobierno
- RG-12.1 · Datos personales (cédula y nombre): acceso mínimo por grupo de seguridad (el grupo de vehículos solo lee los activos para el selector); en DEV solo datos sintéticos.
- RG-12.2 · La baja es lógica (Activo No); no se borran filas con legalizaciones asociadas.
- RG-12.3 · Los cambios quedan en el historial de versiones de la lista.
### Observaciones
- **Por confirmar:** quién es el administrador del personal activo y con qué frecuencia actualiza (alta rotación, Q-06).
- **Por confirmar:** si la lista de auxiliares del sitio regional se reutiliza o se mantiene la propia (supuesto S-01; la decisión es del Arquitecto de Power Platform).
- **Por confirmar:** si se carga el personal actual desde la pestaña Configuracion; el origen tiene 1.311 filas entre auxiliares, rutas, tipos de consignación y clientes.
- **Por confirmar:** quién administra el personal en cada ciudad y si un mismo auxiliar puede trabajar en dos ciudades (se asume que no: si cambia de ciudad, el administrador cambia el dato).

## HU-13 · Disponer de los catálogos de rutas, clientes, causales y tipos de consignación
**Como** auditor de control **quiero** que rutas, clientes, motivos de rechazo y tipos de consignación salgan de catálogos mantenidos **para** que las validaciones y los dictámenes usen siempre los mismos valores.
- Prioridad: Media · Tamaño: S · Componente: Lista
- Origen en Google: Pestaña Configuracion (rutas autorizadas columna D, tipos de consignación columna F) y obtenerConfiguracion (Código.gs, proyecto 1); Resumen ejecutivo §5 (catálogo de motivos)
### Precondiciones
- Listas Rutas, Clientes y Causales del sitio regional disponibles en DEV (supuesto S-01); para el alcance nacional, Rutas con la columna Ciudad y las rutas de las seis ciudades, por acuerdo con su dueño (D-22).
- Variables de entorno con el sitio y las listas reutilizadas.
### Criterios de aceptación
- CA-13.1 · Dado el flujo común, cuando valida la ruta de un envío, entonces consulta la lista Rutas reutilizada, tomada de variable de entorno, y no una copia propia (VAL-GEN-004; S-01).
- CA-13.2 · Dado la lista Causales reutilizada, cuando se agrega un motivo de rechazo con tipo «Legalización», entonces aparece en el catálogo del dictamen sin cambiar la app ni el flujo (RN-13).
- CA-13.3 · Dado un motivo de rechazo desactivado, cuando el auditor rechaza una legalización, entonces ese motivo ya no se ofrece, pero se conserva en las legalizaciones ya rechazadas con él.
- CA-13.4 · Dado la lista de tipos de consignación, cuando se agrega o se retira un tipo, entonces la validación de VAL-CON-002 en el flujo usa la lista actualizada sin editar el flujo y rechaza todo tipo que no esté en ella; la app de captura muestra las opciones vigentes leídas del catálogo, sin publicar una versión nueva de la app.
- CA-13.5 · Dado la lista Clientes, cuando se consulta el código de un cliente, entonces la lista informa código y nombre y la app los muestra en el detalle (VAL-10M-003, VAL-10M-004).
- CA-13.6 · Dado el catálogo de rutas, cuando la app o el flujo lo consultan, entonces cada ruta tiene su ciudad y solo se ofrecen o aceptan las rutas de la ciudad del vehículo; los motivos de rechazo y los tipos de consignación son los mismos para todas las ciudades (D-22).
### Requisitos de gobierno
- RG-13.1 · Las listas reutilizadas se usan en solo lectura desde esta solución; su dueño las administra.
- RG-13.2 · Referencias a listas por variable de entorno, sin identificadores literales.
- RG-13.3 · Un cambio de catálogo no exige promover la solución.
### Observaciones
- **Por confirmar:** la carga de unos 1.300 clientes en la lista Clientes (el sitio regional tiene 12 registros) y su dueño (dueño de la lista de clientes).
- **Por confirmar:** el catálogo inicial de motivos de rechazo con los auxiliares de control.
- **Por confirmar:** los tipos de consignación vigentes (hoy en la columna F de Configuracion) y quién los mantiene en el catálogo.
- **Por confirmar:** si el dueño de la lista de Rutas acepta agregar la columna Ciudad y las rutas de Bogotá, Medellín, Pereira, Cartagena y Barranquilla; si no, Rutas pasa a lista propia de la solución, sin superar 6 listas (D-22).

## HU-14 · Migrar el histórico de legalizaciones con trazabilidad
**Como** auxiliar de información **quiero** que el histórico del origen quede en las listas con su trazabilidad **para** consultar legalizaciones anteriores sin la hoja de Google.
- Prioridad: Media · Tamaño: L · Componente: Flujo
- Origen en Google: Legalización Cali › Historial_Legalizaciones (3.782 filas desde 07/2026, columna V con el JSON de detalle y columnas H a Q de respaldo)
- Dependencias: HU-02, HU-12
### Precondiciones
- Extracción de la hoja guardada en 1-Entendimiento, de solo lectura, antes del apagado del 15/12/2026.
- Listas de legalizaciones y líneas creadas con columnas de trazabilidad: IdOrigen, FechaMigracion, ResultadoValidacion y Reconstruido.
- En DEV solo datos sintéticos o anonimizados, sin cédulas reales.
### Criterios de aceptación
- CA-14.1 · Dado el histórico extraído, cuando se ejecuta la migración, entonces la cantidad de legalizaciones migradas más las excluidas con motivo es igual a la cantidad de filas del origen y se genera un informe de conciliación.
- CA-14.2 · Dado una legalización migrada, cuando se consulta, entonces conserva el identificador del origen en IdOrigen, tiene la fecha de migración y su estado, auditor, fecha de validación y comentario del origen.
- CA-14.3 · Dado una fila del origen cuyo JSON de detalle no se puede leer, cuando se migra, entonces las líneas se reconstruyen desde las columnas H a Q y la legalización queda marcada Reconstruido Sí con el resultado de validación «Reconstruido».
- CA-14.4 · Dado una fila con valores de relleno como «S/N» o «HISTÓRICO», cuando se migra, entonces no se tratan como datos válidos: el campo queda vacío y la legalización queda marcada Reconstruido Sí.
- CA-14.5 · Dado una migración ya ejecutada, cuando se vuelve a ejecutar, entonces no duplica registros porque IdOrigen es único.
- CA-14.6 · Dado varias filas del origen con el mismo manifiesto, cuando se migra, entonces se crean versiones ordenadas por fecha de creación con la última como vigente, sin sobrescribir ninguna.
- CA-14.7 · Dado el histórico migrado, cuando el usuario de consulta busca por manifiesto, entonces obtiene los mismos datos que para una legalización nueva y puede consultar en detalle como mínimo los últimos 3 meses (HU-09).
- CA-14.8 · Dado el histórico de la hoja de Google, que es solo de Cali, cuando se migra, entonces cada legalización y sus líneas quedan con Ciudad Cali y en la carpeta de Cali (D-22).
### Requisitos de gobierno
- RG-14.1 · La extracción de Google es solo lectura; no hay puente ni conector de Google en la solución.
- RG-14.2 · Datos personales: en DEV se anonimizan cédulas y nombres; la carga con datos reales solo en la promoción autorizada.
- RG-14.3 · La migración es un flujo o proceso con registro de errores y reproceso.
### Observaciones
- **Por confirmar:** conservación del histórico mayor a 3 meses (archivo en lista o biblioteca, exportación o vistas filtradas) y años de retención (Q-12, abierta; dueño del proceso y Arquitecto de Power Platform).
- **Por confirmar:** si todo el histórico desde 07/2026 se migra o solo los últimos 3 meses con archivo del resto.
- **Por confirmar:** si las filas del origen con el mismo manifiesto se tratan como versiones (CA-14.6 es la propuesta del analista según RN-11).

## HU-15 · Registrar la auditoría completa y controlar el acceso por rol
**Como** dueño del proceso **quiero** que cada acción quede auditada y que cada rol vea solo lo que le corresponde **para** garantizar la segregación entre quien registra, quien dictamina y Caja.
- Prioridad: Alta · Tamaño: L · Componente: Flujo
- Origen en Google: Nueva (no existía en Google): el portal era público dentro del dominio y la hoja se compartía por correo; riesgos R-01 y R-02
- Dependencias: HU-02, HU-08
### Precondiciones
- Grupos de seguridad por rol y por ciudad creados: vehículos (cuentas de los teléfonos), auditores, consulta e impresión, tablero y administrador del personal de cada ciudad, anidados en los grupos nacionales (D-22).
- El diseño de dónde se guarda la auditoría se decide en C1-ARQ dentro del límite de 6 listas.
### Criterios de aceptación
- CA-15.1 · Dado una acción de registrar, crear versión, aprobar, rechazar o migrar, cuando ocurre, entonces queda una entrada con usuario, fecha y hora, acción, estado anterior, estado nuevo y versión (RN-21).
- CA-15.2 · Dado una entrada de auditoría, cuando cualquier usuario intenta modificarla o borrarla, entonces el sistema se lo impide; solo es de lectura para el dueño del proceso (RN-21).
- CA-15.3 · Dado la matriz de roles, cuando se prueba, entonces los auditores acceden a bandeja, dictamen e historial auditado en solo lectura, sin impresión; los auxiliares de información a consulta, impresión y tablero; los coordinadores y jefes solo al tablero; el administrador solo a la lista de auxiliares; las cuentas de vehículo solo a la app de captura; Caja a ninguna función (A5).
- CA-15.4 · Dado un usuario sin rol, cuando abre la app o una lista, entonces recibe el mensaje de acceso denegado de SharePoint y no ve datos.
- CA-15.5 · Dado la app de captura, cuando se envía una legalización, entonces solo el flujo común con su conexión de servicio escribe en las listas; las cuentas de vehículo leen solo Auxiliares activos y Rutas y no pueden leer Legalizaciones ni Líneas (R-10).
- CA-15.6 · Dado que la lista Auxiliares solo contiene auxiliares de distribución y los auditores son un grupo aparte, cuando se envía una legalización con una cédula que no está activa en Auxiliares, entonces el flujo la rechaza (HU-02), y cuando un auditor vinculado a una cédula intenta dictaminar legalizaciones de esa cédula, entonces el flujo de dictamen lo impide (HU-08; R-02).
- CA-15.7 · Dado cualquier lista de la solución, cuando se revisa la compartición, entonces no existen vínculos para «cualquier persona» ni permisos a usuarios individuales; todo es por grupo de seguridad (R-01).
- CA-15.8 · Dado un registro desde la app de captura, cuando se guarda la legalización y su entrada «ENVIO_RECIBIDO» en la bitácora, entonces ambas conservan la cuenta del vehículo y el conductor elegido, de modo que cada legalización se atribuye a un conductor aunque la cuenta sea compartida (D-20).
- CA-15.9 · Dado los grupos de una ciudad, cuando un usuario de esa ciudad abre la app o la lista, entonces solo lee las legalizaciones, líneas, comprobantes y auxiliares de la carpeta de su ciudad; los grupos nacionales leen todas; las apps se comparten con los grupos de cada ciudad y nunca con usuarios individuales (D-22).
- CA-15.10 · Dado la validación de un comprobante de pago, cuando el auditor lo marca válido o no válido, entonces queda una entrada «VALIDACION_COMPROBANTE» con usuario, fecha y hora, fila, estado anterior y estado nuevo (HU-19).
### Requisitos de gobierno
- RG-15.1 · Segregación de funciones: registro, auditoría y Caja separados (R-02).
- RG-15.2 · Compartición solo por grupos de seguridad; sin enlaces anónimos.
- RG-15.3 · Datos financieros y personales: acceso mínimo necesario; sin cédulas reales en DEV.
### Observaciones
- **Por confirmar:** en C1-ARQ, dónde vive la bitácora de auditoría sin superar 6 listas (campos de la cabecera, historial de versiones o biblioteca).
- **Por confirmar:** plazo de conservación de la auditoría (Q-12 y política de retención).
- Riesgo residual: la cuenta del vehículo la usan varios conductores; la identidad corporativa es del vehículo y el conductor es declarado al elegirlo de la lista. Controles compensatorios: cuenta con MFA y acceso condicional en el teléfono, uso por grupo de seguridad, conductor elegido en cada registro, casilla de confirmación del auditor (HU-08), alerta por envíos por día (HU-17) y revisión física. Lo confirma Seguridad de la información o el Arquitecto del CoE (D-20) y el PO lo acepta en C1-HU (por confirmar).

## HU-16 · Notificar pendientes y rechazos
**Como** auditor de control **quiero** recibir un aviso cuando llega una legalización pendiente o se rechaza una legalización **para** atender las pendientes sin revisar la bandeja constantemente.
- Prioridad: Baja · Tamaño: M · Componente: Flujo
- Origen en Google: Nueva (no existía en Google)
- Dependencias: HU-02, HU-08
- Estado: Propuesta
### Precondiciones
- Variables nut_SRV_CorreoAuditores y nut_SRV_CorreoInformacion con los buzones o grupos de auditores y de auxiliares de información.
- Conexión de Office 365 Outlook estándar.
### Criterios de aceptación
- CA-16.1 · Dado una legalización registrada en PENDIENTE, cuando el flujo termina, entonces envía un correo al grupo de auditores (variable nut_SRV_CorreoAuditores) con asunto «Legalización pendiente · manifiesto» más el número de manifiesto y, si aplica, la frase «Fuera de tolerancia».
- CA-16.2 · Dado una legalización RECHAZADO, cuando el auditor confirma el dictamen, entonces se envía un aviso a los grupos de las variables nut_SRV_CorreoAuditores y nut_SRV_CorreoInformacion con el manifiesto y el motivo, sin valores monetarios, para que el auxiliar de información avise al auxiliar de distribución.
- CA-16.3 · Dado cualquier correo de la solución, cuando se genera, entonces no incluye cédulas ni valores monetarios, solo manifiesto, ruta, estado y motivo.
- CA-16.4 · Dado que falla el envío del correo, cuando el flujo lo detecta, entonces el registro o el dictamen ya guardados no se revierten y el error queda en el historial de ejecuciones.
### Requisitos de gobierno
- RG-16.1 · Destinatarios tomados de variables de entorno nut_SRV_; sin correos literales.
- RG-16.2 · Sin destinatarios externos a Nutresa.
- RG-16.3 · Los avisos no sustituyen la bandeja: el estado de verdad está en la lista.
### Observaciones
- **Por confirmar:** si el PO acepta esta mejora (Propuesta): no figura en la línea base ni en el origen.
- El aviso de envíos rechazados por validación pasó a HU-17 (prioridad Alta, no Propuesta).
- **Por confirmar:** si se agrega un flujo programado de resumen diario, solo si la revisión de activadores del origen (Q-09, no clara) encuentra un activador por tiempo.

## HU-17 · Registrar y avisar los envíos rechazados por validación
**Como** auditor de control **quiero** que ningún envío rechazado por la validación se pierda y que se me avise **para** localizar al auxiliar y recuperar la legalización.
- Prioridad: Alta · Tamaño: M · Componente: Flujo
- Origen en Google: Nueva (no existía en Google): el portal guardaba lo que pasaba la validación y el resto se perdía al cerrar la pantalla; riesgo R-10 y hallazgo H-03 del dictamen de C1-HU
- Dependencias: HU-02, HU-15
### Precondiciones
- HU-02 construida: el flujo común rechaza los envíos inválidos sin crear la legalización.
- Bitácora de auditoría definida (HU-15); variable nut_SRV_CorreoAuditores con el grupo de auditores.
- La app de captura conserva el borrador en el teléfono hasta que el registro se confirme (HU-01).
### Criterios de aceptación
- CA-17.1 · Dado un envío que la validación rechaza, cuando el flujo termina, entonces no se crea la legalización ni el LegalizacionId y se guarda una entrada en la bitácora de auditoría con la acción «ENVIO_RECHAZADO_VALIDACION», el IdOrigen del envío de la app, la cuenta del vehículo, la ciudad, el manifiesto, la fecha y hora y el motivo de cada error (RNF-10, RN-21).
- CA-17.2 · Dado un envío rechazado, cuando se guarda la entrada, entonces el flujo envía un correo al grupo de auditores de la ciudad del envío (correo de la ciudad en nut_SRV_GruposPorCiudad; si falta, nut_SRV_CorreoAuditores) con asunto «Envío rechazado por validación · manifiesto» más el número, y en el cuerpo el tipo de detalle y número de fila de cada error, sin cédula ni valores monetarios.
- CA-17.3 · Dado un envío rechazado, cuando el auditor o el auxiliar de información abre «Envíos rechazados por validación», entonces ve en solo lectura la fecha, el manifiesto, la cuenta del vehículo, los motivos y el IdOrigen del envío, filtrables por manifiesto y por fecha, para hacer seguimiento con el conductor, que ya vio los motivos en la app (HU-07).
- CA-17.4 · Dado que el auxiliar corrige y reenvía, cuando el nuevo envío pasa la validación, entonces la entrada anterior queda como atendida con el LegalizacionId resultante y no se borra.
- CA-17.5 · Dado que falla el correo o la escritura en la bitácora, cuando el flujo lo detecta, entonces reintenta según la política del flujo y deja el error en el historial de ejecuciones, sin crear la legalización.
- CA-17.6 · Dado que una misma cédula envía más legalizaciones en un día que el valor de nut_SRV_MaxEnviosDiaCedula, cuando el flujo cuenta el envío que supera ese valor, entonces avisa al grupo de auditores con la cédula enmascarada y la cantidad, sin bloquear el envío (control contra suplantación; R-10).
### Requisitos de gobierno
- RG-17.1 · Bitácora de auditoría solo de lectura para los usuarios finales; acceso por grupo de seguridad.
- RG-17.2 · Destinatarios en variables de entorno nut_SRV_; sin correos literales.
- RG-17.3 · Manejo de errores y reproceso: el rechazo por validación es un resultado controlado, no una falla silenciosa.
- RG-17.4 · El correo no incluye datos personales ni financieros.
### Observaciones
- **Por confirmar:** el valor N de nut_SRV_MaxEnviosDiaCedula (hoy hay hasta 25 rutas por día en total; dueño del proceso).
- **Por confirmar:** dónde vive la entrada del envío rechazado dentro del límite de 6 listas (bitácora de HU-15; Arquitecto de Power Platform en C1-ARQ).
- **Por confirmar:** plazo de conservación de estas entradas (Seguridad de la información y CoE).
- Los avisos de legalizaciones pendientes y rechazadas siguen en HU-16 (Propuesta).
- Sesión 3 (2026-11-25): un comprobante de pago de tipo no permitido, más grande que nut_SRV_MaxTamanoComprobanteMB o por encima de nut_SRV_MaxComprobantes también rechaza el envío con su motivo (HU-18).

## HU-18 · Adjuntar comprobantes de pago en la legalización
**Como** conductor (auxiliar de distribución) **quiero** adjuntar la foto o el archivo del comprobante de cada consignación o pago **para** que el auxiliar de control valide el soporte sin esperar el papel.
- Prioridad: Alta · Tamaño: M · Componente: App
- Origen en Google: Nueva (no existía en Google): pedido de las ciudades en la reunión de validación del 25/11/2026 «Formato de Legalización - NutreFrios»; el dueño del proceso decidió incluir solo los comprobantes de pago en esta versión (D-23)
- Dependencias: HU-01, HU-02
### Precondiciones
- HU-01 y HU-02 construidas: la app envía el contrato y el flujo común registra las líneas.
- Contrato de datos versión 1.2 con la sección de comprobantes (D-23).
- Variables nut_SRV_MaxComprobantes y nut_SRV_MaxTamanoComprobanteMB definidas.
### Criterios de aceptación
- CA-18.1 · Dado una fila de consignación o de pago en la pestaña «3. Transacciones» o en «1. Control Créditos», cuando el conductor elige «Adjuntar comprobante», entonces puede tomar una foto con la cámara del teléfono o elegir un archivo JPG, PNG o PDF, y la fila muestra el nombre del archivo y la opción «Quitar».
- CA-18.2 · Dado un archivo de otro tipo o más grande que nut_SRV_MaxTamanoComprobanteMB, cuando el conductor intenta adjuntarlo, entonces la app no lo acepta y muestra «El comprobante debe ser JPG, PNG o PDF de máximo N MB.».
- CA-18.3 · Dado que la legalización ya tiene nut_SRV_MaxComprobantes comprobantes, cuando el conductor intenta adjuntar otro, entonces la app no lo permite y muestra «Llegó al máximo de comprobantes por legalización.».
- CA-18.4 · Dado una fila sin comprobante, cuando el conductor envía, entonces la app envía la legalización igual: el comprobante es opcional en esta versión (D-23).
- CA-18.5 · Dado comprobantes adjuntos, cuando el conductor guarda el borrador y lo vuelve a abrir, entonces los comprobantes siguen en sus filas; al registrar o al elegir «Borrar todo y reiniciar», se borran del teléfono (RG-01.4).
- CA-18.6 · Dado un envío con comprobantes, cuando el flujo común lo registra, entonces cada archivo queda como adjunto de la línea de su fila, la línea queda con Comprobante adjunto Sí y Estado del comprobante PENDIENTE, y la respuesta de la app indica cuántos comprobantes se registraron.
- CA-18.7 · Dado un envío cuyo comprobante no cumple tipo, tamaño o cantidad (por ejemplo, si se saltó la validación de la app), cuando el flujo común lo procesa, entonces rechaza el envío con el motivo «Comprobante de pago no válido en la fila N», sin crear la legalización, y lo registra según HU-17.
- CA-18.8 · Dado una legalización rechazada que se corrige, cuando el conductor envía la nueva versión, entonces adjunta de nuevo los comprobantes que correspondan y la versión anterior conserva los suyos sin cambios (HU-06).
### Requisitos de gobierno
- RG-18.1 · Los comprobantes se guardan solo como adjuntos de LST - Servicios - Legalizacion Lineas, en la carpeta de la ciudad, sin listas, bibliotecas ni almacenamientos adicionales (D-22, D-23).
- RG-18.2 · Conectores estándar (SharePoint y Power Automate); la app no escribe en las listas: adjunta el flujo común con su conexión de servicio.
- RG-18.3 · Tamaño y cantidad máximos en variables de entorno nut_SRV_, nunca literales.
- RG-18.4 · Un comprobante puede tener datos bancarios o personales: acceso solo por los grupos de la ciudad y nacionales; nunca se envía por correo; en DEV solo imágenes sintéticas.
### Observaciones
- **Por confirmar:** si alguna consignación o pago debe llevar comprobante obligatorio (hoy opcional; dueño del proceso).
- **Por confirmar:** los valores de nut_SRV_MaxComprobantes y nut_SRV_MaxTamanoComprobanteMB (propuestos 10 y 5 MB).
- Versión posterior (fuera de esta versión): adjuntos de cupones, notas y documentos de la ruta (backlog-mvp-2026-12-15.md).
- [VERIFICAR en DEV] envío de fotos y PDF desde la app al flujo y tiempo de respuesta con 10 comprobantes (D-23).

## HU-19 · Validar los comprobantes de pago en el dictamen
**Como** auditor de control (auxiliar de control) **quiero** ver cada comprobante de pago adjunto y marcarlo válido o no válido **para** dictaminar la legalización con el soporte revisado.
- Prioridad: Alta · Tamaño: M · Componente: App
- Origen en Google: Nueva (no existía en Google): pedido de las ciudades en la reunión de validación del 25/11/2026; el dueño del proceso decidió que el auxiliar valide los comprobantes de pago (D-23)
- Dependencias: HU-07, HU-08, HU-18
### Precondiciones
- HU-18 construida: las líneas tienen sus comprobantes adjuntos con Estado del comprobante PENDIENTE.
- Auditores de control en el grupo de auditores de su ciudad (D-22).
### Criterios de aceptación
- CA-19.1 · Dado una legalización PENDIENTE con comprobantes, cuando el auditor abre el detalle, entonces cada fila de consignación o pago muestra un ícono de comprobante, su estado (Pendiente, Válido o No válido) y un contador «Comprobantes: validados X de N».
- CA-19.2 · Dado una fila con comprobante, cuando el auditor elige «Ver comprobante», entonces se abre la foto o el PDF en grande dentro de la app, junto al valor, la referencia y el tipo de consignación de la fila.
- CA-19.3 · Dado un comprobante abierto, cuando el auditor lo marca «Válido», entonces queda en estado Válido; si lo marca «No válido», la app exige una observación antes de guardarlo.
- CA-19.4 · Dado el dictamen, cuando el auditor confirma «Autorizar» o «Rechazar», entonces el flujo de dictamen guarda el estado y la observación de cada comprobante junto con el dictamen y registra un evento «VALIDACION_COMPROBANTE» por cada comprobante (HU-15).
- CA-19.5 · Dado algún comprobante en estado Pendiente, cuando el auditor elige «Autorizar», entonces la app lo bloquea con el mensaje «Valide todos los comprobantes de pago antes de autorizar.» (HU-08).
- CA-19.6 · Dado algún comprobante No válido, cuando el auditor elige «Autorizar», entonces la app advierte «Hay comprobantes no válidos» y ofrece el motivo de rechazo «Comprobante de pago no válido»; la decisión final es del auditor y queda registrada.
- CA-19.7 · Dado una legalización APROBADO o RECHAZADO, cuando se abre en el historial auditado, entonces los comprobantes y sus estados se ven en solo lectura, sin opción de cambiarlos (HU-07).
- CA-19.8 · Dado un auditor de otra ciudad o un usuario sin rol, cuando intenta ver un comprobante, entonces no accede: el adjunto tiene los permisos de la carpeta de la ciudad de la legalización (D-22).
### Requisitos de gobierno
- RG-19.1 · El estado del comprobante lo escribe el flujo de dictamen con la conexión de servicio; los auditores solo leen las listas.
- RG-19.2 · Toda validación de comprobante queda en la bitácora de auditoría (HU-15).
- RG-19.3 · App de lienzo con accesibilidad WCAG 2.1 AA: el visor tiene texto alternativo, zoom y foco visible.
### Observaciones
- **Por confirmar:** el motivo «Comprobante de pago no válido» en el catálogo de causales del dictamen (dueño de la lista de causales; HU-13).
- **Por confirmar:** si un comprobante No válido obliga a rechazar o el auditor puede autorizar con observación (se propone que decida el auditor, CA-19.6).
- La validación es del auxiliar de control (auditor) en la app de validación; el auxiliar de información no valida comprobantes.
