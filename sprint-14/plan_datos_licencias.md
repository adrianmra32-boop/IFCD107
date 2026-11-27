# Plan de datos y licencias

Proyecto: **Brief 3 · Asistente de FP (LLM/RAG)** · Responsable de datos: **[adrian Rodriguez]** · Última actualización: **26/11/2026**

# Plan de Datos y Verificación de Licencias

Este documento detalla el origen, características, licencias y el linaje de tratamiento de los datos utilizados en el proyecto RAG de consultoría de Formación Profesional en Canarias (enfocado en DAM, DAW y ASIR).

## 1. Fuentes de Datos

### D1 · Catálogo TodoFP (Ministerio de Educación y Formación Profesional - MEFPD)
* **Enlace oficial:** `https://www.todofp.es`
* **Tipo de recurso:** Fichas oficiales de títulos, módulos y requisitos de acceso de ámbito estatal.
* **Licencia y marco legal:** Reutilización de información del sector público amparada por la **Ley 37/2007**, sobre reutilización de la información del sector público, permitiendo su uso comercial y no comercial siempre que no se altere el sentido de la información y se cite la fuente.
* **Tamaño aproximado:** ~2–5 MB por ficha en formato PDF.

### D2 · Currículos de Formación Profesional de Canarias
* **Enlace oficial:** `https://www.gobiernodecanarias.org/educacion/web/formacion_profesional/`
* **Tipo de recurso:** Decretos y ordenes autonómicas que regulan los currículos de los ciclos formativos en la Comunidad Autónoma de Canarias.
* **Licencia y marco legal:** Aviso legal de la Consejería de Educación del Gobierno de Canarias. Se permite la reproducción y reutilización de los contenidos públicos siempre que se cite expresamente la autoría oficial y la fuente, verificando su compatibilidad abierta (equivalente a CC BY 4.0).
* **Tamaño aproximado:** ~1–4 MB por decreto en formato PDF.

---

## 2. Linaje, Limpieza y Gestión de Duplicados

Para garantizar que la base vectorial y el proceso de recuperación funcionen con alta precisión, se aplica el siguiente pipeline de tratamiento sobre los documentos descargados (restringido al ámbito de DAM, DAW y ASIR):

1. **Filtrado inicial:** Descarga selectiva únicamente de los documentos correspondientes a los ciclos de Grado Superior de Informática y Comunicaciones (DAM, DAW y ASIR), descartando normativas obsoletas o derogadas.
2. **Deduplicación por Hash (SHA-256):** Cada fragmento o documento extraído pasa por una función de hash criptográfico (`id_documento`). Si se detectan bloques de texto repetidos entre las fichas estatales (D1) y autonómicas (D2), el sistema descarta automáticamente los duplicados para evitar redundancias en el índice vectorial.
3. **Estructuración de Variables Clave:** Los datos se fragmentan (*chunking*) preservando metadatos estructurados:
   * `id_documento`: Identificador único basado en hash del contenido.
   * `titulo_seccion`: Título del módulo, real decreto o artículo normativo.
   * `contenido_texto`: Texto limpio normalizado.
   * `url_fuente`: Enlace directo al boletín u hoja oficial de origen.

---

## 3. Aislamiento del Set de Evaluación

* Se ha generado un **set ciego de 45 preguntas** (`set_evaluacion_reservado.csv`) que incluye consultas reales sobre convalidaciones, módulos, horas y requisitos de acceso de DAM, DAW y ASIR.
* Este conjunto de datos **no se emplea** durante la fase de desarrollo, afinamiento de *prompts* ni pruebas de *chunking*, garantizando una evaluación completamente objetiva del modelo baseline frente al sistema RAG final.
## 4. Linaje del dato (de dónde viene y qué le hemos hecho)

```text
Fuente original (PDFs oficiales TodoFP / Consejería) -> descarga (26/11/2026) -> extracción de texto y limpieza (script) -> división en fragmentos/chunks (script) -> indexación / evaluación

## 4. Linaje del dato (de dónde viene y qué le hemos hecho)
```
Fuente original → descarga (fecha, versión) → limpieza (script) → variables derivadas (script) → partición train / val / test → modelo
```
- Script de descarga / preparación: `sprint-14/descargar_datos.py` *(o el enlace de descarga del README)*.
- **Huella (hash) del conjunto final:** ______ *(ver notebook S15_01)*.
- ¿Se puede recrear todo desde el README? sí / no.

## 5. Partición de datos
- Estrategia: aleatoria estratificada · por fechas (series) · por grupos (p. ej. por usuario / imagen del mismo objeto).
- Tamaños: entrenamiento ___ · validación ___ · test ___ (**el test no se toca hasta que haya un modelo candidato**, y entonces se mira una sola vez).
- Justificación de por qué evita fugas: ______

## 6. Privacidad y RGPD
- ¿Hay datos personales? sí / no. Si sí: base legal, minimización, anonimización / seudonimización, quién accede: ______
- ¿Hay datos de menores, salud, biometría u otras categorías especiales? sí / no (si sí, **consultad al docente antes de seguir**).
- Datos que **no** subiremos al repositorio: ______ (ponerlos en `.gitignore`).

## 7. Atribución y cita (pegar tal cual en la memoria)
> Fuente, autor / organismo, título, año, versión, enlace, licencia.
