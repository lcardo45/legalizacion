# Seguimiento analítico y SLA de validación — TO-BE

![Seguimiento analítico y SLA de validación](tobe-p2.svg)

```mermaid
flowchart LR
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        u1(["Necesita seguimiento"])
        u3(["Decide sobre rechazos y productividad"])
    end
    subgraph c_power_bi_o_vista_de_lista["Power BI o vista de lista"]
        u2[/"Tablero sobre las listas con filtros y SLA calculado"/]
    end
    u1 --> u2
    u2 --> u3
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| u1 | Analista / jefatura de operaciones | Necesita seguimiento | inicio | — | — |
| u2 | Power BI o vista de lista | Tablero sobre las listas con filtros y SLA calculado | sistema | — | — |
| u3 | Analista / jefatura de operaciones | Decide sobre rechazos y productividad | fin | — | — |
