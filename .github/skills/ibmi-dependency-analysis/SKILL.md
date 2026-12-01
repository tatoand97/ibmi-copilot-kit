---
name: ibmi-dependency-analysis
description: 'Analiza dependencias IBM i, llamadas estáticas y dinámicas, referencias a objetos, includes, archivos y grafos Mermaid.'
---

# dependency-analysis

## Cuándo usar

Reconstruir relaciones de un programa, área o cambio.

## Objetivo

Inventariar candidatos y distinguir declaración, resolución y uso.

## Entradas y prerrequisitos

Raíz, subconjunto de fuentes, inventario y referencias generadas por el operador cuando estén disponibles. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Establece alcance y procedencia, y cruza el inventario con miembros, binder y configuración de build disponible.
2. Anota dirección, tipo y ubicación. Distingue CALL literal, llamada dinámica, procedimiento prototipado, override e include de compilación.
3. Resuelve solo con evidencia de tipo, identidad y ámbito. Mantén por separado aliases, destinos dinámicos, colisiones y dependencias externas.
4. Agrupa por caller y callee, revisa consumidores directos e identifica ciclos y candidatos para seguimiento.

## Contrato de salida

Aristas trazables, nodos, destinos no resueltos y cobertura. Entrega JSON o Mermaid preexistente cuando esté disponible, junto con análisis.

## Evidencia

Cita el sitio de referencia y la evidencia de resolución. Separa confianza de extracción y resolución. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

Un grafo estático no refleja ejecución, binding final, overrides ni library list efectiva.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-onboarding.md)
- [Plantilla](../../../docs/ai-engineering/templates/dependency-report.md)
