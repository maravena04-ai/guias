"""nuevo_4m_ftrig.py · Contenido nuevo 4M-GEO-FTRIG: funciones seno y coseno (OA 3 de 4° medio, parte trigonométrica).

Etapa 6 de la auditoría (07-12-2026): la casilla de trigonometría de 4° medio no tenía contenido. OA 3 de 4° medio
(Bases Curriculares 2019, Formación General): construir modelos de situaciones o fenómenos de crecimiento,
decrecimiento y periódicos que involucren funciones potencias de exponente entero y trigonométricas sen(x) y cos(x),
de forma manuscrita, con uso de herramientas tecnológicas y promoviendo la búsqueda, selección, contrastación y
verificación de información en ambientes digitales y redes sociales. La parte de potencias ya está en 4M-ALG-POT.

Las respuestas y las figuras se calculan aquí (figuras/4M-GEO-FTRIG-Fnnn.tex); todo queda pendiente de revisión.
Uso: python3 herramientas/fabricas/contenidos_nuevos/nuevo_4m_ftrig.py && python3 herramientas/figuras_svg.py 4M-GEO-FTRIG-F
"""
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
import glob
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alg_graficos as A  # noqa: E402
from nuevos_base import RAIZ, Contenido, marcar_progresion, num  # noqa: E402

COD = "4M-GEO-FTRIG"
C = Contenido(COD, "contenido/geometria/4M/funciones_trigonometricas", "geometria", semilla=43)
R = C.rnd
SEN, COS = "\\operatorname{sen}", "\\cos"

SUB = ["Grados y radianes", "Circunferencia unitaria", "Valores notables y signos", "Gráfica de la función seno",
       "Gráfica de la función coseno", "Amplitud", "Período", "Desplazamiento vertical", "Modelos de fenómenos periódicos"]

# ------------------------------------------------------------------ figuras
for f in rutas.figuras(".tex", COD, f"{COD}-F*") + rutas.figuras(".svg", COD, f"{COD}-F*"):
    os.remove(f)
NFIG = [0]


def guardar_fig(tikz):
    NFIG[0] += 1
    k = f"{COD}-F{NFIG[0]:03d}"
    with open(rutas.figura(k, ".tex", crear=True), "w", encoding="utf-8") as fh:
        fh.write("\\begin{center}" + tikz + "\\end{center}\n")
    return k


def fig(tikz):
    return f"[[fig:{guardar_fig(tikz)}]]"


def pif(v):
    """Número del eje x en unidades de pi: 0,5 -> pi/2."""
    q = F(v).limit_denominator(6)
    if q == 0:
        return "0"
    n, d = q.numerator, q.denominator
    s = ("" if abs(n) == 1 else str(abs(n))) + "\\pi"
    s = s if d == 1 else f"\\frac{{{s}}}{{{d}}}"
    return ("-" if n < 0 else "") + s


def plano_func(curvas, xmax=2, ymin=None, ymax=None, ancho=4.6):
    """curvas: [(a, b, d, 'sen'|'cos', color)]. Eje x en unidades de pi."""
    hi = max(d + abs(a) for a, b, d, _, _ in curvas)
    lo = min(d - abs(a) for a, b, d, _, _ in curvas)
    y0 = ymin if ymin is not None else min(-1, math.floor(lo) - 1)
    y1 = ymax if ymax is not None else max(1, math.ceil(hi) + 1)
    uy = min(0.55, 3.2 / (y1 - y0))
    paso_x = 0.25 if xmax <= 2 else 0.5
    P = A.Plano((0, xmax), (y0, y1), ux=ancho / xmax, uy=uy, paso=(paso_x, 1), marcas=(0.5 if xmax <= 2 else 1, 1 if y1 - y0 <= 8 else 2),
                xfmt=pif, xabajo=True)
    for a, b, d, fn, col in curvas:
        g = math.sin if fn == "sen" else math.cos
        P.curva(lambda t, a=a, b=b, d=d, g=g: a * g(b * math.pi * t) + d, color=col)
    return P


def fig_func(a, b=1, d=0, fn="sen", xmax=None):
    xmax = xmax or min(4, max(2, 2 / b))
    return fig(plano_func([(a, b, d, fn, "azul")], xmax).figura())


def fig_circulo(grados, rotulo="P", referencia=False):
    r = 1.6
    t = math.radians(grados)
    x, y = r * math.cos(t), r * math.sin(t)
    L = ["\\begin{tikzpicture}[scale=1, font=\\scriptsize]",
         f"\\draw[-{{Latex[length=1.6mm]}}, thin] (-2.1,0) -- (2.2,0) node[right] {{$x$}};",
         f"\\draw[-{{Latex[length=1.6mm]}}, thin] (0,-2.1) -- (0,2.2) node[above] {{$y$}};",
         f"\\draw[azul, line width=1pt] (0,0) circle ({r});",
         f"\\node[below right, inner sep=1.5pt] at ({r},0) {{$1$}};",
         f"\\node[above left, inner sep=1.5pt] at (0,{r}) {{$1$}};",
         f"\\draw[tinta, thick] (0,0) -- ({x:.3f},{y:.3f});",
         f"\\draw[gris, dashed, thin] ({x:.3f},{y:.3f}) -- ({x:.3f},0);",
         f"\\draw[naranjo, thick, ->] (0.5,0) arc (0:{grados}:0.5);",
         f"\\fill[tinta] ({x:.3f},{y:.3f}) circle (2pt);"]
    ax, ay = (1 if x >= 0 else -1), (1 if y >= 0 else -1)
    L.append(f"\\node[{'above' if ay > 0 else 'below'} {'right' if ax > 0 else 'left'}, inner sep=1.5pt] at ({x:.3f},{y:.3f}) {{${rotulo}$}};")
    if referencia:
        L.append(f"\\node[naranjo] at ({0.8 * math.cos(t / 2):.3f},{0.8 * math.sin(t / 2):.3f}) {{$\\theta$}};")
    L.append("\\end{tikzpicture}")
    return "\n".join(L)


# ------------------------------------------------------------------ valores exactos
VAL = {0: ("0", "1"), 30: ("\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}"), 45: ("\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}"),
       60: ("\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}"), 90: ("1", "0")}


def neg(s):
    return "0" if s == "0" else (s[1:] if s.startswith("-") else "-" + s)


