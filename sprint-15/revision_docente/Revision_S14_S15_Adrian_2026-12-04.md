# Revisión S14 + S15 · Adrián (proyecto individual) · 04/12/2026

Repo: `adrianmra32-boop/IFCD107`, último commit `65ff9ed` (04/12). Solo lectura: clon limpio, copia de trabajo aparte.
Entorno de la prueba: Python 3.13, numpy 2.4.6, pandas 2.2.3, scikit-learn 1.6.1 (las versiones que declara su `metadatos.json`; su `requirements.txt` está vacío).

## Veredicto: NO OK para S16 (todavía)

Lo que hay **se reproduce**, pero **no es su proyecto**. S14 y S15 siguen tratando una tabla de 21 centros de FP (tarea «grado medio o superior»), no el asistente de normativa de FP que dice la ficha. El corpus, el set de desarrollo y el set reservado existen, pero ningún cuaderno los usa y las fuentes de las preguntas siguen mal. S16 es evaluar, demostrar y documentar un asistente que hoy no existe. Según el propio informe docente del 03/12, arreglarlo es «una mañana de trabajo»; hecho eso, pasa a OK.

## Qué se reproduce

| Pieza | Resultado |
|---|---|
| S14 `01_eda.ipynb` (desde `sprint-14/`) | Corre entero; salidas idénticas a las guardadas |
| S14 `U02_baseline.ipynb` | Corre; exactitud 0,75 y F1 0,429 en validación, idéntico a lo guardado |
| S15 `03_modelos.ipynb` **tal como está en `sprint-15/`** | **Falla**: `FileNotFoundError: datos_fp_informatica_canarias.csv` (el CSV está solo en `sprint-14/`) |
| S15 con el CSV copiado de `sprint-14/` | Corre en segundos. Dos ejecuciones idénticas. 10/10 filas de `registro.csv` iguales a las entregadas (0,8111 ± 0,0157 en todas), `metadatos.json` igual salvo la fecha, `modelo_candidato.joblib` con las mismas probabilidades (diferencia 1e-16) |
| S14 `descargar_datos.py` | **Falla tal cual** con `IndexError` en `trocear` (línea 148, `partes[-2] += " " + partes.pop()`: falla cuando un apartado tiene exactamente 2 trozos y el último es corto). Con esa línea corregida, los 3 Reales Decretos regeneran **425/425 fragmentos idénticos** a `sprint-15/corpus.csv` |
| Las 3 órdenes del BOC (20 fragmentos del corpus) | **No verificado**: el proxy de la nube bloquea gobiernodecanarias.org. Además el script guarda esas URL `.html` como `.pdf` y las abre con pdfplumber; sospecho que no funcionarían aunque hubiera red, pero no lo he podido comprobar |
| `HUELLA` del script | Vacía: nunca pegó la huella SHA-256 que el script pide |

## Qué falla y por qué

1. **Los cuadernos no evalúan el proyecto.** Los nueve modelos dan 0,811, igual que no hacer nada (17 de 21 filas son «Grado Superior»). El AUC de test 1,0 se basa en una sola fila de grado medio.
2. **La fuga simulada sigue sin activarse.** `y_ent == 1` con etiquetas de texto vale 0 siempre; el registro lleva la nota «ALARMA: AUC sospechosamente alto» con 0,811. La explicación (i–v) dice que 0,81 es «razonable».
3. **Preguntas con fuente equivocada o inexistente** (comprobación aproximada contra los títulos de `corpus.csv`): en desarrollo, 4 de 11 directas citan una fuente que no existe (p. ej. módulos de DAM/DAW, art. 12 de ASIR); en el test reservado, 13 de 27 directas (casi todas «BOC_… · ANEXO I»: los anexos del BOC no están en el corpus). Coincide con el informe docente del 03/12 (4/11 y 14/33).
4. **Métrica mezclada**: el registro mide exactitud; el test, la gráfica y la explicación usan AUC; `metadatos.json` etiqueta como exactitud un valor de test que es AUC.
5. **`explicacion_modelo.png`** es la importancia por permutación de isla/centro/municipio de la tabla, no los términos del buscador que pedía la nota del 28/11.
6. **Registro de 10 filas** (la rúbrica pide 12 o más), con «Adrian» y «adrian» como dos responsables.

## Cifras declaradas frente a reproducidas

- Declara 0,811 en CV y AUC 1,0 en test: **coincide** con lo reproducido (pero no significa nada, ver arriba).
- `autoevaluación_Adrian.md` (S15) y la de S14 se ponen 4/4/4/4. Describen un asistente RAG con embeddings y Hit Rate@3 ≥ 0,80, «set ciego de 45 preguntas» (el fichero tiene 48) y «el notebook corre sin errores» (falla desde `sprint-15/`). No hay ningún cuaderno de recuperación que respalde esas frases. En la de S14 la casilla de README y requirements está vacía.
- Los informes docentes (`revision_docente/` S14 y S15) ya señalaban estos mismos puntos el 03/12. Desde entonces solo hay renombrados de ficheros, la autoevaluación y la corrección de «Ana/Luis»; los problemas de fondo no se han tocado.

## Lo que debe corregir (por orden)

Para desbloquear S16:
1. Un cuaderno de S15 sobre **su corpus y sus preguntas** (TF-IDF / BM25 / n-gramas como en la guía), con registro propio de ≥ 12 filas.
2. Corregir la columna `fuente` de las 11 preguntas de desarrollo (abrir el fragmento y comprobar que contiene la respuesta) y revisar las del test; quitar o rehacer las que dependen de los anexos del BOC, o añadir esos anexos al corpus.
3. Rehacer `explicacion_modelo.png` con los términos que pesan en la recuperación (3 aciertos y 3 fallos).

Reproducibilidad:
4. Poner los datos que lee cada cuaderno en la carpeta del propio cuaderno (o ruta relativa que funcione) y que corra de arriba abajo desde un clon.
5. Corregir `descargar_datos.py` (el `IndexError`, el tratamiento del `.html` del BOC, pegar `HUELLA`). Apuntar que escribe en `data/corpus.csv` y que el corpus entregado está en `sprint-15/`.
6. `requirements.txt` de la raíz con las versiones reales y README de la raíz y de `sprint-14/`, `sprint-15/`, `sprint-16/` con pasos de ejecución (siguen en plantilla, con «Persona 2/3»).
7. Renombrar `U02_baseline.ipynb` a `02_baseline.ipynb`; unificar «adrian»/«Adrian»; arreglar la fuga simulada o quitarla; una sola métrica en registro, test y metadatos.
8. Rehacer las autoevaluaciones de S14 y S15 con lo que realmente hay.

## Límites de esta revisión
- BOC (gobiernodecanarias.org) y datos.canarias.es bloqueados: la parte del corpus procedente del BOC y el cruce de centros con datos abiertos no se han comprobado.
- La comprobación de fuentes de las preguntas es una coincidencia con los títulos del corpus; no he leído cada fragmento a mano. Úsala como orden de magnitud.
- No se ha ejecutado ningún cuaderno de embeddings porque no existe ninguno.
