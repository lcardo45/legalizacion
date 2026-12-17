# Legalización de caja en ruta y validación física — AS-IS

![Legalización de caja en ruta y validación física](asis-p1.svg)

```mermaid
flowchart LR
    subgraph c_auxiliar_de_distribucion["Auxiliar de distribución"]
        a1(["Cierra la ruta y debe legalizar el manifiesto"])
        a2["Cuenta el efectivo por denominación y reúne soportes (consignaciones, devoluciones, desasignados, retenciones, faltantes) ⚠"]
        a3["Diligencia el portal: cabecera, efectivo, devoluciones, novedades, sobrantes, soportes; puede guardar borrador en el navegador ⚠"]
        a10["Consulta o reimprime el formato F-0073 por manifiesto o ID (portal o celda D8 de la Plantilla) para firma ⚠"]
    end
    subgraph c_auxiliar_de_control_auditoria["Auxiliar de control / auditoría"]
        a6["Abre la bandeja de validación y revisa físicamente los soportes de los pendientes con novedad"]
        a7{"¿Los soportes cuadran? ⚠"}
    end
    subgraph c_hoja_apps_script_web_apps["Hoja + Apps Script (web apps)"]
        a4[/"El portal valida (campos obligatorios, filas incompletas) y calcula total declarado y diferencia"/]
        a5[/"guardarLegalizacion agrega una fila (22 columnas + JSON) con estado PENDIENTE y llena la Plantilla F-0073 ⚠"/]
        a8[/"Escribe APROBADO, validador (correo de sesión), fecha y observaciones en la fila"/]
        a9[/"Escribe RECHAZADO con comentario; el flujo de corrección no está definido ⚠"/]
    end
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        a11(["Revisa el tablero con indicadores, rankings y SLA de validación"])
    end
    a1 --> a2
    a2 --> a3
    a3 --> a4
    a4 --> a5
    a5 --> a6
    a6 --> a7
    a7 -->|sí: Autorizar| a8
    a7 -->|no: Rechazar| a9
    a8 --> a10
    a9 --> a10
    a10 --> a11
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| a1 | Auxiliar de distribución | Cierra la ruta y debe legalizar el manifiesto | inicio | — | — |
| a2 | Auxiliar de distribución | Cuenta el efectivo por denominación y reúne soportes (consignaciones, devoluciones, desasignados, retenciones, faltantes) | tarea | resumen-codigo.md › Reglas de cálculo | Conteo y digitación manual |
| a3 | Auxiliar de distribución | Diligencia el portal: cabecera, efectivo, devoluciones, novedades, sobrantes, soportes; puede guardar borrador en el navegador | tarea | resumen-codigo.md › Proyecto 1 (index.html, localStorage) | Borradores solo en el equipo del navegador |
| a4 | Hoja + Apps Script (web apps) | El portal valida (campos obligatorios, filas incompletas) y calcula total declarado y diferencia | sistema | resumen-codigo.md › Reglas de cálculo / validaciones al guardar | — |
| a5 | Hoja + Apps Script (web apps) | guardarLegalizacion agrega una fila (22 columnas + JSON) con estado PENDIENTE y llena la Plantilla F-0073 | sistema | resumen-codigo.md › guardarLegalizacion | Sin bloqueo de concurrencia ni control de manifiesto duplicado |
| a6 | Auxiliar de control / auditoría | Abre la bandeja de validación y revisa físicamente los soportes de los pendientes con novedad | tarea | resumen-codigo.md › Proyecto 2 getManifiestosConNovedad | — |
| a7 | Auxiliar de control / auditoría | ¿Los soportes cuadran? | decision | resumen-codigo.md › registrarAprobacionInventario | Nada impide que quien registra también dictamine; se puede re-dictaminar |
| a8 | Hoja + Apps Script (web apps) | Escribe APROBADO, validador (correo de sesión), fecha y observaciones en la fila | sistema | resumen-codigo.md › registrarAprobacionInventario | — |
| a9 | Hoja + Apps Script (web apps) | Escribe RECHAZADO con comentario; el flujo de corrección no está definido | sistema | resumen-codigo.md › registrarAprobacionInventario | Por confirmar qué pasa tras un rechazo |
| a10 | Auxiliar de distribución | Consulta o reimprime el formato F-0073 por manifiesto o ID (portal o celda D8 de la Plantilla) para firma | tarea | resumen-codigo.md › onEdit / buscarLegalizacionPorManifiesto | Impresión desde el navegador o desde la hoja |
| a11 | Analista / jefatura de operaciones | Revisa el tablero con indicadores, rankings y SLA de validación | fin | resumen-codigo.md › Proyecto 3 obtenerDatosDashboard | — |
