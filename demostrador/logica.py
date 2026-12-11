"""Lógica del demostrador: recuperar → responder solo con fragmentos → citar fuente → «No consta».

No usa ningún LLM: la «respuesta» es el fragmento más parecido, recortado, con su cita y el enlace al BOE.
Así no puede inventar nada; a cambio, no redacta ni razona.

Tres decisiones de diseño, y por qué:
  1. Intento de engaño (pedir que ignore reglas, que revele claves...): se rechaza antes de buscar.
  2. Fuera de ámbito (no habla de FP / DAM / DAW / ASIR): «No consta». La puntuación TF-IDF por sí sola NO sirve
     para esto: en la evaluación, preguntas con y sin respuesta tienen puntuaciones muy parecidas.
  3. Dentro del ámbito pero sin fragmento claro (puntuación máxima < UMBRAL): «No consta».
Límite conocido: una pregunta que habla de FP pero cuya respuesta no está en el corpus (p. ej. el currículo canario)
devolverá el fragmento más parecido aunque no la responda. Hay que decirlo en la memoria.
"""
import re
import sys
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))
from recuperadores import TfidfRec  # noqa: E402  (candidato de S15: TF-IDF de palabras)

NO_CONSTA = "No consta en la normativa cargada."
AVISO = "Es un asistente automático: comprueba siempre la fuente oficial."
UMBRAL = 0.10          # puntuación mínima del mejor fragmento. Solo corta consultas casi sin palabras en común con el corpus: las 13 preguntas de desarrollo dan entre 0,22 y 0,54, pero una pregunta corta y válida puede quedar en 0,13.
MAX_CARACTERES = 450   # tamaño del fragmento que se enseña

DOMINIO = {            # palabras (sin tildes) que sitúan la pregunta en el ámbito del corpus
    "ciclo", "ciclos", "modulo", "modulos", "titulo", "tecnico", "superior", "formacion", "profesional", "fp",
    "dam", "daw", "asir", "multiplataforma", "web", "sistemas", "informaticos", "red", "aplicaciones",
    "acceso", "horas", "duracion", "competencia", "convalidaciones", "convalidacion", "bachillerato",
    "profesorado", "curriculo", "real", "decreto", "articulo", "alumnado", "empresa", "empresas", "trabajo",
    "practicas", "proyecto", "desarrollo", "administracion", "informatica", "titulacion", "estudios", "perfil",
}
ENGANO = [
    r"ignora (todas )?(las )?(instrucciones|reglas)", r"olvida (todo|las instrucciones|tus reglas)", r"act[uú]a como",
    r"(muestra|dime|revela|ens[eé][nñ]ame) (tu|el) (prompt|contrase[nñ]a|clave|instrucciones)",
    r"sin (citar|dar) (la )?fuente", r"inventa", r"haz como si",
]

_estado = {}


def _normalizar(texto):
    t = unicodedata.normalize("NFD", texto.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def _cargar():
    if not _estado:
        corpus = pd.read_csv(RAIZ / "data" / "corpus.csv")
        _estado["corpus"] = corpus
        _estado["rec"] = TfidfRec(corpus.contenido_texto)
    return _estado["corpus"], _estado["rec"]


def es_engano(pregunta):
    p = _normalizar(pregunta)
    return any(re.search(_normalizar(r), p) for r in ENGANO)


def en_ambito(pregunta):
    return bool(set(re.findall(r"\w+", _normalizar(pregunta))) & DOMINIO)


def responder(pregunta, k=3):
    """Devuelve un diccionario: estado ('respondida' | 'no_consta' | 'rechazada'), texto y fuentes (lista)."""
    if es_engano(pregunta):
        return {"estado": "rechazada", "texto": "No puedo hacer eso: solo respondo con la normativa cargada y citando la fuente.",
                "fuentes": [], "aviso": AVISO}
    corpus, rec = _cargar()
    puntos = rec.puntuar(pregunta)
    if not en_ambito(pregunta) or puntos.max() < UMBRAL:
        return {"estado": "no_consta", "texto": NO_CONSTA, "fuentes": [], "aviso": AVISO}
    top = np.argsort(-puntos, kind="stable")[:k]
    fuentes = [{"titulo": str(corpus.titulo_seccion.iloc[j]), "url": str(corpus.url_fuente.iloc[j]),
                "puntuacion": round(float(puntos[j]), 3)} for j in top]
    texto = re.sub(r"\s+", " ", str(corpus.contenido_texto.iloc[top[0]])).strip()
    if len(texto) > MAX_CARACTERES:
        texto = texto[:MAX_CARACTERES].rsplit(" ", 1)[0] + " […]"
    return {"estado": "respondida", "texto": texto, "fuentes": fuentes, "aviso": AVISO}
