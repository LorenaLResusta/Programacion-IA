"""Asistente por intenciones de BiciTuria (texto; voz opcional con espeak-ng).

Funciona como las skills de los asistentes de voz: un modelo de interacción con
intenciones, ejemplos y huecos (modelo_interaccion.json), un clasificador que decide
la intención y un extractor que rellena los huecos.

Uso: python3 asistente.py [--datos datos] [--voz]
"""
import argparse, difflib, json, re, shutil, subprocess, unicodedata
import xml.etree.ElementTree as ET
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

UMBRAL = 0.4


def normalizar(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def cargar(datos):
    raiz = ET.parse(f"{datos}/catalogo.xml").getroot()   # fichero propio: no viene de fuera
    estaciones = {int(e.get("id")): dict(nombre=e.findtext("nombre"), capacidad=int(e.get("capacidad")))
                  for e in raiz.findall("estacion")}
    ultimo = {}
    for linea in open(f"{datos}/ocupacion.jsonl", encoding="utf-8"):
        o = json.loads(linea)
        ultimo[o["estacion"]] = o          # nos quedamos con la lectura más reciente
    return estaciones, ultimo


def entrenar(modelo, estaciones):
    nombres = [e["nombre"] for e in estaciones.values()][:10]
    X, y = [], []
    for it in modelo["intenciones"]:
        for ej in it["ejemplos"]:
            for k in range(3):             # rellena los huecos con valores de ejemplo
                X.append(normalizar(ej.format(estacion=nombres[k * 3], hora=8 + 5 * k)))
                y.append(it["nombre"])
    clf = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)),
                        LogisticRegression(max_iter=2000, alpha=0.1))
    return clf.fit(X, y)


def hueco_estacion(frase, estaciones):
    """Busca el nombre de estación más parecido a algún trozo de la frase."""
    palabras = normalizar(frase).split()
    mejor, nota = None, 0.0
    for i in range(len(palabras)):
        for j in range(i + 1, min(i + 6, len(palabras)) + 1):
            trozo = " ".join(palabras[i:j])
            for eid, e in estaciones.items():
                r = difflib.SequenceMatcher(None, trozo, normalizar(e["nombre"])).ratio()
                if r > nota:
                    mejor, nota = eid, r
    return mejor if nota >= 0.75 else None



def responder(frase, clf, estaciones, ultimo):
    probs = clf.predict_proba([normalizar(frase)])[0]
    intencion, p = clf.classes_[probs.argmax()], probs.max()
    if p < UMBRAL:
        return intencion, p, "No te he entendido. Prueba con «¿cuántas bicis hay en Plaza de la Seda?»."
    if intencion in ("BicisLibres", "AnclajesLibres"):
        eid = hueco_estacion(frase, estaciones)
        if eid is None:
            return intencion, p, "¿En qué estación?"
        o, nombre = ultimo[eid], estaciones[eid]["nombre"]
        if intencion == "BicisLibres":
            if o["bicis"] == 0:
                return intencion, p, f"En {nombre} ahora no quedan bicis."
            return intencion, p, f"En {nombre} hay {o['bicis']} bicis."
        return intencion, p, f"En {nombre} quedan {o['anclajes']} anclajes libres."
    if intencion == "Prevision":
        m = re.search(r"\b(\d{1,2})\b", frase)
        if not m:
            return intencion, p, "¿A qué hora?"
        return intencion, p, f"Consultaría al servicio de predicción para las {int(m.group(1))}:00."
    if intencion == "Ayuda":
        return intencion, p, "Puedo decirte las bicis o los anclajes libres de una estación y la previsión de viajes."
    return intencion, p, "¡Hasta pronto!"


def hablar(texto):
    if shutil.which("espeak-ng"):
        subprocess.run(["espeak-ng", "-v", "es", texto], check=False)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", default="datos")
    ap.add_argument("--voz", action="store_true")
    a = ap.parse_args()
    modelo = json.load(open("modelo_interaccion.json", encoding="utf-8"))
    estaciones, ultimo = cargar(a.datos)
    clf = entrenar(modelo, estaciones)
    print("Asistente de BiciTuria. Escribe tu pregunta (vacío para salir).")
    while (frase := input("> ").strip()):
        intencion, p, texto = responder(frase, clf, estaciones, ultimo)
        print(f"[{intencion} {p:.2f}] {texto}")
        if a.voz:
            hablar(texto)
        if intencion == "Despedida" and p >= UMBRAL:
            break


if __name__ == "__main__":
    main()
