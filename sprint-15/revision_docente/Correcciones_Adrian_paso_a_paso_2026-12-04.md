# Adrián · Correcciones paso a paso antes de S16 (04/12/2026)

Basado en la revisión del repo `adrianmra32-boop/IFCD107` (commit `65ff9ed`) y en `sprint-15/Guia_Adrian_S15_S17.md`, que ya describe el camino. Cada paso lleva «Hecho cuando» para poder comprobarlo. El orden importa: los pasos 1 a 3 desbloquean el resto.

## Bloque A · Que el repo corra desde un clon limpio (≈ 45 min)

**Paso 1 · Arreglar `sprint-14/descargar_datos.py`**
- Qué pasa: falla con `IndexError` en la función `trocear` (línea 148, `partes[-2] += " " + partes.pop()`). Ocurre cuando un apartado se parte en exactamente 2 trozos y el último es corto.
- Qué hacer: sustituir esa línea por dos:
  `ultima = partes.pop()` y `partes[-1] += " " + ultima`.
- Segundo fallo: las 3 fuentes `BOC_*` son páginas `.html`, pero el script las guarda como `.pdf` y las abre con pdfplumber. Opciones: descargar los PDF reales del BOC, o leer el HTML con `pandas.read_html`/`BeautifulSoup`. Decidir una y escribirla en el plan de datos.
- Hecho cuando: `python sprint-14/descargar_datos.py` termina sin error en un clon nuevo y escribe `data/corpus.csv`.

**Paso 2 · Fijar la huella del corpus**
- Qué hacer: ejecutar el script, copiar la huella SHA-256 que imprime en la variable `HUELLA` y en `plan_datos_licencias.md` (apartado 4).
- Comprobación a favor: los 3 Reales Decretos ya regeneran 425/425 fragmentos idénticos a `sprint-15/corpus.csv`. Las órdenes del BOC aportan los otros 20.
- Hecho cuando: una segunda ejecución imprime «Huella correcta».

**Paso 3 · Una sola ubicación para los datos**
- Qué pasa: el script escribe en `data/corpus.csv`, pero el corpus entregado está en `sprint-15/corpus.csv`, y `data/` solo tiene un README. El CSV de centros solo está en `sprint-14/`, así que el cuaderno de S15 falla desde su carpeta.
- Qué hacer: dejar el corpus en `data/corpus.csv` y que todos los cuadernos lo lean con una ruta relativa que funcione desde un clon (por ejemplo `../data/corpus.csv`). Los sets de preguntas, junto a su sprint. El CSV de centros, solo si sigue usándose como contexto, y entonces con ruta propia.
- Hecho cuando: desde un clon nuevo, cada cuaderno corre de arriba abajo sin copiar ningún fichero a mano.

**Paso 4 · `requirements.txt` y README de la raíz**
- `requirements.txt` hoy es la plantilla. Poner las versiones con las que corre: `numpy==2.4.6`, `pandas==2.2.3`, `scikit-learn==1.6.1`, `matplotlib`, `joblib`, `pdfplumber`, más lo que añada para embeddings (por ejemplo `sentence-transformers`).
- README de la raíz: nombre del proyecto (hoy «Nombre de la consultora»), tabla de equipo con Adrián, tabla de entregas rellena (S14, S15), y 5 líneas de «Cómo reproducir» (clonar, `pip install -r requirements.txt`, ejecutar el script, abrir cada cuaderno).
- READMEs de `sprint-14/`, `sprint-15/`, `sprint-16/`: quitar «Persona 2/Persona 3», listar los ficheros y dar los pasos de ejecución.
- Hecho cuando: otra persona sigue solo el README y llega a las mismas cifras.

**Paso 5 · Nombres**
- Renombrar `sprint-14/U02_baseline.ipynb` a `02_baseline.ipynb`.
- Quitar el espacio de `sprint-14/backlog_y_sprints .md`.
- Unificar el responsable en el registro: hoy hay «Adrian» y «adrian».

## Bloque B · S15 sobre su proyecto, no sobre la tabla de centros (≈ 1 mañana)

**Paso 6 · Corregir la columna `fuente` del set de desarrollo (`sprint-15/set_desarrollo.csv`)**
- Hoy: 4 de 11 directas citan una fuente que no existe en el corpus (módulo FCT de DAM, módulos de Despliegue y Proyecto de DAW, artículo 12 «Profesorado» de ASIR) y 3 más señalan el artículo equivocado (DEV_01 apunta al art. 3 «Perfil profesional» en vez de la duración; DEV_05 al art. 11 «Espacios» en vez del art. 14 «Acceso»; DEV_09 al art. 9 «Objetivos generales» en vez del módulo de Proyecto).
- Qué hacer, pregunta por pregunta: buscar en `corpus.csv` el fragmento que contiene la respuesta y copiar su `titulo_seccion` exactamente en `fuente` (formato `documento · apartado`, como en el corpus).
- Si la respuesta está en un anexo del BOC que no está en el corpus: o se añade el anexo al corpus (y se regenera la huella), o se cambia la pregunta.
- Hecho cuando: las 11 directas tienen una fuente que existe y contiene la respuesta.

