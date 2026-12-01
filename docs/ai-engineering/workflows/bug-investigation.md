# WF-02 · Investigación de errores

## Entradas

Síntoma, mensaje o código de error, alcance, baseline, job log aprobado o forma de reproducir.

## Agentes y skills

Empieza con [`ibmi-discovery`](../../../.github/agents/ibmi-discovery.agent.md). Selecciona las skills según el caso: [dependency-analysis](../../../.github/skills/ibmi-dependency-analysis/SKILL.md), [rpgle-analysis](../../../.github/skills/ibmi-rpgle-analysis/SKILL.md), [cl-batch-analysis](../../../.github/skills/ibmi-cl-batch-analysis/SKILL.md), [db2-analysis](../../../.github/skills/ibmi-db2-analysis/SKILL.md), [test-design](../../../.github/skills/ibmi-test-design/SKILL.md).

## Pasos

1. Acota el error y ubica el programa o tramo por mensaje, datos de entrada, job y fuente.
2. Reconstruye el flujo normal y el de excepción. Cruza dependencias, bibliotecas, overrides, estado de datos y límites de transacción pertinentes.
3. Formula hipótesis ordenadas por evidencia. Indica qué observación confirmaría o descartaría cada una. Distingue causa confirmada y causa candidata.
4. Propón una corrección acotada con riesgos y casos de verificación y regresión. Si se solicita aplicar el cambio, usa WF-03.

## Salidas

Hipótesis, causa acreditada o candidata, corrección propuesta, preguntas y diseño de pruebas.

## Condición de finalización

La propuesta puede rastrearse a fuentes y quedan listados los datos requeridos para resolver hipótesis pendientes. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
