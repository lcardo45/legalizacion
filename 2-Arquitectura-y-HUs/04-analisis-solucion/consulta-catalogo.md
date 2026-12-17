# Consulta al catálogo de componentes (CORE-PRD) — SD-2026-0015

Fecha: 2026-11-23 · Registro obligatorio aunque no haya coincidencias.

## Acceso

Claude no tiene acceso al catálogo de componentes de CORE-PRD en esta sesión. **Verificación pendiente para el Arquitecto del CoE** antes o durante C1-ARQ. No existe `01-entendimiento/solapamientos.md` (el comando de solapamientos es a voluntad y no se ha ejecutado); no se genera aquí.

## Qué se buscó (para que el CoE lo confirme)

| Necesidad | Qué buscar en el catálogo | Resultado | Decisión provisional |
|---|---|---|---|
| Maestro de auxiliares / personal operativo de distribución | Lista o componente de personal operativo por operación | Sin acceso [VERIFICAR CoE] | Lista propia `Auxiliares` (no existe en el sitio regional) |
| Catálogo de rutas, clientes y causales | Listas maestras regionales | **Encontradas en el sitio regional** (otra iniciativa): Rutas (82), Clientes (12), Causales (6) | Reutilizar en solo lectura (D-04) |
| Catálogo de operaciones | `LST - Servicios - Operaciones` (9) en el sitio regional | Encontrada | No se usa como búsqueda (límite de 6 listas): código de texto `Operacion` igual a `Rutas.CodigoOperacion` |
| Generación de PDF desde plantilla HTML | Flujo hijo corporativo de documentos | Sin acceso [VERIFICAR CoE] | Flujo propio «Generar Formato» (D-09); candidato a CORE si no existe |
| Notificaciones por correo a grupos | Flujo hijo de notificación corporativo | Sin acceso [VERIFICAR CoE] | Flujo propio «Notificar» |
| Recepción de formularios de usuarios sin cuenta (patrón F1) | Patrón o plantilla de captura F1 con contrato | Sin acceso [VERIFICAR CoE] | Adaptador + flujo común con contrato versionado (D-03) |

## Necesidad en 2 o más unidades

- La legalización de caja de rutas de distribución puede repetirse en otras operaciones de la regional y en otras regionales de Servicios (el modelo guarda `Operacion` para escalar). Si el CoE confirma que otras unidades tienen el mismo proceso, se propone **construir una vez en CORE** el flujo común, el modelo de datos y el generador de formatos, y dejar en cada unidad solo el canal y las variables. Hasta esa confirmación se construye en SRV.
- El generador de PDF desde HTML y el patrón «captura F1 + contrato + flujo común» son reutilizables por cualquier iniciativa: se proponen al CoE como candidatos al catálogo.

## Pendiente

- El Arquitecto del CoE confirma si existe algo equivalente en CORE-PRD y registra la decisión de reutilización (sí/no y motivo).
