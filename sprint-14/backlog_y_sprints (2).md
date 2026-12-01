# Backlog, objetivos por sprint y evidencias Scrum

**Proyecto:** Asistente de FP (DAM, DAW y ASIR) · **Product Owner:** el docente · **Scrum Master:** Adrián Rodríguez (proyecto individual)

> Tablero con las columnas *Pendiente · En curso · En revisión · Hecha* y las historias cargadas desde el primer día. Capturas al final de cada sprint en `scrum/` dentro de `sprint-NN/`. Al ser un proyecto individual, la evidencia de metodología (criterio G) es este tablero, los sprints completos, una retrospectiva escrita cada sprint y commits a lo largo de todos los días.

## 1. Formato de historia de usuario
> **Como** [rol] **quiero** [acción / resultado] **para** [beneficio]. Criterios de aceptación numerados · tamaño S / M / L · sprint.

## 2. Backlog (14 historias)
Alcance mínimo: H1–H8, H11–H14. **H9 y H10 son opcionales: solo si sobra tiempo** tras cumplir el umbral con lo mínimo.

| ID | Historia | Criterios de aceptación | Tam. | Sprint | Estado |
|---|---|---|---|---|---|
| H1 | Como orientador quiero una pregunta con métrica para saber si el asistente vale la pena | ① Ficha en 1 página ② umbrales de Hit@3 y fidelidad escritos | S | 14 | Hecha (ficha v1, 26/11) |
| H2 | Como responsable de datos quiero documentar fuente y licencia de D1, D2 y D3 | ① Enlace exacto y frase literal de licencia por fuente ② fecha de consulta ③ cita lista | S | 14 | En curso |
| H3 | Como responsable de datos quiero un script que construya el corpus | ① `descargar_datos.py` genera `data/corpus.csv` ② comprueba la huella ③ otra persona lo ejecuta con el README | M | 14 | Pendiente |
| H4 | Como equipo quiero un EDA del corpus | ① Informe de calidad con acción por hallazgo ② 4 gráficos ③ un hallazgo que cambia el enfoque | M | 14 | Pendiente |
| H5 | Como equipo quiero un baseline léxico para poder comparar | ① Métrica y partición escritas antes ② Hit@1 y Hit@3 en desarrollo para azar, TF-IDF y BM25 ③ análisis de fallos | M | 14 | Pendiente |
| H6 | Como evaluador quiero el set de preguntas completo | ① 48 preguntas del reservado con respuesta, fuente y tipo ② 10–12 de desarrollo ③ el reservado sin abrir | M | 14 | En curso |
| H7 | Como responsable ético quiero un registro de riesgos específico | ① ≥ 5 riesgos con P, I y medida ② clasificación AI Act justificada | S | 14 | En curso |
| H8 | Como usuario quiero un RAG denso que supere al baseline | ① ≥ 3 configuraciones (chunk, nº de fragmentos, embeddings) ② `registro.csv` con una fila por prueba ③ medidas en desarrollo | L | 15 | Pendiente |
| H9 | Como usuario quiero re-ranking con cross-encoder *(opcional)* | ① Comparado con H8 en desarrollo ② tiempo por consulta anotado | M | 15 | Pendiente |
| H10 | Como evaluador quiero un LLM como juez contrastado con revisión manual *(opcional)* | ① 15 respuestas revisadas a mano ② acuerdo juez–manual anotado | M | 16 | Pendiente |
| H11 | Como usuario quiero respuestas con cita y «No consta» cuando no hay respaldo | ① Cada respuesta con `documento · apartado` ② umbral de abstención elegido en desarrollo ③ explicación: fragmento recuperado y términos que pesan | M | 15 | Pendiente |
| H12 | Como cliente quiero medir una sola vez en el set reservado | ① Hit@3, fidelidad y alucinaciones del candidato ② por tipo de pregunta ③ resultado anotado sin retocar después | M | 16 | Pendiente |
| H13 | Como usuario quiero un demostrador con citas | ① Chat en Streamlit o Gradio ② aviso de que es una IA ③ ejemplo de «No consta» y de engaño rechazado ④ plan B en vídeo | L | 16 | Pendiente |
| H14 | Como cliente quiero memoria técnica y defensa | ① 10–15 páginas con *model card* ② diapositivas ensayadas ③ las 10 preguntas probables con respuesta | L | 16–17 | Pendiente |

**Riesgos enlazados a historias:** R-01 y R-02 (alucinación y respuestas sin fuente) → H11, H12 · R-03 (tablas mal leídas) → H4 · R-04 (licencia) → H2 · R-05 (decisiones sobre personas) → H13, H14 · R-06 (fuga entre sets) → H6, H12 · R-07 (carga de una sola persona) → todo el backlog.

## 3. Objetivo de cada sprint (Sprint Goal)
| Sprint | Fechas | Objetivo (una frase medible) | Hito |
|---|---|---|---|
| 14 | hasta lun 30/11 14:00 | Tener el corpus con huella, el EDA, un baseline con Hit@3 medido en desarrollo y el plan de datos con licencias verificadas | 30/11 14:00: backlog, riesgos, README y autoevaluación |
| 15 | 1–3/12 | Un RAG que supere el Hit@3 del baseline, con ≥ 3 configuraciones registradas y cita en cada respuesta | 3/12: candidato elegido |
| 16 | 4, 9 y 10/12 | Medir el reservado una sola vez, demostrador con citas y memoria de 10–15 páginas | 10/12 14:30: congelación (etiqueta `v1.0-entrega`) |
| 17 | 11 y 14/12 | Defender con diapositivas ensayadas | 11/12 ensayo · 14/12 defensa |

## 4. Ceremonias (en solitario, escritas)
| Ceremonia | Cuándo | Qué se anota |
|---|---|---|
| Planning | Primeros 30 min del sprint | Objetivo, historias elegidas, capacidad en horas |
| Daily (10 min) | Inicio de cada sesión | Tres líneas en el tablero: ¿qué hice? ¿qué haré? ¿qué me bloquea? |
| Review | Última hora | Qué funciona y qué no, y cambios al backlog |
| Retrospectiva (15 min) | Tras la review | 1 cosa que seguir, 1 que cambiar, 1 acción concreta |

## 5. Retrospectivas (una fila por sprint)
| Sprint | Qué fue bien | Qué mejorar | **Acción concreta acordada** | ¿Se cumplió la acción del sprint anterior? |
|---|---|---|---|---|
| 14 | *(escríbelo tú al cerrar el sprint)* | | | — |
| 15 | *(se rellena al acabar el Sprint 15)* | | | |
| 16 | *(se rellena al acabar el Sprint 16)* | | | |
