# Datos

- `corpus.csv`: 425 fragmentos de los Reales Decretos 450/2010 (DAM), 686/2010 (DAW) y 1629/2009 (ASIR), del BOE (reutilización autorizada, aviso legal del BOE). Columnas: `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente`. Huella SHA-256: `dc5db412b84c4a7aff8e9bc86935490f57fdd73bfdb1857dd52fe5c4dfe37bc0`.
- Se regenera con `python sprint-14/descargar_datos.py` (descarga los PDF a `data/pdf/`, que no se sube). El script se detiene si la huella no coincide.
- **No incluye** los currículos canarios (BOC): ver `LEEME_REFERENCIA.md`.
- Sin datos personales (comprobado en `sprint-14/01_eda.ipynb`).
