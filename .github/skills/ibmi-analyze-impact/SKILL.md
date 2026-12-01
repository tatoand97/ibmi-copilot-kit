---
name: ibmi-analyze-impact
description: 'Evalúa consumidores, contratos, datos, batch y transacciones afectados por un cambio IBM i.'
disable-model-invocation: true
---

# analyze-impact

## Cuándo usar y objetivo

Invocación manual para WF-03. Evalúa consumidores, contratos, datos, batch y transacciones afectados por un cambio IBM i.

## Entradas y prerrequisitos

Cambio propuesto o diff, baseline y objetos inicialmente afectados. Selecciona `ibmi-architect` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/feature-development.md) y confirma su alcance.
2. Aplica [impact-analysis](../ibmi-impact-analysis/SKILL.md), [dependency-analysis](../ibmi-dependency-analysis/SKILL.md) según las entradas disponibles.
3. Identifica impactos directos y transitivos y separa destinos ambiguos. Entrega un análisis previo a editar o decidir alcance.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Matriz de impacto, incógnitas, riesgo y cobertura de regresión.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
