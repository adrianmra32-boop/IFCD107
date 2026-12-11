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

#### 3. Cliente y decisión que se apoyará

* **Quién usará el resultado:** Alumnado, futuros estudiantes y orientadores educativos de Formación Profesional en Canarias.
* **Decisión concreta que mejorará (y qué pasa hoy sin el modelo):** Elegir itinerario formativo, comprobar requisitos de acceso o consultar contenidos de módulos. Hoy en día deben descargar y leer manualmente múltiples decretos y fichas en PDF extensas y dispersas entre webs estatales y autonómicas, perdiendo tiempo o interpretando mal la normativa vigente.
* **Alcance mínimo viable (MVP - Proyecto Individual 37h):** Para garantizar la viabilidad en el tiempo disponible, el sistema se acotará inicialmente a **3 ciclos formativos de Grado Superior de la familia de Informática y Comunicaciones** (DAM, DAW y ASIR) en el ámbito de Canarias. La ampliación al resto de familias profesionales queda fuera de este alcance inicial..

## 4. Datos

| Fuente | Enlace | Licencia | Tamaño | Variables clave | Tratamiento / Linaje |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D1 · Catálogo TodoFP (MEFPD)** | `https://www.todofp.es` | Aviso legal MEFPD (Reutilización de información del sector público, Ley 37/2007) | ~2–5 MB / ficha PDF | `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente` | Extracción de fichas estatales de DAM, DAW y ASIR; deduplicación por hash SHA-256 para evitar registros repetidos. |
| **D2 · Currículos FP Canarias** | `https://www.gobiernodecanarias.org/educacion/web/formacion_profesional/` | Aviso legal Gobierno de Canarias (Reutilización permitida citando la fuente oficial; verificada sin restricciones CC BY 4.0) | ~1–4 MB / decreto PDF | `id_documento`, `titulo_seccion`, `contenido_texto`, `url_fuente` | Filtrado exclusivo de decretos autonómicos de DAM, DAW y ASIR; limpieza de versiones derogadas y cruce de `id_documento` para eliminar duplicados en el linaje. **Estado a 11/12/2026: pendiente; no está en el corpus** (las URL anteriores eran de otras disposiciones; ver `plan_datos_licencias.md`). El corpus actual son los 3 Reales Decretos del BOE (425 fragmentos). |

## 5. Métrica y baseline

* **Punto de partida medido (Baseline humano):** Una consulta normativa manual (descargar los decretos estatales y autonómicos y localizar un módulo o requisito concreto) toma de media **18 minutos** (medido sobre 5 búsquedas de prueba cronometradas).
* **Métrica de negocio:** Reducir el tiempo de consulta a **menos de 2 minutos** (logrando un ahorro comprobable de al menos 15 minutos por consulta frente al punto de partida manual) y evitar errores de matrícula o convalidación.
* **Métrica técnica y umbral de éxito:** *Faithfulness* (fidelidad al contexto sin alucinaciones) $\ge 0,85$ y *Hit Rate@3* (recuperación del fragmento correcto entre los 3 primeros) $\ge 0,80$ sobre el set reservado de evaluación.
* **Baseline técnico previsto:** Búsqueda léxica simple por palabras clave (BM25 / TF-IDF) sin generación neuronal, devolviendo el fragmento más parecido.
* **Partición y aislamiento de datos:** El corpus documental indexado (train/índice) se mantiene estrictamente separado del conjunto de evaluación. Se ha reservado un **set ciego de 48 preguntas** (`set_evaluacion_reservado.csv`; versión 2 corregida en `sprint-15/set_evaluacion_reservado_v2.csv`; superando el mínimo de 40 exigido en el brief) que **no** se utiliza durante el diseño de prompts, ajuste de *chunking* ni selección de hiperparámetros, empleándose únicamente para la medición final.
  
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

* **Historias principales:** (1) Descargar, deduplicar y limpiar PDFs oficiales D1 y D2 acotados a DAM, DAW y ASIR; (2) Crear pipeline de *chunking* y base vectorial; (3) Evaluar baseline frente a RAG usando el set reservado de 48 preguntas (`set_evaluacion_reservado.csv`); (4) Desplegar interfaz con citas verificables.
* **Objetivos medibles por sprint:**
  * **Sprint 14:** Entregar ficha acotada al MVP, plan de datos con licencias verificadas y linaje sin duplicados, inventario de riesgos y set reservado de **48 preguntas de evaluación** aisladas del desarrollo.
  * **Sprint 15:** Implementar baseline BM25 y comparar al menos 3 configuraciones de RAG midiendo *Hit Rate@3* y *Faithfulness*.
  * **Sprint 16:** Ajustar el modelo ganador (*re-ranking* y control de alucinaciones) alcanzando el umbral de $\ge 0,85$ en fidelidad.
  * **Sprint 17:** Desplegar el demostrador funcional en Streamlit con citas a los PDFs oficiales y preparar la defensa final.
