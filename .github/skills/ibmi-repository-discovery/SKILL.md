---
name: ibmi-repository-discovery
description: 'Descubre e inventaría un repositorio IBM i o AS400, sus miembros, objetos, build, datos, procesos batch e integraciones.'
---

# repository-discovery

## Cuándo usar

Onboarding, inventario de arquitectura o primera lectura de un área.

## Objetivo

Mapa navegable y acotado del código disponible.

## Entradas y prerrequisitos

Raíz o subárbol, manifiestos de build, exportes y catálogos previamente aprobados si existen. Identifica la raíz y fecha/revisión base. Registra el alcance y las exclusiones.

## Procedimiento

1. Inspecciona nombres, tipos de miembro, configuración y relaciones de build. Registra layouts y extensiones reales, incluidos miembros sin extensión.
2. Contrasta el inventario local autorizado con lecturas de representantes de cada lenguaje. Separa fuente, objeto esperado y objeto operativo acreditado.
3. Agrupa programas, módulos, service programs, PF/LF, DSPF/PRTF y objetos Db2. Sigue puntos de entrada batch, interfaces y exportes sin inferir funcionalidad por nombre.
4. Registra continuaciones, includes ausentes, fuentes irresolubles y dependencias externas. Prioriza los vacíos que impiden comprender el flujo.

## Contrato de salida

Reporte de descubrimiento con alcance, catálogo, mapa de datos e integraciones, lotes, dependencias y vacíos.

## Evidencia

Referencia archivos de build o miembros por ruta y línea. Cita origen y fecha de cualquier catálogo operativo. Aplica el [modelo de evidencia](../../../docs/ai-engineering/analysis/evidence-model.md).

## Limitaciones

El inventario local puede omitir objetos compilados, scheduler, bibliotecas o procesos que no están versionados.

## Referencias

- [Workflow](../../../docs/ai-engineering/workflows/repository-onboarding.md)
- [Plantilla](../../../docs/ai-engineering/templates/repository-discovery-report.md)
