# Solapamientos con el inventario — Liquidador y Legalización de Caja - Cali

Generado 2026-11-25 14:18:45-0500 por solapamientos.py 1.0 · inventario `inventario-programa-2026-11-25.csv` (1531 registros comparados) · fuentes del perfil: estado.json, entendimiento.json, proceso-as-is.md, inventario-origen.md, inventario-automatico.json, historias-usuario.md.

> El puntaje es heurístico (similitud de texto, proceso, datos, herramientas y unidad). **No decide**: cada candidato Alto
> o Medio se revisa con el detalle del inventario y se registra una decisión con `solapamientos.py decidir`.

## Resumen

- Altos: **1** · Medios: **4** · Decisiones registradas: 0 · Altos sin decisión: **1**
- Herramientas de origen del perfil: apps script, forms, sheets

| Nivel | ID | Solución | Negocio / compañía | Tipo | Puntaje | En transformación | Decisión |
|---|---|---|---|---|---|---|---|
| Alto | — | Liquidador y Legalización de Caja - Cali | Servicios | Registro repetido en el inventario | 1.00 | No | pendiente |
| Medio | — | Gestión Logística del turno - Opperar Cali | Servicios | Similitud parcial | 0.37 | No | pendiente |
| Medio | 256 | Tablero Mi Caja Nutresa | Servicios | Similitud parcial | 0.33 | No | pendiente |
| Medio | — | Informe Recaudo Cajas GN | Servicios | Similitud parcial | 0.32 | No | pendiente |
| Medio | — | Informe recaudo cajas | Servicios | Similitud parcial | 0.30 | No | pendiente |

## Detalle

### Alto · ID — · Liquidador y Legalización de Caja - Cali

- Tipo: **Registro repetido en el inventario** · puntaje 1.00 · marcas: registro_repetido
- Negocio: Servicios · Estado: — · Clasificación: — · Prioridad: Sí
- Transformación: no registrada
- Herramientas: Apps script
- Qué hace (inventario): Registra, calcula y autoliquida las legalizaciones de caja de contado y crédito, con validación física de documentos y control de devoluciones por ruta, consulta histórica y genera
- Señales: texto 0.23 · proceso 0.46 · datos s/d · herramientas 0.33 · unidad 0.60
- Términos en común: legalizacion, contado, caja, credito, cali, liquidador, ruta, calcula
- Recomendación: Confirmar con el CoE si es la misma solución registrada dos veces; si lo es, trabajar sobre un solo ID.
- Decisión: _pendiente_

### Medio · ID — · Gestión Logística del turno - Opperar Cali

- Tipo: **Similitud parcial** · puntaje 0.37
- Negocio: Servicios · Estado: — · Clasificación: — · Prioridad: —
- Transformación: no registrada
- Herramientas: Apps script
- Qué hace (inventario): SD-[número] · Gestión Logística del turno - Opperar Cali: Control integral del turno: checklist de funciones, bitácora de novedades, mantenimiento correctivo/preventivo de vehículo
- Señales: texto 0.08 · proceso 0.16 · datos s/d · herramientas 0.33 · unidad 0.60
- Términos en común: cali, auxiliar, funcion, documento, novedad, correo, seguimiento, vehiculo
- Recomendación: Revisar el detalle; si no hay relación real, registrar «descartado».
- Decisión: _pendiente_

### Medio · ID 256 · Tablero Mi Caja Nutresa

- Tipo: **Similitud parcial** · puntaje 0.33
- Negocio: Servicios · Estado: — · Clasificación: — · Prioridad: Sí
- Transformación: no registrada
- Herramientas: Looker Studio/Data Studio, BigQuery
- Qué hace (inventario): Genera reportes continuos del comportamiento del canal tradicional en Colombia, puede tener actualización mensual, pero la información que se transmite tiene alcance ticket.
- Señales: texto 0.06 · proceso 0.17 · datos s/d · herramientas 0.00 · unidad 0.60
- Términos en común: caja, tablero, alcance, genera, canal
- Recomendación: Revisar el detalle; si no hay relación real, registrar «descartado».
- Decisión: _pendiente_

### Medio · ID — · Informe Recaudo Cajas GN

- Tipo: **Similitud parcial** · puntaje 0.32
- Negocio: Servicios · Estado: — · Clasificación: — · Prioridad: [correo]
- Transformación: no registrada
- Herramientas: Looker Studio/Data Studio
- Qué hace (inventario): Se reporta todo los datos consolidados de las cajas de grupo, donde se incluye datos del efectivo GMF, transporte de valores, cheques , facturación , cobros por Bancolombia , arque
- Señales: texto 0.10 · proceso 0.16 · datos s/d · herramientas 0.00 · unidad 0.60
- Términos en común: caja, recaudo, efectivo, valor, arqueo, auditoria, seguimiento
- Recomendación: Revisar el detalle; si no hay relación real, registrar «descartado».
- Decisión: _pendiente_

### Medio · ID — · Informe recaudo cajas

- Tipo: **Similitud parcial** · puntaje 0.30
- Negocio: Servicios · Estado: — · Clasificación: — · Prioridad: —
- Transformación: no registrada
- Herramientas: Looker Studio/Data Studio
- Qué hace (inventario): Es un consolidado de todos los informes que se manejan en el proceso de cajas . Objetivo:Reportar a la gerencia de tesorería y cartera de los negocios, los consolidados de recaudo 
- Señales: texto 0.09 · proceso 0.15 · datos s/d · herramientas 0.00 · unidad 0.60
- Términos en común: caja, recaudo, efectivo, cartera
- Recomendación: Revisar el detalle; si no hay relación real, registrar «descartado».
- Decisión: _pendiente_

## Uso en el método

- Si se clasifica: cada Alto se lleva a `senales-descriptivas.md` como «duplicidad probable» o «componente reutilizable aplicable» (no cambia el puntaje).
- Fase 1 · arquitectura: `consulta-catalogo.md` cita este informe y la decisión de reutilización; necesidad en 2+ unidades → proponer CORE al Arquitecto del CoE.
- Antes de construir (definición de listo): ningún candidato Alto sin decisión.
- Privacidad: este informe no incluye nombres ni correos de personas; para contactar a los responsables, consulte el inventario original con el CoE.
