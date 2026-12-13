# Sprint 16 · Entregable

- **Reto:** Entrega final: evaluar, demostrar y documentar el asistente de normativa de FP (DAM, DAW, ASIR). Individual: Adrián.
- **Qué se entrega:** `04_evaluacion.ipynb` (evaluación final del candidato de S15 en el set reservado v2, análisis de fallos, función `consultar()` para la demostración y límites) y `hit3_por_documento.png` (se genera al ejecutarlo).
- **Quién hizo qué:** Adrián Rodríguez (proyecto individual).
- **Cómo reproducirlo:** desde la raíz, `pip install -r requirements.txt` y `jupyter nbconvert --to notebook --execute --inplace sprint-16/04_evaluacion.ipynb` (o abrirlo y *Ejecutar todo*). Necesita `sprint-15/modelo_candidato.joblib` y `data/corpus.csv`.
- **Demostrador:** `../demostrador/` (chat Streamlit con cita y enlace al BOE). Se abstiene («No consta») solo con una lista de temas fuera del corpus (centros, precios, plazos, becas, islas) y rechaza intentos de engaño por frases clave. Medido sobre el reservado v2: **0 de 12** preguntas sin respuesta y **2 de 3** engaños bien tratados. Es un límite real: la abstención por lista no generaliza.
- **Qué no hace todavía:** no genera respuestas; el corpus no tiene los currículos canarios (BOC). Ver el apartado 4 del cuaderno.
