# Tres errores del análisis de sentimiento

Los identificadores, puntajes y términos coinciden con la [salida del programa](resultados/sentimiento_por_comentario.csv).

## ID 34 · La negación se extiende demasiado

> Me atendieron sin demoras para resolver el problema con mi carga académica.

La referencia es **Positiva** y el programa dio **Negativa** (−1). La regla invirtió correctamente el voto de «demoras» a +1, pero también invirtió el de «resolver» a −1 porque cae dentro de la misma ventana de tres palabras. «Problema» aportó otro −1. «Sin» se refiere a «demoras» y «para resolver el problema» expresa el propósito de la atención. Limitar el alcance de «sin» a su complemento evitaría invertir «resolver».

## ID 50 · La queja se expresa como un impedimento

> No pude presentar el cuestionario porque la página se quedó cargando infinitamente.

La referencia es **Negativa** y el programa dio **Neutra** (0). El léxico no encontró términos que aportaran votos. La negación «no» se aplica a «pude presentar» y señala que el estudiante tuvo un impedimento. Una regla que detecte «no poder» seguido de un infinitivo permitiría reconocer este tipo de queja.

## ID 55 · Una sugerencia se interpreta como elogio

> Sería útil integrar recordatorios automáticos de entregas en la aplicación móvil.

La referencia es **Neutra** y el programa dio **Positiva** (+1) por «útil». El condicional «sería» indica que se está proponiendo una función. Detectar la construcción «sería útil» seguida de un infinitivo permitiría reconocerla como una sugerencia.
