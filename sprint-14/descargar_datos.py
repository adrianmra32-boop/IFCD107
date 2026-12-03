"""Construye el corpus del asistente de FP (DAM, DAW y ASIR) a partir de PDFs oficiales.

Qué hace, en orden:
  1. Descarga cada PDF de FUENTES (o lo toma de una carpeta local con --local).
  2. Extrae el texto con pdfplumber y lo limpia (cabeceras, números de página, guiones de fin de línea).
  3. Lo divide en fragmentos por apartado: «Artículo N.», «Módulo Profesional: ...», «Disposición ...».
  4. Elimina fragmentos duplicados (hash SHA-256 del texto normalizado).
  5. Escribe data/corpus.csv con las columnas id_documento, titulo_seccion, contenido_texto, url_fuente.
  6. Calcula la huella (SHA-256) del CSV y la compara con HUELLA.

Uso:
  python sprint-14/descargar_datos.py                # descarga y construye
  python sprint-14/descargar_datos.py --local pdfs/  # usa PDFs ya descargados a mano: pdfs/<id>.pdf
  python sprint-14/descargar_datos.py --comprobar    # solo descarga y enseña el título de cada PDF

Primera vez: rellena la `url` de cada fuente, ejecuta, y pega la huella que imprime en HUELLA.
A partir de ahí, si el resultado cambia, el script se detiene y lo dice.
"""
import argparse
import csv
import hashlib
import re
import sys
import urllib.request
from pathlib import Path

import pdfplumber

# --------------------------------------------------------------------------------------
# 1. FUENTES · una fila por PDF. `id` es el nombre corto que aparece en titulo_seccion y en
#    la columna `fuente` del set de preguntas («RD450_DAM · Artículo 5. Acceso ...»).
#    Rellena `url` con el enlace directo al PDF (BOE / BOC / TodoFP) y `licencia` con la
#    cita literal del aviso legal que hayas comprobado (la misma que va en plan_datos_licencias.md).
# --------------------------------------------------------------------------------------
FUENTES = [
    # 1. Desarrollo de Aplicaciones Multiplataforma (DAM) - BOE
    {
        "id": "RD450_DAM",
        "url": "https://www.boe.es/boe/dias/2010/05/20/pdfs/BOE-A-2010-8067.pdf",
        "licencia": "Reutilización autorizada (Aviso legal BOE)",
    },
    # 2. Desarrollo de Aplicaciones Web (DAW) - BOE
    {
        "id": "RD686_DAW",
        "url": "https://www.boe.es/boe/dias/2010/06/12/pdfs/BOE-A-2010-9269.pdf",
        "licencia": "Reutilización autorizada (Aviso legal BOE)",
    },
    # 3. Administración de Sistemas Informáticos en Red (ASIR) - BOE
    {
        "id": "RD1629_ASIR",
        "url": "https://www.boe.es/boe/dias/2009/11/18/pdfs/BOE-A-2009-18355.pdf",
        "licencia": "Reutilización autorizada (Aviso legal BOE)",
    },
    # 4. Currículo de DAM en Canarias - BOC 
    {
        "id": "BOC_DAM",
        "url": "https://www.gobiernodecanarias.org/boc/2012/214/001.html",
        "licencia": "Aviso legal Gobierno de Canarias",
    },
    # 5. Currículo de DAW en Canarias - BOC
    {
        "id": "BOC_DAW",
        "url": "https://www.gobiernodecanarias.org/boc/2012/215/001.html",
        "licencia": "Aviso legal Gobierno de Canarias",
    },
    # 6. Currículo de ASIR en Canarias - BOC
    {
        "id": "BOC_ASIR",
        "url": "https://www.gobiernodecanarias.org/boc/2012/216/001.html",
        "licencia": "Aviso legal Gobierno de Canarias",
    },
]

HUELLA = ""  # SHA-256 de data/corpus.csv. Se rellena tras la primera ejecución correcta.

RAIZ = Path(__file__).resolve().parent.parent          # raíz del repositorio
PDFS = RAIZ / "data" / "pdf"                            # PDFs descargados (en .gitignore)
DESTINO = RAIZ / "data" / "corpus.csv"
MAX_CHARS = 1500                                        # tamaño máximo de un fragmento
MIN_CHARS = 80                                          # por debajo, el fragmento se funde con el anterior

# Cabeceras de apartado que cortan el texto en fragmentos
RE_TITULO = re.compile(
    r"^(Artículo\s+\d+[\.\-ºª]?.*|Módulo\s+[Pp]rofesional\s*:.*|Disposición\s+(adicional|transitoria|final|derogatoria)\b.*|"
    r"ANEXO\s+[IVXLC\d]+.*|CAPÍTULO\s+[IVXLC\d]+.*)$"
)
RE_RUIDO = re.compile(
    r"^(BOLETÍN OFICIAL (DEL ESTADO|DE CANARIAS)|Núm\.\s*\d+|Sec\.\s*[IVX]+\.|Pág\.\s*\d+|cve:.*|Verificable en.*|\d{1,4})$",
    re.IGNORECASE,
)


