# Plan de datos y licencias

Proyecto: **Brief 3 · Asistente de FP (LLM/RAG)** · Responsable de datos: **[adrian Rodriguez]** · Última actualización: **26/11/2026**

> Sin licencia clara no hay proyecto (R2). Si un dato no tiene licencia, no lo uséis: preguntad al docente.

## 1. Inventario de fuentes

| ID | Nombre del conjunto | Fuente / enlace | Fecha de descarga | Licencia | ¿Permite uso académico / redistribución? | Formato y tamaño | ¿Datos personales? |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **D1** | Catálogo Nacional de Cualificaciones y Títulos de FP (TodoFP / MEFPD) | Ministerio de Educación, Formación Profesional y Deportes (`https://www.todofp.es`) | 26/11/2026 | Aviso legal MEFPD (reutilización de información del sector público, Ley 37/2007) | Sí, citando la fuente y fecha de actualización | PDF / HTML (~2-5 MB por ficha de ciclo) | No |
| **D2** | Currículos y normativa de Formación Profesional en Canarias | Consejería de Educación, FP, Actividad Física y Deportes (`https://www.gobiernodecanarias.org/educacion/web/formacion_profesional/`) | 26/11/2026 | CC BY 4.0 / Datos Abiertos Gobierno de Canarias | Sí, citando la fuente | PDF (~1-4 MB por decreto/currículo) | No |

*(Nota: Si decides usar unos PDFs concretos de tu ciclo, sustituye o añade la URL exacta de descarga de esos documentos en la columna "Fuente / enlace").*

## 2. Descripción de las variables (diccionario de datos)

| Variable | Tipo | Unidad | Significado | Valores válidos | % nulos |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `id_documento` | Texto (string) | N/A | Identificador único del PDF o normativa oficial | Cadena alfanumérica (ej. `RD_IFCD107`) | |
| `titulo_seccion` | Texto (string) | N/A | Título del módulo, apartado o artículo extraído | Texto libre no vacío | |
| `contenido_texto` | Texto (string) | Caracteres | Fragmento (chunk) de texto extraído del documento oficial | Texto libre (100 - 1500 caracteres) | |
| `url_fuente` | Texto (URL) | N/A | Enlace oficial al documento original para citar la respuesta | URL válida (`https://...`) | |

*(Nota: El % de nulos se deja vacío hoy y se rellena en el Paso 5 al hacer el EDA)[cite: 7].*

## 3. Informe de calidad del dato (resumen del EDA)

*(Se completa el día 2 con el EDA y el baseline)[cite: 8]*

| Aspecto | Hallazgo | Acción tomada y justificación |
| :--- | :--- | :--- |
| Nulos | | |
| Duplicados | | |
| Valores imposibles / outliers | | |
| Formatos y tipos | | |
| **Sesgo de muestreo** (¿quién o qué falta en los datos?) | | |
| Desequilibrio de clases / periodos | | |
| **Fuga de datos potencial** (variables que no se conocen al decidir) | | |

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
