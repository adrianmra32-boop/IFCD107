import math
import re
from typing import Iterable, List, Sequence
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def _tokenizar(texto: str) -> List[str]:
    """Tokeniza un texto en minúsculas conservando letras y números."""
    return re.findall(r"\b\w+\b", str(texto).lower())


class TfidfRecuperador:
    """Recuperador basado en TF-IDF y similitud del coseno."""

    def __init__(
        self,
        ngram_range: tuple[int, int] = (1, 1),
        analyzer: str = "word",
        lowercase: bool = True,
    ) -> None:
        self.ngram_range = ngram_range
        self.analyzer = analyzer
        self.lowercase = lowercase
        self.vectorizer = TfidfVectorizer(
            ngram_range=ngram_range,
            analyzer=analyzer,
            lowercase=lowercase,
        )
        self.doc_matrix = None

    def fit(self, textos: Sequence[str]) -> "TfidfRecuperador":
        self.doc_matrix = self.vectorizer.fit_transform([str(t) for t in textos])
        return self

    def rank_indices(self, consulta: str, top_k: int = 3) -> List[int]:
        if self.doc_matrix is None:
            raise RuntimeError("Debes llamar a fit() antes de consultar.")
        q_vec = self.vectorizer.transform([str(consulta)])
        scores = cosine_similarity(q_vec, self.doc_matrix).ravel()
        top_idx = np.argsort(-scores)[:top_k]
        return [int(i) for i in top_idx]


class BM25Recuperador:
    """Recuperador BM25 configurable con parámetros k1 y b."""

    def __init__(self, k1: float = 1.5, b: float = 0.75) -> None:
        self.k1 = float(k1)
        self.b = float(b)
        self.doc_freqs: List[dict[str, int]] = []
        self.doc_lens: List[int] = []
        self.avgdl: float = 0.0
        self.idf: dict[str, float] = {}
        self.n_docs: int = 0

    def fit(self, textos: Sequence[str]) -> "BM25Recuperador":
        tokens_por_doc = [_tokenizar(t) for t in textos]
        self.n_docs = len(tokens_por_doc)
        self.doc_freqs = []
        self.doc_lens = []
        df_counter: dict[str, int] = {}

        for tokens in tokens_por_doc:
            longitud = len(tokens)
            self.doc_lens.append(longitud)
            frecuencias: dict[str, int] = {}
            for tok in tokens:
                frecuencias[tok] = frecuencias.get(tok, 0) + 1
            self.doc_freqs.append(frecuencias)
            for tok in frecuencias:
                df_counter[tok] = df_counter.get(tok, 0) + 1

        self.avgdl = (sum(self.doc_lens) / self.n_docs) if self.n_docs > 0 else 0.0
        self.idf = {}
        for tok, df in df_counter.items():
            self.idf[tok] = math.log((self.n_docs - df + 0.5) / (df + 0.5) + 1.0)

        return self

    def _score_doc(self, query_tokens: List[str], idx: int) -> float:
        freqs = self.doc_freqs[idx]
        dl = self.doc_lens[idx]
        denom_norm = (
            self.k1 * (1.0 - self.b + self.b * (dl / self.avgdl))
            if self.avgdl > 0
            else self.k1
        )
        total = 0.0
        for tok in query_tokens:
            if tok not in freqs or tok not in self.idf:
                continue
            tf = freqs[tok]
            total += self.idf[tok] * ((tf * (self.k1 + 1.0)) / (tf + denom_norm))
        return total

    def rank_indices(self, consulta: str, top_k: int = 3) -> List[int]:
        if self.n_docs == 0:
            raise RuntimeError("Debes llamar a fit() antes de consultar.")
        q_tokens = _tokenizar(consulta)
        puntuaciones = [self._score_doc(q_tokens, i) for i in range(self.n_docs)]
        top_idx = np.argsort(-np.array(puntuaciones))[:top_k]
        return [int(i) for i in top_idx]


def hit_at_k(
    fuentes_recuperadas: Sequence[Iterable[str]],
    fuente_esperada: str,
    k: int = 3,
) -> float:
    """Devuelve 1.0 si fuente_esperada aparece entre los primeros k títulos recuperados, o 0.0 si no."""
    top_k_titulos = list(fuentes_recuperadas)[:k]
    return 1.0 if fuente_esperada in top_k_titulos else 0.0


def evaluar_hit_at_k(
    recuperador,
    titulos_seccion: Sequence[str],
    preguntas: Sequence[str],
    fuentes_esperadas: Sequence[str],
    k: int = 3,
) -> np.ndarray:
    """Calcula el vector de puntuaciones Hit@k (0.0 o 1.0) para cada pregunta."""
    resultados = []
    titulos_arr = list(titulos_seccion)
    for pregunta, esperada in zip(preguntas, fuentes_esperadas):
        indices = recuperador.rank_indices(pregunta, top_k=k)
        recuperados = [titulos_arr[i] for i in indices]
        resultados.append(hit_at_k(recuperados, esperada, k=k))
    return np.array(resultados, dtype=float)
