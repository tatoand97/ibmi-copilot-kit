---
name: ibmi-rpgle-analysis
description: 'Analiza RPGLE, RPG ILE, SQLRPGLE, procedimientos, subrutinas, indicadores, parámetros, copybooks y operaciones de archivos.'
---

# rpgle-analysis

## Cuándo usar

Comprensión de un programa, revisión de una rutina o investigación de llamadas.

## Objetivo

Reconstruir interfaz, flujo y efectos del miembro.

## Entradas y prerrequisitos

Miembro, rutina o tramo, caller y copybooks si existen. Confirma dialecto y formato. Carga fixed-format-safety si hay regiones fixed o dudosas.

## Procedimiento

1. Ubica CTL-OPT o H specs, archivos, estructuras y prototipos. Marca el punto de entrada y su interfaz con tipos, orden, opcionales y modos de paso.
2. Delimita DCL-PROC, cálculo principal, BEGSR/ENDSR y control por indicadores. Sigue CALL, CALLP, EXSR y llamadas de procedimientos con su evidencia de enlace.
3. Sigue I/O por formato y clave, rutas de EOF/errores, MONITOR y efectos laterales. Identifica SQL embebido y límites de transacción cuando aparezcan.
4. Relaciona /COPY e /INCLUDE con sus miembros y ramas de compilación. Contrasta rutas alternativas y separa intención de comportamiento observable.

## Contrato de salida

Ficha de programa con interfaz, mapa de rutinas, reglas candidatas, I/O y dependencias.

## Evidencia

Cita declaración y uso, caller y definición cuando estén disponibles, así como ruta y líneas de las ramas de error. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Un prototipo no confirma el binding. El análisis local no determina la library list efectiva.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-documentation.md)
- [Plantilla](../../../docs/ai-engineering/templates/program-analysis-report.md)
