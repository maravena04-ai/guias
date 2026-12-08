"""7B-GEO-TRI · Triángulos: ejercicios con figura en las temáticas que no tenían (clasificación, desigualdad
triangular y problemas). Las figuras respetan las medidas del enunciado (geo_dibujo.py, docs/GEOMETRIA.md)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_dibujo import angulo, coord, n, pt, rot, seg, tz, vertices


def por_lados(a, b, c):
    """Triángulo ABC con BC=a, CA=b, AB=c: A en el origen, B sobre el eje x."""
    x = (b * b + c * c - a * a) / (2 * c)
    y = math.sqrt(max(0.0, b * b - x * x))
    return {"A": (0.0, 0.0), "B": (float(c), 0.0), "C": (x, y)}


def por_angulos(alfa, beta, base=4.0):
    """Triángulo con ángulos alfa en A y beta en B, base AB."""
    g = 180 - alfa - beta
    b = base * math.sin(math.radians(beta)) / math.sin(math.radians(g))
    return {"A": (0.0, 0.0), "B": (base, 0.0), "C": (b * math.cos(math.radians(alfa)), b * math.sin(math.radians(alfa)))}


def escala(P, ancho=3.6):
    xs = [p[0] for p in P.values()]
    ys = [p[1] for p in P.values()]
    s = ancho / max(max(xs) - min(xs), max(ys) - min(ys), 1e-9)
    return {k: (v[0] * s, v[1] * s) for k, v in P.items()}


def lado_rot(P, u, v, texto, d=0.28):
    """Rótulo de un lado, en su punto medio y hacia afuera del triángulo."""
    c = ((P["A"][0] + P["B"][0] + P["C"][0]) / 3, (P["A"][1] + P["B"][1] + P["C"][1]) / 3)
    m = ((P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2)
    return rot("", m, c, d, texto)


def fig_tri(P, lados=None, angs=None, marcas=None):
    """lados: {('A','B'): '5\\text{ cm}'}; angs: {'A': '40^\\circ'}; marcas: lados con marca de igualdad."""
    P = escala(P)
    s = [coord(**P), "\\draw (A) -- (B) -- (C) -- cycle;", vertices(P)]
    for (u, v), t in (lados or {}).items():
        s.append(lado_rot(P, u, v, t))
    otros = {"A": ("B", "C"), "B": ("C", "A"), "C": ("A", "B")}
    for k, t in (angs or {}).items():
        a, b = otros[k]
        s.append(angulo(a, k, b, P, t))
    for (u, v), k in (marcas or {}).items():
        m = ((P[u][0] + P[v][0]) / 2, (P[u][1] + P[v][1]) / 2)
        dx, dy = P[v][0] - P[u][0], P[v][1] - P[u][1]
        L = math.hypot(dx, dy)
        nx, ny = -dy / L * 0.12, dx / L * 0.12
        for j in range(k):
            o = (j - (k - 1) / 2) * 0.09
            cx, cy = m[0] + dx / L * o, m[1] + dy / L * o
            s.append(f"\\draw[thin] {pt((cx - nx, cy - ny))} -- {pt((cx + nx, cy + ny))};")
    return tz(s)


def clas_lados(a, b, c):
    return "equilátero" if a == b == c else ("isósceles" if a == b or b == c or a == c else "escaleno")


def clas_ang(ang):
    m = max(ang)
    return "rectángulo" if m == 90 else ("obtusángulo" if m > 90 else "acutángulo")


def angs_de(a, b, c):
    A = math.degrees(math.acos((b * b + c * c - a * a) / (2 * b * c)))
    B = math.degrees(math.acos((a * a + c * c - b * b) / (2 * a * c)))
    return A, B, 180 - A - B


# ================================================================== 02 · Clasificación según lados y ángulos
@plantilla("Clasifica el triángulo por sus ángulos", "Usa los ángulos marcados para clasificar el triángulo según sus lados y sus ángulos.",
           habilidad="Argumentar")
def t02_angulos(r, F, dif):
    for _ in range(100):
        tipo = r.choice(["acut", "rect", "obt", "iso", "equi"])
        if tipo == "equi":
            al, be = 60, 60
        elif tipo == "iso":
            al = r.choice([30, 40, 50, 70, 75, 80])
            be = al
        elif tipo == "rect":
            al, be = 90, r.choice([30, 35, 40, 50, 55, 60])
        elif tipo == "obt":
            al, be = r.choice([100, 110, 120, 130]), r.choice([20, 25, 30, 35])
        else:
            al, be = r.choice([50, 55, 65, 70]), r.choice([45, 60, 65, 75])
        g = 180 - al - be
        if g > 0 and (al, be) != (be, g):
            break
    P = por_angulos(al, be)
    m = F(fig_tri(P, angs={"A": f"{al}^\\circ", "B": f"{be}^\\circ"}))
    angs = (al, be, g)
    lados = "equilátero" if len(set(angs)) == 1 else ("isósceles" if len(set(angs)) == 2 else "escaleno")
    return {"enunciado": enun("Observa el triángulo $ABC$.", m, ["Calcula la medida del ángulo en $C$.",
            "Clasifícalo según sus ángulos.", "Clasifícalo según sus lados y explica cómo lo sabes."]),
            "solucion": sol(f"$180^\\circ-{al}^\\circ-{be}^\\circ={ro(f'{g}^\\circ')}$", ro(clas_ang(angs)),
                            ro(lados) + (": tiene ángulos iguales, por lo que los lados opuestos también son iguales." if lados != "escaleno"
                                         else ": sus tres ángulos son distintos, así que sus lados también.")),
            "dificultad": "M" if tipo in ("iso", "obt") else "B"}


@plantilla("Clasifica el triángulo por sus lados", "Usa las medidas de los lados para clasificar el triángulo.")
def t02_lados(r, F, dif):
    for _ in range(100):
        tipo = r.choice(["equi", "iso", "esc", "rect"])
        if tipo == "equi":
            a = b = c = r.randint(3, 7)
        elif tipo == "iso":
            a = r.randint(4, 8)
            c = r.choice([x for x in range(3, 2 * a) if x != a])
            b = a
        elif tipo == "rect":
            k = r.choice([1, 2])
            a, b, c = 3 * k, 4 * k, 5 * k
        else:
            a, b, c = sorted(r.sample(range(3, 10), 3))
            if a + b <= c:
                continue
        if a + b > c and a + c > b and b + c > a:
            break
    lados = [a, b, c]
    r.shuffle(lados)
    a, b, c = lados
    P = por_lados(a, b, c)
    m = F(fig_tri(P, lados={("B", "C"): f"{a}\\text{{ cm}}", ("C", "A"): f"{b}\\text{{ cm}}", ("A", "B"): f"{c}\\text{{ cm}}"}))
    return {"enunciado": enun("Las medidas de los lados están en la figura.", m, ["Clasifica el triángulo según sus lados.",
            "Calcula su perímetro."]),
            "solucion": sol(ro(clas_lados(a, b, c)), f"${a}+{b}+{c}={ro(a + b + c)}$ cm"), "dificultad": "B"}


@plantilla("Clasifica cuatro triángulos", "Clasifica cada triángulo según sus lados y según sus ángulos, usando las marcas.", habilidad="Representar")
def t02_paneles(r, F, dif):
    casos = [("equilátero", "acutángulo", (60, 60), 3), ("isósceles", "rectángulo", (90, 45), None),
             ("escaleno", "obtusángulo", (115, 25), None), ("isósceles", "obtusángulo", (30, 30), None),
             ("escaleno", "rectángulo", (90, 35), None), ("isósceles", "acutángulo", (70, 70), None),
             ("escaleno", "acutángulo", (55, 70), None)]
    sel = r.sample(casos, 4)
    bloques = []
    for i, (cl, ca, (al, be), _) in enumerate(sel):
        P = escala(por_angulos(al, be), 2.4)
        g = 180 - al - be
        s = [coord(**P), "\\draw (A) -- (B) -- (C) -- cycle;"]
        for k, ang, (u, v) in (("A", al, ("B", "C")), ("B", be, ("C", "A")), ("C", g, ("A", "B"))):
            if ang == 90:
                s.append(f"\\recto{{{u}}}{{{k}}}{{{v}}};")
            else:
                s.append(angulo(u, k, v, P, f"{ang}^\\circ", radio="4mm"))
        cuerpo = "\n".join(s)
        x, y = (i % 2) * 4.0, -(i // 2) * 3.4
        bloques.append(f"\\begin{{scope}}[shift={{({n(x)},{n(y)})}}]\n\\node[font=\\bfseries] at (-0.3,2.3) {{{['I', 'II', 'III', 'IV'][i]}}};\n{cuerpo}\n\\end{{scope}}")
    m = F(tz(bloques, scale=0.9))
    return {"enunciado": enun("Observa los triángulos I a IV con sus ángulos.", m),
            "solucion": " ".join(f"{t}: {ro(cl + ' ' + ca)}." for t, (cl, ca, _, _) in zip(["I", "II", "III", "IV"], sel)),
            "dificultad": "M"}


# ================================================================== 05 · Desigualdad triangular
@plantilla("¿Se puede formar el triángulo?", "Usa la desigualdad triangular para decidir si con los tres trozos se forma un triángulo.",
           habilidad="Argumentar")
def t05_trozos(r, F, dif):
    a, b = r.randint(2, 6), r.randint(2, 6)
    c = r.choice([a + b, a + b + 1, abs(a - b) + 1, max(a, b) + 1, a + b - 1])
    if c <= 0:
        return None
    k = 0.5
    s = []
    for i, (L, nm) in enumerate(((a, "a"), (b, "b"), (c, "c"))):
        y = -0.6 * i
        s.append(f"\\draw[line width=2.2pt] (0,{n(y)}) -- ({n(L * k)},{n(y)});")
        s.append(f"\\node[right] at ({n(L * k + 0.1)},{n(y)}) {{${L}$ cm}};")
    m = F(tz(s))
    ls = sorted([a, b, c])
    ok = ls[0] + ls[1] > ls[2]
    return {"enunciado": enun("Se tienen tres varillas con las medidas indicadas. ¿Se puede formar un triángulo con ellas? Justifica.", m),
            "solucion": f"La suma de las dos menores es ${ls[0]}+{ls[1]}={ls[0] + ls[1]}$, que {'es mayor' if ok else 'no es mayor'} que ${ls[2]}$: "
                        f"{ro('sí se puede' if ok else 'no se puede')}.", "dificultad": "B" if not ok or dif == "B" else "M"}


@plantilla("Medidas posibles del tercer lado", "Usa la desigualdad triangular para encontrar entre qué valores está el tercer lado.",
           habilidad="Resolver problemas")
def t05_tercero(r, F, dif):
    a, b = r.randint(3, 9), r.randint(3, 9)
    if a == b:
        return None
    c = (abs(a - b) + a + b) / 2
    P = por_lados(c, b, a)
    m = F(fig_tri(P, lados={("A", "B"): f"{a}\\text{{ cm}}", ("C", "A"): f"{b}\\text{{ cm}}", ("B", "C"): "x"}))
    return {"enunciado": enun("En el triángulo se conocen dos lados.", m, ["¿Entre qué valores puede estar $x$?",
            "Si $x$ es un número entero de centímetros, ¿cuántos valores puede tomar?"]),
            "solucion": sol(f"${abs(a - b)}<x<{a + b}$, es decir, ${ro(f'{abs(a - b)}<x<{a + b}')}$",
                            f"${ro(a + b - abs(a - b) - 1)}$ valores (de ${abs(a - b) + 1}$ a ${a + b - 1}$)"),
            "dificultad": "M" if dif != "A" else "A"}


@plantilla("Lado mayor y ángulo mayor", "Ordena los lados del triángulo usando sus ángulos.", habilidad="Argumentar")
def t05_orden(r, F, dif):
    for _ in range(50):
        al, be = r.randint(30, 80), r.randint(30, 80)
        g = 180 - al - be
        if g > 20 and len({al, be, g}) == 3:
            break
    P = por_angulos(al, be)
    m = F(fig_tri(P, angs={"A": f"{al}^\\circ", "B": f"{be}^\\circ", "C": f"{g}^\\circ"}))
    op = {"A": "\\overline{BC}", "B": "\\overline{CA}", "C": "\\overline{AB}"}
    orden = sorted([("A", al), ("B", be), ("C", g)], key=lambda t: -t[1])
    return {"enunciado": enun("La figura no está a escala en los lados, pero los ángulos son los indicados.", m, ["¿Cuál es el lado más largo? ¿Por qué?",
            "Ordena los lados de mayor a menor."]),
            "solucion": sol(f"${ro(op[orden[0][0]])}$: está frente al ángulo mayor (${orden[0][1]}^\\circ$)",
                            f"${ro(' > '.join(op[k] for k, _ in orden))}$"),
            "dificultad": "M"}


# ================================================================== 07 · Problemas
@plantilla("Problema: el techo de una casa", "Lee los datos en la figura y resuelve el problema.", actividad="problema_rutinario", habilidad="Modelar")
def t07_techo(r, F, dif):
    al = r.choice([25, 30, 35, 40, 45])
    s = ["\\draw (0,0) rectangle (4,2);", "\\coordinate (A) at (0,2); \\coordinate (B) at (4,2);",
         f"\\coordinate (C) at (2,{n(2 + 2 * math.tan(math.radians(al)))});", "\\draw (A) -- (C) -- (B);",
         "\\node[left] at (A) {$A$}; \\node[right] at (B) {$B$}; \\node[above] at (C) {$C$};",
         angulo("C", "A", "B", {"A": (0, 2), "B": (4, 2), "C": (2, 2 + 2 * math.tan(math.radians(al)))}, f"{al}^\\circ")]
    m = F(tz(s))
    return {"enunciado": enun("El techo de la casa es un triángulo isósceles con $\\overline{AC}=\\overline{BC}$.", m,
                              ["¿Cuánto mide el ángulo en $B$?", "¿Cuánto mide el ángulo en la cumbrera $C$?"]),
            "solucion": sol(f"${ro(f'{al}^\\circ')}$ (ángulos basales iguales)", f"$180^\\circ-2\\cdot{al}^\\circ={ro(f'{180 - 2 * al}^\\circ')}$"),
            "dificultad": "M"}


@plantilla("Problema: perímetro de un jardín triangular", "Usa las marcas de la figura para resolver el problema.",
           actividad="problema_rutinario", habilidad="Resolver problemas")
def t07_jardin(r, F, dif):
    a = r.randint(5, 12)
    c = r.choice([x for x in range(4, 2 * a) if x != a])
    P = por_lados(a, a, c)
    m = F(fig_tri(P, lados={("A", "B"): f"{c}\\text{{ m}}", ("C", "A"): f"{a}\\text{{ m}}"}, marcas={("C", "A"): 1, ("B", "C"): 1}))
    precio = r.choice([1500, 2000, 2500])
    tot = 2 * a + c
    return {"enunciado": enun(f"Se quiere cercar el jardín triangular de la figura (los lados con la misma marca son iguales). El metro de cerca cuesta ${precio}$ pesos.", m,
                              ["¿Cuántos metros de cerca se necesitan?", "¿Cuánto cuesta la cerca?"]),
            "solucion": sol(f"$2\\cdot{a}+{c}={ro(tot)}$ m", f"${tot}\\cdot{precio}={ro(tot * precio)}$ pesos"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Problema con un ángulo exterior", "Usa el ángulo exterior de la figura para encontrar los ángulos que faltan.",
           actividad="problema_no_rutinario", habilidad="Resolver problemas")
def t07_exterior(r, F, dif):
    al = r.choice([40, 45, 50, 55, 60])
    ext = r.choice([100, 110, 120, 125, 130])
    be = ext - al
    g = 180 - ext
    if be <= 10 or g <= 10:
        return None
    P = escala(por_angulos(al, 180 - al - be))
    D = (P["B"][0] + 1.3, 0.0)
    s = [coord(**P, D=D), "\\draw (A) -- (B) -- (C) -- cycle;", "\\draw (B) -- (D);", vertices(P),
         rot("D", D, P["B"], 0.25), angulo("C", "A", "B", P, f"{al}^\\circ"), angulo("C", "B", "D", dict(P, D=D), f"{ext}^\\circ")]
    m = F(tz(s))
    return {"enunciado": enun("En la figura, el lado $\\overline{AB}$ se prolongó hasta $D$.", m, ["¿Cuánto mide el ángulo $ACB$?",
            "¿Cuánto mide el ángulo $ABC$?"]),
            "solucion": sol(f"El ángulo exterior es la suma de los dos interiores no adyacentes: ${ext}^\\circ-{al}^\\circ={ro(f'{be}^\\circ')}$",
                            f"$180^\\circ-{ext}^\\circ={ro(f'{g}^\\circ')}$"),
            "dificultad": "A" if dif == "A" else "M"}


PLANTILLAS = {
    "02": [t02_angulos, t02_lados, t02_paneles],
    "05": [t05_trozos, t05_tercero, t05_orden],
    "07": [t07_techo, t07_jardin, t07_exterior],
}
