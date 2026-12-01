---
name: ibmi-db2-analysis
description: 'Analiza Db2 for i, SQL embebido SQLRPGLE o COBOL, CTE, cursores, procedimientos, transacciones, DDL y SQL dinámico.'
---

# db2-analysis

## Cuándo usar

Rastrear comportamiento SQL, objetos, integridad y riesgos de rendimiento.

## Objetivo

Relacionar sentencias, controles y efectos sin abrir una sesión de datos.

## Entradas y prerrequisitos

SQL, unidad anfitriona, DDL, opciones de precompilación y evidencia autorizada de métricas cuando existan. Identifica modalidad de nombres, calificación y alcance transaccional observables.

## Procedimiento

1. Delimita sentencias y diferencia objetos de CTE, aliases, variables host y candidatos dinámicos. Relaciona DDL de tablas, vistas, índices, constraints y procedimientos.
2. Sigue DECLARE/OPEN/FETCH/CLOSE, PREPARE/EXECUTE y condiciones que alteran el conjunto de datos.
3. Reconstruye SQLSTATE, SQLCODE, cero filas, null, errores y COMMIT/ROLLBACK. Registra aislamiento, locking o commitment control solo si hay evidencia.
4. Rastrea consumidores y riesgos cualitativos de volumen, acceso e índices. Advierte sobre release/PTF y opciones faltantes.

## Contrato de salida

Inventario de operaciones, contratos de datos, riesgos y matriz de transacciones por ruta.

## Evidencia

Cita sentencia, declaración, manejo de error y evidencia de configuración. Marca destinos dinámicos o esquema desconocido. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

El plan de acceso, la disponibilidad del objeto y el rendimiento requieren evidencia externa autorizada.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-documentation.md)
- [Plantilla](../../../docs/ai-engineering/templates/dependency-report.md)
