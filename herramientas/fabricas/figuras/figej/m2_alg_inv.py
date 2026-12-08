"""2M-ALG-INV · Función inversa: ejercicios con máquinas, diagramas y gráficas simétricas respecto de y = x."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import (A, NOMBRES, P, S, T, afin, conj, contexto, dat_recta, enun, plano, plantilla, red, ro, sagital, sol)


def maquina(entrada, regla, salida, inversa=False):
    """Máquina de una función: entrada → [regla] → salida (en TikZ, sin colores)."""
    flecha = "-{Latex[length=1.8mm]}"
    return ("\\begin{tikzpicture}[font=\\small]\n"
            f"\\node[draw, thick, rounded corners=3pt, minimum width=2.6cm, minimum height=1cm, fill=gray!10] (m) at (0,0) {{${regla}$}};\n"
            f"\\node (e) at (-2.8,0) {{${entrada}$}};\n\\node (s) at (2.8,0) {{${salida}$}};\n"
            f"\\draw[{flecha}, thick] (e) -- (m);\n\\draw[{flecha}, thick] (m) -- (s);\n"
            + (f"\\draw[{flecha}, thick, dashed] (s.south) to[bend left=35] node[below] {{inversa}} (e.south);\n" if inversa else "")
            + "\\end{tikzpicture}")


def regla_afin(m, n):
    """Texto de la máquina: «multiplica por m y suma n»."""
    t = f"\\cdot {S(m)}" if m != 1 else ""
    if n:
        t += f"{'+' if n > 0 else '-'}{T(abs(n))}"
    return "x\\;\\mapsto\\;x" + t


def inv(m, n):
    return 1 / m, -n / m


def g_inv(m, n, lim=6, puntos=True, ancho=4.6):
    mi, ni = inv(m, n)
    p = plano((-lim, lim), (-lim, lim), ancho=ancho)
    p.curva(lambda x: x, grosor=0.5, punteada=True, nombre="$y=x$", color="gris")
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    return p


# ================================================================== 01 · La función como máquina
@plantilla("La máquina de la función", "Usa la máquina para calcular la salida y luego la entrada.", habilidad="Resolver problemas")
def i01_maquina(r, F, dif):
    m, n = Q(r.choice([2, 3, 4, -2, 5])), Q(r.choice([1, -3, 5, -4, 2]))
    x0 = r.randint(-3, 6)
    y1 = r.choice([v for v in range(-10, 30) if (v - n) % m == 0 and v != m * x0 + n])
    mq = F(maquina("x", f"\\cdot{S(m)}\\ \\text{{y luego}}\\ {'+' if n > 0 else '-'}{T(abs(n))}", "y"))
    return {"enunciado": enun("La máquina recibe un número $x$ y entrega $y$.", mq, [f"¿Qué sale si entra ${x0}$?", f"¿Qué entró si salió ${y1}$?",
            "Describe la máquina que deshace este proceso."]),
            "solucion": sol(f"${ro(T(m * x0 + n))}$", f"${ro(T((y1 - n) / m))}$", f"{ro('resta ' + T(n) if n > 0 else 'suma ' + T(-n))} y luego {ro('divide por ' + T(m))}"),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Máquinas en cadena", "Sigue el número por las dos máquinas y luego devuélvete.", actividad="practica", habilidad="Resolver problemas")
def i01_cadena(r, F, dif):
    a = r.choice([2, 3, 5])
    b = r.choice([1, 4, -3, 6])
    flecha = "-{Latex[length=1.8mm]}"
    tz = ("\\begin{tikzpicture}[font=\\small]\n"
          f"\\node (e) at (0,0) {{$x$}};\n\\node[draw, thick, rounded corners=3pt, fill=gray!10, minimum height=0.9cm] (m1) at (1.9,0) {{$\\cdot {a}$}};\n"
          f"\\node[draw, thick, rounded corners=3pt, fill=gray!10, minimum height=0.9cm] (m2) at (3.9,0) {{${'+' if b > 0 else '-'}{abs(b)}$}};\n"
          f"\\node (s) at (5.8,0) {{$y$}};\n\\draw[{flecha}, thick] (e) -- (m1);\n\\draw[{flecha}, thick] (m1) -- (m2);\n\\draw[{flecha}, thick] (m2) -- (s);\n"
          "\\end{tikzpicture}")
    m = F(tz)
    x0 = r.randint(-2, 6)
    y1 = a * r.randint(-2, 8) + b
    return {"enunciado": enun("El número $x$ pasa primero por una máquina y luego por la otra.", m, [f"Si $x={x0}$, ¿cuánto vale $y$?",
            f"Si $y={y1}$, ¿cuánto valía $x$?", "Escribe la función $f$ y su inversa $f^{-1}$."]),
            "solucion": sol(f"${ro(a * x0 + b)}$", f"${ro(T(Q(y1 - b, a)))}$", f"${ro(afin(Q(a), Q(b)))}$; ${ro(afin(Q(1, a), Q(-b, a), 'f^{-1}(x)'))}$"),
            "dificultad": "M"}


@plantilla("Detecta el error: deshacer la máquina", "Explica el error al deshacer la máquina y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def i01_error(r, F, dif):
    a, b = r.choice([2, 3, 4]), r.choice([3, 5, 7])
    mq = F(maquina("x", f"\\cdot{a}\\ \\text{{y luego}}\\ +{b}", "y", inversa=True))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"Para deshacer la máquina, {nom} primero divide por ${a}$ y después resta ${b}$.", mq),
            "solucion": f"Se deshace en orden inverso: primero {ro(f'restar {b}')} y después {ro(f'dividir por {a}')}. "
                        f"$f^{{-1}}(x)=\\dfrac{{x-{b}}}{{{a}}}$.", "dificultad": "M"}


# ================================================================== 02 · Tablas y pares ordenados
@plantilla("Pares de la inversa en un diagrama", "Escribe los pares de la función y los de su inversa.", habilidad="Representar")
def i02_sagital(r, F, dif):
    A_ = sorted(r.sample(range(-2, 7), 4))
    B_ = r.sample(range(-3, 12), 4)
    pares = list(zip(A_, B_))
    m = F(sagital(A_, sorted(B_), pares))
    return {"enunciado": enun("El diagrama representa una función $f$ de $A$ en $B$.", m, ["Escribe los pares de $f$.", "Escribe los pares de $f^{-1}$.",
            "¿Cuál es el dominio de $f^{-1}$?"]),
            "solucion": sol(f"${ro(', '.join(P(a, b) for a, b in pares))}$", f"${ro(', '.join(P(b, a) for a, b in pares))}$", f"${ro(conj(sorted(B_)))}$"),
            "dificultad": "B"}


@plantilla("Puntos de la función y de su inversa", "Escribe los puntos de la inversa y ubícalos en el mismo plano.", habilidad="Representar")
def i02_puntos(r, F, dif):
    pts = []
    while len(pts) < 3:
        q = (r.randint(-4, 4), r.randint(-4, 4))
        if q[0] != q[1] and q not in pts and all(q[0] != t[0] and q[1] != t[1] for t in pts):
            pts.append(q)
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: x, punteada=True, grosor=0.5, color="gris", nombre="$y=x$")
    for q, nm in zip(pts, "ABC"):
        p.punto(*q, f"${nm}$")
    m = F(p.figura())
    return {"enunciado": enun("Los puntos $A$, $B$ y $C$ pertenecen a una función $f$.", m, ["Escribe sus coordenadas.",
            "Escribe los puntos que corresponden a $f^{-1}$.", "¿Qué relación tienen con la recta $y=x$?"]),
            "solucion": sol(", ".join(f"${ro(P(*q))}$" for q in pts), ", ".join(f"${ro(P(q[1], q[0]))}$" for q in pts),
                            f"son {ro('simétricos respecto de la recta y = x')}"),
            "dificultad": "M"}


@plantilla("¿Tiene inversa?", "Decide si la función tiene inversa mirando si a dos elementos les llega la misma flecha.", habilidad="Argumentar")
def i02_tiene(r, F, dif):
    A_ = sorted(r.sample(range(-2, 7), 4))
    if r.random() < 0.5:
        B_ = sorted(r.sample(range(0, 10), 4))
        img = r.sample(B_, 4)
        tiene = True
    else:
        B_ = sorted(r.sample(range(0, 10), 4))
        img = r.sample(B_, 3)
        img.append(img[0])
        tiene = False
    pares = list(zip(A_, img))
    m = F(sagital(A_, B_, pares))
    rep = [b for b in B_ if img.count(b) > 1]
    return {"enunciado": enun("¿Tiene inversa la función $f$ de $A$ en $B$ del diagrama? Explica.", m),
            "solucion": (f"{ro('Sí')}: es biyectiva, cada elemento de $B$ recibe exactamente una flecha." if tiene else
                         f"{ro('No')}: ${rep[0]}$ recibe dos flechas (y algún elemento de $B$ no recibe ninguna), así que no es biyectiva."),
            "dificultad": "M"}


# ================================================================== 03 · Gráfico de la inversa
@plantilla("Reflejar en la recta y = x", "Usa los puntos de $f$ para obtener puntos de $f^{-1}$ y escribe la inversa.", habilidad="Representar")
def i03_reflejo(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    if m in (1, -1) and n == 0:
        return None
    p = g_inv(m, n, lim=5)
    pts = [q for q in red(m, n)][:2]
    for q in pts:
        p.punto(*q, f"${P(*q)}$")
    mq = F(p.figura())
    mi, ni = inv(m, n)
    return {"enunciado": enun("Observa la recta $f$ y los dos puntos marcados.", mq, ["¿Qué puntos pertenecen a $f^{-1}$?", "Escribe $f(x)$ y $f^{-1}(x)$."]),
            "solucion": sol(" y ".join(f"${ro(P(q[1], q[0]))}$" for q in pts), f"${ro(afin(m, n))}$; ${ro(afin(mi, ni, 'f^{-1}(x)'))}$"),
            "dificultad": "M"}


@plantilla("¿Cuál es la inversa?", "Identifica qué curva es la inversa de $f$ y justifica con un punto.", habilidad="Argumentar")
def i03_cual(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    if (mi, ni) == (m, n):
        return None
    falsa = (-m, n) if (-m, n) != (mi, ni) else (m, -n)
    curvas = [("g", mi, ni), ("h", falsa[0], falsa[1])]
    r.shuffle(curvas)
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva((lambda a, b: lambda x: float(a) * x + float(b))(curvas[0][1], curvas[0][2]), punteada=True, nombre=f"${curvas[0][0]}$")
    p.curva((lambda a, b: lambda x: float(a) * x + float(b))(curvas[1][1], curvas[1][2]), punteada="dotted", nombre=f"${curvas[1][0]}$")
    mq = F(p.figura())
    cual = next(c[0] for c in curvas if (c[1], c[2]) == (mi, ni))
    q = red(m, n)[0]
    return {"enunciado": enun("¿Cuál de las rectas $g$ o $h$ es la inversa de $f$?", mq),
            "solucion": f"${ro(cual)}$: por ejemplo, ${P(*q)}$ está en $f$ y ${P(q[1], q[0])}$ está en ${cual}$ (simétricos respecto de $y=x$).",
            "dificultad": "M"}


@plantilla("Inversa de una curva", "Escribe puntos de la inversa a partir de los puntos marcados en la curva.", habilidad="Representar")
def i03_curva(r, F, dif):
    b = r.choice([2, 3])
    k = r.choice([0, -1, 1])
    p = plano((-4, 9), (-4, 9))
    p.curva(lambda x: b ** x + k if x < 3.5 else None, nombre="$f$")
    p.curva(lambda x: x, punteada=True, grosor=0.5, color="gris", nombre="$y=x$")
    pts = [(x, b ** x + k) for x in (0, 1, 2) if b ** x + k <= 8]
    for q in pts:
        p.punto(*q)
    mq = F(p.figura())
    return {"enunciado": enun("Observa la curva $f$ y los puntos marcados.", mq, ["Escribe las coordenadas de los puntos.",
            "Escribe los puntos correspondientes de $f^{-1}$.", "¿Qué recta es eje de simetría entre $f$ y $f^{-1}$?"]),
            "solucion": sol(", ".join(f"${ro(P(*q))}$" for q in pts), ", ".join(f"${ro(P(q[1], q[0]))}$" for q in pts), f"${ro('y=x')}$"),
            "dificultad": "A" if dif == "A" else "M"}


# ================================================================== 04 · Inversa de la función lineal y afín
@plantilla("Inversa de la recta de la gráfica", "Escribe la función de la gráfica y calcula su inversa.", actividad="practica", habilidad="Resolver problemas")
def i04_calcula(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x + float(n))
    mq = F(p.figura())
    mi, ni = inv(m, n)
    return {"enunciado": enun("Observa la gráfica de la función afín $f$.", mq, ["Escribe $f(x)$.", "Despeja $x$ en $y=f(x)$ y escribe $f^{-1}(x)$."]),
            "solucion": sol(f"${ro(afin(m, n))}$", f"${ro(afin(mi, ni, 'f^{-1}(x)'))}$"), "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("Pendientes de f y de su inversa", "Compara las pendientes de $f$ y de $f^{-1}$.", habilidad="Argumentar")
def i04_pendientes(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    if (mi, ni) == (m, n):
        return None
    p = plano((-6, 6), (-6, 6))
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(lambda x: float(mi) * x + float(ni), punteada=True, nombre="$f^{-1}$")
    mq = F(p.figura())
    return {"enunciado": enun("En el plano están $f$ y su inversa $f^{-1}$.", mq, ["Calcula la pendiente de cada recta.", "¿Qué relación hay entre ellas?"]),
            "solucion": sol(f"$m_f={ro(T(m))}$, $m_{{f^{{-1}}}}={ro(T(mi))}$", f"una es {ro('el recíproco')} de la otra"), "dificultad": "M"}


@plantilla("Función lineal y su inversa", "Escribe la función lineal de la gráfica y su inversa.", habilidad="Modelar")
def i04_lineal(r, F, dif):
    m = r.choice([Q(2), Q(3), Q(-2), Q(1, 2), Q(-1, 3)])
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x)
    q = [t for t in red(m, Q(0)) if t[0] > 0][-1]
    p.punto(*q, f"${P(*q)}$")
    mq = F(p.figura())
    return {"enunciado": enun("La recta es la gráfica de una función lineal $f$.", mq, ["Escribe $f(x)$.", "Escribe $f^{-1}(x)$.", "¿Por qué punto pasan las dos?"]),
            "solucion": sol(f"${ro(afin(m, 0))}$", f"${ro(afin(1 / m, 0, 'f^{-1}(x)'))}$", f"${ro('(0,0)')}$"), "dificultad": "B" if m.denominator == 1 else "M"}


# ================================================================== 05 · Comprobar una inversa
@plantilla("¿Son inversas?", "Comprueba con dos puntos de la gráfica si $g$ es la inversa de $f$.", habilidad="Argumentar")
def i05_comprueba(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    es = r.random() < 0.5
    g = (mi, ni) if es else (mi, ni + r.choice([1, -1]))
    p = plano((-6, 6), (-6, 6))
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(lambda x: float(g[0]) * x + float(g[1]), punteada=True, nombre="$g$")
    mq = F(p.figura())
    q = red(m, n)[0]
    gq = g[0] * q[1] + g[1]
    return {"enunciado": enun(f"Las rectas son $f$ y ${afin(g[0], g[1], 'g(x)')}$.", mq, [f"Calcula $g(f({q[0]}))$.", "¿Es $g$ la inversa de $f$?"]),
            "solucion": sol(f"$f({q[0]})={T(q[1])}$ y $g({T(q[1])})={ro(T(gq))}$", ro("Sí" if es else "No") + (f": devuelve ${q[0]}$." if es else f": no devuelve ${q[0]}$.")),
            "dificultad": "M"}


@plantilla("Simetría con la recta y = x", "Decide si las curvas son simétricas respecto de la recta $y=x$.", habilidad="Argumentar")
def i05_simetria(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    es = r.random() < 0.5
    g = (mi, ni) if es else (-m, -n)
    if g == (m, n):
        return None
    p = plano((-6, 6), (-6, 6))
    p.curva(lambda x: x, punteada=True, grosor=0.5, color="gris", nombre="$y=x$")
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(lambda x: float(g[0]) * x + float(g[1]), punteada="dotted", nombre="$g$")
    mq = F(p.figura())
    q = red(m, n)[0]
    return {"enunciado": enun("¿Son $f$ y $g$ funciones inversas? Usa la recta $y=x$ y un punto para justificar.", mq),
            "solucion": (f"{ro('Sí')}: son simétricas respecto de $y=x$; por ejemplo ${P(*q)}$ está en $f$ y ${P(q[1], q[0])}$ en $g$." if es else
                         f"{ro('No')}: ${P(*q)}$ está en $f$ pero ${P(q[1], q[0])}$ no está en $g$."),
            "dificultad": "M"}


@plantilla("Composición con la gráfica", "Usa la gráfica para calcular las composiciones.", actividad="practica", habilidad="Resolver problemas")
def i05_compone(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    p = plano((-6, 6), (-6, 6))
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(lambda x: float(mi) * x + float(ni), punteada=True, nombre="$f^{-1}$")
    mq = F(p.figura())
    pts = red(m, n)
    a = pts[0]
    return {"enunciado": enun("En el plano están $f$ y $f^{-1}$.", mq, [f"Calcula $f^{{-1}}(f({a[0]}))$.", f"Calcula $f(f^{{-1}}({T(a[1])}))$.",
            "¿Qué observas?"]),
            "solucion": sol(f"${ro(a[0])}$", f"${ro(T(a[1]))}$", "al componer una función con su inversa se recupera el número inicial"),
            "dificultad": "M"}


# ================================================================== 06 · Inversa de la función cuadrática
@plantilla("Restringir el dominio", "Indica cómo restringir el dominio para que la parábola tenga inversa.", habilidad="Argumentar")
def i06_restringe(r, F, dif):
    h, k = r.randint(-2, 2), r.randint(-3, 1)
    p = plano((-5, 5), (-4, 6))
    p.curva(lambda x: (x - h) ** 2 + k, dom=(h, 5), extremos=[(h, True)])
    p.curva(lambda x: (x - h) ** 2 + k, dom=(-5, h), punteada=True)
    mq = F(p.figura())
    return {"enunciado": enun(f"La parábola $f(x)=(x{'-' if h > 0 else '+'}{abs(h)})^2{'+' if k >= 0 else '-'}{abs(k)}$ no tiene inversa en $\\mathbb{{R}}$. "
                              "Se conservó solo el tramo continuo.".replace("(x+0)", "x").replace("(x-0)", "x").replace("^2+0$", "^2$"), mq,
                              ["¿Por qué la parábola completa no tiene inversa?", "¿Cuál es el dominio del tramo continuo?", "¿Cuál es su recorrido?"]),
            "solucion": sol("hay valores de $y$ con dos preimágenes (no es inyectiva)", f"${ro(f'x\\geq {h}')}$", f"${ro(f'y\\geq {k}')}$"),
            "dificultad": "M"}


@plantilla("Rama de parábola y raíz cuadrada", "Relaciona la rama de parábola con su inversa, la raíz cuadrada.", habilidad="Representar")
def i06_raiz(r, F, dif):
    k = r.choice([0, 1, -1, 2])
    p = plano((-2, 8), (-2, 8))
    p.curva(lambda x: x * x + k, dom=(0, 3), extremos=[(0, True)], nombre="$f$")
    p.curva(lambda x: math.sqrt(x - k) if x >= k else None, dom=(k, 8), extremos=[(k, True)], punteada=True, nombre="$g$")
    p.curva(lambda x: x, grosor=0.4, color="gris", nombre="$y=x$")
    mq = F(p.figura())
    pt = (2, 4 + k)
    return {"enunciado": enun(f"La curva $f$ es $f(x)=x^2{'+' if k > 0 else '-'}{abs(k)}$ con $x\\geq 0$; $g$ es su inversa.".replace("+0", "").replace("-0", ""), mq,
                              [f"Si ${P(*pt)}$ está en $f$, ¿qué punto está en $g$?", "Escribe $g(x)$.", "¿Cuál es el dominio de $g$?"]),
            "solucion": sol(f"${ro(P(pt[1], pt[0]))}$", f"${ro(f'g(x)=\\sqrt{{x{-k if k < 0 else -k:+d}}}'.replace('+0', '').replace('x-0', 'x'))}$",
                            f"${ro(f'x\\geq {k}')}$"),
            "dificultad": "A"}


@plantilla("Detecta el error: inversa de la parábola", "Explica el error en la inversa propuesta.", actividad="detecta_el_error", habilidad="Argumentar")
def i06_error(r, F, dif):
    a = r.choice([1, 2])
    p = plano((-4, 4), (-2, 8))
    p.curva(lambda x: a * x * x)
    mq = F(p.figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que la inversa de $f(x)={'' if a == 1 else a}x^2$ en todo $\\mathbb{{R}}$ es $g(x)=\\sqrt{{{'x' if a == 1 else 'x/' + str(a)}}}$.", mq),
            "solucion": f"$f$ no es inyectiva en $\\mathbb{{R}}$ (por ejemplo $f(1)=f(-1)={a}$), así que {ro('no tiene inversa')}. "
                        f"Solo con $x\\geq 0$ su inversa es ${ro(f'g(x)=\\sqrt{{{chr(120) if a == 1 else chr(120) + "/" + str(a)}}}')}$.",
            "dificultad": "A"}


# ================================================================== 07 · Resolución de problemas
@plantilla("Conversión de unidades y su inversa", "Usa la gráfica de la conversión para responder y escribe la conversión inversa.",
           actividad="problema_rutinario", habilidad="Modelar")
def i07_conversion(r, F, dif):
    tasa = r.choice([800, 900, 1000])
    p = contexto((0, 10), (0, tasa * 10), "dólares", "pesos", px=1, py=1000, my=2000)
    p.curva(lambda x: tasa * x, dom=(0, 10))
    p.punto(5, 5 * tasa)
    mq = F(p.figura())
    q = r.choice([18000, 27000, 36000])
    return {"enunciado": enun("La gráfica convierte dólares a pesos chilenos.", mq, ["Escribe la función $P(d)$.", "Escribe la inversa $d(P)$.",
            f"¿Cuántos dólares son ${q}$ pesos?"]),
            "solucion": sol(f"${ro(f'P(d)={tasa}d')}$", f"${ro(f'd(P)=\\dfrac{{P}}{{{tasa}}}')}$", f"${ro(T(Q(q, tasa)))}$ dólares"), "dificultad": "M"}


@plantilla("Temperatura en dos escalas", "Lee la gráfica y usa la inversa para responder.", actividad="problema_rutinario", habilidad="Modelar")
def i07_temp(r, F, dif):
    p = contexto((0, 40), (0, 110), "°C", "°F", px=10, py=10, mx=10, my=20)
    p.curva(lambda c: 1.8 * c + 32, dom=(0, 40))
    p.punto(10, 50)
    p.punto(30, 86)
    mq = F(p.figura())
    f = r.choice([59, 68, 77, 95])
    return {"enunciado": enun("La recta convierte grados Celsius ($C$) a Fahrenheit ($F$). Pasa por $(10,50)$ y $(30,86)$.", mq,
                              ["Escribe $F(C)$.", "Escribe la inversa $C(F)$.", f"¿A cuántos °C equivalen ${f}$ °F?"]),
            "solucion": sol(f"${ro('F=1{,}8C+32')}$", f"${ro('C=\\dfrac{F-32}{1{,}8}')}$", f"${ro(int((f - 32) / 1.8))}$ °C"), "dificultad": "A" if dif == "A" else "M"}


@plantilla("Tarifa y su inversa", "Lee la tarifa en la gráfica y calcula con la función inversa.", actividad="problema_rutinario", habilidad="Modelar")
def i07_tarifa(r, F, dif):
    b, a = r.choice([500, 1000]), r.choice([200, 250, 300])
    p = contexto((0, 10), (0, 1000 * (-(-(b + a * 10) // 1000))), "minutos", "costo (\\$)", px=1, py=500, my=1000)
    p.curva(lambda x: b + a * x, dom=(0, 10))
    mq = F(p.figura())
    c = b + a * r.choice([12, 15, 20])
    return {"enunciado": enun("Una llamada cuesta un cargo fijo más un valor por minuto.", mq, ["Escribe el costo $C(t)$.", "Escribe la inversa $t(C)$.",
            f"¿Cuántos minutos se hablaron si se pagó ${c}$ pesos?"]),
            "solucion": sol(f"${ro(f'C(t)={a}t+{b}')}$", f"${ro(f'\\dfrac{{C-{b}}}{{{a}}}')}$", f"${ro((c - b) // a)}$ minutos"), "dificultad": "M"}


# ================================================================== 08 · Imagen y preimagen
@plantilla("Imagen y preimagen con f y su inversa", "Usa la gráfica de $f$ para calcular valores de $f^{-1}$.", habilidad="Resolver problemas")
def i08_valores(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x + float(n))
    mq = F(p.figura())
    pts = red(m, n)
    a, b = pts[0], pts[-1]
    return {"enunciado": enun("Observa la gráfica de $f$.", mq, [f"¿Cuánto vale $f({a[0]})$?", f"¿Cuánto vale $f^{{-1}}({T(b[1])})$?",
            f"¿Cuánto vale $f^{{-1}}({T(a[1])})$?"]),
            "solucion": sol(f"${ro(T(a[1]))}$", f"${ro(b[0])}$", f"${ro(a[0])}$"), "dificultad": "B" if m.denominator == 1 else "M"}


@plantilla("Dominio y recorrido de la inversa", "Lee el dominio y el recorrido de $f$ y deduce los de $f^{-1}$.", habilidad="Argumentar")
def i08_dominio(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    pts = red(m, n)
    a, b = pts[0], pts[-1]
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x + float(n), dom=(a[0], b[0]), extremos=[(a[0], True), (b[0], True)])
    mq = F(p.figura())
    lo, hi = sorted([a[1], b[1]])
    return {"enunciado": enun("La función $f$ está definida solo en el tramo dibujado (con sus extremos).", mq, ["Escribe el dominio y el recorrido de $f$.",
            "Escribe el dominio y el recorrido de $f^{-1}$."]),
            "solucion": sol(f"Dom: ${ro(f'[{a[0]},{b[0]}]')}$; Rec: ${ro(f'[{T(lo)},{T(hi)}]')}$", f"Dom: ${ro(f'[{T(lo)},{T(hi)}]')}$; Rec: ${ro(f'[{a[0]},{b[0]}]')}$"),
            "dificultad": "A"}


@plantilla("Preimagen leída en la inversa", "Lee la gráfica de $f^{-1}$ para encontrar preimágenes de $f$.", habilidad="Resolver problemas")
def i08_lee_inv(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    mi, ni = inv(m, n)
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(mi) * x + float(ni))
    mq = F(p.figura())
    pts = red(mi, ni)
    if len(pts) < 2:
        return None
    a = pts[0]
    return {"enunciado": enun("La gráfica es la de $f^{-1}$, la inversa de una función $f$.", mq, [f"¿Cuánto vale $f^{{-1}}({a[0]})$?",
            f"¿Qué número tiene imagen ${a[0]}$ en $f$?", f"¿Cuánto vale $f({T(a[1])})$?"]),
            "solucion": sol(f"${ro(T(a[1]))}$", f"${ro(T(a[1]))}$", f"${ro(a[0])}$"), "dificultad": "M"}


PLANTILLAS = {
    "01": [i01_maquina, i01_cadena, i01_error],
    "02": [i02_sagital, i02_puntos, i02_tiene],
    "03": [i03_reflejo, i03_cual, i03_curva],
    "04": [i04_calcula, i04_pendientes, i04_lineal],
    "05": [i05_comprueba, i05_simetria, i05_compone],
    "06": [i06_restringe, i06_raiz, i06_error],
    "07": [i07_conversion, i07_temp, i07_tarifa],
    "08": [i08_valores, i08_dominio, i08_lee_inv],
}
