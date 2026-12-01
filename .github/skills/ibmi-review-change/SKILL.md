---
name: ibmi-review-change
description: 'Revisa un diff IBM i o un pull request aportado por el usuario.'
disable-model-invocation: true
---

# review-change

## Cuándo usar y objetivo

Invocación manual para WF-05. Revisa un diff IBM i o un pull request aportado por el usuario.

## Entradas y prerrequisitos

Diff, baseline y criterios o especificación aplicable. Selecciona `ibmi-reviewer` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/pull-request-review.md) y confirma su alcance.
2. Aplica [code-review](../ibmi-code-review/SKILL.md), [impact-analysis](../ibmi-impact-analysis/SKILL.md) según las entradas disponibles.
3. Contrasta el cambio con interfaces, layouts, transacciones, errores y criterios vigentes. Ordena los hallazgos por severidad.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Hallazgos accionables con ubicación y cobertura pendiente.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
