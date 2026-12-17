# Integración con Celuweb: precarga de manifiestos (D-25)

> **Seguridad:** el documento «Descripción del uso de la API Entregadores» trae usuario y contraseña de **producción** en texto plano. **No se copian** a este repositorio, a flujos, a variables de entorno de texto ni a correos. Si el documento circuló por fuera del equipo, pidan a Celuweb que roten la clave y que creen una cuenta de servicio dedicada para esta integración.

## Qué da la API
`POST https://nutresa.syncallinone.celuwebcloud.com/api/sync/endpoints?service=<figura>&environment=prd`, con token bearer (se obtiene en `/auth` y dura 24 h) y cuerpo `[{"path": "service_effectiveness_deliverer", "body": {}}]`. Devuelve los datos de las **últimas 24 horas**.

| Campo Celuweb | Columna en `LST - Servicios - Manifiestos` | Uso |
|---|---|---|
| `number_travel_main` | `Title` (manifiesto, 9 dígitos) | Clave de búsqueda desde la app y el flujo |
| `user_code` | `Placa` | Con `LST - Servicios - Vehiculos` (sitio regional) da la `Ciudad` |
| `deliverer` | `Entregador` | Informativo |
| `total_cash_invoice` | `ValorContado` | Precarga del valor de manifiesto de contado **(por confirmar)** |
| `total_credit_invoice` | `ValorCredito` | Precarga del valor de manifiesto de crédito |
| `total_return` | `ValorRecogidas` | Informativo (por confirmar si afecta) |
| `total_scheduled_account` / `total_not_scheduled_account` | `ValorCobros` / `ValorCobrosNoProgramados` | Informativo (por confirmar si afecta) |

## Cómo llega el dato a la lista (solo estándar)
El flujo de la solución **no puede** llamar a la API sin el conector HTTP, que es premium (D-25, D-26). Por eso la solución depende únicamente de la lista, y la carga se hace por una de estas vías:

1. **Integración existente (preferida):** el proceso que hoy consume Celuweb (con su propia licencia o su propio servidor) escribe en la lista cada 2 a 4 horas. Hay que confirmar **quién es el dueño de esa conexión** y pedirle que haga un *upsert* por `Title`.
2. **Reporte programado:** Celuweb o TI envían el reporte (CSV o Excel) por correo o a la biblioteca «Cargas diarias» del sitio regional. «Flow - Servicios - Cargar Manifiestos Celuweb» usa el desencadenador estándar de Outlook o SharePoint, analiza el CSV con `split()` o lee la tabla con Excel Online (Business), y hace *upsert* en Manifiestos.
3. **Después del 15/12, si se aprueba premium:** flujo programado con HTTP, recurrencia cada 3 horas, token en una variable de entorno secreta (Key Vault) y *upsert*.

Mientras se define la vía, en DEV se usa [manifiestos.csv](../sharepoint/datos-sinteticos/manifiestos.csv) (datos sintéticos).

## Preguntas para el dueño del proceso o de la conexión
1. ¿Quién opera hoy «la conexión con Celuweb» y dónde corre (Power Automate en otro entorno, un servidor, un ETL)?
2. ¿Qué figura usa NutreFríos: `deliverers` (SIFC), `meals_deliverers` o `zenu_deliverers`?
3. ¿El valor de manifiesto de contado es `total_cash_invoice`, o incluye cobros no programados o recogidas?
4. Sin precarga (Celuweb atrasado o caído), ¿se deja registrar con valores digitados (opción actual) o se bloquea?
