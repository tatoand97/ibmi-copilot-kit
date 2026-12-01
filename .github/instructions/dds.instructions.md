---
description: 'DDS para PF, LF, DSPF y PRTF'
applyTo: '**/*.[dD][dD][sS], **/*.[pP][fF], **/*.[lL][fF], **/*.[dD][sS][pP][fF], **/*.[pP][rR][tT][fF]'
---

# DDS para PF, LF, DSPF y PRTF

- Determina el tipo de objeto por evidencia del miembro y build. Preserva columnas, especificación A, campos, tipos, longitudes, decimales, referencias y nombres de formatos.
- Para PF y LF revisa key order, acceso y Select/Omit. Para join LF rastrea PFILE/JFILE, JOIN, JFLD y correspondencia de formatos. Revisa REF/REFFLD y clientes que lean o escriban los formatos.
- Para DSPF registra atributos de pantalla, indicadores, teclas, campos I/O, subfiles y formatos referidos. Para PRTF registra posiciones, indicadores, formatos y atributos de impresión. Revisa los programas que conducen ambos tipos.
- Un cambio de formato, clave o layout requiere evaluar consumidores, compatibilidad, datos y orden de despliegue. No infieras equivalencia con DDL ni identidad de niveles de formato sin evidencia.
