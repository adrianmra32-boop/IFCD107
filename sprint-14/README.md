# Sprint 14 · Entregable

- **Reto:** ficha, datos y baseline del asistente de normativa de FP (DAM, DAW, ASIR). Individual: Adrián.
- **Qué se entrega:** `ficha_proyecto.md`, `plan_datos_licencias.md`, `riesgos_eticos.md`, `backlog_y_sprints.md`, `descargar_datos.py` (genera `../data/corpus.csv`), `01_eda.ipynb`, `02_baseline.ipynb`, `set_evaluacion_reservado.csv`, `autoevaluacion_adrian.md`. `datos_fp_informatica_canarias.csv` (21 centros) es solo contexto.
- **Cómo reproducirlo:** desde la raíz, `pip install -r requirements.txt`; después `jupyter nbconvert --to notebook --execute --inplace sprint-14/01_eda.ipynb sprint-14/02_baseline.ipynb`. El corpus se regenera con `python sprint-14/descargar_datos.py`.
- **Cifra del baseline:** TF-IDF de palabras, Hit@3 = 0,692 ± 0,144 en las 13 preguntas de desarrollo (azar ≈ 0,077).
