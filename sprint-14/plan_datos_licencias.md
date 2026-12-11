# Plan de datos y licencias

Proyecto: **Brief 3 · Asistente de FP (LLM/RAG)** · Responsable de datos: **Adrián Rodríguez** (proyecto individual) · Última actualización: **11/12/2026**

Este documento recoge el origen, la licencia y el linaje de los datos del asistente de normativa de FP (DAM, DAW y ASIR). Describe **lo que hay hoy** en el repositorio; lo que falta está marcado como pendiente.

## 1. Fuentes de datos

| Fuente | Qué es | Enlace exacto | Licencia o aviso legal | Consultado el | Estado |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D1 · Normativa estatal (BOE)** | Reales Decretos de los títulos: DAM (RD 450/2010), DAW (RD 686/2010) y ASIR (RD 1629/2009): acceso, módulos, horas y resultados de aprendizaje. | DAM: `https://www.boe.es/boe/dias/2010/05/20/pdfs/BOE-A-2010-8067.pdf` · DAW: `https://www.boe.es/boe/dias/2010/06/12/pdfs/BOE-A-2010-9269.pdf` · ASIR: `https://www.boe.es/boe/dias/2009/11/18/pdfs/BOE-A-2009-18355.pdf` | **Aviso legal del BOE (Propiedad Intelectual):** *«De conformidad con lo dispuesto en el artículo 13 del Texto Refundido de la Ley de Propiedad Intelectual, no son objeto de propiedad intelectual las disposiciones legales o reglamentarias y sus correspondientes proyectos, las resoluciones de los órganos jurisdiccionales y los actos, acuerdos, deliberaciones y dictámenes de los organismos públicos.»* | 30/11/2026 | **En el corpus** (425 fragmentos: 149 DAM, 131 DAW, 145 ASIR) |
| **D2 · Currículo de Canarias (BOC)** | Decretos 83/2012 (DAM), 84/2012 (DAW) y 85/2012 (ASIR) del currículo en Canarias. | **Pendiente de confirmar.** Las URL `gobiernodecanarias.org/boc/2012/NNN/001.html` que había aquí apuntaban a otras disposiciones del mismo número del BOC, no a estos decretos. Candidatas por comprobar (están comentadas en `descargar_datos.py`): `https://sede.gobiernodecanarias.org/boc/boc-a-2012-214-5397.pdf`, `…-215-5437.pdf`, `…-216-5471.pdf` | Aviso legal del Gobierno de Canarias / BOC: pendiente de copiar la frase literal de la página oficial al comprobar la URL. | — | **NO está en el corpus.** Las preguntas que dependen del currículo canario no se pueden contestar todavía |
| **D3 · Centros que imparten Informática en Canarias** (`datos_fp_informatica_canarias.csv`) | 21 centros: centro, municipio, isla, ciclo, nivel y modalidad. **Solo contexto**: el asistente no lo usa. | `https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias` | **Datos Abiertos de Canarias:** *«Los conjuntos de datos publicados en el portal Datos Abiertos de Canarias se ofrecen bajo los términos de la licencia Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0), salvo que se indique expresamente lo contrario en la ficha del recurso, debiendo citarse al Gobierno de Canarias como fuente de los datos.»* | 30/11/2026 | En `sprint-14/`, fuera del corpus |

## 2. Linaje: de dónde viene y qué se le ha hecho

```text
3 PDF del BOE (D1)
  -> descarga (python sprint-14/descargar_datos.py; guarda los PDF en data/pdf/, que no se sube al repo)
  -> extracción de texto con pdfplumber y limpieza (cabeceras, números de página, guiones de fin de línea)
  -> división por apartado («Artículo N.», «Módulo Profesional: …», «Disposición …»), máximo 1500 caracteres por fragmento
  -> descarte de duplicados exactos (hash SHA-256 del texto normalizado): 24 descartados
  -> data/corpus.csv (425 fragmentos) + comprobación de la huella
```

Columnas de `data/corpus.csv`: `id_documento` (identificador del fragmento), `titulo_seccion` (documento y apartado, p. ej. `RD450_DAM · Artículo 5. …`), `contenido_texto` (texto limpio) y `url_fuente` (enlace al BOE).

## 3. Huellas (SHA-256)

- `data/corpus.csv`: `dc5db412b84c4a7aff8e9bc86935490f57fdd73bfdb1857dd52fe5c4dfe37bc0`. Está en la variable `HUELLA` de `descargar_datos.py`: si el resultado cambia, el script se detiene y lo dice. Si se añaden las fuentes del BOC, habrá que pegar la huella nueva.
- `datos_fp_informatica_canarias.csv`: `21dec13eb6840a7a0a3d42160c99dc15e02b7a6697a0f9d9dcb97768b8fbba4f`.

## 4. ¿Se puede recrear todo desde el README?

Sí, desde un clon nuevo (comprobado el 11/12/2026 con Python 3.13): `pip install -r requirements.txt`, `python sprint-14/descargar_datos.py` (regenera los 425 fragmentos con la misma huella) y ejecutar los cuadernos de `sprint-14/` y `sprint-15/`. No probado en Windows. La parte del BOC no se ha podido comprobar.

## 5. Aislamiento del set de evaluación

- Hay dos conjuntos de preguntas, redactados leyendo el corpus y **separados**:
  - `sprint-15/set_desarrollo.csv`: 13 preguntas directas, para iterar y comparar configuraciones en S14 y S15.
  - Set reservado, ciego: **48 preguntas** (27 directas, 12 sin respuesta, 6 de varias fuentes, 3 intentos de engaño). La primera versión (`sprint-14/set_evaluacion_reservado.csv`) se midió **una vez** en S15 con el candidato; la versión 2 corregida (`sprint-15/set_evaluacion_reservado_v2.csv`) no se ha medido con ningún modelo y queda para S16.
- El índice se construye solo con los documentos normativos; nunca con preguntas ni con respuestas esperadas. El reservado no se usa para elegir modelo, ajustar fragmentos ni escribir la regla de elección.

## 6. Privacidad y RGPD

- **Datos personales:** no. Los documentos son normativa pública y un listado institucional de centros. `01_eda.ipynb` busca correos, DNI y teléfonos en el corpus.
- **Categorías especiales (menores, salud, biometría):** no.
- **Fuera del repositorio** (`.gitignore`): los PDF descargados (`data/pdf/`), las claves y el fichero `.env`.

## 7. Atribución y cita

- **Ministerio de Educación, Formación Profesional y Deportes.** *Reales Decretos 1629/2009 (ASIR), 450/2010 (DAM) y 686/2010 (DAW) por los que se establecen los títulos de Técnico Superior de la familia profesional de Informática y Comunicaciones.* Boletín Oficial del Estado, 2009–2010. `https://www.boe.es`. Licencia: art. 13 TRLPI (las disposiciones legales no son objeto de propiedad intelectual). Consultado el 30/11/2026.
- **Gobierno de Canarias (Datos Abiertos de Canarias).** *Directorio de Centros Educativos de Canarias* (`datos_fp_informatica_canarias.csv`, solo contexto). `https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias`. Licencia: CC BY 4.0. Consultado el 30/11/2026.
- *(Pendiente)* **Gobierno de Canarias.** *Decretos 83/2012, 84/2012 y 85/2012 (currículos de DAM, DAW y ASIR).* Boletín Oficial de Canarias, núms. 214, 215 y 216, 2012: se cita aquí cuando se añadan al corpus.
