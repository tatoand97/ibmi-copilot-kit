---
name: ibmi-cl-batch-analysis
description: 'Analiza CL, CLLE y CLP, CALL, MONMSG, OVRDBF, SBMJOB, parámetros, job descriptions y library lists.'
---

# cl-batch-analysis

## Cuándo usar

Trazar control de programas y rutas batch.

## Objetivo

Documentar comandos, contexto de resolución y efectos operativos.

## Entradas y prerrequisitos

Miembro CL, llamada inicial y job log aprobado si existe. Distingue job actual, job sometido y scheduler o configuración externa.

## Procedimiento

1. Identifica PGM/PARM y DCL. Rastrea valores que cambian el destino de llamadas o el contexto de bibliotecas.
2. Sigue IF/DO/GOTO, CALL, condiciones de salida y MONMSG. Distingue monitor global y del comando.
3. Traza OVRDBF por alias, destino, ámbito y duración. Identifica resolución por job o biblioteca y qué consumidores pueden observarla.
4. Describe SBMJOB por CMD, JOBD y JOBQ, parámetros, valores heredados, mensajes, reintentos y puntos de recuperación.

## Contrato de salida

Flujo batch con comandos, contexto, entradas, mensajes, overrides, dependencias y supuestos.

## Evidencia

Cita la declaración, el punto de ejecución y el tratamiento de errores. Separa configuración literal e información de operación. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

No se puede determinar scheduler, prioridad, override efectivo o ejecución exitosa solo con el miembro.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/bug-investigation.md)
- [Plantilla](../../../docs/ai-engineering/templates/program-analysis-report.md)
