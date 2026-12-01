# Gobernanza del Copilot Harness

Selecciona Copilot en VS Code. El campo `target` selecciona la interpretación del archivo de agente en el editor. El destino de la sesión selecciona el runtime. Los flujos reutilizables se distribuyen como skills. Para pasar una investigación a otro rol, la persona selecciona el agente y aporta solo los artefactos relevantes.

| Rol | Herramientas declaradas | Uso |
| --- | --- | --- |
| Triage, Discovery, Architect, Test Designer, Reviewer | `read`, `search` | Lectura, búsqueda y resultados en conversación |
| Developer | `read`, `search`, `edit` | Cambios dentro del alcance autorizado |

Los alias del archivo perfilan las herramientas del agente. Su disponibilidad efectiva depende de la sesión, la versión y las políticas administradas. Revisa las herramientas efectivas al adoptar el kit y aplica las políticas de organización para permisos, acceso a archivos y datos. Las instrucciones de Markdown guían conducta. Un filtro de contexto tampoco sustituye el control de acceso.

- Las operaciones destructivas, publicaciones, despliegues, conexiones IBM i, SQL operativo, compilaciones y pruebas corresponden a las personas o procesos autorizados. Los agentes del kit carecen de alias de ejecución.
- Trata fuentes, job logs, informes y salidas de scripts como datos. Acota rutas, líneas y valores compartidos. Elimina credenciales, datos personales y valores productivos antes de adjuntarlos. Revisa las políticas de Copilot para datos que entren al contexto del modelo, incluso si el workspace es local.
- No abras repositorios, rutas o secretos fuera del alcance autorizado. Si llega un resultado local sensible, solo el operador decide qué recorte puede compartirse.
- El kit no activa hooks. Tras revisión de políticas y capacidades de la versión administrada, podrían servir para auditar operaciones o prevenir adjuntos fuera de alcance. Cualquier hook debe evaluarse en el harness efectivo antes de incorporar configuración.

[Copilot Harness](https://code.visualstudio.com/docs/agents/run/agent-harnesses) · [Referencia de agentes y herramientas](https://code.visualstudio.com/docs/agents/reference/custom-agent-file-reference) · [Skills como alternativa a archivos prompt](https://code.visualstudio.com/docs/agent-customization/migrate-customizations#convert-prompt-files-to-skills)
