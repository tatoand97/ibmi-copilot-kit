---
name: ibmi-fixed-format-safety
description: 'Preserva columnas y formatos de RPG fixed o mixed, especificaciones H F D I C O P, indicadores y márgenes.'
---

# fixed-format-safety

## Cuándo usar

Lectura o edición de miembros RPG con columnas o layout incierto.

## Objetivo

Identificar regiones sensibles y preservar su layout.

## Entradas y prerrequisitos

Miembro y diff si existe, encoding conocido y layout de exportación, si están disponibles. Identifica si existen prefijos de exportación o secuencias antes de asignar columnas.

## Procedimiento

1. Clasifica señales de formato por regiones y distingue las directivas de los comentarios y datos de exportación.
2. Identifica especificaciones, campos de factores, opcode, indicadores y márgenes del dialecto. Ubica continuaciones y comentarios.
3. Para un cambio autorizado, delimita los campos editables y compara posiciones, whitespace, encoding y finales de línea alrededor del diff. Si hay incertidumbre material, devuelve la región para revisión antes de editar.
4. Identifica las rutas de ejecución, I/O y llamadas que usan las columnas o indicadores modificados.

## Contrato de salida

Mapa de regiones, campos sensibles, restricciones de edición y riesgos de regresión.

## Evidencia

Cita rango, columnas observadas y evidencia del layout. Registra una coordenada como desconocida si no se puede alinear el exporte. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

El detector heurístico no reconstruye gramática ni transforma código.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-documentation.md)
- [Plantilla](../../../docs/ai-engineering/templates/program-analysis-report.md)
