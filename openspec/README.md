# OpenSpec para IBM i

Elige el nivel con la [gestión de cambios](../docs/ai-engineering/workflows/change-management.md). El operador puede preparar en Markdown los cambios bajo `openspec/changes/<change-id>/` y editar los artefactos durante el trabajo. Usa identificadores kebab-case. Las specs vigentes viven en `openspec/specs/<capability-path>/spec.md` y el estado actual en `docs/`.

| Ruta | Cuándo | Artefactos |
| --- | --- | --- |
| L1 | Cambio pequeño de bajo riesgo | Pedido, análisis, implementación y revisión |
| L2 con Lite | Cambio localizado con aceptación trazable en la propuesta y sin delta a una capacidad mantenida | `proposal.md` y `tasks.md` |
| L3 con Full | Alto riesgo o delta de una capacidad mantenida | `proposal.md`, deltas en `specs/` cuando aplique, `design.md` y `tasks.md` |

## Uso con una CLI ya disponible

Los ejemplos corresponden al operador autorizado y a versiones compatibles con esquemas locales y configuración del proyecto.

```text
openspec new change <change-id>
openspec new change <change-id> --schema ibmi-full
openspec status --change <change-id>
openspec instructions proposal --change <change-id>
```

Usa el primer comando para Lite y el segundo para Full. En una gestión manual compatible con la CLI, conserva `schema: ibmi-lite` o `schema: ibmi-full` en `.openspec.yaml` del cambio. Para cambios sin deltas declara `skip_specs: true` en ese archivo si la versión disponible lo admite. En Lite el criterio localizado se conserva en la propuesta. Si OpenSpec exige deltas para un cambio con requisitos de capacidad, usa Full. En Full con equivalencia funcional y sin deltas, documenta en propuesta y diseño los invariantes con los que se demostrará la equivalencia. Si la CLI disponible carece de soporte para omitir el paso de specs mediante esa marca, usa la gestión manual de Markdown y deja la operación CLI pendiente. Evita deltas ficticios.

## Revisión y archivo

Relaciona cada criterio o escenario con tareas y evidencia. Mantén en curso las tareas cuya comprobación esté pendiente. El responsable humano aprueba el cierre y, si procede, ejecuta `openspec archive <change-id>` de forma interactiva. Revisa previamente la fusión de deltas en specs vigentes y conserva el historial en `openspec/changes/archive/`.

- [Personalización](https://github.com/Fission-AI/OpenSpec/blob/main/docs/customization.md)
- [Referencia de comandos](https://github.com/Fission-AI/OpenSpec/blob/main/docs/cli.md)
- [Conceptos y organización](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md)
