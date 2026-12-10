# Versión de referencia de S14 y S15 · Adrián

Rama `referencia-s14-s15`, 05/12/2026; **rehecha el 10/12/2026 sobre el `main` de Adrián (`32dadc2`)**, conservando lo que él arregló ese día (ver al final). Rehecha desde cero con el mismo método que en otros equipos y comprobada en un clon nuevo de GitHub. **No es trabajo del alumno**: sirve de modelo y de base reproducible. Los registros están firmados «referencia».

## Qué cambia respecto a lo que había
| Antes | Ahora |
|---|---|
| S14 y S15 trataban la tabla de 21 centros («grado medio o superior»), nueve modelos con 0,811 = no hacer nada | S14 y S15 tratan el **asistente de normativa**: recuperar el fragmento correcto (Hit@3) en el corpus de los tres RD |
| `descargar_datos.py` fallaba (`IndexError`, luego sangría rota tras la última edición) y la huella estaba vacía | Arreglado; regenera los 425 fragmentos idénticos a los entregados; huella `dc5db412…` fijada y comprobada |
| 20 de los 445 fragmentos eran «BOC» de otras materias | Quitados (ver abajo). Corpus: `data/corpus.csv`, 425 fragmentos |
| `fuente` de las preguntas: «Normativa FP Canarias / LOE» o apartados inexistentes | `fuente` = `titulo_seccion` real; columna nueva `en_corpus` (sí / parcial / no) |
| Registro de 10 filas iguales, métrica mezclada (exactitud, AUC) | 13 filas (12 modelos + azar), **una métrica: Hit@3**, desviación bootstrap |
| Cuaderno S15 fallaba desde `sprint-15/` | Todos los cuadernos buscan la raíz y corren desde la raíz o desde su carpeta |
| `requirements.txt` y README de plantilla | Rellenados |

## Lo que no se puede ignorar
1. **Los «BOC» del corpus no eran de FP.** Las tres URL apuntaban a otras disposiciones del mismo número del BOC (orden de menores, anuncios tributarios, ley de Academias). El corpus de referencia es solo BOE. **Los currículos canarios (BOC) no están**: hay que localizar las URL correctas y ejecutar el script en un equipo con acceso a gobiernodecanarias.org (desde aquí está bloqueado).
2. **Sets de preguntas.** Desarrollo: 13 preguntas nuevas, todas con la respuesta leída en el corpus (las 11 antiguas tenían fuentes mal; 4 citaban apartados inexistentes). Reservado: solo se cambió la columna `fuente` y se añadió `en_corpus`, etiquetando **leyendo el corpus, sin ejecutar ningún modelo**. De las 27 directas, **10 tienen la respuesta en el corpus, 5 en parte y 12 no** (currículo canario, cursos de cada módulo, requisitos de acceso de la LOE, plazos…). Algunas `respuesta_esperada` no se sostienen con el texto (p. ej. el «22 %» de FCT: el corpus dice 220 h de 2000 y 22 ECTS).
3. **Test mirado una vez**: Hit@3 = 0,400 (4/10). No se vuelve a elegir con él. Para S16 hacen falta preguntas nuevas.

## Cifras
| | Hit@3 |
|---|---|
| Azar (desarrollo) | 0,077 |
| Baseline TF-IDF palabras = **candidato** (desarrollo, 13 preguntas) | 0,692 ± 0,144 |
| Candidato en el reservado, 10 directas con respuesta en el corpus (una vez) | **0,400** (4/10) |
| Umbral de la ficha | 0,80 → no se cumple |

Regla de elección escrita antes de comparar: 11 de 12 modelos empatan con el mejor dentro de la desviación; gana el más simple (el baseline). No hay filtro de alucinaciones en S15 porque el recuperador no genera texto; la «fidelidad ≥ 0,85» de la ficha y el control de alucinaciones son de S16 (el umbral es el de la ficha, no «0 alucinaciones»).

## Qué no se ha podido verificar
- La tanda D (embeddings multilingües): sin acceso a los pesos de Hugging Face desde el entorno. El cuaderno la ejecuta sola si hay `sentence-transformers` y red; si no, lo dice y no inventa fila.
- La parte del BOC (bloqueado), y cualquier cosa en Windows (solo se ha ejecutado en Linux).

## Qué queda para Adrián / S16
Preguntas nuevas reservadas; filtrar o reordenar por ciclo (el fallo típico es mezclar DAM, DAW y ASIR); añadir los currículos canarios al corpus; capa de generación con «No consta» y medida de fidelidad; `autoevaluación_Adrian.md` (S15) y `autoevaluacion_adrian.md` (S14) siguen describiendo un RAG con embeddings que no existe: rehacerlas con las cifras de este documento; `sprint-16/` y `sprint-17/`.

## Ficheros que no se han tocado
`revision_docente/` (informes del docente), `Guia_Adrian_S15_S17.md`, autoevaluaciones, `riesgos_eticos.md`, `plan_datos_licencias.md` (sigue citando los decretos canarios y el CSV de centros: ver arriba), `datos_fp_informatica_canarias.csv` (contexto, ya no se usa). Cambios menores: `ficha_proyecto.md` dice 48 preguntas (decía 45) y `backlog_y_sprints .md` pierde el espacio.

## Actualización 10/12/2026: qué se conserva del trabajo de Adrián de hoy
- **Se conserva:** su corrección de las preguntas del reservado, en `sprint-15/set_evaluacion_reservado_v2.csv` (renombrado; 48 preguntas, las 27 directas citan un fragmento que existe y su respuesta está en él; **ningún modelo la ha medido**, queda para S16), sus cambios de contenido en `backlog_y_sprints.md` y `plan_datos_licencias.md` (solo se quita el espacio del nombre), `02_baseline.ipynb` con ese nombre, y la idea de las URL de `sede.gobiernodecanarias.org` para el BOC (comentadas en `descargar_datos.py`, sin comprobar).
- **Se reemplaza por la referencia:** `descargar_datos.py` (el suyo tenía `IndentationError`), `03_modelos.ipynb` (sin la parte de la tabla de 21 centros), `registro.csv`, `metadatos.json`, `set_desarrollo.csv`, `src/recuperadores.py`, `explicacion_modelo.png`, `requirements.txt`, READMEs y `data/corpus.csv` (425 fragmentos; quita los 20 «BOC» que eran de otras materias).
- **Se borra:** `data/corpus .csv`, `sprint-15/corpus.csv` (ahora solo `data/corpus.csv`), `sprint-14/01_eda .ipynb` y `set_evaluacion_reservado .csv` (nombres con espacio).
- **Autoevaluaciones:** reescritas como borrador con lo que realmente hay. Adrián debe leerlas, corregir lo que no sea cierto y firmarlas.
