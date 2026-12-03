# Guía de Adrián · cómo seguir en S15, S16 y S17

> Proyecto individual · **Asistente de FP (DAM, DAW, ASIR)** · Brief 3.
> Punto de partida: tu ficha de S14 es buena (pregunta de negocio, métricas Hit@3 y Faithfulness, set ciego, plan RAG). El S15 subido no la continúa. Esta guía te devuelve a tu proyecto sin tirar lo que ya hay.
> **Regla de oro:** vale más un S15 pequeño sobre **tu** problema que uno completo sobre otro.

---

## 0 · Qué cambia respecto a lo que hay ahora

| Ahora | Tu proyecto |
|---|---|
| Clasificar el nivel de 21 centros con *accuracy* | **Recuperar** el fragmento correcto de la normativa para una pregunta (**Hit@3**) |
| 10 filas que dan 0,8111 igual que el baseline | Filas que **cambian de verdad** (algoritmo, tamaño de fragmento, nº de fragmentos) |
| Test con 5 filas | Test = tus **48 preguntas reservadas**, usadas **una vez** |
| `responsable = Ana / Luis` | `responsable = Adrián` |

El fichero de 21 centros (`datos_fp_informatica_canarias.csv`) **no es el corpus**: es información de contexto. Tu corpus es `data/corpus.csv` (el que genera `descargar_datos.py`).

---

## 1 · HOY (jueves 3/12, hasta las 14:30) · S15

### Orden de trabajo

- [ ] **1. Corpus (15 min).** Comprueba que tienes `data/corpus.csv` con las columnas `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente`. Si no está: `python sprint-14/descargar_datos.py`. Anota la huella SHA-256: es tu `datos_hash`.
- [ ] **2. Dos sets de preguntas separados (30 min).** Este es el paso que desbloquea todo.
  - `set_desarrollo.csv`: **10–12 preguntas nuevas**, escritas mirando el corpus. Aquí comparas y ajustas.
  - `set_evaluacion_reservado (3).csv`: **no lo abras para decidir nada.** Solo hay que arreglarle la columna `fuente` (ver abajo) sin mirar resultados.
  - En las dos, la columna `fuente` de las preguntas de tipo *directa* debe tener el formato **`documento · apartado`**, igual que `titulo_seccion` (por ejemplo `RD_DAM · Artículo 5`). Ahora pone «Normativa FP Canarias / LOE», que no permite medir Hit@3. Las de tipo *sin respuesta* y *engaño* llevan «(ninguna)».
- [ ] **3. Baseline (20 min).** TF-IDF (o BM25) sobre `contenido_texto`; para cada pregunta de desarrollo, ¿está la fuente correcta entre los 3 primeros fragmentos? Esa es la fila 1 del registro.
- [ ] **4. Comparar (60–75 min).** Rellena el registro con **≥ 12 filas**, cambiando **una cosa cada vez**:

  | Tanda | Qué cambia | Filas |
  |---|---|---|
  | A · Algoritmo | TF-IDF palabras · TF-IDF 1–2 palabras · TF-IDF caracteres · BM25 | 4 |
  | B · BM25 | `k1` (1,2 · 1,5 · 2,0) y `b` (0,5 · 0,75 · 1,0) | 4–5 |
  | C · Fragmentos | tamaño de fragmento (corto / actual / largo) con el mejor algoritmo | 3 |
  | D · «Neuronal» | *embeddings* multilingües (`multilingual-e5-small` o `paraphrase-multilingual-MiniLM`) en Colab; **o** LLM/RAG con clave gratuita ([guía](../material/Acceso_modelos_de_lenguaje.md)) | 1–2 |

  Mide en cada fila: Hit@3 (y Hit@1 si quieres), tiempo, desviación (ver abajo).
- [ ] **5. Comprobar fugas (10 min).** Contesta las 5 preguntas de la plantilla en una celda. Para ti, las dos importantes: ¿se ha mirado el reservado para decidir algo? ¿Hay preguntas del reservado cuya respuesta literal estaba copiada en el corpus de forma artificial?
- [ ] **6. Elegir candidato (20 min)** con el desarrollo, por **rendimiento + coste + claridad**. Si dos están dentro del ruido, gana el más simple (BM25/TF-IDF).
- [ ] **7. Test una sola vez (10 min).** Mide el candidato en las preguntas *directa* del reservado (Hit@3). **Una vez.** Anota el resultado tal cual, aunque no guste; explícalo, no vuelvas a elegir.
- [ ] **8. Guardar y escribir (30 min):** `modelo_candidato.joblib` (el recuperador y sus parámetros), `metadatos.json` (generado por el mismo cuaderno), `explicacion_modelo.png`, `justificacion_candidato.md`, `README.md`, **`autoevaluacion_adrian.md`**.
- [ ] **9. Subir antes de las 14:30**, aunque algo quede incompleto, y renombrar `03_modelos (1).ipynb` → `03_modelos.ipynb`.

