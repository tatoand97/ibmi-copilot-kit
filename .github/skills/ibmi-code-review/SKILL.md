---
name: ibmi-code-review
description: 'Revisa cambios IBM i, diffs y PR de RPG, CL, COBOL, SQL y DDS, con riesgos de regresión, seguridad y compatibilidad.'
---

# code-review

## Cuándo usar

Revisar un cambio local o el diff aportado de un PR.

## Objetivo

Detectar problemas accionables con evidencia.

## Entradas y prerrequisitos

Diff, base, fuentes afectadas, clientes directos, criterios y evidencias de validación si existen. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Delimita el diff y clasifica objetos afectados. Contrasta la especificación y el alcance solicitado.
2. Compara errores, contratos, datos, transacciones, layouts, binding e indicadores con baseline. Revisa acceso a datos, mensajes sensibles y comportamiento operativo.
3. Identifica escenarios faltantes, regresiones plausibles y verificación pendiente. Confirma la relación causal antes de reportar un defecto.
4. Ordena hallazgos por severidad. Separa las observaciones y la cobertura incompleta de los defectos acreditados.

## Contrato de salida

Hallazgos con ruta, línea, severidad, evidencia, consecuencia y recomendación. Incluye alcance y cobertura.

## Evidencia

Cita el diff y, cuando corresponda, la línea o artefacto que demuestra el contrato violado. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Sin diff suficiente o baseline, devuelve incógnitas y evita inferir defectos solo por estilo.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/pull-request-review.md)
- [Plantilla](../../../docs/ai-engineering/templates/code-review.md)
