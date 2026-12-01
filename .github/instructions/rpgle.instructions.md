---
description: 'RPGLE free, fixed y mixed, incluidas fuentes SQLRPGLE'
applyTo: '**/*.[rR][pP][gG], **/*.[rR][pP][gG][lL][eE], **/*.[sS][qQ][lL][rR][pP][gG], **/*.[sS][qQ][lL][rR][pP][gG][lL][eE]'
---

# RPGLE free, fixed y mixed, incluidas fuentes SQLRPGLE

- Confirma `**FREE`, directivas `/FREE` y `/END-FREE`, especificaciones en columnas y regiones mixtas. En ausencia de evidencia suficiente, mantén el formato como desconocido.
- Revisa H/F/D/I/C/O y P según dialecto. En free, rastrea CTL-OPT, DCL-S, DCL-DS, DCL-PROC, DCL-PI y DCL-PR. Distingue interfaz, prototipo, cuerpo, variables globales y parámetro recibido.
- Rastrea EXSR y BEGSR/ENDSR por separado de subprocedimientos, CALL, CALLP, EXTPGM y EXTPROC. Examina firmas, parámetros por referencia o valor, opcionales y tamaños. Confirma exportaciones, binder, binding directory y activation group cuando corresponda.
- Rastrear /COPY y /INCLUDE exige conservar el origen y considerar directivas condicionales. Revisa overrides, formatos de registro, claves, EOF y %FOUND, indicadores y operaciones CHAIN, SETLL, READ, WRITE, UPDATE y DELETE según el flujo.
- Preserva MONITOR/ON-ERROR, extensores, indicadores de resultado y rutas de error. Si hay EXEC SQL, aplica también las instrucciones de Db2. Si cambias regiones fixed o mixed, aplica las instrucciones de columnas.