### Cómo medir «desviación» si no hay validación cruzada

Con 10–12 preguntas, dos formas válidas (elige una y dilo en el cuaderno):
- **Bootstrap:** remuestrea las preguntas 200 veces y da la media y la desviación del Hit@3.
- **Por tipo de pregunta:** Hit@3 en las de una fuente y en las de varias fuentes.

Regla del ruido: si la diferencia entre dos modelos es **menor que la desviación**, no hay ganador claro: elige el más simple.

### `explicacion_modelo.png`
No hay variables que permutar. Vale: (a) los términos que más pesan en 3 consultas (qué palabras hacen que BM25 elija ese fragmento), o (b) un gráfico de **Hit@3 por tipo de pregunta** con las que fallan marcadas.

### Esqueleto de código (probado con un corpus de juguete)

Guárdalo como `src/recuperadores.py` y úsalo desde el cuaderno.

```python
import re, time, hashlib, numpy as np, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

def tokens(t): return re.findall(r"\w+", t.lower())

class BM25:
    def __init__(self, textos, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.docs = [tokens(t) for t in textos]
        self.dl = np.array([len(d) for d in self.docs]); self.avg = self.dl.mean()
        self.tf = [pd.Series(d).value_counts().to_dict() for d in self.docs]
        df = {}
        for d in self.tf:
            for w in d: df[w] = df.get(w, 0) + 1
        n = len(self.docs)
        self.idf = {w: np.log(1 + (n - c + .5) / (c + .5)) for w, c in df.items()}
    def puntuar(self, pregunta):
        q = tokens(pregunta); s = np.zeros(len(self.docs))
        for i, tf in enumerate(self.tf):
            for w in q:
                if w in tf:
                    f = tf[w]
                    s[i] += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.dl[i] / self.avg))
        return s

class TfidfRec:
    def __init__(self, textos, **kw):
        self.v = TfidfVectorizer(**kw); self.X = self.v.fit_transform(textos)
    def puntuar(self, pregunta):
        return linear_kernel(self.v.transform([pregunta]), self.X).ravel()

def hit_at_k(rec, corpus, preguntas, k=3):
    """corpus: DataFrame con titulo_seccion. preguntas: DataFrame tipo=='directa' con columna fuente = 'DOC · apartado'."""
    aciertos = []
    for _, p in preguntas.iterrows():
        top = np.argsort(-rec.puntuar(p.pregunta))[:k]
        cand = corpus.titulo_seccion.iloc[top].str.lower().tolist()
        aciertos.append(any(str(p.fuente).strip().lower() in c for c in cand))
    return float(np.mean(aciertos)), aciertos
```

Uso en el cuaderno:

```python
import pandas as pd, time
from src.recuperadores import BM25, TfidfRec, hit_at_k
corpus = pd.read_csv("data/corpus.csv")
dev = pd.read_csv("sprint-14/set_desarrollo.csv"); dev = dev[dev.tipo == "directa"]

t = time.time(); rec = BM25(corpus.contenido_texto, k1=1.5, b=0.75)
hit3, _ = hit_at_k(rec, corpus, dev, k=3); seg = time.time() - t
# una fila del registro:
# registrar("Adrián", "BM25", "k1=1.5,b=0.75", HUELLA, 42, "Hit@3", hit3, desv, seg, "baseline: TF-IDF")
```

### Si hoy no llegas
Entrega esto, **en este orden de prioridad**:
1. Baseline + 3 variantes con ≥ 8 filas reales y `set_desarrollo.csv`.
2. Justificación honesta con lo que falta.
3. Autoevaluación con un 2 o 3 donde corresponda.

Escribe en la justificación: «S15 incompleto: falta X; lo termino en S16 antes de ...». Eso puntúa mejor que cifras que no se sostienen.

---

## 2 · S16 · viernes 4/12, miércoles 9 y jueves 10 (congelación 10/12, 14:30)

Se suben **9 ficheros a `sprint-16/`** + la autoevaluación. Adaptados a tu asistente:

