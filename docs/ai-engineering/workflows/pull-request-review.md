# WF-05 · Revisión de pull request

## Entradas

Diff local o aportado, clave de cambio, baseline, especificación y verificaciones disponibles.

## Agentes y skills

Empieza con [`ibmi-reviewer`](../../../.github/agents/ibmi-reviewer.agent.md). Selecciona las skills según el caso: [code-review](../../../.github/skills/ibmi-code-review/SKILL.md), [impact-analysis](../../../.github/skills/ibmi-impact-analysis/SKILL.md).

## Pasos

1. Lee el diff y mapea miembros, objetos y consumidores afectados.
2. Contrasta criterios y especificación. Revisa contratos, layouts, SQL, errores, batch, transacciones y seguridad.
3. Identifica riesgos de regresión y cobertura faltante. Inspecciona la evidencia aportada y separa lo pendiente.
4. Devuelve hallazgos ordenados por severidad, con ruta, línea, evidencia, impacto y recomendación.

## Salidas

Informe de revisión con hallazgos, alcance, riesgos y cobertura.

## Condición de finalización

Cada hallazgo es accionable y cada falta de evidencia que afecta la conclusión queda identificada. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
