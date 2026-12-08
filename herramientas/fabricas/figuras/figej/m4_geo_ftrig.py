"""4M-GEO-FTRIG · Funciones seno y coseno: ejercicios con figura (circunferencia unitaria y gráficas con eje en unidades de π).

Las ayudas de dibujo copian las de nuevo_4m_ftrig.py (esa fábrica no se importa: al cargarse regenera su contenido)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

import alg_graficos as A
from comun import NOMBRES, enun, plantilla, ro, sol

SEN, COS = "\\operatorname{sen}", "\\cos "
VAL = {0: ("0", "1"), 30: ("\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}"), 45: ("\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}"),
       60: ("\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}"), 90: ("1", "0")}
NOT = [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330]


def num(v):
    v = F(v)
    if v.denominator == 1:
        return str(v.numerator)
    return f"{float(v):g}".replace(".", "{,}")


def pif(v):
    q = F(v).limit_denominator(6)
    if q == 0:
        return "0"
    n, d = q.numerator, q.denominator
    s = ("" if abs(n) == 1 else str(abs(n))) + "\\pi"
    s = s if d == 1 else f"\\frac{{{s}}}{{{d}}}"
    return ("-" if n < 0 else "") + s


def plano_func(curvas, xmax=2, ymin=None, ymax=None, ancho=5.0):
    """curvas: [(a, b, d, 'sen'|'cos', color, punteada)]. Eje x en unidades de π."""
    hi = max(c[2] + abs(c[0]) for c in curvas)
    lo = min(c[2] - abs(c[0]) for c in curvas)
    y0 = ymin if ymin is not None else min(-1, math.floor(lo) - 1)
    y1 = ymax if ymax is not None else max(1, math.ceil(hi) + 1)
    uy = min(0.55, 3.2 / (y1 - y0))
    paso_x = 0.25 if xmax <= 2 else 0.5
    P = A.Plano((0, xmax), (y0, y1), ux=ancho / xmax, uy=uy, paso=(paso_x, 1), marcas=(0.5 if xmax <= 2 else 1, 1 if y1 - y0 <= 8 else 2), xfmt=pif, xabajo=True)
    for a, b, d, fn, col, *pt in curvas:
        g = math.sin if fn == "sen" else math.cos
        P.curva(lambda t, a=a, b=b, d=d, g=g: a * g(b * math.pi * t) + d, color=col, punteada=bool(pt and pt[0]))
    return P


def circulo(grados, rotulo="P", marca=True):
    r = 1.6
    t = math.radians(grados)
    x, y = r * math.cos(t), r * math.sin(t)
    L = ["\\begin{tikzpicture}[scale=1, font=\\scriptsize]", "\\draw[-{Latex[length=1.6mm]}, thin] (-2.1,0) -- (2.2,0) node[right] {$x$};",
         "\\draw[-{Latex[length=1.6mm]}, thin] (0,-2.1) -- (0,2.2) node[above] {$y$};", f"\\draw[azul, line width=1pt] (0,0) circle ({r});",
         f"\\node[below right, inner sep=1.5pt] at ({r},0) {{$1$}};", f"\\draw[tinta, thick] (0,0) -- ({x:.3f},{y:.3f});",
         f"\\draw[gris, dashed, thin] ({x:.3f},{y:.3f}) -- ({x:.3f},0);"]
    if marca:
        L.append(f"\\draw[naranjo, thick, ->] (0.5,0) arc (0:{grados}:0.5);")
    L.append(f"\\fill[tinta] ({x:.3f},{y:.3f}) circle (2pt);")
    ax, ay = (1 if x >= 0 else -1), (1 if y >= 0 else -1)
    L.append(f"\\node[{'above' if ay > 0 else 'below'} {'right' if ax > 0 else 'left'}, inner sep=1.5pt] at ({x:.3f},{y:.3f}) {{${rotulo}$}};")
    L.append("\\end{tikzpicture}")
    return "\n".join(L)


def neg(s):
    return "0" if s == "0" else (s[1:] if s.startswith("-") else "-" + s)


def trig(g):
    g %= 360
    if g % 90 == 0:
        return [("0", "1"), ("1", "0"), ("0", "-1"), ("-1", "0")][g // 90]
    q = g // 90
    ref = [g, 180 - g, g - 180, 360 - g][q]
    s, c = VAL[ref]
    return (s if q < 2 else neg(s)), (c if q in (0, 3) else neg(c))


def rad(g):
    q = F(g, 180)
    if q == 0:
        return "0"
    n, d = q.numerator, q.denominator
    s = ("" if n == 1 else str(n)) + "\\pi"
    return s if d == 1 else f"\\dfrac{{{s}}}{{{d}}}"


def cuadrante(g):
    return {0: "I", 1: "II", 2: "III", 3: "IV"}[(g % 360) // 90]


def fun(a, b=1, d=0, fn="sen"):
    F_ = SEN if fn == "sen" else COS
    sa = "" if a == 1 else "-" if a == -1 else num(a)
    b = F(b)
    if b == 1:
        arg = " x"
    elif b.denominator == 1:
        arg = f"({b.numerator}x)"
    elif b.numerator == 1:
        arg = f"\\left(\\dfrac{{x}}{{{b.denominator}}}\\right)"
    else:
        arg = f"\\left(\\dfrac{{{b.numerator}x}}{{{b.denominator}}}\\right)"
    sd = "" if d == 0 else (f"+{num(d)}" if d > 0 else f"-{num(-d)}")
    return f"y={sa}{F_}{arg}{sd}"


def periodo(b):
    return pif(float(F(2) / F(b))).replace("\\frac", "\\dfrac")


def graf(a, b=1, d=0, fn="sen", xmax=None):
    xmax = xmax or min(4, max(2, float(2 / F(b))))
    return plano_func([(a, float(b), d, fn, "azul")], xmax).figura()


# ================================================================== 01 · Grados y radianes
@plantilla("Ángulo en la circunferencia: grados y radianes", "Escribe el ángulo marcado en grados y en radianes.", habilidad="Representar")
def f01_marcado(r, F_, dif):
    g = r.choice(NOT + [90, 180, 270])
    m = F_(circulo(g))
    return {"enunciado": enun("El arco naranjo indica el ángulo, medido desde el eje $x$ positivo en sentido antihorario.", m, ["¿Cuánto mide en grados?", "Exprésalo en radianes."]),
            "solucion": sol(f"${ro(f'{g}^\\circ')}$", f"${g}\\cdot\\dfrac{{\\pi}}{{180}}={ro(rad(g))}$"), "dificultad": "B"}


@plantilla("Longitud de arco con radianes", "Usa $s=r\\theta$ (con $\\theta$ en radianes) para calcular el arco.", habilidad="Resolver problemas")
def f01_arco(r, F_, dif):
    g = r.choice([30, 45, 60, 90, 120, 180])
    R = r.choice([2, 3, 4, 6, 10])
    m = F_(circulo(g, "Q"))
    s = F(g, 180) * R
    txt = (str(s.numerator) if s.denominator == 1 else f"\\dfrac{{{s.numerator}}}{{{s.denominator}}}") if s != 1 else ""
    return {"enunciado": enun(f"Una rueda de radio ${R}$ cm gira el ángulo marcado. ¿Qué longitud de arco recorre el punto $Q$? Da el valor exacto.", m),
            "solucion": f"$\\theta={rad(g)}$; $s={R}\\cdot{rad(g)}={ro((txt if txt not in ('1',) else '') + '\\pi')}$ cm", "dificultad": "M"}


@plantilla("Detecta el error: grados por radianes", "Explica el error en la conversión y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def f01_error(r, F_, dif):
    g = r.choice([60, 120, 135, 150, 210])
    m = F_(circulo(g))
    nom = r.choice(NOMBRES)
    mal = F(180, g)
    return {"enunciado": enun(f"{nom} convirtió el ángulo de ${g}^\\circ$ multiplicando por $\\dfrac{{180}}{{\\pi}}$ y obtuvo ${g}\\cdot\\dfrac{{180}}{{\\pi}}$.", m),
            "solucion": f"Para pasar de grados a radianes se multiplica por $\\dfrac{{\\pi}}{{180}}$: ${g}^\\circ={ro(rad(g))}$.", "dificultad": "M"}


# ================================================================== 02 · Circunferencia unitaria
@plantilla("Coordenadas del punto en la circunferencia unitaria", "Escribe las coordenadas del punto $P$ como $(\\cos\\theta,\\operatorname{sen}\\theta)$.", habilidad="Representar")
def f02_coord(r, F_, dif):
    g = r.choice(NOT)
    s, c = trig(g)
    m = F_(circulo(g))
    return {"enunciado": enun(f"El punto $P$ está en la circunferencia unitaria y el ángulo mide ${g}^\\circ$. ¿Cuáles son sus coordenadas exactas?", m),
            "solucion": f"$P=({ro(c)},\\,{ro(s)})$", "dificultad": "M"}


@plantilla("Signos según el cuadrante", "Usa la posición del punto para decidir los signos de seno y coseno.", habilidad="Argumentar")
def f02_signos(r, F_, dif):
    g = r.choice([20, 70, 110, 160, 200, 250, 290, 340])
    m = F_(circulo(g))
    q = cuadrante(g)
    sg = {"I": ("+", "+"), "II": ("+", "-"), "III": ("-", "-"), "IV": ("-", "+")}[q]
    return {"enunciado": enun("Observa el punto $P$ en la circunferencia unitaria.", m, ["¿En qué cuadrante está?", "¿Qué signo tienen $\\operatorname{sen}\\theta$ y $\\cos\\theta$?"]),
            "solucion": sol(ro(q), f"seno ${ro(sg[0])}$, coseno ${ro(sg[1])}$"), "dificultad": "B"}


@plantilla("Puntos simétricos en la circunferencia", "Relaciona las coordenadas de puntos simétricos de la circunferencia unitaria.", habilidad="Argumentar")
def f02_simetria(r, F_, dif):
    g = r.choice([30, 45, 60])
    s, c = trig(g)
    m = F_(circulo(g))
    return {"enunciado": enun(f"El punto $P$ corresponde a ${g}^\\circ$. Sin calculadora, escribe las coordenadas de los puntos de ${180 - g}^\\circ$, ${180 + g}^\\circ$ y ${360 - g}^\\circ$.", m),
            "solucion": f"$({neg(c)},{s})$, $({neg(c)},{neg(s)})$ y $({c},{neg(s)})$".replace("$(", "$\\ro{(").replace(")$", ")}$"), "dificultad": "A"}


# ================================================================== 03 · Valores notables y signos
@plantilla("Seno y coseno de un ángulo notable", "Usa el ángulo de referencia y el cuadrante para calcular los valores exactos.", habilidad="Resolver problemas")
def f03_valores(r, F_, dif):
    g = r.choice(NOT)
    s, c = trig(g)
    m = F_(circulo(g))
    ref = [g, 180 - g, g - 180, 360 - g][(g % 360) // 90]
    return {"enunciado": enun(f"Calcula $\\operatorname{{sen}}{g}^\\circ$ y $\\cos{g}^\\circ$.", m),
            "solucion": f"Ángulo de referencia ${ref}^\\circ$, cuadrante {cuadrante(g)}: $\\operatorname{{sen}}{g}^\\circ={ro(s)}$, $\\cos{g}^\\circ={ro(c)}$.", "dificultad": "M"}


@plantilla("Leer valores en la gráfica", "Lee en la gráfica el valor de la función en los puntos pedidos.", habilidad="Representar")
def f03_grafica(r, F_, dif):
    fn = r.choice(["sen", "cos"])
    m = F_(graf(1, 1, 0, fn))
    xs = [F(1, 2), 1, F(3, 2), 2]
    g = lambda t: round(math.sin(math.pi * t) if fn == "sen" else math.cos(math.pi * t))  # noqa: E731
    return {"enunciado": enun(f"La gráfica es la de $y={'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x$.", m, ["Lee el valor de la función en $\\dfrac{\\pi}{2}$, $\\pi$, $\\dfrac{3\\pi}{2}$ y $2\\pi$.",
            "¿En qué intervalo de $[0,2\\pi]$ la función es negativa?"]),
            "solucion": sol(", ".join(f"${ro(g(x))}$" for x in xs), f"${ro('(\\pi,2\\pi)' if fn == 'sen' else '(\\tfrac{\\pi}{2},\\tfrac{3\\pi}{2})')}$"), "dificultad": "B"}


@plantilla("Detecta el error: el signo en otro cuadrante", "Explica el error de signo y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def f03_error(r, F_, dif):
    g = r.choice([120, 135, 150, 210, 225, 240, 300, 315, 330])
    s, c = trig(g)
    m = F_(circulo(g))
    nom = r.choice(NOMBRES)
    mal = c.lstrip("-")
    if mal == c:
        return None
    return {"enunciado": enun(f"{nom} dice que $\\cos{g}^\\circ={mal}$, igual que el coseno de su ángulo de referencia.", m),
            "solucion": f"En el cuadrante {cuadrante(g)} el coseno es negativo (la abscisa de $P$ es negativa): $\\cos{g}^\\circ={ro(c)}$.", "dificultad": "M"}


# ================================================================== 04 y 05 · Gráficas de seno y coseno
def caracteristicas(fn):
    if fn == "sen":
        return "\\tfrac{\\pi}{2}", "\\tfrac{3\\pi}{2}", "0,\\ \\pi,\\ 2\\pi"
    return "0\\text{ y }2\\pi", "\\pi", "\\tfrac{\\pi}{2},\\ \\tfrac{3\\pi}{2}"


def plantillas_graf(fn, nombre):
    F_tex = "\\operatorname{sen}" if fn == "sen" else "\\cos "

    @plantilla(f"Características de la gráfica de {nombre}", "Lee en la gráfica el máximo, el mínimo, los ceros y el período.", habilidad="Representar")
    def caract(r, F_, dif):
        a = r.choice([1, 2, 3])
        m = F_(graf(a, 1, 0, fn))
        mx, mn, ceros = caracteristicas(fn)
        return {"enunciado": enun(f"La gráfica es la de ${fun(a, 1, 0, fn)}$ en $[0,2\\pi]$.", m, ["¿Cuál es el valor máximo y dónde se alcanza?", "¿Cuál es el mínimo y dónde?", "¿Dónde corta al eje $x$?"]),
                "solucion": sol(f"${ro(a)}$ en $x={ro(mx)}$", f"${ro(-a)}$ en $x={ro(mn)}$", f"$x={ro(ceros)}$"), "dificultad": "B"}

    @plantilla(f"Crecimiento de {nombre}", "Identifica en la gráfica dónde la función crece y dónde decrece.", habilidad="Representar")
    def crece(r, F_, dif):
        a = r.choice([1, 2, 3])
        m = F_(graf(a, 1, 0, fn))
        cr, de = (("(0,\\tfrac{\\pi}{2})\\cup(\\tfrac{3\\pi}{2},2\\pi)", "(\\tfrac{\\pi}{2},\\tfrac{3\\pi}{2})") if fn == "sen" else ("(\\pi,2\\pi)", "(0,\\pi)"))
        return {"enunciado": enun(f"Observa la gráfica de ${fun(a, 1, 0, fn)}$.", m, ["¿En qué intervalos de $[0,2\\pi]$ crece?", "¿En cuáles decrece?"]),
                "solucion": sol(f"${ro(cr)}$", f"${ro(de)}$"), "dificultad": "M"}

    @plantilla(f"Reconocer la gráfica de {nombre}", "Decide qué función está graficada y justifica con un punto.", habilidad="Argumentar")
    def reconocer(r, F_, dif):
        a = r.choice([1, -1])
        m = F_(graf(a, 1, 0, fn))
        ec = f"y={'-' if a < 0 else ''}{F_tex}x"
        p0 = (0, (0 if fn == "sen" else a))
        return {"enunciado": enun("¿Cuál de estas funciones está graficada: $y=\\operatorname{sen}x$, $y=\\cos x$, $y=-\\operatorname{sen}x$ o $y=-\\cos x$? Justifica con el valor en $x=0$ y en $x=\\tfrac{\\pi}{2}$.", m),
                "solucion": f"${ro(ec)}$: en $x=0$ vale ${p0[1]}$ y en $x=\\tfrac{{\\pi}}{{2}}$ vale ${(a if fn == 'sen' else 0)}$.", "dificultad": "M"}
    for f, nm in ((caract, "caract"), (crece, "crece"), (reconocer, "reconocer")):
        f.__name__ = f.__qualname__ = f"f_{fn}_{nm}"
    return [caract, crece, reconocer]


P04 = plantillas_graf("sen", "seno")
P05 = plantillas_graf("cos", "coseno")


# ================================================================== 06 · Amplitud
@plantilla("Amplitud desde la gráfica", "Lee la amplitud en la gráfica y escribe la función.", habilidad="Representar")
def f06_leer(r, F_, dif):
    a = r.choice([2, 3, F(1, 2), F(3, 2)])
    fn = r.choice(["sen", "cos"])
    m = F_(graf(float(a), 1, 0, fn))
    return {"enunciado": enun(f"La gráfica es de la forma $y=a\\,{'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x$ con $a>0$.", m, ["¿Cuál es la amplitud?", "Escribe la función."]),
            "solucion": sol(f"${ro(num(a))}$", f"${ro(fun(a, 1, 0, fn))}$"), "dificultad": "B"}


@plantilla("Comparar amplitudes", "Compara las dos gráficas e indica qué cambia y qué se mantiene.", habilidad="Argumentar")
def f06_comparar(r, F_, dif):
    a = r.choice([2, 3])
    fn = r.choice(["sen", "cos"])
    m = F_(plano_func([(1, 1, 0, fn, "azul"), (a, 1, 0, fn, "rojo", True)], 2).figura())
    return {"enunciado": enun(f"La curva continua es $y={'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x$ y la segmentada es ${fun(a, 1, 0, fn)}$.", m, ["¿Qué cambia entre las gráficas?", "¿Qué se mantiene?"]),
            "solucion": sol(f"la amplitud pasa de $1$ a ${ro(a)}$ (máximo ${a}$, mínimo $-{a}$)", f"{ro('el período y los ceros')}"), "dificultad": "M"}


@plantilla("Amplitud en un resorte", "Usa la amplitud para modelar la oscilación.", actividad="problema_rutinario", habilidad="Modelar")
def f06_resorte(r, F_, dif):
    a = r.choice([2, 3, 4, 5])
    m = F_(graf(a, 1, 0, "cos"))
    return {"enunciado": enun(f"La gráfica muestra la posición (cm) de una masa colgada de un resorte respecto de su punto de equilibrio, según el tiempo (s).", m,
            ["¿Cuál es la distancia máxima a la que se aleja del equilibrio?", "Escribe la función.", "¿Qué distancia recorre entre su punto más alto y el más bajo?"]),
            "solucion": sol(f"${ro(a)}$ cm", f"${ro(fun(a, 1, 0, 'cos'))}$", f"${ro(2 * a)}$ cm"), "dificultad": "M"}


# ================================================================== 07 · Período
@plantilla("Período desde la gráfica", "Lee el período en la gráfica y encuentra $b$.", habilidad="Representar")
def f07_leer(r, F_, dif):
    b = r.choice([2, 3, F(1, 2)])
    fn = r.choice(["sen", "cos"])
    m = F_(graf(1, b, 0, fn, xmax=4 if b < 1 else 2))
    return {"enunciado": enun(f"La gráfica es de la forma $y={'\\operatorname{sen}' if fn == 'sen' else '\\cos '}(bx)$ con $b>0$.", m, ["¿Cuál es el período?", "¿Cuánto vale $b$? Escribe la función."]),
            "solucion": sol(f"$T={ro(periodo(b))}$", f"$b=\\dfrac{{2\\pi}}{{T}}={ro(num(b))}$; ${ro(fun(1, b, 0, fn))}$"), "dificultad": "M"}


@plantilla("Comparar períodos", "Compara los períodos de las dos gráficas.", habilidad="Argumentar")
def f07_comparar(r, F_, dif):
    b = r.choice([2, 3])
    fn = r.choice(["sen", "cos"])
    m = F_(plano_func([(1, 1, 0, fn, "azul"), (1, b, 0, fn, "rojo", True)], 2).figura())
    return {"enunciado": enun(f"La curva continua es $y={'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x$ y la segmentada es ${fun(1, b, 0, fn)}$.", m, ["¿Cuántas oscilaciones completas hace cada una en $[0,2\\pi]$?", "¿Cuál es el período de la segmentada?"]),
            "solucion": sol(f"$1$ y ${ro(b)}$", f"$\\dfrac{{2\\pi}}{{{b}}}={ro(periodo(b))}$"), "dificultad": "M"}


@plantilla("Detecta el error: el período", "Explica el error al calcular el período y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def f07_error(r, F_, dif):
    b = r.choice([2, 4])
    m = F_(graf(1, b, 0, "sen"))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que el período de ${fun(1, b, 0, 'sen')}$ es ${b * 2}\\pi$, porque multiplicó $2\\pi$ por ${b}$.", m),
            "solucion": f"El período es $\\dfrac{{2\\pi}}{{b}}=\\dfrac{{2\\pi}}{{{b}}}={ro(periodo(b))}$: con $b>1$ la gráfica se comprime (se ve en la figura).", "dificultad": "M"}


# ================================================================== 08 · Desplazamiento vertical
@plantilla("Desplazamiento vertical desde la gráfica", "Lee el desplazamiento vertical y escribe la función.", habilidad="Representar")
def f08_leer(r, F_, dif):
    d = r.choice([1, 2, -1, -2])
    a = r.choice([1, 2])
    fn = r.choice(["sen", "cos"])
    m = F_(graf(a, 1, d, fn))
    return {"enunciado": enun(f"La gráfica es de la forma $y=a\\,{'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x+d$ con $a>0$.", m, ["¿Cuáles son el máximo y el mínimo?", "Calcula $d$ y $a$ y escribe la función."]),
            "solucion": sol(f"máximo ${ro(a + d)}$, mínimo ${ro(d - a)}$", f"$d=\\dfrac{{{a + d}+({d - a})}}{{2}}={d}$, $a={a}$: ${ro(fun(a, 1, d, fn))}$"), "dificultad": "M"}


@plantilla("Recorrido con desplazamiento", "Determina el recorrido de la función con la gráfica.", habilidad="Resolver problemas")
def f08_recorrido(r, F_, dif):
    d = r.choice([1, 2, 3, -1])
    a = r.choice([1, 2])
    fn = r.choice(["sen", "cos"])
    m = F_(graf(a, 1, d, fn))
    return {"enunciado": enun(f"La gráfica corresponde a ${fun(a, 1, d, fn)}$.", m, ["¿Cuál es su recorrido?", "¿Corta al eje $x$? Explica."]),
            "solucion": sol(f"${ro(f'[{d - a},{d + a}]')}$", ro("sí") + " (el recorrido incluye el $0$)" if d - a <= 0 <= d + a else ro("no") + " (el recorrido no incluye el $0$)"),
            "dificultad": "M"}


@plantilla("Comparar con la curva base", "Describe la transformación que lleva la curva continua a la segmentada.", habilidad="Argumentar")
def f08_comparar(r, F_, dif):
    d = r.choice([1, 2, -1, -2])
    fn = r.choice(["sen", "cos"])
    m = F_(plano_func([(1, 1, 0, fn, "azul"), (1, 1, d, fn, "rojo", True)], 2).figura())
    return {"enunciado": enun(f"La curva continua es $y={'\\operatorname{sen}' if fn == 'sen' else '\\cos '}x$. ¿Qué transformación la lleva a la segmentada? Escribe la función de la segmentada.", m),
            "solucion": f"Un desplazamiento vertical de ${abs(d)}$ unidades hacia {'arriba' if d > 0 else 'abajo'}: ${ro(fun(1, 1, d, fn))}$.", "dificultad": "M"}


# ================================================================== 09 · Modelos de fenómenos periódicos
@plantilla("Rueda de la fortuna", "Interpreta el modelo periódico con la gráfica.", actividad="problema_rutinario", habilidad="Modelar")
def f09_rueda(r, F_, dif):
    R, c = r.choice([(10, 12), (15, 17), (20, 22), (8, 10)])
    T = r.choice([4, 8, 10])
    P = A.Plano((0, 2 * T), (0, c + R + 4), ux=5.0 / (2 * T), uy=3.2 / (c + R + 4), paso=(T / 4, 2 if c + R < 30 else 5), marcas=(T / 2, 4 if c + R < 30 else 10), titulos=("$t$ (min)", "$h$ (m)"))
    P.curva(lambda t: c - R * math.cos(2 * math.pi * t / T), color="azul")
    m = F_(P.figura())
    return {"enunciado": enun("La gráfica muestra la altura de una cabina de una rueda de la fortuna según el tiempo.", m, ["¿Cuál es la altura máxima y la mínima?", "¿Cuánto demora una vuelta?",
            "¿Cuál es el radio de la rueda y a qué altura está su centro?"]),
            "solucion": sol(f"${ro(c + R)}$ m y ${ro(c - R)}$ m", f"${ro(T)}$ min", f"radio ${ro(R)}$ m, centro a ${ro(c)}$ m"), "dificultad": "M"}


@plantilla("Marea en un puerto", "Lee en la gráfica los datos del modelo de la marea.", actividad="problema_rutinario", habilidad="Modelar")
def f09_marea(r, F_, dif):
    a, d = r.choice([(1, 3), (2, 4), (1.5, 3)])
    T = 12
    P = A.Plano((0, 24), (0, d + a + 1), ux=5.0 / 24, uy=3.0 / (d + a + 1), paso=(3, 1), marcas=(6, 1), titulos=("hora", "nivel (m)"))
    P.curva(lambda t: d + a * math.sin(2 * math.pi * t / T), color="azul")
    m = F_(P.figura())
    D = lambda v: str(v).replace(".0", "").replace(".", "{,}")  # noqa: E731
    return {"enunciado": enun("La gráfica muestra el nivel del agua de un puerto durante un día.", m, ["¿Cada cuántas horas se repite la marea alta?", "¿Cuál es el nivel medio y la amplitud?",
            "¿A qué horas hay marea baja?"]),
            "solucion": sol(f"cada ${ro(12)}$ h", f"medio ${ro(D(d))}$ m, amplitud ${ro(D(a))}$ m", f"a las ${ro('9')}$ y a las ${ro('21')}$ h"), "dificultad": "M"}


@plantilla("Temperatura a lo largo del año", "Construye el modelo sinusoidal con los datos de la gráfica.", actividad="problema_no_rutinario", habilidad="Modelar")
def f09_temp(r, F_, dif):
    a, d = r.choice([(6, 14), (8, 12), (5, 15)])
    P = A.Plano((0, 12), (0, a + d + 4), ux=5.0 / 12, uy=3.0 / (a + d + 4), paso=(1, 2), marcas=(3, 4), titulos=("mes", "°C"))
    P.curva(lambda t: d + a * math.cos(2 * math.pi * t / 12), color="azul")
    m = F_(P.figura())
    return {"enunciado": enun("La gráfica modela la temperatura media mensual de una ciudad ($t=0$: enero).", m, ["¿Cuáles son la temperatura máxima y la mínima?",
            "Encuentra $a$, $d$ y el período, y escribe un modelo de la forma $T(t)=a\\cos(bt)+d$."]),
            "solucion": sol(f"${ro(a + d)}$ °C y ${ro(d - a)}$ °C", f"$a={a}$, $d={d}$, período $12$, $b=\\dfrac{{2\\pi}}{{12}}=\\dfrac{{\\pi}}{{6}}$: ${ro(f'T(t)={a}\\cos\\left(\\tfrac{{\\pi}}{{6}}t\\right)+{d}')}$"),
            "dificultad": "A"}


PLANTILLAS = {
    "01": [f01_marcado, f01_arco, f01_error],
    "02": [f02_coord, f02_signos, f02_simetria],
    "03": [f03_valores, f03_grafica, f03_error],
    "04": P04,
    "05": P05,
    "06": [f06_leer, f06_comparar, f06_resorte],
    "07": [f07_leer, f07_comparar, f07_error],
    "08": [f08_leer, f08_recorrido, f08_comparar],
    "09": [f09_rueda, f09_marea, f09_temp],
}
