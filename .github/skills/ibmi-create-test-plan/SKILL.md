---
name: ibmi-create-test-plan
description: 'Diseña un plan de pruebas y regresión para un cambio o capacidad IBM i.'
disable-model-invocation: true
---

# create-test-plan

## Cuándo usar y objetivo

Invocación manual para WF-06. Diseña un plan de pruebas y regresión para un cambio o capacidad IBM i.

## Entradas y prerrequisitos

Alcance, criterios y dependencias observadas. Selecciona `ibmi-test-designer` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/test-design.md) y confirma su alcance.
2. Aplica [test-design](../ibmi-test-design/SKILL.md), [impact-analysis](../ibmi-impact-analysis/SKILL.md) según las entradas disponibles.
3. Transforma aceptación y riesgos en casos reproducibles con datos sintéticos y evidencias esperadas.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Plan trazable de pruebas, con ejecución pendiente.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
