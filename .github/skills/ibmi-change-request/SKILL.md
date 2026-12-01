---
name: ibmi-change-request
description: 'Tria un cambio IBM i y coordina impacto, especificación, desarrollo y revisión.'
disable-model-invocation: true
---

# change-request

## Cuándo usar y objetivo

Invocación manual para WF-03. Tria un cambio IBM i y coordina impacto, especificación, desarrollo y revisión.

## Entradas y prerrequisitos

Solicitud, alcance inicial y criterio de aceptación si existe. Selecciona `ibmi-change-triage` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/feature-development.md) y confirma su alcance.
2. Aplica [change-triage](../ibmi-change-triage/SKILL.md), [impact-analysis](../ibmi-impact-analysis/SKILL.md), [openspec-management](../ibmi-openspec-management/SKILL.md) según las entradas disponibles.
3. Clasifica, define el estado actual y selecciona la ruta L1, L2 o L3. Para implementación autorizada, el operador selecciona Developer y aporta los artefactos resultantes.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Nivel, alcance y artefactos de la etapa actual con riesgos y criterios de aceptación.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
