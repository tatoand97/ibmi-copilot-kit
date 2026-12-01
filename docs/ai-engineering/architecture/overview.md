# Arquitectura del entorno

| Capa | Origen | Responsabilidad |
| --- | --- | --- |
| Contrato de repositorio | `AGENTS.md` | Preservación, evidencia y gestión de alcance |
| Entrada de Copilot | `.github/copilot-instructions.md` | Enrutamiento a contexto aplicable |
| Lenguajes | `.github/instructions/` | Reglas de RPGLE, CL, COBOL, SQL y DDS por ruta |
| Roles | `.github/agents/` | Responsabilidades y herramientas |
| Procedimientos | `.github/skills/` | Análisis focal, verificación de evidencia e invocaciones |
| Estado actual | `docs/` | Conocimiento, contratos observados y decisiones de SME |
| Cambios | `openspec/` | Propuestas, deltas, diseños y tareas según riesgo |
| Evidencia inicial | `scripts/analysis/` | Extracción local determinista de candidatos |

Parte de la pregunta, el objeto o el diff. Carga instrucciones del lenguaje y la skill aplicable. Rastrear una dependencia implica abrir su origen, la posible definición y el contexto de resolución. Evita cargar todo el repositorio para responder sobre una rutina.

```mermaid
flowchart LR
    A[Fuentes y build local] --> B[Inventario y referencias candidatas]
    B --> C[Contraste con fuente y alcance]
    C --> D[Documentación o análisis de cambio]
    D --> E[Decisiones y criterios]
    E --> F[Implementación y revisión cuando autorizadas]
```

La extracción conserva coordenadas y dudas. La síntesis humana o asistida interpreta las relaciones, documenta vacíos y formula hipótesis. El SME confirma la lectura de negocio y el responsable del cambio decide diseño, verificación y archivo.

[Context engineering de VS Code](https://code.visualstudio.com/docs/agents/guides/context-engineering-guide) · [Instrucciones por ruta](https://code.visualstudio.com/docs/agents/reference/custom-instructions-reference)
