
# Sprint 15 · Entregable

## Reto
Evaluar distintos recuperadores de información sobre `corpus.csv` y `set_desarrollo.csv` (FP Informática en Canarias) usando **Hit@3** y **200 remuestreos bootstrap**, registrando los experimentos y guardando los metadatos del mejor candidato.

## Qué se entrega
- `03_modelos.ipynb`: cuaderno de experimentación, comparativa de recuperadores y generación de `metadatos.json`.
- `registro.csv`: tabla de experimentos de recuperación con `modelo`, `parametros`, `hit@3`, `desviacion` y `tiempo`.
- `metadatos.json`: resumen del recuperador mejor posicionado en `registro.csv`.
- `src/recuperadores.py`: implementación de los recuperadores y funciones de evaluación.
- `autoevaluacion_Adrian.md`: autoevaluación ajustada al estado real del sprint.

## Quién hizo qué
- **Adrian:** implementación en `src/recuperadores.py` y `03_modelos.ipynb`, ejecución de experimentos, limpieza de `registro.csv`, generación de `metadatos.json` y redacción de la autoevaluación.

## Cómo reproducirlo
1. Abre `03_modelos.ipynb` en Google Colab y asegúrate de tener disponibles `corpus.csv`, `set_desarrollo.csv` y `src/recuperadores.py`.
2. Ejecuta las celdas en orden desde el inicio hasta la exportación de `registro.csv` y `metadatos.json`.
3. Comprueba que `registro.csv` y `metadatos.json` coinciden y súbelos junto con `03_modelos.ipynb` y `src/recuperadores.py` a GitHub.
