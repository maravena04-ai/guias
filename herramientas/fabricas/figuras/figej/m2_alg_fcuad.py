"""2M-ALG-FCUAD · Función cuadrática: ejercicios que se responden mirando la parábola."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import (A, D, P, S, T, canon, enun, plano, plantilla, poli2, rango, ro, sol, NOMBRES, contexto)


# ------------------------------------------------------------------ parábolas al azar
def dat_parab(r, dif="M", raices=None, a=None, lim=5, kmax=7):
    """(a, h, k) con vértice y puntos clave en la cuadrícula. raices: True = dos cortes enteros con el eje X,
    False = sin cortes, None = cualquiera."""
    for _ in range(400):
        if a is None:
            aa = r.choice([1, -1] if dif == "B" else ([1, -1, 2, -2] if dif == "M" else [2, -2, Q(1, 2), Q(-1, 2), 3, -3]))
        else:
            aa = a
        if raices:
            x1 = r.randint(-lim, lim - 2)
            x2 = r.choice([x for x in range(x1 + 2, lim + 1, 2)] or [x1 + 2])
            h = Q(x1 + x2, 2)
            k = -aa * Q(x2 - x1, 2) ** 2
        else:
            h, k = Q(r.randint(-3, 3)), Q(r.randint(-kmax + 1, kmax - 1))
            if raices is False and (k == 0 or (k > 0) != (aa > 0)):
                continue
        c = aa * h * h + k
        if abs(k) > kmax or abs(c) > kmax + 1 or h.denominator != 1 or c.denominator != 1:
            continue
        return Q(aa), h, k
    raise RuntimeError("sin parábola")


def coef(a, h, k):
    return a, -2 * a * h, a * h * h + k


def raices(a, h, k):
    d = -k / a
    if d < 0:
        return []
    if d == 0:
        return [h]
    s = d ** 0.5 if not isinstance(d, Q) else None
    import math
    rr = math.isqrt(d.numerator) if d.denominator == 1 and d.numerator >= 0 else None
    if rr is not None and rr * rr == d.numerator:
        return [h - rr, h + rr]
    return None  # raíces no enteras


def fun(a, h, k):
    return lambda x: float(a) * (x - float(h)) ** 2 + float(k)


def g_parab(a, h, k, puntos=(), xr=None, yr=None, ancho=4.6, otras=()):
    b, c = coef(a, h, k)[1:]
    xs = [h - 3, h + 3]
    ys = [k, c, a * 4 + k]  # al menos dos unidades a cada lado del vértice se ven completas (p. 69 de la revisión)
    xr = xr or rango(xs, margen=1, minimo=8)
    yr = yr or rango(ys, margen=1, minimo=8)
    p = plano(xr, yr, ancho=ancho)
    p.curva(fun(a, h, k))
    for (a2, h2, k2, nombre) in otras:
        p.curva(fun(a2, h2, k2), punteada=True, nombre=nombre)
    for pt in puntos:
        p.punto(*pt)
    return p


def fx(a, h, k, lhs="f(x)"):
    a_, b, c = coef(a, h, k)
    return poli2(a_, b, c, lhs)


# ================================================================== 01 · Concavidad
@plantilla("Concavidad en la gráfica", "Observa la parábola y responde: hacia dónde abre y qué signo tiene $a$.")
def c01_signo(r, F, dif):
    a, h, k = dat_parab(r, dif)
    m = F(g_parab(a, h, k).figura())
    sg = "positivo" if a > 0 else "negativo"
    return {"enunciado": enun("La gráfica corresponde a $f(x)=ax^2+bx+c$.", m, ["¿Hacia dónde abren sus ramas?",
            "¿Es $a$ positivo o negativo?", "¿Tiene la función un valor máximo o un valor mínimo?"]),
            "solucion": sol(ro("hacia arriba" if a > 0 else "hacia abajo"), f"$a$ es {ro(sg)}.",
                            ro("un mínimo" if a > 0 else "un máximo") + "."),
            "dificultad": "B"}


@plantilla("¿Qué expresión corresponde a la gráfica?", "Elige la expresión que corresponde a la parábola y justifica con su concavidad.",
           habilidad="Argumentar")
def c01_expresion(r, F, dif):
    a, h, k = dat_parab(r, dif)
    a_, b, c = coef(a, h, k)
    m = F(g_parab(a, h, k).figura())
    buena, mala = poli2(a_, b, c, "f(x)"), poli2(-a_, b, c, "g(x)")
    ops = [buena, mala] if r.random() < 0.5 else [mala, buena]
    return {"enunciado": enun(f"¿Cuál de las funciones ${ops[0]}$ o ${ops[1]}$ tiene esta gráfica? Explica tu elección.", m),
            "solucion": f"${ro(buena)}$: la parábola abre hacia {'arriba' if a > 0 else 'abajo'}, así que $a$ debe ser "
                        f"{'positivo' if a > 0 else 'negativo'} ($a={T(a_)}$).",
            "dificultad": "M" if dif != "A" else "A"}


@plantilla("Dos parábolas en un mismo plano", "Compara las dos parábolas: indica cuál tiene $a$ positivo y cuál $a$ negativo.",
           habilidad="Argumentar")
def c01_dos(r, F, dif):
    a, h, k = dat_parab(r, dif, a=r.choice([1, 2]))
    a2, h2, k2 = dat_parab(r, dif, a=r.choice([-1, -2]))
    if (h, k) == (h2, k2):
        return None
    if r.random() < 0.5:
        (a, h, k), (a2, h2, k2) = (a2, h2, k2), (a, h, k)
    xr = rango([h - 3, h + 3, h2 - 3, h2 + 3], margen=0, minimo=8)
    yr = rango([k, k2, min(k, k2) - 5], margen=1, minimo=8)  # las dos ramas se ven, no solo los vértices
    p = plano(xr, yr)
    p.curva(fun(a, h, k), nombre="$f$")
    p.curva(fun(a2, h2, k2), punteada=True, nombre="$g$")
    m = F(p.figura())
    pos = "f" if a > 0 else "g"
    neg = "g" if pos == "f" else "f"
    return {"enunciado": enun("En el plano están las parábolas $f$ (trazo continuo) y $g$ (trazo segmentado).", m,
                              ["¿Cuál de las dos tiene coeficiente $a$ positivo?", "¿Cuál tiene un valor máximo?"]),
            "solucion": sol(f"${ro(pos)}$, porque abre hacia arriba.", f"${ro(neg)}$, porque abre hacia abajo."),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Detecta el error: concavidad", "Explica en qué se equivoca el estudiante al leer la gráfica.",
           actividad="detecta_el_error", habilidad="Argumentar")
def c01_error(r, F, dif):
    a, h, k = dat_parab(r, dif)
    if (k > 0) == (a > 0) and k != 0:
        pass
    m = F(g_parab(a, h, k).figura())
    n = r.choice(NOMBRES)
    claim = "positivo" if a < 0 else "negativo"
    razon = ("el vértice está sobre el eje $X$" if k > 0 else "el vértice está bajo el eje $X$") if k != 0 else "el vértice está en el eje $X$"
    return {"enunciado": enun(f"{n} dice que en esta parábola $a$ es {claim} porque {razon}.", m),
            "solucion": f"La posición del vértice no indica el signo de $a$. La parábola abre hacia {'arriba' if a > 0 else 'abajo'}, "
                        f"por lo tanto $a$ es {ro('positivo' if a > 0 else 'negativo')}.",
            "dificultad": "A" if dif == "A" else "M"}


# ================================================================== 02 · Intersección con el eje Y
@plantilla("Corte con el eje Y en la gráfica", "Lee en la gráfica dónde corta la parábola al eje $Y$.")
def c02_leer(r, F, dif):
    a, h, k = dat_parab(r, dif)
    c = coef(a, h, k)[2]
    m = F(g_parab(a, h, k).figura())
    return {"enunciado": enun("Observa la gráfica de $f(x)=ax^2+bx+c$.", m, ["¿En qué punto corta al eje $Y$?",
            "¿Cuánto vale $c$?", "¿Cuánto vale $f(0)$?"]),
            "solucion": sol(f"${ro(P(0, c))}$", f"$c={ro(T(c))}$", f"$f(0)={ro(T(c))}$"),
            "dificultad": "B"}


@plantilla("Encuentra el coeficiente que falta", "Usa el corte con el eje $Y$ de la gráfica para completar la expresión.",
           actividad="numero_que_falta")
def c02_completa(r, F, dif):
    a, h, k = dat_parab(r, dif)
    a_, b, c = coef(a, h, k)
    m = F(g_parab(a, h, k).figura())
    parcial = poli2(a_, b, 0).replace("f(x)=", "")
    return {"enunciado": enun(f"La gráfica es la de $f(x)={parcial}+c$. ¿Cuál es el valor de $c$? Escribe la expresión completa.", m),
            "solucion": f"La parábola corta al eje $Y$ en ${P(0, c)}$, así que $c={ro(T(c))}$ y ${ro(poli2(a_, b, c))}$.",
            "dificultad": "M"}


@plantilla("Compara los cortes con el eje Y", "Compara dónde cortan al eje $Y$ las dos parábolas.", habilidad="Argumentar")
def c02_compara(r, F, dif):
    a, h, k = dat_parab(r, dif)
    a2, h2, k2 = dat_parab(r, dif)
    c1, c2 = coef(a, h, k)[2], coef(a2, h2, k2)[2]
    if c1 == c2 or (a, h, k) == (a2, h2, k2):
        return None
    xr = rango([h - 3, h + 3, h2 - 3, h2 + 3], margen=0, minimo=8)
    yr = rango([k, k2, c1, c2], margen=1, minimo=8)
    p = plano(xr, yr)
    p.curva(fun(a, h, k), nombre="$f$")
    p.curva(fun(a2, h2, k2), punteada=True, nombre="$g$")
    m = F(p.figura())
    may = "f" if c1 > c2 else "g"
    return {"enunciado": enun("Observa las parábolas $f$ (trazo continuo) y $g$ (trazo segmentado).", m,
                              ["Escribe el punto donde cada una corta al eje $Y$.", "¿Cuál tiene mayor coeficiente $c$? ¿Por cuánto?"]),
            "solucion": sol(f"$f$: ${ro(P(0, c1))}$; $g$: ${ro(P(0, c2))}$.", f"${ro(may)}$, por ${ro(T(abs(c1 - c2)))}$ unidades."),
            "dificultad": "M" if dif != "A" else "A"}


# ================================================================== 03 · Intersecciones con el eje X
@plantilla("Ceros de la función en la gráfica", "Lee en la gráfica los puntos donde la parábola corta al eje $X$.")
def c03_leer(r, F, dif):
    a, h, k = dat_parab(r, dif, raices=True)
    x1, x2 = raices(a, h, k)
    m = F(g_parab(a, h, k).figura())
    return {"enunciado": enun("Observa la gráfica de la función cuadrática $f$.", m, ["¿En qué puntos corta al eje $X$?",
            "¿Cuáles son las soluciones de la ecuación $f(x)=0$?"]),
            "solucion": sol(f"${ro(P(x1, 0))}$ y ${ro(P(x2, 0))}$", f"$x_1={ro(T(x1))}$ y $x_2={ro(T(x2))}$"),
            "dificultad": "B"}


@plantilla("Cuántos cortes con el eje X", "Indica cuántas soluciones tiene $f(x)=0$ según la gráfica y escríbelas si existen.")
def c03_cuantas(r, F, dif):
    tipo = r.choice(["dos", "una", "ninguna"])
    if tipo == "dos":
        a, h, k = dat_parab(r, dif, raices=True)
    elif tipo == "una":
        a, h, k = dat_parab(r, dif)
        k = Q(0)
    else:
        a, h, k = dat_parab(r, dif, raices=False)
    rs = raices(a, h, k)
    m = F(g_parab(a, h, k).figura())
    if tipo == "dos":
        s = f"{ro('Dos soluciones')}: $x={T(rs[0])}$ y $x={T(rs[1])}$."
    elif tipo == "una":
        s = f"{ro('Una solución')}: $x={T(h)}$ (la parábola toca al eje $X$ en su vértice)."
    else:
        s = f"{ro('Ninguna solución real')}: la parábola no corta al eje $X$."
    return {"enunciado": enun("¿Cuántas soluciones reales tiene la ecuación $f(x)=0$, si esta es la gráfica de $f$?", m),
            "solucion": s, "dificultad": "M" if tipo != "dos" else "B"}


@plantilla("De los cortes a la expresión factorizada", "Usa los cortes con los ejes que se ven en la gráfica para escribir la función.",
           habilidad="Modelar", actividad="problema_rutinario")
def c03_factor(r, F, dif):
    a, h, k = dat_parab(r, "M" if dif == "B" else dif, raices=True)
    x1, x2 = raices(a, h, k)
    c = coef(a, h, k)[2]
    if c == 0:
        return None
    m = F(g_parab(a, h, k, puntos=[(0, c, f"${P(0, c)}$")]).figura())

    def fac(x0):
        return "x" if x0 == 0 else (f"(x-{T(x0)})" if x0 > 0 else f"(x+{T(-x0)})")
    return {"enunciado": enun("La parábola corta al eje $Y$ en el punto marcado.", m, ["Escribe sus ceros.",
            "Escribe $f(x)=a(x-x_1)(x-x_2)$ y usa el punto del eje $Y$ para calcular $a$.", "Escribe $f(x)$ completa."]),
            "solucion": sol(f"$x_1={ro(T(x1))}$, $x_2={ro(T(x2))}$.", f"$f(0)=a\\cdot{S(-x1)}\\cdot{S(-x2)}={T(c)}$, así que $a={ro(T(a))}$.",
                            f"$f(x)={ro(('' if a == 1 else ('-' if a == -1 else T(a))) + fac(x1) + fac(x2))}$."),
            "dificultad": "A"}


# ================================================================== 04 · Discriminante y gráfica
@plantilla("Signo del discriminante en la gráfica", "Deduce el signo del discriminante a partir de la gráfica.", habilidad="Argumentar")
def c04_signo(r, F, dif):
    tipo = r.choice(["pos", "cero", "neg"])
    a, h, k = dat_parab(r, dif, raices=True if tipo == "pos" else (False if tipo == "neg" else None))
    if tipo == "cero":
        k = Q(0)
    m = F(g_parab(a, h, k).figura())
    txt = {"pos": ("positivo", "corta al eje $X$ en dos puntos"), "cero": ("igual a cero", "toca al eje $X$ en un solo punto"),
           "neg": ("negativo", "no corta al eje $X$")}[tipo]
    return {"enunciado": enun("Sin hacer cálculos, ¿el discriminante de esta función cuadrática es positivo, negativo o cero? Justifica.", m),
            "solucion": f"$\\Delta$ es {ro(txt[0])}, porque la parábola {txt[1]}.", "dificultad": "B" if dif == "B" else "M"}


@plantilla("Discriminante de cuatro gráficas", "Indica para cada gráfica si su discriminante es positivo, negativo o cero.")
def c04_paneles(r, F, dif):
    tipos = ["pos", "cero", "neg", r.choice(["pos", "neg"])]
    r.shuffle(tipos)
    planos, resp = [], []
    for t in tipos:
        # la parábola se ve entera en su panel: vértice dentro y dos unidades a cada lado (p. 52 de la revisión del
        # 08-12-2026). El primer intento usa r como antes (las demás versiones no cambian); si no cabe, se busca otra
        # con un generador aparte.
        rr = r
        for intento in range(80):
            a, h, k = dat_parab(rr, dif, raices=True if t == "pos" else (False if t == "neg" else None))
            if t == "cero":
                k = Q(0)
            if abs(h) <= 3 and all(-5 <= float(a) * (x - float(h)) ** 2 + float(k) <= 5 for x in (float(h) - 2, float(h), float(h) + 2)):
                break
            if rr is r:
                import random as _random
                rr = _random.Random(f"c04-{t}-{a}-{h}-{k}")
        else:
            return None
        p = plano((-6, 6), (-6, 6), ancho=2.9)
        p.marcas = (2, 2)
        p.curva(fun(a, h, k))
        planos.append(p)
        resp.append({"pos": "$\\Delta>0$", "cero": "$\\Delta=0$", "neg": "$\\Delta<0$"}[t])
    m = F(A.paneles(planos))
    return {"enunciado": enun("Observa las gráficas I a IV de cuatro funciones cuadráticas.", m),
            "solucion": " ".join(f"{n}: {ro(x)}." for n, x in zip(["I", "II", "III", "IV"], resp)),
            "dificultad": "M"}


@plantilla("Comprueba el discriminante con la gráfica", "Calcula el discriminante y comprueba tu resultado con la gráfica.",
           actividad="practica", habilidad="Resolver problemas")
def c04_calcula(r, F, dif):
    a, h, k = dat_parab(r, dif, raices=r.choice([True, False]))
    a_, b, c = coef(a, h, k)
    if a_.denominator != 1 or b.denominator != 1:
        return None
    dd = b * b - 4 * a_ * c
    m = F(g_parab(a, h, k).figura())
    n = "dos puntos" if dd > 0 else ("un punto" if dd == 0 else "ningún punto")
    return {"enunciado": enun(f"La gráfica es la de ${poli2(a_, b, c)}$.", m, ["Calcula su discriminante.",
            "¿Coincide con lo que muestra la gráfica? Explica."]),
            "solucion": sol(f"$\\Delta={S(b)}^2-4\\cdot{S(a_)}\\cdot{S(c)}={ro(T(dd))}$.",
                            f"Sí: $\\Delta {'>' if dd > 0 else ('=' if dd == 0 else '<')} 0$ y la parábola corta al eje $X$ en {ro(n)}."),
            "dificultad": "M" if dif == "B" else dif}


# ================================================================== 05 · Vértice
@plantilla("Vértice en la gráfica", "Lee el vértice de la parábola en la gráfica.")
def c05_leer(r, F, dif):
    a, h, k = dat_parab(r, dif)
    m = F(g_parab(a, h, k).figura())
    return {"enunciado": enun("Observa la parábola.", m, ["¿Cuáles son las coordenadas del vértice?",
            "¿El vértice es el punto más alto o el más bajo de la gráfica?"]),
            "solucion": sol(f"$V={ro(P(h, k))}$", ro("el más bajo" if a > 0 else "el más alto")), "dificultad": "B"}


@plantilla("Calcula el vértice y compruébalo", "Calcula el vértice con la fórmula y comprueba en la gráfica.",
           actividad="practica", habilidad="Resolver problemas")
def c05_formula(r, F, dif):
    a, h, k = dat_parab(r, dif)
    a_, b, c = coef(a, h, k)
    m = F(g_parab(a, h, k).figura())
    return {"enunciado": enun(f"La gráfica corresponde a ${poli2(a_, b, c)}$. Calcula $x_v=-\\dfrac{{b}}{{2a}}$ e $y_v=f(x_v)$ y "
                              "compara con el vértice que ves en la gráfica.", m),
            "solucion": f"$x_v=-\\dfrac{{{T(b)}}}{{2\\cdot{S(a_)}}}={T(h)}$; $y_v=f({T(h)})={T(k)}$. Vértice ${ro(P(h, k))}$, "
                        "el mismo de la gráfica.",
            "dificultad": "M" if a_.denominator == 1 else "A"}


@plantilla("Vértice a partir de dos puntos simétricos", "Usa los dos puntos marcados, que están a la misma altura, para encontrar el vértice.",
           habilidad="Resolver problemas", actividad="problema_no_rutinario")
def c05_simetricos(r, F, dif):
    a, h, k = dat_parab(r, dif)
    d = r.choice([1, 2, 3])
    y = a * d * d + k
    if y.denominator != 1:
        return None
    m = F(g_parab(a, h, k, puntos=[(h - d, y, f"${P(h - d, y)}$"), (h + d, y, f"${P(h + d, y)}$")]).figura())
    return {"enunciado": enun("Los dos puntos marcados pertenecen a la parábola.", m, ["¿Cuál es la abscisa del vértice? Explica cómo la obtienes.",
            "Escribe las coordenadas del vértice."]),
            "solucion": sol(f"Como están a la misma altura, el vértice está en el punto medio: $x_v=\\dfrac{{{T(h - d)}+{S(h + d)}}}{{2}}={ro(T(h))}$.",
                            f"$V={ro(P(h, k))}$"),
            "dificultad": "M" if dif != "A" else "A"}


# ================================================================== 06 · Eje de simetría
@plantilla("Eje de simetría en la gráfica", "Escribe la ecuación del eje de simetría que se ve en la gráfica.")
def c06_leer(r, F, dif):
    a, h, k = dat_parab(r, dif)
    p = g_parab(a, h, k)
    p.asintota(x=float(h))
    m = F(p.figura())
    return {"enunciado": enun("La recta segmentada es el eje de simetría de la parábola.", m, ["¿Cuál es su ecuación?",
            "¿Por qué punto importante de la parábola pasa?"]),
            "solucion": sol(f"${ro(f'x={T(h)}')}$", f"Por el {ro('vértice')} ${P(h, k)}$."), "dificultad": "B"}


@plantilla("Punto simétrico", "Usa el eje de simetría para encontrar el punto simétrico del punto marcado.", habilidad="Resolver problemas")
def c06_simetrico(r, F, dif):
    a, h, k = dat_parab(r, dif)
    d = r.choice([1, 2, 3]) * r.choice([1, -1])
    y = a * d * d + k
    if y.denominator != 1:
        return None
    m = F(g_parab(a, h, k, puntos=[(h + d, y, f"$A{P(h + d, y)}$")]).figura())
    return {"enunciado": enun("El punto $A$ está en la parábola.", m, ["¿Cuál es el eje de simetría?",
            "¿Qué otro punto de la parábola tiene la misma ordenada que $A$?"]),
            "solucion": sol(f"$x={ro(T(h))}$", f"${ro(P(h - d, y))}$, a la misma distancia del eje pero al otro lado."),
            "dificultad": "M"}


@plantilla("Detecta el error: eje de simetría", "Explica el error en la lectura del eje de simetría y corrígelo.",
           actividad="detecta_el_error", habilidad="Argumentar")
def c06_error(r, F, dif):
    a, h, k = dat_parab(r, dif)
    if h == k or k == 0:
        return None
    m = F(g_parab(a, h, k).figura())
    n = r.choice(NOMBRES)
    return {"enunciado": enun(f"{n} dice que el eje de simetría de esta parábola es $x={T(k)}$.", m),
            "solucion": f"Usó la ordenada del vértice. El eje es la recta vertical que pasa por el vértice ${P(h, k)}$: ${ro(f'x={T(h)}')}$.",
            "dificultad": "M" if dif != "A" else "A"}


# ================================================================== 07 · Valor máximo o mínimo
@plantilla("Máximo o mínimo en la gráfica", "Lee en la gráfica el valor máximo o mínimo de la función y dónde se alcanza.")
def c07_leer(r, F, dif):
    a, h, k = dat_parab(r, dif)
    m = F(g_parab(a, h, k).figura())
    t = "mínimo" if a > 0 else "máximo"
    return {"enunciado": enun("Observa la gráfica de la función cuadrática $f$.", m, ["¿Tiene un valor máximo o un valor mínimo?",
            "¿Cuál es ese valor?", "¿Para qué valor de $x$ se alcanza?"]),
            "solucion": sol(ro(f"Un {t}"), f"${ro(T(k))}$", f"$x={ro(T(h))}$"), "dificultad": "B"}


def dat_lanz(r):
    """Altura h(t)=-a(t-t0)^2+H con datos enteros (tiempo en s, altura en m)."""
    for _ in range(200):
        t0 = r.choice([2, 3, 4])
        a = r.choice([1, 2, 5]) if t0 < 4 else r.choice([1, 2])
        H = a * t0 * t0 + r.choice([0, a, 2 * a, 5])
        h0 = H - a * t0 * t0
        if 4 <= H <= 50:
            return a, t0, H, h0
    raise RuntimeError


@plantilla("Altura máxima de un lanzamiento", "Lee en la gráfica la altura máxima y el instante en que se alcanza.",
           actividad="problema_rutinario", habilidad="Modelar")
def c07_lanz(r, F, dif):
    a, t0, H, h0 = dat_lanz(r)
    tf = t0 + (H / a) ** 0.5
    py = 5 if H > 20 else (2 if H > 10 else 1)
    p = contexto((0, 2 * t0 + 1), (0, py * (-(-(H + py) // py))), "tiempo (s)", "altura (m)", px=1, py=py,
                 my=py * (2 if H / py > 8 else 1))
    p.curva(lambda t: -a * (t - t0) ** 2 + H, dom=(0, tf))
    m = F(p.figura())
    obj = r.choice(["una pelota", "una piedra", "un balón", "un cohete de agua"])
    return {"enunciado": enun(f"La gráfica muestra la altura de {obj} desde que es lanzado hasta que llega al suelo.", m,
                              ["¿Cuál es la altura máxima?", "¿En qué instante la alcanza?", "¿Desde qué altura fue lanzado?"]),
            "solucion": sol(f"${ro(H)}$ m", f"a los ${ro(t0)}$ s", f"desde ${ro(h0)}$ m"), "dificultad": "M" if dif != "A" else "A"}


@plantilla("Compara máximos y mínimos", "Compara los valores extremos de las dos funciones.", habilidad="Argumentar")
def c07_compara(r, F, dif):
    a, h, k = dat_parab(r, dif, a=r.choice([-1, -2]))
    a2, h2, k2 = dat_parab(r, dif, a=r.choice([-1, -2]))
    if k == k2:
        return None
    xr = rango([h - 3, h + 3, h2 - 3, h2 + 3], margen=0, minimo=8)
    yr = rango([k, k2, min(k, k2) - 5], margen=1, minimo=8)  # las dos ramas se ven, no solo los vértices
    p = plano(xr, yr)
    p.curva(fun(a, h, k), nombre="$f$")
    p.curva(fun(a2, h2, k2), punteada=True, nombre="$g$")
    m = F(p.figura())
    may = "f" if k > k2 else "g"
    return {"enunciado": enun("Observa las parábolas $f$ (trazo continuo) y $g$ (trazo segmentado).", m,
                              ["¿Cuál es el valor máximo de cada función?", "¿Cuál alcanza el mayor valor y en qué $x$?"]),
            "solucion": sol(f"$f$: ${ro(T(k))}$; $g$: ${ro(T(k2))}$.", f"${ro(may)}$, en $x={ro(T(h if may == 'f' else h2))}$."),
            "dificultad": "M"}


# ================================================================== 08 · Dominio y recorrido
@plantilla("Recorrido en la gráfica", "Escribe el dominio y el recorrido de la función a partir de su gráfica.")
def c08_leer(r, F, dif):
    a, h, k = dat_parab(r, dif)
    m = F(g_parab(a, h, k).figura())
    rec = f"\\left[{T(k)},\\,+\\infty\\right[" if a > 0 else f"\\left]-\\infty,\\,{T(k)}\\right]"
    return {"enunciado": enun("Observa la gráfica de $f$ (sus ramas siguen indefinidamente).", m, ["¿Cuál es su dominio?", "¿Cuál es su recorrido?"]),
            "solucion": sol(f"$\\text{{Dom}}\\,f={ro('\\mathbb{R}')}$", f"$\\text{{Rec}}\\,f={ro(rec)}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("¿Pertenece al recorrido?", "Decide, mirando la gráfica, si cada valor pertenece al recorrido de la función.", habilidad="Argumentar")
def c08_pertenece(r, F, dif):
    a, h, k = dat_parab(r, dif)
    m = F(g_parab(a, h, k).figura())
    vals = sorted({int(k) + d for d in r.sample([-3, -2, -1, 1, 2, 3], 2)} | {int(k)})
    res = []
    for v in vals:
        ok = (v >= k) if a > 0 else (v <= k)
        res.append(f"${v}$: {ro('sí' if ok else 'no')}")
    return {"enunciado": enun(f"¿Cuáles de los valores ${'$, $'.join(map(str, vals))}$ pertenecen al recorrido de $f$? Explica con el vértice.", m),
            "solucion": f"El vértice es ${P(h, k)}$ y la parábola abre hacia {'arriba' if a > 0 else 'abajo'}: "
                        f"el recorrido son los $y{'\\geq' if a > 0 else '\\leq'}{T(k)}$. " + "; ".join(res) + ".",
            "dificultad": "M"}


@plantilla("Recorrido en un contexto", "Lee en la gráfica entre qué valores varía la altura.", actividad="problema_rutinario", habilidad="Modelar")
def c08_ctx(r, F, dif):
    a, t0, H, h0 = dat_lanz(r)
    tf = t0 + (H / a) ** 0.5
    if abs(tf - round(tf)) > 1e-9:
        return None
    tf = int(round(tf))
    py = 5 if H > 20 else (2 if H > 10 else 1)
    p = contexto((0, tf + 1), (0, py * (-(-(H + py) // py))), "tiempo (s)", "altura (m)", px=1, py=py,
                 my=py * (2 if H / py > 8 else 1))
    p.curva(lambda t: -a * (t - t0) ** 2 + H, dom=(0, tf), extremos=[(0, True), (tf, True)])
    m = F(p.figura())
    return {"enunciado": enun("La gráfica muestra la altura de un objeto lanzado hacia arriba, desde que sale hasta que toca el suelo.", m,
                              ["¿Entre qué instantes está definida la función (dominio)?", "¿Entre qué alturas varía (recorrido)?"]),
            "solucion": sol(f"$t\\in{ro(f'[0,{tf}]')}$ s", f"$h\\in{ro(f'[0,{H}]')}$ m"), "dificultad": "A" if dif == "A" else "M"}


# ================================================================== 09 · Dilatación y contracción
@plantilla("Más abierta o más cerrada", "Compara la parábola con $y=x^2$ (trazo segmentado): indica si es más abierta o más cerrada.")
def c09_compara(r, F, dif):
    a = r.choice([2, 3, Q(1, 2), Q(1, 3), -2, Q(-1, 2)] if dif != "B" else [2, 3, Q(1, 2)])
    a = Q(a)
    p = plano((-4, 4), (-6, 6) if a < 0 else (-1, 9), ancho=4.0)
    p.curva(lambda x: float(a) * x * x, nombre="$f$")
    p.curva(lambda x: x * x, punteada=True, nombre="$y=x^2$")
    m = F(p.figura())
    cer = abs(a) > 1
    return {"enunciado": enun("Observa la parábola $f(x)=ax^2$ y la parábola $y=x^2$.", m, ["¿$f$ es más abierta o más cerrada que $y=x^2$?",
            "¿Qué puedes decir del valor de $a$?"]),
            "solucion": sol(ro("más cerrada" if cer else "más abierta"), f"${ro('|a|>1' if cer else '0<|a|<1')}$"
                            + (", y $a$ es negativo porque abre hacia abajo." if a < 0 else ", con $a$ positivo.")),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Calcula a con un punto", "Usa el punto marcado para calcular el valor de $a$ en $f(x)=ax^2$.", actividad="practica",
           habilidad="Resolver problemas")
def c09_punto(r, F, dif):
    for _ in range(50):
        a = Q(r.choice([2, 3, -2, -3, 1, -1] if dif == "B" else [Q(1, 2), Q(-1, 2), Q(1, 4), 2, -2, 3]))
        x0 = r.choice([1, 2, -2, 3, -1])
        y0 = a * x0 * x0
        if y0.denominator == 1 and abs(y0) <= 9:
            break
    yr = (-1, 10) if a > 0 else (-10, 1)
    p = plano((-4, 4), yr, ancho=4.0)
    p.curva(lambda x: float(a) * x * x)
    p.punto(x0, y0, f"${P(x0, y0)}$")
    m = F(p.figura())
    return {"enunciado": enun("La parábola es la gráfica de $f(x)=ax^2$ y pasa por el punto marcado. Calcula $a$.", m),
            "solucion": f"${T(y0)}=a\\cdot{S(x0)}^2$, así que $a=\\dfrac{{{T(y0)}}}{{{x0 * x0}}}={ro(T(a))}$.",
            "dificultad": "B" if a.denominator == 1 else "M"}


@plantilla("Ordena según la abertura", "Ordena las parábolas de la más cerrada a la más abierta y relaciona cada una con su expresión.",
           habilidad="Argumentar")
def c09_ordena(r, F, dif):
    vals = r.sample([Q(1, 2), Q(1, 4), 1, 2, 3, 4], 3)
    vals = [Q(v) for v in vals]
    p = plano((-4, 4), (-1, 9), ancho=4.2)
    nombres = ["$f$", "$g$", "$h$"]
    estilos = [{}, {"punteada": True}, {"punteada": "dotted"}]
    orden = list(range(3))
    r.shuffle(orden)
    for i, j in enumerate(orden):
        p.curva((lambda a: lambda x: float(a) * x * x)(vals[j]), nombre=nombres[i], **estilos[i])
    m = F(p.figura())
    exprs = sorted(vals)
    lista = ", ".join(f"$y={'' if v == 1 else T(v)}x^2$" for v in exprs)
    corr = sorted(range(3), key=lambda i: -vals[orden[i]])
    return {"enunciado": enun(f"Las parábolas $f$, $g$ y $h$ corresponden, en algún orden, a {lista}.", m,
                              ["Ordénalas de la más cerrada a la más abierta.", "Escribe la expresión de cada una."]),
            "solucion": sol(", ".join(f"${ro(nombres[i][1])}$" for i in corr),
                            "; ".join(f"{nombres[i]}: ${ro('y=' + ('' if vals[orden[i]] == 1 else T(vals[orden[i]])) + 'x^2')}$" for i in range(3))),
            "dificultad": "A"}


# ================================================================== 10 · Forma canónica
@plantilla("Forma canónica desde la gráfica", "Lee el vértice y escribe la función en forma canónica.", habilidad="Modelar")
def c10_escribe(r, F, dif):
    a, h, k = dat_parab(r, dif, a=r.choice([1, -1]) if dif == "B" else None)
    y1 = a + k
    m = F(g_parab(a, h, k, puntos=[(h + 1, y1, f"${P(h + 1, y1)}$")] if abs(a) != 1 else []).figura())
    extra = " El punto marcado también está en la parábola." if abs(a) != 1 else f" Considera que $a={T(a)}$."
    return {"enunciado": enun("Escribe la función en la forma $f(x)=a(x-h)^2+k$." + extra, m),
            "solucion": f"Vértice ${P(h, k)}$" + (f"; con el punto, ${T(y1)}=a\\cdot 1^2+{S(k)}$, $a={T(a)}$" if abs(a) != 1 else "")
                        + f". ${ro(canon(a, h, k))}$.",
            "dificultad": "M" if abs(a) == 1 else "A"}


@plantilla("Traslaciones de y = x²", "Describe cómo se trasladó $y=x^2$ (trazo segmentado) para obtener la parábola $f$.")
def c10_traslacion(r, F, dif):
    h, k = r.randint(-3, 3), r.randint(-4, 4)
    if h == 0 and k == 0:
        return None
    p = plano(rango([h - 3, h + 3, -3, 3], margen=0, minimo=8), rango([k, k + 4, 0, 4], margen=1, minimo=8))
    p.curva(lambda x: (x - h) ** 2 + k, nombre="$f$")
    p.curva(lambda x: x * x, punteada=True, nombre="$y=x^2$")
    m = F(p.figura())
    hor = "" if h == 0 else f"{abs(h)} unidad{'es' if abs(h) > 1 else ''} hacia la {'derecha' if h > 0 else 'izquierda'}"
    ver = "" if k == 0 else f"{abs(k)} unidad{'es' if abs(k) > 1 else ''} hacia {'arriba' if k > 0 else 'abajo'}"
    tr = " y ".join(t for t in (hor, ver) if t)
    return {"enunciado": enun("Observa las dos parábolas.", m, ["¿Cuántas unidades y hacia dónde se trasladó $y=x^2$?",
            "Escribe $f(x)$ en forma canónica."]),
            "solucion": sol(ro(tr), f"${ro(canon(1, Q(h), Q(k)))}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("De canónica a general con la gráfica", "Escribe la función en forma canónica y luego desarróllala hasta la forma general.",
           actividad="practica", habilidad="Resolver problemas")
def c10_general(r, F, dif):
    a, h, k = dat_parab(r, dif, a=r.choice([1, -1, 2]))
    a_, b, c = coef(a, h, k)
    m = F(g_parab(a, h, k, puntos=[(h + 1, a + k, f"${P(h + 1, a + k)}$")] if a != 1 else []).figura())
    return {"enunciado": enun("La parábola tiene el vértice que se ve en la gráfica" + (" y pasa por el punto marcado." if a != 1 else " y $a=1$."), m,
                              ["Escribe $f(x)$ en forma canónica.", "Desarrolla para obtener $f(x)=ax^2+bx+c$."]),
            "solucion": sol(f"${ro(canon(a, h, k))}$", f"${ro(poli2(a_, b, c))}$"), "dificultad": "A" if a != 1 else "M"}


# ================================================================== 11 · Análisis completo y aplicaciones
@plantilla("Análisis completo de una parábola", "Analiza la gráfica: concavidad, cortes con los ejes, vértice, eje de simetría y recorrido.")
def c11_analisis(r, F, dif):
    a, h, k = dat_parab(r, dif, raices=True)
    x1, x2 = raices(a, h, k)
    c = coef(a, h, k)[2]
    m = F(g_parab(a, h, k).figura())
    rec = f"\\left[{T(k)},+\\infty\\right[" if a > 0 else f"\\left]-\\infty,{T(k)}\\right]"
    return {"enunciado": enun("Observa la gráfica de la función cuadrática $f$.", m, ["Concavidad.", "Cortes con el eje $X$.",
            "Corte con el eje $Y$.", "Vértice y eje de simetría.", "Recorrido."]),
            "solucion": sol(ro("hacia arriba" if a > 0 else "hacia abajo"), f"${ro(P(x1, 0))}$ y ${ro(P(x2, 0))}$", f"${ro(P(0, c))}$",
                            f"$V={ro(P(h, k))}$, eje $x={ro(T(h))}$", f"${ro(rec)}$"),
            "dificultad": "M"}


@plantilla("Problema con una parábola", "Lee los datos en la gráfica para responder el problema.", actividad="problema_rutinario", habilidad="Modelar")
def c11_puente(r, F, dif):
    a, t0, H, h0 = dat_lanz(r)
    tf = t0 + (H / a) ** 0.5
    py = 5 if H > 20 else (2 if H > 10 else 1)
    p = contexto((0, int(tf) + 2), (0, py * (-(-(H + py) // py))), "tiempo (s)", "altura (m)", px=1, py=py,
                 my=py * (2 if H / py > 8 else 1))
    p.curva(lambda t: -a * (t - t0) ** 2 + H, dom=(0, tf))
    p.asintota(y=h0) if h0 > 0 else None
    m = F(p.figura())
    t1 = 2 * t0
    return {"enunciado": enun(f"Un objeto se lanza hacia arriba. Su altura es $h(t)=-{'' if a == 1 else a}(t-{t0})^2+{H}$.", m,
                              ["¿Cuál es la altura máxima y cuándo se alcanza?", f"¿En qué otro instante vuelve a estar a ${h0}$ m?",
                               f"Comprueba calculando $h({t1})$."]),
            "solucion": sol(f"${ro(H)}$ m a los ${ro(t0)}$ s", f"a los ${ro(t1)}$ s, por simetría respecto de $t={t0}$",
                            f"$h({t1})=-{'' if a == 1 else a}({t1}-{t0})^2+{H}={ro(h0)}$"),
            "dificultad": "A" if dif == "A" else "M"}


@plantilla("Lee e interpreta la gráfica", "Usa la gráfica para resolver la ecuación y la inecuación.", habilidad="Resolver problemas")
def c11_ecuacion(r, F, dif):
    a, h, k = dat_parab(r, dif, raices=True)
    x1, x2 = raices(a, h, k)
    m = F(g_parab(a, h, k).figura())
    pos = f"x<{T(x1)}\\text{{ o }}x>{T(x2)}"
    entre = f"{T(x1)}<x<{T(x2)}"
    return {"enunciado": enun("Observa la gráfica de $f$.", m, ["Resuelve $f(x)=0$.", "¿Para qué valores de $x$ se cumple $f(x)>0$?",
            "¿Para qué valores de $x$ se cumple $f(x)<0$?"]),
            "solucion": sol(f"$x={ro(T(x1))}$ o $x={ro(T(x2))}$", f"${ro(pos if a > 0 else entre)}$", f"${ro(entre if a > 0 else pos)}$"),
            "dificultad": "A"}


PLANTILLAS = {
    "01": [c01_signo, c01_expresion, c01_dos, c01_error],
    "02": [c02_leer, c02_completa, c02_compara],
    "03": [c03_leer, c03_cuantas, c03_factor],
    "04": [c04_signo, c04_paneles, c04_calcula],
    "05": [c05_leer, c05_formula, c05_simetricos],
    "06": [c06_leer, c06_simetrico, c06_error],
    "07": [c07_leer, c07_lanz, c07_compara],
    "08": [c08_leer, c08_pertenece, c08_ctx],
    "09": [c09_compara, c09_punto, c09_ordena],
    "10": [c10_escribe, c10_traslacion, c10_general],
    "11": [c11_analisis, c11_puente, c11_ecuacion],
}
