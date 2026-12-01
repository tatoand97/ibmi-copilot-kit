---
name: ibmi-investigate-bug
description: 'Investiga un error IBM i, reconstruye el flujo y plantea causa, corrección y regresión.'
disable-model-invocation: true
---

# investigate-bug

## Cuándo usar y objetivo

Invocación manual para WF-02. Investiga un error IBM i, reconstruye el flujo y plantea causa, corrección y regresión.

## Entradas y prerrequisitos

Síntoma, mensaje, momento y programa o job si se conocen. Selecciona `ibmi-discovery` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/bug-investigation.md) y confirma su alcance.
2. Aplica [dependency-analysis](../ibmi-dependency-analysis/SKILL.md), [test-design](../ibmi-test-design/SKILL.md) según las entradas disponibles.
3. Traza el primer flujo plausible, identifica evidencias que distingan hipótesis y propone corrección y pruebas como próximos pasos del workflow.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Hipótesis ordenadas, evidencia, causa confirmada o candidata y plan de regresión.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
