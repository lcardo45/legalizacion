# Aporte de los documentos previos al entendimiento

Fecha: 2026-11-19 · Insumos (copiados en `1-Entendimiento/documentos-previos/`):

- **RE** — «Resumen ejecutivo · Solución de Legalización de Rutas - Cali (AS-IS, TO-BE y criterios de migración)». Es una revisión previa de la solución actual.
- **GPP** — «Guía de implementación: Legalización de ruta en Power Pages (v2)». Se revisó en office hours y propone alternativas de canal.

Los dos documentos son insumo, no decisión. Lo que el RE llama «alcance confirmado» se toma como respuesta del negocio y debe ratificarse en C1-HU. Lo que propone la GPP es una alternativa de arquitectura y se decide en C1-ARQ.

## 1. Qué confirma o responde

| Tema del entendimiento | Antes (código extraído) | Aporte del documento | Efecto |
|---|---|---|---|
| Q-03 · Corrección tras un rechazo | No había versión formal. La búsqueda devolvía el último registro y se podía volver a dictaminar. | RE §2 y §7: el dictamen es irreversible. Un rechazo se corrige con una **nueva versión** vinculada al registro original (Versión, RegistroOrigen, RegistroAnterior y marca de vigente) y conserva el mismo manifiesto. | Q-03 queda **respondida**. Hay reglas nuevas: RN-11 y RN-12. |
| Q-03 · Comentario del dictamen | Se exigía comentario para aprobar y para rechazar. | RE §5: al aprobar, el comentario es opcional. Al rechazar son obligatorios el comentario y un **motivo de un catálogo administrable**. | RN-13. Se puede reutilizar la lista Causales con el tipo «Legalización». |
| Q-04 · Segregación | Era un riesgo (R-02). | RE §3: se separan registro, auditoría y **Caja** (recepción). La visibilidad es **por sede** y por rol. | Aparece un actor nuevo, A5 Caja. Q-04 se acota a quién tiene identidad. |
| Q-04 · Usuarios externos | «Por confirmar». | RE §1 y §8: la población mezcla internos y externos, y **no todos tienen correo individual**. La GPP los llama «conductores sin cuenta corporativa». | Es el condicionante principal de la arquitectura (canal e identidad). |
| Q-09 · Formato impreso | F-0073 con límites fijos de filas. | RE §2 y §7: **PDF para los tres estados**, con marca visible en pendiente y rechazado. El aprobado muestra auditor y fecha. Se conservan **F-0073 (Caja) y F-0092 (Cartera)**, con todas las filas y sin límites. | La parte del formato queda respondida. Los activadores siguen abiertos. RN-08 se marca como «no migrar». |
| Tablero | En el alcance. | RE §2: el tablero entra desde el alcance inicial. Los indicadores son parametrizables. El ranking por auxiliar es solo informativo. Los umbrales del semáforo (2 %, 5 % y 15 %) **no se migran** sin aprobación. | Afecta los KPI de Q-08 y la HU del tablero. |
| Histórico | Por confirmar (Q-06). | RE §2 y §7: **el histórico se migra**. Cada registro conserva su id de origen, la fecha de migración, el resultado de validación y una marca de «reconstruido». | Q-06 queda respondida en la parte de migración. La retención sigue abierta. |
| SAP o ERP | No observado en el código. | RE §2: la captura es manual. SAP queda como evolución posterior. | Se confirma la exclusión. |
| Escalamiento (Q-05) | Columna de operación. | RE: consulta histórica y visibilidad «por sede». GPP §10: piloto con una regional y despliegue nacional por fases. | Q-05 sigue abierta (qué sedes y cuándo), pero «sede» pasa a ser una dimensión obligatoria. |

## 2. Reglas nuevas o corregidas (no estaban en el código)

| Id | Regla | Fuente |
|---|---|---|
| RN-04 (corregida) | Hay una tolerancia **inclusiva de −$1.000 a $1.000** por cada balance. En una ruta mixta deben cuadrar el contado y el crédito, cada uno por separado. | RE §3 y §5. **Choca con el código extraído**: el portal no tiene ninguna tolerancia (ver Q-10). |
| RN-11 | Versionamiento: una corrección crea una nueva versión vinculada. Solo una versión es la vigente. | RE §7 |
| RN-12 | Inmutabilidad: después de aprobar o rechazar no se edita el registro ni el dictamen. Hay control de concurrencia para evitar doble dictamen o dictamen sobre una versión desactualizada. | RE §7 |
| RN-13 | Al rechazar, el motivo de catálogo y el comentario son obligatorios. Al aprobar, el comentario es opcional. | RE §5 y §7 |
| RN-14 | El manifiesto tiene exactamente **9 dígitos**. No se exige unicidad, porque existen versiones del mismo manifiesto. | RE §5 |
| RN-15 | Control de $10 M: si la respuesta es «Sí», se exige al menos un cliente con nombre, código y monto individual de $10.000.000 o más. | RE §4 y §5 |
| RN-16 | Componente de contado **Intercompañía / salida varia**: hoy no aparece en la interfaz y debe sumar al balance. | RE §4. No está en el código extraído (ver Q-10). |
| RN-17 | Notas crédito: el número de factura o documento es obligatorio por fila. | RE §5 |
| RN-18 | Sobrante de mercancía: referencia, cantidad entera y observación opcional, **sin cliente**. | RE §5 |
| RN-19 | Los cinco componentes de crédito llevan código de cliente, factura de referencia y valor. Se admite $0 si es un registro documental válido. | RE §7 |
| RN-20 | Borrador **local en el dispositivo**, aunque esté incompleto. No crea registro ni estado hasta «Validar y registrar». Debe advertir que se puede perder. | RE §2 y §7 |
| RN-21 | Auditoría completa: usuario, fecha y hora, acción, estado anterior y nuevo, versión, origen y cambios relevantes. | RE §7 |

