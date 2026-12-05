"""Clasificación de sentimiento en español mediante un léxico editable."""

from spacy.tokens import Doc


POSITIVAS = {
    "accesible", "acompañamiento", "acertado", "aclarar", "actualizado",
    "adecuado", "agradable", "agradecer", "ágil", "amable", "apoyar",
    "aprovechar", "atento", "ayuda", "ayudar", "bien", "buen", "buena",
    "bueno", "calidad", "claridad", "claro", "cómoda", "cómodo", "completo",
    "comprensible", "confiable", "contento", "correcto", "destacar",
    "didáctico", "dinámico", "educado", "efectivo", "eficaz", "eficiente",
    "encantar", "enriquecer", "entender", "estable", "excelente", "éxito",
    "fácil", "facilidad", "facilitar", "felicitar", "fluido", "funcionar",
    "genial", "grato", "gustar", "ideal", "impecable", "interesante",
    "intuitivo", "limpio", "lógico",
    "maravilloso", "mejorar", "moderno", "ordenado", "organizado", "positivo",
    "paciencia", "participativo", "práctico", "profesional", "puntual", "rápido",
    "recomendar", "resolver", "respetuoso", "satisfactorio", "satisfecho",
    "seguro", "sencillo", "servicial", "suficiente", "útil", "valioso",
}

NEGATIVAS = {
    "aburrido", "anticuado", "arbitrario", "avería", "bloquear", "caer",
    "caótico", "caro", "colapsar", "complicado", "confundir", "confuso",
    "deficiente", "degradado", "demora", "demorar", "desagradable", "desastre",
    "desactualizado", "desordenado", "deteriorada", "deteriorado", "deterioro",
    "difícil", "dificultar", "disgusto",
    "error", "excesivo", "fallar", "falla", "faltar", "falta", "fatiga",
    "frustración", "frustrante", "grave", "imposible", "inaccesible",
    "inadecuado", "incómoda", "incómodo", "incompleto", "inconveniente",
    "incorrecto", "inestable", "injusto", "inseguro", "insatisfecho",
    "insuficiente", "inútil", "interrumpir", "lentitud", "lento", "limitado",
    "mal", "malo", "mediocre", "molesto",
    "negativo", "obsoleto", "peor", "perder", "pésimo", "pobre", "problema",
    "queja", "reclamo", "retrasar", "retraso", "roto", "saturado", "sucio",
    "tardanza", "tardar", "tarde", "terrible", "urgente",
}

LEXICO = {palabra: 1 for palabra in POSITIVAS}
LEXICO.update({palabra: -1 for palabra in NEGATIVAS})

NEGACIONES = {"no", "nunca", "jamás", "tampoco", "sin", "ni", "nadie", "ningún", "ninguno", "ninguna"}
CONTRASTES = {"aunque", "pero", "sino"}
ALCANCE_NEGACION = 3


def clasificar_sentimiento(documento: Doc) -> tuple[str, int, str]:
    """Devuelve la etiqueta, la suma de votos y los términos que votaron."""
    puntaje = 0
    restantes = 0
    evidencia = []

    for token in documento:
        palabra = token.lower_
        if token.is_punct or palabra in CONTRASTES:
            restantes = 0
            continue
        if palabra in NEGACIONES:
            restantes = ALCANCE_NEGACION
            continue
        if not palabra.isalpha() or token.like_url:
            continue

        lema = token.lemma_.lower()
        valor = LEXICO.get(lema, LEXICO.get(palabra, 0))
        if valor:
            if restantes:
                valor = -valor
            puntaje += valor
            nota = ", negado" if restantes else ""
            evidencia.append(f"{token.text} ({valor:+d}{nota})")
        restantes = max(0, restantes - 1)

    if puntaje > 0:
        polaridad = "Positiva"
    elif puntaje < 0:
        polaridad = "Negativa"
    else:
        polaridad = "Neutra"
    return polaridad, puntaje, "; ".join(evidencia)
