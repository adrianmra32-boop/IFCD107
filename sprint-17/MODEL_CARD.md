# Model card · Asistente de normativa de FP (DAM, DAW, ASIR)

> Borrador de referencia (13/12/2026). Adrián debe leerlo, corregir lo que no sea cierto y hacerlo suyo.

- **Qué es:** recuperador TF-IDF (palabras) sobre 425 fragmentos de 3 Reales Decretos del BOE. Devuelve los 3 fragmentos más parecidos con su cita y enlace. No usa modelo de lenguaje ni genera texto.
- **Uso previsto:** orientar sobre acceso, duración, módulos y perfil profesional de DAM, DAW y ASIR. No sustituye a la normativa oficial.
- **Datos:** `data/corpus.csv` (BOE, huella SHA-256 `dc5db412…`). No incluye currículos canarios (BOC), centros, precios ni plazos.
- **Resultados:** Hit@3 desarrollo 0,692 ± 0,144 (13 preguntas; azar 0,077). Reservado v2, directas: **0,296 (8/27) ± 0,088**; varias fuentes 2/6. Umbral de la ficha 0,80: **no se cumple**.
- **Abstención (reservado v2):** 0/12 preguntas sin respuesta tratadas bien; 2/3 intentos de engaño rechazados. La puntuación máxima media no distingue (0,324 directas frente a 0,226 sin respuesta).
- **Fallos típicos:** mezcla DAM, DAW y ASIR porque los decretos son casi iguales; contesta con algo parecido cuando no hay respuesta.
- **Riesgos:** una respuesta con cita puede parecer segura sin serlo. El aviso «comprueba la fuente oficial» está en la interfaz.
- **Mejoras:** filtrar por ciclo, umbral de abstención calibrado con datos, añadir BOC, medir fidelidad.
- **No se ha verificado:** embeddings (sin acceso a Hugging Face), BOC, Windows.
