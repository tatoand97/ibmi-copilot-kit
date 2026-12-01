# WF-03 · Desarrollo de funcionalidades

## Entradas

Pedido, objetivos, baseline, alcance y criterios observables.

## Agentes y skills

Empieza con [`ibmi-change-triage`](../../../.github/agents/ibmi-change-triage.agent.md). Selecciona las skills según el caso: [change-triage](../../../.github/skills/ibmi-change-triage/SKILL.md), [impact-analysis](../../../.github/skills/ibmi-impact-analysis/SKILL.md), [openspec-management](../../../.github/skills/ibmi-openspec-management/SKILL.md), [test-design](../../../.github/skills/ibmi-test-design/SKILL.md), [code-review](../../../.github/skills/ibmi-code-review/SKILL.md).

## Pasos

1. Comprende el requerimiento. Clasifica L1/L2/L3, ubica el comportamiento actual y documenta el impacto suficiente para el nivel.
2. Para L2/L3, registra interfaz, datos, dependencias y riesgos. Aplica Lite cuando aporte trazabilidad y Full para L3. Para L1 deja el resultado esperado en el pedido.
3. Define diseño proporcional. El operador selecciona `ibmi-developer` para editar solo el alcance autorizado. Si surge riesgo material, vuelve a clasificar.
4. Selecciona `ibmi-test-designer` para diseñar verificación y `ibmi-reviewer` para contrastar diff y aceptación. Registra resultados suministrados y separa verificaciones pendientes.

## Salidas

Diff acotado, aceptación, diseño y especificación aplicables, riesgos, pruebas propuestas y revisión.

## Condición de finalización

El diff coincide con el alcance y los criterios, con hallazgos y verificaciones pendientes explícitos. El cierre de Tareas OpenSpec exige evidencia. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
