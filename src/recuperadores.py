"""Recuperadores léxicos y medida Hit@k del asistente de FP (DAM, DAW, ASIR).

Parte del esqueleto de `sprint-15/Guia_Adrian_S15_S17.md`, con tres cambios:
  * `hit_at_k` compara el título del fragmento con la `fuente` por igualdad (tras quitar « (parte N)»), no por
    «contiene»: con «contiene», «Artículo 1.» acertaría con «Artículo 10.» o «Artículo 14.».
  * `fuente` admite alternativas separadas por « || » (basta con acertar una).
  * `reagrupar` cambia el tamaño de fragmento sin perder el título de la sección de origen.
"""
import re
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

SEP = " || "


def tokens(texto):
    return re.findall(r"\w+", texto.lower())


def titulo_base(titulo):
    """Quita el sufijo « (parte N)» que añade descargar_datos.py."""
    return re.sub(r" \(parte \d+\)$", "", str(titulo)).strip()


class BM25:
    def __init__(self, textos, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.docs = [tokens(t) for t in textos]
        self.dl = np.array([len(d) for d in self.docs])
        self.avg = self.dl.mean()
        self.tf = [pd.Series(d).value_counts().to_dict() for d in self.docs]
        df = {}
        for d in self.tf:
            for w in d:
                df[w] = df.get(w, 0) + 1
        n = len(self.docs)
        self.idf = {w: np.log(1 + (n - c + .5) / (c + .5)) for w, c in df.items()}

    def puntuar(self, pregunta):
        q = tokens(pregunta)
        s = np.zeros(len(self.docs))
        for i, tf in enumerate(self.tf):
            for w in q:
                if w in tf:
                    f = tf[w]
                    s[i] += self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.dl[i] / self.avg))
        return s

    def terminos(self, pregunta, i, n=8):
        """Aporte de cada palabra de la pregunta a la puntuación del fragmento i."""
        out = {}
        tf = self.tf[i]
        for w in set(tokens(pregunta)):
            if w in tf:
                f = tf[w]
                out[w] = self.idf[w] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.dl[i] / self.avg))
        return sorted(out.items(), key=lambda x: -x[1])[:n]


class TfidfRec:
    def __init__(self, textos, **kw):
        self.kw = kw
        self.v = TfidfVectorizer(**kw)
        self.X = self.v.fit_transform(textos)

    def puntuar(self, pregunta):
        return linear_kernel(self.v.transform([pregunta]), self.X).ravel()

    def terminos(self, pregunta, i, n=8):
        """Aporte de cada término (solo con analizador de palabras) al coseno con el fragmento i."""
        q = self.v.transform([pregunta]).multiply(self.X[i]).tocoo()
        nombres = self.v.get_feature_names_out()
        return sorted(((nombres[j], float(v)) for j, v in zip(q.col, q.data)), key=lambda x: -x[1])[:n]


def reagrupar(corpus, max_chars):
    """Une los fragmentos de cada sección y los vuelve a cortar por frases en trozos de `max_chars`.
    Cada trozo conserva `titulo_seccion` = título base de su sección (sin « (parte N)»)."""
    filas = []
    base = corpus.titulo_seccion.map(titulo_base)
    for titulo, grupo in corpus.groupby(base, sort=False):
        texto = re.sub(r"\s+", " ", " ".join(grupo.contenido_texto)).strip()
        actual = ""
        for frase in re.split(r"(?<=[\.\;\:])\s+", texto):
            if len(actual) + len(frase) > max_chars and actual:
                filas.append((titulo, actual))
                actual = ""
            actual = f"{actual} {frase}".strip()
        if actual:
            filas.append((titulo, actual))
    return pd.DataFrame(filas, columns=["titulo_seccion", "contenido_texto"])


def aciertos_en_top(rec, corpus, preguntas, k=3):
    """Lista de bool: ¿está alguna de las `fuente` (separadas por « || ») entre los k primeros fragmentos?"""
    out = []
    bases = corpus.titulo_seccion.map(titulo_base).str.lower().to_numpy()
    for _, p in preguntas.iterrows():
        top = np.argsort(-rec.puntuar(p.pregunta), kind="stable")[:k]
        validas = {s.strip().lower() for s in str(p.fuente).split(SEP.strip())}
        out.append(any(bases[j] in validas for j in top))
    return out


def hit_at_k(rec, corpus, preguntas, k=3):
    a = aciertos_en_top(rec, corpus, preguntas, k)
    return float(np.mean(a)), a


def bootstrap_desv(aciertos, remuestreos=200, semilla=42):
    """Desviación del Hit@k al remuestrear las preguntas con reemplazo."""
    rng = np.random.default_rng(semilla)
    a = np.asarray(aciertos, dtype=float)
    medias = [rng.choice(a, size=len(a), replace=True).mean() for _ in range(remuestreos)]
    return float(np.std(medias))
