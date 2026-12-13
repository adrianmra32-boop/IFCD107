# Asistente de normativa de FP (DAM, DAW, ASIR) · Adrián

> Proyecto individual del curso IFCD107 · Brief 3 «Asistente FP» · Consultoría IA FP (individual)

**Pregunta de negocio:** ¿podemos responder consultas sobre titulaciones, módulos y currículos de FP citando la normativa oficial, con **Hit@3 ≥ 0,80** y **fidelidad ≥ 0,85**, para que alumnado y orientadores resuelvan dudas en segundos?

> **Esta rama es una versión de referencia de S14 y S15** (rehecha desde cero, reproducible desde un clon nuevo). Lee primero [`LEEME_REFERENCIA.md`](LEEME_REFERENCIA.md): dice qué cambió, qué cifras salen y qué falta.

## Equipo
| Persona | Usuario de GitHub | Rol |
|---|---|---|
| Adrián Rodríguez | adrianmra32-boop | Proyecto individual (los cuatro roles) |

## Organización
- `data/corpus.csv`: corpus del asistente (425 fragmentos de 3 Reales Decretos del BOE). Lo genera `sprint-14/descargar_datos.py`.
- `sprint-14/`: ficha, plan de datos, riesgos, `01_eda.ipynb`, `02_baseline.ipynb`, `set_evaluacion_reservado.csv` (48 preguntas, primera versión, **no se usa para decidir**; ya se midió una vez). La versión 2, con las preguntas rehechas el 10/12 y sin usar, está en `sprint-15/set_evaluacion_reservado_v2.csv`.
- `sprint-15/`: `03_modelos.ipynb`, `registro.csv`, `modelo_candidato.joblib`, `metadatos.json`, `explicacion_modelo.png`, `justificacion_candidato.md`, `set_desarrollo.csv` (13 preguntas).
- `src/recuperadores.py`: BM25, TF-IDF y la medida Hit@k.
- `sprint-16/`: `04_evaluacion.ipynb` (evaluación final) y `README.md`.
- `demostrador/`: chat Streamlit (`app.py`), lógica con «No consta» (`logica.py`) y 6 tests. Ejecutar: `streamlit run demostrador/app.py`; tests: `python -m pytest -q demostrador`.
- `sprint-17/`: model card, riesgos y memoria de cierre (`MODEL_CARD.md`, `MEMORIA.md`).

## Cómo reproducir (Python 3.13)
```bash
git clone https://github.com/adrianmra32-boop/IFCD107.git && cd IFCD107
python -m venv venv && source venv/bin/activate        # en Windows: venv\Scripts\activate
pip install -r requirements.txt
python sprint-14/descargar_datos.py                    # opcional: regenera data/corpus.csv (necesita red al BOE) y comprueba la huella
cd sprint-14 && jupyter nbconvert --to notebook --execute --inplace 01_eda.ipynb 02_baseline.ipynb && cd ..
cd sprint-15 && jupyter nbconvert --to notebook --execute --inplace 03_modelos.ipynb && cd ..
```
Los cuadernos funcionan también ejecutados desde la raíz o desde su carpeta (buscan la raíz del repo solos). Las columnas deterministas del registro (modelo, parámetros, huella, Hit@3, desviación) salen iguales; solo cambian fechas y tiempos.

## Entregas
| Sprint | Entregable | Estado |
|---|---|---|
| 14 | Ficha, plan de datos, riesgos, corpus, EDA, baseline, sets de preguntas | Referencia hecha (ver `LEEME_REFERENCIA.md`) |
| 15 | Comparativa de recuperadores (13 filas), candidato, test una vez | Referencia hecha |
| 16 | Evaluación (Hit@3 test v2 = 0,296), demostrador con «No consta» y 6 tests | Entregado (ver límites en `sprint-17/MODEL_CARD.md`) |
| 17 | Model card, memoria | Entregado en borrador de referencia; vídeo y etiqueta `v1.0-entrega` pendientes (los hace Adrián) |

## Reglas
- Nunca se suben claves, contraseñas ni datos personales.
- El set reservado se mide una vez por candidato.