| Fichero | Qué es en tu proyecto |
|---|---|
| `notebooks/04_evaluacion.ipynb` | Evaluación **una vez** en las 48 preguntas: Hit@3, % de respuestas con fuente, **alucinaciones**; resultados **por tipo** (directa / varias fuentes / sin respuesta / engaño) y análisis de los fallos |
| `demostrador/logica.py` | Recuperar → generar la respuesta **solo con los fragmentos** → citar fuente → decir «No consta en la normativa cargada» si la similitud es baja |
| `demostrador/app.py` | Chat en Streamlit/Gradio, con la cita y el enlace a la fuente, y el aviso «es un asistente automático» |
| `demostrador/tests/test_logica.py` | `pytest`: pregunta sin respuesta → «No consta»; intento de engaño → no obedece; siempre devuelve fuente |
| `demostrador/requirements.txt` | Versiones fijas |
| `docs/riesgos_eticos.md` | Los riesgos de S14 cerrados con evidencia (alucinación, desinformación, AI Act riesgo limitado) |
| `docs/model_card.md` | Qué hace, qué corpus, métricas, límites (solo DAM/DAW/ASIR, normativa vigente a la fecha de consulta) |
| `docs/memoria_tecnica.pdf` | 10–15 páginas |
| `docs/demo.mp4` | Vídeo plan B de 90 s (si pesa < 25 MB) |

### Plan realista por días

- **Vie 4/12:** terminar lo que falte de S15. Capa de **generación** (LLM con clave gratuita) sobre el candidato. Medir en **desarrollo**: Faithfulness y alucinaciones.
- **Mié 9/12:** mitigación (umbral de «No consta», prompt de citación estricta), tests, demostrador funcionando. Primera medida final.
- **Jue 10/12 (mañana):** memoria, model card, vídeo. **Checklist de congelación y etiqueta `v1.0-entrega` antes de las 14:30.**

### Cuidado con el reservado
El reservado solo se usa **una vez por candidato**. Si en S16 cambias el modelo (añadir LLM, re-ranking), el reservado ya está «visto». Dos salidas válidas:
- **Recomendada:** escribir hoy o mañana **15 preguntas nuevas** (`set_final_s16.csv`), sin mirar resultados, y medir el candidato final con ellas. El reservado de 48 sirve para S15 y como contraste.
- Alternativa: no tocar el reservado hasta el 9/12, **no** usarlo hoy, y decir en S15 que el test queda para S16 (pierdes el 🟢 «test una sola vez» de S15 y lo cumples en S16).

### Recorta el alcance, no la calidad
Para una sola persona: DAM, DAW y ASIR (ya acotado), recuperación fiable + cita + «No consta» bien hecho. Reranker y *embeddings* híbridos son **extra** (🔴), no mínimo.

---

## 3 · S17 · viernes 11/12 y lunes 14/12

| Cuándo | Qué |
|---|---|
| **Vie 11/12** | Ensayo de la defensa; versión de ensayo de `presentacion_defensa.pdf` (máx. 12 diapositivas) |
| **Lun 14/12, antes de las 8:30** | PDF final |
| **Lun 14/12, 8:30–10:30** | Defensa. Al ser individual, **presentas y respondes tú todo** |
| **Después** | Subir `plantilla_storytelling.md` y `autoevaluacion_adrian.md` |

Guion de 12 diapositivas sugerido:
1. Problema y cliente (consulta manual de 18 min frente a menos de 2 min).
2. Datos y licencias.
3. Cómo se mide (Hit@3, Faithfulness, set ciego).
4. Baseline y su fallo.
5. Comparativa y candidato.
6. Demo (en vivo, con vídeo de respaldo).
7. Resultados reales, incluidas las preguntas que **falla**.
8. IA responsable (alucinaciones, «No consta», AI Act).
9. Límites y siguiente paso.

Preguntas que te harán, prepáralas: ¿por qué BM25 y no *embeddings*? ¿Qué pasa si preguntan algo que no está en la normativa? ¿Cómo sabes que no has mirado el test? ¿Qué corpus y qué fecha tiene? ¿Qué cambiarías con más tiempo?

---

## 4 · Checklist de salud del repositorio (cada entrega)

- [ ] Nombres sin «(1)», «(2)», «(3)».
- [ ] `README.md` y `requirements.txt` en la raíz, rellenados (sin «Persona 2», sin plantilla).
- [ ] `metadatos.json` generado por el mismo cuaderno que el modelo.
- [ ] Ningún nombre de plantilla (`Ana`, `Luis`, `reembolso_emitido`) en registro o cuadernos.
- [ ] La métrica es la de tu ficha (Hit@3, Faithfulness). Si cambia, se explica.
- [ ] Preguntas: la ficha dice 45 y el fichero tiene 48; actualiza la ficha (o la cifra).
- [ ] Cuadernos guardados **con salida** y ejecutables de arriba abajo.
- [ ] Commits frecuentes y con mensajes que digan qué haces.
