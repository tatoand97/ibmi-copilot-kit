---
name: ibmi-modernization
description: 'Evalúa modernización IBM i, arquitectura legacy, deuda técnica, alternativas, migración y equivalencia de comportamiento.'
---

# modernization

## Cuándo usar

Evaluar reemplazo, encapsulación, retiro o migración de una capacidad.

## Objetivo

Proponer alternativas y una estrategia comprobable.

## Entradas y prerrequisitos

Capacidad, evidencia de estado actual, restricciones operativas y objetivos de modernización. Si falta contexto material, registra el vacío con responsable o fuente esperada y continúa solo donde haya evidencia suficiente.

## Procedimiento

1. Delimita el flujo a nivel de interfaces, formatos, llamadas, datos y transacciones. Registra dependencias dinámicas, batch y terceros.
2. Identifica deuda y oportunidades con evidencia. Separa observaciones, reglas candidatas, decisiones SME y opciones de diseño.
3. Compara conservar, encapsular, reemplazar parcialmente, retirar o migrar cuando aplique. Incluye coexistencia, reversión y orden de transición.
4. Define criterios de equivalencia, datos comparables, excepciones aceptadas, responsables y decisiones pendientes.

## Contrato de salida

Evaluación con matriz de alternativas, estrategia, riesgos, equivalencia y condiciones de reversión.

## Evidencia

Vincula cada oportunidad y riesgo con fuentes o restricciones observadas. Para decisiones de negocio, cita aprobación o registra propietario pendiente. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

La evaluación no confirma que exista una ventana, presupuesto o compatibilidad de plataforma.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/modernization.md)
- [Plantilla](../../../docs/ai-engineering/templates/modernization-assessment.md)
