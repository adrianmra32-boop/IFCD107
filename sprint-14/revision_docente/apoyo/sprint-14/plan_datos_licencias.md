# Plan de datos y licencias

Proyecto: **Brief 3 · Asistente de FP (RAG) · Consultoría IA FP (individual)** · Responsable de datos: **Adrián Rodríguez** · Última actualización: **[dd/mm/2026]**

> Los apartados marcados con ⚠ solo los puedes rellenar tú, comprobando la página oficial: copia la frase literal de la licencia, la URL exacta y la fecha en que la miraste. Mientras queden ⚠, la licencia **no está verificada**.

## 1. Fuentes de datos

| Fuente | Qué es | Enlace exacto | Licencia o aviso legal (frase literal) | Consultado el | Tamaño |
|---|---|---|---|---|---|
| **D1 · Normativa estatal** (TodoFP / BOE) | Fichas y Reales Decretos de DAM, DAW y ASIR: acceso, módulos, horas, resultados de aprendizaje | ⚠ URL de cada PDF (la misma que en `descargar_datos.py`) | ⚠ Aviso legal de la web de origen: «…» | ⚠ | ⚠ N PDFs · N páginas |
| **D2 · Currículo de Canarias** (Consejería de Educación / BOC) | Decretos u órdenes del currículo canario de los tres ciclos | ⚠ URL de cada PDF | ⚠ Aviso legal: «…» | ⚠ | ⚠ N PDFs · N páginas |
| **D3 · Centros que imparten informática en Canarias** (`datos_fp_informatica_canarias.csv`) | 21 filas: centro, municipio, isla, ciclo, nivel, modalidad | ⚠ El CSV pone la misma `url_fuente` en todas las filas (la portada de FP). Hace falta la página exacta de donde sale cada dato | ⚠ Datos abiertos de Canarias: licencia del conjunto de datos «…» | ⚠ | 21 filas |

Notas:
- D1 y D2: la ficha cita la Ley 37/2007 (reutilización de la información del sector público). Esa ley es el marco, no la licencia de cada web: lo que hay que citar es el **aviso legal concreto** de cada sitio. La frase «equivalente a CC BY 4.0» no vale mientras no aparezca escrita en la fuente.
- **Pista de otro equipo (a verificar tú, no la des por buena):** el plan de Error404 cita para sus datos de centros el catálogo «Centros educativos de Canarias» de datos.canarias.es (`https://datos.canarias.es/catalogos/general/dataset/centros-educativos-de-canarias`) y dice que su aviso legal (apartado 3) es CC BY 4.0 salvo excepción. Para TodoFP anotan que su aviso legal condiciona la reproducción textual a mantener la integridad y citar la fuente, y para los textos normativos (BOE/BOC) citan el artículo 13 del Texto Refundido de la Ley de Propiedad Intelectual (las disposiciones legales no tienen derechos de autor). Lee tú esas páginas y copia la frase que veas.
- D3: si el listado de centros que necesitas sale de ese catálogo oficial, descárgalo de allí en lugar de mantener el CSV a mano, y cita la URL del recurso concreto.
- D3: al contrastar el CSV con datos.canarias.es, 17 de las 21 filas coinciden y 4 no se han podido comprobar: **IES San Bartolomé (SMR), CPFP Akacenter (DAM), CIFP Gran Sur (DAM) e IES Villa de Mazo (DAM)**. Antes de usarlas en el asistente: ⚠ confirmar cada una o quitarla. Si D3 no entra en el corpus, dilo aquí y quita el fichero del repo.
- No se usan datos personales en ninguna de las tres fuentes (ver apartado 6).

## 2. Qué se hace con los datos (limpieza)
1. Se descargan solo los PDFs de DAM, DAW y ASIR (estatal y Canarias); se descartan versiones derogadas. ⚠ Anota aquí cuáles descartaste y por qué.
2. Se extrae el texto con `pdfplumber`; se quitan cabeceras, números de página y guiones de fin de línea.
3. Se parte en fragmentos por apartado («Artículo N», «Módulo Profesional: …», disposiciones y anexos); los apartados largos se dividen cada ~1.500 caracteres.
4. Se eliminan los fragmentos con texto idéntico (hash SHA-256 del texto normalizado). El `id_documento` es ese hash recortado a 12 caracteres.
5. Resultado: `data/corpus.csv` con `id_documento`, `titulo_seccion` (empieza por la sigla del PDF: `RD_DAM · Artículo 5…`), `contenido_texto` y `url_fuente`.

