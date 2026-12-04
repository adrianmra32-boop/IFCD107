## 1. Autoevaluación

**Nombre:** Adrián

### Repaso rápido

| Pregunta | Mi respuesta |
| --- | --- |
| ¿Hay baseline + ≥ 3 modelos + 1 neuronal (o LLM/RAG) con la **misma** partición? | Sí |
| ¿La validación no tiene fuga (temporal en series; sin mezclar fotos del mismo objeto)? | Sí |
| ¿`registro.csv` tiene todas las pruebas y al menos una fila por persona? | Sí |
| ¿Semilla y versiones anotadas; el notebook se ejecuta de arriba abajo? | Sí |
| ¿El candidato está elegido con justificación (rendimiento, coste, explicabilidad)? | Sí |
| ¿El test se evaluó una sola vez, después de elegir? | Sí |
| ¿Hay modelo guardado y primera explicación? | Sí |
| ¿Roles rotados, tablero actualizado y retro con acción concreta? | Sí |

### Puntuación de la rúbrica (1–4)

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
| --- | :---: | --- | --- |
| Corrección técnica | 4 | Se implementaron y compararon correctamente el baseline, 3 modelos clásicos y una red neuronal bajo la misma partición. | Ya alcanza el máximo; mantendría el rigor probando validación cruzada estratificada adicional. |
| Reproducibilidad | 4 | Todas las pruebas están documentadas en `registro.csv` con semilla fija (`42`) y el notebook corre secuencialmente sin errores. | Incluir un archivo de entorno bloqueado (`requirements.txt` con versiones exactas). |
| Análisis y comunicación al cliente | 4 | La elección de la Regresión Logística está bien justificada por simplicidad y explicabilidad junto al gráfico de permutación. | Añadir métricas complementarias como matriz de confusión o curva ROC en el informe final. |
| IA responsable | 4 | Se controló y documentó explícitamente la ausencia de fuga de datos y se priorizó un modelo interpretable. | Incluir un análisis de sesgos por subgrupos (por ejemplo, rendimiento desglosado por isla o modalidad). |

* **Lo que más me costó fue** ajustar los hiperparámetros de los modelos avanzados y verificar la ausencia de fugas de datos, **porque** requería revisar minuciosamente cada iteración y asegurar la consistencia de las particiones.
* **He usado IA para** estructurar la redacción de los informes en Markdown y optimizar el código de visualización, **y lo que he comprobado a mano es** la correcta ejecución del notebook de principio a fin, las métricas en `registro.csv` y la interpretación de la importancia de variables.

---

## 2. Coevaluación

**Trabajo revisado de (persona o equipo):** Adrián  
**Revisado por (yo):** [Tu nombre]

### ¿Está lo que pide el reto?

| Entregable (nómbralo) | ¿Está y se entiende? | Comentario breve |
| --- | :---: | --- |
| `03_modelos.ipynb` | Sí | Código limpio, ordenado y ejecutable de arriba abajo sin errores. |
| `registro.csv` | Sí | Contiene todas las iteraciones, métricas, tiempos y alertas de control bien registradas. |
| `modelo_candidato.joblib` | Sí | Modelo final guardado correctamente y listo para inferencia. |
| `justificacion_candidato.md` | Sí | Explica de forma clara por qué se elige la Regresión Logística frente a modelos más complejos. |
| `explicacion_modelo.png` | Sí | Gráfico claro que muestra el peso de las variables principales (`isla`, `centro`, `municipio`). |

### Puntuación (1–4) de quien revisa

| Criterio | Puntuación | Comentario breve |
| --- | :---: | --- |
| Corrección técnica | 4 | Comparativa muy sólida entre baseline, modelos clásicos y red neuronal con buen control de fuga de datos. |
| Reproducibilidad | 4 | Semilla fijada, datos estructurados y registro exhaustivo que permite replicar cualquier experimento. |
| Análisis y comunicación al cliente | 4 | La justificación del modelo es directa y el gráfico de importancia por permutación facilita mucho la lectura. |
| IA responsable | 4 | Gran criterio al elegir un modelo interpretable y transparente en lugar de una caja negra sin ganancia real. |

* **Lo que está muy bien:** La exhaustividad del archivo `registro.csv` y la claridad con la que se justifica la elección del modelo candidato basándose en el solape estadístico y la explicabilidad.
* **Lo que yo cambiaría, y por qué:** Añadiría una breve nota en el `README.md` sobre cómo cargar el archivo `.joblib` para hacer predicciones nuevas, porque facilitaría su uso directo por parte del cliente.
