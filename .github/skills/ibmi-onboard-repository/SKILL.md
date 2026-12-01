---
name: ibmi-onboard-repository
description: 'Inventaría y documenta un repositorio IBM i desde fuentes y evidencia local.'
disable-model-invocation: true
---

# onboard-repository

## Cuándo usar y objetivo

Invocación manual para WF-01. Inventaría y documenta un repositorio IBM i desde fuentes y evidencia local.

## Entradas y prerrequisitos

Raíz o subárbol y exclusiones autorizadas. Selecciona `ibmi-discovery` en el selector de agentes o aplica sus responsabilidades en la sesión activa.

## Procedimiento

1. Consulta el [workflow](../../../docs/ai-engineering/workflows/repository-onboarding.md) y confirma su alcance.
2. Aplica [repository-discovery](../ibmi-repository-discovery/SKILL.md), [dependency-analysis](../ibmi-dependency-analysis/SKILL.md) según las entradas disponibles.
3. Acota el inventario, identifica lenguajes, objetos, datos y jobs, y devuelve mapa y vacíos. Si ya existe inventario local aprobado, enlázalo.
4. Contrasta la salida con la condición de cierre del workflow y registra pendientes.

## Contrato de salida

Reporte de descubrimiento, dependencias e incertidumbres.

## Evidencia

Usa ruta, línea, evidencia, relación y confianza con el [modelo compartido](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Esta skill guía el flujo usando las herramientas de la sesión activa. El operador selecciona el siguiente agente y transfiere los hallazgos y artefactos aprobados.

## Referencias

- [Agentes](../../../docs/ai-engineering/architecture/agent-catalog.md)
- [Gobernanza](../../../docs/ai-engineering/architecture/harness.md)
