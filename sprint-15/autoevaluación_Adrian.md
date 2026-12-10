# Autoevaluación · Sprint 15 (Adrian)

## Estado real del entregable
- **Recuperación y experimentos:** se ha trabajado sobre `corpus.csv` (445 fragmentos) y `set_desarrollo.csv` utilizando `src/recuperadores.py` y el cuaderno `03_modelos.ipynb`. Se evaluaron configuraciones de recuperación midiendo **Hit@3** con **200 remuestreos bootstrap** y semilla `42`, registrando los resultados en `registro.csv` y exportando el mejor candidato en `metadatos.json`.
- **Limpieza y coherencia:** se limpiaron las filas antiguas del formato de clasificación (`12` columnas / `accuracy`) que mezclaban esquemas incompatibles y se unificó el registro con los campos de recuperación (`modelo`, `parametros`, `hit@3`, `desviacion`, `tiempo`).
- **Pendientes / límites conocidos:**
  - Las diferencias entre varias configuraciones de recuperación quedan dentro del margen de ruido/desviación bootstrap dado el tamaño del conjunto de desarrollo, por lo que conviene interpretar las mejoras con cautela.
  - Quedan por cerrar la unificación definitiva de la ficha/backlog y la documentación complementaria indicada en la revisión docente.

## Autoevaluación por criterios (ajustada a lo verificado)
- **Modelado y experimentación:** **3 / 4** — Se implementaron y compararon recuperadores (`TF-IDF`, `BM25`, variantes de parámetros y fragmentación) con `Hit@3` y bootstrap en `03_modelos.ipynb`, aunque persiste margen de mejora y sensibilidad al tamaño de muestra.
- **Registro y trazabilidad (`registro.csv` y `metadatos.json`):** **3 / 4** — Se corrigió la estructura de `registro.csv` y se generó `metadatos.json` a partir del mejor resultado registrado; se revisó la coherencia entre ambos ficheros.
- **Reproducibilidad y código (`src/recuperadores.py` y `README.md`):** **2 / 4** — Se creó `src/recuperadores.py` y se ejecutó el flujo en Colab, pero la reproducción completa depende de ejecutar las celdas en orden y actualizar los textos guía del `README.md`.
- **Documentación y autocrítica:** **3 / 4** — Se señalan de forma explícita las limitaciones del experimento, la dispersión bootstrap y los puntos pendientes antes de avanzar en el proyecto.
