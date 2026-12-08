"""8B-ALG-AFIN · Función afín, lineal y constante: ejercicios que se responden mirando la recta."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import (NOMBRES, P, S, T, afin, contexto, dat_recta, enun, g_recta, plano, plantilla, red, ro, sol)


def recta(r, dif, **kw):
    return dat_recta(r, enteras=(dif == "B"), **kw)


def dos(r, dif):
    """Dos rectas distintas con puntos enteros, para comparar."""
    for _ in range(100):
        m1, n1 = recta(r, dif)
        m2, n2 = recta(r, dif)
        if (m1, n1) != (m2, n2) and m1 != m2:
            return (m1, n1), (m2, n2)
    raise RuntimeError


def g_dos(a, b, lim=5):
    p = plano((-lim, lim), (-lim, lim))
    p.curva(lambda x: float(a[0]) * x + float(a[1]), nombre="$f$")
    p.curva(lambda x: float(b[0]) * x + float(b[1]), punteada=True, nombre="$g$")
    return p


# ================================================================== 01 · Pendiente y coeficiente de posición
@plantilla("Pendiente y coeficiente de posición en la gráfica", "Lee en la gráfica el coeficiente de posición y calcula la pendiente.")
def a01_leer(r, F, dif):
    m, n = recta(r, dif)
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Observa la recta, gráfica de $f(x)=mx+n$.", m_, ["¿Cuál es el coeficiente de posición $n$?",
            "Usa dos puntos de la recta para calcular la pendiente $m$."]),
            "solucion": sol(f"$n={ro(T(n))}$", f"$m={ro(T(m))}$"), "dificultad": "B" if m.denominator == 1 else "M"}


@plantilla("Pendiente con dos puntos marcados", "Calcula la pendiente con los dos puntos marcados y escribe la función.", actividad="practica",
           habilidad="Resolver problemas")
def a01_puntos(r, F, dif):
    m, n = recta(r, dif)
    pts = [p for p in red(m, n) if p[0] != 0]
    if len(pts) < 2:
        return None
    a, b = r.sample(pts, 2)
    a, b = sorted([a, b])
    m_ = F(g_recta(m, n, [(a[0], a[1], f"$A{P(*a)}$"), (b[0], b[1], f"$B{P(*b)}$")]).figura())
    return {"enunciado": enun("La recta pasa por los puntos $A$ y $B$.", m_, ["Calcula su pendiente.", "¿Cuál es su coeficiente de posición?",
            "Escribe $f(x)$."]),
            "solucion": sol(f"$m=\\dfrac{{{T(b[1])}-{S(a[1])}}}{{{T(b[0])}-{S(a[0])}}}={ro(T(m))}$", f"$n={ro(T(n))}$", f"${ro(afin(m, n))}$"),
            "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("Compara pendientes", "Compara las pendientes de las dos rectas.", habilidad="Argumentar")
def a01_compara(r, F, dif):
    a, b = dos(r, dif)
    m_ = F(g_dos(a, b).figura())
    may = "f" if a[0] > b[0] else "g"
    return {"enunciado": enun("Observa las rectas $f$ (trazo continuo) y $g$ (trazo segmentado).", m_, ["Calcula la pendiente de cada una.",
            "¿Cuál tiene mayor pendiente?"]),
            "solucion": sol(f"$m_f={ro(T(a[0]))}$, $m_g={ro(T(b[0]))}$", f"${ro(may)}$"), "dificultad": "M"}


# ================================================================== 02 · Intersecciones con los ejes
@plantilla("Cortes con los ejes en la gráfica", "Lee en la gráfica los puntos donde la recta corta a los ejes.")
def a02_leer(r, F, dif):
    m, n = recta(r, dif, cruce_x=True)
    x0 = -n / m
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Observa la gráfica de la función afín $f$.", m_, ["¿En qué punto corta al eje $Y$?", "¿En qué punto corta al eje $X$?",
            "¿Cuál es la solución de $f(x)=0$?"]),
            "solucion": sol(f"${ro(P(0, n))}$", f"${ro(P(x0, 0))}$", f"$x={ro(T(x0))}$"), "dificultad": "B"}


@plantilla("Comprueba los cortes con los ejes", "Calcula los cortes con los ejes y comprueba con la gráfica.", actividad="practica",
           habilidad="Resolver problemas")
def a02_calcula(r, F, dif):
    m, n = recta(r, dif, cruce_x=True)
    x0 = -n / m
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun(f"La gráfica es la de ${afin(m, n)}$.", m_, ["Calcula $f(0)$.", "Resuelve $f(x)=0$.", "¿Coinciden con la gráfica?"]),
            "solucion": sol(f"$f(0)={ro(T(n))}$", f"$x={ro(T(x0))}$", f"Sí: corta en ${P(0, n)}$ y en ${P(x0, 0)}$."),
            "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("Recta a partir de sus cortes", "Usa los dos cortes con los ejes para escribir la función.", habilidad="Modelar")
def a02_escribe(r, F, dif):
    m, n = recta(r, dif, cruce_x=True)
    x0 = -n / m
    m_ = F(g_recta(m, n, [(0, n, f"${P(0, n)}$"), (x0, 0, f"${P(x0, 0)}$")]).figura())
    return {"enunciado": enun("La recta corta a los ejes en los puntos marcados. Escribe la función afín que representa.", m_),
            "solucion": f"$n={T(n)}$ y $m=\\dfrac{{0-{S(n)}}}{{{T(x0)}-0}}={T(m)}$, así que ${ro(afin(m, n))}$.", "dificultad": "M"}


# ================================================================== 03 · Crecimiento y decrecimiento
@plantilla("¿Crece o decrece?", "Indica si cada función es creciente, decreciente o constante y relaciónalo con su pendiente.", habilidad="Argumentar")
def a03_dos(r, F, dif):
    a, b = dos(r, dif)
    if (a[0] > 0) == (b[0] > 0) and dif == "B":
        return None
    m_ = F(g_dos(a, b).figura())

    def cd(m):
        return "creciente ($m>0$)" if m > 0 else "decreciente ($m<0$)"
    return {"enunciado": enun("Observa las rectas $f$ (trazo continuo) y $g$ (trazo segmentado).", m_),
            "solucion": f"$f$: {ro(cd(a[0]))}; $g$: {ro(cd(b[0]))}.", "dificultad": "B" if dif == "B" else "M"}


@plantilla("Variación en un tramo", "Lee en la gráfica cuánto cambia $y$ cuando $x$ aumenta.", habilidad="Resolver problemas")
def a03_variacion(r, F, dif):
    m, n = recta(r, dif)
    pts = red(m, n)
    if len(pts) < 2:
        return None
    a, b = pts[0], pts[-1]
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun(f"Observa la recta.", m_, [f"¿Cuánto vale $y$ cuando $x={T(a[0])}$ y cuando $x={T(b[0])}$?",
            "¿La función aumenta o disminuye? ¿En cuánto cambia $y$ por cada unidad que aumenta $x$?"]),
            "solucion": sol(f"${ro(T(a[1]))}$ y ${ro(T(b[1]))}$", f"{ro('aumenta' if m > 0 else 'disminuye')}; cambia en ${ro(T(m))}$ por unidad."),
            "dificultad": "M"}


@plantilla("Detecta el error: crecimiento", "Explica el error del estudiante al decidir si la función crece.", actividad="detecta_el_error",
           habilidad="Argumentar")
def a03_error(r, F, dif):
    for _ in range(50):
        m, n = recta(r, dif)
        if (m > 0) != (n > 0):
            break
    else:
        return None
    m_ = F(g_recta(m, n).figura())
    nom = r.choice(NOMBRES)
    dice = "creciente" if n > 0 else "decreciente"
    return {"enunciado": enun(f"{nom} dice que la función es {dice} porque corta al eje $Y$ en {'un valor positivo' if n > 0 else 'un valor negativo'}.", m_),
            "solucion": f"El corte con el eje $Y$ no dice si crece. La pendiente es $m={T(m)}$, así que la función es "
                        f"{ro('creciente' if m > 0 else 'decreciente')}.", "dificultad": "M"}


# ================================================================== 04 · Imagen y preimagen
@plantilla("Imagen y preimagen en la gráfica", "Lee en la gráfica la imagen y la preimagen pedidas.")
def a04_leer(r, F, dif):
    m, n = recta(r, dif)
    pts = red(m, n)
    if len(pts) < 3:
        return None
    a, b = r.sample(pts, 2)
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Observa la gráfica de $f$.", m_, [f"¿Cuál es la imagen de ${T(a[0])}$?", f"¿Cuál es la preimagen de ${T(b[1])}$?"]),
            "solucion": sol(f"$f({T(a[0])})={ro(T(a[1]))}$", f"$x={ro(T(b[0]))}$"), "dificultad": "B"}


@plantilla("Imagen fuera de la cuadrícula", "Escribe la función a partir de la gráfica y úsala para calcular valores que no se ven.",
           actividad="practica", habilidad="Resolver problemas")
def a04_fuera(r, F, dif):
    m, n = recta(r, dif)
    xg = r.choice([8, 10, 12, -8])
    yg = m * xg + n
    m_ = F(g_recta(m, n).figura())
    yb = r.choice([12, 15, 20, -10])
    xb = (yb - n) / m
    return {"enunciado": enun("Observa la recta.", m_, ["Escribe la función.", f"Calcula $f({xg})$.", f"¿Para qué $x$ se cumple $f(x)={yb}$?"]),
            "solucion": sol(f"${ro(afin(m, n))}$", f"$f({xg})={ro(T(yg))}$", f"$x={ro(T(xb))}$"), "dificultad": "A"}


@plantilla("Compara imágenes", "Usa la gráfica para comparar las imágenes de las dos funciones.", habilidad="Argumentar")
def a04_compara(r, F, dif):
    a, b = dos(r, dif)
    xi = -(a[1] - b[1]) / (a[0] - b[0])
    yi = a[0] * xi + a[1]
    if xi.denominator != 1 or yi.denominator != 1 or abs(xi) > 4 or abs(yi) > 4:
        return None
    m_ = F(g_dos(a, b).figura())
    return {"enunciado": enun("Observa las rectas $f$ (trazo continuo) y $g$ (trazo segmentado).", m_, ["¿Para qué valor de $x$ las dos funciones tienen la misma imagen?",
            "¿Cuál es esa imagen?"]),
            "solucion": sol(f"$x={ro(T(xi))}$", f"${ro(T(yi))}$, en el punto ${P(xi, yi)}$ donde se cortan."), "dificultad": "M"}


# ================================================================== 05 · Función lineal
@plantilla("¿Es lineal?", "Decide cuál de las dos rectas es una función lineal y explica.", habilidad="Argumentar")
def a05_cual(r, F, dif):
    m1 = r.choice([q for q in [Q(1), Q(2), Q(-1), Q(1, 2), Q(-2), Q(-1, 2)]])
    m2, n2 = recta(r, dif)
    if m1 == m2:
        return None
    lin = r.choice(["f", "g"])
    a, b = ((m1, Q(0)), (m2, n2)) if lin == "f" else ((m2, n2), (m1, Q(0)))
    m_ = F(g_dos(a, b).figura())
    return {"enunciado": enun("Observa las rectas $f$ (trazo continuo) y $g$ (trazo segmentado).", m_, ["¿Cuál representa una función lineal? Explica.",
            "Escribe su expresión."]),
            "solucion": sol(f"${ro(lin)}$, porque pasa por el origen $(0,0)$.", f"${ro(afin(m1, 0, lin + '(x)'))}$"), "dificultad": "M"}


@plantilla("Constante de proporcionalidad en la gráfica", "Lee un punto de la recta y calcula la constante de proporcionalidad.", habilidad="Resolver problemas")
def a05_k(r, F, dif):
    m = r.choice([Q(2), Q(3), Q(-2), Q(1, 2), Q(-1, 3), Q(3, 2)] if dif != "B" else [Q(2), Q(3), Q(-2), Q(-1)])
    pts = [p for p in red(m, Q(0)) if p[0] > 0]
    if not pts:
        return None
    a = pts[-1]
    m_ = F(g_recta(m, Q(0), [(a[0], a[1], f"${P(*a)}$")]).figura())
    return {"enunciado": enun("La recta es la gráfica de la función lineal $f(x)=kx$.", m_, ["Calcula $k$ usando el punto marcado.", "Calcula $f(10)$."]),
            "solucion": sol(f"$k=\\dfrac{{{T(a[1])}}}{{{T(a[0])}}}={ro(T(m))}$", f"$f(10)={ro(T(10 * m))}$"), "dificultad": "B" if m.denominator == 1 else "M"}


@plantilla("Proporcionalidad en un contexto", "Lee la gráfica y responde el problema.", actividad="problema_rutinario", habilidad="Modelar")
def a05_ctx(r, F, dif):
    precio = r.choice([500, 800, 1000, 1200, 1500])
    obj = r.choice(["kilo de manzanas", "cuaderno", "litro de bencina blanca", "metro de cinta"])
    xmax = 6
    p = contexto((0, xmax), (0, precio * xmax), "cantidad", "costo (\\$)", px=1, py=precio, my=precio * 2)
    p.curva(lambda x: precio * x, dom=(0, xmax))
    p.punto(2, 2 * precio)
    m_ = F(p.figura())
    q = r.choice([9, 12, 15])
    return {"enunciado": enun(f"La gráfica muestra el costo según la cantidad comprada (cada {obj} cuesta lo mismo).", m_,
                              ["¿Cuánto cuesta una unidad?", "Escribe la función del costo $C(x)$.", f"¿Cuánto cuestan ${q}$ unidades?"]),
            "solucion": sol(f"${ro(f'\\${precio}')}$", f"${ro(f'C(x)={precio}x')}$", f"${ro(f'\\${precio * q}')}$"), "dificultad": "M"}


# ================================================================== 06 · Función constante
@plantilla("Función constante en la gráfica", "Escribe la función constante que se ve en la gráfica y responde.")
def a06_leer(r, F, dif):
    c = Q(r.choice([v for v in range(-4, 5) if v != 0]))
    m_ = F(g_recta(Q(0), c).figura())
    x = r.choice([-3, 2, 7, 100])
    return {"enunciado": enun("Observa la recta horizontal.", m_, ["Escribe la función.", f"¿Cuánto vale $f({x})$?", "¿Cuál es su pendiente?"]),
            "solucion": sol(f"${ro(f'f(x)={T(c)}')}$", f"${ro(T(c))}$", f"$m={ro('0')}$"), "dificultad": "B"}


@plantilla("Constante, creciente o decreciente", "Clasifica cada recta como creciente, decreciente o constante.", habilidad="Argumentar")
def a06_clasifica(r, F, dif):
    c = Q(r.choice([v for v in range(-4, 5) if v != 0]))
    m2, n2 = recta(r, dif)
    if n2 == c:
        return None
    a, b = ((Q(0), c), (m2, n2)) if r.random() < 0.5 else ((m2, n2), (Q(0), c))
    m_ = F(g_dos(a, b).figura())

    def cl(m):
        return "constante" if m == 0 else ("creciente" if m > 0 else "decreciente")
    return {"enunciado": enun("Observa las rectas $f$ (trazo continuo) y $g$ (trazo segmentado) y escribe la expresión de la constante.", m_),
            "solucion": f"$f$: {ro(cl(a[0]))}; $g$: {ro(cl(b[0]))}. La constante es ${ro(('f' if a[0] == 0 else 'g') + f'(x)={T(c)}')}$.",
            "dificultad": "M"}


@plantilla("Tarifa fija", "Lee la gráfica de la tarifa y responde.", actividad="problema_rutinario", habilidad="Modelar")
def a06_ctx(r, F, dif):
    t = r.choice([2000, 2500, 3000, 4000])
    p = contexto((0, 8), (0, t + 1000 * 2), "horas", "costo (\\$)", px=1, py=1000, my=1000)
    p.curva(lambda x: t, dom=(0, 8))
    m_ = F(p.figura())
    return {"enunciado": enun("Un estacionamiento cobra una tarifa por día, sin importar cuántas horas se use. La gráfica muestra el costo.", m_,
                              ["¿Cuánto se paga por $3$ horas? ¿Y por $7$?", "Escribe la función del costo.", "¿Qué tipo de función es?"]),
            "solucion": sol(f"${ro(f'\\${t}')}$ en ambos casos", f"${ro(f'C(x)={t}')}$", ro("constante")), "dificultad": "B"}


# ================================================================== 07 · Función a partir de puntos
@plantilla("Función a partir de dos puntos de la gráfica", "Elige dos puntos de la recta y escribe la función afín.", habilidad="Modelar")
def a07_dos(r, F, dif):
    m, n = recta(r, dif)
    pts = red(m, n)
    m_ = F(g_recta(m, n).figura())
    return {"enunciado": enun("Escribe la expresión de la función cuya gráfica es esta recta.", m_),
            "solucion": f"Por ejemplo, con ${P(*pts[0])}$ y ${P(*pts[-1])}$: $m={T(m)}$; corta al eje $Y$ en $n={T(n)}$. ${ro(afin(m, n))}$.",
            "dificultad": "M" if m.denominator == 1 else "A"}


@plantilla("¿Está el punto en la recta?", "Escribe la función y decide si cada punto pertenece a la recta.", habilidad="Argumentar")
def a07_pertenece(r, F, dif):
    m, n = recta(r, dif)
    m_ = F(g_recta(m, n).figura())
    x1 = r.choice([6, 8, -6, 10])
    x2 = r.choice([7, 9, -7, 12])
    y1, y2 = m * x1 + n, m * x2 + n + r.choice([1, -1, 2])
    return {"enunciado": enun("Observa la recta.", m_, ["Escribe su función.", f"¿Pertenecen a la recta los puntos ${P(x1, y1)}$ y ${P(x2, y2)}$?"]),
            "solucion": sol(f"${ro(afin(m, n))}$", f"${P(x1, y1)}$: {ro('sí')}; ${P(x2, y2)}$: {ro('no')}, porque $f({x2})={T(m * x2 + n)}$."),
            "dificultad": "A"}


@plantilla("Valores leídos en la gráfica", "Lee en la gráfica los valores pedidos y escribe la función.", actividad="numero_que_falta")
def a07_tabla(r, F, dif):
    m, n = recta(r, dif)
    pts = red(m, n)
    if len(pts) < 3:
        return None
    xs = sorted(r.sample([p[0] for p in pts], 3))
    m_ = F(g_recta(m, n).figura())
    fila = " & ".join(f"${x}$" for x in xs)
    return {"enunciado": enun(f"Lee los valores de $f(x)$ para $x={xs[0]}$, $x={xs[1]}$ y $x={xs[2]}$ y escribe la función.", m_),
            "solucion": ", ".join(f"$f({x})={ro(T(m * x + n))}$" for x in xs) + f". ${ro(afin(m, n))}$.", "dificultad": "B" if m.denominator == 1 else "M"}


# ================================================================== 08 · Resolución de problemas
def dat_ctx(r):
    return r.choice([("Un taxi cobra un cargo fijo más un valor por kilómetro", "distancia (km)", "costo (\\$)", r.choice([400, 500, 600]),
                      r.choice([300, 400, 500]), 100),
                     ("Un estanque tiene agua y se sigue llenando a ritmo constante", "tiempo (min)", "agua (L)", r.choice([10, 20, 30]),
                      r.choice([5, 10, 15]), 10),
                     ("Una vela se consume a ritmo constante", "tiempo (h)", "altura (cm)", r.choice([20, 24, 30]), -r.choice([2, 3, 4]), 2)])


@plantilla("Problema con una función afín", "Lee en la gráfica el valor inicial y la variación, y responde.", actividad="problema_rutinario",
           habilidad="Modelar")
def a08_problema(r, F, dif):
    txt, tx, ty, b, a, py = dat_ctx(r)
    xmax = 8 if a > 0 else min(8, b // -a)
    ymax = max(b, b + a * xmax)
    py = py * (2 if ymax / py > 12 else 1) * (2 if ymax / py > 24 else 1)
    p = contexto((0, xmax), (0, py * (-(-ymax // py) + 1)), tx, ty, px=1, py=py, my=py * 2)
    p.curva(lambda x: b + a * x, dom=(0, xmax))
    m_ = F(p.figura())
    xq = 15 if a > 0 else (b // -a)
    return {"enunciado": enun(f"{txt}. La gráfica muestra la situación.", m_, ["¿Cuál es el valor inicial?", "¿Cuánto cambia por cada unidad del eje horizontal?",
            "Escribe la función.", (f"¿Cuál será el valor para $x={xq}$?" if a > 0 else "¿En qué momento se consume por completo?")]),
            "solucion": sol(f"${ro(b)}$", f"${ro(a)}$", f"${ro(f'y={a}x+{b}' if a > 0 else f'y={b}{a}x')}$",
                            f"${ro(b + a * xq)}$" if a > 0 else f"$x={ro(xq)}$"),
            "dificultad": "M"}


@plantilla("Compara dos planes", "Compara los dos planes usando la gráfica.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def a08_planes(r, F, dif):
    for _ in range(100):
        b1, a1 = r.choice([0, 2000, 4000]), r.choice([1000, 1500, 2000])
        b2, a2 = r.choice([6000, 8000, 10000]), r.choice([500, 1000])
        if a1 > a2 and (b2 - b1) % (a1 - a2) == 0 and 2 <= (b2 - b1) // (a1 - a2) <= 7:
            break
    else:
        return None
    xc = (b2 - b1) // (a1 - a2)
    ymax = max(b1 + a1 * 10, b2 + a2 * 10)
    p = contexto((0, 10), (0, 2000 * (-(-ymax // 2000))), "meses", "costo (\\$)", px=1, py=2000, my=4000)
    p.curva(lambda x: b1 + a1 * x, dom=(0, 10), nombre="plan A")
    p.curva(lambda x: b2 + a2 * x, dom=(0, 10), punteada=True, nombre="plan B")
    m_ = F(p.figura())
    return {"enunciado": enun("La gráfica muestra el costo acumulado de dos planes de un gimnasio.", m_, ["¿Cuál es la inscripción de cada plan?",
            "¿Después de cuántos meses cuestan lo mismo?", "Si alguien se queda un año, ¿qué plan le conviene?"]),
            "solucion": sol(f"A: ${ro(f'\\${b1}')}$; B: ${ro(f'\\${b2}')}$", f"a los ${ro(xc)}$ meses", f"{ro('el plan B')}, porque desde el mes {xc} es más barato."),
            "dificultad": "A"}


@plantilla("Encuentra el dato que falta", "Usa la gráfica para encontrar el dato que se pide.", actividad="numero_que_falta", habilidad="Resolver problemas")
def a08_falta(r, F, dif):
    txt, tx, ty, b, a, py = dat_ctx(r)
    if a < 0:
        return None
    xmax = 8
    ymax = b + a * xmax
    py = py * (2 if ymax / py > 12 else 1) * (2 if ymax / py > 24 else 1)
    p = contexto((0, xmax), (0, py * (-(-ymax // py) + 1)), tx, ty, px=1, py=py, my=py * 2)
    p.curva(lambda x: b + a * x, dom=(0, xmax))
    m_ = F(p.figura())
    meta = b + a * r.choice([12, 16, 20])
    return {"enunciado": enun(f"{txt}. ¿Para qué valor del eje horizontal se llega a ${meta}$?", m_),
            "solucion": f"$y={a}x+{b}$; ${meta}={a}x+{b}$, así que $x={ro((meta - b) // a)}$.", "dificultad": "M" if dif != "A" else "A"}


PLANTILLAS = {
    "01": [a01_leer, a01_puntos, a01_compara],
    "02": [a02_leer, a02_calcula, a02_escribe],
    "03": [a03_dos, a03_variacion, a03_error],
    "04": [a04_leer, a04_fuera, a04_compara],
    "05": [a05_cual, a05_k, a05_ctx],
    "06": [a06_leer, a06_clasifica, a06_ctx],
    "07": [a07_dos, a07_pertenece, a07_tabla],
    "08": [a08_problema, a08_planes, a08_falta],
}
