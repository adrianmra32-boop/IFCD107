import math
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def _tokenizar(texto):
    return re.findall(r"\b\w+\b", str(texto).lower())

class TfidfRecuperador:
    def __init__(self, ngram_range=(1, 1), analyzer="word", lowercase=True):
        self.ngram_range = ngram_range
        self.analyzer = analyzer
        self.lowercase = lowercase
        self.vectorizer = TfidfVectorizer(
            ngram_range=ngram_range,
            analyzer=analyzer,
            lowercase=lowercase,
        )
        self.doc_matrix = None

    def fit(self, textos):
        self.doc_matrix = self.vectorizer.fit_transform([str(t) for t in textos])
        return self

    def rank_indices(self, consulta, top_k=3):
        q_vec = self.vectorizer.transform([str(consulta)])
        scores = cosine_similarity(q_vec, self.doc_matrix).ravel()
        return [int(i) for i in np.argsort(-scores)[:top_k]]

class BM25Recuperador:
    def __init__(self, k1=1.5, b=0.75):
        self.k1 = float(k1)
        self.b = float(b)
        self.doc_freqs = []
        self.doc_lens = []
        self.avgdl = 0.0
        self.idf = {}
        self.n_docs = 0

    def fit(self, textos):
        tokens_por_doc = [_tokenizar(t) for t in textos]
        self.n_docs = len(tokens_por_doc)
        self.doc_freqs = []
        self.doc_lens = []
        df_counter = {}
        for tokens in tokens_por_doc:
            self.doc_lens.append(len(tokens))
            freqs = {}
            for tok in tokens:
                freqs[tok] = freqs.get(tok, 0) + 1
            self.doc_freqs.append(freqs)
            for tok in freqs:
                df_counter[tok] = df_counter.get(tok, 0) + 1
        self.avgdl = (sum(self.doc_lens) / self.n_docs) if self.n_docs > 0 else 0.0
        self.idf = {
            tok: math.log((self.n_docs - df + 0.5) / (df + 0.5) + 1.0)
            for tok, df in df_counter.items()
        }
        return self

    def _score_doc(self, query_tokens, idx):
        freqs = self.doc_freqs[idx]
        dl = self.doc_lens[idx]
        denom_norm = self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl)) if self.avgdl > 0 else self.k1
        total = 0.0
        for tok in query_tokens:
            if tok in freqs and tok in self.idf:
                tf = freqs[tok]
                total += self.idf[tok] * ((tf * (self.k1 + 1.0)) / (tf + denom_norm))
        return total

    def rank_indices(self, consulta, top_k=3):
        q_tokens = _tokenizar(consulta)
        scores = [self._score_doc(q_tokens, i) for i in range(self.n_docs)]
        return [int(i) for i in np.argsort(-np.array(scores))[:top_k]]

def hit_at_k(fuentes_recuperadas, fuente_esperada, k=3):
    return 1.0 if fuente_esperada in list(fuentes_recuperadas)[:k] else 0.0

def evaluar_hit_at_k(recuperador, titulos_seccion, preguntas, fuentes_esperadas, k=3):
    titulos_arr = list(titulos_seccion)
    return np.array([
        hit_at_k([titulos_arr[i] for i in recuperador.rank_indices(p, top_k=k)], esp, k=k)
        for p, esp in zip(preguntas, fuentes_esperadas)
    ], dtype=float)
