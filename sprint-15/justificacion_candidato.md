# Justificación del modelo candidato (S15, versión de referencia)

**Problema:** dada una pregunta, recuperar el fragmento de normativa (DAM, DAW, ASIR) que la responde. **Métrica única: Hit@3** (la de la ficha): ¿está la fuente correcta entre los 3 primeros fragmentos? Datos: `data/corpus.csv` (425 fragmentos, huella `dc5db412`). Cifras de `registro.csv` y `metadatos.json`, generados por `03_modelos.ipynb`.

## Qué se comparó (desarrollo: 13 preguntas, desviación = bootstrap de 200 remuestreos)

| Cambia | Modelo | Hit@3 | ± |
|---|---|---|---|
| referencia | Azar (3 fragmentos al azar) | 0,077 | 0,076 |
| algoritmo | **TF-IDF palabras (baseline)** | **0,692** | 0,144 |
| algoritmo | TF-IDF 1–2 palabras | 0,615 | 0,150 |
| algoritmo | TF-IDF sublineal sin tildes | 0,615 | 0,146 |
| algoritmo | TF-IDF caracteres 3–5 | 0,615 | 0,146 |
| algoritmo | BM25 (k1 1,5; b 0,75) | 0,615 | 0,146 |
| parámetros | BM25 k1 = 1,2 / 2,0 | 0,615 / 0,615 | 0,146 |
| parámetros | BM25 b = 0,5 / 1,0 | **0,692** / 0,615 | 0,144 / 0,146 |
| fragmento | TF-IDF palabras con 500 / 1000 / 3000 caracteres | 0,538 / 0,615 / 0,615 | ≈ 0,14 |
| neuronal | Embeddings multilingües | **no ejecutado** (sin acceso a los pesos) | |

## Qué se eligió y por qué
Regla escrita antes de comparar: gana el de mayor Hit@3, y entre los empatados (diferencia menor que la desviación) el más simple. **11 de los 12 modelos empatan con el mejor** (0,692); gana **TF-IDF de palabras**, que es el baseline. Ningún cambio de algoritmo, de parámetros ni de tamaño de fragmento mejoró al baseline por más que el ruido: con 13 preguntas, una pregunta más o menos son 7,7 puntos.

## Resultado en el set reservado (una sola vez)
Hit@3 = **0,400 (4/10)** en las directas con respuesta en el corpus (± 0,166 bootstrap). Parciales: 1/5. No se miden las 12 directas cuya respuesta no está en el corpus. **No se cumple el umbral de la ficha (0,80).** El test no se usó para volver a elegir. Con 10 preguntas, cada una vale 10 puntos.

## Lectura (observaciones posteriores, no se usaron para elegir)
Los 6 fallos del titular mezclan documentos o caen en apartados genéricos: «salidas profesionales de ASIR» devuelve los tres «Artículo 1. Objeto»; «módulo de Bases de datos de DAM» devuelve módulos de ASIR; «competencias del administrador de sistemas» devuelve el Anexo IV. Los tres Reales Decretos tienen casi el mismo texto, y un recuperador léxico no distingue DAM de DAW de ASIR. Es la mejora natural para S16 (filtrar o ponderar por el ciclo que nombra la pregunta; reordenar), pero cualquier cambio deja el reservado «visto»: hacen falta preguntas nuevas.

## Límites
- 13 preguntas de desarrollo y 10 de test titular: las diferencias pequeñas son ruido.
- El corpus **no tiene los currículos canarios del BOC**, así que las preguntas que dependen de ellos no se pueden acertar con este corpus.
- No hay generación de texto ni medida de fidelidad o alucinaciones: eso es de S16.
