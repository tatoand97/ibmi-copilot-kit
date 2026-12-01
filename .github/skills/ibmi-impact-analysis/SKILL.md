---
name: ibmi-impact-analysis
description: 'Evalúa impacto técnico y funcional IBM i, cambio de contrato, consumidores, batch, SQL, DDS, datos y transacciones.'
---

# impact-analysis

## Cuándo usar

Analizar un cambio o revisar su radio de impacto.

## Objetivo

Delimitar efectos directos, transitivos y operativos.

## Entradas y prerrequisitos

Solicitud, baseline, diff o diseño y mapa local de dependencias si existe. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Resume comportamiento actual y previsto. Anota artefactos potencialmente modificados, su tipo y el borde de alcance.
2. Sigue referencias entrantes y salientes por interfaces, formatos, DB, batch, bindings y transacciones. Distingue impactos directos, candidatos y externos.
3. Evalúa compatibilidad, errores, datos existentes, ventanas y coexistencia. Identifica compilaciones y despliegue requeridos como pendientes.
4. Prioriza impactos, asigna responsable para vacíos y propone cobertura de regresión. Escala la clasificación si aparece riesgo material.

## Contrato de salida

Matriz por objeto y consumidor, nivel sugerido, riesgo, mitigación y verificación pendiente.

## Evidencia

Cita el diff o dato previsto, referencia del consumidor y evidencia de alcance. Indica por qué una rama se considera afectada. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Un inventario parcial no demuestra ausencia de consumidores.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/feature-development.md)
- [Plantilla](../../../docs/ai-engineering/templates/impact-analysis.md)
