# Gestión progresiva de cambios

El agente [ibmi-change-triage](../../../.github/agents/ibmi-change-triage.agent.md) identifica alcance, riesgo e incertidumbre y entrega nivel, justificación, riesgos, agente, skills, workflow y decisión OpenSpec. Evalúa persistencia, compatibilidad, consumidores, batch, transacciones, integraciones y complejidad. Escala ante incertidumbre material. Repite la clasificación si cambia el alcance.

| Nivel | Cuándo | Ruta | OpenSpec |
| --- | --- | --- | --- |
| L1 · Lightweight | Comentario, documentación o ajuste local con semántica preservada | Pedido → analizar → implementar → revisar | Fuera de la ruta L1 |
| L2 · Structured | Cambio funcional localizado, con contratos y radio de impacto conocidos | Pedido → impacto → aceptación breve → implementar → revisar | Lite si agrega trazabilidad |
| L3 · Full Specification | Formatos PF/LF, interfaces, cálculo financiero, transacciones, integraciones, migración, batch crítico o cambio transversal | Explorar → proponer → especificar → diseñar → tareas → aplicar → verificar → archivar | Full |

Una modificación de una sola línea que cambie el criterio de selección de un batch crítico se clasifica por su efecto, igual que un cambio de precisión en un cálculo financiero. Si se requiere un delta de capacidad mantenida, usa Full. Consulta la [guía OpenSpec](../../../openspec/README.md) y [WF-03](feature-development.md).

La elección de nivel y verificación se actualiza con nueva evidencia. El cierre requiere resultados o evidencia adecuada al nivel. Identifica verificaciones no realizadas, quién las realizará y cuándo impiden el cierre.
