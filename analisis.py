"""Explora y analiza las opiniones universitarias del CSV de la actividad."""

import re
from collections import Counter
from pathlib import Path
from unicodedata import normalize

import pandas as pd
import spacy
from matplotlib.figure import Figure
from sklearn.feature_extraction.text import TfidfVectorizer
from spacy.lang.es.stop_words import STOP_WORDS
from spacy.tokens import Doc

from sentimiento import clasificar_sentimiento


ARCHIVO_CSV = Path("dataset_opiniones.csv")
RESULTADOS = Path("resultados")
COLUMNAS = ["id", "area", "comentario", "polaridad_referencia"]
POLARIDADES = ["Positiva", "Negativa", "Neutra"]
URL = re.compile(r"\b(?:https?://|www\.)\S+", re.IGNORECASE)


def cargar_datos(ruta: Path) -> pd.DataFrame:
    """Lee el CSV y comprueba la integridad de los campos del análisis."""
    datos = pd.read_csv(ruta, dtype=str, encoding="utf-8-sig",
                        keep_default_na=False, skip_blank_lines=False)
    faltantes = set(COLUMNAS) - set(datos.columns)
    if faltantes:
        raise ValueError(f"Faltan columnas en el CSV: {', '.join(sorted(faltantes))}")
    if datos.empty:
        raise ValueError("El CSV no contiene comentarios.")

    datos = datos[COLUMNAS].fillna("").apply(lambda columna: columna.str.strip())
    vacios = datos.eq("").sum()
    if vacios.any():
        detalle = ", ".join(f"{columna}: {cantidad}" for columna, cantidad
                            in vacios.items() if cantidad)
        raise ValueError(f"Hay datos vacíos en el CSV ({detalle}).")
    if datos["id"].duplicated().any():
        raise ValueError("El CSV contiene identificadores repetidos.")

    etiquetas_invalidas = set(datos["polaridad_referencia"]) - set(POLARIDADES)
    if etiquetas_invalidas:
        etiquetas = ", ".join(sorted(etiquetas_invalidas))
        raise ValueError(f"Hay polaridades de referencia no reconocidas: {etiquetas}")
    return datos


def texto_alfabetico(texto: str) -> str:
    """Pasa a minúsculas, borra enlaces y separa palabras en signos y dígitos."""
    sin_enlaces = URL.sub(" ", normalize("NFC", texto).lower())
    caracteres = (caracter if caracter.isalpha() else " " for caracter in sin_enlaces)
    return " ".join("".join(caracteres).split())


def lemas_limpios(documento: Doc) -> str:
    """Extrae lemas alfabéticos, con exclusión de stopwords españolas."""
    lemas = []
    for token in documento:
        lema = token.lemma_.lower()
        if not token.is_stop and lema.isalpha() and lema not in STOP_WORDS:
            lemas.append(lema)
    return " ".join(lemas)


def relevancia_negativa(datos: pd.DataFrame) -> pd.DataFrame:
    """Calcula el TF-IDF medio de cada término entre las referencias negativas."""
    negativos = datos["polaridad_referencia"].eq("Negativa").to_numpy()
    if not negativos.any():
        raise ValueError("El CSV no contiene comentarios con referencia negativa.")
    if not datos["comentario_limpio"].any():
        raise ValueError("La limpieza no dejó palabras para calcular TF-IDF.")

    vectorizador = TfidfVectorizer(
        ngram_range=(1, 2), token_pattern=r"(?u)\b[^\W\d_]+\b", lowercase=False
    )
    matriz = vectorizador.fit_transform(datos["comentario_limpio"])
    promedios = matriz[negativos].mean(axis=0).A1
    ranking = pd.DataFrame({
        "Término": vectorizador.get_feature_names_out(),
        "TF-IDF medio": promedios,
    })
    return (
        ranking[ranking["TF-IDF medio"] > 0]
        .sort_values(["TF-IDF medio", "Término"], ascending=[False, True])
        .head(15)
    )


def graficar_tfidf(ranking: pd.DataFrame, n_negativos: int, ruta: Path) -> None:
    figura = Figure(figsize=(9, 6.3), layout="constrained")
    eje = figura.subplots()
    eje.barh(ranking["Término"], ranking["TF-IDF medio"], color="#9C3E32")
    eje.invert_yaxis()
    eje.set_title(f"Términos más relevantes en comentarios negativos (n = {n_negativos})",
                  loc="left", pad=13)
    eje.set_xlabel("TF-IDF medio en los comentarios negativos")
    eje.grid(axis="x", alpha=0.23)
    eje.set_axisbelow(True)
    figura.savefig(ruta, dpi=150)


