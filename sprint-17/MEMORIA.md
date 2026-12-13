# Memoria de cierre · Adrián · Asistente de normativa de FP

> Borrador de referencia (13/12/2026), para que Adrián lo revise y lo haga suyo.

**Problema:** responder dudas sobre DAM, DAW y ASIR citando la normativa. **Qué se hizo:** corpus de 425 fragmentos del BOE (S14), comparativa de 12 recuperadores con Hit@3 y regla de elección escrita antes (S15), evaluación en reservado v2 y demostrador (S16).

**Resultado honesto:** Hit@3 en test 0,296 frente a 0,692 en desarrollo y 0,80 pedido. El reservado se midió una vez y no se volvió a elegir con él. Con 27 preguntas cada una pesa 3,7 puntos, pero la caída es demasiado grande para ser ruido.

**Por qué falla:** los tres decretos son casi iguales y TF-IDF busca palabras, no distingue el ciclo. Además 12 de 27 preguntas directas no tienen respuesta en el corpus.

**Abstención:** la lista de temas fuera del corpus nació de una prueba real («¿Dónde estudiar DAM en Tenerife?»), pero no generaliza: 0/12 preguntas sin respuesta bien tratadas.

**Qué haría después:** filtro por ciclo, umbral de abstención calibrado, BOC, medir fidelidad.

**Pendiente de Adrián:** grabar el vídeo (2–3 min), enlazarlo en el README, firmar autoevaluaciones y crear la etiqueta `v1.0-entrega`.
