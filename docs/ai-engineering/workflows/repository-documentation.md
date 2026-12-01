# WF-07 · Documentación del repositorio

## Entradas

Fuentes, evidencia determinista acotada, documentación vigente y revisión de referencia.

## Agentes y skills

Empieza con [`ibmi-discovery`](../../../.github/agents/ibmi-discovery.agent.md). Selecciona las skills según el caso: [repository-discovery](../../../.github/skills/ibmi-repository-discovery/SKILL.md), [rpgle-analysis](../../../.github/skills/ibmi-rpgle-analysis/SKILL.md), [cobol-analysis](../../../.github/skills/ibmi-cobol-analysis/SKILL.md), [dependency-analysis](../../../.github/skills/ibmi-dependency-analysis/SKILL.md), [dds-analysis](../../../.github/skills/ibmi-dds-analysis/SKILL.md), [db2-analysis](../../../.github/skills/ibmi-db2-analysis/SKILL.md).

## Pasos

1. Localiza documentos afectados y fuentes cambiadas. Delimita contexto por programa, flujo o capacidad.
2. Extrae información verificable antes de redactar. Relaciona programas, objetos, controles, estructuras de datos y dependencias.
3. Propón la actualización en la conversación desde Discovery. El operador usa Developer para aplicar ediciones de documentación autorizadas.
4. Revisa hechos, inferencias, decisiones y vacíos. Elimina duplicación de descripciones mediante enlaces y actualiza el origen y revisión de la evidencia.

## Salidas

Actualización de conocimiento, mapa de relaciones y vacíos trazables.

## Condición de finalización

Los cambios describen el estado que puede verificarse y enlazan el origen de las afirmaciones técnicas. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
