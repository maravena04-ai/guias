"""3M-ALG-FEXP · Función exponencial: ejercicios que se responden mirando la curva."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as Q

from comun import (A, NOMBRES, D, P, T, contexto, enun, plano, plantilla, ro, sol)

BASES = [Q(2), Q(3), Q(1, 2), Q(1, 3)]


def bt(b):
    return T(b) if Q(b).denominator == 1 else f"\\left({T(b)}\\right)"


def fexp(b, h=0, k=0, a=1):
    return lambda x: float(a) * float(b) ** (x - h) + float(k)


def g_exp(b, h=0, k=0, a=1, xr=(-4, 4), yr=(-2, 9), puntos=(), asintota=True, ancho=4.4):
    p = plano(xr, yr, ancho=ancho)
    p.curva(fexp(b, h, k, a))
    if asintota and k != 0:
        p.asintota(y=float(k))
    for q in puntos:
        p.punto(*q)
    return p


def expr_exp(b, h=0, k=0, a=1, lhs="f(x)"):
    e = "x" if h == 0 else (f"x-{h}" if h > 0 else f"x+{-h}")
    s = ("" if a == 1 else ("-" if a == -1 else T(a))) + f"{bt(b)}^{{{e}}}"
    if k:
        s += ("+" if k > 0 else "-") + str(abs(k))
    return f"{lhs}={s}"


def pts_enteros(b, h=0, k=0, a=1, xr=(-4, 4), ymax=9):
    out = []
    for x in range(xr[0], xr[1] + 1):
        y = Q(a) * Q(b) ** (x - h) + k
        if y.denominator == 1 and -2 <= y <= ymax:
            out.append((x, int(y)))
    return out


# ================================================================== 01 · Función exponencial básica
@plantilla("Base de la exponencial desde la gráfica", "Lee los puntos de la gráfica y encuentra la base de la función.", habilidad="Resolver problemas")
def x01_base(r, F, dif):
    b = r.choice(BASES)
    pts = pts_enteros(b)[:3] if b > 1 else pts_enteros(b)[-3:]
    m = F(g_exp(b, puntos=pts).figura())
    return {"enunciado": enun("La gráfica corresponde a $f(x)=b^x$ y pasa por los puntos marcados.", m, ["Escribe las coordenadas de los puntos.",
            "¿Cuánto vale $b$?", "Escribe $f(x)$."]),
            "solucion": sol(", ".join(f"${ro(P(*q))}$" for q in pts), f"$b={ro(T(b))}$", f"${ro(expr_exp(b))}$"), "dificultad": "B"}


@plantilla("Evaluar con la gráfica y la fórmula", "Calcula valores de la función y compáralos con la gráfica.", actividad="practica", habilidad="Resolver problemas")
def x01_evalua(r, F, dif):
    b = r.choice([Q(2), Q(3)])
    m = F(g_exp(b).figura())
    xs = r.sample([-2, -1, 0, 1, 2], 3)
    return {"enunciado": enun(f"La gráfica es la de ${expr_exp(b)}$.", m, [f"Calcula $f({x})$." for x in xs]),
            "solucion": sol(*[f"${ro(T(b ** x))}$" for x in xs]), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Exponencial o no", "Decide cuáles gráficas pueden ser de una función exponencial $f(x)=b^x$ y explica.", habilidad="Argumentar")
def x01_cual(r, F, dif):
    curvas = [("exp", lambda x: 2 ** x), ("exp", lambda x: 0.5 ** x), ("lin", lambda x: x + 1), ("cuad", lambda x: 0.5 * x * x),
              ("exp", lambda x: 3 ** x), ("cuad", lambda x: 4 - x * x)]
    el = r.sample(curvas, 4)
    if not any(t == "exp" for t, _ in el) or all(t == "exp" for t, _ in el):
        return None
    pl = []
    for _, f in el:
        q = A.Plano((-3, 3), (-2, 6), ancho=2.9, marcas=(1, 2))
        q.curva(f)
        pl.append(q)
    m = F(A.paneles(pl))
    resp = ", ".join(n for n, (t, _) in zip(["I", "II", "III", "IV"], el) if t == "exp")
    return {"enunciado": enun("¿Cuáles de las gráficas I a IV pueden ser de una función $f(x)=b^x$?", m),
            "solucion": f"{ro(resp)}: pasan por $(0,1)$, quedan sobre el eje $X$ y se acercan a él sin tocarlo.", "dificultad": "M"}


# ================================================================== 02 · Gráfica, asíntota y monotonía
@plantilla("Características de la gráfica", "Describe la gráfica: dominio, recorrido, asíntota y monotonía.")
def x02_carac(r, F, dif):
    b = r.choice(BASES)
    k = r.choice([0, 0, 1, -1, 2, -2]) if dif != "B" else 0
    m = F(g_exp(b, k=k).figura())
    return {"enunciado": enun("Observa la gráfica de la función exponencial $f$.", m, ["¿Es creciente o decreciente?", "¿Cuál es su asíntota?", "¿Cuál es su recorrido?"]),
            "solucion": sol(ro("creciente" if b > 1 else "decreciente"), f"${ro(f'y={k}')}$", f"${ro(f'\\left]{k},+\\infty\\right[')}$"),
            "dificultad": "B" if k == 0 else "M"}


@plantilla("Dos exponenciales", "Compara las dos funciones exponenciales.", habilidad="Argumentar")
def x02_dos(r, F, dif):
    b1, b2 = r.sample(BASES, 2)
    p = plano((-4, 4), (-1, 9), ancho=4.4)
    p.curva(fexp(b1), nombre="$f$")
    p.curva(fexp(b2), punteada=True, nombre="$g$")
    m = F(p.figura())
    return {"enunciado": enun("Las curvas son $f(x)=a^x$ y $g(x)=b^x$.", m, ["¿Qué punto tienen en común?", "¿Cuál es creciente y cuál decreciente?",
            "¿Qué se puede decir de $a$ y $b$?"]),
            "solucion": sol(f"${ro('(0,1)')}$", f"$f$: {ro('creciente' if b1 > 1 else 'decreciente')}; $g$: {ro('creciente' if b2 > 1 else 'decreciente')}",
                            f"$a={T(b1)}$ y $b={T(b2)}$: " + ro(("a>b" if b1 > b2 else "a<b"))), "dificultad": "M"}


@plantilla("Detecta el error: la asíntota", "Explica el error sobre la asíntota y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def x02_error(r, F, dif):
    b = r.choice(BASES)
    m = F(g_exp(b).figura())
    nom = r.choice(NOMBRES)
    lado = "izquierda" if b > 1 else "derecha"
    return {"enunciado": enun(f"{nom} dice que, hacia la {lado}, la curva llega a tocar el eje $X$ y después lo cruza.", m),
            "solucion": f"$b^x$ es positivo para todo $x$: la curva {ro('se acerca al eje X sin tocarlo nunca')}; el eje $X$ ($y=0$) es su asíntota.",
            "dificultad": "M"}


# ================================================================== 03 · Transformaciones y parámetros
@plantilla("Traslación vertical", "Usa la asíntota de la gráfica para encontrar el parámetro $k$.", habilidad="Resolver problemas")
def x03_k(r, F, dif):
    b = r.choice([Q(2), Q(1, 2)])
    k = r.choice([1, 2, 3, -1, -2])
    m = F(g_exp(b, k=k, yr=(min(-3, k - 1), 9)).figura())
    return {"enunciado": enun(f"La curva es $f(x)={bt(b)}^x+k$ y la recta segmentada es su asíntota.", m, ["¿Cuánto vale $k$?", "¿En qué punto corta al eje $Y$?"]),
            "solucion": sol(f"$k={ro(k)}$", f"${ro(P(0, 1 + k))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Traslación horizontal", "Compara la curva con $y=2^x$ (segmentada) y encuentra la traslación.", habilidad="Resolver problemas")
def x03_h(r, F, dif):
    h = r.choice([1, 2, 3, -1, -2])
    p = plano((-5, 5), (-1, 9), ancho=4.4)
    p.curva(fexp(2, h), nombre="$f$")
    p.curva(fexp(2), punteada=True, nombre="$y=2^x$")
    p.punto(h, 1)
    m = F(p.figura())
    return {"enunciado": enun("La curva $f$ es $y=2^x$ trasladada horizontalmente.", m, ["¿Cuántas unidades y hacia dónde se trasladó?", "Escribe $f(x)$."]),
            "solucion": sol(ro(f"{abs(h)} hacia la {'derecha' if h > 0 else 'izquierda'}"), f"${ro(expr_exp(2, h))}$"), "dificultad": "M"}


@plantilla("Reflexión de la exponencial", "Identifica la transformación que convierte $f$ en $g$.", habilidad="Argumentar")
def x03_refleja(r, F, dif):
    b = r.choice([2, 3])
    tipo = r.choice(["eje_y", "eje_x"])
    p = plano((-4, 4), (-9, 9) if tipo == "eje_x" else (-1, 9), ancho=4.4)
    p.curva(fexp(b), nombre="$f$")
    g = (lambda x: b ** (-x)) if tipo == "eje_y" else (lambda x: -b ** x)
    p.curva(g, punteada=True, nombre="$g$")
    m = F(p.figura())
    exp_g = f"g(x)={b}^{{-x}}" if tipo == "eje_y" else f"g(x)=-{b}^x"
    return {"enunciado": enun(f"La curva $f$ es $f(x)={b}^x$.", m, ["¿Respecto de qué eje se reflejó para obtener $g$?", "Escribe $g(x)$."]),
            "solucion": sol(ro("el eje Y" if tipo == "eje_y" else "el eje X"), f"${ro(exp_g)}$"), "dificultad": "A" if dif == "A" else "M"}


# ================================================================== 04 · Ecuaciones exponenciales
@plantilla("Ecuación exponencial con la gráfica", "Resuelve la ecuación leyendo la gráfica y comprueba igualando bases.", habilidad="Resolver problemas")
def x04_lee(r, F, dif):
    b = r.choice([2, 3])
    x0 = r.choice([1, 2] if b == 3 else [1, 2, 3])
    v = b ** x0
    p = g_exp(Q(b), yr=(-1, 9))
    p.curva(lambda x: v, punteada=True, grosor=0.6)
    m = F(p.figura())
    return {"enunciado": enun(f"La curva es $y={b}^x$ y la recta segmentada es $y={v}$.", m, [f"Resuelve ${b}^x={v}$ con la gráfica.", "Comprueba escribiendo ambos lados como potencia de la misma base."]),
            "solucion": sol(f"$x={ro(x0)}$", f"${v}={b}^{{{x0}}}$, así que $x={x0}$"), "dificultad": "B"}


@plantilla("Intersección de dos exponenciales", "Lee en la gráfica dónde se cortan las curvas y resuelve la ecuación.", habilidad="Resolver problemas")
def x04_cruce(r, F, dif):
    c = r.choice([1, 2, -1])
    p = plano((-4, 4), (-1, 9), ancho=4.4)
    p.curva(lambda x: 2 ** x, nombre="$y=2^x$")
    p.curva(lambda x: 4 ** (x - c) if c else None, punteada=True, nombre=f"$y=4^{{x{'-' if c > 0 else '+'}{abs(c)}}}$")
    x0 = 2 * c
    if not (-4 <= x0 <= 3):
        return None
    m = F(p.figura())
    return {"enunciado": enun("Observa las dos curvas.", m, ["¿En qué valor de $x$ se cortan?", "Resuelve la ecuación algebraicamente escribiendo $4$ como $2^2$."]),
            "solucion": sol(f"$x={ro(x0)}$", f"$2^x=2^{{2(x{'-' if c > 0 else '+'}{abs(c)})}}\\Rightarrow x=2x{'-' if c > 0 else '+'}{2 * abs(c)}\\Rightarrow x={ro(x0)}$"),
            "dificultad": "A"}


@plantilla("Inecuación exponencial con la gráfica", "Usa la gráfica para resolver la inecuación.", habilidad="Representar")
def x04_inec(r, F, dif):
    b = r.choice([Q(2), Q(1, 2)])
    x0 = r.choice([1, 2, -1, -2])
    v = b ** x0
    if v > 8:
        return None
    p = g_exp(b, yr=(-1, 9))
    p.curva(lambda x: float(v), punteada=True, grosor=0.6)
    m = F(p.figura())
    sig = ">" if b > 1 else "<"
    return {"enunciado": enun(f"La curva es $y={bt(b)}^x$ y la recta segmentada es $y={T(v)}$. ¿Para qué valores de $x$ se cumple ${bt(b)}^x>{T(v)}$?", m),
            "solucion": f"La curva está sobre la recta cuando ${ro(f'x{sig}{x0}')}$.", "dificultad": "M" if dif != "A" else "A"}


# ================================================================== 05 · Reconstrucción de modelos
@plantilla("Modelo exponencial con dos puntos", "Usa los puntos marcados para encontrar $a$ y $b$ en $f(x)=a\\cdot b^x$.", habilidad="Modelar")
def x05_ab(r, F, dif):
    a = r.choice([1, 2, 3, 4])
    b = r.choice([Q(2), Q(1, 2), Q(3)])
    y1 = a * b
    if y1.denominator != 1 or y1 > 9 or a * b ** 2 > 12 and b > 1:
        return None
    p = plano((-3, 4), (-1, 10), ancho=4.4)
    p.curva(lambda x: a * float(b) ** x)
    p.punto(0, a, f"${P(0, a)}$")
    p.punto(1, y1, f"${P(1, y1)}$")
    m = F(p.figura())
    return {"enunciado": enun("La curva es la gráfica de $f(x)=a\\cdot b^x$.", m, ["¿Cuánto vale $a$?", "¿Cuánto vale $b$?", "Calcula $f(3)$."]),
            "solucion": sol(f"$a=f(0)={ro(a)}$", f"$b=\\dfrac{{{T(y1)}}}{{{a}}}={ro(T(b))}$", f"$f(3)={ro(T(a * b ** 3))}$"), "dificultad": "M"}


@plantilla("Modelo de un cultivo de bacterias", "Reconstruye el modelo exponencial a partir de los datos del gráfico.", actividad="problema_rutinario", habilidad="Modelar")
def x05_bacterias(r, F, dif):
    a = r.choice([100, 200, 500])
    b = r.choice([2, 3])
    n = 3
    vals = [a * b ** k for k in range(n + 1)]
    py = 10 ** (len(str(vals[-1])) - 1)
    py = py if vals[-1] / py <= 8 else py * 2
    p = contexto((0, 4), (0, py * (math.ceil(vals[-1] / py) + 1)), "horas", "bacterias", px=1, py=py, mx=1, my=py * 2)
    p.curva(lambda x: a * b ** x, dom=(0, 3.3))
    for k, v in enumerate(vals):
        p.punto(k, v, f"${v}$" if k < 2 else None)
    m = F(p.figura())
    return {"enunciado": enun("El gráfico muestra la cantidad de bacterias de un cultivo.", m, ["Escribe el modelo $N(t)=a\\cdot b^t$.", "¿Cuántas habrá a las $5$ horas?"]),
            "solucion": sol(f"${ro(f'N(t)={a}\\cdot {b}^t')}$", f"${ro(a * b ** 5)}$"), "dificultad": "M"}


@plantilla("¿Qué modelo corresponde?", "Elige el modelo que corresponde a la gráfica y descarta los otros con un punto.", habilidad="Argumentar")
def x05_cual(r, F, dif):
    a, b = r.choice([1, 2, 3]), r.choice([Q(2), Q(1, 2)])
    p = plano((-3, 4), (-1, 9), ancho=4.4)
    p.curva(lambda x: a * float(b) ** x)
    m = F(p.figura())
    ops = [f"f(x)={'' if a == 1 else a}{bt(b)}^x", f"f(x)={'' if a == 1 else a}{bt(1 / b)}^x", f"f(x)={bt(b)}^x+{a}"]
    r.shuffle(ops)
    buena = f"f(x)={'' if a == 1 else a}{bt(b)}^x"
    if a == 1 and ops.count(buena) > 1:
        return None
    return {"enunciado": enun(f"¿Cuál de los modelos ${ops[0]}$, ${ops[1]}$ o ${ops[2]}$ corresponde a la gráfica?", m),
            "solucion": f"${ro(buena)}$: corta al eje $Y$ en ${a}$ y es {'creciente' if b > 1 else 'decreciente'}.", "dificultad": "M"}


# ================================================================== 06 · Crecimiento y decrecimiento porcentual
@plantilla("Porcentaje de cambio en la curva", "Calcula el porcentaje de cambio por unidad de tiempo a partir de la curva.", habilidad="Resolver problemas")
def x06_pct(r, F, dif):
    c = r.random() < 0.6
    pct = r.choice([20, 25, 50]) if c else r.choice([20, 25, 50])
    f = 1 + pct / 100 if c else 1 - pct / 100
    v0 = r.choice([16, 32, 64]) if not c else r.choice([16, 32])
    vals = [v0 * f ** k for k in range(4)]
    if not all(abs(v - round(v)) < 1e-9 for v in vals):
        return None
    top = max(vals)
    p = contexto((0, 5), (0, 10 * (math.ceil(top / 10) + 1)), "años", "valor", px=1, py=10, mx=1, my=20)
    p.curva(lambda x: v0 * f ** x, dom=(0, 4.5))
    p.punto(0, v0, f"${v0}$")
    p.punto(1, vals[1], f"${D(vals[1])}$")
    m = F(p.figura())
    return {"enunciado": enun("La curva muestra un valor que cambia en un porcentaje fijo cada año.", m, ["Calcula el factor de cambio anual.",
            "¿Qué porcentaje aumenta o disminuye por año?", "Escribe el modelo."]),
            "solucion": sol(f"${ro(D(f))}$", ro(("aumenta " if c else "disminuye ") + f"{pct}\\%"), f"${ro(f'V(t)={v0}\\cdot {D(f)}^t')}$"), "dificultad": "M"}


@plantilla("Compara dos crecimientos", "Compara los dos modelos de crecimiento a partir de sus gráficas.", habilidad="Argumentar")
def x06_compara(r, F, dif):
    a1, b1 = r.choice([10, 20]), 1.5
    a2, b2 = r.choice([40, 50]), 1.2
    p = contexto((0, 8), (0, 200), "años", "población (miles)", px=1, py=20, mx=1, my=40)
    p.curva(lambda x: a1 * b1 ** x, dom=(0, 8), nombre="ciudad A")
    p.curva(lambda x: a2 * b2 ** x, dom=(0, 8), punteada=True, nombre="ciudad B")
    m = F(p.figura())
    cruce = next(t for t in range(30) if a1 * b1 ** t > a2 * b2 ** t)
    return {"enunciado": enun(f"La ciudad A tiene ${a1}$ mil habitantes y crece $50\\%$ anual; la ciudad B tiene ${a2}$ mil y crece $20\\%$ anual.", m,
                              ["¿Cuál tiene más habitantes al inicio?", "¿Cuál tendrá más a largo plazo? ¿Por qué?", "¿En qué año A supera por primera vez a B?"]),
            "solucion": sol(ro("la ciudad B"), f"{ro('la ciudad A')}, porque crece en un porcentaje mayor", f"en el año ${ro(cruce)}$"), "dificultad": "A"}


@plantilla("Decrecimiento en un contexto", "Lee la curva de decrecimiento y responde.", actividad="problema_rutinario", habilidad="Modelar")
def x06_enfria(r, F, dif):
    v0 = r.choice([80, 64, 96])
    f = r.choice([0.5, 0.75])
    p = contexto((0, 6), (0, 100), "horas", "agua (L)", px=1, py=10, mx=1, my=20)
    p.curva(lambda x: v0 * f ** x, dom=(0, 6))
    for k in range(3):
        p.punto(k, v0 * f ** k, f"${D(v0 * f ** k)}$")
    m = F(p.figura())
    return {"enunciado": enun("Un estanque pierde agua: cada hora queda el mismo porcentaje de lo que había.", m, ["¿Qué porcentaje del agua queda cada hora?",
            "Escribe el modelo $V(t)$.", "¿Cuánta agua queda a las $4$ horas?"]),
            "solucion": sol(ro(f"{int(f * 100)}\\%"), f"${ro(f'V(t)={v0}\\cdot {D(f)}^t')}$", f"${ro(D(v0 * f ** 4))}$ L"), "dificultad": "M"}


# ================================================================== 07 · Duplicación, vida media y número e
@plantilla("Tiempo de duplicación", "Lee en la gráfica el tiempo de duplicación y úsalo para predecir.", habilidad="Resolver problemas")
def x07_dup(r, F, dif):
    a = r.choice([5, 10])
    T2 = r.choice([2, 3])
    p = contexto((0, 4 * T2), (0, a * 16 + a), "días", "cantidad", px=1, py=a * 2 if a == 5 else a * 2, mx=T2, my=a * 4)
    p.curva(lambda x: a * 2 ** (x / T2), dom=(0, 4 * T2))
    p.punto(0, a, f"${a}$")
    p.punto(T2, 2 * a, f"${2 * a}$")
    m = F(p.figura())
    return {"enunciado": enun("La curva muestra una cantidad que se duplica siempre en el mismo tiempo.", m, ["¿Cuál es el tiempo de duplicación?",
            f"¿Cuánto habrá a los ${3 * T2}$ días?", "Escribe el modelo usando potencias de $2$."]),
            "solucion": sol(f"${ro(T2)}$ días", f"${ro(a * 8)}$", f"${ro(f'C(t)={a}\\cdot 2^{{t/{T2}}}')}$"), "dificultad": "M"}


@plantilla("Vida media en la gráfica", "Lee en la gráfica la vida media de la sustancia.", habilidad="Resolver problemas")
def x07_vida(r, F, dif):
    a = r.choice([80, 160])
    vm = r.choice([2, 5, 10])
    p = contexto((0, 4 * vm), (0, a + 20), "años", "masa (g)", px=vm, py=20, mx=vm, my=40)
    p.curva(lambda x: a * 0.5 ** (x / vm), dom=(0, 4 * vm))
    p.punto(0, a)
    p.punto(vm, a / 2)
    m = F(p.figura())
    return {"enunciado": enun(f"La gráfica muestra la masa de una sustancia radiactiva (comienza con ${a}$ g).", m, ["¿Cuál es su vida media?",
            f"¿Cuánta masa queda a los ${3 * vm}$ años?"]),
            "solucion": sol(f"${ro(vm)}$ años", f"${ro(D(a / 8))}$ g"), "dificultad": "M"}


@plantilla("El número e", "Compara $y=e^x$ con $y=2^x$ y $y=3^x$ (en la gráfica) y responde.", habilidad="Argumentar")
def x07_e(r, F, dif):
    p = plano((-3, 3), (-1, 9), ancho=4.4)
    p.curva(lambda x: 2 ** x, punteada=True, nombre="$y=2^x$")
    p.curva(lambda x: math.e ** x, nombre="$y=e^x$")
    p.curva(lambda x: 3 ** x, grosor=0.6, nombre="$y=3^x$")
    m = F(p.figura())
    x0 = r.choice([1, 2])
    return {"enunciado": enun("Observa las tres curvas.", m, ["¿Por qué la curva $y=e^x$ queda entre las otras dos para $x>0$?",
            f"Estima $e^{{{x0}}}$ con la gráfica y compáralo con su valor aproximado."]),
            "solucion": sol(f"porque ${ro('2<e<3')}$ ($e\\approx 2{{,}}718$)", f"$e^{{{x0}}}\\approx{ro(D(round(math.e ** x0, 2)))}$"), "dificultad": "A" if dif == "A" else "M"}


PLANTILLAS = {
    "01": [x01_base, x01_evalua, x01_cual],
    "02": [x02_carac, x02_dos, x02_error],
    "03": [x03_k, x03_h, x03_refleja],
    "04": [x04_lee, x04_cruce, x04_inec],
    "05": [x05_ab, x05_bacterias, x05_cual],
    "06": [x06_pct, x06_compara, x06_enfria],
    "07": [x07_dup, x07_vida, x07_e],
}
