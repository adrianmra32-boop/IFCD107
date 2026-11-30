# Kit de apoyo · Sprint 14 · Adrián

Material para cerrar el Sprint 14 (**lunes 30/11, 14:00**). Está basado en las plantillas oficiales del sprint y en lo que ya hay en tu repositorio. **Lo que lleva ⚠ lo rellenas tú**: son datos que solo se pueden comprobar en la web oficial o que son decisiones tuyas.

## Orden de trabajo (de menos a más dependencia)
1. **Corpus:** rellena las `url` de `FUENTES` en `descargar_datos.py`, ejecútalo y pega la huella en `HUELLA`.
2. **Licencias:** completa los ⚠ del `plan_datos_licencias.md` con la frase literal, la URL y la fecha.
3. **Preguntas:** escribe 10–12 en `set_desarrollo.csv` mirando el corpus; completa `respuesta_esperada` y `fuente` del reservado.
4. **Cuadernos:** ejecuta `01_eda.ipynb` y `02_baseline.ipynb` de arriba abajo y **guárdalos con las salidas** (si no, el repo muestra celdas vacías).
5. **Medición:** haz las 5 búsquedas cronometradas en `medicion_baseline_humano.md`.
6. **Cierre:** revisa `backlog_y_sprints.md` y `riesgos_eticos.md`, escribe la retro del S14 y rellena `autoevaluacion_adrian.md`.

## Dónde va cada archivo
| Archivo | Va en tu repo | Estado |
|---|---|---|
| `descargar_datos.py` | `sprint-14/` | Listo; **faltan las URLs** de los 6 PDFs |
| `01_eda.ipynb` | `sprint-14/` | Listo; falta ejecutarlo y escribir el hallazgo (apartado 5) |
| `02_baseline.ipynb` | `sprint-14/` | Listo; falta ejecutarlo y rellenar la causa de cada fallo (apartado 5) |
| `set_evaluacion_reservado.csv` | `sprint-14/` (sustituye al actual) | 48 preguntas en las 5 columnas de la plantilla; **faltan respuesta y fuente** de las de tipo directa y varias fuentes |
| `set_desarrollo.csv` | `sprint-14/` | Solo cabecera: lo escribes tú |
| `plan_datos_licencias.md` | `sprint-14/` (sustituye al actual) | Limpio (un solo linaje, apartados 1–7); los ⚠ son tuyos |
| `backlog_y_sprints.md` | `sprint-14/` | Borrador completo (14 historias); falta la retro del S14 |
| `riesgos_eticos.md` | `sprint-14/` | Borrador con 9 riesgos específicos; revisa cada fila |
| `medicion_baseline_humano.md` | `sprint-14/` | Tabla vacía: la medición es tuya |
| `autoevaluacion_adrian.md` | `sprint-14/` | En blanco |
| `README.md`, `requirements.txt` | raíz del repo (sustituyen a los actuales) | Listos; faltan los ⚠ |
| `gitignore_anadir.txt` | añade sus líneas a `.gitignore` | Evita subir PDFs y claves |

## Cambios respecto a lo que tienes ahora
- **Preguntas: 45 → 48.** El CSV original tenía la fila 45 rota (una coma sin comillas) y no tenía respuesta, fuente ni tipo. Añadí tres de **intento de engaño** (46–48) porque la plantilla las pide. Si las quitas, actualiza la ficha y el plan.
- **Tipos propuestos:** *sin respuesta* para 9, 17, 28, 29, 30, 32, 35, 36, 38, 40, 43 y 44 (parecen trámites que no están en los decretos) y *varias fuentes* para 4, 11, 20, 21, 25 y 34. Son una propuesta: cuando tengas el corpus, si la respuesta aparece, cámbiala a *directa* y pon la fuente.
- **Sprint 15 de la ficha:** dice que las 3 configuraciones se comparan «sobre el set reservado». Eso gasta el set ciego. Compáralas en `set_desarrollo.csv` y deja el reservado para una sola medida en el S16.
- **Licencias:** «verificada sin restricciones CC BY 4.0» y «equivalente a CC BY 4.0» no valen hasta que la frase aparezca literal en la fuente. La Ley 37/2007 es el marco, no la licencia.
- **D3 (`datos_fp_informatica_canarias.csv`):** no está en el plan y tiene 4 filas sin confirmar (IES San Bartolomé SMR, CPFP Akacenter DAM, CIFP Gran Sur DAM, IES Villa de Mazo DAM). Está recogido en el plan de datos: documéntalo, limpia esas filas o retíralo.
- **Pistas del equipo Error404 (ya incluidas en el plan de datos, marcadas como «a verificar»):** su repo usa datos abiertos de datos.canarias.es para los centros, aviso legal de TodoFP con condiciones de integridad y atribución, y textos normativos del BOE amparados en el art. 13 de la Ley de Propiedad Intelectual. Separan además un set de desarrollo (12 preguntas) de otro de 40. No las copies: léelas y cita lo que veas en las páginas.
- **Corpus:** el script añade a `titulo_seccion` la sigla del PDF (`RD_DAM · Artículo 5…`), que es el formato `documento · apartado` de las preguntas. Mantiene las 4 columnas de tu ficha.

## Qué se probó y qué no
- **Probado:** el script, el EDA y el baseline se ejecutaron de principio a fin con 6 PDFs de **juguete** (texto inventado, no se incluye). La huella, el modo `--local`, las comprobaciones y el fallo con mensaje claro cuando falta el corpus funcionan.
- **No probado:** la descarga real (desde el entorno donde se preparó no se llega al BOE ni al BOC) y la extracción de los PDFs reales. Los cortes por apartado buscan «Artículo N», «Módulo Profesional:», disposiciones y anexos; si tus PDFs usan otro formato, ajusta `RE_TITULO`. Usa `python sprint-14/descargar_datos.py --comprobar` para ver cómo empieza cada PDF antes de construir.
- **Pistas de fuentes:** las normas estatales de los tres títulos son el Real Decreto 450/2010 (DAM), el 686/2010 (DAW) y el 1629/2009 (ASIR), publicados en el BOE; confirma los números y la URL del PDF en el BOE. Para Canarias, busca el currículo de cada ciclo en la web de FP de la Consejería de Educación o en el BOC.

## Lo que sigue sin estar hecho (para que no se te olvide)
- Fotografía del tablero (`sprint-14/scrum/`) y commits a lo largo de los días: no se pueden fabricar.
- Retrospectiva del S14 y autoevaluación: son tuyas.
- Sprint 15: la nota de la técnica de explicación (términos que más pesan, TF-IDF) está aparte.
