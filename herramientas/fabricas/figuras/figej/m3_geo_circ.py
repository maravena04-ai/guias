"""3M-GEO-CIRC · Circunferencia: problemas con figura (ángulos inscritos, cuerdas que se cortan y tangentes)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import angulo, coord, n, polar, pt, rot, tz


def en_c(a, R=1.6):
    return polar(a, R)


@plantilla("Ángulo para ver el arco desde la circunferencia", "Usa la relación entre ángulo del centro y ángulo inscrito.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c06_inscrito(r, F, dif):
    cen = r.choice([60, 70, 80, 100, 120, 140])
    a0 = -90 - cen / 2
    P = {"O": (0, 0), "A": en_c(a0), "B": en_c(a0 + cen), "C": en_c(90 + r.choice([-30, 0, 30]))}
    s = ["\\draw (0,0) circle (1.6);", coord(**P), "\\draw (A) -- (O) -- (B);", "\\draw (A) -- (C) -- (B);", "\\fill (O) circle (1.3pt);",
         rot("A", P["A"], (0, 0), 0.3), rot("B", P["B"], (0, 0), 0.3), rot("C", P["C"], (0, 0), 0.3), "\\node[above left] at (O) {$O$};",
         angulo("A", "O", "B", P, f"{cen}^\\circ", radio="5mm"), angulo("A", "C", "B", P, "x", radio="7mm")]
    m = F(tz(s))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"En un estadio circular, {nom} está en $C$ y mira el arco de la portería $AB$. Desde el centro $O$ ese arco se ve con un ángulo de ${cen}^\\circ$. ¿Con qué ángulo $x$ lo ve {nom}? ¿Cambia si se mueve por la circunferencia (sin pasar por el arco $AB$)?", m),
            "solucion": f"$x=\\dfrac{{{cen}^\\circ}}{{2}}={ro(f'{cen // 2}^\\circ')}$; {ro('no cambia')}: todos los ángulos inscritos que subtienden el mismo arco son iguales.", "dificultad": "M"}


@plantilla("Cuerdas que se cortan", "Usa que $PA\\cdot PB=PC\\cdot PD$ para las cuerdas que se cortan.", actividad="problema_rutinario", habilidad="Resolver problemas")
def c06_cuerdas(r, F, dif):
    a, b, c = r.choice([(2, 6, 3), (3, 8, 4), (4, 6, 3), (2, 9, 3), (4, 5, 2), (6, 4, 3)])
    x = a * b / c
    if x != int(x):
        return None
    R = 1.6
    P = {"A": en_c(150), "B": en_c(-20), "C": en_c(70), "D": en_c(230)}
    ax, ay = P["A"]
    bx, by = P["B"]
    cx, cy = P["C"]
    dx, dy = P["D"]
    den = (ax - bx) * (cy - dy) - (ay - by) * (cx - dx)
    t = ((ax - cx) * (cy - dy) - (ay - cy) * (cx - dx)) / den
    X = (ax + t * (bx - ax), ay + t * (by - ay))
    s = ["\\draw (0,0) circle (1.6);", coord(**P, P=X), "\\draw (A) -- (B) (C) -- (D);", "\\fill (P) circle (1.3pt);"] + [rot(k, v, (0, 0), 0.3) for k, v in P.items()]
    s += ["\\node[below right] at (P) {$P$};", f"\\node[above, font=\\small] at ($(A)!0.5!(P)$) {{${a}$}};", f"\\node[above, font=\\small] at ($(P)!0.5!(B)$) {{${b}$}};",
          f"\\node[right, font=\\small] at ($(C)!0.5!(P)$) {{${c}$}};", "\\node[right, font=\\small] at ($(P)!0.5!(D)$) {$x$};"]
    m = F(tz(s))
    return {"enunciado": enun("Las cuerdas $AB$ y $CD$ se cortan en $P$ (medidas en cm). Un joyero necesita saber cuánto mide $PD$ para cortar una pieza. Encuentra $x$.", m),
            "solucion": f"${a}\\cdot{b}={c}\\cdot x\\Rightarrow x={ro(int(x))}$ cm", "dificultad": "M"}


@plantilla("Tangente desde un punto exterior", "Usa que la tangente es perpendicular al radio y el teorema de Pitágoras.", actividad="problema_rutinario", habilidad="Modelar")
def c06_tangente(r, F, dif):
    R, t, d = r.choice([(3, 4, 5), (5, 12, 13), (6, 8, 10), (8, 15, 17), (9, 12, 15)])
    k = 1.2 / R
    ang = math.degrees(math.acos(R / d))
    T = polar(ang, k * R)
    s = [f"\\draw (0,0) circle ({n(k * R)});", coord(O=(0, 0), T=T, P=(k * d, 0)), "\\draw (O) -- (T) -- (P) -- cycle;", "\\recto{O}{T}{P};",
         "\\fill (O) circle (1.3pt) (P) circle (1.5pt);", "\\node[left] at (O) {$O$};", "\\node[right] at (P) {$P$};", rot("T", T, (0, 0), 0.3),
         f"\\node[left, font=\\small] at ($(O)!0.5!(T)$) {{${R}$}};", f"\\node[below, font=\\small] at ($(O)!0.5!(P)$) {{${d}$}};"]
    m = F(tz(s))
    return {"enunciado": enun(f"Desde un faro $P$, a ${d}$ km del centro de una isla circular de radio ${R}$ km, se traza la visual tangente $PT$. ¿Cuánto mide $PT$?", m),
            "solucion": f"$OT\\perp PT$: $PT=\\sqrt{{{d}^2-{R}^2}}={ro(t)}$ km", "dificultad": "M"}


PLANTILLAS = {"06": [c06_inscrito, c06_cuerdas, c06_tangente]}