## 3. Aislamiento del set de evaluación
- **`set_evaluacion_reservado.csv`:** 48 preguntas (45 originales + 3 intentos de engaño), con respuesta esperada, fuente y tipo. Es el set ciego: no se abre para diseñar prompts, ajustar el tamaño de fragmento ni elegir modelo. Se mide **una sola vez**, en el Sprint 16, con el candidato final.
- **`set_desarrollo.csv`:** 10–12 preguntas que escribes **después** de leer el corpus, con las mismas columnas. Es la única que se usa para diseñar y comparar configuraciones en los Sprints 14 y 15.
- Ninguna pregunta del set de desarrollo repite una del reservado (se comprueba a ojo antes de congelar).

## 4. Linaje del dato (de dónde viene y qué le hemos hecho)

```text
PDFs oficiales (D1 y D2) + CSV Centros Canarias (D3) -> descarga (30/11/2026) -> texto limpio (pypdf/pdfplumber) y depuración de centros -> fragmentos por apartado -> sin duplicados (SHA-256) -> data/corpus.csv
```
Script de descarga y preparación: sprint-14/descargar_datos.py (ejecutado con descarga de PDFs oficiales y carga de datos_fp_informatica_canarias.csv depurado a 17 filas contrastadas).

Huella (SHA-256) de datos_fp_informatica_canarias.csv (17 filas verificadas): 2a9c0e0eb19bd0dad305f663af21be626f5e21e1c9e4537bdf3667414d1d6870 (nota: la huella de data/corpus.csv completo se imprime al ejecutar la celda final de 01_eda.ipynb).

¿Se puede recrear todo desde el README? Sí (verificado siguiendo las instrucciones de instalación de requirements.txt y ejecución secuencial del pipeline en entorno limpio).
## 5. Partición de datos
- **Corpus:** no se parte; es el índice donde se busca.
- **Preguntas:** desarrollo (⚠ N) · reservado (48). El reservado no se toca hasta que haya un candidato, y entonces se mira una sola vez.
- **Por qué evita fugas:** el índice se construye solo con los PDFs, nunca con las preguntas ni con las respuestas esperadas; las preguntas de desarrollo se escriben mirando el corpus, y las reservadas no se miran para elegir configuración. En el Sprint 15 las 3 configuraciones se comparan **solo en desarrollo**.
- Tamaños del corpus: ⚠ N fragmentos (ver `01_eda.ipynb`).

## 6. Privacidad y RGPD
- ¿Hay datos personales? **No:** normativa pública y un listado de centros. `01_eda.ipynb` busca correos, DNI y teléfonos en el corpus para confirmarlo (⚠ anota el resultado).
- ¿Datos de menores, salud, biometría u otras categorías especiales? **No.**
- El demostrador **no guarda** las preguntas de quien lo use. ⚠ Confírmalo cuando exista el demostrador (S16).
- Datos que **no** subiremos al repositorio: los PDFs descargados (`data/pdf/`), las claves de API y el fichero `.env`. Van en `.gitignore`.

## 7. Atribución y cita (pegar tal cual en la memoria)
> Ministerio de Educación, Formación Profesional y Deportes (⚠ nombre exacto en la fecha de consulta). *⚠ Título de cada Real Decreto o ficha*. ⚠ año de publicación. ⚠ URL. Licencia o aviso legal: ⚠ frase literal. Consultado el ⚠ dd/mm/2026.
>
> Gobierno de Canarias, Consejería de Educación. *⚠ Título del decreto u orden del currículo*. Boletín Oficial de Canarias, ⚠ número y fecha. ⚠ URL. Licencia o aviso legal: ⚠ frase literal. Consultado el ⚠ dd/mm/2026.