def descargar(fuente, local):
    destino = PDFS / f"{fuente['id']}.pdf"
    if local:
        origen = Path(local) / f"{fuente['id']}.pdf"
        if not origen.exists():
            sys.exit(f"Falta {origen}. Descarga ese PDF a mano y guárdalo con ese nombre.")
        return origen
    if destino.exists():
        return destino
    if not fuente["url"]:
        sys.exit(f"La fuente {fuente['id']} no tiene url. Rellénala en FUENTES ({fuente['pista']}) "
                 f"o usa --local con los PDFs descargados a mano.")
    PDFS.mkdir(parents=True, exist_ok=True)
    peticion = urllib.request.Request(fuente["url"], headers={"User-Agent": "Mozilla/5.0 (curso IFCD107)"})
    with urllib.request.urlopen(peticion, timeout=60) as r:
        destino.write_bytes(r.read())
    return destino


def texto_limpio(pdf_path):
    """Líneas de todo el PDF, sin cabeceras ni números de página, con las palabras partidas reunidas."""
    lineas = []
    with pdfplumber.open(pdf_path) as pdf:
        for pagina in pdf.pages:
            for linea in (pagina.extract_text() or "").splitlines():
                linea = linea.strip()
                if linea and not RE_RUIDO.match(linea):
                    lineas.append(linea)
    texto = "\n".join(lineas)
    texto = re.sub(r"(\w)-\n(\w)", r"\1\2", texto)       # reúne «progra-\nmación»
    return texto.split("\n")


def trocear(lineas, doc_id):
    """Devuelve [(titulo_seccion, texto)] cortando en cada cabecera y, dentro, cada MAX_CHARS."""
    secciones, titulo, cuerpo = [], "Preámbulo", []
    for linea in lineas + ["Artículo 0. FIN"]:
        if RE_TITULO.match(linea):
            if cuerpo:
                secciones.append((titulo, " ".join(cuerpo)))
            titulo, cuerpo = linea[:120], []
        else:
            cuerpo.append(linea)
    fragmentos = []
    for titulo, texto in secciones:
        texto = re.sub(r"\s+", " ", texto).strip()
        partes, actual = [], ""
        for frase in re.split(r"(?<=[\.\;\:])\s+", texto):
            if len(actual) + len(frase) > MAX_CHARS and actual:
                partes.append(actual)
                actual = ""
            actual = f"{actual} {frase}".strip()
        if actual:
            partes.append(actual)
        if len(partes) > 1 and len(partes[-1]) < MIN_CHARS:   # cola demasiado corta: se une a la anterior
            partes[-2] += " " + partes.pop()
        for i, parte in enumerate(partes, 1):
            etiqueta = f"{doc_id} · {titulo}" + (f" (parte {i})" if len(partes) > 1 else "")
            fragmentos.append((etiqueta, parte))
    return fragmentos


def huella_texto(texto):
    normal = re.sub(r"\s+", " ", texto.lower()).strip()
    return hashlib.sha256(normal.encode("utf-8")).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--local", help="carpeta con PDFs ya descargados, con nombre <id>.pdf")
    ap.add_argument("--comprobar", action="store_true", help="solo enseña la primera línea de cada PDF")
    args = ap.parse_args()

    filas, vistos, repetidos = [], set(), 0
    for f in FUENTES:
        pdf = descargar(f, args.local)
        lineas = texto_limpio(pdf)
        if args.comprobar:
            print(f"{f['id']}: {len(lineas)} líneas · empieza por: {' '.join(lineas[:2])[:150]}")
            continue
        for titulo, texto in trocear(lineas, f["id"]):
            h = huella_texto(texto)
            if h in vistos:
                repetidos += 1
                continue
            vistos.add(h)
            filas.append({"id_documento": h[:12], "titulo_seccion": titulo, "contenido_texto": texto, "url_fuente": f["url"] or str(pdf.name)})
    if args.comprobar:
        return

    DESTINO.parent.mkdir(parents=True, exist_ok=True)
    with open(DESTINO, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=["id_documento", "titulo_seccion", "contenido_texto", "url_fuente"], lineterminator="\n")
        w.writeheader()
        w.writerows(filas)
    huella = hashlib.sha256(DESTINO.read_bytes()).hexdigest()
    print(f"{len(filas)} fragmentos escritos en {DESTINO} ({repetidos} duplicados descartados)")
    print(f"Huella SHA-256: {huella}")
    if not HUELLA:
        print("Copia esa huella en HUELLA (arriba) y en plan_datos_licencias.md (apartado 4).")
    elif huella != HUELLA:
        sys.exit("La huella no coincide: el corpus ha cambiado (¿otra versión del PDF o de pdfplumber?). Revisa antes de seguir.")
    else:
        print("Huella correcta: el corpus es el mismo de siempre.")


if __name__ == "__main__":
    main()
