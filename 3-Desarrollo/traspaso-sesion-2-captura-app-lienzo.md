# Sesión 2 · Captura por app de lienzo — traspaso (2026-11-24)

## Qué cambió
- **HU** (17 HU, 126 CA; las 80 VAL trazadas): HU-01 reescrita (app de captura con la cuenta del vehículo, conductor elegido de la lista, pestañas del portal, balance en vivo, borrador local). Ajustes en HU-02 (CA-02.9: cuenta del vehículo), 03, 05, 06, 07 (CA-07.9: módulo actual), 08 (Autorizar / Rechazar), 09 (CA-09.8: módulo de impresión), 10 (formatos iguales al aprobado, CA-10.9), 12 (CA-12.8), 13, 15 (CA-15.8) y 17. Requisitos de gobierno v2 (S-05 retirado). Word regenerado.
- **Análisis de Solución v2 y decisiones**: nuevas D-19 (app de captura), D-20 (riesgo de la cuenta compartida; lo confirma Seguridad de la información o el Arquitecto del CoE) y D-21 (dos apps; la de validación como la actual). D-02, D-14, D-15 y D-16 quedan sustituidas; se ajustan D-03, D-07, D-08, D-09 y D-13. Diagramas regenerados.
- **data-model v2**: `CuentaVehiculo` (User, indexada), `NombreConductor`, Canal `APP_CAPTURA`. Siguen 6 listas. Variables: se agregan `nut_SRV_GrupoVehiculos` y `nut_SRV_LogoFormatoUrl`; se retiran las variables y la referencia de conexión de Forms.
- **Prototipo v3**: `2-Arquitectura-y-HUs/05-ux/prototipo/v3/` con 11 capturas; `prototipo/index.html` es igual a la v3. Los formatos replican `print-area` y `print-area-credito` de `1-Entendimiento/extraccion-google/apps-script/webapp-1-portal/cliente.html`.
- **Validadores**: estructura conforme; políticas 0 críticos y 0 altos (`evidence/validacion-politicas-2026-11-24-sesion2.json`); secretos 0 (`evidence/secretos-2026-11-24-sesion2.json`); data-model válido; contraste OK. Entorno personal Entorno_Ramiro_DEV verificado.

## Pendientes
1. Volver a presentar C1-HU (Product Owner), C1-ARQ (Arquitecto de Power Platform) y C1-PROTO (dueño del proceso). Se registran con nombre y fecha.
2. D-20: confirmación de Seguridad de la información o del Arquitecto del CoE; TI: licencias por vehículo, acceso condicional y grupo de vehículos.
3. Preguntas P17 a P20 de `mapa-pantallas.md`: conductores por vehículo, agregados al F-0073 (versión e intercompañía), bloqueo fuera de tolerancia y una captura del módulo de validación actual (el proyecto 2 no se extrajo completo; OAuth de Google sin configurar).
4. Logo de los formatos (`nut_SRV_LogoFormatoUrl`).
5. Fricción del plugin: `pac environment-management get-environment-by-id-for-user` imprime un aviso de obsolescencia después del JSON y `estado.py entorno verificar` no lo lee (hubo que quitar esa línea). Para `/acelerador-nutresa:mejorar`.

## Revisión de la v3 → prototipo v4 (2026-11-25)
- Captura: subtotal debajo de cada tabla; la pestaña «6. Cartera» pasa a «6. Créditos» (y «Total créditos» en el balance). Los formatos aprobados no cambian.
- Validación: «Historial auditado» abre la legalización completa en solo lectura; el auditor ya no imprime (impresión solo para el auxiliar de información).
- HU ajustadas: HU-01 CA-01.4, HU-07 CA-07.9, HU-09, HU-10 RG-10.3, HU-15 CA-15.3; D-21 y matriz de seguridad del análisis. Prototipo `05-ux/prototipo/v4/` con 12 capturas (`prototipo/index.html` = v4).
- Validadores: políticas 0 críticos y 0 altos (`evidence/validacion-politicas-2026-11-25-sesion2-v4.json`); secretos 0.
- Preguntas: siguen pendientes P2, P3, P4, P5, P9 a P13, P15, P16 y P17 a P20; P1, P6, P7, P8 y P14 quedan sin efecto.