**No se migra** (RE §6):
- posiciones fijas de celdas y el JSON como estructura principal;
- nombres alternativos de un mismo dato (créditos y créditos mixtos, entre otros);
- los valores de relleno («S/N», «HISTÓRICO», etc.), salvo marcados como reconstruidos;
- los límites de 6, 16 y 4 filas;
- los umbrales del semáforo sin aprobar;
- la búsqueda de respaldo por manifiesto;
- el ranking como indicador de desempeño;
- los recursos públicos del navegador.

**Error de código conocido.** El mensaje de validación de sobrante de mercancía usa una variable que no está definida (RE §5). Se debe cubrir con una prueba.

## 3. Discrepancias con el código extraído (se preguntan)

1. **Tolerancia ±$1.000.** El código del portal que se extrajo no tiene tolerancia: cualquier diferencia distinta de 0 se marca SOBRA o FALTA. El RE dice que el AS-IS «aplica la tolerancia general». Puede que el RE describa una versión más nueva o una regla operativa que no está en el código. → **Q-10**
2. **Intercompañía / salida varia.** El RE la da como componente omitido en la interfaz, y no aparece en el cliente extraído. Falta su definición funcional (qué es y con qué datos). → **Q-10**
3. **F-0092 (Cartera).** Es un formato nuevo para el entendimiento. Puede ser la salida del proceso de abonos (P3). → **Q-01** se reformula.
4. **Rol Caja.** No existe en los tres proyectos. Recibe el dinero y el PDF aprobado. → Actor A5.

## 4. Lectura de la guía Power Pages frente al gobierno

La GPP es útil para enmarcar la decisión de canal. Sus tres opciones coinciden con las del RE §8: app interna, app con invitados B2B, y portal. Para C1-ARQ hay que tener en cuenta estos puntos:

| Punto | Observación |
|---|---|
| Estándar primero | Power Pages y Dataverse son **premium**. Según la política, solo se usan si nada estándar resuelve el caso. Requieren aprobación registrada (`estado.py aprobar-premium`) y la **excepción de Dataverse** ante el comité de arquitectura. La GPP ya lo plantea así. |
| Identidad sin correo | La GPP dice que cada usuario del portal es un contacto con **correo único**. Eso **no resuelve por sí solo** el caso de «sin correo individual», que es la condición del RE. Hay que verificar en Microsoft Learn otros métodos de inicio de sesión de Entra External ID, o resolver la identidad antes: correo asignado por el empleador, cuenta de servicio por sede, etc. |
| Costo | El precio de lista es USD 200 por 100 usuarios autenticados por sitio al mes, o pago por uso. Los flujos que llama el sitio necesitan una licencia de Power Automate (se recomienda Process). Dos puntos vienen de foros y no de documentación oficial: el consumo de los internos y el PDF desde una plantilla de Word. |
| Borrador local | El formulario de varios pasos de Power Pages guarda el borrador **en el servidor** (tabla de sesión), no en el dispositivo. Una app de lienzo guarda en local (SaveData) solo en el reproductor móvil. Las dos cumplen RN-20 solo en parte. Se decide en la arquitectura. |
| Modelo de datos | Legalización (cabecera) + Línea por concepto + catálogos: **coincide** con el borrador `data-model.borrador.json`. Hay que sumar versionamiento, motivos de rechazo, sede y bitácora de auditoría sin pasar de 6 listas. Para eso se reutilizan Causales, Rutas, Clientes y Operaciones del sitio regional. |
| Contradicción de entorno | La GPP propone el DEV de la unidad. Por decisión de la persona, hoy se construye en el entorno personal, listo para migrar a NUT-PP-SRV-DEV. |

**Conclusión para la arquitectura:** lo que define el canal es la identidad de los auxiliares o conductores, no el dato. Si todos pueden tener una cuenta corporativa, la opción conforme sin premium es una app de lienzo con SharePoint. Si hay muchos externos sin identidad, la opción es Power Pages con excepción premium y de Dataverse. Para decidir faltan tres cifras: cuántas personas registran cada mes, cuántas son externas y cuántas tienen correo.

