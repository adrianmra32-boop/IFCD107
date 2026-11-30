# Asistente de FP en Canarias (DAM, DAW y ASIR) · Consultoría IA FP

**Brief:** 3 Asistente FP · **Curso:** IFCD107 · Especialista en IA · **Proyecto individual** · **Defensa:** día 2 del Sprint 17

## 1. El problema en 3 líneas
- **Pregunta de negocio:** ¿podemos responder consultas sobre titulaciones, módulos y currículos de FP en Canarias citando la normativa oficial, con Hit@3 ≥ 0,80 y fidelidad ≥ 0,85?
- **Decisión que apoya y para quién:** alumnado y orientadores eligen itinerario y comprueban requisitos sin leer decretos dispersos.
- **Métrica de éxito:** negocio, consulta de 18 min a menos de 2 min *(⚠ confirmar con `sprint-14/medicion_baseline_humano.md`)* · técnica, Hit@3 ≥ 0,80 y fidelidad ≥ 0,85 · baseline, TF-IDF / BM25 *(resultado en el apartado 2)*.

## 2. Resultados en una tabla
| Modelo | Hit@3 (desarrollo) | Hit@3 (reservado) | Tiempo por consulta | Notas |
|---|---|---|---|---|
| Al azar | ⚠ | — | — | El suelo |
| TF-IDF | ⚠ | — | | Baseline |
| BM25 | ⚠ | — | | Baseline |
| RAG denso | *(S15)* | | | |
| **Candidato final** | | *(S16, una sola medida)* | | |

## 3. Estructura del repositorio
```
.
├── README.md
├── requirements.txt
├── data/
│   ├── corpus.csv                 # generado por descargar_datos.py
│   └── pdf/                       # PDFs descargados (no se suben)
├── sprint-14/
│   ├── ficha_proyecto.md
│   ├── plan_datos_licencias.md
│   ├── descargar_datos.py
│   ├── 01_eda.ipynb
│   ├── 02_baseline.ipynb
│   ├── set_desarrollo.csv
│   ├── set_evaluacion_reservado.csv
│   ├── medicion_baseline_humano.md
│   ├── backlog_y_sprints.md
│   ├── riesgos_eticos.md
│   └── autoevaluacion_adrian.md
├── sprint-15/ … sprint-17/        # experimentos, entrega final y defensa
```

## 4. Cómo reproducirlo (pasos exactos)
**Requisitos:** Python 3.13 (probado con 3.13 en Linux; en Colab, el que muestre `!python --version`) · sin GPU hasta el Sprint 15.

```bash
git clone https://github.com/adrianmra32-boop/IFCD107
cd IFCD107
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python sprint-14/descargar_datos.py   # descarga los PDFs y construye data/corpus.csv (⚠ anota los minutos)
# después ejecuta los cuadernos en orden: sprint-14/01_eda.ipynb y sprint-14/02_baseline.ipynb
```
Si un PDF no se puede descargar desde el script, descárgalo a mano con el nombre que indica `FUENTES` (`RD_DAM.pdf`, …) y usa `python sprint-14/descargar_datos.py --local carpeta_con_los_pdfs`.

El script comprueba la huella del corpus: si no coincide, se detiene. **Semilla fija:** `SEMILLA = 42` en la primera celda de cada cuaderno.

## 5. Cómo lanzar el demostrador
*(Se completa en el Sprint 16: `streamlit run sprint-16/demostrador/app.py`, qué probar y plan B en vídeo.)*

## 6. Datos y licencias
| Conjunto | Fuente | Licencia | ¿Incluido en el repo? |
|---|---|---|---|
| D1 · Normativa estatal | ⚠ URL exacta | ⚠ frase literal del aviso legal | solo `corpus.csv` (fragmentos); los PDFs se descargan con el script |
| D2 · Currículo de Canarias | ⚠ URL exacta | ⚠ frase literal del aviso legal | ídem |
| D3 · Centros con informática | ⚠ URL exacta | ⚠ licencia del conjunto | ⚠ sí / no |

**No hay datos personales** en el repositorio *(⚠ confirmado por el EDA el dd/mm)*. Detalle en `sprint-14/plan_datos_licencias.md`.

## 7. IA responsable (resumen)
- Clasificación de riesgo (AI Act): limitado (transparencia). Datos personales: no. El asistente informa y **no decide** sobre personas.
- Principales riesgos y medidas: alucinaciones (cita obligatoria y «No consta»), normativa desactualizada, tablas mal extraídas. Detalle en `sprint-14/riesgos_eticos.md` (y en `sprint-16/docs/` al final).
- **Limitaciones y usos no permitidos:** solo DAM, DAW y ASIR; no sirve para admitir ni puntuar personas; no sustituye a la secretaría del centro.
- **Uso de IA:** ⚠ qué pediste a la IA, qué licencias y URLs comprobaste a mano y qué cambiaste.

## 8. Equipo y contribuciones
| Persona | Roles (S14 / S15 / S16) | Contribución principal |
|---|---|---|
| Adrián Rodríguez (@adrianmra32-boop) | Todos (proyecto individual) | Todo el proyecto; commits desde el Sprint ⚠ |

Convención de commits: `tipo: descripción` (`feat:`, `fix:`, `docs:`, `data:`, `exp:`).

## 9. Evidencias de metodología
- Tablero: ⚠ enlace o capturas en `sprint-14/scrum/` · Backlog (`sprint-14/backlog_y_sprints.md`) · Planning, review y retro de cada sprint.

## 10. Créditos y licencia del código
Datos: atribuciones del apartado 7 del plan de datos. Librerías: las de `requirements.txt` (versiones fijas). Licencia del código: ⚠ MIT / propia.
