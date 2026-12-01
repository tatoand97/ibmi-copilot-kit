# Desarrollo IBM i

- Confirma dialecto, release/PTF, fuente y tipo de objeto. Recupera atributos de build, librerías y dependencias de binding desde evidencia disponible. Registra lo desconocido y el posible impacto.
- Preserva el contrato con consumidores. Revisa orden, tipos, longitudes, escala, valores nulos, parámetros opcionales, modo de paso, formatos de registro, indicadores y tratamiento de errores.
- Traza efectos sobre datos y transacciones. Identifica journaling, commitment control, syncpoints, deadlines o locking solo cuando haya evidencia. Evalúa batch, idempotencia, concurrencia y restart.
- Sigue convenciones locales para nombres y estilo. Para vectores posicionales, copybooks y DDS compara layout con cada consumidor relevante. Evalúa aceptación observable y efecto de despliegue.
- En revisiones indica qué build y pruebas son necesarios y si existe evidencia. En selecciones SQL revisa esquema efectivo, cardinalidad y uso de índices según información local.
- Consulta [preservación legacy](legacy-preservation.md) y elige [nivel de cambio](../workflows/change-management.md) antes de tocar interfaces, persistencia o rutinas críticas.
