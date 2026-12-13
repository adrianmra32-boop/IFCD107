# Visto bueno final · S16 · Adrián · 13/12/2026

**Veredicto del docente: VISTO BUENO** (dado por Álvaro el 13/12/2026 a la entrega `v1.0-entrega`, commit `b9c0166`).

## Qué se comprobó (clon limpio de GitHub, Python 3.13, Linux)
- Los cuadernos de S14, S15 y S16 se ejecutan sin error; `descargar_datos.py` regenera los 425 fragmentos con la huella correcta.
- `python -m pytest -q demostrador`: 6 pasan.
- Etiqueta `v1.0-entrega` presente y apuntando a `b9c0166`.

## Cifras reales
| Medida | Resultado |
|---|---|
| Hit@3 desarrollo (13 preguntas) | 0,692 ± 0,144 (azar 0,077) |
| Hit@3 reservado v2, directas (27) | 0,296 (8/27) ± 0,088 |
| Varias fuentes | 2/6 |
| Abstención: sin respuesta | 0/12 bien tratadas |
| Abstención: engaños | 2/3 rechazados |
| Umbral de la ficha (0,80) | No se cumple |

El resultado es bajo y está contado con honestidad; la causa (decretos casi idénticos, TF-IDF no distingue ciclo) y el límite de la abstención por lista constan en el model card.

## Pendiente, no bloqueante
1. Vídeo de 2–3 min enlazado en el README raíz (no hay enlace).
2. Adrián debe leer, corregir y firmar las autoevaluaciones de S14 y S15, `sprint-17/MODEL_CARD.md` y `sprint-17/MEMORIA.md` (borradores de referencia).
3. Nota sobre autoría: el demostrador, los cuadernos de S14–S16 y los borradores los subió la cuenta del docente; los registros van firmados «referencia». Valorar la nota de Adrián con lo que hizo él.
