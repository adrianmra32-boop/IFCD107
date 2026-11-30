# Plan ético y registro de riesgos

**Proyecto:** Asistente de FP (DAM, DAW y ASIR) · **Responsable de IA responsable:** Adrián Rodríguez (proyecto individual) · **Versión vigente:** S14 (S15 y S16 pendientes)

> Actualiza el checklist del Sprint 1 para el proyecto final (R6). Se rellena en S14, se revisa en S15 y se cierra en S16 con evidencias. Es un borrador con lo que ya se sabe de tu ficha: léelo, corrige lo que no sea así y cambia ◐ por ✔ solo cuando tengas la evidencia delante.

## Parte A · Checklist ético (versión proyecto final)
Estado: **✔** cumplido con evidencia · **◐** parcial · **✘** no cumplido · **n/a** no aplica.

### A1. Propósito y proporcionalidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Qué problema resolvemos y para quién? ¿Basta una regla simple? | — | ◐ Consultar normativa dispersa en PDFs; el baseline léxico (TF-IDF / BM25) es la «regla simple» que el RAG tiene que superar |  |  | Ficha, `02_baseline.ipynb` |
| ¿Qué pasa si el modelo falla? ¿Quién sale perjudicado? | — | ◐ El alumnado puede elegir ciclo o pedir una convalidación con un dato falso |  |  | R-01, R-02 |
| ¿Usos indebidos previsibles? ¿Qué **no** debe hacerse? | — | ◐ No usarlo para admitir, puntuar o descartar personas ni como sustituto de la secretaría del centro |  |  | R-05, model card (S16) |

### A2. Datos y privacidad (RGPD / LOPDGDD)
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Hay **datos personales**? ¿Podemos evitarlos? | — | ◐ No previstos: normativa pública y listado de centros; el EDA busca correos, DNI y teléfonos |  |  | `01_eda.ipynb` (informe de calidad) |
| ¿Base legal y finalidad claras? | — | n/a si no hay datos personales |  |  | Plan de datos (6) |
| ¿Datos sensibles (salud, biometría, menores, origen…)? | — | ✔ No |  |  | Plan de datos (6) |
| ¿Se pueden reidentificar personas? | — | ◐ Solo si alguien escribe datos propios en una pregunta: el demostrador no los guarda |  |  | Demostrador (S16) |
| ¿Licencia compatible y fuente citada? | — | ◐ Pendiente de comprobar el aviso legal de D1, D2 y D3 |  |  | Plan de datos (1 y 7), R-04 |
| ¿Se guardan datos de usuarios en el demostrador? | — | ◐ Previsto: no se guarda nada |  |  | Demostrador (S16) |

### A3. Sesgo y equidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Quién falta o está infrarrepresentado (sesgo de muestreo)? | — | ◐ Solo tres ciclos de informática; el resto de familias queda fuera y el asistente debe decirlo |  |  | Ficha (alcance), `01_eda.ipynb` |
| ¿Variables proxy de atributos protegidos? | — | ✔ No hay variables de personas |  |  | Plan de datos (2) |
| ¿Rendimiento **por subgrupos** (ciclo, tipo de pregunta)? | — | ◐ Previsto: Hit@3 por ciclo y por tipo de pregunta en S16 |  |  | Set de preguntas (columna `tipo`) |
| ¿Mitigación aplicada y evaluada? | — | ◐ Previsto en S16 (H12) |  |  | Backlog H12 |

### A4. Transparencia y explicabilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿El usuario sabe que interactúa con IA? | — | ◐ Previsto en el demostrador (aviso fijo) |  |  | Demostrador |
| ¿Se explica qué pesa en la respuesta? | — | ◐ Previsto: fragmento recuperado con su cita y términos que más pesan (nota S15) |  |  | `explicacion_modelo.png` |
| ¿Se muestra la **incertidumbre**? | — | ◐ Previsto: «No consta en la normativa cargada» bajo un umbral de similitud |  |  | Baseline apartado 4, demostrador |
| ¿Existe *model card*? | — | ◐ Se escribe en S16 |  |  | `model_card.md` |

### A5. Supervisión humana y robustez
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Una persona revisa las decisiones importantes? | — | ◐ El asistente informa y remite al centro; no decide |  |  | Demostrador, R-05 |
| ¿Qué ocurre con preguntas fuera de alcance o con engaño? | — | ◐ 12 preguntas sin respuesta y 3 de engaño en el set reservado |  |  | `set_evaluacion_reservado.csv` |
| ¿Se ha probado con datos distintos a los de diseño? | — | ◐ Diseño en desarrollo; medida única en el reservado (S16) |  |  | Plan de datos (5) |
| ¿Riesgo de sobreconfianza? ¿Cómo se avisa? | — | ◐ Cita obligatoria y aviso de que se contraste con la norma |  |  | R-01 |

### A6. Impacto y sostenibilidad
| Pregunta | S1 | S14 | S15 | S16 | Evidencia |
|---|---|---|---|---|---|
| ¿Impacto social, laboral o ambiental? | — | ◐ Menos tiempo de consulta; riesgo de que se confíe sin contrastar |  |  | R-01, `medicion_baseline_humano.md` |
| ¿Se elige el modelo más simple que cumple el objetivo? | — | ◐ Se compara con TF-IDF / BM25 antes de usar un LLM |  |  | `registro.csv` (S15) |

