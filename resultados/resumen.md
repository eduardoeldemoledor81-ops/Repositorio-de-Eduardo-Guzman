# Resultados del análisis de opiniones

## 1. Exploración inicial

- Se analizaron 60 comentarios.
- Las columnas requeridas tienen 0 celdas vacías.
- Cada comentario contiene 12.20 palabras en promedio.

| Área                    |   Positiva |   Negativa |   Neutra |   Total |
|:------------------------|-----------:|-----------:|---------:|--------:|
| Atención Administrativa |          4 |          4 |        3 |      11 |
| Biblioteca              |          3 |          0 |        1 |       4 |
| Docencia                |          9 |          5 |        5 |      19 |
| Infraestructura         |          4 |          9 |        0 |      13 |
| Plataforma Virtual      |          3 |          5 |        5 |      13 |
| TOTAL                   |         23 |         23 |       14 |      60 |

## 2. Limpieza y lematización

|   ID | Original                                                                                 | Limpio y lematizado                                                 |
|-----:|:-----------------------------------------------------------------------------------------|:--------------------------------------------------------------------|
|    1 | El profesor de Inteligencia Artificial explica con mucha claridad y ejemplos prácticos.  | profesor inteligencia artificial explicar claridad ejemplo práctico |
|    2 | La plataforma SAIA se cae cada vez que hay entrega de exámenes finales, es frustrante.   | plataforma saia caer entrega examen frustrante                      |
|    3 | Los aires acondicionados del bloque B no funcionan desde hace dos semanas.               | aire acondicionado bloque b funcionar semana                        |
|    4 | El trámite de constancia de estudios fue rápido y el personal muy amable.                | trámite constancia estudio rápido personal amable                   |
|    5 | Las clases son puntuales y se cumple el cronograma establecido en el plan de evaluación. | clase puntual cumplir cronograma establecido plan evaluación        |

## 3. Palabras clave y frecuencia

| Término                  |   TF-IDF medio |
|:-------------------------|---------------:|
| aula                     |         0.0433 |
| faltar                   |         0.0319 |
| clase                    |         0.0278 |
| laboratorio              |         0.0274 |
| práctica                 |         0.0257 |
| piso                     |         0.0245 |
| cafetería                |         0.0231 |
| problema                 |         0.0229 |
| pdf                      |         0.0220 |
| tiempo                   |         0.0216 |
| estudio                  |         0.0195 |
| laboratorio programación |         0.0173 |
| programación             |         0.0173 |
| práctica laboratorio     |         0.0173 |
| teoría                   |         0.0173 |

![Barras de TF-IDF medio en comentarios negativos](tfidf_negativos.png)

![Barras de frecuencia por área](frecuencia_por_area.png)

## 4. Sentimiento por léxico

- El programa coincide con la referencia en 42 de 60 casos (70.00%).
- Hay 18 diferencias con la referencia.
- Las filas son las etiquetas del CSV y las columnas son las etiquetas del programa.

| Referencia   |   Positiva |   Negativa |   Neutra |
|:-------------|-----------:|-----------:|---------:|
| Positiva     |         20 |          1 |        2 |
| Negativa     |          0 |         15 |        8 |
| Neutra       |          5 |          2 |        7 |

[Ver predicciones y evidencia por comentario](sentimiento_por_comentario.csv) ·
[Ver la explicación de tres errores](../analisis_errores.md)
