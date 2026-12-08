"""1M-ALG-RECTA · Ecuación de la recta: ejercicios con puntos y rectas en el plano."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import (NOMBRES, P, S, T, afin, dat_recta, enun, expr, g_recta, plano, plantilla, red, ro, sol)


def puntos(r, n=2, lim=5):
    out = []
    while len(out) < n:
        p = (r.randint(-lim + 1, lim - 1), r.randint(-lim + 1, lim - 1))
        if p not in out and p != (0, 0):
            out.append(p)
    return out


def g_puntos(pts, nombres="ABCD", lim=5):
    p = plano((-lim, lim), (-lim, lim))
    for (x, y), n in zip(pts, nombres):
        p.punto(x, y, f"${n}$")
    return p


def general(m, n):
    """Forma general ax+by+c=0 con enteros y a>0 de y=mx+n."""
    d = math.lcm(m.denominator, n.denominator)
    a, b, c = m * d, Q(-d), n * d
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    return f"{expr((a, 'x'), (b, 'y'), (c, ''))}=0"


# ================================================================== 01 · Plano cartesiano y puntos
@plantilla("Coordenadas de puntos", "Escribe las coordenadas de cada punto e indica en qué cuadrante está.")
def r01_leer(r, F, dif):
    pts = puntos(r, 4)
    m = F(g_puntos(pts).figura())

    def cuad(x, y):
        if x == 0 or y == 0:
            return "sobre un eje"
        return {(1, 1): "I", (-1, 1): "II", (-1, -1): "III", (1, -1): "IV"}[(1 if x > 0 else -1, 1 if y > 0 else -1)]
    return {"enunciado": enun("Observa los puntos $A$, $B$, $C$ y $D$.", m),
            "solucion": "; ".join(f"${n}{ro(P(x, y))}$: {ro(cuad(x, y))}" for (x, y), n in zip(pts, "ABCD")) + ".", "dificultad": "B"}


@plantilla("Punto medio en el plano", "Lee las coordenadas de los extremos y calcula el punto medio del segmento.", actividad="practica", habilidad="Resolver problemas")
def r01_medio(r, F, dif):
    a, b = puntos(r, 2)
    if (a[0] + b[0]) % 2 and dif == "B":
        return None
    p = g_puntos([a, b])
    p.segmento(a, b, "tinta, thick")
    m = F(p.figura())
    mx, my = Q(a[0] + b[0], 2), Q(a[1] + b[1], 2)
    return {"enunciado": enun("Calcula el punto medio del segmento $AB$.", m),
            "solucion": f"$M=\\left(\\dfrac{{{a[0]}+{S(b[0])}}}{{2}},\\dfrac{{{a[1]}+{S(b[1])}}}{{2}}\\right)={ro(P(mx, my))}$.",
            "dificultad": "B" if mx.denominator == 1 and my.denominator == 1 else "M"}


@plantilla("Vértice que falta", "Encuentra las coordenadas del vértice que falta para completar la figura.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def r01_vertice(r, F, dif):
    x0, y0 = r.randint(-4, 0), r.randint(-4, 0)
    w, h = r.randint(2, 4), r.randint(2, 4)
    A_, B_, C_, D_ = (x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)
    falta = r.choice([B_, C_, D_])
    pts = [q for q in (A_, B_, C_, D_) if q != falta]
    p = g_puntos(pts, "ABC")
    m = F(p.figura())
    return {"enunciado": enun("Los puntos $A$, $B$ y $C$ son tres vértices de un rectángulo de lados paralelos a los ejes. "
                              "¿Cuál es el cuarto vértice?", m),
            "solucion": f"${ro(P(*falta))}$", "dificultad": "M"}


# ================================================================== 02 · Distancia entre dos puntos
@plantilla("Distancia entre dos puntos en el plano", "Calcula la distancia entre los dos puntos marcados.", actividad="practica", habilidad="Resolver problemas")
def r02_dist(r, F, dif):
    for _ in range(100):
        a, b = puntos(r, 2)
        dx, dy = b[0] - a[0], b[1] - a[1]
        d2 = dx * dx + dy * dy
        ok = math.isqrt(d2) ** 2 == d2
        if dif == "B" and (dx == 0 or dy == 0):
            break
        if dif != "B" and ok and dx and dy:
            break
        if dif == "A" and dx and dy:
            break
    p = g_puntos([a, b])
    p.segmento(a, b, "tinta, thick")
    m = F(p.figura())
    rr = math.isqrt(d2)
    res = str(rr) if rr * rr == d2 else f"\\sqrt{{{d2}}}"
    return {"enunciado": enun("Calcula la longitud del segmento $AB$.", m),
            "solucion": f"$d=\\sqrt{{{S(dx)}^2+{S(dy)}^2}}={ro(res)}$.", "dificultad": "B" if dx == 0 or dy == 0 else ("M" if rr * rr == d2 else "A")}


@plantilla("Perímetro de un triángulo en el plano", "Calcula el perímetro del triángulo usando la distancia entre puntos.", actividad="problema_rutinario", habilidad="Resolver problemas")
def r02_perimetro(r, F, dif):
    x0, y0 = r.randint(-4, 0), r.randint(-4, 0)
    a, b = r.choice([(3, 4), (4, 3), (6, 8), (8, 6)])
    if x0 + a > 4 or y0 + b > 4:
        return None
    A_, B_, C_ = (x0, y0), (x0 + a, y0), (x0, y0 + b)
    p = g_puntos([A_, B_, C_], "ABC")
    p.segmento(A_, B_, "tinta, thick"); p.segmento(B_, C_, "tinta, thick"); p.segmento(C_, A_, "tinta, thick")
    m = F(p.figura())
    c = int(math.hypot(a, b))
    return {"enunciado": enun("Calcula el perímetro del triángulo $ABC$.", m),
            "solucion": f"$AB={a}$, $AC={b}$, $BC=\\sqrt{{{a}^2+{b}^2}}={c}$. Perímetro: ${ro(a + b + c)}$.", "dificultad": "M"}


@plantilla("¿Qué punto está más cerca?", "Compara distancias para decidir qué punto está más cerca de $P$.", habilidad="Argumentar")
def r02_cerca(r, F, dif):
    P_, A_, B_ = puntos(r, 3)
    da = (A_[0] - P_[0]) ** 2 + (A_[1] - P_[1]) ** 2
    db = (B_[0] - P_[0]) ** 2 + (B_[1] - P_[1]) ** 2
    if da == db:
        return None
    m = F(g_puntos([P_, A_, B_], "PAB").figura())
    cerca = "A" if da < db else "B"
    return {"enunciado": enun("¿Cuál de los puntos $A$ o $B$ está más cerca de $P$? Justifica con un cálculo.", m),
            "solucion": f"$PA=\\sqrt{{{da}}}$ y $PB=\\sqrt{{{db}}}$: está más cerca ${ro(cerca)}$.", "dificultad": "M"}


# ================================================================== 03 · Pendiente de una recta
@plantilla("Pendiente con dos puntos de la recta", "Calcula la pendiente de la recta usando los dos puntos marcados.", actividad="practica", habilidad="Resolver problemas")
def r03_dos(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    pts = red(m, n)
    a, b = pts[0], pts[-1]
    m_ = F(g_recta(m, n, [(a[0], a[1], f"$A{P(*a)}$"), (b[0], b[1], f"$B{P(*b)}$")]).figura())
    return {"enunciado": enun("Calcula la pendiente de la recta que pasa por $A$ y $B$.", m_),
            "solucion": f"$m=\\dfrac{{{T(b[1])}-{S(a[1])}}}{{{T(b[0])}-{S(a[0])}}}={ro(T(m))}$.", "dificultad": "B" if m.denominator == 1 else "M"}


@plantilla("Signo de la pendiente", "Indica el signo de la pendiente de cada recta.", habilidad="Argumentar")
def r03_signo(r, F, dif):
    ms = r.sample([Q(2), Q(-1), Q(0), Q(1, 2), Q(-2), Q(1)], 3)
    p = plano((-5, 5), (-5, 5))
    estilos = [{}, {"punteada": True}, {"grosor": 0.6}]
    for k, (mm, nom) in enumerate(zip(ms, ["$L_1$", "$L_2$", "$L_3$"])):
        nn = r.randint(-2, 2)
        p.curva((lambda a, b: lambda x: float(a) * x + b)(mm, nn), nombre=nom, **estilos[k])
    m_ = F(p.figura())

    def sg(v):
        return "positiva" if v > 0 else ("negativa" if v < 0 else "cero")
    return {"enunciado": enun("¿La pendiente de cada recta $L_1$, $L_2$ y $L_3$ es positiva, negativa o cero?", m_),
            "solucion": "; ".join(f"$L_{i + 1}$: {ro(sg(v))}" for i, v in enumerate(ms)) + ".", "dificultad": "B"}


@plantilla("Pendiente con el triángulo de la cuadrícula", "Cuenta en la cuadrícula cuánto sube (o baja) la recta y cuánto avanza, y calcula la pendiente.")
def r03_cuenta(r, F, dif):
    m, n = dat_recta(r, enteras=False)
    pts = red(m, n)
    a = pts[0]
    b = (a[0] + m.denominator, a[1] + m.numerator)
    p = g_recta(m, n, [a, b])
    p.segmento(a, (b[0], a[1]), "tinta, dashed, thin")
    p.segmento((b[0], a[1]), b, "tinta, dashed, thin")
    m_ = F(p.figura())
    return {"enunciado": enun("Observa el triángulo segmentado dibujado bajo la recta.", m_, ["¿Cuánto avanza horizontalmente?",
            "¿Cuánto sube o baja?", "¿Cuál es la pendiente?"]),
            "solucion": sol(f"${ro(m.denominator)}$", f"${ro(m.numerator)}$" + (" (baja)" if m < 0 else " (sube)"), f"$m={ro(T(m))}$"),
            "dificultad": "M"}


# ================================================================== 04 · Forma explícita
@plantilla("Ecuación explícita desde la gráfica", "Escribe la ecuación de la recta en forma explícita $y=mx+n$.", habilidad="Modelar")
def r04_escribe(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Escribe la ecuación de la recta.", m_),
            "solucion": f"$n={T(n)}$ (corte con el eje $Y$) y $m={T(m)}$: ${ro(afin(m, n, 'y'))}$.", "dificultad": "B" if m.denominator == 1 else "M"}


@plantilla("¿Qué recta es cuál?", "Relaciona cada recta con su ecuación explícita.", habilidad="Argumentar")
def r04_relaciona(r, F, dif):
    (m1, n1), (m2, n2) = dat_recta(r), dat_recta(r)
    if m1 == m2 or n1 == n2:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m1) * x + float(n1), nombre="$L_1$")
    p.curva(lambda x: float(m2) * x + float(n2), punteada=True, nombre="$L_2$")
    m_ = F(p.figura())
    e = [afin(m1, n1, "y"), afin(m2, n2, "y")]
    r.shuffle(e)
    return {"enunciado": enun(f"Las ecuaciones de las rectas son ${e[0]}$ e ${e[1]}$. ¿Cuál corresponde a $L_1$ y cuál a $L_2$? Justifica.", m_),
            "solucion": f"$L_1$: ${ro(afin(m1, n1, 'y'))}$ (corta al eje $Y$ en ${T(n1)}$); $L_2$: ${ro(afin(m2, n2, 'y'))}$.", "dificultad": "M"}


@plantilla("Detecta el error: forma explícita", "Explica el error en la ecuación y escribe la correcta.", actividad="detecta_el_error", habilidad="Argumentar")
def r04_error(r, F, dif):
    m, n = dat_recta(r, cruce_x=True)
    x0 = -n / m
    if x0 == n:
        return None
    m_ = F(g_recta(m, n).figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} escribió ${afin(m, x0, 'y')}$ como ecuación de esta recta, usando el punto donde corta al eje $X$ como $n$.", m_),
            "solucion": f"$n$ es el corte con el eje $Y$, no con el eje $X$. La ecuación correcta es ${ro(afin(m, n, 'y'))}$.", "dificultad": "A"}


# ================================================================== 05 · Forma punto-pendiente
@plantilla("Recta por un punto con pendiente dada", "Usa el punto marcado y la pendiente para escribir la ecuación de la recta.", actividad="practica", habilidad="Modelar")
def r05_punto(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    pts = [q for q in red(m, n) if q[0] != 0]
    a = r.choice(pts)
    m_ = F(g_recta(m, n, [(a[0], a[1], f"${P(*a)}$")]).figura())
    return {"enunciado": enun(f"La recta tiene pendiente $m={T(m)}$ y pasa por el punto marcado.", m_, ["Escribe su ecuación en la forma $y-y_1=m(x-x_1)$.",
            "Despeja $y$."]),
            "solucion": sol(f"${ro(f'y-{S(a[1])}={T(m)}(x-{S(a[0])})')}$", f"${ro(afin(m, n, 'y'))}$"), "dificultad": "M"}


@plantilla("Lee la pendiente y un punto", "Lee en la gráfica la pendiente y un punto, y escribe la ecuación punto-pendiente.", habilidad="Modelar")
def r05_lee(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    pts = red(m, n)
    m_ = F(g_recta(m, n).figura())
    a = pts[-1]
    return {"enunciado": enun("Escribe una ecuación punto-pendiente de la recta.", m_),
            "solucion": f"Con $m={T(m)}$ y el punto ${P(*a)}$: ${ro(f'y-{S(a[1])}={T(m)}(x-{S(a[0])})')}$ (sirve cualquier punto de la recta).",
            "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("Recta paralela por un punto", "Escribe la ecuación de la recta paralela a $L$ que pasa por el punto marcado.", actividad="problema_rutinario", habilidad="Resolver problemas")
def r05_paralela(r, F, dif):
    m, n = dat_recta(r, enteras=True)
    for _ in range(50):
        q = (r.randint(-3, 3), r.randint(-3, 3))
        if q[1] != m * q[0] + n:
            break
    n2 = q[1] - m * q[0]
    p = g_recta(m, n, [(q[0], q[1], f"$Q{P(*q)}$")], nombre="$L$")
    m_ = F(p.figura())
    return {"enunciado": enun("Observa la recta $L$ y el punto $Q$.", m_, ["¿Cuál es la pendiente de $L$?", "Escribe la recta paralela a $L$ que pasa por $Q$."]),
            "solucion": sol(f"$m={ro(T(m))}$", f"$y-{S(q[1])}={T(m)}(x-{S(q[0])})$, es decir, ${ro(afin(m, n2, 'y'))}$."), "dificultad": "A"}


# ================================================================== 06 · Recta que pasa por dos puntos
@plantilla("Recta por dos puntos marcados", "Escribe la ecuación de la recta que pasa por los dos puntos.", actividad="practica", habilidad="Modelar")
def r06_dos(r, F, dif):
    for _ in range(100):
        a, b = puntos(r, 2)
        if a[0] != b[0]:
            break
    m = Q(b[1] - a[1], b[0] - a[0])
    n = a[1] - m * a[0]
    if dif == "B" and m.denominator != 1:
        return None
    m_ = F(g_puntos([a, b]).figura())
    return {"enunciado": enun("Escribe la ecuación de la recta que pasa por $A$ y $B$.", m_),
            "solucion": f"$m=\\dfrac{{{b[1]}-{S(a[1])}}}{{{b[0]}-{S(a[0])}}}={T(m)}$; ${ro(afin(m, n, 'y'))}$.", "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("¿Están alineados?", "Decide si los tres puntos están en una misma recta.", habilidad="Argumentar")
def r06_alineados(r, F, dif):
    m, n = dat_recta(r)
    pts = red(m, n)
    if len(pts) < 3:
        return None
    a, b, c = r.sample(pts, 3)
    al = r.random() < 0.5
    if not al:
        c = (c[0], c[1] + r.choice([1, -1]))
        if abs(c[1]) > 4:
            return None
    m_ = F(g_puntos([a, b, c], "ABC").figura())
    mab = Q(b[1] - a[1], b[0] - a[0])
    mac = Q(c[1] - a[1], c[0] - a[0])
    return {"enunciado": enun("¿Están $A$, $B$ y $C$ en una misma recta? Justifica con las pendientes.", m_),
            "solucion": f"$m_{{AB}}={T(mab)}$ y $m_{{AC}}={T(mac)}$: {ro('sí, están alineados' if al else 'no están alineados')}.", "dificultad": "M"}


@plantilla("Recta entre dos lugares", "Modela con una recta los dos datos marcados y responde.", actividad="problema_rutinario", habilidad="Modelar")
def r06_ctx(r, F, dif):
    import comun as C
    t1, t2 = 1, r.choice([3, 4])
    v0 = r.choice([10, 20, 30])
    a = r.choice([5, 10, 15])
    y1, y2 = v0 + a * t1, v0 + a * t2
    p = C.contexto((0, 6), (0, 10 * (-(-(v0 + a * 6) // 10))), "tiempo (h)", "distancia (km)", px=1, py=10, my=20)
    p.punto(t1, y1, f"$({t1},{y1})$")
    p.punto(t2, y2, f"$({t2},{y2})$")
    p.curva(lambda x: v0 + a * x, dom=(0, 6), punteada=True)
    m_ = F(p.figura())
    return {"enunciado": enun("Un ciclista avanza a rapidez constante. Los puntos marcados son dos registros de su distancia al punto de partida.", m_,
                              ["Calcula la pendiente e interprétala.", "Escribe la ecuación de la recta.", "¿A qué distancia estaba al inicio?"]),
            "solucion": sol(f"$m={ro(a)}$: avanza {a} km por hora", f"${ro(f'y={a}x+{v0}')}$", f"a ${ro(v0)}$ km"), "dificultad": "M"}


# ================================================================== 07 · Forma general
@plantilla("Forma general desde la gráfica", "Escribe la ecuación de la recta en forma general $ax+by+c=0$.", habilidad="Modelar")
def r07_escribe(r, F, dif):
    m, n = dat_recta(r, enteras=dif == "B")
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Escribe la ecuación de la recta en forma explícita y luego en forma general.", m_),
            "solucion": f"${afin(m, n, 'y')}$, es decir, ${ro(general(m, n))}$.", "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("¿Qué recta tiene esta ecuación general?", "Despeja $y$ en la ecuación general y decide cuál recta le corresponde.", habilidad="Argumentar")
def r07_cual(r, F, dif):
    (m1, n1), (m2, n2) = dat_recta(r), dat_recta(r)
    if m1 == m2 or n1 == n2:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m1) * x + float(n1), nombre="$L_1$")
    p.curva(lambda x: float(m2) * x + float(n2), punteada=True, nombre="$L_2$")
    m_ = F(p.figura())
    cual = r.choice([1, 2])
    mm, nn = (m1, n1) if cual == 1 else (m2, n2)
    return {"enunciado": enun(f"¿Cuál de las rectas tiene ecuación ${general(mm, nn)}$?", m_),
            "solucion": f"Despejando, ${afin(mm, nn, 'y')}$: es ${ro(f'L_{cual}')}$.", "dificultad": "M"}


@plantilla("Coeficientes de la forma general", "Lee los cortes con los ejes y comprueba que cumplen la ecuación general.", actividad="practica", habilidad="Resolver problemas")
def r07_cortes(r, F, dif):
    m, n = dat_recta(r, cruce_x=True)
    x0 = -n / m
    m_ = F(g_recta(m, n).figura())
    g = general(m, n)
    return {"enunciado": enun(f"La recta tiene ecuación ${g}$.", m_, ["Lee en la gráfica sus cortes con los ejes.", "Reemplaza cada punto en la ecuación y comprueba."]),
            "solucion": sol(f"${ro(P(0, n))}$ y ${ro(P(x0, 0))}$", "Ambos puntos cumplen la ecuación (el lado izquierdo da $0$)."), "dificultad": "M"}


# ================================================================== 08 · Rectas horizontales y verticales
@plantilla("Rectas horizontales y verticales", "Escribe la ecuación de cada recta.")
def r08_ecuaciones(r, F, dif):
    a, b = r.choice([v for v in range(-4, 5) if v]), r.choice([v for v in range(-4, 5) if v])
    p = plano((-5, 5), (-5, 5))
    p.segmento((a, -5), (a, 5), "azul, line width=1.1pt")
    p.curva(lambda x: b, punteada=True)
    m_ = F(p.figura())
    return {"enunciado": enun("Observa la recta vertical (trazo continuo) y la horizontal (trazo segmentado).", m_, ["Escribe la ecuación de cada una.",
            "¿En qué punto se cortan?"]),
            "solucion": sol(f"vertical: ${ro(f'x={a}')}$; horizontal: ${ro(f'y={b}')}$", f"${ro(P(a, b))}$"), "dificultad": "B"}


@plantilla("Pendiente de rectas especiales", "Indica la pendiente de cada recta y explica.", habilidad="Argumentar")
def r08_pendiente(r, F, dif):
    a, b = r.choice([v for v in range(-4, 5) if v]), r.choice([v for v in range(-4, 5) if v])
    p = plano((-5, 5), (-5, 5))
    p.segmento((a, -5), (a, 5), "azul, line width=1.1pt")
    p.curva(lambda x: b, punteada=True)
    p.punto(a, b)
    m_ = F(p.figura())
    return {"enunciado": enun("¿Cuál es la pendiente de la recta horizontal (segmentada)? ¿Y la de la vertical (continua)? Explica con dos puntos de cada una.", m_),
            "solucion": f"Horizontal: $m={ro('0')}$ (no cambia $y$). Vertical: {ro('no tiene pendiente')} (no cambia $x$ y se dividiría por $0$).",
            "dificultad": "M"}


@plantilla("Región entre rectas", "Usa las rectas para describir el rectángulo que forman.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def r08_rect(r, F, dif):
    x1, x2 = sorted(r.sample(range(-4, 5), 2))
    y1, y2 = sorted(r.sample(range(-4, 5), 2))
    if x2 - x1 < 2 or y2 - y1 < 2:
        return None
    p = plano((-5, 5), (-5, 5))
    for x in (x1, x2):
        p.segmento((x, -5), (x, 5), "azul, line width=1pt")
    for y in (y1, y2):
        p.segmento((-5, y), (5, y), "azul, line width=1pt, dashed")
    m_ = F(p.figura())
    return {"enunciado": enun("Las cuatro rectas forman un rectángulo.", m_, ["Escribe la ecuación de cada recta.", "Escribe los vértices del rectángulo.", "Calcula su área."]),
            "solucion": sol(f"${ro(f'x={x1}')}$, ${ro(f'x={x2}')}$, ${ro(f'y={y1}')}$, ${ro(f'y={y2}')}$",
                            ", ".join(f"${ro(P(x, y))}$" for x, y in ((x1, y1), (x2, y1), (x2, y2), (x1, y2))), f"${ro((x2 - x1) * (y2 - y1))}$"),
            "dificultad": "M"}


# ================================================================== 09 · Representación gráfica
@plantilla("¿Qué gráfica corresponde a la ecuación?", "Elige la gráfica que corresponde a la ecuación y explica cómo lo decidiste.", habilidad="Argumentar")
def r09_paneles(r, F, dif):
    import comun as C
    m, n = dat_recta(r)
    otros = [(-m, n), (m, -n), (1 / m if m != 0 else Q(2), n)]
    if len({(m, n)} | set(otros)) < 4:
        return None
    todas = [(m, n)] + otros
    orden = list(range(4))
    r.shuffle(orden)
    pl = []
    for k in orden:
        q = C.A.Plano((-4, 4), (-4, 4), ancho=2.9, marcas=(2, 2))
        mm, nn = todas[k]
        q.curva((lambda a, b: lambda x: float(a) * x + float(b))(mm, nn))
        pl.append(q)
    m_ = F(C.A.paneles(pl))
    cual = ["I", "II", "III", "IV"][orden.index(0)]
    return {"enunciado": enun(f"¿Cuál de las gráficas I a IV corresponde a ${afin(m, n, 'y')}$?", m_),
            "solucion": f"{ro(cual)}: corta al eje $Y$ en ${T(n)}$ y tiene pendiente ${T(m)}$.", "dificultad": "M"}


@plantilla("Intersección de dos rectas", "Lee en la gráfica el punto donde se cortan las rectas y compruébalo en las ecuaciones.", habilidad="Resolver problemas")
def r09_corte(r, F, dif):
    for _ in range(100):
        (m1, n1), (m2, n2) = dat_recta(r, enteras=True), dat_recta(r, enteras=True)
        if m1 == m2:
            continue
        x = (n2 - n1) / (m1 - m2)
        y = m1 * x + n1
        if x.denominator == 1 and y.denominator == 1 and abs(x) <= 4 and abs(y) <= 4:
            break
    else:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda t: float(m1) * t + float(n1), nombre=f"${afin(m1, n1, 'y')}$")
    p.curva(lambda t: float(m2) * t + float(n2), punteada=True, nombre=f"${afin(m2, n2, 'y')}$")
    m_ = F(p.figura())
    return {"enunciado": enun("Observa las dos rectas.", m_, ["¿En qué punto se cortan?", "Comprueba que ese punto cumple ambas ecuaciones."]),
            "solucion": sol(f"${ro(P(x, y))}$", f"${T(m1)}\\cdot{S(x)}{'+' if n1 >= 0 else '-'}{T(abs(n1))}={T(y)}$ y "
                            f"${T(m2)}\\cdot{S(x)}{'+' if n2 >= 0 else '-'}{T(abs(n2))}={T(y)}$."),
            "dificultad": "M"}


@plantilla("Rectas paralelas y perpendiculares", "Compara las pendientes para decidir si las rectas son paralelas, perpendiculares o ninguna de las dos.", habilidad="Argumentar")
def r09_relacion(r, F, dif):
    m = r.choice([Q(1), Q(2), Q(-1), Q(1, 2), Q(-2)])
    tipo = r.choice(["par", "perp", "nada"])
    m2 = m if tipo == "par" else (-1 / m if tipo == "perp" else m + r.choice([1, -1]))
    n1, n2 = r.randint(-3, 3), r.randint(-3, 3)
    if tipo == "par" and n1 == n2:
        return None
    p = plano((-5, 5), (-5, 5))
    p.curva(lambda x: float(m) * x + n1, nombre="$L_1$")
    p.curva(lambda x: float(m2) * x + n2, punteada=True, nombre="$L_2$")
    m_ = F(p.figura())
    t = {"par": "paralelas (igual pendiente)", "perp": "perpendiculares (el producto de las pendientes es $-1$)", "nada": "ni paralelas ni perpendiculares"}[tipo]
    return {"enunciado": enun("Observa las rectas $L_1$ y $L_2$.", m_, ["Calcula la pendiente de cada una.", "¿Son paralelas, perpendiculares o ninguna de las dos?"]),
            "solucion": sol(f"$m_1={ro(T(m))}$, $m_2={ro(T(m2))}$", ro(t)), "dificultad": "A" if tipo == "perp" else "M"}


PLANTILLAS = {
    "01": [r01_leer, r01_medio, r01_vertice],
    "02": [r02_dist, r02_perimetro, r02_cerca],
    "03": [r03_dos, r03_signo, r03_cuenta],
    "04": [r04_escribe, r04_relaciona, r04_error],
    "05": [r05_punto, r05_lee, r05_paralela],
    "06": [r06_dos, r06_alineados, r06_ctx],
    "07": [r07_escribe, r07_cual, r07_cortes],
    "08": [r08_ecuaciones, r08_pendiente, r08_rect],
    "09": [r09_paneles, r09_corte, r09_relacion],
}