def trig(g):
    """(sen, cos) exactos de un ángulo notable en grados."""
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
    g %= 360
    return {0: "I", 1: "II", 2: "III", 3: "IV"}[g // 90]


def fun(a, b=1, d=0, fn="sen"):
    """y = a·sen(bx) + d en TeX."""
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
    q = F(2) / F(b)
    return pif(float(q)).replace("\\frac", "\\dfrac")


# =================================================================== ejercicios
NOT = [30, 45, 60, 90, 120, 135, 150, 180, 210, 225, 240, 270, 300, 315, 330, 360]


def s1():
    gs = [90, 180, 60, 45, 30, 270, 120, 135, 210, 300, 330, 225]
    for k, g in enumerate(gs):
        C.ej(1, "practica", "B" if k < 5 else "M", "Expresa el ángulo en radianes; simplifica la fracción.",
             f"${g}^\\circ$", f"${g}\\cdot\\dfrac{{\\pi}}{{180}}=\\ro{{{rad(g)}}}$", "Resolver problemas")
    for k, g in enumerate([180, 90, 60, 150, 240, 315]):
        C.ej(1, "practica", "B" if k < 3 else "M", "Expresa el ángulo en grados sexagesimales.",
             f"${rad(g)}$ rad", f"${rad(g)}\\cdot\\dfrac{{180^\\circ}}{{\\pi}}=\\ro{{{g}^\\circ}}$", "Resolver problemas")
    C.ej(1, "practica", "M", "Expresa el ángulo en radianes con dos decimales, usando $\\pi\\approx3{,}14$.",
         "$1$ vuelta y media", "$1{,}5\\cdot2\\pi=3\\pi\\approx\\ro{9{,}42}$ rad", "Resolver problemas")
    C.ej(1, "detecta_el_error", "A", "Revisa la conversión, indica el error y corrígela.",
         "Para pasar $120^\\circ$ a radianes, Felipe calculó $120\\cdot\\dfrac{180}{\\pi}$.",
         "Multiplicó por el factor invertido. Se multiplica por $\\dfrac{\\pi}{180}$: $120^\\circ=\\ro{\\dfrac{2\\pi}{3}}$.", "Argumentar")
    C.ej(1, "problema_no_rutinario", "A", "Responde y justifica con un cálculo.",
         "¿Cuántos grados mide, aproximadamente, un ángulo de $1$ radián?", "$1\\cdot\\dfrac{180^\\circ}{\\pi}\\approx\\ro{57{,}3^\\circ}$", "Argumentar")


def s2():
    for k, g in enumerate([90, 180, 270, 0, 30, 60, 45, 120, 210, 315]):
        s, c = trig(g)
        C.ej(2, "practica", "B" if k < 4 else "M", "Escribe las coordenadas del punto de la circunferencia unitaria asociado al ángulo.",
             f"$\\theta={rad(g)}$" if g else "$\\theta=0$", f"$P=(\\cos\\theta;\\,{SEN}\\theta)=\\ro{{\\left({c};\\,{s}\\right)}}$", "Representar")
    for g in (135, 240):
        C.ej(2, "practica", "M", "Indica en qué cuadrante está el punto asociado al ángulo y los signos de sus coordenadas.",
             f"$\\theta={rad(g)}$", f"Cuadrante \\ro{{{cuadrante(g)}}}: $\\cos\\theta{'<' if trig(g)[1].startswith('-') else '>'}0$ y "
                                    f"${SEN}\\theta{'<' if trig(g)[0].startswith('-') else '>'}0$.", "Representar")
    C.ej(2, "representacion", "A", "Encuentra un ángulo entre $0$ y $2\\pi$ cuyo punto en la circunferencia unitaria sea el indicado.",
         "$P=\\left(-\\dfrac{1}{2};\\,\\dfrac{\\sqrt{3}}{2}\\right)$", f"$\\cos\\theta=-\\dfrac{{1}}{{2}}$ y ${SEN}\\theta>0$: $\\theta=\\ro{{\\dfrac{{2\\pi}}{{3}}}}$.",
         "Representar")
    C.ej(2, "problema_no_rutinario", "A", "Explica por qué la igualdad se cumple para todo ángulo.",
         f"${SEN}^2\\theta+\\cos^2\\theta=1$",
         "El punto $(\\cos\\theta;\\,\\operatorname{sen}\\theta)$ está a distancia $1$ del origen; por el teorema de Pitágoras, \\ro{$\\cos^2\\theta+\\operatorname{sen}^2\\theta=1$}.",
         "Argumentar")


def s3():
    for k, g in enumerate([30, 60, 45, 90, 150, 210, 240, 300, 135, 330, 225, 120]):
        s, c = trig(g)
        fn = "sen" if k % 2 == 0 else "cos"
        C.ej(3, "practica", "B" if k < 4 else "M", "Calcula el valor exacto usando el ángulo de referencia y el signo del cuadrante.",
             f"${SEN if fn == 'sen' else COS}\\left({rad(g)}\\right)$", f"$\\ro{{{s if fn == 'sen' else c}}}$", "Resolver problemas")
    for g, fn in ((300, "sen"), (135, "cos")):
        s, c = trig(g)
        C.ej(3, "practica", "M", "Indica el signo del valor sin calcularlo y justifica con el cuadrante.",
             f"${SEN if fn == 'sen' else COS}\\left({rad(g)}\\right)$",
             f"El ángulo está en el cuadrante {cuadrante(g)}: el valor es \\ro{{{'negativo' if (s if fn == 'sen' else c).startswith('-') else 'positivo'}}}.",
             "Argumentar")
    C.ej(3, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         f"Antonia escribió $\\cos\\left(\\dfrac{{2\\pi}}{{3}}\\right)=\\dfrac{{1}}{{2}}$.",
         "El ángulo está en el cuadrante II, donde el coseno es negativo: $\\cos\\left(\\dfrac{2\\pi}{3}\\right)=\\ro{-\\dfrac{1}{2}}$.", "Argumentar")
    C.ej(3, "practica", "A", "Calcula el valor exacto de la expresión.",
         f"${SEN}\\left(\\dfrac{{\\pi}}{{6}}\\right)+\\cos\\left(\\dfrac{{\\pi}}{{3}}\\right)$", "$\\dfrac{1}{2}+\\dfrac{1}{2}=\\ro{1}$", "Resolver problemas")


def s4_s5(n, fn):
    F_ = SEN if fn == "sen" else COS
    g = math.sin if fn == "sen" else math.cos
    for k, x in enumerate([0, 90, 180, 270, 360]):
        s, c = trig(x)
        C.ej(n, "practica", "B", f"Calcula el valor de la función en el punto indicado.", f"$f(x)={F_} x$, con $x={rad(x)}$",
             f"$f\\left({rad(x)}\\right)=\\ro{{{(s if fn == 'sen' else c)}}}$", "Resolver problemas")
    preg = [("¿Cuál es el valor máximo de la función y en qué valor de $x$ entre $0$ y $2\\pi$ se alcanza?",
             "Máximo $\\ro{1}$, en $x=\\ro{\\dfrac{\\pi}{2}}$." if fn == "sen" else "Máximo $\\ro{1}$, en $x=\\ro{0}$ y en $x=\\ro{2\\pi}$."),
            ("¿Cuál es el valor mínimo de la función y en qué valor de $x$ entre $0$ y $2\\pi$ se alcanza?",
             "Mínimo $\\ro{-1}$, en $x=\\ro{\\dfrac{3\\pi}{2}}$." if fn == "sen" else "Mínimo $\\ro{-1}$, en $x=\\ro{\\pi}$."),
            ("¿En qué valores de $x$ entre $0$ y $2\\pi$ la función vale $0$?",
             "$x=\\ro{0,\\ \\pi\\ \\text{y}\\ 2\\pi}$." if fn == "sen" else "$x=\\ro{\\dfrac{\\pi}{2}\\ \\text{y}\\ \\dfrac{3\\pi}{2}}$."),
            ("¿En qué intervalo entre $0$ y $2\\pi$ la función es creciente?",
             "En $\\ro{\\left[0,\\dfrac{\\pi}{2}\\right]}$ y en $\\ro{\\left[\\dfrac{3\\pi}{2},2\\pi\\right]}$." if fn == "sen" else "En $\\ro{[\\pi,2\\pi]}$."),
            ("¿Cuál es el dominio y el recorrido de la función?", "Dominio $\\ro{\\mathbb{R}}$; recorrido $\\ro{[-1,1]}$.")]
    for k, (p, s) in enumerate(preg):
        C.ej(n, "practica", "M", "Responde usando la gráfica de la función; dibújala si es necesario.", f"$f(x)={F_} x$. {p}", s, "Representar")
    C.ej(n, "representacion", "M", "Completa la tabla de valores de la función con valores aproximados a la décima y esboza la gráfica entre $0$ y $2\\pi$.",
         f"$f(x)={F_} x$ para $x=0,\\ \\dfrac{{\\pi}}{{4}},\\ \\dfrac{{\\pi}}{{2}},\\ \\dfrac{{3\\pi}}{{4}},\\ \\pi$",
         "Valores: $" + ";\\ ".join(num(round(g(math.radians(x)), 1)) for x in (0, 45, 90, 135, 180)) + "$." , "Representar")
    C.ej(n, "problema_no_rutinario", "A", "Responde y justifica usando el período de la función.",
         f"Si $f(x)={F_} x$ y $f(a)=0{{,}}6$, ¿cuánto vale $f(a+2\\pi)$?", "La función se repite cada $2\\pi$: $f(a+2\\pi)=\\ro{0{,}6}$.", "Argumentar")
    if fn == "sen":
        C.ej(n, "detecta_el_error", "A", "Revisa la afirmación y corrígela si es necesario.",
             "Ignacio dice que la gráfica de $y=\\operatorname{sen}x$ pasa por el punto $\\left(\\dfrac{\\pi}{2};\\,0\\right)$.",
             "Es falsa: $\\operatorname{sen}\\dfrac{\\pi}{2}=1$. El punto es $\\ro{\\left(\\dfrac{\\pi}{2};\\,1\\right)}$.", "Argumentar")
    else:
        C.ej(n, "problema_no_rutinario", "A", "Explica la relación entre las gráficas y verifícala en un punto.",
             "¿Qué relación hay entre las gráficas de $y=\\cos x$ y $y=\\operatorname{sen}x$?",
             "La gráfica del coseno es la del seno \\ro{trasladada $\\dfrac{\\pi}{2}$ hacia la izquierda}: $\\cos 0=\\operatorname{sen}\\dfrac{\\pi}{2}=1$.", "Argumentar")


def s6():
    casos = [2, 3, 5, 4, -2, 0.5, -3, 1.5, 6, -1]
    for k, a in enumerate(casos):
        fn = "sen" if k % 2 == 0 else "cos"
        A_ = abs(a)
        C.ej(6, "practica", "B" if k < 4 else "M", "Indica la amplitud, el valor máximo y el valor mínimo de la función.",
             f"${fun(a, 1, 0, fn)}$", f"Amplitud $\\ro{{{num(A_)}}}$; máximo $\\ro{{{num(A_)}}}$; mínimo $\\ro{{{num(-A_)}}}$.", "Resolver problemas")
    C.ej(6, "practica", "M", "Escribe el recorrido de la función.", f"${fun(4, 1, 0, 'sen')}$", "$\\ro{[-4,4]}$", "Resolver problemas")
    C.ej(6, "problema_no_rutinario", "A", "Escribe una función de la forma $y=a\\operatorname{sen}x$ con $a>0$ que cumpla la condición y justifica.",
         "Su valor máximo es $7$.", "$\\ro{y=7\\operatorname{sen}x}$: la amplitud es el valor máximo.", "Argumentar")
    C.ej(6, "detecta_el_error", "A", "Revisa la afirmación y corrígela si es necesario.",
         "Josefa dice que la amplitud de $y=-3\\cos x$ es $-3$.", "La amplitud es una distancia: es $|-3|=\\ro{3}$. El signo solo refleja la gráfica.", "Argumentar")


def s7():
    casos = [2, 3, 4, F(1, 2), 6, F(1, 3), F(2, 3), F(3, 2)]
    for k, b in enumerate(casos):
        fn = "sen" if k % 2 == 0 else "cos"
        C.ej(7, "practica", "B" if k < 3 else "M", "Calcula el período de la función.", f"${fun(1, b, 0, fn)}$",
             f"$T=\\dfrac{{2\\pi}}{{{num(b) if F(b).denominator == 1 else frac_tex(b)}}}=\\ro{{{periodo(b)}}}$", "Resolver problemas")
    for T, b in ((F(1), 2), (F(4), F(1, 2)), (F(2, 3), 3)):
        C.ej(7, "practica", "M", "Encuentra el valor positivo de $b$ para que $y=\\operatorname{sen}(bx)$ tenga el período indicado.",
             f"$T={pif(float(T)).replace(chr(92) + 'frac', chr(92) + 'dfrac')}$",
             f"$b=\\dfrac{{2\\pi}}{{T}}=\\ro{{{num(b) if F(b).denominator == 1 else frac_tex(b)}}}$", "Resolver problemas")
    C.ej(7, "problema_no_rutinario", "A", "Responde y justifica.", "¿Cuántos ciclos completos tiene $y=\\operatorname{sen}(3x)$ entre $0$ y $2\\pi$?",
         "Período $\\dfrac{2\\pi}{3}$: en $2\\pi$ caben \\ro{$3$ ciclos}.", "Argumentar")
    C.ej(7, "detecta_el_error", "A", "Revisa el cálculo y corrígelo.", "Martina dice que el período de $y=\\cos(4x)$ es $8\\pi$.",
         "Multiplicó en vez de dividir: $T=\\dfrac{2\\pi}{4}=\\ro{\\dfrac{\\pi}{2}}$.", "Argumentar")


def frac_tex(q):
    q = F(q)
    return f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def s8():
    casos = [(1, 2), (1, -1), (2, 3), (3, -1), (2, 1), (4, 5), (1, -3), (5, 2)]
    for k, (a, d) in enumerate(casos):
        fn = "sen" if k % 2 == 0 else "cos"
        C.ej(8, "practica", "B" if k < 3 else "M", "Indica el valor máximo, el valor mínimo y el recorrido de la función.",
             f"${fun(a, 1, d, fn)}$", f"Máximo $\\ro{{{d + a}}}$; mínimo $\\ro{{{d - a}}}$; recorrido $\\ro{{[{d - a},{d + a}]}}$.", "Resolver problemas")
    for a, b, d in ((2, 2, 1), (3, F(1, 2), 4), (1, 3, -2)):
        C.ej(8, "practica", "A", "Indica la amplitud, el período, el valor máximo y el valor mínimo de la función.",
             f"${fun(a, b, d, 'sen')}$", f"Amplitud $\\ro{{{a}}}$; período $\\ro{{{periodo(b)}}}$; máximo $\\ro{{{d + a}}}$; mínimo $\\ro{{{d - a}}}$.", "Resolver problemas")
    C.ej(8, "problema_no_rutinario", "A", "Escribe la función de la forma $y=a\\operatorname{sen}x+d$ ($a>0$) con el máximo y el mínimo dados.",
         "Máximo $9$ y mínimo $3$.", "$d=\\dfrac{9+3}{2}=6$ y $a=\\dfrac{9-3}{2}=3$: $\\ro{y=3\\operatorname{sen}x+6}$.", "Modelar")
    C.ej(8, "problema_no_rutinario", "A", "Escribe la función de la forma $y=a\\cos x+d$ ($a>0$) con el máximo y el mínimo dados.",
         "Máximo $5$ y mínimo $-1$.", "$d=2$ y $a=3$: $\\ro{y=3\\cos x+2}$.", "Modelar")


MODELOS = [
    ("M", "La altura (en m) de una cabina de una rueda de la fortuna es $h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)$, con $t$ en minutos. "
          "¿Cuál es la altura máxima y la mínima?", "Máxima $12+10=\\ro{22}$ m; mínima $12-10=\\ro{2}$ m."),
    ("M", "Con el modelo $h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)$, ¿cuánto demora la rueda en dar una vuelta?",
     "Período $\\dfrac{2\\pi}{\\pi/15}=\\ro{30}$ minutos."),
    ("M", "La altura del mar en un puerto es $h(t)=2+1{,}5\\operatorname{sen}\\left(\\dfrac{\\pi t}{6}\\right)$ metros, con $t$ en horas. "
          "¿Cada cuántas horas se repite la marea?", "Período $\\dfrac{2\\pi}{\\pi/6}=\\ro{12}$ horas."),
    ("B", "Con el modelo de la marea $h(t)=2+1{,}5\\operatorname{sen}\\left(\\dfrac{\\pi t}{6}\\right)$, ¿cuál es la altura en $t=3$?",
     "$h(3)=2+1{,}5\\operatorname{sen}\\dfrac{\\pi}{2}=\\ro{3{,}5}$ m."),
    ("B", "Con el modelo $h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)$, ¿a qué altura está la cabina al comenzar ($t=0$)?",
     "$h(0)=12-10\\cos0=\\ro{2}$ m."),
    ("A", "La temperatura de una ciudad varía entre $8\\,^\\circ$C y $22\\,^\\circ$C con un período de $24$ horas. Escribe un modelo "
          "$T(t)=a\\operatorname{sen}(bt)+d$.", "$d=15$, $a=7$, $b=\\dfrac{2\\pi}{24}=\\dfrac{\\pi}{12}$: $\\ro{T(t)=7\\operatorname{sen}\\left(\\dfrac{\\pi t}{12}\\right)+15}$."),
    ("A", "Un péndulo se aleja de su posición de equilibrio según $d(t)=8\\operatorname{sen}(\\pi t)$ cm, con $t$ en segundos. "
          "¿Cuál es la mayor distancia que alcanza y cada cuánto se repite el movimiento?", "Mayor distancia $\\ro{8}$ cm; período $\\dfrac{2\\pi}{\\pi}=\\ro{2}$ s."),
    ("A", "Una noticia en redes sociales afirma que la marea del modelo $h(t)=2+1{,}5\\operatorname{sen}\\left(\\dfrac{\\pi t}{6}\\right)$ llega a $4$ m. "
          "¿Es verdad? Justifica con el modelo.", "Es falso: el máximo del modelo es $2+1{,}5=\\ro{3{,}5}$ m."),
]


def s9():
    for d, e, s in MODELOS:
        C.ej(9, "problema_rutinario" if d != "A" else "problema_no_rutinario", d,
             "Usa el modelo para responder; muestra el cálculo.", e, s, "Modelar")


s1(); s2(); s3(); s4_s5(4, "sen"); s4_s5(5, "cos"); s6(); s7(); s8(); s9()


# =================================================================== ítems
def unico(op):
    return len(set(op)) == len(op)


def items():
    # 1 radianes (sin figura)
    for g, d in ((60, "B"), (135, "M"), (240, "M")):
        C.sm(1, d, f"¿Cuánto mide en radianes un ángulo de ${g}^\\circ$?", f"${rad(g)}$",
             [(f"${rad(g // 2)}$", "divide por $360$ en vez de por $180$"), (f"${rad(180 - g if g < 180 else g - 180)}$", "toma el ángulo suplementario"),
              (f"${g}\\pi$", "multiplica por $\\pi$ sin dividir por $180$")], "Resolver problemas", f"${g}\\cdot\\dfrac{{\\pi}}{{180}}={rad(g)}$.")
    C.sm(1, "B", "¿Cuántos grados mide un ángulo de $\\dfrac{3\\pi}{2}$ radianes?", "$270^\\circ$",
         [("$135^\\circ$", "usa $\\pi=90^\\circ$"), ("$540^\\circ$", "usa $\\pi=360^\\circ$"), ("$4{,}71^\\circ$", "calcula el valor decimal sin convertir a grados")],
         "Resolver problemas", "$\\dfrac{3\\pi}{2}\\cdot\\dfrac{180^\\circ}{\\pi}=270^\\circ$.")
    # 2 circunferencia unitaria
    for g, d in ((150, "M"), (300, "M")):
        s, c = trig(g)
        C.sm(2, d, f"En la circunferencia unitaria, ¿cuáles son las coordenadas del punto $P$ asociado al ángulo $\\theta={rad(g)}$?\\\\{fig(fig_circulo(g))}",
             f"$\\left({c};\\,{s}\\right)$",
             [(f"$\\left({s};\\,{c}\\right)$", "intercambia el seno y el coseno"), (f"$\\left({neg(c)};\\,{s}\\right)$", "se equivoca en el signo de la abscisa"),
              (f"$\\left({c};\\,{neg(s)}\\right)$", "se equivoca en el signo de la ordenada")], "Representar",
             f"$P=(\\cos\\theta;\\,{SEN}\\theta)$; el ángulo está en el cuadrante {cuadrante(g)}.")
    C.sm(2, "B", f"El punto $P$ de la figura está en la circunferencia unitaria. ¿Qué representa su ordenada?\\\\{fig(fig_circulo(50, referencia=True))}",
         f"${SEN}\\theta$", [("$\\cos\\theta$", "confunde la abscisa con la ordenada"), ("$\\tan\\theta$", "confunde el seno con la tangente"),
                            ("$\\theta$", "cree que la ordenada es el ángulo")], "Representar",
         "En la circunferencia unitaria, $P=(\\cos\\theta;\\,\\operatorname{sen}\\theta)$: la ordenada es el seno.")
    C.sm(2, "M", "¿En qué cuadrante está el punto asociado a un ángulo $\\theta$ si $\\operatorname{sen}\\theta<0$ y $\\cos\\theta>0$?", "IV",
         [("II", "invierte los signos de las coordenadas"), ("III", "cree que ambas son negativas"), ("I", "olvida el signo del seno")], "Representar",
         "Abscisa (coseno) positiva y ordenada (seno) negativa: cuadrante IV.")
    # 3 valores notables
    for g, fn, d in ((30, "sen", "B"), (120, "cos", "M"), (210, "sen", "M"), (330, "cos", "A")):
        s, c = trig(g)
        ok = s if fn == "sen" else c
        otro = c if fn == "sen" else s
        F_ = SEN if fn == "sen" else COS
        ops = [ok, neg(ok), otro, neg(otro)] if otro not in (ok, neg(ok)) else [ok, neg(ok), "1", "0"]
        C.sm(3, d, f"¿Cuál es el valor exacto de ${F_}\\left({rad(g)}\\right)$?", f"${ok}$",
             [(f"${ops[1]}$", "se equivoca en el signo del cuadrante"), (f"${ops[2]}$", "confunde el seno con el coseno del ángulo de referencia"),
              (f"${ops[3]}$", "confunde la función y además el signo")], "Resolver problemas",
             f"El ángulo de referencia de ${rad(g)}$ está en el cuadrante {cuadrante(g)}; el valor es ${ok}$.")
    # 4 seno
    C.sm(4, "B", f"¿Cuál de las funciones tiene la gráfica de la figura?\\\\{fig_func(1)}", f"${fun(1)}$",
         [(f"${fun(1, 1, 0, 'cos')}$", "no revisa el valor en $x=0$"), (f"${fun(-1)}$", "no ve que la curva sube al comenzar"),
          (f"${fun(2)}$", "lee mal el valor máximo")], "Representar", "La curva pasa por $(0;\\,0)$, sube hasta $1$ en $\\dfrac{\\pi}{2}$: es $y=\\operatorname{sen}x$.")
    C.sm(4, "M", f"Según la gráfica de $y=\\operatorname{{sen}}x$, ¿en qué valor de $x$ entre $0$ y $2\\pi$ la función alcanza su mínimo?\\\\{fig_func(1)}",
         "$\\dfrac{3\\pi}{2}$", [("$\\pi$", "confunde un cero con el mínimo"), ("$\\dfrac{\\pi}{2}$", "da el máximo"), ("$2\\pi$", "da el final del ciclo")],
         "Representar", "La curva baja hasta $-1$ en $x=\\dfrac{3\\pi}{2}$.")
    C.sm(4, "M", "¿Cuál es el recorrido de $f(x)=\\operatorname{sen}x$?", "$[-1,1]$",
         [("$\\mathbb{R}$", "confunde recorrido con dominio"), ("$[0,1]$", "olvida los valores negativos"), ("$[0,2\\pi]$", "da el intervalo de un ciclo en $x$")],
         "Resolver problemas", "El seno toma todos los valores entre $-1$ y $1$.")
    C.sm(4, "A", f"La figura muestra la gráfica de $y=\\operatorname{{sen}}x$. ¿En cuántos puntos corta al eje $x$ entre $0$ y $4\\pi$, incluidos los extremos?\\\\{fig_func(1, xmax=4)}",
         "$5$", [("$4$", "no cuenta uno de los extremos"), ("$2$", "cuenta solo los ceros de un ciclo sin extremos"), ("$3$", "cuenta los ceros de un solo ciclo")],
         "Representar", "Ceros en $0,\\ \\pi,\\ 2\\pi,\\ 3\\pi$ y $4\\pi$: $5$ puntos.")
    # 5 coseno
    C.sm(5, "B", f"¿Cuál de las funciones tiene la gráfica de la figura?\\\\{fig_func(1, fn='cos')}", f"${fun(1, 1, 0, 'cos')}$",
         [(f"${fun(1)}$", "no revisa el valor en $x=0$"), (f"${fun(-1, 1, 0, 'cos')}$", "no ve que la curva comienza en el máximo"),
          (f"${fun(1, 1, 1, 'cos')}$", "cree que la curva está desplazada")], "Representar", "La curva comienza en $(0;\\,1)$ y baja: es $y=\\cos x$.")
    C.sm(5, "M", f"Según la gráfica de $y=\\cos x$, ¿en qué valores de $x$ entre $0$ y $2\\pi$ la función vale $0$?\\\\{fig_func(1, fn='cos')}",
         "$\\dfrac{\\pi}{2}$ y $\\dfrac{3\\pi}{2}$", [("$0$, $\\pi$ y $2\\pi$", "da los ceros del seno"), ("Solo $\\pi$", "confunde el mínimo con un cero"),
                                                      ("$0$ y $2\\pi$", "da los máximos")], "Representar", "La curva corta el eje $x$ en $\\dfrac{\\pi}{2}$ y $\\dfrac{3\\pi}{2}$.")
    C.sm(5, "M", "¿Cuál es el valor de $\\cos\\pi$?", "$-1$", [("$1$", "confunde con $\\cos 0$"), ("$0$", "confunde con $\\operatorname{sen}\\pi$"),
                                                            ("$\\pi$", "cree que el coseno devuelve el ángulo")], "Resolver problemas",
         "En la circunferencia unitaria, el ángulo $\\pi$ corresponde al punto $(-1;\\,0)$.")
    C.sm(5, "A", "¿En qué intervalo entre $0$ y $2\\pi$ la función $y=\\cos x$ es decreciente?", "$[0,\\pi]$",
         [("$[\\pi,2\\pi]$", "da el intervalo creciente"), ("$\\left[\\dfrac{\\pi}{2},\\dfrac{3\\pi}{2}\\right]$", "da el intervalo decreciente del seno"),
          ("$\\left[0,\\dfrac{\\pi}{2}\\right]$", "toma solo una parte del intervalo")], "Representar", "El coseno baja de $1$ a $-1$ entre $0$ y $\\pi$.")
    # 6 amplitud
    for a, fn, d in ((3, "sen", "B"), (2, "cos", "M"), (-2, "sen", "M")):
        C.sm(6, d, f"¿Qué función tiene la gráfica de la figura?\\\\{fig_func(a, fn=fn)}", f"${fun(a, 1, 0, fn)}$",
             [(f"${fun(-a, 1, 0, fn)}$", "no considera si la curva sube o baja al comenzar"),
              (f"${fun(a, 2, 0, fn)}$", "confunde la amplitud con el período"),
              (f"${fun(a, 1, 0, 'cos' if fn == 'sen' else 'sen')}$", "confunde seno y coseno")], "Representar",
             f"Máximo ${abs(a)}$ (amplitud ${abs(a)}$) y valor inicial de la curva: es ${fun(a, 1, 0, fn)}$.")
    C.sm(6, "B", "¿Cuál es la amplitud de $y=5\\operatorname{sen}x$?", "$5$", [("$10$", "da la distancia entre el máximo y el mínimo"),
                                                                             ("$2\\pi$", "da el período"), ("$1$", "da la amplitud de $\\operatorname{sen}x$")],
         "Resolver problemas", "La amplitud es $|a|=5$.")
    C.sm(6, "A", "¿Cuál es el recorrido de $y=-4\\cos x$?", "$[-4,4]$", [("$[-4,0]$", "cree que el signo hace negativos todos los valores"),
                                                                       ("$[4,-4]$", "escribe el intervalo al revés"), ("$[-1,1]$", "ignora el coeficiente")],
         "Resolver problemas", "La amplitud es $4$, así los valores van de $-4$ a $4$.")
    # 7 período
    for b, d, inv, amp_ in ((2, "B", F(1, 2), 2), (F(1, 2), "M", 2, F(1, 2)), (3, "M", F(1, 3), 3)):
        C.sm(7, d, f"¿Qué función tiene la gráfica de la figura?\\\\{fig_func(1, b)}", f"${fun(1, b)}$",
             [(f"${fun(1, inv)}$", "invierte el efecto de $b$ sobre el período"),
              (f"${fun(amp_ if F(amp_).denominator == 1 else 0.5)}$", "confunde el período con la amplitud"),
              (f"${fun(1, b, 0, 'cos')}$", "confunde seno y coseno")], "Representar",
             f"Un ciclo completo dura ${periodo(b)}$, así $b=\\dfrac{{2\\pi}}{{T}}={num(b) if F(b).denominator == 1 else frac_tex(b)}$.")
    C.sm(7, "B", "¿Cuál es el período de $y=\\cos(4x)$?", "$\\dfrac{\\pi}{2}$", [("$8\\pi$", "multiplica en vez de dividir"), ("$4$", "da el valor de $b$"),
                                                                              ("$2\\pi$", "da el período de $\\cos x$")], "Resolver problemas",
         "$T=\\dfrac{2\\pi}{4}=\\dfrac{\\pi}{2}$.")
    C.sm(7, "A", "¿Qué valor de $b>0$ hace que $y=\\operatorname{sen}(bx)$ tenga período $6\\pi$?", "$\\dfrac{1}{3}$",
         [("$3$", "invierte la relación"), ("$12\\pi^2$", "multiplica el período por $2\\pi$"), ("$\\dfrac{1}{6}$", "divide $1$ por $6$ sin usar $2\\pi$")],
         "Resolver problemas", "$b=\\dfrac{2\\pi}{6\\pi}=\\dfrac{1}{3}$.")
    # 8 desplazamiento
    for a, d, fn, dd in ((1, 2, "sen", "B"), (2, -1, "cos", "M"), (2, 1, "sen", "M")):
        C.sm(8, dd, f"¿Qué función tiene la gráfica de la figura?\\\\{fig_func(a, 1, d, fn)}", f"${fun(a, 1, d, fn)}$",
             [(f"${fun(a, 1, -d, fn)}$", "se equivoca en el sentido del desplazamiento"), (f"${fun(a + abs(d), 1, 0, fn)}$", "toma el máximo como amplitud"),
              (f"${fun(a, 1, d, 'cos' if fn == 'sen' else 'sen')}$", "confunde seno y coseno")], "Representar",
             f"El eje central está en $y={d}$ y la amplitud es ${a}$: máximo ${d + a}$ y mínimo ${d - a}$.")
    C.sm(8, "B", "¿Cuál es el valor máximo de $y=3\\operatorname{sen}x+5$?", "$8$", [("$5$", "da el eje central"), ("$3$", "da la amplitud"), ("$2$", "da el mínimo")],
         "Resolver problemas", "Máximo $=5+3=8$.")
    C.sm(8, "A", "¿Qué función tiene máximo $7$ y mínimo $1$?", "$y=3\\cos x+4$", [("$y=6\\cos x+1$", "toma la diferencia como amplitud"),
                                                                              ("$y=3\\cos x+1$", "toma el mínimo como eje central"),
                                                                              ("$y=4\\cos x+3$", "intercambia amplitud y desplazamiento")],
         "Resolver problemas", "$d=\\dfrac{7+1}{2}=4$ y $a=\\dfrac{7-1}{2}=3$.")
    C.sm(8, "A", "¿Cuál es el recorrido de $y=2\\operatorname{sen}(3x)-1$?", "$[-3,1]$", [("$[-1,1]$", "ignora la amplitud y el desplazamiento"),
                                                                                       ("$[-2,2]$", "ignora el desplazamiento"), ("$[-4,2]$", "suma el $3$ del período a la amplitud")],
         "Resolver problemas", "Amplitud $2$ y eje central $-1$: de $-3$ a $1$.")
    # 9 modelos
    C.sm(9, "M", "La altura de una cabina de una rueda de la fortuna es $h(t)=15-13\\cos\\left(\\dfrac{\\pi t}{10}\\right)$ m, con $t$ en minutos. ¿Cuál es la altura máxima?",
         "$28$ m", [("$15$ m", "da la altura del eje de la rueda"), ("$13$ m", "da el radio"), ("$2$ m", "da la altura mínima")], "Modelar", "Máximo $=15+13=28$ m.")
    C.sm(9, "M", "Con el modelo $h(t)=15-13\\cos\\left(\\dfrac{\\pi t}{10}\\right)$, ¿cuánto demora una vuelta completa?", "$20$ minutos",
         [("$10$ minutos", "da medio período"), ("$\\dfrac{\\pi}{10}$ minutos", "da el valor de $b$"), ("$2\\pi$ minutos", "usa el período de $\\cos t$")],
         "Modelar", "$T=\\dfrac{2\\pi}{\\pi/10}=20$ minutos.")
    C.sm(9, "A", f"La figura muestra la altura del agua (en m) en un puerto durante un ciclo de la marea. ¿Qué función la describe?\\\\{fig_func(2, 1, 3)}",
         f"${fun(2, 1, 3)}$", [(f"${fun(3, 1, 2)}$", "intercambia amplitud y eje central"), (f"${fun(2, 1, -3)}$", "se equivoca en el signo del desplazamiento"),
                               (f"${fun(5)}$", "toma el máximo como amplitud")], "Modelar", "Eje central $3$, amplitud $2$: máximo $5$ y mínimo $1$.")
    C.sm(9, "A", "Una publicación dice que la temperatura modelada por $T(t)=6\\operatorname{sen}\\left(\\dfrac{\\pi t}{12}\\right)+14$ llegó a $22\\,^\\circ$C. ¿Qué se puede afirmar?",
         "Es falso: el máximo del modelo es $20\\,^\\circ$C", [("Es verdadero: $14+6+2=22$", "suma valores que no son del modelo"),
                                                              ("Es verdadero, porque el período es $24$ horas", "confunde período con temperatura"),
                                                              ("No se puede saber sin un gráfico", "no usa la fórmula del modelo")], "Argumentar",
         "El máximo es $14+6=20$; el modelo nunca llega a $22$.")
    V = [(1, "B", "$\\pi$ radianes equivalen a $180^\\circ$.", True, "Media vuelta mide $\\pi$ rad o $180^\\circ$."),
         (1, "M", "$1$ radián equivale a $1^\\circ$.", False, "$1$ rad $\\approx57{,}3^\\circ$."),
         (2, "M", "El punto de la circunferencia unitaria asociado a $\\dfrac{\\pi}{2}$ es $(0;\\,1)$.", True, "$\\cos\\dfrac{\\pi}{2}=0$ y $\\operatorname{sen}\\dfrac{\\pi}{2}=1$."),
         (2, "M", "Para todo ángulo, $\\operatorname{sen}^2\\theta+\\cos^2\\theta=2$.", False, "La suma es $1$ (teorema de Pitágoras en la circunferencia unitaria)."),
         (3, "M", "$\\operatorname{sen}\\left(\\dfrac{7\\pi}{6}\\right)=-\\dfrac{1}{2}$.", True, "Ángulo de referencia $\\dfrac{\\pi}{6}$, cuadrante III: seno negativo."),
         (3, "M", "$\\cos\\left(\\dfrac{3\\pi}{4}\\right)>0$.", False, "Está en el cuadrante II, donde el coseno es negativo."),
         (4, "B", "La función $y=\\operatorname{sen}x$ tiene período $2\\pi$.", True, "Se repite cada $2\\pi$."),
         (4, "M", "La función $y=\\operatorname{sen}x$ puede tomar el valor $1{,}5$.", False, "Su recorrido es $[-1,1]$."),
         (5, "B", "La gráfica de $y=\\cos x$ pasa por $(0;\\,1)$.", True, "$\\cos0=1$."),
         (5, "M", "$y=\\cos x$ es creciente entre $0$ y $\\pi$.", False, "Es decreciente: baja de $1$ a $-1$."),
         (6, "M", "La amplitud de $y=-5\\operatorname{sen}x$ es $5$.", True, "La amplitud es $|a|$."),
         (7, "M", "El período de $y=\\operatorname{sen}(2x)$ es $4\\pi$.", False, "$T=\\dfrac{2\\pi}{2}=\\pi$."),
         (7, "A", "Si $b$ aumenta, el período de $y=\\operatorname{sen}(bx)$ disminuye.", True, "$T=\\dfrac{2\\pi}{b}$ disminuye cuando $b$ aumenta."),
         (8, "M", "El mínimo de $y=2\\cos x+3$ es $1$.", True, "$3-2=1$."),
         (8, "A", "Las funciones $y=\\operatorname{sen}x+2$ y $y=\\operatorname{sen}x$ tienen el mismo período.", True, "Sumar una constante solo traslada la gráfica."),
         (9, "A", "En el modelo $h(t)=10-8\\cos\\left(\\dfrac{\\pi t}{5}\\right)$, la cabina parte en su punto más bajo.", True, "$h(0)=10-8=2$, que es el mínimo.")]
    for s, d, e, v, j in V:
        C.vf(s, d, e, v, j, "Argumentar")
    C.tp(1, "B", "Relaciona cada ángulo en grados con su medida en radianes.",
         [("$30^\\circ$", "$\\dfrac{\\pi}{6}$"), ("$90^\\circ$", "$\\dfrac{\\pi}{2}$"), ("$135^\\circ$", "$\\dfrac{3\\pi}{4}$"), ("$300^\\circ$", "$\\dfrac{5\\pi}{3}$")],
         ["$\\dfrac{2\\pi}{3}$"], "Resolver problemas")
    C.tp(3, "M", "Relaciona cada expresión con su valor exacto.",
         [("$\\operatorname{sen}\\dfrac{\\pi}{6}$", "$\\dfrac{1}{2}$"), ("$\\cos\\pi$", "$-1$"), ("$\\operatorname{sen}\\dfrac{\\pi}{3}$", "$\\dfrac{\\sqrt{3}}{2}$"),
          ("$\\cos\\dfrac{\\pi}{4}$", "$\\dfrac{\\sqrt{2}}{2}$")], ["$0$"], "Resolver problemas")
    C.tp(7, "M", "Relaciona cada función con su período.",
         [("$y=\\operatorname{sen}(2x)$", "$\\pi$"), ("$y=\\cos(4x)$", "$\\dfrac{\\pi}{2}$"), ("$y=\\operatorname{sen}\\dfrac{x}{2}$", "$4\\pi$"),
          ("$y=\\cos x$", "$2\\pi$")], ["$8\\pi$"], "Resolver problemas")
    C.tp(8, "M", "Relaciona cada función con su recorrido.",
         [("$y=\\operatorname{sen}x+1$", "$[0,2]$"), ("$y=2\\cos x$", "$[-2,2]$"), ("$y=3\\operatorname{sen}x-1$", "$[-4,2]$"), ("$y=\\cos x-2$", "$[-3,-1]$")],
         ["$[-1,3]$"], "Resolver problemas")


items()


# =================================================================== teoría
def lista_de(sub, n=8):
    L = [e for e in C.ejercicios if e["subtema"] == f"{COD}-{sub:02d}"][:n]
    return [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in L]


def fig_varias(curvas, xmax=2):
    P = plano_func([c[:5] for c in curvas], xmax)
    for c, cv in zip(curvas, P.curvas):
        cv.nombre = f"${c[5]}$"
    return guardar_fig(P.figura())


def bloque(n, explicacion, definicion, concepto, lectura, importante, observacion, ejemplos, instr, figura=None, recuadro=None, tipo=None):
    b = {"subtema": f"{COD}-{n:02d}", "titulo": SUB[n - 1], "explicacion": explicacion, "definicion": definicion,
         "recordemos": "", "recuadro": recuadro, "importante": importante, "observacion": observacion, "ejemplos": ejemplos,
         "ilustracion": f"[[fig:{figura}]]" if figura else "",
         "ejercicios": {"instruccion": instr, "columnas": 2 if n < 9 else 1, "numeracion": "arabic", "lista": lista_de(n, 8 if n < 9 else 6)},
         "figuras": [figura] if figura else []}
    if definicion:
        b["_d_concepto"], b["_d_lectura"] = concepto, lectura
    if tipo:
        b["tipo"], b["explicacion_estandar"] = tipo, True
    return b


BLOQUES = [
    bloque(1, "Un ángulo se puede medir en \\textbf{grados} o en \\textbf{radianes}. Un radián es el ángulo que abarca un arco de longitud "
              "igual al radio. Una vuelta completa mide $360^\\circ$ o $2\\pi$ radianes; por eso $180^\\circ=\\pi$ rad.",
           "180^\\circ=\\pi\\ \\text{rad}\\qquad \\alpha_{\\text{rad}}=\\alpha_{\\text{grados}}\\cdot\\dfrac{\\pi}{180}",
           "Para pasar de grados a radianes se multiplica por $\\dfrac{\\pi}{180}$; para pasar de radianes a grados, por $\\dfrac{180}{\\pi}$.",
           ["$\\pi$ radianes equivalen a media vuelta.", "$\\alpha_{\\text{grados}}$ es la medida en grados y $\\alpha_{\\text{rad}}$, en radianes."],
           ["En las funciones trigonométricas, la variable $x$ se mide en radianes."], ["$1$ rad $\\approx57{,}3^\\circ$."],
           [{"enunciado": "$60^\\circ$ en radianes", "resolucion": "$60\\cdot\\dfrac{\\pi}{180}=\\ro{\\dfrac{\\pi}{3}}$"},
            {"enunciado": "$\\dfrac{5\\pi}{4}$ en grados", "resolucion": "$\\dfrac{5\\pi}{4}\\cdot\\dfrac{180^\\circ}{\\pi}=\\ro{225^\\circ}$"}],
           "Convierte cada ángulo a la otra unidad."),
    bloque(2, "La \\textbf{circunferencia unitaria} tiene centro en el origen y radio $1$. A cada ángulo $\\theta$, medido desde el eje $x$ "
              "en sentido antihorario, le corresponde un punto $P$ de la circunferencia. Su abscisa es $\\cos\\theta$ y su ordenada, "
              "$\\operatorname{sen}\\theta$. Así se definen el seno y el coseno para \\emph{cualquier} ángulo.",
           "P(\\theta)=(\\cos\\theta;\\,\\operatorname{sen}\\theta)\\qquad \\operatorname{sen}^2\\theta+\\cos^2\\theta=1",
           "El coseno y el seno de un ángulo son las coordenadas del punto que el ángulo determina en la circunferencia unitaria.",
           ["$\\theta$ es el ángulo, medido desde el eje $x$.", "$\\cos\\theta$ es la abscisa y $\\operatorname{sen}\\theta$ la ordenada de $P$."],
           ["Como el radio es $1$, el seno y el coseno siempre están entre $-1$ y $1$."], [],
           [{"enunciado": "Punto asociado a $\\dfrac{\\pi}{2}$", "resolucion": "$\\ro{(0;\\,1)}$"},
            {"enunciado": "Punto asociado a $\\pi$", "resolucion": "$\\ro{(-1;\\,0)}$"}],
           "Escribe las coordenadas del punto asociado a cada ángulo.", figura=guardar_fig(fig_circulo(55, referencia=True))),
    bloque(3, "Los valores de $\\dfrac{\\pi}{6}$, $\\dfrac{\\pi}{4}$ y $\\dfrac{\\pi}{3}$ se conocen de memoria. Para un ángulo de otro "
              "cuadrante se usa su \\textbf{ángulo de referencia} (el ángulo agudo con el eje $x$) y el \\textbf{signo} del cuadrante.",
           "", "", None, ["Signos: cuadrante I, seno y coseno positivos; II, solo el seno; III, ninguno; IV, solo el coseno."], [],
           [{"enunciado": "$\\operatorname{sen}\\dfrac{5\\pi}{6}$", "resolucion": "Referencia $\\dfrac{\\pi}{6}$, cuadrante II: $\\ro{\\dfrac{1}{2}}$."},
            {"enunciado": "$\\cos\\dfrac{4\\pi}{3}$", "resolucion": "Referencia $\\dfrac{\\pi}{3}$, cuadrante III: $\\ro{-\\dfrac{1}{2}}$."}],
           "Calcula el valor exacto.",
           recuadro={"titulo": "Valores notables:", "contenido": "\\begin{array}{c|ccccc}\\theta&0&\\dfrac{\\pi}{6}&\\dfrac{\\pi}{4}&\\dfrac{\\pi}{3}&\\dfrac{\\pi}{2}\\\\\\hline"
                     "\\operatorname{sen}\\theta&0&\\dfrac{1}{2}&\\dfrac{\\sqrt{2}}{2}&\\dfrac{\\sqrt{3}}{2}&1\\\\\\cos\\theta&1&\\dfrac{\\sqrt{3}}{2}&\\dfrac{\\sqrt{2}}{2}&\\dfrac{1}{2}&0\\end{array}",
                     "_concepto": "La tabla reúne el seno y el coseno de los ángulos notables del primer cuadrante.",
                     "_lectura": ["La primera fila son los ángulos en radianes.", "Los valores del seno crecen y los del coseno decrecen."]}),
    bloque(4, "La \\textbf{función seno} asigna a cada número real $x$ (en radianes) el valor $\\operatorname{sen}x$. Su gráfica es una onda "
              "que pasa por el origen, sube hasta $1$ en $\\dfrac{\\pi}{2}$, vuelve a $0$ en $\\pi$, baja hasta $-1$ en $\\dfrac{3\\pi}{2}$ y "
              "vuelve a $0$ en $2\\pi$. Después se repite: es \\textbf{periódica} de período $2\\pi$.",
           "f(x)=\\operatorname{sen}x,\\quad \\text{Dom}=\\mathbb{R},\\quad \\text{Rec}=[-1,1],\\quad T=2\\pi",
           "La función seno está definida para todo real, toma valores entre $-1$ y $1$ y se repite cada $2\\pi$.",
           ["$\\text{Dom}$ es el dominio y $\\text{Rec}$ el recorrido.", "$T$ es el período: lo que dura un ciclo."],
           ["Los ceros del seno en $[0,2\\pi]$ son $0$, $\\pi$ y $2\\pi$."], [],
           [{"enunciado": "$\\operatorname{sen}\\dfrac{3\\pi}{2}$", "resolucion": "$\\ro{-1}$ (mínimo)."},
            {"enunciado": "¿Dónde crece el seno en $[0,2\\pi]$?", "resolucion": "En $\\ro{\\left[0,\\dfrac{\\pi}{2}\\right]}$ y $\\ro{\\left[\\dfrac{3\\pi}{2},2\\pi\\right]}$."}],
           "Responde usando la gráfica de la función seno.", figura=fig_varias([(1, 1, 0, "sen", "azul", "y=\\operatorname{sen}x")])),
    bloque(5, "La \\textbf{función coseno} asigna a cada $x$ el valor $\\cos x$. Su gráfica comienza en $1$ cuando $x=0$, baja hasta $-1$ en "
              "$\\pi$ y vuelve a $1$ en $2\\pi$. Tiene la misma forma que la del seno, trasladada $\\dfrac{\\pi}{2}$ hacia la izquierda.",
           "g(x)=\\cos x,\\quad \\text{Dom}=\\mathbb{R},\\quad \\text{Rec}=[-1,1],\\quad T=2\\pi",
           "La función coseno está definida para todo real, toma valores entre $-1$ y $1$ y se repite cada $2\\pi$.",
           ["$\\text{Dom}$ es el dominio y $\\text{Rec}$ el recorrido.", "$T$ es el período."],
           ["Los ceros del coseno en $[0,2\\pi]$ son $\\dfrac{\\pi}{2}$ y $\\dfrac{3\\pi}{2}$."], [],
           [{"enunciado": "$\\cos\\pi$", "resolucion": "$\\ro{-1}$ (mínimo)."}, {"enunciado": "$\\cos 2\\pi$", "resolucion": "$\\ro{1}$"}],
           "Responde usando la gráfica de la función coseno.", figura=fig_varias([(1, 1, 0, "cos", "azul", "y=\\cos x")])),
    bloque(6, "En $y=a\\operatorname{sen}x$ o $y=a\\cos x$, el número $a$ estira o comprime la onda verticalmente. La \\textbf{amplitud} es "
              "$|a|$: la distancia entre el eje central y el máximo. Si $a$ es negativo, la gráfica además se refleja respecto del eje $x$.",
           "y=a\\operatorname{sen}x:\\quad \\text{amplitud}=|a|,\\quad \\text{Rec}=[-|a|,|a|]",
           "La amplitud de $y=a\\operatorname{sen}x$ es el valor absoluto de $a$; la función toma valores entre $-|a|$ y $|a|$.",
           ["$a$ es el coeficiente que multiplica al seno.", "$|a|$ es la amplitud."], ["La amplitud nunca es negativa."], [],
           [{"enunciado": "$y=3\\operatorname{sen}x$", "resolucion": "Amplitud $\\ro{3}$; recorrido $\\ro{[-3,3]}$."},
            {"enunciado": "$y=-2\\cos x$", "resolucion": "Amplitud $\\ro{2}$; la gráfica comienza en $-2$."}],
           "Indica la amplitud y el recorrido.",
           figura=fig_varias([(1, 1, 0, "sen", "azul", "y=\\operatorname{sen}x"), (2, 1, 0, "sen", "rojo", "y=2\\operatorname{sen}x")])),
    bloque(7, "En $y=\\operatorname{sen}(bx)$, con $b>0$, el número $b$ comprime o estira la onda horizontalmente. El \\textbf{período} es "
              "$\\dfrac{2\\pi}{b}$: si $b$ es mayor que $1$, los ciclos son más cortos; si está entre $0$ y $1$, más largos.",
           "y=\\operatorname{sen}(bx):\\quad T=\\dfrac{2\\pi}{b}",
           "El período de $y=\\operatorname{sen}(bx)$ es $2\\pi$ dividido por $b$.",
           ["$b$ es el número que multiplica a $x$.", "$T$ es el período."], ["$b$ no cambia la amplitud: solo la duración de cada ciclo."], [],
           [{"enunciado": "$y=\\operatorname{sen}(2x)$", "resolucion": "$T=\\dfrac{2\\pi}{2}=\\ro{\\pi}$"},
            {"enunciado": "$y=\\cos\\left(\\dfrac{x}{3}\\right)$", "resolucion": "$T=\\dfrac{2\\pi}{1/3}=\\ro{6\\pi}$"}],
           "Calcula el período.",
           figura=fig_varias([(1, 1, 0, "sen", "azul", "y=\\operatorname{sen}x"), (1, 2, 0, "sen", "rojo", "y=\\operatorname{sen}(2x)")])),
    bloque(8, "En $y=a\\operatorname{sen}(bx)+d$, el número $d$ traslada la gráfica verticalmente: el \\textbf{eje central} pasa a ser la "
              "recta $y=d$. El máximo es $d+|a|$ y el mínimo, $d-|a|$.",
           "y=a\\operatorname{sen}(bx)+d:\\quad \\text{máx}=d+|a|,\\quad \\text{mín}=d-|a|",
           "En $y=a\\operatorname{sen}(bx)+d$, $|a|$ es la amplitud, $\\dfrac{2\\pi}{b}$ el período y $d$ la altura del eje central.",
           ["$d$ es el desplazamiento vertical.", "$d+|a|$ y $d-|a|$ son el máximo y el mínimo."],
           ["Conociendo el máximo $M$ y el mínimo $m$: $d=\\dfrac{M+m}{2}$ y $|a|=\\dfrac{M-m}{2}$."], [],
           [{"enunciado": "$y=2\\operatorname{sen}x+3$", "resolucion": "Máximo $\\ro{5}$, mínimo $\\ro{1}$, recorrido $\\ro{[1,5]}$."},
            {"enunciado": "$y=\\cos x-2$", "resolucion": "Recorrido $\\ro{[-3,-1]}$."}],
           "Indica el máximo, el mínimo y el recorrido.",
           figura=fig_varias([(1, 1, 0, "sen", "azul", "y=\\operatorname{sen}x"), (1, 1, 2, "sen", "rojo", "y=\\operatorname{sen}x+2")])),
    bloque(9, "Muchos fenómenos se repiten en el tiempo: las mareas, la altura de una cabina en una rueda de la fortuna, la temperatura "
              "a lo largo del día. Se modelan con $y=a\\operatorname{sen}(bt)+d$ o con coseno, eligiendo $a$, $b$ y $d$ según los datos.",
           "", "", None, [], [],
           [{"enunciado": "Una rueda de la fortuna de $20$ m de diámetro tiene su eje a $12$ m y da una vuelta cada $30$ min. Escribe un modelo de la altura.",
             "resolucion": "$\\ro{h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)}$",
             "pasos": ["Eje central $d=12$; amplitud $a=10$ (el radio).", "Período $30$: $b=\\dfrac{2\\pi}{30}=\\dfrac{\\pi}{15}$.",
                       "Parte abajo: se usa $-\\cos$.", "$h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)$."]}],
           "Usa el modelo para responder.", tipo="problemas",
           recuadro={"titulo": "Pasos para resolver un problema:",
                     "contenido": "\\text{1) Identifica el máximo, el mínimo y el período.}\\\\\\text{2) Calcula }d,\\ a\\text{ y }b.\\\\"
                                  "\\text{3) Escribe el modelo.}\\\\\\text{4) Úsalo y responde en el contexto.}",
                     "_concepto": "Modelar un fenómeno periódico es elegir la amplitud, el período y el eje central a partir de los datos."}),
]

FICHA = {"numero": 1, "titulo": "Funciones seno y coseno",
         "oa": {"numero": "3", "texto": "Construir modelos de situaciones o fenómenos de crecimiento, decrecimiento y periódicos que involucren "
                                        "funciones potencias de exponente entero y trigonométricas $\\operatorname{sen}(x)$ y $\\cos(x)$, de forma manuscrita, "
                                        "con uso de herramientas tecnológicas y promoviendo la búsqueda, selección, contrastación y verificación de "
                                        "información en ambientes digitales y redes sociales."},
         "objetivo": "Comprender las funciones seno y coseno, sus gráficas y parámetros, y usarlas para modelar fenómenos periódicos.",
         "indicadores": ["Convierten ángulos entre grados y radianes.", "Definen seno y coseno en la circunferencia unitaria.",
                         "Calculan valores exactos con ángulos de referencia.", "Grafican $y=a\\operatorname{sen}(bx)+d$ e identifican amplitud, período y desplazamiento.",
                         "Modelan fenómenos periódicos y verifican afirmaciones con el modelo."],
         "definicion": "Las funciones $f(x)=\\operatorname{sen}x$ y $g(x)=\\cos x$ son \\textbf{periódicas}: sus valores se repiten cada $2\\pi$.",
         "ejemplo": "$\\operatorname{sen}\\dfrac{\\pi}{2}=1$ y $\\cos\\pi=-1$.", "figuras": []}


def amp(n, objetivo, explicacion, titulo, formula, concepto, lectura, pasos, ejemplos, error, consejo):
    return {"subtema": f"{COD}-{n:02d}", "objetivo": objetivo, "explicacion": explicacion,
            "definiciones": [{"titulo": titulo, "contenido": formula, "_concepto": concepto, "_lectura": lectura}] if formula else [],
            "pasos": pasos, "ejemplos": ejemplos, "error_frecuente": error, "consejo": consejo}


AMPLIADA = [
    amp(1, "Convertir ángulos entre grados y radianes.", ["El radián mide un ángulo por el arco que abarca: un radián abarca un arco igual al radio.",
                                                           "Como la circunferencia mide $2\\pi r$, una vuelta son $2\\pi$ radianes, es decir, $360^\\circ$."],
        "Conversión", "\\alpha_{\\text{rad}}=\\alpha_{\\text{grados}}\\cdot\\dfrac{\\pi}{180}", "Se multiplica por $\\dfrac{\\pi}{180}$ para pasar de grados a radianes.",
        ["$\\alpha_{\\text{grados}}$: medida en grados.", "$\\alpha_{\\text{rad}}$: medida en radianes."], ["Multiplica por $\\dfrac{\\pi}{180}$.", "Simplifica la fracción."],
        [{"enunciado": "$150^\\circ$", "pasos": ["$150\\cdot\\dfrac{\\pi}{180}=\\dfrac{150\\pi}{180}$.", "Se simplifica por $30$."], "resultado": "$\\ro{\\dfrac{5\\pi}{6}}$"}],
        "Usar el factor invertido.", "Recuerda: $\\pi$ rad $=180^\\circ$."),
    amp(2, "Definir seno y coseno en la circunferencia unitaria.", ["En la circunferencia de radio $1$ y centro en el origen, cada ángulo determina un punto.",
                                                                     "La abscisa de ese punto es el coseno y la ordenada, el seno. En el primer cuadrante coincide con las razones del triángulo rectángulo."],
        "Circunferencia unitaria", "P(\\theta)=(\\cos\\theta;\\,\\operatorname{sen}\\theta)", "Seno y coseno son las coordenadas del punto asociado al ángulo.",
        ["$\\cos\\theta$: abscisa.", "$\\operatorname{sen}\\theta$: ordenada."], ["Ubica el ángulo.", "Busca el punto en la circunferencia.", "Lee sus coordenadas."],
        [{"enunciado": "Punto asociado a $\\dfrac{3\\pi}{2}$", "pasos": ["Tres cuartos de vuelta: el punto más bajo."], "resultado": "$\\ro{(0;\\,-1)}$"}],
        "Intercambiar abscisa (coseno) y ordenada (seno).", "Coseno con $x$, seno con $y$: van en orden alfabético inverso, cos antes que sen."),
    amp(3, "Calcular valores exactos con ángulos de referencia.", ["Todo ángulo tiene un ángulo de referencia agudo con el eje $x$.",
                                                                    "El valor del seno o coseno es el del ángulo de referencia, con el signo que corresponde al cuadrante."],
        "Signos por cuadrante", "\\text{I}:\\ (+,+)\\quad \\text{II}:\\ (-,+)\\quad \\text{III}:\\ (-,-)\\quad \\text{IV}:\\ (+,-)",
        "Cada par indica el signo del coseno y del seno en cada cuadrante.", ["El primer signo es el del coseno.", "El segundo, el del seno."],
        ["Ubica el cuadrante.", "Halla el ángulo de referencia.", "Usa la tabla y aplica el signo."],
        [{"enunciado": "$\\operatorname{sen}\\dfrac{7\\pi}{4}$", "pasos": ["Cuadrante IV; referencia $\\dfrac{\\pi}{4}$.", "Seno negativo en IV."], "resultado": "$\\ro{-\\dfrac{\\sqrt{2}}{2}}$"}],
        "Olvidar el signo del cuadrante.", "Dibuja el ángulo antes de calcular."),
    amp(4, "Reconocer la gráfica de la función seno.", ["La gráfica se obtiene llevando la ordenada del punto de la circunferencia unitaria a un plano donde el eje $x$ es el ángulo.",
                                                         "Es una onda que se repite cada $2\\pi$ y oscila entre $-1$ y $1$."],
        "Función seno", "f(x)=\\operatorname{sen}x", "La función seno asigna a cada ángulo la ordenada de su punto en la circunferencia unitaria.",
        ["$x$: ángulo en radianes."], ["Marca $0$, $\\dfrac{\\pi}{2}$, $\\pi$, $\\dfrac{3\\pi}{2}$ y $2\\pi$.", "Ubica los valores $0$, $1$, $0$, $-1$, $0$.", "Une con una curva suave."],
        [{"enunciado": "Valor máximo de $\\operatorname{sen}x$", "pasos": ["Ocurre en $x=\\dfrac{\\pi}{2}$."], "resultado": "$\\ro{1}$"}],
        "Dibujar la onda con picos o con segmentos rectos.", "La curva es suave y simétrica."),
    amp(5, "Reconocer la gráfica de la función coseno.", ["La gráfica del coseno lleva la abscisa del punto de la circunferencia unitaria.",
                                                           "Es la misma onda que la del seno, pero comienza en su máximo."],
        "Función coseno", "g(x)=\\cos x", "La función coseno asigna a cada ángulo la abscisa de su punto en la circunferencia unitaria.",
        ["$x$: ángulo en radianes."], ["Marca los puntos clave.", "Ubica los valores $1$, $0$, $-1$, $0$, $1$.", "Une con una curva suave."],
        [{"enunciado": "Ceros de $\\cos x$ en $[0,2\\pi]$", "pasos": ["La abscisa es $0$ arriba y abajo de la circunferencia."], "resultado": "$\\ro{\\dfrac{\\pi}{2}\\ \\text{y}\\ \\dfrac{3\\pi}{2}}$"}],
        "Confundir los ceros del coseno con los del seno.", "Comprueba en $x=0$: el coseno vale $1$."),
    amp(6, "Identificar la amplitud.", ["Multiplicar la función por $a$ multiplica todas las alturas por $a$.",
                                        "La amplitud $|a|$ dice cuánto se aleja la onda del eje central."],
        "Amplitud", "y=a\\operatorname{sen}x\\ \\Rightarrow\\ \\text{amplitud}=|a|", "La amplitud es el valor absoluto del coeficiente.",
        ["$a$: coeficiente del seno."], ["Identifica $a$.", "Toma su valor absoluto.", "Escribe el recorrido $[-|a|,|a|]$."],
        [{"enunciado": "$y=-4\\operatorname{sen}x$", "pasos": ["$a=-4$.", "$|a|=4$."], "resultado": "Amplitud $\\ro{4}$"}],
        "Decir que la amplitud es negativa.", "La amplitud es una distancia."),
    amp(7, "Calcular el período.", ["Multiplicar $x$ por $b$ hace que la onda recorra un ciclo en menos tiempo si $b>1$.",
                                    "Un ciclo termina cuando $bx=2\\pi$, es decir, cuando $x=\\dfrac{2\\pi}{b}$."],
        "Período", "T=\\dfrac{2\\pi}{b}", "El período es lo que dura un ciclo completo.", ["$b$: coeficiente de $x$ (positivo)."],
        ["Identifica $b$.", "Divide $2\\pi$ por $b$."], [{"enunciado": "$y=\\cos(3x)$", "pasos": ["$b=3$.", "$T=\\dfrac{2\\pi}{3}$."], "resultado": "$\\ro{\\dfrac{2\\pi}{3}}$"}],
        "Multiplicar por $b$ en vez de dividir.", "Más grande $b$, más ciclos en el mismo intervalo."),
    amp(8, "Interpretar el desplazamiento vertical.", ["Sumar $d$ sube (si $d>0$) o baja (si $d<0$) toda la gráfica.",
                                                       "El eje central queda en $y=d$, el máximo en $d+|a|$ y el mínimo en $d-|a|$."],
        "Forma general", "y=a\\operatorname{sen}(bx)+d", "La forma general reúne amplitud, período y desplazamiento vertical.",
        ["$|a|$: amplitud.", "$\\dfrac{2\\pi}{b}$: período.", "$d$: eje central."], ["Lee $a$, $b$ y $d$.", "Calcula máximo y mínimo.", "Calcula el período."],
        [{"enunciado": "$y=3\\operatorname{sen}(2x)+1$", "pasos": ["Amplitud $3$, período $\\pi$.", "Máximo $4$, mínimo $-2$."], "resultado": "Recorrido $\\ro{[-2,4]}$"}],
        "Confundir el desplazamiento con la amplitud.", "Primero ubica el eje central y luego suma y resta la amplitud."),
    amp(9, "Modelar fenómenos periódicos.", ["Para modelar se identifican el valor máximo, el mínimo y el tiempo que dura un ciclo.",
                                             "Con esos datos se calculan $d$, $a$ y $b$. El modelo permite predecir y también verificar afirmaciones que circulan en redes sociales."],
        "", "", "", [], ["Identifica máximo, mínimo y período.", "Calcula $d$, $a$ y $b$.", "Escribe el modelo.", "Úsalo y responde."],
        [{"enunciado": "Marea entre $0{,}5$ m y $3{,}5$ m, período $12$ h.", "pasos": ["$d=2$, $a=1{,}5$.", "$b=\\dfrac{2\\pi}{12}=\\dfrac{\\pi}{6}$."],
          "resultado": "$\\ro{h(t)=1{,}5\\operatorname{sen}\\left(\\dfrac{\\pi t}{6}\\right)+2}$"}],
        "Tomar el máximo como amplitud.", "Revisa el modelo calculando el máximo y el mínimo."),
]


# ------------------------------------------------------------------ construcción de gráficas (regla 14)
def gr_func(n, a, b, d, fn, a2, b2, d2, fn2):
    e1, e2 = fun(a, b, d, fn), fun(a2, b2, d2, fn2)
    return {"subtema": f"{COD}-{n:02d}",
            "ejemplo": {"enunciado": f"Construye la gráfica de ${e1}$ entre $0$ y ${pif(min(4, max(2, 2 / float(b))))}$.",
                        "pasos": [f"Calcula el eje central ($y={d}$), la amplitud (${abs(a)}$) y el período (${periodo(b)}$).",
                                  "Divide el período en cuatro partes iguales y calcula $y$ en cada punto.",
                                  "Ubica los puntos y únelos con una curva suave; repite el ciclo."],
                        "figura": plano_func([(a, b, d, fn, "azul")], min(4, max(2, 2 / float(b)))).figura()},
            "practica": {"enunciado": f"Construye la gráfica de ${e2}$ entre $0$ y ${pif(min(4, max(2, 2 / float(b2))))}$.",
                         "figura": plano_func([(a2, b2, d2, fn2, "azul")], min(4, max(2, 2 / float(b2)))).figura()}}


def gr_circ(n, g1, g2, e1, e2, pasos):
    return {"subtema": f"{COD}-{n:02d}", "ejemplo": {"enunciado": e1, "pasos": pasos, "figura": fig_circulo(g1)},
            "practica": {"enunciado": e2, "figura": fig_circulo(g2)}}


GRAFICAS = {"contenido": COD, "nota": "Construcción de gráficas. Generado por herramientas/fabricas/contenidos_nuevos/nuevo_4m_ftrig.py: editar allí.", "bloques": [
    gr_circ(1, 120, 225, "Dibuja en la circunferencia unitaria el ángulo de $\\dfrac{2\\pi}{3}$ y marca su punto $P$.",
            "Dibuja en la circunferencia unitaria el ángulo de $\\dfrac{5\\pi}{4}$ y marca su punto $P$.",
            ["Convierte a grados: $\\dfrac{2\\pi}{3}=120^\\circ$.", "Desde el eje $x$, gira $120^\\circ$ en sentido antihorario y marca $P$ en la circunferencia."]),
    gr_circ(2, 60, 300, "Marca el punto de la circunferencia unitaria asociado a $\\dfrac{\\pi}{3}$ y escribe sus coordenadas.",
            "Marca el punto de la circunferencia unitaria asociado a $\\dfrac{5\\pi}{3}$ y escribe sus coordenadas.",
            ["Gira $60^\\circ$ desde el eje $x$ y marca $P$.", "Sus coordenadas son $\\left(\\dfrac{1}{2};\\,\\dfrac{\\sqrt{3}}{2}\\right)$."]),
    gr_circ(3, 150, 210, "Marca el ángulo de $\\dfrac{5\\pi}{6}$ y su ángulo de referencia.", "Marca el ángulo de $\\dfrac{7\\pi}{6}$ y su ángulo de referencia.",
            ["Gira $150^\\circ$ y marca $P$ en el cuadrante II.", "El ángulo de referencia es el que forma $OP$ con el eje $x$: $30^\\circ$."]),
    gr_func(4, 1, 1, 0, "sen", 1, 1, 0, "sen") | {"practica": {"enunciado": "Construye la gráfica de $y=\\operatorname{sen}x$ entre $0$ y $4\\pi$.",
                                                                "figura": plano_func([(1, 1, 0, "sen", "azul")], 4).figura()}},
    gr_func(5, 1, 1, 0, "cos", 1, 1, 0, "cos") | {"practica": {"enunciado": "Construye la gráfica de $y=\\cos x$ entre $0$ y $4\\pi$.",
                                                                "figura": plano_func([(1, 1, 0, "cos", "azul")], 4).figura()}},
    gr_func(6, 2, 1, 0, "sen", 3, 1, 0, "cos"),
    gr_func(7, 1, 2, 0, "sen", 1, F(1, 2), 0, "cos"),
    gr_func(8, 1, 1, 2, "sen", 2, 1, -1, "cos"),
    gr_func(9, 2, 1, 3, "sen", 1.5, 1, 2, "sen"),
]}

C.lecturas_de(BLOQUES, AMPLIADA)

CATALOGO = {"id": COD, "nivel": "4M", "eje": "GEO", "linea": "trigonometria", "fase": "C",
            "titulo": "Funciones seno y coseno", "oa_numero": "OA 3",
            "oa_oficial": "OA 3: Construir modelos de situaciones o fenómenos de crecimiento, decrecimiento y periódicos que involucren funciones "
                          "potencias de exponente entero y trigonométricas sen(x) y cos(x), de forma manuscrita, con uso de herramientas tecnológicas y "
                          "promoviendo la búsqueda, selección, contrastación y verificación de información en ambientes digitales y redes sociales.",
            "oa_resumen": "Funciones seno y coseno: gráficas, parámetros y modelos periódicos.", "oa_verificado": True,
            "oa_nota": "OA 3 de 4° medio (Bases Curriculares 2019) contrastado con curriculumnacional.cl. La parte de potencias está en 4M-ALG-POT.",
            "prerrequisitos": ["2M-GEO-TRIG", "4M-ALG-POT"], "continua_en": [], "estado": "migrado", "graficos": True,
            "carpeta": "contenido/geometria/4M/funciones_trigonometricas",
            "subtemas": [{"id": f"{COD}-{k:02d}", "nombre": SUB[k - 1]} for k in range(1, 10)]}
BANCO = {"titulo": "Funciones seno y coseno", "tema_corto": "Funciones trigonométricas (4° medio)",
         "subtitulo": "Radianes, circunferencia unitaria, gráficas de seno y coseno, amplitud, período, desplazamiento y modelos", "oa": "OA 3",
         "secciones": [{"n": k, "titulo": SUB[k - 1], "instruccion": "", "columnas": 2 if k < 9 else 1, "columnas_solucion": 2 if k < 9 else 1,
                        "nota": "", "subtema": f"{COD}-{k:02d}", "actividad": "practica"} for k in range(1, 10)]}

if __name__ == "__main__":
    C.guardar(CATALOGO, FICHA, BLOQUES, AMPLIADA, BANCO, "geometria", despues_de="4M-GEO-ANAL", graficas=GRAFICAS)
    marcar_progresion("trigonometria", "4M")
