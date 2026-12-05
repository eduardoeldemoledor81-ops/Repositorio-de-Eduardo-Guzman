# Análisis de opiniones universitarias

Evaluación 4 de Electiva IV Inteligencia Artificial. El programa explora los comentarios de las encuestas universitarias, identifica términos relevantes y compara un clasificador de sentimiento por léxico con las etiquetas de referencia.

## Cómo ejecutarlo

Usa Python 3.12 y abre una terminal en la carpeta que contiene `analisis.py` y `dataset_opiniones.csv`. La instalación descarga las dependencias y el modelo de español de spaCy.

**GitHub Codespaces, Linux o macOS**

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python analisis.py
```

**Windows con PowerShell**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe analisis.py
```

El CSV se lee por ruta relativa desde esa carpeta. El programa imprime el resumen en la terminal y regenera los archivos en `resultados/`. Al subir el proyecto a GitHub, el flujo de la pestaña **Actions** instala las dependencias, ejecuta el programa y guarda los resultados como artefacto. También se puede ejecutar manualmente desde esa pestaña. [Documentación de GitHub Actions](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)

## Método

1. **Exploración.** Se comprueban las cuatro columnas obligatorias, las celdas vacías y los identificadores. La tabla cruza las cinco áreas con las tres polaridades de referencia. El promedio cuenta las palabras del texto original antes de filtrar las stopwords, con los signos y dígitos como separadores y excluyendo los enlaces.
2. **Limpieza.** Se normaliza el texto, se pasa a minúsculas y se eliminan enlaces, signos y dígitos. spaCy usa el contexto de la oración para asignar los lemas. Al construir el texto limpio se filtran las stopwords en español, tanto en la forma original como en el lema. Se muestran las primeras cinco filas del CSV. [Modelo de español de spaCy](https://spacy.io/models/es)
3. **Palabras clave.** El TF-IDF de unigramas y bigramas se calcula sobre todos los comentarios limpios. Para ordenar los 15 términos principales se promedia su peso en los comentarios etiquetados como negativos en el CSV. La segunda gráfica compara los cinco lemas de mayor frecuencia absoluta en cada área. Cada panel indica el número de comentarios del área. [TfidfVectorizer de scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html)
4. **Sentimiento.** El programa aplica el léxico de `sentimiento.py` al texto original. Cada coincidencia aporta +1 o −1 y una negación invierte el signo dentro de las tres palabras siguientes, hasta un signo de puntuación o un conector de contraste. Un total de cero se clasifica como Neutra. Las etiquetas de referencia se usan para evaluar las predicciones. El CSV de salida muestra la evidencia léxica y la matriz de confusión se incluye en el resumen.

El léxico se elaboró manualmente y se revisó con estos comentarios. La tasa de coincidencia describe el desempeño en el CSV de la actividad.

## Resultados de la ejecución

- [Resumen con conteos, cinco ejemplos, tabla TF-IDF, gráficas y matriz de confusión](resultados/resumen.md)
- [Predicción y evidencia léxica de los 60 comentarios](resultados/sentimiento_por_comentario.csv)
- [Explicación de tres errores de clasificación](analisis_errores.md)

