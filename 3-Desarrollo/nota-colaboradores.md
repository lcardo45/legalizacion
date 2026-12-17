# Nota para quienes ayudan en SD-2026-0015

Fecha: 25/11/2026 · Coordina: Jose Ramiro Cardona Perez (sesión madre de la iniciativa)

## Dónde va la iniciativa

- **Fase 1 · Entendimiento y diseño inicial**, con todos los entregables hechos: 19 HU en `2-Arquitectura-y-HUs/03-requerimientos/`, Análisis de Solución en `04-analisis-solucion/` y prototipo en `05-ux/`.
- **Alcance nacional** (antes era solo Cali). Captura en una app de lienzo con una cuenta por teléfono corporativo del vehículo y el conductor elegido de una lista. La app de validación y los formatos F-0073 y F-0092 se mantienen como los actuales. En esta versión solo se adjuntan comprobantes de pago.
- **Compuertas pendientes de aprobar:** C1-HU (dueño del proceso), C1-ARQ (Arquitecto del CoE) y C1-PROTO (negocio).
- **Decisión abierta D-20:** cuenta por vehículo y dominio de las cuentas. La confirman Seguridad o el Arquitecto del CoE.
- **Meta:** producto mínimo antes del 15/12/2026.

## Antes de empezar

1. Claude Code con el plugin **acelerador-nutresa** instalado, más `pac` y PnP.PowerShell. `prerrequisitos.py` dice qué falta.
2. **Tu propio entorno personal de desarrollador** (tipo Developer). Se construye y se prueba solo ahí, con datos sintéticos. `NUT-PP-SRV-DEV` se usa solo en el paso final de importar.
3. Abre esta carpeta en Claude Code y ejecuta `/iniciar-jornada`. Lee `CLAUDE.md`, `3-Desarrollo/memoria-iniciativa.md` y `2-Arquitectura-y-HUs/04-analisis-solucion/decisiones.md`.

## Cómo repartirse el trabajo

- **Una HU por persona y por conversación.** Antes de tomar una, avisa a Jose Ramiro para que quede asignada y nadie edite los mismos archivos.
- **Orden sugerido:** primero las bases (HU-13 catálogos, HU-12 personal), después captura y validación (HU-01, HU-02, HU-03…), según las dependencias de `backlog.csv`.
- **Cambios de HU, arquitectura o prototipo:** no los hagas por tu cuenta. Pídelos a Jose Ramiro, que abre una sesión para el cambio.
- **Al terminar cada jornada:** deja la memoria actualizada (`memoria.py`) para que quien siga sepa dónde quedó.
- **Reglas que no cambian:** Google solo lectura, nada literal (variables de entorno), conectores estándar primero, sin secretos en los archivos. Ninguna compuerta la aprueba Claude.
