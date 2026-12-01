---
name: ibmi-dds-analysis
description: 'Analiza DDS PF LF DSPF PRTF, formatos, claves, join logical files, indicadores y referencias de campos.'
---

# dds-analysis

## Cuándo usar

Identificar objetos y compatibilidad de layouts o interfaces DDS.

## Objetivo

Documentar dependencias y consumidores de formatos.

## Entradas y prerrequisitos

Miembros DDS, build, consumidores y referencias de datos disponibles. Determina tipo de objeto por layout y build cuando sea posible.

## Procedimiento

1. Identifica archivos, formatos R, campos, orden y primitivas de tipo, longitud y precisión.
2. Traza REF, REFFLD, PFILE y JFILE. Revisa keys, Select/Omit, JOIN y correspondencia de campos.
3. Para DSPF/PRTF identifica campos de entrada o salida, atributos, indicadores, teclas, subfiles y layout de impresión según aplique.
4. Reconcilia cada formato con sus consumidores RPG, COBOL o CL y registra riesgos de nivel de formato, migración, recompilación o coexistencia.

## Contrato de salida

Catálogo de formatos, claves, relaciones, clientes y compatibilidad.

## Evidencia

Cita keyword, formato y línea del consumidor. Distingue relación textual y dependencia de ejecución. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

La identidad de niveles de formato y el objeto instalado requieren evidencia operativa.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-documentation.md)
- [Plantilla](../../../docs/ai-engineering/templates/dependency-report.md)