## 5. Efecto en la ronda de preguntas

- Respondidas: **Q-03** (corrección y dictamen), **Q-09** en la parte del formato y **Q-06** en la parte de migración.
- Acotadas: **Q-01** (relación con F-0092), **Q-04** (cifras de identidad y el rol Caja) y **Q-05** (sedes y orden del piloto).
- Nueva: **Q-10**, sobre la tolerancia ±$1.000 y la intercompañía.

---

# Adenda 2026-11-20 · Documentos de definición de la solución

Insumos agregados por la persona en la carpeta de entendimiento:

- **DF** — Definición Funcional y Técnica v1.4 consolidada. Es la línea base funcional.
- **CV** — Catálogo de Validaciones Funcionales v1.2: 70 validaciones VAL-*.
- **MF** — Modelo Físico y Matriz Campo → Regla → Pantalla → Entidad v1.2.

Decisión de la persona: **el libro y el formulario de abonos quedan fuera de alcance**, porque se enlazaron por error. Con esa decisión:

- se retiraron el proceso P3, el actor A4, el riesgo R-03 y los datos y listas de abonos;
- el borrador del modelo queda en 5 listas;
- los diagramas de P3 se movieron a `procesos/fuera-de-alcance/`.

## Qué resuelven

| Pregunta | Resolución |
|---|---|
| Q-01 y Q-02 (abonos) | Fuera de alcance. El **F-0092 (Cartera) es el formato de crédito** de la propia legalización (DF §8), no la salida del formulario de abonos. Esto corrige la hipótesis de la sección 3. |
| Q-10 (tolerancia e intercompañía) | **Respondida.** La tolerancia de ±$1.000 inclusive está ratificada y **bloquea el registro**, tanto en el balance contado como en el crédito. En una ruta mixta cada balance se evalúa por separado (DF §6, CV VAL-BAL-004 a 006). La intercompañía o salida varia es el DOCUMENTO_CONTADO_ESPECIAL: lleva cliente, factura y valor mayor que 0, y suma al balance contado. |
| Q-03 (dictamen) | La línea base es: aprobar con comentario opcional, rechazar con comentario obligatorio, y las legalizaciones dictaminadas quedan en solo lectura. |
| Q-09 (formatos) | Se genera el formato contado si hay componente contado y el formato crédito si hay componente crédito. La ruta mixta tiene las dos salidas. Los formatos muestran todas las filas. |
| Rol Caja (A5) | «Recibido por Caja» es una **constancia física, no un estado digital** (VAL-QRY-005). Caja no es un paso del flujo en el sistema; queda por confirmar si necesita acceso para consultar. |

## Información nueva para entender la solución

- **Modelo de datos.** El MF define 1 cabecera (LEGALIZACION) con balances, estado y auditoría, más 12 detalles 1:N:
  - efectivo, devolución, consignación, retención, nota crédito, desasignado, faltante SK, sobrante de dinero;
  - documento especial (intercompañía), componente crédito, sobrante de mercancía y control de $10 M;
  - además del borrador local.

  Llevar esto 1:1 a listas de SharePoint supera el límite A9 (riesgo R-09). En la arquitectura se consolida en una lista de líneas con `TipoDetalle` y `AfectaBalance`.
- **Identificador.** Hay un solo `LegalizacionId`; desaparece el `REG-` + marca de tiempo. Los balances se calculan y se guardan en la cabecera: Total, Diferencia y Resultado, por contado y por crédito.
- **Crédito unificado.** La ruta crédito y la ruta mixta usan los mismos cinco componentes. El valor del manifiesto crédito es mayor o igual a 0 y el del manifiesto contado es mayor que 0.
- **Borrador local.** Para guardarlo se exige el manifiesto de 9 dígitos. El mecanismo en Microsoft está «pendiente técnico» en DF §10.
- **Validaciones.** El CV aporta reglas por fila para cada detalle contado, la integridad del registro (si algo falla no se crea Id ni estado) y la auditoría vacía mientras está PENDIENTE. Servirán para derivar criterios de aceptación y casos de prueba 1:1.
- **Decisiones que el propio DF deja abiertas:**
  - mecanismo del borrador;
  - motivos estructurados de rechazo;
  - versionamiento (como mejora propuesta);
  - viabilidad de SAP;
  - tecnología del tablero, a definir con el CoE.

## Contradicción a resolver (Q-11, bloquea)

El RE presenta como «alcance confirmado» el **versionamiento** de los rechazados y el **motivo de rechazo de catálogo**. El DF v1.4 los deja como «mejora propuesta» y «pendiente funcional». Hay que definir si entran en la primera versión. Si no entran, falta definir cómo corrige el auxiliar un manifiesto rechazado.

## Ronda vigente

La ronda vigente es `preguntas-ronda-3.md`: 7 preguntas, 3 bloqueantes.
