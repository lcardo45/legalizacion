# Legalización de abonos (proceso paralelo) — AS-IS

![Legalización de abonos (proceso paralelo)](asis-p3.svg)

```mermaid
flowchart LR
    subgraph c_auxiliar_de_distribucion["Auxiliar de distribución"]
        c1(["Recauda abonos durante la ruta"])
        c2["Diligencia el formulario: manifiesto, cédula, ruta, valor, billetes y monedas, casillas de abonos recaudados y observaciones ⚠"]
    end
    subgraph c_hoja_apps_script_web_apps["Hoja + Apps Script (web apps)"]
        c3[/"La respuesta cae en la hoja de respuestas (aux. distri2)"/]
        c4[/"Un script no localizado regenera las ~160 opciones de abonos desde la pestaña Abonos ⚠"/]
    end
    subgraph c_analista_jefatura_de_operaciones["Analista / jefatura de operaciones"]
        c5(["Analiza con tablas dinámicas (dinamicas, 12.507 filas) ⚠"])
    end
    c1 --> c2
    c2 --> c3
    c3 --> c4
    c4 --> c5
```

| # | Carril | Paso | Tipo | Fuente | Punto de dolor |
|---|---|---|---|---|---|
| c1 | Auxiliar de distribución | Recauda abonos durante la ruta | inicio | — | — |
| c2 | Auxiliar de distribución | Diligencia el formulario: manifiesto, cédula, ruta, valor, billetes y monedas, casillas de abonos recaudados y observaciones | tarea | estructura-formulario.md › Secciones y preguntas | Cantidades y valor son texto libre; cédula y ruta sin lista |
| c3 | Hoja + Apps Script (web apps) | La respuesta cae en la hoja de respuestas (aux. distri2) | sistema | estructura-hoja-y-formulario.md › aux. distri2 | — |
| c4 | Hoja + Apps Script (web apps) | Un script no localizado regenera las ~160 opciones de abonos desde la pestaña Abonos | sistema | estructura-formulario.md › Hallazgos | Origen de las opciones sin confirmar |
| c5 | Analista / jefatura de operaciones | Analiza con tablas dinámicas (dinamicas, 12.507 filas) | fin | estructura-hoja-y-formulario.md › dinamicas | Quién la usa y qué indicadores salen: por confirmar |
