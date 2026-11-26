# Ficha de proyecto (1 página) · Anexo A

**Equipo (nombre de la consultora):** Consultoría IA FP (Individual) · **Fecha:** 26/11/2026 · **Versión:** 1

## 1. Equipo y roles iniciales
| Persona | Rol en el Sprint 14 | Rotación prevista (S15 / S16) |
|---|---|---|
| Adrian Rodriguez | Scrum Master | Adrian Rodriguez (proyecto individual) |
| Adrian Rodriguez | Responsable técnico | Adrian Rodriguez (proyecto individual) |
| Adrian Rodriguez | Responsable de datos | Adrian Rodriguez (proyecto individual) |
| Adrian Rodriguez | Responsable de IA responsable | Adrian Rodriguez (proyecto individual) |

## 2. Brief elegido y pregunta de negocio
- **Brief:** ~~1 Demanda turística · 2 Cultivos~~ · **3 Asistente FP** · ~~4 Energía · Libre~~
- **Pregunta de negocio en una frase:** ¿Podemos responder consultas sobre titulaciones, módulos y currículos de Formación Profesional en Canarias citando la normativa oficial con al menos un 85 % de precisión, para que el alumnado y orientadores resuelvan sus dudas en segundos sin errores?

## 3. Cliente y decisión que se apoyará
- **Quién usará el resultado:** Alumnado, futuros estudiantes y orientadores educativos de Formación Profesional en Canarias.
- **Decisión concreta que mejorará (y qué pasa hoy sin el modelo):** Elegir itinerario formativo, comprobar requisitos de acceso o consultar contenidos de módulos. Hoy en día deben descargar y leer manualmente múltiples decretos y fichas en PDF extensas y dispersas entre webs estatales y autonómicas, perdiendo tiempo o interpretando mal la normativa vigente.

## 4. Datos
| Fuente | Enlace | Licencia | Tamaño | Variables clave | Limitaciones previstas |
|---|---|---|---|---|---|
| D1 · Catálogo TodoFP (MEFPD) | `https://www.todofp.es` | Aviso legal MEFPD (Ley 37/2007) | ~2–5 MB / ficha PDF | `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente` | Estructura heterogénea en PDFs antiguos y necesidad de limpieza de encabezados. |
| D2 · Currículos FP Canarias | `https://www.gobiernodecanarias.org/educacion/web/formacion_profesional/` | CC BY 4.0 | ~1–4 MB / decreto PDF | `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente` | Posibles actualizaciones normativas recientes o tablas curriculares difíciles de extraer. |

## 5. Métrica y baseline
- **Métrica de negocio:** Ahorrar al menos 15 minutos por consulta normativa frente a la búsqueda manual en PDFs y evitar errores de matrícula o convalidación.
- **Métrica técnica y umbral de éxito:** Faithfulness (fidelidad al contexto sin alucinaciones) $\ge 0,85$ y Hit Rate@3 (recuperación del fragmento correcto entre los 3 primeros) $\ge 0,80$ sobre el set de preguntas de evaluación.
- **Baseline previsto:** Búsqueda léxica simple por palabras clave (BM25 / TF-IDF) sin generación neuronal, devolviendo el fragmento más parecido.
- **Partición de datos:** Aleatoria estratificada por familia profesional/documento (70 % train/índice de prueba, 15 % validación, 15 % test reservado para el candidato final).

## 6. Modelos previstos
1. **Baseline:** Recuperador léxico BM25 + respuesta extractiva directa.
2. **Modelo 2:** Pipeline RAG denso con embeddings multilingües (`bge-m3` o `multilingual-e5`) + base vectorial (Chroma/FAISS) + LLM ligero open-source.
3. **Modelo 3 (neuronal / avanzado):** RAG híbrido (búsqueda semántica + léxica) con *re-ranking* neuronal (Cross-Encoder) y prompt estricto de citación de fuentes.

## 7. Demostrador
- **Tecnología y funcionamiento:** Aplicación web interactiva en **Streamlit** (o Gradio) con interfaz de chat donde el usuario escribe su duda de FP y recibe la respuesta redactada junto con las citas exactas y enlaces al boletín o ficha oficial. *(Plan B: vídeo demostración de 90 segundos).*

## 8. Riesgos
- **Riesgo de datos:** Extracción deficiente de tablas de horas/módulos en los PDFs oficiales. *Mitigación:* usar parsers especializados (`PyMuPDF`/`pdfplumber`) y revisar manualmente los fragmentos críticos.
- **Riesgo ético / técnico (alucinaciones):** Que el LLM invente requisitos legales o convalidaciones inexistentes. *Mitigación:* forzar respuesta solo con contexto recuperado y devolver «No consta en la normativa cargada» si la similitud es baja.
- **Riesgo de equipo:** Carga de trabajo concentrada al ser un equipo de una sola persona. *Mitigación:* priorizar un alcance acotado de ciclos (ej. familia de Informática y Comunicaciones) y automatizar scripts desde el inicio.
- **AI Act y datos personales:** Riesgo **limitado** (obligación de transparencia: avisar al usuario de que interactúa con una IA y mostrar fuentes). Datos personales: **No**.

## 9. Backlog
- **Historias principales:** (1) Descargar y limpiar PDFs oficiales D1 y D2; (2) Crear pipeline de chunking y base vectorial; (3) Evaluar baseline frente a RAG con `set_preguntas.csv`; (4) Desplegar interfaz con citas verificables.
- **Objetivos medibles por sprint:**
  - **Sprint 14:** Entregar ficha, plan de datos con licencias validadas, inventario de riesgos y set inicial de 30 preguntas de evaluación.
  - **Sprint 15:** Implementar baseline BM25 y comparar al menos 3 configuraciones de RAG midiendo Hit Rate@3 y Faithfulness.
  - **Sprint 16:** Ajustar el modelo ganador (*re-ranking* y control de alucinaciones) alcanzando el umbral de $\ge 0,85$ en fidelidad.
  - **Sprint 17:** Desplegar el demostrador funcional en Streamlit con citas a los PDFs oficiales y preparar la defensa final.

**Respuesta del docente:**
