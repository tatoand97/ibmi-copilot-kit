# Ingeniería IBM i con GitHub Copilot

Kit para comprender, documentar, revisar y cambiar sistemas IBM i en VS Code con Copilot Harness. Incluye análisis local, clasificación progresiva y especificaciones cuando el riesgo lo justifica.

## Adopción en un checkout

1. Desde la raíz del checkout real, revisa `git status`, fuentes, build y personalizaciones existentes. Integra la estructura del kit incluyendo `.github/`. Fusiona contenidos si ya existe un archivo equivalente y conserva cambios locales.
2. Ajusta los `applyTo` a las rutas y extensiones reales. Revisa convenciones de exportación, CCSID y continuidad de columnas. Ajusta el [perfil de escaneo](../../scripts/analysis/README.md) cuando existan nombres no estándar.
3. Abre la raíz del checkout en VS Code y usa el destino de sesión Copilot. El [catálogo](architecture/skill-catalog.md) indica las invocaciones. Empieza por `/ibmi-onboard-repository` para inventario o `/ibmi-change-request` para clasificar un cambio.
4. Si ya tienes Python disponible, el operador puede generar los artefactos locales descritos en la [guía de scripts](../../scripts/analysis/README.md) y entregar al agente un recorte aprobado.
5. Para un cambio con especificación, usa la [guía OpenSpec](../../openspec/README.md). Selecciona el esquema según [el nivel y alcance](workflows/change-management.md).

## Arquitectura y operación

- [Arquitectura](architecture/overview.md) · [Harness y seguridad](architecture/harness.md) · [Agentes](architecture/agent-catalog.md) · [Skills](architecture/skill-catalog.md) · [Conocimiento](architecture/knowledge-model.md)
- [Descubrimiento](workflows/repository-onboarding.md) · [Investigación de errores](workflows/bug-investigation.md) · [Desarrollo](workflows/feature-development.md) · [Modernización](workflows/modernization.md) · [Revisión](workflows/pull-request-review.md) · [Diseño de pruebas](workflows/test-design.md) · [Documentación](workflows/repository-documentation.md)
- [Estándar IBM i](standards/ibmi-development.md) · [Preservación legacy](standards/legacy-preservation.md) · [Dependencias](analysis/dependency-model.md) · [Evidencia](analysis/evidence-model.md) · [Referencias comunitarias](community-resources.md)

## Plantillas

- [Descubrimiento del repositorio](templates/repository-discovery-report.md)
- [Análisis de programa](templates/program-analysis-report.md)
- [Informe de dependencias](templates/dependency-report.md)
- [Análisis de impacto](templates/impact-analysis.md)
- [Evaluación de modernización](templates/modernization-assessment.md)
- [Plan de pruebas](templates/test-plan.md)
- [Revisión de código](templates/code-review.md)
- [Propuesta de cambio](templates/change-proposal.md)
