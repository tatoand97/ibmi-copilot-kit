---
description: 'SQL y SQL embebido en Db2 for i'
applyTo: '**/*.[sS][qQ][lL], **/*.[sS][qQ][lL][rR][pP][gG], **/*.[sS][qQ][lL][rR][pP][gG][lL][eE], **/*.[sS][qQ][lL][cC][bB][lL], **/*.[sS][qQ][lL][cC][bB][lL][lL][eE]'
---

# SQL y SQL embebido en Db2 for i

- Determina convención de nombres *SYS o *SQL y calificación efectiva. Distingue tabla, vista, índice, constraint, procedimiento y CTE. Trata sinónimos, aliases, esquema actual y biblioteca por separado.
- Sigue EXEC SQL, cursores DECLARE/OPEN/FETCH/CLOSE, SQLCODE, SQLSTATE, indicadores de null, PREPARE/EXECUTE y parámetros. Identifica dónde se forma SQL dinámico y conserva destinos desconocidos.
- Traza aislamiento, locks, commitment control, journaling, COMMIT/ROLLBACK y quién tiene autoridad sobre la transacción. Verifica rutas de error y de cero filas.
- Evalúa selectividad, sargabilidad, índices, sorting, conversiones y volumen de manera cualitativa hasta contar con evidencia autorizada. Confirma release/PTF y opciones de precompilación antes de sugerir sintaxis u opciones específicas.
