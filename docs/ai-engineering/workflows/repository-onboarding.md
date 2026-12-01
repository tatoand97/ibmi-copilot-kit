# WF-01 · Descubrimiento del repositorio

## Entradas

Raíz o subárbol, layout conocido, exclusiones y metadatos locales autorizados.

## Agentes y skills

Empieza con [`ibmi-discovery`](../../../.github/agents/ibmi-discovery.agent.md). Selecciona las skills según el caso: [repository-discovery](../../../.github/skills/ibmi-repository-discovery/SKILL.md), [dependency-analysis](../../../.github/skills/ibmi-dependency-analysis/SKILL.md), [dds-analysis](../../../.github/skills/ibmi-dds-analysis/SKILL.md), [db2-analysis](../../../.github/skills/ibmi-db2-analysis/SKILL.md), [cl-batch-analysis](../../../.github/skills/ibmi-cl-batch-analysis/SKILL.md).

## Pasos

1. Inspecciona la estructura, Git y configuraciones existentes. Identifica build, bibliotecas declaradas, nombres, extensiones y lenguajes.
2. Inventaría las fuentes, relaciona objetos y artefactos de build y comprueba los puntos de entrada de una muestra representativa.
3. Identifica dependencias, estructuras Db2, procesos batch e integraciones. Usa inventario y referencias deterministas disponibles antes de sintetizar. Revisa las relaciones críticas en fuente.
4. Entrega mapa, catálogo y fuentes de evidencia. Registra dependencias sin resolver y áreas sin cobertura. Conserva las fuentes.

## Salidas

Reporte de descubrimiento y de dependencias, más incertidumbres con responsable o fuente esperada.

## Condición de finalización

El alcance, las áreas no examinadas, el inventario de objetos y las relaciones más importantes están identificados y citados. Consulta el [modelo de evidencia](../analysis/evidence-model.md).
