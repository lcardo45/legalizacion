# Solapamientos por el alcance nacional — propuesta (sesión 3, 2026-11-25)

Complementa `solapamientos.md` (generado por `solapamientos.py` con el inventario del programa). **Nada está decidido**: las decisiones las confirma la persona y se registran con `solapamientos.py decidir`. Sin nombres ni correos de personas.

## 1. Fuente

- Inventario del programa: lista de SharePoint «Priorización Soluciones Digitales» del sitio OneNutresaModo365 (la misma del trámite del tracker), leída **en solo lectura** con PnP y el registro NUT-PP-DEV-CLAUDE (interactivo, delegado) el 2026-11-25. La lista no se modificó.
- Copia: `inventario-programa-2026-11-25.csv` (1.749 filas; 1.531 registros comparados). Se **excluyeron** las columnas de personas (solicitante, dueño del proceso, responsable técnico, ejecutivo TI, responsable) y se reemplazaron por «[correo]» los correos escritos dentro de textos libres.
- Columnas reconocidas por el script: ID, nombre, negocio, proceso, descripción, herramientas, dependencias, tipo de información, prioridad, equipo, esquema y estado de transformación.
- Búsqueda adicional por palabras («legaliz», «liquidad», «cierre/cuadre de caja», «arqueo», «recaudo», «caja menor») en nombre, proceso y descripción de las 1.749 filas.

## 2. Resultado

**No hay en el inventario ninguna iniciativa de legalización de caja de Bogotá, Medellín, Pereira, Cartagena, Barranquilla ni de otra unidad.** El único registro de legalización es el de esta misma iniciativa. Con el alcance nacional (D-22), SD-2026-0015 no compite con otra transformación: las ciudades que hoy legalizan por fuera del inventario (por ejemplo, con hojas propias) se suman a esta solución.

| Nivel | ID | Solución | Relación | Decisión propuesta | Motivo |
|---|---|---|---|---|---|
| Alto (1.00) | — | Liquidador y Legalización de Caja - Cali | Es el registro de esta iniciativa en la lista (sin «ID Solución») | **descartado** (registro propio) | No es otra iniciativa. Pedir al CoE que la fila tenga su ID y que quede claro que cubre también el módulo de validación (proyecto 2) y el alcance nacional |
| Medio (0.37) | — | Gestión Logística del turno - Opperar Cali (SD-2026-0016) | Mismos usuarios (auxiliares de información) y mismo sitio regional; procesos distintos | **coordinar** | Compartir grupos de seguridad y personal sin duplicarlos |
| Medio (0.32) | — | Informe Recaudo Cajas GN (Looker; «4. Construcción Arquitectura») | Consolida el recaudo y el efectivo de las cajas del grupo para tesorería; puede consumir lo que esta solución legaliza | **coordinar** | Acordar si el informe leerá las legalizaciones aprobadas (lectura de las listas o del tablero de HU-11) en lugar de otra fuente; sin cambiar el alcance de esta iniciativa |
| Medio (0.30) | — | Informe recaudo cajas (Looker; «2. Entendimiento») | Parece la misma necesidad que la fila anterior | **coordinar** (igual que la anterior) | Avisar al CoE del posible registro repetido entre las dos filas de recaudo de cajas |
| Medio (0.33) | 256 | Tablero Mi Caja Nutresa | Reportes del canal tradicional; solo coincide la palabra «caja» | **descartado** | Sin relación de proceso ni de datos |
| — (búsqueda) | 1418–1420 | Liquidadores de concursos (Nutrefríos) | Liquidan concursos comerciales, no caja | **descartado** | Solo coincide «liquidador» |
| — (búsqueda) | 517 | Generación QR Bancolombia | Medio de pago que aparece como tipo de consignación | **descartado** | Sin solapamiento; solo es un valor del catálogo de tipos de consignación |

Otras relaciones que no salen del inventario pero siguen vigentes: **dependencia** con el «Tablero informes diarios regional sur» (dueño del sitio y de Rutas, Clientes y Causales; RA-10).

## 3. Uso del resultado

- C1-ARQ: citar este informe en `consulta-catalogo.md`; con seis ciudades la necesidad es de más de una operación, así que conviene preguntar al Arquitecto del CoE si el flujo común se evalúa como componente CORE (pregunta 5 del Análisis de Solución).
- Trámites de Priorización y Soluciones Migradas: pedir el ID de la fila, y anotar el alcance nacional y que la iniciativa incluye el módulo de validación. El nombre no cambia.
- Registrar las decisiones que la persona confirme:

```
py P/skills/solapamiento-inventario/scripts/solapamientos.py decidir I <ID o nombre> --decision descartado|coordinar --motivo "…" --por "<rol>"
```
