# Autoevaluación · «Ficha y datos» (Sprint 14)

> Hoja de **Adrián Rodríguez** (proyecto individual). **Borrador de referencia (10/12/2026):** reescrito con lo que de verdad hay en el repositorio tras la versión de referencia. Adrián debe leerlo, corregir lo que no sea cierto y hacerlo suyo.

## 1. Autoevaluación

**Nombre:** Adrián Rodríguez

**Repaso rápido:**

| Pregunta | Mi respuesta (sí / no / en parte, y una frase de evidencia) |
|---|---|
| ¿La ficha se entregó a tiempo y tiene el **go** del docente? | En parte; la ficha del asistente de normativa de FP (DAM, DAW, ASIR) está en `ficha_proyecto.md`; el visto bueno del docente consta en `revision_docente/`. |
| ¿Los datos son reales, con **fuente y licencia**, y el script o enlace de descarga funciona? | En parte; el corpus son 425 fragmentos de 3 Reales Decretos del BOE (`data/corpus.csv`) y `descargar_datos.py` los regenera con huella SHA-256 `dc5db412…`. Los currículos canarios (BOC) **no están**: las URL antiguas eran de otras materias y las nuevas están sin comprobar. |
| ¿El EDA incluye informe de calidad (nulos, duplicados, sesgos, linaje)? | En parte; `01_eda.ipynb` describe el corpus (tamaño por documento, duplicados, longitudes) y su linaje; no cubre aún los currículos canarios. |
| ¿El baseline usa una métrica técnica definida **antes** de mirar resultados? | Sí; Hit@3 (la de la ficha) con TF-IDF de palabras, en `02_baseline.ipynb`; azar 0,077. |
| ¿La partición evita fugas (el set reservado sin abrir)? | En parte; el reservado de 48 preguntas no se usa para elegir; la primera versión se midió una vez en S15 (0,40) y la versión 2 (`sprint-15/set_evaluacion_reservado_v2.csv`) está sin medir. |
| ¿Hay un backlog de 10–15 historias y el tablero está actualizado? | En parte; `backlog_y_sprints.md` recoge las historias del asistente; falta enlazar el tablero. |
| ¿El registro de riesgos tiene ≥ 5 riesgos específicos? | Sí; `riesgos_eticos.md`. |
| ¿El repositorio tiene README, `requirements.txt` y commits en varios días? | Sí; README y `requirements.txt` rellenados en la versión de referencia; commits en varios días. |
| ¿He escrito la retrospectiva del sprint y su acción concreta? | Pendiente: escribirla yo. |

**Puntúate de 1 a 4:**

| Criterio | Mi puntuación (1–4) | Por qué (una frase) | Qué haría para subir un punto |
|---|---|---|---|
| Corrección técnica | 3 | Corpus y baseline reproducibles sobre el asistente; falta el BOC y el test es muy pequeño. | Añadir los currículos canarios y más preguntas. |
| Reproducibilidad | 3 | Un clon nuevo + `pip install -r requirements.txt` regenera el corpus y los cuadernos corren; no probado en Windows. | Probar en otro equipo. |
| Análisis y comunicación al cliente | 2 | La pregunta de negocio está en la ficha, pero no hay aún una medida de ahorro frente a buscar a mano. | Medir cuánto tarda una persona en las mismas preguntas. |
| IA responsable | 2 | El corpus no tiene datos personales y la licencia (BOE) está anotada; el control de alucinaciones es de S16, aún no existe. | Implementar el «No consta» y medir fidelidad en S16. |

- **Lo que más me costó fue** (completa tú).
- **He usado IA** para (completa tú), y lo que he comprobado a mano es (completa tú).
