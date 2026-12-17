# Legalización de caja en ruta y validación física — TO-BE

![Legalización de caja en ruta y validación física](tobe-p1.svg)

```mermaid
flowchart LR
    subgraph c_auxiliar_de_distribucion["Auxiliar de distribución"]
        t1(["Cierra la ruta y debe legalizar"])
        t2["Registra la legalización en la app (captura): catálogos desde listas, cálculos en pantalla"]
    end
    subgraph c_auxiliar_de_control_auditoria["Auxiliar de control / auditoría"]
        t4{"¿Valida los soportes? (rol distinto del que registra)"}
    end
    subgraph c_app_y_flujos["App y flujos"]
        t3[/"Flujo crea el elemento en la lista de legalizaciones y sus líneas de detalle; control de duplicado por manifiesto; estado Pendiente"/]
        t5[/"Registra dictamen, validador, fecha y comentario; genera el F-0073 imprimible; notifica"/]
        t6[/"Registra rechazo y devuelve al auxiliar para corrección (por definir)"/]
    end
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        t7(["Consulta el tablero de análisis (Power BI o vista de lista) separado de la captura"])
    end
    t1 --> t2
    t2 --> t3
    t3 --> t4
    t4 -->|autoriza| t5
    t4 -->|rechaza| t6
    t5 --> t7
    t6 --> t2
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| t1 | Auxiliar de distribución | Cierra la ruta y debe legalizar | inicio | — | — |
| t2 | Auxiliar de distribución | Registra la legalización en la app (captura): catálogos desde listas, cálculos en pantalla | tarea | — | — |
| t3 | App y flujos | Flujo crea el elemento en la lista de legalizaciones y sus líneas de detalle; control de duplicado por manifiesto; estado Pendiente | sistema | — | — |
| t4 | Auxiliar de control / auditoría | ¿Valida los soportes? (rol distinto del que registra) | decision | — | — |
| t5 | App y flujos | Registra dictamen, validador, fecha y comentario; genera el F-0073 imprimible; notifica | sistema | — | — |
| t6 | App y flujos | Registra rechazo y devuelve al auxiliar para corrección (por definir) | sistema | — | — |
| t7 | Analista / jefatura de operaciones | Consulta el tablero de análisis (Power BI o vista de lista) separado de la captura | fin | — | — |
