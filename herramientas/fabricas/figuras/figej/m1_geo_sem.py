"""1M-GEO-SEM · Semejanza y Tales: ejercicios con figura sobre razones de perímetros, áreas y volúmenes, criterios y Tales."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import angulo, coord, n, pt, tz, vertices
from geo_dibujo import bloque
from b7_geo_tri import fig_tri, por_angulos, por_lados


def fr(q):
    q = Q(q)
    return str(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def D(v):
    return str(round(float(v), 2)).replace(".0", "").replace(".", "{,}") if float(v) != int(float(v)) else str(int(float(v)))


def dos_tri(P1, P2, l1, l2, dx=4.4, a1=None, a2=None):
    t1 = fig_tri(P1, lados=l1, angs=a1).replace("\\begin{tikzpicture}[geo, scale=1]", "\\begin{scope}[scale=0.75]").replace("\\end{tikzpicture}", "\\end{scope}")
    t2 = fig_tri(P2, lados=l2, angs=a2).replace("\\begin{tikzpicture}[geo, scale=1]", f"\\begin{{scope}}[shift={{({dx},0)}}]").replace("\\end{tikzpicture}", "\\end{scope}")
    for a, b in (("$A$", "$D$"), ("$B$", "$E$"), ("$C$", "$F$")):
        t2 = t2.replace("{" + a + "}", "{" + b + "}")
    return "\\begin{tikzpicture}[geo]\n" + t1 + "\n" + t2 + "\n\\end{tikzpicture}"


# ================================================================== 02 · Razón entre perímetros, áreas y volúmenes
@plantilla("Razón de perímetros y de áreas", "Calcula la razón de semejanza y úsala para comparar perímetros y áreas.", habilidad="Resolver problemas")
def s02_tri(r, F, dif):
    a, b, c = r.choice([(3, 4, 5), (4, 5, 6), (5, 5, 8), (4, 6, 7)])
    k = r.choice([2, 3, Q(3, 2)])
    if any(Q(x * k).denominator != 1 for x in (a, b, c)):
        return None
    P = por_lados(a, b, c)
    m = F(dos_tri(P, P, {("B", "C"): str(a), ("C", "A"): str(b), ("A", "B"): str(c)}, {("B", "C"): str(a * k), ("A", "B"): "x"}))
    return {"enunciado": enun("Los triángulos $ABC$ y $DEF$ son semejantes (medidas en cm).", m, ["¿Cuál es la razón de semejanza $DEF:ABC$? ¿Cuánto mide $x$?",
            "¿En qué razón están sus perímetros?", "¿Y sus áreas?"]),
            "solucion": sol(f"$k={ro(fr(k))}$, $x={ro(D(c * k))}$", f"${ro(fr(k))}$", f"$k^2={ro(fr(k * k))}$"), "dificultad": "M"}


@plantilla("Cajas semejantes", "Usa la razón de semejanza para comparar las superficies y los volúmenes.", habilidad="Resolver problemas")
def s02_cajas(r, F, dif):
    l, p, h = r.choice([(2, 1, 1), (3, 2, 1), (2, 2, 1), (3, 1, 2)])
    k = r.choice([2, 3])
    u = 0.42
    s = [bloque(0, 0, u * l, u * p, u * h), bloque(u * (l + p * 0.5) + 0.8, 0, u * k * l, u * k * p, u * k * h, relleno="azul!10"),
         f"\\node[below] at ({n(u * l / 2)},0) {{${l * 10}$ cm}};", f"\\node[below] at ({n(u * (l + p * 0.5) + 0.8 + u * k * l / 2)},0) {{${l * 10 * k}$ cm}};"]
    m = F(tz(s))
    V = l * p * h * 1000
    return {"enunciado": enun(f"Las dos cajas son semejantes. La pequeña tiene un volumen de ${V}\\text{{ cm}}^3$.", m, ["¿Cuál es la razón de semejanza?", "¿Cuántas veces mayor es la superficie de la caja grande?",
            "¿Cuál es el volumen de la caja grande?"]),
            "solucion": sol(f"$k={ro(k)}$", f"$k^2={ro(k * k)}$ veces", f"${k}^3\\cdot{V}={ro(f'{k ** 3 * V}\\text{{ cm}}^3')}$"), "dificultad": "M"}


@plantilla("Detecta el error: la razón de áreas", "Explica el error en la comparación de áreas y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def s02_error(r, F, dif):
    a, b, c = (3, 4, 5)
    k = r.choice([2, 3])
    P = por_lados(a, b, c)
    m = F(dos_tri(P, P, {("B", "C"): "3", ("C", "A"): "4"}, {("B", "C"): str(3 * k), ("C", "A"): str(4 * k)}))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que como los lados de $DEF$ miden {'el doble' if k == 2 else 'el triple'}, su área también es ${k}$ veces el área de $ABC$ ($6\\text{{ cm}}^2$).", m),
            "solucion": f"El área se multiplica por $k^2={k * k}$: área de $DEF={ro(f'{6 * k * k}\\text{{ cm}}^2')}$.", "dificultad": "M"}


# ================================================================== 03 · Criterios de semejanza
@plantilla("¿Qué criterio de semejanza se cumple?", "Decide si los triángulos son semejantes e indica el criterio.", habilidad="Argumentar")
def s03_criterio(r, F, dif):
    tipo = r.choice(["AA", "LLL", "LAL"])
    k = r.choice([2, Q(3, 2), 3])
    if tipo == "AA":
        al, be = r.choice([(40, 65), (50, 70), (35, 80), (45, 60)])
        P = por_angulos(al, be)
        m = F(dos_tri(P, P, {}, {}, a1={"A": f"{al}^\\circ", "B": f"{be}^\\circ"}, a2={"A": f"{al}^\\circ", "C": f"{180 - al - be}^\\circ"}))
        just = f"tienen dos ángulos iguales (${al}^\\circ$ y ${be}^\\circ$, pues $180^\\circ-{al}^\\circ-{180 - al - be}^\\circ={be}^\\circ$)"
    elif tipo == "LLL":
        a, b, c = r.choice([(3, 4, 5), (4, 5, 6), (4, 6, 7)])
        if any(Q(x * k).denominator != 1 for x in (a, b, c)):
            return None
        P = por_lados(a, b, c)
        m = F(dos_tri(P, P, {("B", "C"): str(a), ("C", "A"): str(b), ("A", "B"): str(c)}, {("B", "C"): D(a * k), ("C", "A"): D(b * k), ("A", "B"): D(c * k)}))
        just = f"sus tres lados son proporcionales (razón ${fr(k)}$)"
    else:
        b, c, al = r.choice([(4, 5, 50), (3, 5, 60), (4, 6, 45)])
        if any(Q(x * k).denominator != 1 for x in (b, c)):
            return None
        P = {"A": (0, 0), "B": (c, 0), "C": (b * math.cos(math.radians(al)), b * math.sin(math.radians(al)))}
        m = F(dos_tri(P, P, {("C", "A"): str(b), ("A", "B"): str(c)}, {("C", "A"): D(b * k), ("A", "B"): D(c * k)}, a1={"A": f"{al}^\\circ"}, a2={"A": f"{al}^\\circ"}))
        just = f"tienen dos lados proporcionales (razón ${fr(k)}$) y el ángulo comprendido igual"
    return {"enunciado": enun("¿Son semejantes los triángulos $ABC$ y $DEF$? Indica el criterio.", m),
            "solucion": f"Sí, por el criterio {ro(tipo)}: {just}.", "dificultad": "M"}


@plantilla("Triángulos encajados", "Usa la semejanza de los triángulos encajados para encontrar $x$.", habilidad="Resolver problemas")
def s03_encajados(r, F, dif):
    ad, db = r.choice([(2, 3), (3, 2), (4, 2), (2, 4), (3, 3)])
    de = r.choice([2, 3, 4, 6])
    bc = Q(de * (ad + db), ad)
    if bc.denominator != 1:
        return None
    P = {"A": (1.6, 3.0), "B": (0, 0), "C": (4.2, 0)}
    t = ad / (ad + db)
    Dp = (P["A"][0] + t * (P["B"][0] - P["A"][0]), P["A"][1] + t * (P["B"][1] - P["A"][1]))
    Ep = (P["A"][0] + t * (P["C"][0] - P["A"][0]), P["A"][1] + t * (P["C"][1] - P["A"][1]))
    s = [coord(**P, D=Dp, E=Ep), "\\draw (A) -- (B) -- (C) -- cycle;", "\\draw[paralela] (D) -- (E);", "\\draw[paralela] (B) -- (C);", vertices(P),
         f"\\node[left] at {pt(Dp)} {{$D$}};", f"\\node[right] at {pt(Ep)} {{$E$}};",
         f"\\node[left, font=\\small] at {pt(((P['A'][0] + Dp[0]) / 2 - 0.1, (P['A'][1] + Dp[1]) / 2))} {{${ad}$}};",
         f"\\node[left, font=\\small] at {pt(((Dp[0] + P['B'][0]) / 2 - 0.1, (Dp[1] + P['B'][1]) / 2))} {{${db}$}};",
         f"\\node[below, font=\\small] at ($(D)!0.5!(E)$) {{${de}$}};", "\\node[below, font=\\small] at ($(B)!0.5!(C)$) {$x$};"]
    m = F(tz(s))
    return {"enunciado": enun("En la figura, $DE\\parallel BC$ (medidas en cm).", m, ["¿Por qué los triángulos $ADE$ y $ABC$ son semejantes?", "Encuentra $x$."]),
            "solucion": sol(f"por {ro('AA')}: comparten el ángulo $A$ y tienen ángulos correspondientes iguales", f"$\\dfrac{{x}}{{{de}}}=\\dfrac{{{ad + db}}}{{{ad}}}\\Rightarrow x={ro(bc)}$"),
            "dificultad": "M"}


@plantilla("Altura de un árbol con su sombra", "Usa triángulos semejantes formados por los objetos y sus sombras.", actividad="problema_rutinario", habilidad="Modelar")
def s03_sombra(r, F, dif):
    h, s1 = r.choice([(1, 2), (2, 3), (1.5, 2)])
    S = r.choice([8, 10, 12, 15])
    H = Q(str(h)) * S / Q(str(s1))
    u = 3.6 / S
    hk = 2.6 / float(H)
    sh = [f"\\draw[line width=2pt, brown!70!black] (0,0) -- (0,{n(hk * float(H))});", f"\\fill[green!40!black] (0,{n(hk * float(H))}) circle (0.35);",
          f"\\draw[dashed] (0,{n(hk * float(H))}) -- ({n(u * S)},0);", f"\\draw (-0.3,0) -- ({n(u * S + 2.6)},0);",
          f"\\node[below, font=\\small] at ({n(u * S / 2)},0) {{${S}$ m}};", f"\\node[left, font=\\small] at (0,{n(hk * float(H) / 2)}) {{$x$}};",
          f"\\draw[line width=1.5pt] ({n(u * S + 0.6)},0) -- ({n(u * S + 0.6)},{n(hk * h)});", f"\\draw[dashed] ({n(u * S + 0.6)},{n(hk * h)}) -- ({n(u * S + 0.6 + u * s1)},0);",
          f"\\node[right, font=\\small] at ({n(u * S + 0.6)},{n(hk * h)}) {{${D(h)}$ m}};", f"\\node[below, font=\\small] at ({n(u * S + 0.6 + u * s1 / 2)},0) {{${D(s1)}$ m}};"]
    m = F(tz(sh))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"A la misma hora, un palo de ${D(h)}$ m proyecta una sombra de ${D(s1)}$ m y un árbol, una de ${S}$ m. ¿Cuánto mide el árbol?", m),
            "solucion": f"Por semejanza: $\\dfrac{{x}}{{{S}}}=\\dfrac{{{D(h)}}}{{{D(s1)}}}\\Rightarrow x={ro(D(H))}$ m.", "dificultad": "M"}


# ================================================================== 05 · Teorema de Tales
@plantilla("Teorema de Tales con tres paralelas", "Usa el teorema de Tales para encontrar $x$.", habilidad="Resolver problemas")
def s05_tales(r, F, dif):
    a, b = r.choice([(2, 3), (3, 4), (4, 6), (3, 5), (2, 5)])
    c = r.choice([4, 6, 8, 9, 10])
    x = Q(b * c, a)
    if x.denominator != 1:
        return None
    u = 3.4 / (a + b)
    y1, y2 = u * (a + b), u * b
    xl = lambda y: 1.6 - 1.0 * (y + 0.5) / (y1 + 1.0)  # noqa: E731
    xr = lambda y: 4.4 - 1.8 * (y + 0.5) / (y1 + 1.0)  # noqa: E731
    s = [f"\\draw[paralela] (-0.4,{n(yy)}) -- (4.8,{n(yy)});" for yy in (0, y2, y1)]
    s += [f"\\draw ({n(xl(y1 + 0.5))},{n(y1 + 0.5)}) -- ({n(xl(-0.5))},-0.5);", f"\\draw ({n(xr(y1 + 0.5))},{n(y1 + 0.5)}) -- ({n(xr(-0.5))},-0.5);",
          f"\\node[left, font=\\small] at ({n(xl((y1 + y2) / 2))},{n((y1 + y2) / 2)}) {{${a}$}};", f"\\node[left, font=\\small] at ({n(xl(y2 / 2))},{n(y2 / 2)}) {{${b}$}};",
          f"\\node[right, font=\\small] at ({n(xr((y1 + y2) / 2))},{n((y1 + y2) / 2)}) {{${c}$}};", f"\\node[right, font=\\small] at ({n(xr(y2 / 2))},{n(y2 / 2)}) {{$x$}};"]
    m = F(tz(s))
    return {"enunciado": enun("Las tres rectas horizontales son paralelas. Encuentra $x$.", m),
            "solucion": f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{c}}}{{x}}\\Rightarrow x={ro(x)}$", "dificultad": "M"}


PLANTILLAS = {
    "02": [s02_tri, s02_cajas, s02_error],
    "03": [s03_criterio, s03_encajados, s03_sombra],
    "05": [s05_tales],
}