**Paso 7 · Revisar la `fuente` del test (`set_evaluacion_reservado_modificado.csv`)**
- Hoy unas 13 de 27 directas citan fuentes inexistentes (casi todas «BOC_… · ANEXO I»). Además tres fuentes del desarrollo se repiten en el test.
- Qué hacer: corregir solo la columna `fuente`, sin mirar resultados de ningún modelo. Las de tipo «sin respuesta» y «engaño» llevan «(ninguna)».
- Dejar un solo nombre de fichero (el `_modificado` y el original conviven) y que la ficha y la autoevaluación digan el mismo número de preguntas (hoy dicen 45 y el fichero tiene 48).
- Hecho cuando: ninguna directa del test cita una fuente que no esté en el corpus.

**Paso 8 · Nuevo `sprint-15/03_modelos.ipynb` sobre el corpus**
- Guardar el actual como material de clase aparte o borrarlo; no es el entregable.
- Copiar el esqueleto de la guía a `src/recuperadores.py` (BM25, TF-IDF, `hit_at_k`).
- Baseline: TF-IDF sobre `contenido_texto`; Hit@3 en las directas del desarrollo. Es la fila 1 del registro.
- Registro de **12 filas o más**, cambiando una cosa cada vez: tanda A algoritmo (TF-IDF palabras, TF-IDF 1–2 gramas, TF-IDF caracteres, BM25), tanda B parámetros de BM25 (`k1`, `b`), tanda C tamaño de fragmento, tanda D un modelo neuronal (embeddings multilingües en Colab) o RAG con clave gratuita. Columnas: responsable, modelo, parámetros, huella del corpus, semilla, **Hit@3**, desviación, tiempo.
- Desviación: bootstrap sobre las preguntas (200 remuestreos) o Hit@3 por tipo de pregunta; decir cuál.
- Una sola métrica en todo el cuaderno: Hit@3 en el registro, en la elección y en `metadatos.json`.
- Hecho cuando: las filas del registro **no son todas iguales** y el cuaderno corre de arriba abajo en un clon.

**Paso 9 · Fugas**
- Contestar las cinco preguntas con datos, no con «sí». Dos importan aquí: que el set reservado no se haya usado para decidir nada, y que ninguna respuesta del test esté copiada de forma artificial en el corpus.
- La «fuga simulada» del ejercicio (`y_ent == 1` con etiquetas de texto) hoy vale 0 siempre y no demuestra nada. O se quita, o se sustituye por una prueba real de recuperación (por ejemplo, meter una pregunta del test dentro del corpus y comprobar que Hit@3 sube sospechosamente).
- Quitar del registro la nota «ALARMA: AUC sospechosamente alto» si no hay alarma.

**Paso 10 · Elegir el candidato y medir el test una sola vez**
- Elegir con el desarrollo por rendimiento, coste y claridad. Si dos están dentro de la desviación, gana el más simple.
- Medir el candidato en las directas del test, **una vez**. Anotar el resultado tal cual y explicarlo, aunque no llegue al 0,80 de la ficha.
- Hecho cuando: `metadatos.json` (generado por el cuaderno) dice la métrica correcta y el valor de test es Hit@3.

**Paso 11 · `explicacion_modelo.png`**
- No hay variables que permutar. Hacer una de estas: los términos que más pesan en 3 consultas que acierta y 3 que falla (8 términos por fragmento), o un gráfico de Hit@3 por tipo de pregunta con los fallos marcados.
- Añadir 2–3 frases de lectura, y la fila correspondiente en el registro.

**Paso 12 · `justificacion_candidato.md`**
- Rehacerla con las cifras nuevas. Si hay empates, decir también cuánto da el baseline (hoy la tabla no dice que 0,811 es lo mismo que no hacer nada).

## Bloque C · Autoevaluaciones y documentación (≈ 30 min)

**Paso 13 · Rehacer `autoevaluación_Adrian.md` (S15) y `autoevaluacion_adrian.md` (S14)**
- Hoy se ponen 4/4/4/4 y describen un RAG con embeddings, Hit Rate@3 ≥ 0,80 y «el notebook corre sin errores», cosa que no consta en ningún cuaderno ni se cumple desde `sprint-15/`.
- Cada respuesta debe señalar el fichero y la cifra que la respalda. La casilla de README y `requirements.txt` de S14 está vacía.
- Puntuarse con lo que haya tras los pasos 1 a 12.

**Paso 14 · Ficha y backlog**
- La ficha dice «set ciego de 45 preguntas» y el fichero tiene 48; unificar.
- Marcar en el backlog de S16 solo lo que entra seguro (re-ranking y control de alucinaciones) y dejar lo demás como «si sobra tiempo».

## Bloque D · Para entrar en S16 (lo mínimo)

S16 puede empezar cuando estén hechos los pasos 1, 2, 3, 6, 7, 8, 10 y 11, porque son los que dan un asistente medible. Los pasos 4, 5, 9, 12, 13 y 14 se pueden cerrar durante S16, pero no se deben olvidar: sin ellos la reproducibilidad y la autoevaluación siguen sin sostenerse.

## Preguntas para la tutoría (las mismas del informe del 03/12)
1. ¿Qué decisión de tu cliente ayuda a tomar un modelo que adivina «grado medio o superior» a partir del centro?
2. ¿Qué da contestar siempre «Grado Superior»?
3. En DEV_05 señalas el artículo 11 como fuente. Ábrelo: ¿de qué trata?
4. ¿Dónde están en tu corpus los anexos del BOC que citas como fuente?

## Límites
- No se ha podido comprobar la parte del corpus procedente del BOC (el entorno bloquea gobiernodecanarias.org).
- La lista de fuentes inexistentes viene de comparar con los títulos del corpus; antes de corregir, abrir cada fragmento.