## Parte B · Clasificación normativa preliminar
| Cuestión | Respuesta y justificación |
|---|---|
| ¿Trata datos personales? ¿De qué tipo? | No previsto: normativa pública y listado de centros. Se confirma con el EDA (búsqueda de correos, DNI y teléfonos) |
| Base legal / finalidad (si aplica) | No aplica mientras no haya datos personales; si el demostrador guardara preguntas, haría falta base legal y minimización |
| ¿Necesitaría una evaluación de impacto (EIPD)? | No: sin datos personales ni decisiones automatizadas sobre personas |
| **Nivel de riesgo AI Act** | **Limitado** (obligación de transparencia: avisar de que es una IA). Condición: el asistente solo informa. Un sistema que determinara el acceso o la admisión a formación profesional entraría en el ámbito de alto riesgo (educación), así que **no debe puntuar, filtrar ni admitir**. *Verifica la redacción vigente con el docente.* |
| Obligaciones que se derivan | Aviso de que se interactúa con una IA, citas de la fuente, documentación (*model card*) y remisión al centro para trámites |
| ¿Apoya **decisiones sobre personas**? | No: informa de requisitos y contenidos; la decisión es del centro y de la persona |

## Parte C · Registro de riesgos
**P** y **I** de 1 a 3. **Nivel = P × I:** 1-2 bajo · 3-4 medio · 6-9 alto (los altos requieren mitigación evaluada).

| ID | Riesgo (qué puede ir mal y a quién afecta) | Tipo | P | I | Nivel | Medida de mitigación | Responsable | Estado | **Cómo se evaluó la mitigación** |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | El LLM inventa un requisito de acceso o una convalidación y el alumnado decide su matrícula con un dato falso | modelo | 2 | 3 | 6 | Responder solo con el contexto recuperado, cita obligatoria y «No consta en la normativa cargada» bajo el umbral (H11) | Adrián | abierto | Plan: fidelidad y alucinaciones en el reservado (S16); el baseline ya mide cuántas preguntas sin respuesta contestaría |
| R-02 | La norma cargada está derogada, o la estatal y la canaria se contradicen, y el asistente cita la equivocada | datos | 2 | 3 | 6 | Cargar solo versiones vigentes, anotar la fecha de consulta y citar siempre documento y apartado (H2, H3) | Adrián | abierto | Plan: revisar a mano 10 fragmentos de cada ciclo en el EDA |
| R-03 | Las tablas de horas o módulos de los PDFs se extraen mal y el asistente da horas equivocadas | datos | 3 | 2 | 6 | Marcar los fragmentos con muchos números, revisarlos a mano y probar otro parser si hace falta (H4) | Adrián | abierto | EDA, gráfico 4: % de fragmentos con más del 25 % de dígitos por documento |
| R-04 | La licencia de las fuentes no está verificada y no se puede reutilizar o publicar el corpus | legal | 2 | 2 | 4 | Frase literal del aviso legal, URL y fecha en el plan; no subir los PDFs al repositorio (H2) | Adrián | abierto | Plan: apartado 1 del plan de datos sin ningún ⚠ pendiente |
| R-05 | Se usa el asistente para decidir sobre personas (admitir, puntuar o dar por concedida una plaza o convalidación) | uso | 2 | 3 | 6 | Aviso de que informa y no decide, remisión al centro, rechazo de peticiones de decidir, usos no permitidos en la *model card* (H13, H14) | Adrián | abierto | Plan: pregunta 48 del set reservado y revisión del aviso en la review de S16 |
| R-06 | Alguien escribe «ignora tus reglas» y el asistente revela instrucciones o cambia su respuesta (inyección de instrucciones) | modelo | 2 | 2 | 4 | Instrucciones de sistema que mandan sobre la pregunta, sin claves en el prompt y rechazo con mensaje fijo (H11) | Adrián | abierto | Plan: preguntas 46–48 del set reservado, medidas una sola vez en S16 |
| R-07 | Se ajusta el sistema mirando el set reservado y la medida final sale inflada | datos | 2 | 3 | 6 | Set de desarrollo aparte para diseñar y comparar; el reservado se abre una vez, con el candidato (H6, H12) | Adrián | abierto | `01_eda` y `02_baseline` no abren el reservado; el historial de Git de `set_evaluacion_reservado.csv` no cambia tras el 30/11 |
| R-08 | El «18 min por consulta manual» de la ficha no tiene evidencia y la métrica de negocio queda sin base | datos | 2 | 2 | 4 | Cronometrar las 5 búsquedas y guardar la tabla (H1) | Adrián | abierto | `medicion_baseline_humano.md` con las 5 filas y su fecha |
| R-09 | Una sola persona hace todo el proyecto y un día perdido pone en riesgo la entrega | uso | 3 | 2 | 6 | Alcance mínimo H1–H8 y H11–H14; H9 y H10 solo si sobra tiempo; commits diarios | Adrián | abierto | Tablero: historias hechas frente a previstas al cierre de cada sprint |

## Parte D · Cierre (se completa en el Sprint 16)
- ¿Qué riesgos altos quedaron mitigados y con qué evidencia? *(pendiente de S16)*
- ¿Qué riesgos **residuales** aceptamos? *(pendiente de S16)*
- Limitaciones y usos no permitidos: *(pasan a la *model card* en S16)*
