---
description: 'CL, CLLE y CLP, programas de control y batch'
applyTo: '**/*.[cC][lL], **/*.[cC][lL][lL][eE], **/*.[cC][lL][pP]'
---

# CL, CLLE y CLP, programas de control y batch

- Identifica PGM/PARM, DCL, parámetros posicionales, tipos, longitud, CHGVAR y límites del alcance. Conserva comillas, continuaciones y expresiones de sustitución.
- Traza CALL y sus argumentos. Distingue objeto literal, biblioteca calificada, resolución por `*LIBL` y nombres en variables. Inspecciona ADDLIBLE, CHGLIBL y bibliotecas actuales cuando aparezcan.
- Revisa MONMSG de ámbito de programa y posterior al comando, etiquetas, GOTO, IF y DO. Conserva escapes y manejo de mensajes.
- Para OVRDBF registra FILE, TOFILE, miembro, OVRSCOPE y eliminación del override. Para SBMJOB registra CMD, JOBD, JOBQ, contexto heredado, parámetros, mensajes y límites entre job emisor y job sometido. Documenta scheduler y configuración externa como desconocidos si no hay evidencia.
