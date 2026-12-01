# Utilidades locales de análisis IBM i

Python 3.11 o posterior y biblioteca estándar. La recopilación se realiza sobre archivos presentes en disco. Solo el operador autorizado ejecuta comandos y decide qué informes compartir. Los JSON pueden incluir nombres internos de miembros, objetos y rutas.

## Ejemplo

Desde la raíz del checkout, con PowerShell. Cambia el directorio de salida para cada corrida y usa los mismos `--root`, `--config` y `--exclude` para el inventario y la extracción.

```powershell
py -3.11 scripts/analysis/inventory_sources.py --root . --output-dir analysis-output/snapshot-a
py -3.11 scripts/analysis/detect_rpg_format.py --root . --output-dir analysis-output/snapshot-a
py -3.11 scripts/analysis/extract_static_references.py --root . --output-dir analysis-output/snapshot-a
py -3.11 scripts/analysis/build_dependency_graph.py --inventory analysis-output/snapshot-a/inventory.json --references analysis-output/snapshot-a/references.json --output-dir analysis-output/snapshot-a
```

En Linux o macOS usa el binario Python 3.11+ que ya esté disponible.

| Comando | Entrada | Salida |
| --- | --- | --- |
| `inventory_sources.py` | Raíz, perfil opcional y exclusiones repetibles | `inventory.json` |
| `detect_rpg_format.py` | Las mismas opciones | `rpg-formats.json` |
| `extract_static_references.py` | Las mismas opciones | `references.json` |
| `build_dependency_graph.py` | Inventario y referencias de la misma captura mediante `--inventory` y `--references` | `dependency-graph.json` y `dependency-graph.mmd` |

Cada CLI requiere `--output-dir`. Los escáneres requieren `--root` y aceptan `--config <archivo.json>` y `--exclude <patrón>` repetible. El estado 0 indica salida completa según el alcance del escáner, 1 un error operativo y 2 un informe parcial o argumentos inválidos. Un informe parcial lleva `partial: true` y diagnósticos. El grafo comprueba coincidencia de rutas, bytes, lenguaje y encoding detectado entre los insumos. Usa el mismo perfil y alcance en ambas corridas. Si los informes ya existen, elige otro directorio. Los scripts solo crean sus salidas explícitas y excluyen de la exploración la carpeta de salida y los nombres usuales de VCS, dependencias y build. Omite symlinks y junctions en el árbol escaneado.

## Perfil JSON opcional

```json
{
  "exclude": ["export/private", "archive/*"],
  "rules": [
    {"pattern": "export/QRPGLESRC/*", "language": "rpg", "encoding": "cp037"},
    {"pattern": "src/legacy/*", "language": "cl"}
  ],
  "objects": [
    {"path": "src/legacy/LOADORD", "kind": "program", "name": "APPLIB/LOADORD"}
  ]
}
```

Los valores son ejemplos y no representan un repositorio real. Las reglas se aplican por orden y gana la primera. Los globs usan rutas relativas con `/`, respetan mayúsculas y `*` puede abarcar separadores. En los prefijos `**/` también se acepta la raíz. Sin una regla, el lenguaje se deduce por extensión con independencia de mayúsculas. Valores de `language` disponibles: `rpg`, `sqlrpg`, `cl`, `cobol`, `sqlcobol`, `sql`, `dds`. Un codec configurado es una declaración del operador. En su ausencia se reconoce BOM, ASCII o UTF-8 estricto. Otros encodings se registran como desconocidos. Para miembros EBCDIC exportados sin delimitadores de línea, usa una representación de texto autorizada que conserve los márgenes.

Declara resoluciones de objeto comprobadas en `objects` con clases `program`, `procedure`, `file`, `database`, `sql-procedure` o `include`. Usa el nombre tal como corresponde al alcance observado. Registra un alias sin calificar solo si ese mapeo aplica al conjunto analizado. Las colisiones quedan sin resolver. Para includes explícitos `./` o `../`, el grafo puede enlazar la ruta normalizada dentro del inventario. No enlaza por simple coincidencia del nombre base. En SQL conserva las calificaciones con punto o slash y las comillas de nombres delimitados. Con evidencia de build o catálogo, cita en el reporte humano el origen del perfil usado.

## Cobertura

El inventario registra hash SHA-256, encoding aparente, tamaño, ruta, lenguaje y líneas físicas. El detector reporta señales de `**FREE`, secciones `/FREE` y columnas candidatas. La extracción registra llamadas RPG y CL, EXTPGM/EXTPROC, includes, CALL y COPY COBOL, SQL relacional y CALL, PREPARE/EXECUTE, keywords DDS, overrides y SBMJOB. Una referencia incluye `path`, `line`, `type`, `target_kind`, `value`, `modality` y `confidence`. Para argumentos dinámicos se retiene el símbolo o una etiqueta, no el SQL que podría construirse en runtime.

Los resultados son candidatos léxicos. Las columnas con prefijos de exportación no estándar, macros, continuaciones complejas, llamadas RPG implícitas, CTE o SQL anidados, listas de tablas separadas por comas y configuraciones de ambiente pueden requerir inspección manual. Las salidas no acreditan compilación, ejecución ni resolución de una biblioteca efectiva. Usa el [modelo de dependencias](../../docs/ai-engineering/analysis/dependency-model.md) para interpretar la evidencia.