def graficar_frecuencias(datos: pd.DataFrame, ruta: Path) -> None:
    grupos = datos.groupby("area", sort=True)
    figura = Figure(figsize=(11, 2.55 * ((grupos.ngroups + 1) // 2) + 0.5),
                    layout="constrained")
    ejes = figura.subplots((grupos.ngroups + 1) // 2, 2, sharex=True, squeeze=False)
    colores = ["#175D77", "#357357", "#855B15", "#71568B", "#58667B"]
    limite = 1
    for indice, ((area, grupo), eje) in enumerate(zip(grupos, ejes.flat)):
        frecuencias = Counter(
            palabra for texto in grupo["comentario_limpio"] for palabra in texto.split()
        )
        principales = sorted(frecuencias.items(), key=lambda par: (-par[1], par[0]))[:5]
        if principales:
            palabras, cantidades = zip(*principales)
            barras = eje.barh(palabras, cantidades, color=colores[indice % len(colores)])
            eje.bar_label(barras, padding=4)
            eje.invert_yaxis()
            limite = max(limite, max(cantidades))
        eje.set_title(f"{area} (n = {len(grupo)})", loc="left")
        eje.tick_params(axis="x", labelbottom=True)
        eje.grid(axis="x", alpha=0.23)
        eje.set_axisbelow(True)

    for eje in list(ejes.flat)[grupos.ngroups:]:
        eje.set_visible(False)
    ejes[0, 0].set_xlim(0, limite * 1.20)
    figura.suptitle("Cinco palabras más frecuentes por área", fontsize=15)
    figura.supxlabel("Apariciones en los comentarios del área · misma escala en todos los paneles")
    figura.savefig(ruta, dpi=150)


def generar_resumen(datos: pd.DataFrame, ranking: pd.DataFrame) -> str:
    conteos = pd.crosstab(datos["area"], datos["polaridad_referencia"])
    conteos = conteos.reindex(columns=POLARIDADES, fill_value=0)
    conteos["Total"] = conteos.sum(axis=1)
    conteos.loc["TOTAL"] = conteos.sum()
    conteos.index.name = "Área"

    muestra = datos[["id", "comentario", "comentario_limpio"]].head(5)
    muestra = muestra.set_axis(["ID", "Original", "Limpio y lematizado"], axis=1)
    matriz = pd.crosstab(datos["polaridad_referencia"], datos["polaridad_calculada"])
    matriz = matriz.reindex(index=POLARIDADES, columns=POLARIDADES, fill_value=0)
    matriz.index.name = "Referencia"
    aciertos = int(datos["coincide"].sum())

    return f"""# Resultados del análisis de opiniones

## 1. Exploración inicial

- Se analizaron {len(datos)} comentarios.
- Las columnas requeridas tienen 0 celdas vacías.
- Cada comentario contiene {datos['n_palabras'].mean():.2f} palabras en promedio.

{conteos.to_markdown()}

## 2. Limpieza y lematización

{muestra.to_markdown(index=False)}

## 3. Palabras clave y frecuencia

{ranking.to_markdown(index=False, floatfmt=".4f")}

![Barras de TF-IDF medio en comentarios negativos](tfidf_negativos.png)

![Barras de frecuencia por área](frecuencia_por_area.png)

## 4. Sentimiento por léxico

- El programa coincide con la referencia en {aciertos} de {len(datos)} casos ({aciertos / len(datos):.2%}).
- Hay {len(datos) - aciertos} diferencias con la referencia.
- Las filas son las etiquetas del CSV y las columnas son las etiquetas del programa.

{matriz.to_markdown()}

[Ver predicciones y evidencia por comentario](sentimiento_por_comentario.csv) ·
[Ver la explicación de tres errores](../analisis_errores.md)
"""


def main() -> None:
    datos = cargar_datos(ARCHIVO_CSV)
    textos_alfabeticos = datos["comentario"].map(texto_alfabetico)
    datos["n_palabras"] = textos_alfabeticos.str.split().str.len()

    nlp = spacy.load("es_core_news_sm", exclude=["ner"])
    datos["comentario_limpio"] = [
        lemas_limpios(documento) for documento in nlp.pipe(textos_alfabeticos)
    ]
    ranking = relevancia_negativa(datos)

    # El análisis léxico conserva negaciones, puntuación y conectores del original.
    originales = (normalize("NFC", texto) for texto in datos["comentario"])
    resultados = [clasificar_sentimiento(documento) for documento in nlp.pipe(originales)]
    columnas = ["polaridad_calculada", "puntaje", "evidencia_lexica"]
    datos[columnas] = pd.DataFrame(resultados, columns=columnas, index=datos.index)
    datos["coincide"] = datos["polaridad_referencia"].eq(datos["polaridad_calculada"])

    resumen = generar_resumen(datos, ranking)
    RESULTADOS.mkdir(exist_ok=True)
    negativos = datos["polaridad_referencia"].eq("Negativa").sum()
    graficar_tfidf(ranking, negativos, RESULTADOS / "tfidf_negativos.png")
    graficar_frecuencias(datos, RESULTADOS / "frecuencia_por_area.png")
    datos.to_csv(RESULTADOS / "sentimiento_por_comentario.csv", index=False, encoding="utf-8")
    (RESULTADOS / "resumen.md").write_text(resumen, encoding="utf-8")
    print(resumen, end="")


if __name__ == "__main__":
    main()
