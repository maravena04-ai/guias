"""8B-GEO-PIT · Teorema de Pitágoras: ejercicios con figura sobre el recíproco y los tríos pitagóricos."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, pt, tz
from b7_geo_tri import fig_tri, por_lados

TRIOS = [(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (7, 24, 25), (9, 12, 15)]
NO = [(4, 5, 6), (5, 6, 8), (6, 7, 9), (4, 6, 9), (5, 5, 8), (6, 8, 9), (7, 8, 10), (3, 5, 7)]


def tipo(a, b, c):
    return "rectángulo" if a * a + b * b == c * c else ("acutángulo" if a * a + b * b > c * c else "obtusángulo")


@plantilla("¿Son triángulos rectángulos?", "Usa el recíproco del teorema de Pitágoras para clasificar cada triángulo.", habilidad="Argumentar")
def p04_tres(r, F, dif):
    ts = [r.choice(TRIOS)] + r.sample(NO, 2)
    r.shuffle(ts)
    cuerpos = []
    for i, (a, b, c) in enumerate(ts):
        P = por_lados(a, b, c)
        cuerpos.append(fig_tri(P, lados={("B", "C"): str(a), ("C", "A"): str(b), ("A", "B"): str(c)}).replace("\\begin{tikzpicture}[geo, scale=1]", f"\\begin{{scope}}[shift={{({4.6 * i},0)}}, scale=0.85]").replace("\\end{tikzpicture}", f"\\node[font=\\bfseries] at (1.8,-0.8) {{{'I II III'.split()[i]}}};\\end{{scope}}"))
    m = F("\\begin{tikzpicture}[geo]\n" + "\n".join(cuerpos) + "\n\\end{tikzpicture}")
    return {"enunciado": enun("Las figuras no están necesariamente a escala. ¿Cuál de los triángulos es rectángulo? Clasifica los otros según sus ángulos.", m),
            "solucion": "; ".join(f"{'I II III'.split()[i]}: ${a}^2+{b}^2={a * a + b * b}$ y ${c}^2={c * c}$, {ro(tipo(a, b, c))}" for i, (a, b, c) in enumerate(ts)),
            "dificultad": "M"}


def cuadrados(a, b, c, k, areas):
    """Triángulo con cuadrados sobre sus lados (rótulos de área)."""
    P = por_lados(a, b, c)
    P = {kk: (v[0] * k, v[1] * k) for kk, v in P.items()}
    s = [f"\\draw[thick] {pt(P['A'])} -- {pt(P['B'])} -- {pt(P['C'])} -- cycle;"]
    cen = ((P["A"][0] + P["B"][0] + P["C"][0]) / 3, (P["A"][1] + P["B"][1] + P["C"][1]) / 3)
    for (u, v), t in zip([("A", "B"), ("B", "C"), ("C", "A")], areas):
        p, q = P[u], P[v]
        dx, dy = q[0] - p[0], q[1] - p[1]
        nx, ny = dy, -dx
        if (nx * (cen[0] - p[0]) + ny * (cen[1] - p[1])) > 0:
            nx, ny = -nx, -ny
        p2, q2 = (p[0] + nx, p[1] + ny), (q[0] + nx, q[1] + ny)
        s.append(f"\\draw[fig] {pt(p)} -- {pt(q)} -- {pt(q2)} -- {pt(p2)} -- cycle;")
        s.append(f"\\node[font=\\small] at {pt(((p[0] + q2[0]) / 2, (p[1] + q2[1]) / 2))} {{${t}$}};")
    return tz(s)


@plantilla("Áreas de los cuadrados sobre los lados", "Decide con las áreas de los cuadrados si el triángulo es rectángulo.", habilidad="Argumentar")
def p04_cuadrados(r, F, dif):
    a, b, c = r.choice(TRIOS + NO)
    k = 1.3 / c
    m = F(cuadrados(a, b, c, k, [f"{c * c}\\text{{ cm}}^2", f"{a * a}\\text{{ cm}}^2", f"{b * b}\\text{{ cm}}^2"]))
    return {"enunciado": enun("Sobre los lados del triángulo se dibujaron cuadrados, con sus áreas.", m, ["¿Es rectángulo el triángulo? Justifica.", "¿Cuánto miden sus lados?"]),
            "solucion": sol(f"${a * a}+{b * b}={a * a + b * b}$ " + ("$=$" if a * a + b * b == c * c else "$\\ne$") + f" ${c * c}$: {ro('sí' if a * a + b * b == c * c else 'no')}",
                            f"${ro(a)}$, ${ro(b)}$ y ${ro(c)}$ cm"), "dificultad": "M"}


@plantilla("La cuerda de los nudos", "Explica con el recíproco de Pitágoras por qué se forma un ángulo recto.", actividad="problema_rutinario", habilidad="Argumentar")
def p04_cuerda(r, F, dif):
    k = r.choice([1, 2, 3])
    a, b, c = 3 * k, 4 * k, 5 * k
    u = 3.6 / b
    s = [f"\\draw[thick, brown!60!black] (0,0) -- ({n(u * b)},0) -- (0,{n(u * a)}) -- cycle;"]
    for i in range(b + 1):
        s.append(f"\\fill ({n(u * i)},0) circle (1.5pt);")
    for i in range(1, a + 1):
        s.append(f"\\fill (0,{n(u * i)}) circle (1.5pt);")
    for i in range(1, c):
        t = i / c
        s.append(f"\\fill ({n(u * b * (1 - t))},{n(u * a * t)}) circle (1.5pt);")
    s.append("\\draw[thin] (0.22,0) -- (0.22,0.22) -- (0,0.22);")
    m = F(tz(s))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} tiene una cuerda con ${a + b + c}$ nudos a la misma distancia y forma el triángulo de la figura (${a}$, ${b}$ y ${c}$ espacios).", m,
            ["¿Por qué el ángulo marcado es recto?", f"¿Serviría con lados de ${a + 1}$, ${b + 1}$ y ${c + 1}$ espacios?"]),
            "solucion": sol(f"${a}^2+{b}^2={a * a + b * b}={c}^2$: por el {ro('recíproco de Pitágoras')} es rectángulo",
                            f"${(a + 1) ** 2}+{(b + 1) ** 2}={(a + 1) ** 2 + (b + 1) ** 2}\\ne{(c + 1) ** 2}$: {ro('no')}"), "dificultad": "M"}


PLANTILLAS = {"04": [p04_tres, p04_cuadrados, p04_cuerda]}
