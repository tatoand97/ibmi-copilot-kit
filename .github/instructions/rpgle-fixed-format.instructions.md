---
description: 'Preservación de columnas de RPG fixed y mixed'
applyTo: '**/*.[rR][pP][gG], **/*.[rR][pP][gG][lL][eE], **/*.[sS][qQ][lL][rR][pP][gG], **/*.[sS][qQ][lL][rR][pP][gG][lL][eE]'
---

# Preservación de columnas de RPG fixed y mixed

Aplica estas reglas a líneas fixed y a regiones de formato incierto. Identifica la variante y los márgenes del miembro por su contenido y representación original. Si existen prefijos de exportación, identifica su layout antes de interpretar coordenadas.

- Conserva secuencia, tipo de especificación, posiciones de factores y opcode, indicadores de condición/resultado, márgenes y áreas de comentario. Consulta la distribución de la especificación y del dialecto reales.
- Mantén espacios, tabulaciones existentes, columnas, finales de línea y encoding. Evita trim, autoformat, alineación global y conversión a free. Registra líneas afectadas y revisa carácter por carácter los campos sensibles.
- Revisa continuaciones y bloques vecinos, directivas condicionales, edit codes, formatos I/O, combinación de indicadores y referencias de cálculo. Detén la edición de la región si el layout no es identificable con confianza.
