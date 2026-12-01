# Preservación legacy

1. Antes de editar, identifica el encoding/CCSID, finales de línea, layout de exportación y formato. Conserva secuencias, columnas, whitespace, márgenes y continuaciones de RPG, COBOL y DDS cuando apliquen.
2. Aísla el cambio permitido. Preserva estructura de miembros, parámetros y nombres, interfaces, identificadores de formato y valores compartidos. Compara precondiciones, efectos y errores con la línea base.
3. Identifica dependencias de compilación por copybook, DSPF, PRTF, PF/LF, binder o SQL embebido. Un include condicional o una biblioteca operativa inesperada puede cambiar el objeto final.
4. Evita conversión automática de RPG fixed a free y normalización de archivos. Si el editor no puede preservar la representación, marca el archivo para gestión por el operador.
5. En modernización define equivalencia con entradas, resultados, efectos laterales, fallos y datos de reconciliación. Registra excepciones con decisión de SME y criterios medibles.
6. Revisa la porción del diff y sus consumidores. La [skill de columnas RPG](../../../.github/skills/ibmi-fixed-format-safety/SKILL.md) amplía los controles por región.
