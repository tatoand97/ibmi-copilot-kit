---
name: ibmi-openspec-management
description: 'Gestiona OpenSpec IBM i, esquemas ibmi-lite e ibmi-full, propuestas, requisitos, escenarios, diseño, tareas y archivo.'
---

# openspec-management

## Cuándo usar

Abrir o mantener artefactos de un cambio trazable L2/L3.

## Objetivo

Mantener alcance, requisitos y evidencias coherentes durante el ciclo.

## Entradas y prerrequisitos

Nivel, ID de cambio, alcance, baseline, criterios y esquema aplicable. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Determina el esquema según el nivel y necesidad de deltas; para L1 cierra el paso de especificación. Consulta la guía OpenSpec.
2. Para Lite redacta propuesta y tareas. Para Full enlaza propuesta, deltas por capacidad, diseño y tareas. Mantén estado actual en docs.
3. Revisa dependencias entre artefactos cuando cambia el alcance. Mantén tareas pendientes hasta disponer de la evidencia requerida.
4. Presenta cambios de especificación y estado de verificación para decisión humana. Identifica capacidades afectadas y deja el archivo para la operación autorizada.

## Contrato de salida

ID, nivel, esquema, artefactos y sus estados, evidencias, cobertura y decisión de archivo.

## Evidencia

Relaciona aceptación, requisito, tarea y evidencia. Registra supuestos y aprobaciones sin presentarlos como hechos técnicos. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

La skill puede trabajar con Markdown local. Las operaciones CLI corresponden al operador autorizado.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/change-management.md)
- [Plantilla](../../../docs/ai-engineering/templates/change-proposal.md)
- [Guía OpenSpec](../../../openspec/README.md)
