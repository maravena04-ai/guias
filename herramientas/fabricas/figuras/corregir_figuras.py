"""corregir_figuras.py · Corrige figuras con errores de dibujo encontrados en la revisión de figuras (03-12-2026).

Solo reescribe archivos figuras/<código>.tex; no toca ningún enunciado, alternativa ni clave (los datos que usa la
respuesta quedan iguales). Después hay que correr: python3 herramientas/figuras_svg.py <códigos>

1. Diagramas de puntos de 3M-EST-DISP (plantillas di_rango y di_varianza): el eje salía desordenado y con valores
   repetidos (por ejemplo 5, 3, 6, 6, 7, 8) por un error en la plantilla. Se redibujan con el eje ordenado, de uno
   en uno entre el menor y el mayor dato, juntando los puntos de los valores repetidos.
2. Rectas numéricas de 7B-NUM-FRAC (fr_recta) y 8B-NUM-RAC (ra_recta): todas las marcas llevaban número, en
   decimales aproximados (0,17 por 1/6) y montados unos sobre otros; además el punto P caía sobre su propio número,
   así que la respuesta se leía sin pensar. Ahora solo los enteros llevan número: hay que contar las partes.
3. Terrenos cuadrados de 8B-NUM-RAIZ (rz_terreno): el texto «A = 196 m²» se salía del cuadrado. Se agranda el
   cuadrado.

Es idempotente: una figura ya corregida no cambia.
Uso (desde la raíz): python3 herramientas/fabricas/figuras/corregir_figuras.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import collections
import glob
import json
import os
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path.insert(0, AQUI)
import est as E  # noqa: E402

FIG = re.compile(r"\[\[fig:([A-Z0-9-]+)\]\]")


def figuras_de(plantillas):
    out = set()
    for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json")):
        for i in json.load(open(f, encoding="utf-8"))["items"]:
            if i.get("plantilla") in plantillas:
                out.update(FIG.findall(i["enunciado"]))
    return sorted(out)


def num(s):
    return float(s.replace("{,}", ".").replace("{.}", ""))


def puntos(tex):
    """Redibuja un diagrama de puntos con el eje ordenado. Devuelve el nuevo tex o None si ya está bien."""
    marcas = [(float(m.group(1)), num(m.group(2))) for m in
              re.finditer(r"\\draw \(([\d.]+),0\.07\) -- \([\d.]+,-0\.07\) node\[below, inner sep=2pt\] \{\$([^$]+)\$\}", tex)]
    if not marcas:
        return None
    valores = [v for _, v in marcas]
    if all(b > a for a, b in zip(valores, valores[1:])) and all(b - a == 1 for a, b in zip(valores, valores[1:])):
        return None  # ya ordenado y de uno en uno
    frec = collections.Counter()
    for x, v in marcas:
        frec[v] += len(re.findall(r"\\fill\[azul\] \(" + re.escape(_fx(tex, x)) + r",", tex))
    datos = {v: f for v, f in frec.items() if f}
    lo, hi = int(min(datos)), int(max(datos))
    vals = list(range(lo, hi + 1))
    fs = [datos.get(v, 0) for v in vals]
    titulo = re.search(r"\\node\[below, inner sep=2pt\] at \([\d.]+,-0\.45\) \{([^}]*)\}", tex)
    ancho = max(4.0, min(5.6, 0.75 * len(vals)))
    return "\\begin{center}" + E.puntos(vals, fs, ancho=ancho, titulo=titulo.group(1) if titulo else "") + "\\end{center}\n"


def _fx(tex, x):
    """El número tal como está escrito en el tex para la coordenada x (para buscar sus puntos)."""
    for m in re.finditer(r"\\fill\[azul\] \(([\d.]+),", tex):
        if abs(float(m.group(1)) - x) < 1e-9:
            return m.group(1)
    return f"{x}"


def recta_solo_enteros(tex):
    """Deja número solo en las marcas enteras de una recta numérica."""
    def cambio(m):
        v = num(m.group(2))
        return m.group(0) if abs(v - round(v)) < 1e-9 else m.group(1)
    nuevo = re.sub(r"(\\draw \([\d.-]+,0\.1\) -- \([\d.-]+,-0\.1\)) node\[below, inner sep=2pt\] \{\$([^$]+)\$\}", cambio, tex)
    return None if nuevo == tex else nuevo


def terreno(tex):
    if "scale=0.5]" not in tex:
        return None
    return tex.replace("scale=0.5]", "scale=0.9]")


TAREAS = [
    ({"di_rango", "di_varianza"}, puntos, "diagrama de puntos con eje ordenado"),
    ({"fr_recta", "ra_recta"}, recta_solo_enteros, "recta numérica con número solo en los enteros"),
    ({"rz_terreno"}, terreno, "cuadrado más grande para que quepa el área"),
]


def main():
    cambiadas = []
    for plantillas, fn, que in TAREAS:
        for cod in figuras_de(plantillas):
            ruta = rutas.figura(cod, ".tex")
            tex = open(ruta, encoding="utf-8").read()
            nuevo = fn(tex)
            if nuevo:
                with open(ruta, "w", encoding="utf-8") as fh:
                    fh.write(nuevo)
                cambiadas.append(cod)
        print(f"{que}: {sum(1 for c in cambiadas if c in figuras_de(plantillas))} figuras corregidas")
    if cambiadas:
        print("Ahora: python3 herramientas/figuras_svg.py " + " ".join(cambiadas))


if __name__ == "__main__":
    main()
