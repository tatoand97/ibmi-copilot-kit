---
name: ibmi-test-design
description: 'Diseña pruebas IBM i, casos positivos, negativos, límites, regresión, transacciones, batch e integridad de datos.'
---

# test-design

## Cuándo usar

Diseñar validación de un cambio o una regresión legacy.

## Objetivo

Producir casos reproducibles para ejecución autorizada.

## Entradas y prerrequisitos

Criterios de aceptación, mapa de impactos, baseline y contratos disponibles. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Vincula requisitos y ramas con escenarios observables. Distingue comportamiento actual confirmado y resultado esperado.
2. Cubre positivos, errores, datos faltantes, cero filas, tamaños y precisión límite, formatos o parámetros afectados. Define condiciones de datos y job.
3. Incluye batch, reintento, concurrencia, rollback y reconciliación según riesgos. Usa datos sintéticos y registra efectos laterales.
4. Por caso define datos, setup, pasos, resultado, evidencia, prioridad y limpieza autorizada. Señala quién ejecuta y qué queda pendiente.

## Contrato de salida

Plan con trazabilidad, casos priorizados, datos, evidencias esperadas y estado pendiente.

## Evidencia

Cita requisito, rutina, DDS o sentencia cuya rama motiva cada familia de casos. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

El diseño no acredita ejecución ni resultados.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/test-design.md)
- [Plantilla](../../../docs/ai-engineering/templates/test-plan.md)
