# Modelo de dependencias

El origen de una referencia es la fuente que contiene la sintaxis. El destino es una referencia candidata hasta que se pueda relacionar con un miembro concreto. Incluso una arista resuelta a fuente depende del alcance declarado del inventario y no acredita que se use el objeto compilado en ejecución.

| Relación | Ejemplos | Resolución que se necesita |
| --- | --- | --- |
| Caller/callee | CL CALL, RPG CALLP, COBOL CALL | Firma, biblioteca, binder o contexto del punto de entrada |
| Archivo | DDS PFILE/JFILE, OVRDBF | Tipo de archivo, nombre, formato, override y alcance |
| Base de datos | SQL JOIN, SQL CALL | Esquema, naming, objeto y configuración de precompilación |
| Include | /COPY, /INCLUDE, COPY | Ruta o miembro, biblioteca y compilación condicional |
| No resuelta | Destino dinámico, colisión o inventario parcial | Artefacto autorizado, configuración o revisión posterior |

La modalidad **static** significa que el texto del operando o clave es localizable. **dynamic** indica variable, operación dinámica o indicio equivalente. **indeterminate** preserva ambigüedad sobre el destino. El grafo conserva la base de resolución y las coordenadas de cada candidato. Su vista Mermaid agrupa aristas visualmente repetidas. El JSON retiene cada ocurrencia.

Para un reporte de impacto, cita la referencia entrante y saliente y anota build, definición, evidencia runtime autorizada y posibles alternativas. Revisar solo el grafo no basta para descartar consumidores dinámicos u objetos externos. Consulta la [referencia de los scripts](../../../scripts/analysis/README.md).
