# Guía paso a paso (para quien nunca ha usado Power Platform)

Qué hace cada parte:
- **Sitio de SharePoint**: guarda los datos en *listas*, que funcionan como tablas de Excel con reglas.
- **Power Automate** (make.powerautomate.com): los *flujos* hacen el trabajo automático: validar, calcular y guardar.
- **Power Apps** (make.powerapps.com): las *apps* que usan los conductores y los auditores.
- **Solución**: la caja que agrupa todo (flujos, apps y variables) para moverlo después a otro entorno.
- **Entorno**: tu espacio de trabajo en Power Platform. El tuyo es `PowerPagesDeveloper-113026-155638`.

Lo que ya está hecho desde la terminal: la solución **«Sol - SRV - Liquidador y Legalización de Caja - Cali»** está importada en tu entorno, con 25 variables `nut_SRV_*`, la referencia de conexión `nut_SRV_SharePoint` y el flujo **«Flow - Servicios - Aprovisionar Listas»**.

---

## Parte 1 · Crear las listas en tu sitio (unos 30 minutos)

### Paso 1. Copia la URL de tu sitio
1. Abre tu sitio de SharePoint en el navegador.
2. Copia la dirección solo **hasta el nombre del sitio**, por ejemplo `https://serviciosnutresa.sharepoint.com/sites/MiSitio`. Quita lo que venga después, como `/SitePages/Home.aspx`.
3. Confirma que eres propietario: ⚙️ (arriba a la derecha) › **Permisos del sitio**. Tu nombre debe estar en *Propietarios*.

### Paso 2. Conecta la solución a SharePoint (una sola vez)
1. Entra a **https://make.powerautomate.com**.
2. Arriba a la derecha, en **Entorno**, elige `PowerPagesDeveloper-113026-155638`.
3. En el menú de la izquierda, entra a **Soluciones** y abre **Sol - SRV - Liquidador y Legalización de Caja - Cali**.
4. En la columna izquierda de la solución, elige **Referencias de conexión** y luego `nut_SRV_SharePoint`.
5. En el panel que se abre, en **Conexión**, elige **+ Nueva conexión**. Inicia sesión con tu cuenta si te lo pide y pulsa **Guardar**.

### Paso 3. Activa el flujo
1. En la misma solución, elige **Flujos de nube** y luego **Flow - Servicios - Aprovisionar Listas**.
2. Pulsa **Activar** (*Turn on*) en la barra superior.
3. Si aparece un error, cópialo completo y pásamelo.

### Paso 4. Ejecuta el flujo para crear las listas
1. En la página del flujo, pulsa **Ejecutar** (*Run*).
2. En **URL del sitio**, pega la URL del paso 1.
3. En **Archivo de pasos**, elige `3-Desarrollo/sharepoint/solicitudes-aprovisionamiento.json` de este repositorio.
4. Pulsa **Ejecutar flujo** y luego **Listo**. Tarda entre 5 y 10 minutos, porque son 155 pasos.

### Paso 5. Revisa el resultado y pásamelo
1. En la página del flujo, abre la ejecución en **Historial de ejecuciones de 28 días**.
2. Abre la última acción, **Resumen**, y pulsa **Mostrar salidas sin procesar** (*Show raw outputs*).
3. Copia todo el texto y pégamelo en el chat. Con eso:
   - Corrijo los errores, si los hay.
   - Anoto el Id de cada lista para las variables.

Si hubo errores, se arreglan y el flujo se vuelve a ejecutar con el **mismo archivo**: lo que ya existe sale como `EXISTE` y no se duplica.

### Paso 6. Carga los datos de prueba (UNA sola vez)
Repite el paso 4, pero con el archivo `3-Desarrollo/sharepoint/solicitudes-datos-sinteticos.json`. Crea 8 conductores, 3 manifiestos, 3 rutas, 8 clientes y 3 causales, todos sintéticos.

Esta vez **no lo repitas**: duplicaría los manifiestos.

### Paso 7. Míralo en SharePoint
En tu sitio, entra a ⚙️ › **Contenido del sitio**. Debes ver 7 listas `LST - Servicios - …`.

En *Auxiliares* y *Legalizaciones* hay una carpeta por ciudad.

---

## Lo que sigue (cada parte trae su propia guía de clics)

| # | Qué | Quién | Cuándo |
|---|---|---|---|
| 2 | Flujo común «Registrar Legalizacion» y el adaptador, generados como código e importados con `pac` | Claude | En cuanto las listas existan |
| 3 | Probar el flujo con los casos de `test_reglas_legalizacion.py` | Tú ejecutas, Claude compara | Al terminar el punto 2 |
| 4 | App de captura (teléfono): Claude genera las pantallas; tú las pegas en Power Apps Studio y conectas las listas | Los dos | 4/12 al 7/12 |
| 5 | App de validación (auditores) | Los dos | 9/12 |
| 6 | Formatos F-0073 y F-0092, permisos por ciudad | Los dos | 10/12 |
| 7 | Pasar la solución a NUT-PP-SRV-DEV (necesita al CoE) | Tú pides el acceso, Claude exporta | 11/12 al 14/12 |

Cuando algo falle: haz una captura de pantalla o copia el texto del error y pégalo en el chat, sin interpretarlo.
