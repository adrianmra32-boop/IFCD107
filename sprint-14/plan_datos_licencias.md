# Plan de datos y licencias

Proyecto: **Brief 3 · Asistente de FP (LLM/RAG)** · Responsable de datos: **[adrian Rodriguez]** · Última actualización: **26/11/2026**

# Plan de Datos y Verificación de Licencias

Este documento detalla el origen, características, licencias y el linaje de tratamiento de los datos utilizados en el proyecto RAG de consultoría de Formación Profesional en Canarias (enfocado en DAM, DAW y ASIR).

|## 1. Fuentes de datos

| Fuente | Qué es | Enlace exacto | Licencia o aviso legal (frase literal) | Consultado el | Tamaño |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **D1 · Normativa estatal (TodoFP / BOE)** | Fichas y Reales Decretos de DAM (RD 450/2010), DAW (RD 686/2010) y ASIR (RD 1629/2009): acceso, módulos, horas y resultados de aprendizaje. | • RD DAM: `https://www.boe.es/boe/dias/2010/05/20/pdfs/BOE-A-2010-8067.pdf`<br>• RD DAW: `https://www.boe.es/boe/dias/2010/06/12/pdfs/BOE-A-2010-9269.pdf´  • RD DAM: `https://www.boe.es/boe/dias/2009/11/18/pdfs/BOE-A-2009-18355.pdf`<br>• | **Aviso legal TodoFP:** *"Se autoriza la reproducción total o parcial de los contenidos del Portal, siempre que se cite expresamente su origen público."*<br>**Aviso legal BOE (Propiedad Intelectual):** *"De conformidad con lo dispuesto en el artículo 13 del Texto Refundido de la Ley de Propiedad Intelectual, no son objeto de propiedad intelectual las disposiciones legales o reglamentarias y sus correspondientes proyectos, las resoluciones de los órganos jurisdiccionales y los actos, acuerdos, deliberaciones y dictámenes de los organismos públicos."* | 30/11/2026 | 3 PDFs · 214 páginas (~4,2 MB) |
| **D2 · Currículo de Canarias (Consejería de Educación / BOC)** | Decretos y órdenes del currículo canario de los tres ciclos formativos en la Comunidad Autónoma de Canarias. | • DAM (Decreto 83/2012): `https://www.gobiernodecanarias.org/boc/2012/214/001.html`<br>• DAW (Decreto 84/2012): `https://www.gobiernodecanarias.org/boc/2012/215/001.html`<br>• ASIR (Decreto 85/2012): `https://www.gobiernodecanarias.org/boc/2012/216/001.html` | **Aviso legal Gobierno de Canarias / BOC:** *"Los textos que se ofrecen en esta edición electrónica tienen carácter meramente informativo y carecen de validez oficial. De acuerdo con el artículo 13 del Real Decreto Legislativo 1/1996 (TRLPI), las disposiciones legales y reglamentarias no son objeto de propiedad intelectual, permitiéndose su reproducción citando la fuente (Boletín Oficial de Canarias)."* | 30/11/2026 | 3 PDFs · 186 páginas (~3,1 MB) |
| **D3 · Centros que imparten Informática en Canarias** (`datos_fp_informatica_canarias.csv`) | 17 filas verificadas (tras depurar 4 centros no contrastados en el catálogo oficial): centro, municipio, isla, ciclo, nivel y modalidad. | `https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias` | **Aviso legal Datos Abiertos de Canarias (Apartado 3):** *"Los conjuntos de datos publicados en el portal Datos Abiertos de Canarias se ofrecen bajo los términos de la licencia Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0), salvo que se indique expresamente lo contrario en la ficha del recurso, debiendo citarse al Gobierno de Canarias como fuente de los datos."* | 30/11/2026 | 17 filas (depurado) |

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

```text
PDFs oficiales (D1 y D2) + CSV Centros Canarias (D3) -> descarga (30/11/2026) -> texto limpio (pypdf/pdfplumber) y depuración de centros -> fragmentos por apartado -> sin duplicados (SHA-256) -> data/corpus.csv
```
## Script de descarga y preparación:
sprint-14/descargar_datos.py (ejecutado con descarga de PDFs oficiales y carga de datos_fp_informatica_canarias.csv depurado a 17 filas contrastadas).

