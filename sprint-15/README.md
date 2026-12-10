# Sprint 15 · Entregable

- **Reto:** comparar recuperadores para el asistente de normativa de FP y elegir un candidato. Individual: Adrián.
- **Qué se entrega:** `03_modelos.ipynb`, `registro.csv` (13 filas, 12 de modelos y una de azar), `modelo_candidato.joblib`, `metadatos.json`, `explicacion_modelo.png`, `justificacion_candidato.md`, `set_desarrollo.csv`, `autoevaluación_Adrian.md`. El corpus está en `../data/corpus.csv` y el set reservado de la primera versión en `../sprint-14/` (medido una vez) y la versión 2 en `set_evaluacion_reservado_v2.csv` (sin usar, para S16).
- **Cómo reproducirlo:** desde la raíz, `pip install -r requirements.txt` y `jupyter nbconvert --to notebook --execute --inplace sprint-15/03_modelos.ipynb`.
- **Métrica única:** Hit@3. Candidato: `TFIDF_palabras`; desarrollo 0,692 ± 0,144; test (una vez) 0,400 (4/10).
