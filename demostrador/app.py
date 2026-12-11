"""Chat del demostrador. Ejecutar desde la raíz del repo:  streamlit run demostrador/app.py"""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))
from logica import responder  # noqa: E402

st.set_page_config(page_title="Asistente de normativa de FP", page_icon="📘")
st.title("📘 Asistente de normativa de FP")
st.caption("DAM, DAW y ASIR · Reales Decretos del BOE · Es un asistente automático: comprueba siempre la fuente oficial.")

pregunta = st.text_input("Escribe tu duda", placeholder="¿Qué bachillerato tiene prioridad de acceso para DAM?")
if pregunta:
    r = responder(pregunta)
    if r["estado"] == "respondida":
        st.success(r["texto"])
        st.markdown("**Fuentes:**")
        for f in r["fuentes"]:
            st.markdown(f"- [{f['titulo']}]({f['url']}) (puntuación {f['puntuacion']})")
    else:
        st.warning(r["texto"])
