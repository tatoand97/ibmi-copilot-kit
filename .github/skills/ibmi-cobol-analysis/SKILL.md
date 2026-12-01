---
name: ibmi-cobol-analysis
description: 'Analiza ILE COBOL, programas, copybooks, LINKAGE, CALL, FILE STATUS y EXEC SQL.'
---

# cobol-analysis

## Cuándo usar

Comprensión, mantenimiento o diseño de regresión de un programa COBOL.

## Objetivo

Identificar contratos físicos y comportamientos dependientes de datos.

## Entradas y prerrequisitos

Fuente, copybooks, caller y catálogo local si existe. Reconoce formato y límites de las divisiones y del área de código.

## Procedimiento

1. Ubica las divisiones y relaciona SELECT/ASSIGN con FD y registros. Enumera modos OPEN y tratamiento de FILE STATUS.
2. Traza WORKING-STORAGE, LINKAGE y USING. Contrasta PIC, USAGE, signo, REDEFINES, OCCURS y parámetros con callers.
3. Sigue COPY y REPLACING. Delimita PERFORM, CALL literal o por identificador, FILE I/O y ramas de errores.
4. Marca EXEC SQL, host variables, indicadores y límites de transacción junto con las rutas fuera del bloque SQL.

## Contrato de salida

Ficha COBOL, contratos de datos y parámetros, dependencias, errores e incógnitas.

## Evidencia

Cita declaración y consumo. Vincula copybook y uso y marca miembros ausentes. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Fuentes parciales, macros y parámetros de compilación pueden cambiar el layout efectivo.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-documentation.md)
- [Plantilla](../../../docs/ai-engineering/templates/program-analysis-report.md)
