"""Robot de software (RPA): da de alta en el portal del taller las incidencias urgentes,
rellenando el formulario como lo haría una persona.

Necesita: uv add playwright && uv run playwright install chromium
Uso: python3 robot.py datos/incidencias.csv taller.html [--max 10] [--ver]
"""
import argparse, csv, pathlib
from playwright.sync_api import sync_playwright, expect

PALABRAS = {"anclaje": ["anclaje", "estación", "dejar la bici"], "frenos": ["fren"], "rueda": ["rueda", "pinch"],
            "sillín": ["sillín"], "luces": ["luz", "luces"], "cadena": ["cadena"]}


def categoria(fila):
    if fila["categoria"]:
        return fila["categoria"]
    t = fila["texto"].lower()
    return next((c for c, ps in PALABRAS.items() if any(p in t for p in ps)), None)


ap = argparse.ArgumentParser()
ap.add_argument("csv"); ap.add_argument("pagina")
ap.add_argument("--max", type=int, default=10); ap.add_argument("--ver", action="store_true")
a = ap.parse_args()

filas = [f for f in csv.DictReader(open(a.csv, encoding="utf-8"))
         if ("urgente" in f["texto"].lower() or categoria(f) == "frenos") and categoria(f)][:a.max]

with sync_playwright() as p:
    nav = p.chromium.launch(headless=not a.ver, slow_mo=300 if a.ver else 0)
    pag = nav.new_page()
    pag.goto(pathlib.Path(a.pagina).resolve().as_uri())
    hechas = 0
    for f in filas:
        try:
            pag.get_by_label("Bici").fill(f["bici"])
            pag.get_by_label("Avería").select_option(categoria(f))
            pag.get_by_label("Prioridad").select_option("urgente")
            pag.get_by_label("Descripción").fill(f["texto"][:200])
            pag.get_by_role("button", name="Crear orden").click()
            expect(pag.get_by_role("status")).to_contain_text(f["bici"])     # comprobar, no suponer
            hechas += 1
        except Exception as e:                                               # una fila mala no para el robot
            print("No se pudo dar de alta", f["id"], "→", e)
    pag.screenshot(path="taller.png", full_page=True)
    print(hechas, "órdenes creadas de", len(filas), "; filas en la tabla:", pag.locator("#lista tr").count())
    nav.close()
