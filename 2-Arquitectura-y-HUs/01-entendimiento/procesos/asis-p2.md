# Seguimiento analítico y SLA de validación — AS-IS

![Seguimiento analítico y SLA de validación](asis-p2.svg)

```mermaid
flowchart LR
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        b1(["Necesita seguimiento de legalizaciones, diferencias y productividad de la validación"])
        b2["Abre el dashboard y filtra por período, ruta, auxiliar, tipo de ruta y estado"]
        b4(["Identifica rechazos, faltantes, desasignados y SLA por validador"])
    end
    subgraph c_hoja_apps_script_web_apps["Hoja + Apps Script (web apps)"]
        b3[/"obtenerDatosDashboard lee toda Historial_Legalizaciones y el mapa de clientes y calcula KPI y 10 gráficos en el cliente ⚠"/]
    end
    b1 --> b2
    b2 --> b3
    b3 --> b4
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| b1 | Analista / jefatura de operaciones | Necesita seguimiento de legalizaciones, diferencias y productividad de la validación | inicio | — | — |
| b2 | Analista / jefatura de operaciones | Abre el dashboard y filtra por período, ruta, auxiliar, tipo de ruta y estado | tarea | resumen-codigo.md › Proyecto 3 filtros | — |
| b3 | Hoja + Apps Script (web apps) | obtenerDatosDashboard lee toda Historial_Legalizaciones y el mapa de clientes y calcula KPI y 10 gráficos en el cliente | sistema | resumen-codigo.md › obtenerDatosDashboard | Rendimiento decrece con el volumen (~3.800 filas en 4 meses) |
| b4 | Analista / jefatura de operaciones | Identifica rechazos, faltantes, desasignados y SLA por validador | fin | resumen-codigo.md › KPI | — |