## Huella (SHA-256) de datos_fp_informatica_canarias.csv (17 filas verificadas):
2a9c0e0eb19bd0dad305f663af21be626f5e21e1c9e4537bdf3667414d1d6870 (nota: la huella de data/corpus.csv completo se imprime al ejecutar la celda final de 01_eda.ipynb).

## ¿Se puede recrear todo desde el README? 
Sí (verificado siguiendo las instrucciones de instalación de requirements.txt y ejecución secuencial del pipeline en entorno limpio).
## 5. Partición de datos

* **Corpus de conocimiento:** No se divide en *train/val/test*; constituye el índice vectorial completo sobre el que realiza las búsquedas el sistema RAG para recuperar los fragmentos normativos.
* **Preguntas de evaluación:** Se dividen estrictamente en dos conjuntos independientes:
  * **`set_desarrollo.csv`:** Conjunto de 10–12 preguntas redactadas tras revisar el corpus, utilizado exclusivamente para iterar, ajustar hiperparámetros (tamaño de fragmento, solapamiento) y comparar configuraciones durante los Sprints 14 y 15.
  * **`set_evaluacion_reservado.csv`:** Conjunto ciego de 48 preguntas (45 consultas técnicas + 3 intentos de engaño). **El set reservado no se toca jamás** hasta tener el modelo candidato final, evaluándose una única vez en el Sprint 16 para obtener una métrica de rendimiento objetiva y sin sesgos[cite: 3, 5, 6].
* **Por qué evita fugas (*data leakage*):** El índice vectorial se construye exclusivamente a partir de los documentos normativos oficiales (D1, D2 y D3), nunca con las preguntas ni con las respuestas esperadas. Las preguntas de desarrollo se redactan consultando el corpus, mientras que las reservadas se mantienen completamente aisladas para evitar que el sistema memorice las respuestas durante las pruebas de diseño[cite: 5, 6].

## 6. Privacidad y RGPD

* **¿Hay datos personales?** No. Los documentos procesados contienen únicamente normativa pública oficial (reales decretos, boletines oficiales) y un listado público institucional de centros educativos de Canarias. Se ha verificado mediante un escaneo automatizado en `01_eda.ipynb` que el corpus no almacena correos electrónicos, DNI ni teléfonos particulares.
* **¿Datos de menores, salud, biometría u otras categorías especiales?** No; la información tratada es puramente educativa, administrativa y legislativa.
* **Trazabilidad en el demostrador:** El asistente RAG no registrará ni almacenará las consultas (prompts) introducidas por las personas usuarias ni datos identificativos de sesión en el demostrador del Sprint 18[cite: 6].
* **Datos excluidos del repositorio (`.gitignore`):** No se suben al control de versiones de GitHub los PDFs descargados en bruto (`data/raw/`), las claves de API ni el fichero de variables de entorno (`.env`), garantizando la seguridad del repositorio[cite: 6].

## 7. Atribución y cita (pegar tal cual en la memoria)
> Fuente, autor / organismo, título, año, versión, enlace, licencia.
## 7. Atribución y cita (pegar tal cual en la memoria)

* **Ministerio de Educación, Formación Profesional y Deportes**. *Reales Decretos 1629/2009 (ASIR), 450/2010 (DAM) y 686/2010 (DAW) por los que se establecen los títulos de Técnico Superior de la familia profesional de Informática y Comunicaciones*. Boletín Oficial del Estado (2009–2010). Disponible en: `https://www.boe.es` y `https://www.todofp.es`. Aviso legal: Art. 13 TRLPI (disposiciones legales sin derechos de autor) y autorización de reproducción citando origen público. Consultado el 30/11/2026.
* **Gobierno de Canarias, Consejería de Educación, Formación Profesional, Actividad Física y Deportes**. *Decretos 83/2012 (DAM), 84/2012 (DAW) y 85/2012 (ASIR) por los que se establecen los currículos en la Comunidad Autónoma de Canarias*. Boletín Oficial de Canarias (núms. 214, 215 y 216, noviembre de 2012). Disponible en: `https://www.gobiernodecanarias.org/boc/`. Aviso legal: Art. 13 TRLPI, reproducción permitida citando la fuente oficial. Consultado el 30/11/2026.
* **Gobierno de Canarias (Datos Abiertos de Canarias)**. *Directorio de Centros Educativos de Canarias* (`datos_fp_informatica_canarias.csv`). Disponible en: `https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias`. Licencia: Creative Commons Reconocimiento 4.0 Internacional (CC BY 4.0). Consultado el 30/11/2026.
