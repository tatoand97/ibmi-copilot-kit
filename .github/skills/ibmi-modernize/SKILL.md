---
name: ibmi-modernize
description: 'Evalúa opciones de modernización IBM i, coexistencia, migración y equivalencia.'
disable-model-invocation: true
---

# modernize

## Cuándo usar y objetivo

Invocación manual para WF-04. Evalúa opciones de modernización IBM i, coexistencia, migración y equivalencia.

## Entradas y prerrequisitos

Capacidad y objetivo de modernización. Selecciona `ibmi-architect` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/modernization.md) y confirma su alcance.
2. Aplica [modernization](../ibmi-modernization/SKILL.md), [dependency-analysis](../ibmi-dependency-analysis/SKILL.md) según las entradas disponibles.
3. Reconstruye una porción verificable del estado actual, compara opciones y define cómo demostrar equivalencia.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Evaluación, estrategia, riesgos y decisiones SME.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
