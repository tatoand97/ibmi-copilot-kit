# WF-06 · Diseño de pruebas

## Entradas

Requerimientos, criterios, contratos legacy, riesgos y baseline.

## Agentes y skills

Empieza con [`ibmi-test-designer`](../../../.github/agents/ibmi-test-designer.agent.md). Selecciona las skills según el caso: [test-design](../../../.github/skills/ibmi-test-design/SKILL.md), [impact-analysis](../../../.github/skills/ibmi-impact-analysis/SKILL.md).

## Pasos

1. Relaciona requisitos y ramas con escenarios, incluyendo resultados y efectos laterales observables.
2. Diseña positivos, negativos y límites. Agrega regresión, datos, batch, reinicio y transacciones según riesgo.
3. Para cada caso indica entorno, precondiciones, datos sintéticos, pasos, resultados, captura esperada y responsable.
4. Registra dependencias, datos faltantes y evidencia esperada. Marca la ejecución como pendiente.

## Salidas

Plan trazable priorizado y escenarios verificables.

## Condición de finalización

Los criterios críticos tienen un escenario reproducible, o una brecha con responsable identificado. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
