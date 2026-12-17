# Legalización de abonos (proceso paralelo) — TO-BE

![Legalización de abonos (proceso paralelo)](tobe-p3.svg)

```mermaid
flowchart LR
    subgraph c_auxiliar_de_distribucion["Auxiliar de distribución"]
        v1(["Recauda abonos"])
        v2["Registra el recaudo de abonos en la app con validación numérica y abonos pendientes de una lista"]
    end
    subgraph c_app_y_flujos["App y flujos"]
        v3[/"Flujo registra en lista y actualiza abonos recaudados (por confirmar fuente de la relación de abonos)"/]
    end
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        v4(["Analiza el recaudo en el tablero"])
    end
    v1 --> v2
    v2 --> v3
    v3 --> v4
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| v1 | Auxiliar de distribución | Recauda abonos | inicio | — | — |
| v2 | Auxiliar de distribución | Registra el recaudo de abonos en la app con validación numérica y abonos pendientes de una lista | tarea | — | — |
| v3 | App y flujos | Flujo registra en lista y actualiza abonos recaudados (por confirmar fuente de la relación de abonos) | sistema | — | — |
| v4 | Analista / jefatura de operaciones | Analiza el recaudo en el tablero | fin | — | — |
