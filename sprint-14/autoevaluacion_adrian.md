# Autoevaluación · «Ficha y datos» (Sprint 14)

> Hoja de **Adrián Rodríguez** (proyecto individual). Rellénala al cerrar el sprint, con lo que de verdad tengas hecho. La coevaluación no se hace al ser un proyecto individual: el criterio de metodología se evalúa con tu tablero, tus sprints completos, tu retrospectiva escrita y tus commits.

## 1. Autoevaluación

**Nombre:** Adrián Rodríguez

**Repaso rápido:**

| Pregunta | Mi respuesta (sí / no / en parte, y una frase de evidencia) |
|---|---|
| ¿La ficha se entregó antes de las 14:30 del día 1 y tiene el **go** del docente? | Sí; se ha entregado la ficha de proyecto acotada al MVP de Asistente de FP en fecha 26/11/2026.|
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? |Sí; se utilizan fuentes oficiales (TodoFP y BOC) con licencia de reutilización y CC BY 4.0 verificadas mediante script de descarga. |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? |Sí; incluye depuración de centros a 17 filas contrastadas y deduplicación por hash SHA-256. |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? |Sí; se han definido las métricas de Faithfulness $\ge 0.85$ y Hit Rate@3 $\ge 0.80$ en la ficha |
| ¿La partición evita fugas (el set reservado sin abrir)? |Sí; se cuenta con un set ciego de 45 preguntas reservado estrictamente para la evaluación final en el Sprint 16. |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? |Sí; el backlog abarca tareas de descarga, chunking, evaluación y despliegue del asistente RAG. |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? |Sí; se contemplan riesgos de extracción de PDFs, alucinaciones del LLM, carga individual y cumplimiento de la AI Act. |
| ¿El repositorio tiene README, `requirements.txt` y commits en varios días? | |
| ¿He escrito la retrospectiva del sprint y su acción concreta? |Sí; se han analizado las cargas de trabajo individuales y optimizado el pipeline para el Sprint 15.    |

**Puntúate de 1 a 4:**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica |4|El pipeline RAG está acotado y estructurado correctamente con embeddings y recuperación basada en normativas oficiales. | Mantener rigurosidad en las pruebas de hiperparámetros.|
| Reproducibilidad |4|Todas las fuentes tienen enlaces exactos, huellas SHA-256 y requisitos documentados en el repositorio. |Ampliar la automatización completa con un script maestro de ejecución. |
| Análisis y comunicación al cliente |4|La pregunta de negocio y las métricas de ahorro de tiempo están claramente cuantificadas frente a la búsqueda manual. |Refinar la interfaz de usuario en el demostrador del Sprint 18. |
| IA responsable |4|Se verifica la ausencia de datos personales y se implementa control estricto de alucinaciones basadas exclusivamente en contexto. |Añadir avisos de transparencia más visibles en la interfaz. |

- **Lo que más me costó fue**
- Lo que más me costó fue la extracción y estructuración de los datos normativos de los PDFs oficiales de los Reales Decretos y Decretos autonómicos, porque su formato exige parsers precisos para evitar errores en las tablas de módulos y horas.
- **He usado IA para** He usado IA para estructurar el código de limpieza y parseo de los documentos, y lo que he comprobado a mano es la veracidad de los enlaces de descarga oficiales, las licencias y el contenido exacto del set reservado de evaluación.
