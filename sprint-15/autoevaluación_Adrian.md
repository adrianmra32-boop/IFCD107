# Autoevaluación · Sprint 15 (Adrián)

> **Borrador de referencia (10/12/2026)** con las cifras reales de la versión de referencia. Adrián debe leerlo, corregir lo que no sea cierto y hacerlo suyo.

## Estado real del entregable
- **Qué hay:** comparación de 12 recuperadores (TF-IDF y BM25, con cambios de algoritmo, parámetros y tamaño de fragmento) más una fila de azar, sobre `data/corpus.csv` (425 fragmentos) y 13 preguntas de desarrollo. Métrica única Hit@3, desviación por bootstrap (200 remuestreos, semilla 42). Todo en `03_modelos.ipynb`, `registro.csv` (13 filas) y `metadatos.json`.
- **Resultado:** candidato `TFIDF_palabras` (el baseline), desarrollo 0,692 ± 0,144; 11 de 12 modelos empatan con él dentro del ruido. En el reservado de la primera versión (10 directas con respuesta en el corpus), medido una vez: 0,400 (4/10). **No llega al 0,80 de la ficha.**
- **Lo que no hay:** modelo de embeddings (no se pudo ejecutar), currículos canarios del BOC en el corpus, generación de texto ni medida de fidelidad (S16). Mi cuaderno anterior de la tabla de 21 centros se ha quitado: no era el asistente.
- **Pendiente para S16:** medir la versión 2 del reservado (`set_evaluacion_reservado_v2.csv`, sin usar), mejorar los fallos por mezclar DAM, DAW y ASIR, añadir el BOC.

## Autoevaluación por criterios
- **Modelado y experimentación:** **3 / 4** — comparación ordenada con regla de elección escrita antes; ningún modelo supera al baseline más que el ruido.
- **Registro y trazabilidad (`registro.csv` y `metadatos.json`):** **3 / 4** — una sola métrica, 13 filas con sus parámetros y huella de datos; coinciden con `metadatos.json`.
- **Reproducibilidad y código (`src/recuperadores.py`, README, `requirements.txt`):** **3 / 4** — se ejecuta de arriba abajo desde un clon; no probado en Windows ni con embeddings.
- **Documentación y autocrítica:** **3 / 4** — `justificacion_candidato.md` recoge el resultado, los fallos y los límites (test de 10 preguntas, sin BOC).
