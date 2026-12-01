---
name: ibmi-change-triage
description: 'Clasifica solicitudes IBM i en L1, L2 o L3 según riesgo funcional, datos, contratos, batch, integraciones e incertidumbre.'
---

# change-triage

## Cuándo usar

Recibir un pedido de corrección, cambio o modernización.

## Objetivo

Seleccionar el nivel y la ruta mínimos que cubran el riesgo conocido.

## Entradas y prerrequisitos

Petición, alcance, fuentes o diff disponible. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Describe el resultado esperado, objetos afectados y datos faltantes. Localiza las evidencias mínimas.
2. Evalúa comportamiento, persistencia, formatos e interfaces, batch, transacciones, integraciones, complejidad e incertidumbre.
3. Asigna L1 para cambios locales de bajo riesgo, L2 para cambio acotado y L3 para alto riesgo. Usa la clasificación más conservadora ante incertidumbre material.
4. Indica si OpenSpec aporta trazabilidad, el agente y skills de trabajo, los workflows y las condiciones para reclasificar.

## Contrato de salida

Nivel, justificación, riesgos, incógnitas, skills, agente, workflow y decisión OpenSpec.

## Evidencia

Cita fuentes o alcance confirmado, y nombra de forma explícita la evidencia necesaria para reducir la incertidumbre. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

La cantidad de líneas no determina el nivel. Un diagnóstico inicial puede cambiar con nueva evidencia.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/change-management.md)
- [Plantilla](../../../docs/ai-engineering/templates/change-proposal.md)
