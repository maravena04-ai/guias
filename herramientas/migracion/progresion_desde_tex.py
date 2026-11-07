"""Convierte docs/progresion_matematica.tex en curriculo/progresion.json (tarea 1.0 del plan de mejoras).
Se ejecuta una vez; desde entonces progresion.json es la fuente y el .tex queda como documento de lectura.
Uso (desde la raíz):  python3 herramientas/migracion/progresion_desde_tex.py"""
import json
import re
import unicodedata

NIVELES = ["7B", "8B", "1M", "2M", "3M", "4M"]
FASE = {"In": "I", "Pf": "P", "Co": "C", "Ap": "A"}
EJES = {"Números": "NUM", "Álgebra y funciones": "ALG", "Geometría": "GEO", "Probabilidad y estadística": "EST"}
# Identificadores de línea del eje Números: los mismos que usa numeros.json en el campo "linea".
LINEAS_NUM = {"Números enteros": "enteros", "Fracciones, decimales y números racionales": "racionales",
              "Porcentajes": "porcentajes", "Potencias": "potencias", "Raíces": "raices",
              "Números irracionales y reales": "reales", "Logaritmos": "logaritmos", "Números complejos": "complejos"}


def slug(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def celdas(fila):
    """Separa una fila de la tabla en celdas respetando llaves."""
    out, prof, act = [], 0, ""
    for ch in fila:
        if ch == "{":
            prof += 1
        elif ch == "}":
            prof -= 1
        if ch == "&" and prof == 0:
            out.append(act.strip()); act = ""
        else:
            act += ch
    out.append(act.strip())
    return out


def main():
    tex = open("docs/progresion_matematica.tex", encoding="utf-8").read()
    ejes = []
    for m in re.finditer(r"\\ejetitulo\{Eje \d · ([^}]*)\}\s*\\begin\{eje\}(.*?)\\end\{eje\}", tex, re.S):
        nombre, cuerpo = m.group(1), m.group(2)
        lineas = []
        for fila in re.split(r"\\\\\s*\n", cuerpo):
            fila = fila.strip()
            if not fila.startswith(r"\tema"):
                continue
            c = celdas(fila)
            tema = re.match(r"\\tema\{(.*)\}", c[0]).group(1)
            lid = LINEAS_NUM.get(tema, slug(tema)) if EJES[nombre] == "NUM" else slug(tema)
            cel = []
            for nivel, x in zip(NIVELES, c[1:]):
                mm = re.match(r"\\(In|Pf|Co|Ap)\{(.*)\}$", x, re.S)
                if mm:
                    cel.append(dict(nivel=nivel, fase=FASE[mm.group(1)], descripcion=" ".join(mm.group(2).split())))
            lineas.append(dict(id=lid, nombre=tema, celdas=cel))
        ejes.append(dict(id=EJES[nombre], nombre=nombre, lineas=lineas))
    out = {
        "titulo": "Progresión de contenidos de Matemática, 7° básico a 4° medio",
        "autor": "Marcelo Aravena Sagardía",
        "fuentes": ["Bases Curriculares 7° básico a 2° medio, Decreto 614/2013",
                    "Bases Curriculares 3° y 4° medio, Decreto 193/2019 (Formación General)"],
        "fases": {"I": "Introduce: primer contacto formal", "P": "Profundiza: amplía o generaliza",
                  "C": "Consolida: formaliza y fortalece", "A": "Aplica: sirve de base a un tema nuevo"},
        "niveles": {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"},
        "nota": "Una celda por cruce línea × nivel. Los cruces sin celda corresponden a '---' (el contenido no aparece en los OA de ese nivel).",
        "ejes": ejes,
    }
    json.dump(out, open("curriculo/progresion.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for e in ejes:
        print(e["id"], len(e["lineas"]), "líneas,", sum(len(l["celdas"]) for l in e["lineas"]), "celdas")


if __name__ == "__main__":
    main()
