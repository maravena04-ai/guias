"""algebra_graficos.py · Gráficas en los bancos de funciones de Álgebra (encargo del docente, 20-11-2026).

El docente pidió que la mayoría de las preguntas de funciones traigan gráficas (en el diagnóstico, ninguno de los
2.535 ejercicios e ítems de los 9 contenidos de funciones tenía una). Este script, con datos al azar (semilla fija) y
respuestas calculadas (fracciones exactas):
- agrega ítems de selección múltiple con gráfica: leer la gráfica (pendiente, intersecciones, vértice, asíntota,
  imagen y preimagen), identificar la función a partir de su gráfica y elegir entre cuatro gráficas (I a IV);
- agrega ejercicios de desarrollo con gráfica (varias preguntas sobre la misma gráfica) y ejercicios de construir la
  gráfica (la solución trae la gráfica correcta);
- pone la gráfica en la solución de los ejercicios existentes que piden graficar, construir la ficha de la función o
  describir sus transformaciones (los de la lista EXISTENTES).
Las gráficas siguen alg_graficos.py: ningún texto tapa la curva y los puntos que se leen caen en la cuadrícula. El
enunciado no repite lo que el estudiante debe leer en la gráfica.

Lo agregado lleva "origen": "graficos" y figuras <contenido>-Hnnn. Es idempotente: al volver a ejecutarlo quita lo
que agregó (y la gráfica que puso en las soluciones existentes) y lo vuelve a generar igual.
Va después de las fábricas de nivel, de algebra_ampliacion.py y de algebra_items_complemento.py.
Uso (desde la raíz):  python3 herramientas/fabricas/base/algebra_graficos.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import math
import os
import random
import re
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alg_graficos as A  # noqa: E402
from est import tabla  # noqa: E402
from est_graficos import Reg  # noqa: E402
from geo import RAIZ  # noqa: E402

ORIGEN = "graficos"
TRAS_FIG = re.compile(r"\]\]\\\\ ?")
ROM = ["I", "II", "III", "IV"]


# ------------------------------------------------------------------ LaTeX
def T(q):
    """Número exacto (int o Fraction) en LaTeX."""
    q = Q(q)
    if q.denominator == 1:
        return str(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def m_(s):
    return f"${s}$"


def termino(c, var, primero):
    """c·var con signo, para escribir expresiones: 1x -> x, -1x -> -x."""
    c = Q(c)
    if c == 0:
        return ""
    sg = "-" if c < 0 else ("" if primero else "+")
    a = abs(c)
    if var:
        cuerpo = ("" if a == 1 else T(a)) + var
    else:
        cuerpo = T(a)
    return sg + cuerpo


def expr(*pares):
    """expr((m,'x'),(n,'')) -> '2x+1'. Si todo es 0, '0'."""
    out = ""
    for c, v in pares:
        out += termino(c, v, out == "")
    return out or "0"


def afin(m, n, lhs="f(x)"):
    return f"{lhs}={expr((m, 'x'), (n, ''))}"


def P(x, y):
    return f"({T(x)},{T(y)})"


def poli2(a, b, c, lhs="f(x)"):
    return f"{lhs}={expr((a, 'x^2'), (b, 'x'), (c, ''))}"


def canon(a, h, k, lhs="f(x)"):
    a = Q(a)
    base = "x^2" if h == 0 else (f"(x-{T(h)})^2" if h > 0 else f"(x+{T(-h)})^2")
    pre = "" if a == 1 else ("-" if a == -1 else T(a))
    s = pre + base
    if k:
        s += ("+" if k > 0 else "-") + T(abs(k))
    return f"{lhs}={s}"


def conj(xs):
    return "\\{" + ",".join(T(x) for x in xs) + "\\}"


def intervalo(a, b, ca=True, cb=False):
    ia = "-\\infty" if a is None else T(a)
    ib = "+\\infty" if b is None else T(b)
    return ("\\left[" if ca and a is not None else "\\left]") + ia + ",\\," + ib + ("\\right]" if cb and b is not None else "\\right[")


# ------------------------------------------------------------------ registro de preguntas
def SM(sub, enun, correcta, dist, dif, hab="Representar"):
    if not dist or len(dist) < 3:
        return None
    alts = [correcta] + [a for a, _ in dist[:3]]
    if len(set(alts)) != 4:
        return None
    return {"sub": sub, "enun": enun, "c": correcta, "d": dist[:3], "dif": dif, "hab": hab}


def tres(correcta, cands):
    out, vistos = [], {correcta}
    for a, e in cands:
        if a not in vistos:
            out.append((a, e))
            vistos.add(a)
    return out[:3] if len(out) >= 3 else None


def paneles_sm(r, F, sub, enun, planos_errores, dif, hab="Representar"):
    """planos_errores: [(Plano, None)] la correcta primero, luego [(Plano, error)]. La figura se arma en armar(), cuando
    se sabe en qué letra debe quedar la clave (el gráfico correcto va en esa posición y los demás al azar)."""
    return {"sub": sub, "enun": enun, "paneles": planos_errores, "dif": dif, "hab": hab, "romanos": True, "c": "I",
            "d": [("II", ""), ("III", ""), ("IV", "")], "huella": enun + "".join("|".join(p.cuerpo()) for p, _ in planos_errores)}


def armar_paneles(g, r, F, letra):
    pe = g["paneles"]
    pos = "ABCD".index(letra)
    otros = r.sample(range(1, 4), 3)
    idx = otros[:pos] + [0] + otros[pos:]
    fig = F(A.paneles([pe[t][0] for t in idx]))
    g["enun"] = f"{g['enun']}\\\\{fig}"
    g["errs"] = {"ABCD"[p]: pe[idx[p]][1] for p in range(4) if p != pos}


def plano(xr=(-5, 5), yr=(-5, 5), ancho=4.6, **kw):
    return A.Plano(xr, yr, ancho=ancho, **kw)


def mini(xr=(-4, 4), yr=(-4, 4), **kw):
    return A.Plano(xr, yr, ancho=2.9, marcas=(2, 2), **kw)


def ventana(xs, ys, minimo=4, margen=1):
    """Rango entero que contiene los valores con margen (y el 0)."""
    a = math.floor(min(list(xs) + [0])) - margen
    b = math.ceil(max(list(xs) + [0])) + margen
    while b - a < minimo:
        a, b = a - 1, b + 1
    return a, b


def paso_para(span, max_lineas=12):
    for p in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        if span / p <= max_lineas:
            return p
    return 1000


def plano_auto(xs, ys, ancho=4.6, alto_max=5.0, cuadrado=True):
    """Plano con rango que contiene los puntos clave; paso de la cuadrícula según el tamaño."""
    xr, yr = ventana(xs, ys), ventana(ys, xs)
    px = paso_para(xr[1] - xr[0])
    py = paso_para(yr[1] - yr[0])
    xr = (px * math.floor(xr[0] / px), px * math.ceil(xr[1] / px))
    yr = (py * math.floor(yr[0] / py), py * math.ceil(yr[1] / py))
    ux = ancho / (xr[1] - xr[0])
    uy = ux if cuadrado and px == py else None
    if uy is None or (yr[1] - yr[0]) * uy > alto_max:
        uy = min(alto_max, max(3.2, (yr[1] - yr[0]) * ux)) / (yr[1] - yr[0])
    mx = px * (2 if (xr[1] - xr[0]) / px > 8 else 1)
    my = py * (2 if (yr[1] - yr[0]) / py > 8 else 1)
    return A.Plano(xr, yr, ux=ux, uy=uy, paso=(px, py), marcas=(mx, my))


# ================================================================== 8B-ALG-AFIN · Función afín, lineal y constante
PEND = [Q(1), Q(2), Q(3), Q(-1), Q(-2), Q(-3), Q(1, 2), Q(-1, 2), Q(1, 3), Q(-1, 3), Q(3, 2), Q(-3, 2), Q(2, 3), Q(-2, 3)]


def red(m, n, lim=5):
    """Puntos enteros de y=mx+n dentro de [-lim, lim]^2."""
    return [(x, m * x + n) for x in range(-lim, lim + 1) if (m * x + n).denominator == 1 and abs(m * x + n) <= lim]


def dat_recta(r, enteras=False, n0=True, cruce_x=False, lim=5):
    for _ in range(500):
        m = r.choice([q for q in PEND if not enteras or q.denominator == 1])
        n = Q(r.randint(-4, 4))
        if n0 and n == 0:
            continue
        if cruce_x and ((-n / m).denominator != 1 or abs(-n / m) > lim - 1 or n == 0):
            continue
        if len(red(m, n, lim)) >= 3:
            return m, n
    raise RuntimeError("sin recta")


def g_recta(m, n, puntos=(), lim=5, ancho=4.6, color="azul", nombre=None):
    p = A.Plano((-lim, lim), (-lim, lim), ancho=ancho)
    p.curva(lambda x: float(m) * x + float(n), color=color, nombre=nombre)
    for x, y, *rot in puntos:
        p.punto(x, y, rot[0] if rot else None)
    return p


def af_n(r, F):
    m, n = dat_recta(r)
    fig = F(g_recta(m, n).figura())
    x0 = -n / m
    d = tres(m_(T(n)), [(m_(T(x0)), "lee el corte con el eje $X$ en vez del corte con el eje $Y$"), (m_(T(m)), "confunde el coeficiente de posición con la pendiente"),
                        (m_(T(-n)), "cambia el signo del corte"), (m_(T(n + 1)), "lee una línea de la cuadrícula equivocada")])
    return SM("01", f"¿Cuál es el coeficiente de posición $n$ de la función afín representada en el gráfico?\\\\{fig}", m_(T(n)), d, "B")


def af_m(r, F):
    m, n = dat_recta(r)
    pts = red(m, n)
    a, b = pts[0], pts[-1]
    fig = F(g_recta(m, n, [a, b]).figura())
    dif = "M" if m.denominator == 1 else "A"
    d = tres(m_(T(m)), [(m_(T(1 / m)), "divide el avance horizontal por el vertical"), (m_(T(-m)), "se equivoca en el signo: no mira si la recta sube o baja"),
                        (m_(T(n)), "confunde la pendiente con el coeficiente de posición"), (m_(T(m + 1)), "cuenta mal los cuadros")])
    return SM("01", f"Los puntos marcados pertenecen a la recta. ¿Cuál es la pendiente de la recta?\\\\{fig}", m_(T(m)), d, dif)


def af_funcion(r, F):
    m, n = dat_recta(r)
    fig = F(g_recta(m, n).figura())
    dif = "M" if m.denominator == 1 else "A"
    d = tres(m_(afin(m, n)), [(m_(afin(n, m)), "intercambia la pendiente y el coeficiente de posición"),
                               (m_(afin(-m, n)), "se equivoca en el signo de la pendiente"), (m_(afin(m, -n)), "se equivoca en el signo del coeficiente de posición"),
                               (m_(afin(1 / m, n)), "invierte la pendiente")])
    return SM("07", f"¿Cuál es la función representada en el gráfico?\\\\{fig}", m_(afin(m, n)), d, dif)


def af_cero(r, F):
    m, n = dat_recta(r, cruce_x=True)
    x0 = -n / m
    fig = F(g_recta(m, n).figura())
    d = tres(m_(P(x0, 0)), [(m_(P(0, n)), "da el corte con el eje $Y$"), (m_(P(0, x0)), "escribe las coordenadas en orden inverso"),
                            (m_(P(-x0, 0)), "se equivoca en el signo"), (m_(P(n, 0)), "usa el coeficiente de posición como corte con el eje $X$")])
    return SM("02", f"¿En qué punto corta la recta del gráfico al eje $X$?\\\\{fig}", m_(P(x0, 0)), d, "B")


def af_decreciente(r, F):
    m1 = -r.choice([Q(1), Q(2), Q(1, 2)])
    pl = []
    for m, n, e in [(m1, Q(r.randint(-2, 2)), None), (-m1, Q(r.randint(-2, 2)), "confunde una recta que sube (creciente) con una decreciente"),
                    (Q(0), Q(r.choice([-2, 2])), "cree que una función constante es decreciente"),
                    (r.choice([Q(1, 3), Q(3)]), Q(r.choice([-2, 1])), "mira solo si el corte con el eje $Y$ es negativo")]:
        q = mini()
        q.curva(lambda x, m=m, n=n: float(m) * x + float(n))
        pl.append((q, e))
    return paneles_sm(r, F, "03", "¿Cuál de los gráficos representa una función decreciente?", pl, "B")


def af_imagen(r, F):
    m, n = dat_recta(r, enteras=r.random() < 0.6)
    pts = [p for p in red(m, n) if p[0] != 0 and p[0] != p[1] and abs(p[0]) <= 4 and abs(p[1]) <= 4]
    if not pts:
        return None
    x, y = r.choice(pts)
    fig = F(g_recta(m, n).figura())
    otros = [(m_(T(y + m)), "lee la imagen de $x+1$"), (m_(T(x)), "da el valor de $x$ en vez de su imagen"),
             (m_(T(n)), "da el coeficiente de posición"), (m_(T(-y)), "se equivoca en el signo")]
    d = tres(m_(T(y)), otros)
    return SM("04", f"Según el gráfico de la función afín $f$, ¿cuál es el valor de $f({T(x)})$?\\\\{fig}", m_(T(y)), d, "B")


def af_preimagen(r, F):
    m, n = dat_recta(r, enteras=True)
    pts = [p for p in red(m, n) if p[1] != 0 and p[0] != p[1] and p[0] != 0 and abs(p[0]) <= 4 and abs(p[1]) <= 4]
    if not pts:
        return None
    x, y = r.choice(pts)
    fig = F(g_recta(m, n).figura())
    fy = m * y + n
    d = tres(m_(T(x)), [(m_(T(fy)), "calcula $f(" + T(y) + ")$ en vez de la preimagen") if abs(fy) <= 30 else (m_(T(x + 2)), "lee mal el gráfico"),
                        (m_(T(y)), "da el valor de $y$"), (m_(T(-x)), "se equivoca en el signo"), (m_(T(x + 1)), "lee la línea vecina")])
    return SM("04", f"Según el gráfico de la función afín $f$, ¿para qué valor de $x$ se cumple $f(x)={T(y)}$?\\\\{fig}", m_(T(x)), d, "M")


def af_lineal(r, F):
    pl = []
    m = r.choice([Q(2), Q(-1), Q(1, 2), Q(-2)])
    for mm, n, e in [(m, Q(0), None), (m, Q(r.choice([-2, 2])), "no comprueba que la recta pase por el origen"),
                     (Q(0), Q(r.choice([-2, 2])), "confunde la función constante con la lineal"),
                     (-m, Q(r.choice([-1, 1])), "cree que basta con que la recta corte a los dos ejes")]:
        q = mini()
        q.curva(lambda x, mm=mm, n=n: float(mm) * x + float(n))
        pl.append((q, e))
    return paneles_sm(r, F, "05", "¿Cuál de los gráficos representa una función lineal (de proporcionalidad directa)?", pl, "B")


def af_constante(r, F):
    k = Q(r.choice([-4, -3, -2, 2, 3, 4]))
    p = plano()
    p.curva(lambda x: float(k))
    fig = F(p.figura())
    d = tres(m_(f"f(x)={T(k)}"), [(m_(f"x={T(k)}"), "confunde la recta horizontal con una vertical"), (m_(f"f(x)={T(k)}x"), "agrega una $x$: sería una recta inclinada"),
                                  (m_(f"f(x)=x{'+' if k > 0 else '-'}{T(abs(k))}"), "piensa que toda función afín tiene pendiente $1$")])
    return SM("06", f"¿Cuál es la función representada en el gráfico?\\\\{fig}", m_(f"f(x)={T(k)}"), d, "B")


CTX_AFIN = [  # (contexto, eje x, eje y, unidad y, rango de cargo fijo, rango de tasa, paso x, paso y)
    ("El gráfico muestra el costo de un viaje en taxi según los kilómetros recorridos", "Distancia (km)", "Costo (cientos de \\$)", "cientos de pesos", (3, 6), (2, 3), 1, 2),
    ("El gráfico muestra el costo de arrendar una bicicleta según las horas de uso", "Tiempo (h)", "Costo (miles de \\$)", "miles de pesos", (2, 5), (1, 3), 1, 1),
    ("El gráfico muestra el pago mensual de un plan de telefonía según los GB adicionales usados", "GB adicionales", "Pago (miles de \\$)", "miles de pesos", (8, 12), (2, 3), 1, 2),
    ("El gráfico muestra la altura de una planta según las semanas desde que se plantó", "Tiempo (semanas)", "Altura (cm)", "cm", (4, 8), (2, 3), 1, 2),
]


def dat_ctx_afin(r):
    ctx, tx, ty, uni, cr, tr, px, py = r.choice(CTX_AFIN)
    b = py * math.ceil(r.randint(*cr) / py)
    a = r.randint(*tr)
    xmax = 8
    ymax = py * math.ceil((a * xmax + b) / py) + py
    p = A.Plano((0, xmax), (0, ymax), ancho=4.8, alto=4.2, paso=(px, py), marcas=(2, py * 2 if ymax / py > 10 else py), titulos=(tx, ty))
    p.curva(lambda x: a * x + b, dom=(0, xmax), extremos=[(0, True)])
    return ctx, uni, a, b, p, xmax


def af_ctx_fijo(r, F):
    ctx, uni, a, b, p, xmax = dat_ctx_afin(r)
    fig = F(p.figura())
    if "planta" in ctx:
        q = "¿Cuál era la altura de la planta al momento de plantarla?"
    else:
        q = "¿Cuál es el cargo fijo, es decir, el valor cuando la variable del eje horizontal es $0$?"
    d = tres(m_(T(b)), [(m_(T(a)), "confunde el valor inicial con lo que aumenta por cada unidad"), (m_(T(a + b)), "lee el valor para $x=1$"),
                        (m_("0"), "cree que el gráfico parte del origen"), (m_(T(b + 1)), "lee mal la escala")])
    return SM("08", f"{ctx}. {q}\\\\{fig}", m_(T(b)) + f" {uni}", [(x + f" {uni}", e) for x, e in d], "M", "Modelar")


def af_ctx_modelo(r, F):
    ctx, uni, a, b, p, xmax = dat_ctx_afin(r)
    fig = F(p.figura())
    d = tres(m_(afin(a, b, "y")), [(m_(afin(b, a, "y")), "intercambia el valor inicial y la tasa de cambio"), (m_(afin(a + b, 0, "y")), "usa el valor para $x=1$ como pendiente"),
                                    (m_(afin(a, 0, "y")), "olvida el valor inicial"), (m_(afin(Q(1, a), b, "y")), "invierte la pendiente")])
    return SM("08", f"{ctx}. ¿Qué función modela la situación, con $x$ en el eje horizontal e $y$ en el eje vertical?\\\\{fig}",
              m_(afin(a, b, "y")), d, "A", "Modelar")


def de_afin(r, F):
    m, n = dat_recta(r, cruce_x=True)
    fig = F(g_recta(m, n).figura())
    x0 = -n / m
    xs = r.choice([x for x in range(-6, 7) if x not in (0,)])
    v = m * xs + n
    e = (f"Observa la gráfica de la función afín $f$.\\\\{fig}\\\\ a) ¿Cuál es el coeficiente de posición? \\\\ b) Calcula la pendiente usando dos "
         f"puntos de la recta. \\\\ c) Escribe la expresión de $f(x)$. \\\\ d) ¿En qué punto corta al eje $X$? \\\\ e) Calcula $f({T(xs)})$.")
    s = (f"a) $n=\\ro{{{T(n)}}}$. b) $m=\\ro{{{T(m)}}}$. c) $\\ro{{{afin(m, n)}}}$. d) $\\ro{{{P(x0, 0)}}}$. e) $f({T(xs)})={T(m)}\\cdot {T(xs) if xs > 0 else '(' + T(xs) + ')'}"
         f"{'+' if n > 0 else '-'}{T(abs(n))}=\\ro{{{T(v)}}}$.")
    return "07", "M" if m.denominator == 1 else "A", e, s, "Lee los datos en la gráfica y responde cada pregunta."


def de_afin_ctx(r, F):
    ctx, uni, a, b, p, xmax = dat_ctx_afin(r)
    fig = F(p.figura())
    xq = r.choice([10, 12, 15])
    e = (f"{ctx}.\\\\{fig}\\\\ a) ¿Cuál es el valor inicial? \\\\ b) ¿Cuánto aumenta por cada unidad del eje horizontal? \\\\ c) Escribe la función "
         f"que modela la situación. \\\\ d) ¿Cuál será el valor para $x={xq}$?")
    s = (f"a) $\\ro{{{b}}}$ {uni}. b) $\\ro{{{a}}}$ {uni}. c) $\\ro{{{afin(a, b, 'y')}}}$. d) $y={a}\\cdot {xq}+{b}=\\ro{{{a * xq + b}}}$ {uni}.")
    return "08", "M", e, s, "Lee el valor inicial y la variación en la gráfica."


def ab_graficar_afin(r, F):
    m, n = dat_recta(r)
    pts = red(m, n)
    a, b = (0, n), min((p for p in pts if p[0] != 0), key=lambda p: (abs(p[0]), -p[0]))
    fig = F(g_recta(m, n, [a, b]).figura())
    e = f"Grafica la función $f(x)={expr((m, 'x'), (n, ''))}$ en un plano cartesiano usando el coeficiente de posición y la pendiente."
    s = (f"Se marca $(0,{T(n)})$ y, desde ahí, se avanza según la pendiente $m={T(m)}$ hasta ${P(*b)}$. Gráfica:\\\\{fig}")
    return "01", "M" if m.denominator == 1 else "A", e, s, "Marca el corte con el eje $Y$ y usa la pendiente para encontrar otro punto."


# ================================================================== registro por contenido
CONTENIDOS = {}


def contenido(cod, carpeta, sm, des, secciones, existentes=None, semilla=None):
    CONTENIDOS[cod] = {"carpeta": carpeta, "sm": sm, "des": des, "secciones": secciones, "existentes": existentes or [],
                       "semilla": semilla or f"graficos-{cod}"}


contenido("8B-ALG-AFIN", "contenido/algebra/8B/funcion_afin",
          sm=[(af_n, 2), (af_m, 2), (af_funcion, 2), (af_cero, 2), (af_decreciente, 1), (af_imagen, 2), (af_preimagen, 1),
              (af_lineal, 1), (af_constante, 1), (af_ctx_fijo, 2), (af_ctx_modelo, 1)],
          des={de_afin: 4, de_afin_ctx: 3, ab_graficar_afin: 3},
          secciones=[("Leer la gráfica de una función afín", "Lee los datos en la gráfica y responde cada pregunta.", "07", "representacion", ["de_afin"]),
                     ("Problemas con gráficas", "Lee el valor inicial y la variación en la gráfica.", "08", "problema_rutinario", ["de_afin_ctx"]),
                     ("Graficar funciones afines", "Grafica la función usando el coeficiente de posición y la pendiente.", "01", "representacion",
                      ["ab_graficar_afin"])])


# ================================================================== 8B-ALG-FUN · Relaciones y funciones
def dat_poli(r):
    """Función por tramos rectos con vértices en x=-4,-2,0,2,4 (valores enteros); se pregunta solo en los vértices."""
    for _ in range(500):
        xs = [-4, -2, 0, 2, 4]
        ys = [r.randint(-3, 4) for _ in xs]
        if len(set(ys)) >= 4 and all(a != b for a, b in zip(ys, ys[1:])) and all(abs(a - b) <= 5 for a, b in zip(ys, ys[1:])):
            return xs, ys
    raise RuntimeError


def f_poli(xs, ys):
    def f(x):
        if x < xs[0] - 1e-9 or x > xs[-1] + 1e-9:
            return None
        for (a, ya), (b, yb) in zip(zip(xs, ys), zip(xs[1:], ys[1:])):
            if a - 1e-9 <= x <= b + 1e-9:
                return ya + (yb - ya) * (x - a) / (b - a)
    return f


def g_poli(xs, ys, ancho=4.6):
    p = A.Plano((-5, 5), (-4, 5), ancho=ancho)
    p.curva(f_poli(xs, ys), dom=(xs[0], xs[-1]), extremos=[(xs[0], True), (xs[-1], True)])
    return p


def fu_no_funcion(r, F):
    nof = r.choice([
        (lambda q: (q.curva(lambda x: math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None),
                    q.curva(lambda x: -math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None))),
        (lambda q: (q.curva(lambda x: math.sqrt(x + 3) if x >= -3 else None), q.curva(lambda x: -math.sqrt(x + 3) if x >= -3 else None))),
        (lambda q: q.segmento((2, -4), (2, 4), "azul, line width=1.1pt")),
    ])
    pl = []
    q = mini()
    nof(q)
    pl.append((q, None))
    for f, e in r.sample([(lambda x: x - 1, "no aplica la prueba de la recta vertical"), (lambda x: 0.5 * x * x - 2, "confunde una curva con una relación que no es función"),
                          (lambda x: abs(x) - 1, "cree que un gráfico con «punta» no es función"), (lambda x: 0.15 * x ** 3, "cree que una curva que sube y baja no es función"),
                          (lambda x: 2, "cree que una recta horizontal no es función")], 3):
        q = mini()
        q.curva(f)
        pl.append((q, e))
    return paneles_sm(r, F, "04", "¿Cuál de los gráficos NO representa una función de $x$?", pl, "B", "Argumentar")


def fu_si_funcion(r, F):
    pl = []
    q = mini()
    q.curva(r.choice([lambda x: abs(x) - 2, lambda x: 0.5 * x * x - 2, lambda x: 0.15 * x ** 3]))
    pl.append((q, None))
    q = mini(); q.curva(lambda x: math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None); q.curva(lambda x: -math.sqrt(max(0, 6.25 - x * x)) if abs(x) <= 2.5 else None)
    pl.append((q, "no aplica la prueba de la recta vertical: hay valores de $x$ con dos imágenes"))
    q = mini(); q.segmento((-1, -4), (-1, 4), "azul, line width=1.1pt")
    pl.append((q, "una recta vertical asigna infinitas imágenes a un solo $x$"))
    q = mini(); q.curva(lambda x: math.sqrt(x + 3) if x >= -3 else None); q.curva(lambda x: -math.sqrt(x + 3) if x >= -3 else None)
    pl.append((q, "no aplica la prueba de la recta vertical"))
    return paneles_sm(r, F, "04", "¿Cuál de los gráficos representa una función de $x$?", pl, "M", "Argumentar")


def dat_rel(r, n=5):
    for _ in range(300):
        xs = r.sample(range(-3, 5), n)
        ys = [r.randint(-3, 4) for _ in xs]
        if len(set(ys)) >= 3 and set(xs) != set(ys) and len(set(ys)) < n:
            return list(zip(xs, ys))
    raise RuntimeError


def g_rel(pares):
    p = A.Plano((-4, 5), (-4, 5), ancho=4.4)
    for x, y in pares:
        p.punto(x, y, color="azul")
    return p


def fu_dominio(r, F):
    pares = dat_rel(r)
    dom = sorted({x for x, _ in pares})
    rec = sorted({y for _, y in pares})
    fig = F(g_rel(pares).figura())
    d = tres(m_(conj(dom)), [(m_(conj(rec)), "da el recorrido (las segundas coordenadas)"), (m_(conj(sorted(set(dom) | set(rec)))), "junta las dos coordenadas"),
                             (m_(conj(dom[:-1])), "omite un punto"), (m_(conj(sorted(set(range(dom[0], dom[-1] + 1))))), "incluye valores sin punto")])
    return SM("01", f"El gráfico muestra todos los pares ordenados de una relación. ¿Cuál es su dominio?\\\\{fig}", m_(conj(dom)), d, "B")


def fu_recorrido(r, F):
    pares = dat_rel(r)
    dom = sorted({x for x, _ in pares})
    rec = sorted({y for _, y in pares})
    fig = F(g_rel(pares).figura())
    d = tres(m_(conj(rec)), [(m_(conj(dom)), "da el dominio (las primeras coordenadas)"), (m_(conj(sorted(set(dom) | set(rec)))), "junta las dos coordenadas"),
                             (m_(conj(sorted(set(range(rec[0], rec[-1] + 1))))), "incluye todos los valores entre el menor y el mayor"),
                             (m_(conj(rec[1:])), "omite un valor")])
    return SM("01", f"El gráfico muestra todos los pares ordenados de una relación. ¿Cuál es su recorrido?\\\\{fig}", m_(conj(rec)), d, "M")


def fu_producto(r, F):
    for _ in range(100):
        a = sorted(r.sample(range(1, 5), r.choice([2, 3])))
        b = sorted(r.sample(range(1, 5), r.choice([2, 3])))
        if a != b:
            break
    p = A.Plano((0, 5), (0, 5), ancho=3.8)
    for x in a:
        for y in b:
            p.punto(x, y, color="azul")
    fig = F(p.figura())
    c = f"$A={conj(a)}$ y $B={conj(b)}$"
    d = tres(c, [(f"$A={conj(b)}$ y $B={conj(a)}$", "intercambia los conjuntos: lee $B\\times A$"),
                 (f"$A={conj(a)}$ y $B={conj(sorted(set(b) | {5 - b[0]}))}$", "agrega un elemento sin punto"),
                 (f"$A={conj(a[:-1])}$ y $B={conj(b)}$", "omite una columna de puntos"),
                 (f"$A={conj(sorted(set(a) | set(b)))}$ y $B={conj(sorted(set(a) | set(b)))}$", "junta las coordenadas en los dos conjuntos")])
    return SM("02", f"El gráfico muestra todos los pares ordenados del producto cartesiano $A\\times B$. ¿Cuáles son los conjuntos $A$ y $B$?\\\\{fig}", c, d, "M")


def fu_imagen(r, F):
    xs, ys = dat_poli(r)
    i = r.randrange(5)
    fig = F(g_poli(xs, ys).figura())
    x, y = xs[i], ys[i]
    pre = [xx for xx, yy in zip(xs, ys) if yy == x]
    d = tres(m_(T(y)), [(m_(T(x)), "da el valor de $x$"), (m_(T(ys[(i + 1) % 5])), "lee el punto vecino"), (m_(T(-y)), "se equivoca en el signo"),
                        (m_(T(y + 1)), "lee la línea de la cuadrícula equivocada")])
    return SM("03", f"El gráfico muestra la función $f$. ¿Cuál es la imagen de ${T(x)}$, es decir, $f({T(x)})$?\\\\{fig}", m_(T(y)), d, "B")


def fu_preimagen(r, F):
    for _ in range(200):
        xs, ys = dat_poli(r)
        f = f_poli(xs, ys)
        i = r.randrange(5)
        y = ys[i]
        # la preimagen debe ser única en todo el gráfico
        cruces = sum(1 for k in range(800) if (v := f(-4 + 8 * k / 799)) is not None and abs(v - y) < 0.006)
        if cruces <= 2 and ys.count(y) == 1 and xs[i] != y and all((a - y) * (b - y) > 0 for j, (a, b) in enumerate(zip(ys, ys[1:])) if j not in (i - 1, i)):
            break
    else:
        return None
    x = xs[i]
    fig = F(g_poli(xs, ys).figura())
    fy = f(y) if -4 <= y <= 4 else None
    d = tres(m_(T(x)), [(m_(T(int(fy))), "calcula $f(" + T(y) + ")$ en vez de la preimagen") if fy is not None and fy == int(fy) else (m_(T(x + 1)), "lee mal el gráfico"),
                        (m_(T(y)), "da la imagen en vez de la preimagen"), (m_(T(-x)), "se equivoca en el signo"), (m_(T(x + 2)), "lee el punto vecino")])
    return SM("03", f"El gráfico muestra la función $f$. ¿Cuál es la preimagen de ${T(y)}$, es decir, el valor de $x$ tal que $f(x)={T(y)}$?\\\\{fig}",
              m_(T(x)), d, "M")


def fu_suma(r, F):
    xs, ys = dat_poli(r)
    i, j = r.sample(range(5), 2)
    fig = F(g_poli(xs, ys).figura())
    v = ys[i] + ys[j]
    d = tres(m_(T(v)), [(m_(T(xs[i] + xs[j])), "suma los valores de $x$"), (m_(T(ys[i] - ys[j])), "resta en vez de sumar"),
                        (m_(T(ys[i] + xs[j])), "usa el valor de $x$ en vez de la imagen"), (m_(T(v + 1)), "lee mal un punto")])
    return SM("05", f"Según el gráfico de $f$, ¿cuál es el valor de $f({T(xs[i])})+f({T(xs[j])})$?\\\\{fig}", m_(T(v)), d, "M", "Resolver problemas")


def fu_compuesta(r, F):
    for _ in range(300):
        xs, ys = dat_poli(r)
        i = r.randrange(5)
        if ys[i] in xs and ys[i] != xs[i]:
            break
    else:
        return None
    a = xs[i]
    b = ys[i]
    c = ys[xs.index(b)]
    fig = F(g_poli(xs, ys).figura())
    d = tres(m_(T(c)), [(m_(T(b)), "calcula solo $f(" + T(a) + ")$"), (m_(T(b * b)), "eleva al cuadrado en vez de evaluar dos veces"),
                        (m_(T(a)), "cree que $f(f(x))=x$"), (m_(T(c + 1)), "lee mal un punto")])
    return SM("05", f"Según el gráfico de $f$, ¿cuál es el valor de $f\\big(f({T(a)})\\big)$?\\\\{fig}", m_(T(c)), d, "A", "Resolver problemas")


def fu_par(r, F):
    m, n = dat_recta(r, enteras=True)
    pts = [p for p in red(m, n, 4)]
    x, y = r.choice([p for p in pts if p[0] != p[1] and p[0] != -p[1]] or pts)
    fig = F(g_recta(m, n).figura())
    d = tres(m_(P(x, y)), [(m_(P(y, x)), "invierte el orden de las coordenadas"), (m_(P(x, y + 1)), "lee mal el valor de $y$"),
                           (m_(P(-x, y)), "se equivoca en el signo de $x$"), (m_(P(x, -y)), "se equivoca en el signo de $y$")])
    return SM("06", f"¿Cuál de los siguientes pares ordenados pertenece al gráfico de la función $f$?\\\\{fig}", m_(P(x, y)), d, "B")


def fu_tabla_grafico(r, F):
    m = r.choice([1, 2, -1, -2])
    n = r.choice([-1, 0, 1, 2])
    xs = [-1, 0, 1, 2]
    ys = [m * x + n for x in xs]
    if max(abs(y) for y in ys) > 4:
        return None
    tb = tabla(["$x$", *[T(x) for x in xs]], [["$f(x)$", *[T(y) for y in ys]]])
    def pq(pp):
        q = mini()
        for x, y in pp:
            q.punto(x, y, color="azul")
        return q
    pl = [(pq(list(zip(xs, ys))), None), (pq(list(zip(ys, xs))), "intercambia $x$ e $y$ al ubicar los puntos"),
          (pq([(x, -y) for x, y in zip(xs, ys)]), "cambia el signo de las imágenes"), (pq([(x, y + 1) for x, y in zip(xs, ys)]), "sube un cuadro cada punto")]
    if len({tuple(sorted((round(a.X(x), 3), round(a.Y(y), 3)) for x, y, *_ in a.puntos)) for a, _ in pl}) < 4:
        return None
    return paneles_sm(r, F, "06", f"La tabla muestra algunos valores de una función $f$.\\\\{tb}\\\\¿Cuál de los gráficos representa esos pares ordenados?", pl, "M")


def de_poli(r, F):
    xs, ys = dat_poli(r)
    f = f_poli(xs, ys)
    fig = F(g_poli(xs, ys).figura())
    k = r.choice([y for y in ys])
    sols = []
    for a, b, ya, yb in zip(xs, xs[1:], ys, ys[1:]):
        if (ya - k) * (yb - k) <= 0 and ya != yb:
            x = a + (k - ya) * (b - a) / (yb - ya)
            if all(abs(x - s) > 1e-9 for s in sols):
                sols.append(x)
    if any(abs(x * 2 - round(x * 2)) > 1e-9 for x in sols):
        return None
    sols.sort()
    lo, hi = min(ys), max(ys)
    e = (f"El gráfico muestra la función $f$, definida en $[-4,4]$.\\\\{fig}\\\\ a) Calcula $f(-4)$, $f(0)$ y $f(4)$. \\\\ b) ¿Para qué valores de $x$ se "
         f"cumple $f(x)={T(k)}$? \\\\ c) ¿Cuál es el dominio y cuál es el recorrido de $f$?")
    s = (f"a) $f(-4)=\\ro{{{T(ys[0])}}}$, $f(0)=\\ro{{{T(ys[2])}}}$, $f(4)=\\ro{{{T(ys[4])}}}$. b) $x=\\ro{{{',\\ '.join(T(Q(x).limit_denominator(4)) for x in sols)}}}$. "
         f"c) Dominio $\\ro{{[-4,4]}}$; recorrido $\\ro{{[{T(lo)},{T(hi)}]}}$.")
    return "03", "M" if len(sols) == 1 else "A", e, s, "Lee en el gráfico las imágenes y las preimágenes."


def ab_tabla_graficar(r, F):
    m = r.choice([1, 2, -1, -2, 3, -3])
    n = r.choice([-2, -1, 1, 2, 3])
    xs = [-2, -1, 0, 1, 2]
    ys = [m * x + n for x in xs]
    if max(abs(y) for y in ys) > 5:
        return None
    p = A.Plano((-5, 5), (-5, 5), ancho=4.0)
    for x, y in zip(xs, ys):
        p.punto(x, y, color="azul")
    fig = F(p.figura())
    e = (f"Completa una tabla de valores de $f(x)={expr((m, 'x'), (n, ''))}$ para $x=-2,-1,0,1,2$ y ubica los pares ordenados en un plano cartesiano.")
    s = "Pares: \\ro{" + ", ".join(f"${P(x, y)}$" for x, y in zip(xs, ys)) + f"}}. Gráfico:\\\\{fig}"
    return "06", "B", e, s, "Calcula cada imagen y ubica los pares en el plano."


contenido("8B-ALG-FUN", "contenido/algebra/8B/relaciones_funciones",
          sm=[(fu_no_funcion, 2), (fu_si_funcion, 1), (fu_dominio, 1), (fu_recorrido, 2), (fu_producto, 2), (fu_imagen, 2), (fu_preimagen, 1),
              (fu_suma, 2), (fu_compuesta, 1), (fu_par, 1), (fu_tabla_grafico, 2)],
          des={de_poli: 4, ab_tabla_graficar: 3},
          secciones=[("Leer el gráfico de una función", "Lee en el gráfico las imágenes y las preimágenes.", "03", "representacion", ["de_poli"]),
                     ("De la tabla al gráfico", "Calcula cada imagen y ubica los pares en el plano.", "06", "representacion", ["ab_tabla_graficar"])])


# ================================================================== 1M-ALG-RECTA · Ecuación de la recta
def puntos_letras(r, n=4, lim=5):
    """n puntos enteros distintos, en cuadrantes variados y fuera de los ejes."""
    for _ in range(300):
        pts = [(r.choice([v for v in range(-lim, lim + 1) if v]), r.choice([v for v in range(-lim, lim + 1) if v])) for _ in range(n)]
        if len(set(pts)) == n and len({(x > 0, y > 0) for x, y in pts}) >= min(n, 3) and all(x != y for x, y in pts):
            return pts
    raise RuntimeError


def re_coord(r, F):
    pts = puntos_letras(r)
    p = A.Plano((-6, 6), (-6, 6), ancho=4.8)
    for (x, y), L in zip(pts, "ABCD"):
        p.punto(x, y, f"${L}$")
    i = r.randrange(4)
    x, y = pts[i]
    fig = F(p.figura())
    d = tres(m_(P(x, y)), [(m_(P(y, x)), "escribe primero la coordenada $y$"), (m_(P(-x, y)), "se equivoca en el signo de $x$"),
                           (m_(P(x, -y)), "se equivoca en el signo de $y$"), (m_(P(*pts[(i + 1) % 4])), "lee otro punto")])
    return SM("01", f"¿Cuáles son las coordenadas del punto ${'ABCD'[i]}$?\\\\{fig}", m_(P(x, y)), d, "B")


def re_cuadrante(r, F):
    pts = puntos_letras(r)
    cuad = {(True, True): "primer", (False, True): "segundo", (False, False): "tercer", (True, False): "cuarto"}
    cs = [cuad[(x > 0, y > 0)] for x, y in pts]
    unicos = [c for c in cs if cs.count(c) == 1]
    if not unicos:
        return None
    c = r.choice(unicos)
    i = cs.index(c)
    p = A.Plano((-6, 6), (-6, 6), ancho=4.8)
    for (x, y), L in zip(pts, "ABCD"):
        p.punto(x, y, f"${L}$")
    fig = F(p.figura())
    d = [(f"${L}$", "confunde el orden de los cuadrantes") for k, L in enumerate("ABCD") if k != i]
    return SM("01", f"¿Qué punto está en el {c} cuadrante?\\\\{fig}", f"${'ABCD'[i]}$", d, "B")


def re_distancia(r, F):
    for _ in range(300):
        dx, dy = r.choice([(3, 4), (4, 3), (6, 8), (8, 6), (5, 12), (1, 1), (2, 2), (1, 2), (2, 1), (1, 3)])
        x1, y1 = r.randint(-5, 5), r.randint(-5, 5)
        x2, y2 = x1 + r.choice([-1, 1]) * dx, y1 + r.choice([-1, 1]) * dy
        if all(abs(v) <= 6 for v in (x1, y1, x2, y2)):
            break
    else:
        return None
    d2 = dx * dx + dy * dy
    rq = math.isqrt(d2)
    val = str(rq) if rq * rq == d2 else (f"{int(math.isqrt(d2 // 4) )}\\sqrt{{{d2 // 4}}}" if False else f"\\sqrt{{{d2}}}")
    if rq * rq != d2:
        k = max(k for k in range(1, 10) if d2 % (k * k) == 0)
        val = (f"{k}" if k > 1 else "") + f"\\sqrt{{{d2 // (k * k)}}}"
    p = A.Plano((-6, 6), (-6, 6), ancho=4.8)
    p.punto(x1, y1, "$A$")
    p.punto(x2, y2, "$B$")
    fig = F(p.figura())
    d = tres(m_(val), [(m_(str(dx + dy)), "suma las diferencias de coordenadas (camina por la cuadrícula)"),
                       (m_(f"\\sqrt{{{dx + dy}}}"), "no eleva al cuadrado las diferencias"), (m_(str(d2)), "olvida la raíz cuadrada"),
                       (m_(f"\\sqrt{{{abs(dx * dx - dy * dy)}}}"), "resta los cuadrados")])
    return SM("02", f"¿Cuál es la distancia entre los puntos $A$ y $B$ del gráfico?\\\\{fig}", m_(val), d, "M", "Resolver problemas")


def re_pendiente(r, F):
    m, n = dat_recta(r)
    pts = red(m, n)
    a, b = pts[0], pts[-1]
    fig = F(g_recta(m, n, [a, b], ancho=4.6).figura())
    d = tres(m_(T(m)), [(m_(T(1 / m)), "divide el cambio en $x$ por el cambio en $y$"), (m_(T(-m)), "se equivoca en el signo"),
                        (m_(T(n)), "da el coeficiente de posición"), (m_(T(-1 / m)), "da la pendiente de una perpendicular")])
    return SM("03", f"¿Cuál es la pendiente de la recta del gráfico?\\\\{fig}", m_(T(m)), d, "B" if m.denominator == 1 else "M")


def re_explicita(r, F):
    m, n = dat_recta(r)
    fig = F(g_recta(m, n).figura())
    d = tres(m_(afin(m, n, "y")), [(m_(afin(n, m, "y")), "intercambia $m$ y $n$"), (m_(afin(-m, n, "y")), "se equivoca en el signo de la pendiente"),
                                    (m_(afin(m, -n, "y")), "se equivoca en el signo de $n$"), (m_(afin(1 / m, n, "y")), "invierte la pendiente")])
    return SM("04", f"¿Cuál es la ecuación, en forma explícita, de la recta del gráfico?\\\\{fig}", m_(afin(m, n, "y")), d, "M")


def pp(m, x1, y1):
    def lado(v, c):
        return v if c == 0 else (f"({v}-{T(c)})" if c > 0 else f"({v}+{T(-c)})")
    return f"{lado('y', y1)}={'' if m == 1 else '-' if m == -1 else T(m)}{lado('x', x1)}".replace("=(", "=(") if True else ""


def re_punto_pendiente(r, F):
    m, n = dat_recta(r, enteras=True)
    pts = [p for p in red(m, n, 4) if p[0] != 0 and p[1] != 0]
    if not pts:
        return None
    x1, y1 = r.choice(pts)
    fig = F(g_recta(m, n, [(x1, y1, "$P$")]).figura())
    c = m_(pp(m, x1, y1))
    d = tres(c, [(m_(pp(m, -x1, -y1)), "usa los signos de las coordenadas sin cambiarlos"), (m_(pp(-m, x1, y1)), "se equivoca en el signo de la pendiente"),
                 (m_(pp(m, y1, x1)), "intercambia las coordenadas de $P$"), (m_(pp(Q(1, m) if m not in (1, -1) else m + 1, x1, y1)), "lee mal la pendiente")])
    return SM("05", f"¿Cuál es la ecuación punto-pendiente de la recta del gráfico, usando el punto $P$ marcado?\\\\{fig}", c, d, "M")


def re_dos_puntos(r, F):
    m, n = dat_recta(r)
    pts = red(m, n, 4)
    if len(pts) < 2:
        return None
    a, b = r.sample(pts, 2)
    a, b = sorted([a, b])
    fig = F(g_recta(m, n, [(a[0], a[1], "$A$"), (b[0], b[1], "$B$")]).figura())
    d = tres(m_(afin(m, n, "y")), [(m_(afin(1 / m, n, "y")), "calcula la pendiente como $\\dfrac{\\Delta x}{\\Delta y}$"),
                                    (m_(afin(m, a[1], "y")), "usa la ordenada de $A$ como coeficiente de posición"),
                                    (m_(afin(-m, n, "y")), "se equivoca en el signo de la pendiente"), (m_(afin(m, -n, "y")), "se equivoca al despejar $n$")])
    return SM("06", f"¿Cuál es la ecuación de la recta que pasa por los puntos $A$ y $B$ del gráfico?\\\\{fig}", m_(afin(m, n, "y")), d,
              "M" if m.denominator == 1 else "A")


def general(m, n):
    """y=mx+n -> ax+by+c=0 con a>0 (o b>0 si a=0) y enteros primos entre sí."""
    den = m.denominator * n.denominator // math.gcd(m.denominator, n.denominator)
    a, b, c = -m * den, Q(den), -n * den
    if a < 0 or (a == 0 and b < 0):
        a, b, c = -a, -b, -c
    g = math.gcd(math.gcd(int(a), int(b)), int(c)) or 1
    a, b, c = a / g, b / g, c / g
    return f"{expr((a, 'x'), (b, 'y'), (c, ''))}=0", (a, b, c)


def re_general(r, F):
    m, n = dat_recta(r)
    fig = F(g_recta(m, n).figura())
    c, (a, b, cc) = general(m, n)
    d = tres(m_(c), [(m_(f"{expr((a, 'x'), (-b, 'y'), (cc, ''))}=0"), "se equivoca en el signo de $y$ al pasar al otro lado"),
                     (m_(general(-m, n)[0]), "se equivoca en el signo de la pendiente"), (m_(general(m, -n)[0]), "se equivoca en el signo del coeficiente de posición"),
                     (m_(general(1 / m, n)[0]), "invierte la pendiente")])
    return SM("07", f"¿Cuál es la ecuación general de la recta del gráfico?\\\\{fig}", m_(c), d, "A")


def re_hv(r, F):
    k = r.choice([-4, -3, -2, 2, 3, 4])
    vertical = r.random() < 0.5
    p = plano()
    if vertical:
        p.segmento((k, -5), (k, 5), "azul, line width=1.1pt")
        c = f"x={k}"
        d = [(m_(f"y={k}"), "confunde la recta vertical con la horizontal"), (m_(f"y={k}x"), "cree que la recta pasa por el origen"),
             (m_(f"x+y={k}"), "agrega la variable $y$")]
    else:
        p.curva(lambda x: k)
        c = f"y={k}"
        d = [(m_(f"x={k}"), "confunde la recta horizontal con la vertical"), (m_(f"y={k}x"), "cree que la recta pasa por el origen"),
             (m_(f"y=x+{k}" if k > 0 else f"y=x{k}"), "le da pendiente $1$")]
    fig = F(p.figura())
    return SM("08", f"¿Cuál es la ecuación de la recta del gráfico?\\\\{fig}", m_(c), d, "B")


def re_cual_grafico(r, F):
    m, n = dat_recta(r, enteras=True)
    c, (a, b, cc) = general(m, n)
    forma = r.choice(["general", "explicita"])
    ecu = c if forma == "general" else afin(m, n, "y")
    pl = []
    for mm, nn, e in [(m, n, None), (-m, n, "se equivoca en el signo de la pendiente"), (m, -n, "se equivoca en el signo del coeficiente de posición"),
                      (n if n not in (m, 0) else m + 1, m, "intercambia pendiente y coeficiente de posición")]:
        q = mini((-4, 4), (-4, 4))
        q.curva(lambda x, mm=mm, nn=nn: float(mm) * x + float(nn))
        pl.append((q, e))
    return paneles_sm(r, F, "09", f"¿Cuál de los gráficos corresponde a la recta ${ecu}$?", pl, "M")


def de_recta(r, F):
    m, n = dat_recta(r, cruce_x=True)
    pts = red(m, n, 4)
    a, b = pts[0], pts[-1]
    fig = F(g_recta(m, n, [(a[0], a[1], "$A$"), (b[0], b[1], "$B$")]).figura())
    c, _ = general(m, n)
    dd = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    rq = math.isqrt(int(dd))
    dist = str(rq) if rq * rq == dd else f"\\sqrt{{{dd}}}"
    e = (f"Observa la recta que pasa por $A$ y $B$.\\\\{fig}\\\\ a) Escribe las coordenadas de $A$ y $B$. \\\\ b) Calcula la pendiente. \\\\ "
         f"c) Escribe la ecuación en forma explícita y en forma general. \\\\ d) Calcula la distancia entre $A$ y $B$.")
    s = (f"a) $A={P(*a)}$, $B={P(*b)}$. b) $m=\\dfrac{{{T(b[1])}-({T(a[1])})}}{{{T(b[0])}-({T(a[0])})}}=\\ro{{{T(m)}}}$. c) $\\ro{{{afin(m, n, 'y')}}}$; "
         f"$\\ro{{{c}}}$. d) $d=\\sqrt{{({T(b[0] - a[0])})^2+({T(b[1] - a[1])})^2}}=\\ro{{{dist}}}$.")
    return "06", "M" if m.denominator == 1 else "A", e, s, "Lee las coordenadas de los puntos marcados y responde."


def de_dos_rectas(r, F):
    m1, n1 = dat_recta(r, enteras=True)
    m2 = r.choice([-1 / m1, m1, Q(r.choice([-2, -1, 1, 2]))])
    for n2 in r.sample(range(-4, 5), 9):
        n2 = Q(n2)
        if n2 != n1 and len(red(m2, n2)) >= 3:
            break
    else:
        return None
    p = A.Plano((-5, 5), (-5, 5), ancho=4.6)
    p.curva(lambda x: float(m1) * x + float(n1), nombre="$L_1$")
    p.curva(lambda x: float(m2) * x + float(n2), color="rojo", nombre="$L_2$")
    fig = F(p.figura())
    if m1 == m2:
        rel = "paralelas (igual pendiente)"
    elif m1 * m2 == -1:
        rel = "perpendiculares (el producto de las pendientes es $-1$)"
    else:
        rel = "secantes, no perpendiculares"
    e = (f"El gráfico muestra las rectas $L_1$ y $L_2$.\\\\{fig}\\\\ a) Escribe la ecuación explícita de cada recta. \\\\ b) ¿Son paralelas, perpendiculares "
         f"o ninguna de las dos? Justifica con las pendientes.")
    s = f"a) $L_1$: $\\ro{{{afin(m1, n1, 'y')}}}$; $L_2$: $\\ro{{{afin(m2, n2, 'y')}}}$. b) Son \\ro{{{rel}}}."
    return "09", "A", e, s, "Lee dos puntos de cada recta para calcular su pendiente."


def ex_recta(e):
    """Recta del enunciado (y=mx+n o ax+by=c) con sus cortes o dos puntos marcados."""
    t = e["enunciado"]
    mm = re.search(r"\$y=([^$]*)\$", t)
    if mm:
        m, n = lin_de_tex(mm.group(1))
    else:
        mm = re.search(r"\$([^$]*?)=([^$]*?)\$", t)
        a, b, c = gen_de_tex(mm.group(1), mm.group(2))
        m, n = -a / b, c / b
    pts = []
    if n.denominator == 1 and abs(n) <= 6:
        pts.append((Q(0), n))
    if m != 0 and (-n / m).denominator <= 2 and abs(-n / m) <= 6 and n != 0:
        pts.append((-n / m, Q(0)))
    for x in range(-5, 6):
        if len(pts) >= 2:
            break
        y = m * x + n
        if y.denominator == 1 and abs(y) <= 6 and (Q(x), y) not in pts:
            pts.append((Q(x), y))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    lim = max(5, int(max(abs(v) for v in xs + ys)) + 1)
    p = A.Plano((-lim, lim), (-lim, lim), ancho=4.4, marcas=(1, 1) if lim <= 6 else (2, 2))
    p.curva(lambda x: float(m) * x + float(n))
    for x, y in pts:
        p.punto(float(x), float(y))
    return p


def lin_de_tex(s):
    """'2x+1', '-\\dfrac{1}{3}x+2', 'x', '-3' -> (m, n)."""
    s = s.replace(" ", "")
    s = re.sub(r"\\dfrac\{(\d+)\}\{(\d+)\}", r"(\1/\2)", s)
    mm = re.match(r"^([+-]?[\d/()]*)x(.*)$", s)
    if mm:
        c = mm.group(1)
        m = Q(-1) if c == "-" else Q(1) if c in ("", "+") else Q(c.replace("(", "").replace(")", ""))
        n = Q(mm.group(2).replace("(", "").replace(")", "")) if mm.group(2) else Q(0)
        return m, n
    return Q(0), Q(s.replace("(", "").replace(")", ""))


def gen_de_tex(izq, der):
    """'2x-2y', '4' -> (a, b, c) con ax+by=c."""
    izq = izq.replace(" ", "")
    a = b = Q(0)
    for sg, c, v in re.findall(r"([+-]?)(\d*)([xy])", izq):
        val = Q(int(c) if c else 1) * (-1 if sg == "-" else 1)
        if v == "x":
            a = val
        else:
            b = val
    return a, b, Q(der)


contenido("1M-ALG-RECTA", "contenido/algebra/1M/ecuacion_recta",
          sm=[(re_coord, 2), (re_cuadrante, 1), (re_distancia, 2), (re_pendiente, 2), (re_explicita, 2), (re_punto_pendiente, 1),
              (re_dos_puntos, 2), (re_general, 2), (re_hv, 2), (re_cual_grafico, 2)],
          des={de_recta: 4, de_dos_rectas: 3},
          secciones=[("Ecuación de la recta a partir de su gráfica", "Lee las coordenadas de los puntos marcados y responde.", "06", "representacion", ["de_recta"]),
                     ("Dos rectas en el plano", "Lee dos puntos de cada recta para calcular su pendiente.", "09", "representacion", ["de_dos_rectas"])],
          existentes=[(f"1M-ALG-RECTA-E{k}", ex_recta) for k in list(range(111, 121)) + [206, 207, 208, 209]])


# ================================================================== utilidades para funciones no lineales
def g_fun(f, xr, yr, ancho=4.6, alto=None, puntos=(), asint=(), color="azul", nombre=None, dom=None, extremos=(), paso=None, marcas=None):
    sx, sy = xr[1] - xr[0], yr[1] - yr[0]
    px = paso[0] if paso else paso_para(sx, 12)
    py = paso[1] if paso else paso_para(sy, 12)
    mx = marcas[0] if marcas else px * (2 if sx / px > 8 else 1)
    my = marcas[1] if marcas else py * (2 if sy / py > 8 else 1)
    ux = ancho / sx
    uy = ux if px == py and 3.2 <= sy * ux <= 5.6 else (alto or min(5.2, max(3.4, sy * ux))) / sy
    p = A.Plano(xr, yr, ux=ux, uy=uy, paso=(px, py), marcas=(mx, my))
    if f is not None:
        p.curva(f, color=color, nombre=nombre, dom=dom, extremos=extremos)
    for x, y, *rot in puntos:
        p.punto(x, y, rot[0] if rot else None)
    for x, y in asint:
        p.asintota(x, y)
    return p


def rango(vals, margen=1, minimo=6):
    a, b = math.floor(min(list(vals) + [0])) - margen, math.ceil(max(list(vals) + [0])) + margen
    while b - a < minimo:
        a, b = a - 1, b + 1
    return a, b


# ================================================================== 2M-ALG-FCUAD · Función cuadrática
def dat_par(r, raices=True, a_vals=(1, -1)):
    for _ in range(500):
        a = Q(r.choice(a_vals))
        if raices:
            p, q = sorted(r.sample(range(-4, 6), 2))
            if (p + q) % 2:
                continue
            h = Q(p + q, 2)
            k = -a * (h - p) ** 2
        else:
            h, k = Q(r.randint(-3, 3)), Q(r.choice([v for v in range(-4, 5) if v]))
        c = a * h * h + k
        if abs(k) <= 5 and abs(c) <= 8 and (h != 0 or not raices or True):
            return a, h, k
    raise RuntimeError


def coefs(a, h, k):
    return a, -2 * a * h, a * h * h + k


def ceros(a, h, k):
    d = -k / a
    if d < 0:
        return []
    s = math.isqrt(int(d)) if d.denominator == 1 else None
    if s is None or s * s != d:
        return None
    return sorted({h - s, h + s})


def g_par(a, h, k, ancho=4.6, puntos=(), extra_y=()):
    f = lambda x: float(a) * (x - float(h)) ** 2 + float(k)
    c = a * h * h + k
    xr = rango([h - 3, h + 3], 1)
    ys = [k, c, *extra_y] + [min(max(f(x), -9), 9) for x in (h - 2.5, h + 2.5)]
    yr = rango(ys, 1)
    return g_fun(f, xr, yr, ancho=ancho, puntos=puntos)


def cu_signos(r, F):
    a, h, k = dat_par(r, raices=False)
    _, b, c = coefs(a, h, k)
    if c == 0:
        return None
    fig = F(g_par(a, h, k).figura())
    def txt(sa, sc):
        return f"$a{'>' if sa else '<'}0$ y $c{'>' if sc else '<'}0$"
    sa, sc = a > 0, c > 0
    d = [(txt(not sa, sc), "confunde la concavidad: ramas hacia arriba significa $a>0$"),
         (txt(sa, not sc), "mira el vértice en vez del corte con el eje $Y$ para el signo de $c$"),
         (txt(not sa, not sc), "invierte los dos criterios")]
    return SM("01", f"La gráfica corresponde a $f(x)=ax^2+bx+c$. ¿Qué se puede afirmar de $a$ y $c$?\\\\{fig}", txt(sa, sc), d, "M")


def cu_cortey(r, F):
    a, h, k = dat_par(r)
    _, b, c = coefs(a, h, k)
    zs = ceros(a, h, k)
    fig = F(g_par(a, h, k).figura())
    d = tres(m_(P(0, c)), [(m_(P(c, 0)), "invierte las coordenadas"), (m_(P(h, k)), "da el vértice"), (m_(P(zs[0], 0)), "da un corte con el eje $X$"),
                           (m_(P(0, -c)), "se equivoca en el signo")])
    return SM("02", f"¿En qué punto corta la parábola al eje $Y$?\\\\{fig}", m_(P(0, c)), d, "B")


def cu_ceros(r, F):
    a, h, k = dat_par(r)
    zs = ceros(a, h, k)
    _, b, c = coefs(a, h, k)
    if len(zs) < 2 or c == 0:
        return None
    fig = F(g_par(a, h, k).figura())
    def t(u, v):
        return f"$x={T(u)}$ y $x={T(v)}$"
    d = [(t(-zs[1], -zs[0]), "se equivoca en el signo de las soluciones"), (f"$x={T(c)}$", "da el corte con el eje $Y$"),
         (f"$x={T(h)}$", "da la abscisa del vértice")]
    return SM("03", f"¿Cuáles son las soluciones de $f(x)=0$ según la gráfica de $f$?\\\\{fig}", t(*zs), d, "B")


def cu_discr(r, F):
    caso = r.choice(["dos", "una", "ninguna"])
    if caso == "dos":
        a, h, k = dat_par(r)
    else:
        a = Q(r.choice([1, -1]))
        h = Q(r.randint(-3, 3))
        k = Q(0) if caso == "una" else a * r.randint(1, 3)
    fig = F(g_par(a, h, k).figura())
    ok = {"dos": "$\\Delta>0$", "una": "$\\Delta=0$", "ninguna": "$\\Delta<0$"}[caso]
    err = {"$\\Delta>0$": "cree que el discriminante es positivo siempre que la parábola existe",
           "$\\Delta=0$": "confunde tocar el eje en un punto con cortarlo en dos",
           "$\\Delta<0$": "asocia el signo del discriminante con la concavidad"}
    d = [(x, e) for x, e in err.items() if x != ok] + [("No se puede saber sin la expresión de $f$", "no relaciona los cortes con el eje $X$ con el discriminante")]
    return SM("04", f"Según la gráfica de $f(x)=ax^2+bx+c$, ¿qué signo tiene el discriminante $\\Delta=b^2-4ac$?\\\\{fig}", ok, d, "M", "Argumentar")


def cu_vertice(r, F):
    a, h, k = dat_par(r, raices=r.random() < 0.5)
    if h == 0 or h == k:
        return None
    fig = F(g_par(a, h, k).figura())
    d = tres(m_(P(h, k)), [(m_(P(k, h)), "invierte las coordenadas"), (m_(P(-h, k)), "se equivoca en el signo de la abscisa"),
                           (m_(P(0, coefs(a, h, k)[2])), "da el corte con el eje $Y$"), (m_(P(h, -k)), "se equivoca en el signo de la ordenada")])
    return SM("05", f"¿Cuáles son las coordenadas del vértice de la parábola?\\\\{fig}", m_(P(h, k)), d, "B")


def cu_eje(r, F):
    a, h, k = dat_par(r, raices=False)
    if h == 0 or h == k:
        return None
    fig = F(g_par(a, h, k).figura())
    d = tres(m_(f"x={T(h)}"), [(m_(f"y={T(k)}"), "da la recta horizontal que pasa por el vértice"), (m_(f"x={T(-h)}"), "se equivoca en el signo"),
                               (m_(f"y={T(h)}"), "escribe $y$ en vez de $x$"), (m_(f"x={T(k)}"), "usa la ordenada del vértice")])
    return SM("06", f"¿Cuál es la ecuación del eje de simetría de la parábola?\\\\{fig}", m_(f"x={T(h)}"), d, "B")


def cu_extremo(r, F):
    a, h, k = dat_par(r, raices=False)
    if h == k or h == 0:
        return None
    fig = F(g_par(a, h, k).figura())
    tipo = "mínimo" if a > 0 else "máximo"
    otro = "máximo" if a > 0 else "mínimo"
    c = f"{tipo} ${T(k)}$"
    d = [(f"{otro} ${T(k)}$", "confunde máximo y mínimo según la concavidad"), (f"{tipo} ${T(h)}$", "da la abscisa del vértice"),
         (f"{otro} ${T(h)}$", "da la abscisa y confunde máximo con mínimo")]
    return SM("07", f"¿Qué valor extremo alcanza la función representada?\\\\{fig}", c, d, "M")


def cu_recorrido(r, F):
    a, h, k = dat_par(r, raices=False)
    if h == k or h == 0:
        return None
    fig = F(g_par(a, h, k).figura())
    ok = intervalo(k, None, True) if a > 0 else intervalo(None, k, cb=True)
    d = tres(m_(ok), [(m_(intervalo(None, k, cb=True) if a > 0 else intervalo(k, None, True)), "invierte el sentido según la concavidad"),
                      (m_(intervalo(h, None, True) if a > 0 else intervalo(None, h, cb=True)), "usa la abscisa del vértice"),
                      (m_("\\mathbb{R}"), "da el dominio en vez del recorrido")])
    return SM("08", f"¿Cuál es el recorrido de la función representada?\\\\{fig}", m_(ok), d, "M")


def cu_abertura(r, F):
    a = r.choice([Q(2), Q(3), Q(1, 2), Q(-2), Q(-1, 2)])
    p = A.Plano((-4, 4), (-5, 6), ancho=4.4)
    p.curva(lambda x: x * x, color="gris", nombre="$f(x)=x^2$", punteada=True, grosor=0.9)
    p.curva(lambda x: float(a) * x * x, nombre="$g$")
    xa = 2 if a.denominator == 2 else 1
    p.punto(xa, float(a * xa * xa))
    fig = F(p.figura())
    c = m_(f"g(x)={expr((a, 'x^2'))}")
    d = tres(c, [(m_(f"g(x)={expr((1 / a, 'x^2'))}"), "confunde abrirse con cerrarse"), (m_(f"g(x)={expr((-a, 'x^2'))}"), "no mira hacia dónde abren las ramas"),
                 (m_(f"g(x)=x^2{'+' if a > 0 else '-'}{T(abs(a))}"), "confunde la abertura con una traslación vertical")])
    return SM("09", f"La gráfica muestra $f(x)=x^2$ y otra parábola $g$ que pasa por el punto marcado. ¿Cuál puede ser la expresión de $g$?\\\\{fig}", c, d, "M")


def cu_canonica(r, F):
    a = Q(r.choice([1, -1, 2, -2]))
    h, k = Q(r.choice([-2, -1, 1, 2, 3])), Q(r.choice([-3, -2, -1, 1, 2, 3]))
    if h == k:
        return None
    fig = F(g_par(a, h, k, puntos=[(float(h), float(k)), (float(h + 1), float(a + k))]).figura())
    c = m_(canon(a, h, k))
    d = tres(c, [(m_(canon(a, -h, k)), "se equivoca en el signo dentro del paréntesis"), (m_(canon(-a, h, k)), "no mira la concavidad"),
                 (m_(canon(1 if a != 1 else 2, h, k)), "no usa el segundo punto para calcular $a$"), (m_(canon(a, k, h)), "intercambia las coordenadas del vértice")])
    return SM("10", f"Los puntos marcados son el vértice y otro punto de la parábola. ¿Cuál es su expresión en forma canónica?\\\\{fig}", c, d, "A")


def dat_lanz(r):
    tv, H = r.choice([(2, 20), (3, 45), (4, 80), (1, 5)])
    h0 = r.choice([0, 0, 5]) if H >= 20 else 0
    f = lambda t: -5 * (t - tv) ** 2 + H + h0
    tf = tv + math.sqrt((H + h0) / 5)
    pyy = 5 if H + h0 <= 50 else 10
    p = A.Plano((0, math.ceil(tf) + 1), (0, pyy * math.ceil((H + h0) / pyy) + pyy), ancho=4.8, alto=4.0, paso=(1, pyy),
                marcas=(1, pyy * (2 if (H + h0) / pyy > 8 else 1)), titulos=("Tiempo (s)", "Altura (m)"))
    p.curva(f, dom=(0, tf), extremos=[(0, True)])
    return tv, H + h0, h0, tf, p


def cu_ctx(r, F):
    tv, Hm, h0, tf, p = dat_lanz(r)
    fig = F(p.figura())
    if r.random() < 0.5:
        c = m_(f"{Hm}") + " m"
        d = [(m_(f"{tv}") + " m", "da el tiempo del vértice en vez de la altura"), (m_(f"{h0 if h0 else Hm // 2}") + " m", "lee la altura inicial o un punto cualquiera"),
             (m_(f"{Hm + 5}") + " m", "lee mal la escala")]
        q = "¿Cuál es la altura máxima que alcanza el objeto?"
    else:
        if tf != int(tf):
            return None
        c = m_(f"{int(tf)}") + " s"
        d = [(m_(f"{tv}") + " s", "da el tiempo en que alcanza la altura máxima"), (m_(f"{Hm}") + " s", "da la altura máxima"),
             (m_(f"{int(tf) + 1}") + " s", "lee mal la escala")]
        q = "¿Cuántos segundos después del lanzamiento llega el objeto al suelo?"
    return SM("11", f"El gráfico muestra la altura de un objeto lanzado hacia arriba según el tiempo. {q}\\\\{fig}", c, d, "M", "Modelar")


def cu_cual(r, F):
    a, h, k = dat_par(r, raices=False)
    _, b, c = coefs(a, h, k)
    if h == 0 or abs(c) > 4:
        return None
    pl = []
    for aa, hh, kk, e in [(a, h, k, None), (-a, h, -k if k else Q(1), "se equivoca con la concavidad"), (a, -h, k, "se equivoca en el signo de la abscisa del vértice"),
                          (a, h, -k, "ubica mal la ordenada del vértice")]:
        q = mini((-4, 4), (-4, 4))
        q.curva(lambda x, aa=aa, hh=hh, kk=kk: float(aa) * (x - float(hh)) ** 2 + float(kk))
        pl.append((q, e))
    return paneles_sm(r, F, "11", f"¿Cuál de los gráficos corresponde a ${poli2(a, b, c)}$?", pl, "A")


def de_parabola(r, F):
    a, h, k = dat_par(r)
    zs = ceros(a, h, k)
    _, b, c = coefs(a, h, k)
    if len(zs) < 2:
        return None
    fig = F(g_par(a, h, k).figura())
    rec = intervalo(k, None, True) if a > 0 else intervalo(None, k, cb=True)
    fact = f"f(x)={'' if a == 1 else '-'}(x{'-' if zs[0] > 0 else '+'}{T(abs(zs[0]))})(x{'-' if zs[1] > 0 else '+'}{T(abs(zs[1]))})".replace("(x+0)", "x").replace("(x-0)", "x")
    e = (f"Observa la gráfica de la función cuadrática $f$.\\\\{fig}\\\\ a) ¿Hacia dónde abren las ramas? ¿Qué signo tiene $a$? \\\\ b) Escribe los ceros de $f$ "
         f"y el corte con el eje $Y$. \\\\ c) Escribe el vértice, el eje de simetría y el recorrido. \\\\ d) Si $a={T(a)}$, escribe la expresión de $f$ en forma "
         f"factorizada y en forma general.")
    s = (f"a) Hacia {'arriba' if a > 0 else 'abajo'}: $a{'>' if a > 0 else '<'}0$. b) Ceros $x=\\ro{{{T(zs[0])}}}$ y $x=\\ro{{{T(zs[1])}}}$; corte $\\ro{{{P(0, c)}}}$. "
         f"c) $V=\\ro{{{P(h, k)}}}$; eje $\\ro{{x={T(h)}}}$; recorrido $\\ro{{{rec}}}$. d) $\\ro{{{fact}}}$; $\\ro{{{poli2(a, b, c)}}}$.")
    return "11", "A", e, s, "Lee en la gráfica los ceros, el vértice y el corte con el eje $Y$."


def de_lanz(r, F):
    tv, Hm, h0, tf, p = dat_lanz(r)
    if tf != int(tf):
        return None
    fig = F(p.figura())
    e = (f"El gráfico muestra la altura de un objeto lanzado hacia arriba según el tiempo.\\\\{fig}\\\\ a) ¿Desde qué altura se lanzó? \\\\ b) ¿Cuál es la "
         f"altura máxima y en qué instante la alcanza? \\\\ c) ¿Cuánto tiempo está en el aire? \\\\ d) La altura es $h(t)=-5(t-{tv})^2+{Hm}$. Comprueba con ella "
         f"la altura en $t=1$.")
    h1 = -5 * (1 - tv) ** 2 + Hm
    s = (f"a) $\\ro{{{h0}}}$ m. b) $\\ro{{{Hm}}}$ m a los $\\ro{{{tv}}}$ s. c) $\\ro{{{int(tf)}}}$ s. d) $h(1)=-5({1 - tv})^2+{Hm}=\\ro{{{h1}}}$ m.")
    return "11", "M", e, s, "Relaciona el vértice y los ceros de la parábola con la situación."


def ex_cuad(e):
    f = fun_tex(e["enunciado"])
    import sympy as sp
    x = sp.Symbol("x")
    pol = sp.Poly(sp.expand(f), x)
    a, b, c = [Q(str(v)) for v in pol.all_coeffs()]
    h = -b / (2 * a)
    k = a * h * h + b * h + c
    fl = sp.lambdify(x, f)
    zs = [float(z) for z in sp.solve(f, x) if z.is_real]
    xs = [float(h)] + zs + [0]
    xr = rango([min(xs) - 1.5, max(xs) + 1.5], 0)
    ys = [float(k), float(c)] + [max(min(fl(v), 30), -30) for v in xr]
    yr = rango([float(k), float(c), 0], 1)
    if a > 0:
        yr = (yr[0], max(yr[1], math.ceil(min(max(fl(xr[0]), fl(xr[1])), float(k) + 12))))
    else:
        yr = (min(yr[0], math.floor(max(min(fl(xr[0]), fl(xr[1])), float(k) - 12))), yr[1])
    pts = [(float(h), float(k), "$V$")] + [(z, 0) for z in zs] + [(0, float(c))]
    return g_fun(fl, xr, yr, ancho=4.4, puntos=pts)


def ex_abertura(e):
    import sympy as sp
    x = sp.Symbol("x")
    f = fun_tex(e["enunciado"])
    fl = sp.lambdify(x, f)
    p = A.Plano((-4, 4), (-6, 6), ancho=4.0)
    p.curva(lambda v: v * v, color="gris", punteada=True, grosor=0.9, nombre="$y=x^2$")
    p.curva(fl, nombre="$f$")
    return p


def fun_tex(t):
    """Primera función del texto ($f(x)=...$, $y=...$) como expresión de sympy en x."""
    import sympy as sp
    from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor
    mm = re.search(r"\$(?:[a-zA-Z]\(x\)|y)\s*=\s*([^$]*)\$", t)
    s = mm.group(1)
    s = s.split(",\\")[0]
    s = s.replace("\\left", "").replace("\\right", "").replace("\\cdot", "*").replace(" ", "")
    s = re.sub(r"\\log_\{\\[dt]?frac\{(\d+)\}\{(\d+)\}\}", r"\\log_{(\1/\2)}", s)
    s = re.sub(r"\\log_\{?(\(\d+/\d+\)|\d+)\}?\(([^()]*)\)", r"log(\2,\1)", s)
    s = re.sub(r"\\log_\{?(\(\d+/\d+\)|\d+)\}?x", r"log(x,\1)", s)
    for _ in range(3):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
    s = re.sub(r"\\log\(([^()]*)\)", r"log(\1,10)", s)
    s = s.replace("{", "(").replace("}", ")").replace("^", "**")
    tr = standard_transformations + (implicit_multiplication_application, convert_xor)
    return parse_expr(s, local_dict={"x": sp.Symbol("x"), "log": sp.log}, transformations=tr)


contenido("2M-ALG-FCUAD", "contenido/algebra/2M/funcion_cuadratica",
          sm=[(cu_signos, 2), (cu_cortey, 1), (cu_ceros, 2), (cu_discr, 2), (cu_vertice, 2), (cu_eje, 1), (cu_extremo, 1), (cu_recorrido, 2),
              (cu_abertura, 1), (cu_canonica, 2), (cu_ctx, 2), (cu_cual, 2)],
          des={de_parabola: 4, de_lanz: 3},
          secciones=[("Analizar la parábola a partir de su gráfica", "Lee en la gráfica los ceros, el vértice y el corte con el eje $Y$.", "11", "representacion",
                      ["de_parabola"]),
                     ("Problemas con gráficas de parábolas", "Relaciona el vértice y los ceros de la parábola con la situación.", "11", "problema_rutinario",
                      ["de_lanz"])],
          existentes=[(f"2M-ALG-FCUAD-E{k}", ex_cuad) for k in [156, 157, 158, 159, 160, 161, 224, 225, 226, 227, 228, 229, 230, 231, 232]]
          + [(f"2M-ALG-FCUAD-E{k}", ex_abertura) for k in range(213, 219)])


# ================================================================== 2M-ALG-INV · Función inversa
def inv_afin(m, n):
    return 1 / m, -n / m


def in_reflejo(r, F):
    m, n = Q(r.choice([2, 3, -2, Q(1, 2)])), Q(r.choice([-2, -1, 1, 2]))
    mi, ni = inv_afin(m, n)
    pl = []
    for g, e in [(lambda x: float(mi) * x + float(ni), None), (lambda x: -(float(m) * x + float(n)), "refleja respecto del eje $X$ en vez de la recta $y=x$"),
                 (lambda x: float(m) * (-x) + float(n), "refleja respecto del eje $Y$"), (lambda x: float(mi) * x - float(ni), "se equivoca en el signo al despejar")]:
        q = mini()
        q.curva(lambda x: x, color="gris", grosor=0.5, punteada=True)
        q.curva(lambda x: float(m) * x + float(n))
        q.curva(g, color="rojo", grosor=1.1, punteada=True)
        pl.append((q, e))
    return paneles_sm(r, F, "03", f"En cada gráfico, la recta continua es $f(x)={expr((m, 'x'), (n, ''))}$ y la línea fina punteada es $y=x$. ¿En cuál de ellos la "
                      f"recta segmentada es la gráfica de $f^{{-1}}$?", pl, "M")


def in_punto(r, F):
    m, n = dat_recta(r, enteras=True)
    pts = [p for p in red(m, n, 4) if p[0] != p[1] and p[0] != 0 and p[1] != 0 and p[0] != -p[1]]
    if not pts:
        return None
    a, b = r.choice(pts)
    fig = F(g_recta(m, n, [(a, b, "$P$")]).figura())
    d = tres(m_(P(b, a)), [(m_(P(a, b)), "cree que $f$ y $f^{-1}$ tienen los mismos puntos"), (m_(P(-a, -b)), "refleja respecto del origen"),
                           (m_(P(a, -b)), "refleja respecto del eje $X$"), (m_(P(-b, -a)), "cambia el orden y los signos")])
    return SM("03", f"El punto $P$ pertenece a la gráfica de $f$. ¿Qué punto pertenece a la gráfica de $f^{{-1}}$?\\\\{fig}", m_(P(b, a)), d, "B")


def in_formula(r, F):
    m, n = dat_recta(r)
    mi, ni = inv_afin(m, n)
    fig = F(g_recta(m, n).figura())
    c = m_(afin(mi, ni, "f^{-1}(x)"))
    d = tres(c, [(m_(afin(mi, -ni, "f^{-1}(x)")), "se equivoca en el signo al despejar"), (m_(afin(-m, -n, "f^{-1}(x)")), "cambia los signos en vez de invertir"),
                 (m_(afin(m, n, "f^{-1}(x)")), "lee la función $f$, no su inversa"), (m_(afin(mi, n, "f^{-1}(x)")), "invierte solo la pendiente")])
    return SM("04", f"La gráfica corresponde a una función afín $f$. ¿Cuál es la expresión de su inversa?\\\\{fig}", c, d, "M" if m.denominator == 1 else "A")


def in_simetria(r, F):
    m, n = Q(r.choice([2, 3, -2, Q(1, 2), Q(-1, 2)])), Q(r.choice([-2, -1, 1, 2]))
    si = r.random() < 0.5
    mi, ni = inv_afin(m, n)
    g = (lambda x: float(mi) * x + float(ni)) if si else r.choice([lambda x: -(float(m) * x + float(n)), lambda x: float(-m) * x + float(n)])
    p = A.Plano((-5, 5), (-5, 5), ancho=4.6)
    p.curva(lambda x: x, color="gris", grosor=0.6, punteada=True, nombre="$y=x$")
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(g, color="rojo", nombre="$g$")
    fig = F(p.figura())
    S = "Sí, porque sus gráficas son simétricas respecto de la recta $y=x$."
    N_ = "No, porque sus gráficas no son simétricas respecto de la recta $y=x$."
    if si:
        c, d = S, [(N_, "no reconoce la simetría respecto de $y=x$"), ("No, porque las rectas se cortan.", "cree que una función y su inversa no se cortan"),
                   ("Sí, porque las dos son rectas.", "cree que basta con que sean del mismo tipo")]
    else:
        c, d = N_, [(S, "confunde la simetría respecto de un eje con la simetría respecto de $y=x$"), ("Sí, porque las dos son rectas.", "cree que basta con que sean del mismo tipo"),
                    ("Sí, porque las rectas se cortan.", "cree que cortarse implica ser inversas")]
    return SM("05", f"El gráfico muestra las funciones $f$ y $g$. ¿Son $f$ y $g$ funciones inversas?\\\\{fig}", c, d, "M", "Argumentar")


def in_dominio(r, F):
    h, k = Q(r.choice([-2, -1, 1, 2])), Q(r.choice([-3, -2, -1, 1, 2]))
    if h == k:
        return None
    fig = F(g_par(Q(1), h, k).figura())
    c = m_(intervalo(h, None, True))
    d = [(m_(intervalo(k, None, True)), "usa la ordenada del vértice en vez de la abscisa"), (m_("\\mathbb{R}"), "no ve que hay valores con dos preimágenes"),
         (m_(intervalo(None, None) if False else intervalo(0, None, True)), "restringe desde $0$ sin mirar el vértice")]
    return SM("06", f"La gráfica corresponde a una función cuadrática $f$. ¿A qué intervalo se puede restringir su dominio para que $f$ tenga inversa?\\\\{fig}",
              c, d, "A", "Argumentar")


def in_preimagen(r, F):
    m, n = dat_recta(r, enteras=True)
    pts = [p for p in red(m, n, 4) if p[0] != p[1] and p[0] != 0 and p[1] != 0]
    if not pts:
        return None
    x, y = r.choice(pts)
    fig = F(g_recta(m, n).figura())
    fy = m * y + n
    d = tres(m_(T(x)), [(m_(T(fy)), "calcula $f(" + T(y) + ")$ en vez de $f^{-1}(" + T(y) + ")$"), (m_(T(y)), "da el mismo valor"), (m_(T(-x)), "se equivoca en el signo"),
                        (m_(T(Q(1, y))), "cree que $f^{-1}(y)$ es el recíproco")])
    return SM("08", f"La gráfica corresponde a la función $f$. ¿Cuál es el valor de $f^{{-1}}({T(y)})$?\\\\{fig}", m_(T(x)), d, "B")


def in_ctx(r, F):
    precio = r.choice([2, 3, 4])
    p = A.Plano((0, 6), (0, precio * 6 + precio), ancho=4.6, alto=4.0, paso=(1, precio if precio > 2 else 2), marcas=(1, 2 * precio),
                titulos=("Masa (kg)", "Precio (miles de \\$)"))
    p.curva(lambda x: precio * x, dom=(0, 6))
    fig = F(p.figura())
    kg = r.choice([2, 3, 4, 5])
    pago = precio * kg
    d = [(m_(str(pago * precio)) + " kg", "evalúa la función en vez de buscar la preimagen"), (m_(str(pago)) + " kg", "confunde el precio con la masa"),
         (m_(str(kg + 1)) + " kg", "lee mal el gráfico")]
    return SM("07", f"El gráfico muestra el precio de un producto según su masa. ¿Cuántos kilogramos se compran con ${pago}$ mil pesos?\\\\{fig}",
              m_(str(kg)) + " kg", d, "M", "Modelar")


def de_inv(r, F):
    m, n = dat_recta(r, enteras=r.random() < 0.6)
    mi, ni = inv_afin(m, n)
    fig = F(g_recta(m, n).figura())
    p = A.Plano((-5, 5), (-5, 5), ancho=4.6)
    p.curva(lambda x: x, color="gris", grosor=0.6, punteada=True, nombre="$y=x$")
    p.curva(lambda x: float(m) * x + float(n), nombre="$f$")
    p.curva(lambda x: float(mi) * x + float(ni), color="rojo", nombre="$f^{-1}$")
    sol = F(p.figura())
    pts = red(m, n, 4)[:2]
    e = (f"La gráfica corresponde a la función afín $f$.\\\\{fig}\\\\ a) Escribe dos puntos de $f$ y los puntos correspondientes de $f^{{-1}}$. \\\\ b) Escribe la "
         f"expresión de $f$ y la de $f^{{-1}}$. \\\\ c) Dibuja $f^{{-1}}$ en el mismo plano.")
    s = (f"a) " + "; ".join(f"${P(*q)}\\to\\ro{{{P(q[1], q[0])}}}$" for q in pts) + f". b) $\\ro{{{afin(m, n)}}}$; $\\ro{{{afin(mi, ni, 'f^{-1}(x)')}}}$. "
         f"c) Es la reflexión de $f$ respecto de $y=x$:\\\\{sol}")
    return "03", "M" if m.denominator == 1 else "A", e, s, "Usa que la gráfica de $f^{-1}$ es la reflexión de la de $f$ respecto de $y=x$."


def de_inv_cuad(r, F):
    h, k = Q(r.choice([0, 1, 2, -1])), Q(r.choice([-2, -1, 0, 1]))
    f = lambda x: (x - float(h)) ** 2 + float(k)
    q = A.Plano((-3, 6), (-3, 6), ancho=4.6)
    q.curva(f, dom=(float(h), 6), extremos=[(float(h), True)])
    fig = F(q.figura())
    p = A.Plano((-3, 6), (-3, 6), ancho=4.6)
    p.curva(lambda x: x, color="gris", grosor=0.6, punteada=True, nombre="$y=x$")
    p.curva(f, dom=(float(h), 6), extremos=[(float(h), True)], nombre="$f$")
    p.curva(lambda x: math.sqrt(x - float(k)) + float(h) if x >= float(k) else None, dom=(float(k), 6), extremos=[(float(k), True)], color="rojo", nombre="$f^{-1}$")
    sol = F(p.figura())
    fx = canon(1, h, k)
    inv = f"f^{{-1}}(x)=\\sqrt{{{expr((1, 'x'), (-k, ''))}}}" + (f"{'+' if h > 0 else '-'}{T(abs(h))}" if h else "")
    e = (f"La gráfica muestra ${fx}$ con dominio restringido a $x\\geq {T(h)}$.\\\\{fig}\\\\ a) ¿Por qué con esta restricción $f$ tiene inversa? \\\\ b) Escribe "
         f"$f^{{-1}}(x)$, su dominio y su recorrido. \\\\ c) Dibuja la gráfica de $f^{{-1}}$.")
    s = (f"a) Porque en $[{T(h)},+\\infty[$ la función es creciente: cada valor de $y$ tiene una sola preimagen. b) $\\ro{{{inv}}}$; dominio "
         f"$\\ro{{{intervalo(k, None, True)}}}$; recorrido $\\ro{{{intervalo(h, None, True)}}}$. c)\\\\{sol}")
    return "06", "A", e, s, "La gráfica de $f^{-1}$ es la reflexión de la de $f$ respecto de $y=x$."


def ex_inv_punto(e):
    mm = re.search(r"\$\((-?\d+),(-?\d+)\)\$", e["enunciado"])
    a, b = int(mm.group(1)), int(mm.group(2))
    lim = max(5, abs(a) + 1, abs(b) + 1)
    p = A.Plano((-lim, lim), (-lim, lim), ancho=4.0, marcas=(1, 1) if lim <= 6 else (2, 2))
    p.curva(lambda x: x, color="gris", grosor=0.7, punteada=True, nombre="$y=x$")
    p.punto(a, b, "$P$", color="azul")
    p.punto(b, a, "$P'$", color="rojo")
    p.segmento((a, b), (b, a), "gris, densely dotted")
    return p


contenido("2M-ALG-INV", "contenido/algebra/2M/funcion_inversa",
          sm=[(in_punto, 2), (in_reflejo, 2), (in_formula, 2), (in_simetria, 2), (in_dominio, 2), (in_ctx, 1), (in_preimagen, 2)],
          des={de_inv: 4, de_inv_cuad: 3},
          secciones=[("Gráfica de la inversa de una función afín", "Usa que la gráfica de $f^{-1}$ es la reflexión de la de $f$ respecto de $y=x$.", "03",
                      "representacion", ["de_inv"]),
                     ("Gráfica de la inversa de una cuadrática restringida", "La gráfica de $f^{-1}$ es la reflexión de la de $f$ respecto de $y=x$.", "06",
                      "representacion", ["de_inv_cuad"])],
          existentes=[(f"2M-ALG-INV-E{k:03d}", ex_inv_punto) for k in [39, 40, 41, 42, 166, 167, 168, 169]])


# ================================================================== 2M-ALG-EXP · Cambio porcentual constante
SERIES = [(100, Q(2), 4), (1600, Q(1, 2), 4), (1000, Q(11, 10), 3), (2000, Q(9, 10), 3), (500, Q(6, 5), 3), (1000, Q(4, 5), 3), (800, Q(3, 2), 3),
          (400, Q(3, 2), 3), (2500, Q(4, 5), 3), (1000, Q(13, 10), 3), (5000, Q(3, 5), 3), (200, Q(5, 2), 3)]
CTX_EXP = [("el valor de un terreno (en miles de pesos)", "Valor (miles de \\$)", "Año"), ("la cantidad de bacterias en un cultivo", "Bacterias", "Hora"),
           ("el valor de un auto (en miles de pesos)", "Valor (miles de \\$)", "Año"), ("la población de peces en un lago", "Peces", "Año"),
           ("los seguidores de una cuenta en una red social", "Seguidores", "Mes")]


def pct(f):
    p = (f - 1) * 100
    return f"aumenta un ${T(p)}\\%$" if p > 0 else f"disminuye un ${T(-p)}\\%$"


def dat_serie(r, crece=None):
    for _ in range(100):
        C, f, n = r.choice(SERIES)
        if crece is None or (f > 1) == crece:
            break
    vals = [C * f ** k for k in range(n + 1)]
    if any(v.denominator != 1 for v in vals):
        return None
    ctx, ty, tx = r.choice([c for c in CTX_EXP if (f > 1 or "bacterias" not in c[0])])
    top = max(vals)
    py = paso_para(float(top), 8)
    p = A.Plano((0, n + 1), (0, py * (math.ceil(float(top) / py) + 1)), ancho=4.6, alto=4.0, paso=(1, py), titulos=(tx, ty), ymarcas=[float(v) for v in vals])
    for k, v in enumerate(vals):
        p.segmento((0, float(v)), (k, float(v)), "gris, densely dashed, very thin")
        p.punto(k, float(v), color="azul")
    return C, f, n, vals, ctx, p


def ex_inicial(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    d = tres(m_(T(C)), [(m_(T(vals[1])), "lee el valor del período $1$"), (m_(T(vals[-1])), "lee el último valor"), (m_(T(vals[1] - C)), "da la variación")])
    return SM("01", f"El gráfico muestra {ctx} al inicio y al final de cada período. ¿Cuál es el valor inicial?\\\\{fig}", m_(T(C)), d, "B")


def ex_factor(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    fd = lambda q: m_(T(q).replace(".", "{,}")) if q.denominator == 1 else m_(dec(q))
    d = tres(fd(f), [(fd(f - 1 if f > 1 else 1 - f), "da la tasa de cambio en vez del factor"), (fd(1 / f), "divide el valor anterior por el siguiente"),
                     (m_(T(vals[1] - C)), "da la diferencia entre dos períodos"), (fd(f + 1), "suma $1$ al factor")])
    return SM("01", f"El gráfico muestra {ctx} en cada período; el cambio porcentual es constante. ¿Cuál es el factor de cambio por período?\\\\{fig}", fd(f), d, "M")


def dec(q):
    s = f"{float(q):.4f}".rstrip("0").rstrip(".")
    return s.replace(".", "{,}")


def ex_porcentaje(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    c = f"El valor {pct(f)} en cada período."
    d = tres(c, [(f"El valor {pct(2 - f) if f != 2 else 'disminuye un $50\\%$'} en cada período.", "confunde crecimiento con decrecimiento"),
                 (f"El valor {pct(f)} del valor inicial en cada período.", "cree que el aumento es siempre la misma cantidad (lineal)"),
                 (f"El valor cambia ${T(vals[1] - C)}$ unidades en cada período.", "cree que la variación es constante"),
                 (f"El valor {pct(1 + (f - 1) * 2)} en cada período.", "calcula mal el porcentaje")])
    return SM("05", f"El gráfico muestra {ctx} en cada período. ¿Qué afirmación describe el cambio?\\\\{fig}", c, d, "M")


def ex_modelo(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    fd = lambda q: T(q) if q.denominator == 1 else dec(q)
    c = m_(f"V(n)={T(C)}\\cdot {fd(f)}^n")
    d = tres(c, [(m_(f"V(n)={T(C)}+{T(vals[1] - C)}n" if vals[1] > C else f"V(n)={T(C)}-{T(C - vals[1])}n"), "usa un modelo lineal"),
                 (m_(f"V(n)={fd(f)}\\cdot {T(C)}^n"), "intercambia el valor inicial y el factor"),
                 (m_(f"V(n)={T(C)}\\cdot {fd(abs(f - 1))}^n"), "usa la tasa en vez del factor")])
    return SM("02", f"El gráfico muestra {ctx} después de $n$ períodos. ¿Qué expresión modela los datos?\\\\{fig}", c, d, "M", "Modelar")


def ex_recursiva(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    fd = lambda q: T(q) if q.denominator == 1 else dec(q)
    c = m_(f"V_{{n+1}}={fd(f)}\\cdot V_n,\\ V_0={T(C)}")
    d = tres(c, [(m_(f"V_{{n+1}}=V_n{'+' if vals[1] > C else '-'}{T(abs(vals[1] - C))},\\ V_0={T(C)}"), "usa una diferencia constante"),
                 (m_(f"V_{{n+1}}={fd(f)}\\cdot V_n,\\ V_0={T(vals[1])}"), "toma como inicial el valor del período $1$"),
                 (m_(f"V_{{n+1}}={fd(1 / f)}\\cdot V_n,\\ V_0={T(C)}"), "invierte el factor")])
    return SM("03", f"El gráfico muestra {ctx} en cada período. ¿Qué regla recursiva describe los datos?\\\\{fig}", c, d, "M")


def ex_panel(r, F):
    dism = r.choice([Q(4, 5), Q(1, 2), Q(9, 10)])
    C = 4
    pl = []
    for g, e in [(lambda t: C * float(dism) ** t, None), (lambda t: C - C * (1 - float(dism)) * t, "confunde una disminución porcentual con una disminución constante"),
                 (lambda t: C * float(2 - dism) ** t, "confunde disminuir con aumentar"), (lambda t: C * float(dism) ** (-t) / 4 + 0.5, "elige una curva creciente")]:
        q = A.Plano((0, 6), (0, 6), ancho=2.9, marcas=(2, 2))
        q.curva(g, dom=(0, 6))
        pl.append((q, e))
    return paneles_sm(r, F, "05", f"Un valor inicial {pct(dism)} cada año. ¿Cuál de los gráficos puede representar esa situación?",
                      pl, "M")


def ex_interes(r, F):
    C, tasa = r.choice([(1000, Q(1, 10)), (2000, Q(1, 20)), (1000, Q(1, 5)), (5000, Q(1, 10))])
    vals = [C * (1 + tasa) ** k for k in range(3)]
    if any(v.denominator != 1 for v in vals):
        return None
    py = paso_para(float(vals[-1]), 8)
    p = A.Plano((0, 3), (0, py * (math.ceil(float(vals[-1]) / py) + 1)), ancho=4.0, alto=4.0, paso=(1, py), titulos=("Año", "Capital (miles de \\$)"),
                ymarcas=[float(v) for v in vals])
    for k, v in enumerate(vals):
        p.segmento((0, float(v)), (k, float(v)), "gris, densely dashed, very thin")
        p.punto(k, float(v), color="azul")
    fig = F(p.figura())
    t = tasa * 100
    d = tres(m_(f"{T(t)}\\%"), [(m_(f"{T(vals[1] - C)}\\%"), "confunde los intereses ganados con la tasa"), (m_(f"{T(t * 2)}\\%"), "usa los dos años juntos"),
                                (m_(f"{T(1 + tasa).replace('.', '{,}')}\\%" if (1 + tasa).denominator == 1 else f"{dec(1 + tasa)}\\%"), "confunde el factor con la tasa")])
    return SM("04", f"El gráfico muestra un capital depositado a interés compuesto anual. ¿Cuál es la tasa de interés anual?\\\\{fig}", m_(f"{T(t)}\\%"), d, "A")


def ex_prediccion(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    sig = vals[-1] * f
    if sig.denominator != 1:
        return None
    fig = F(p.figura())
    d = tres(m_(T(sig)), [(m_(T(vals[-1] + vals[-1] - vals[-2])), "supone que la variación es constante"), (m_(T(vals[-1] * f * f)), "aplica el factor dos veces"),
                          (m_(T(vals[-1] + (f - 1) * C)), "aplica el porcentaje al valor inicial")])
    return SM("06", f"El gráfico muestra {ctx} en cada período; el cambio porcentual es constante. Si se mantiene, ¿cuál será el valor en el período ${n + 1}$?\\\\{fig}",
              m_(T(sig)), d, "A", "Modelar")


def de_exp(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    fd = lambda q: T(q) if q.denominator == 1 else dec(q)
    v6 = C * f ** 6
    e = (f"El gráfico muestra {ctx} en cada período.\\\\{fig}\\\\ a) ¿Cuál es el valor inicial? \\\\ b) Calcula el factor de cambio y el porcentaje de cambio "
         f"por período. \\\\ c) Escribe una expresión para el valor después de $n$ períodos. \\\\ d) Calcula el valor en el período $6$.")
    s = (f"a) $\\ro{{{T(C)}}}$. b) $\\dfrac{{{T(vals[1])}}}{{{T(C)}}}=\\ro{{{fd(f)}}}$: {pct(f).replace('$', '$')}. c) $\\ro{{V(n)={T(C)}\\cdot {fd(f)}^n}}$. "
         f"d) $V(6)={T(C)}\\cdot {fd(f)}^6" + ("=" if v6.denominator == 1 else "\\approx") + f"\\ro{{{T(v6) if v6.denominator == 1 else dec(Q(round(float(v6), 2)))}}}$.")
    return "06", "M", e, s, "Divide cada valor por el anterior para encontrar el factor."


def ab_exp(r, F):
    x = dat_serie(r)
    if not x:
        return None
    C, f, n, vals, ctx, p = x
    fig = F(p.figura())
    e = (f"Un valor inicial de ${T(C)}$ {pct(f)} en cada período. Completa una tabla con los valores de los períodos $0$ a ${n}$ y represéntalos en un gráfico.")
    s = "Valores: " + ", ".join(f"$\\ro{{{T(v)}}}$" for v in vals) + f". Gráfico:\\\\{fig}"
    return "05", "B", e, s, "Multiplica cada valor por el factor de cambio para obtener el siguiente."


contenido("2M-ALG-EXP", "contenido/algebra/2M/cambio_porcentual",
          sm=[(ex_inicial, 1), (ex_factor, 2), (ex_modelo, 2), (ex_recursiva, 1), (ex_interes, 1), (ex_porcentaje, 2), (ex_panel, 1), (ex_prediccion, 2)],
          des={de_exp: 3, ab_exp: 3},
          secciones=[("Representar el cambio porcentual en un gráfico", "Multiplica cada valor por el factor de cambio para obtener el siguiente.", "05",
                      "representacion", ["ab_exp"]),
                     ("Leer gráficos de cambio porcentual", "Divide cada valor por el anterior para encontrar el factor.", "06", "problema_rutinario", ["de_exp"])])


# ================================================================== gráfica automática para soluciones existentes
def ex_auto(e, xr=None, base=None):
    """Gráfica de la función del enunciado, con sus asíntotas (si las hay) y la función básica punteada (base)."""
    import sympy as sp
    x = sp.Symbol("x")
    f = fun_tex(e["enunciado"])
    fl = sp.lambdify(x, f, "math")
    vert, hor = [], []
    for L in f.atoms(sp.log):
        for v in sp.solve(L.args[0], x):
            vert.append(float(v))
    den = sp.denom(sp.together(f))
    if den.has(x):
        vert += [float(v) for v in sp.solve(den, x) if v.is_real]
    for lado in (-sp.oo, sp.oo):
        try:
            lim = sp.limit(f, x, lado)
            if lim.is_finite and not f.is_polynomial(x):
                hor.append(float(lim))
        except Exception:  # noqa: BLE001
            pass
    hor = sorted(set(hor))
    if xr is None:
        if f.atoms(sp.log):
            h = min(vert)
            xr = (math.floor(min(h, 0)) - 1, math.floor(h) + 9)
        else:
            c = vert[0] if vert else 0
            xr = (math.floor(min(c, 0)) - 4, math.ceil(max(c, 0)) + 4)
    vals = []
    for k in range(201):
        v = xr[0] + (xr[1] - xr[0]) * k / 200
        try:
            y = float(fl(v))
            if math.isfinite(y) and abs(y) < 9:
                vals.append(y)
        except (ValueError, ZeroDivisionError, OverflowError, TypeError):
            pass
    lo, hi = max(min(vals), -8), min(max(vals), 8)
    yr = rango([lo, hi] + hor, 1)
    yr = (max(yr[0], -9), min(yr[1], 9))
    def seguro(v):
        try:
            y = fl(v)
            return float(y) if isinstance(y, (int, float)) else None
        except (ValueError, ZeroDivisionError, OverflowError, TypeError):
            return None
    p = g_fun(None, xr, yr, ancho=4.4, paso=(1, 1), marcas=(2 if xr[1] - xr[0] > 10 else 1, 2 if yr[1] - yr[0] > 10 else 1))
    if base is not None:
        p.curva(base[0], color="gris", punteada=True, grosor=0.9, nombre=base[1])
    p.curva(seguro, nombre="$f$" if base is not None else None)
    for v in vert:
        p.asintota(x=v)
    for v in hor:
        p.asintota(y=v)
    return p


def ex_base(e):
    """«... respecto de $y=x^{n}$»: f junto a la función básica."""
    mm = re.search(r"respecto de \$y=x\^\{?(-?\d+)\}?\$", e["enunciado"])
    n = int(mm.group(1))
    return ex_auto(e, xr=(-4, 4), base=(lambda v: v ** n if v != 0 or n > 0 else None, f"$y=x^{{{n}}}$"))


# ================================================================== 3M-ALG-FEXP · Función exponencial
def fe_base(b):
    return T(b) if Q(b).denominator == 1 else f"\\left({T(b)}\\right)"


def g_exp(b, h=0, k=0, a=1, xr=(-4, 4), yr=None, puntos=(), ancho=4.4):
    f = lambda x: float(a) * float(b) ** (x - h) + float(k)
    if yr is None:
        ys = [min(max(f(v), -9), 9) for v in (xr[0], xr[1], 0)] + [float(k)]
        yr = rango(ys, 1)
        yr = (max(yr[0], -9), min(yr[1], 10))
    p = g_fun(f, xr, yr, ancho=ancho, paso=(1, 1), marcas=(1, 2 if yr[1] - yr[0] > 10 else 1), puntos=puntos)
    if k != 0:
        p.asintota(y=float(k))
    return p


def fe_funcion(r, F):
    b = r.choice([Q(2), Q(3), Q(1, 2), Q(1, 3)])
    if b > 1:
        pts = [(0, 1), (1, float(b)), (2, float(b * b))]
        p = g_exp(b, xr=(-3, 4), yr=(-1, 10), puntos=pts)
    else:
        pts = [(0, 1), (-1, float(1 / b)), (-2, float(1 / b / b))]
        p = g_exp(b, xr=(-4, 3), yr=(-1, 10), puntos=pts)
    fig = F(p.figura())
    c = m_(f"f(x)={fe_base(b)}^x")
    B = b if b > 1 else 1 / b
    d = tres(c, [(m_(f"f(x)={fe_base(1 / b)}^x"), "confunde la función creciente con la decreciente"), (m_(f"f(x)=x^{{{T(B)}}}"), "confunde la exponencial con una potencia"),
                 (m_(f"f(x)={T(B)}x"), "confunde la exponencial con una función lineal"), (m_(f"f(x)={fe_base(b + 1 if b > 1 else b / 2)}^x"), "lee mal los puntos")])
    return SM("01", f"Los puntos marcados pertenecen a la gráfica de una función exponencial. ¿Cuál es su expresión?\\\\{fig}", c, d, "B")


def fe_asintota(r, F):
    k = Q(r.choice([-3, -2, -1, 1, 2, 3]))
    b = r.choice([Q(2), Q(1, 2)])
    fig = F(g_exp(b, k=k).figura())
    d = tres(m_(f"y={T(k)}"), [(m_(f"x={T(k)}"), "confunde la asíntota horizontal con una vertical"), (m_("y=0"), "da la asíntota de la función básica"),
                               (m_(f"y={T(k + 1)}"), "da el corte con el eje $Y$")])
    return SM("02", f"¿Cuál es la ecuación de la asíntota de la función exponencial representada?\\\\{fig}", m_(f"y={T(k)}"), d, "B")


def fe_k(r, F):
    k = Q(r.choice([-3, -2, -1, 1, 2, 3]))
    fig = F(g_exp(Q(2), k=k, puntos=[(0, float(1 + k))]).figura())
    d = tres(m_(f"k={T(k)}"), [(m_(f"k={T(k + 1)}"), "da el corte con el eje $Y$ en vez de la asíntota"), (m_(f"k={T(-k)}"), "se equivoca en el signo"),
                               (m_("k=0"), "no ve la traslación vertical")])
    return SM("03", f"La gráfica corresponde a $f(x)=2^x+k$. ¿Cuál es el valor de $k$?\\\\{fig}", m_(f"k={T(k)}"), d, "M")


def ex_pot(h):
    return "x" if h == 0 else (f"x-{T(h)}" if h > 0 else f"x+{T(-h)}")


def fe_h(r, F):
    h = Q(r.choice([-3, -2, -1, 1, 2, 3]))
    p = g_exp(Q(2), h=h, xr=(-5, 5), yr=(-1, 8), puntos=[(float(h), 1), (float(h + 1), 2), (float(h + 2), 4)])
    fig = F(p.figura())
    c = m_(f"f(x)=2^{{{ex_pot(h)}}}")
    d = tres(c, [(m_(f"f(x)=2^{{{ex_pot(-h)}}}"), "se equivoca en el sentido de la traslación horizontal"), (m_(f"f(x)=2^x{'-' if h > 0 else '+'}{T(abs(h))}"),
                 "confunde la traslación horizontal con la vertical"), (m_(f"f(x)=2^x{'+' if h > 0 else '-'}{T(abs(h))}"), "traslada verticalmente y en el sentido contrario")])
    return SM("03", f"La gráfica es una traslación horizontal de $y=2^x$. ¿Cuál es su expresión?\\\\{fig}", c, d, "M")


def fe_panel(r, F):
    caso = r.choice(["dec", "tras"])
    pl = []
    if caso == "dec":
        enun = "¿Cuál de los gráficos corresponde a $f(x)=\\left(\\dfrac{1}{2}\\right)^x$?"
        opciones = [(lambda x: 0.5 ** x, None), (lambda x: 2 ** x, "confunde la base mayor que $1$ con la menor que $1$"),
                    (lambda x: -(2 ** x), "refleja respecto del eje $X$"), (lambda x: -(0.5 ** x), "cambia el signo de la función")]
        sub = "02"
    else:
        k = r.choice([-2, 2])
        enun = f"¿Cuál de los gráficos corresponde a $f(x)=2^x{'+' if k > 0 else '-'}{abs(k)}$?"
        opciones = [(lambda x: 2 ** x + k, None), (lambda x: 2 ** x - k, "traslada en el sentido contrario"),
                    (lambda x: 2 ** (x - k), "traslada horizontalmente"), (lambda x: 0.5 ** x + k, "cambia la monotonía")]
        sub = "03"
    for f, e in opciones:
        q = mini((-4, 4), (-4, 4))
        q.curva(f)
        pl.append((q, e))
    return paneles_sm(r, F, sub, enun, pl, "M")


def fe_ecuacion(r, F):
    caso = r.choice(["lineal", "const"])
    p = A.Plano((-3, 4), (-2, 9), ancho=4.0)
    p.curva(lambda x: 2 ** x, nombre="$y=2^x$")
    if caso == "lineal":
        p.curva(lambda x: x + 1, color="rojo", nombre="$y=x+1$")
        c = "$x=0$ y $x=1$"
        d = [("$x=1$", "ve solo uno de los puntos de corte"), ("$x=0$", "ve solo uno de los puntos de corte"), ("$x=1$ y $x=2$", "da las ordenadas de los cortes")]
        q = "¿Cuáles son las soluciones de la ecuación $2^x=x+1$?"
        dif = "A"
    else:
        v = r.choice([4, 8])
        p.curva(lambda x: v, color="rojo", nombre=f"$y={v}$")
        s = int(math.log2(v))
        c = f"$x={s}$"
        d = [(f"$x={v}$", "da la ordenada del corte"), (f"$x={s + 1}$", "lee mal el punto de corte"), (f"$x={s - 1}$", "lee mal el punto de corte")]
        q = f"¿Cuál es la solución de la ecuación $2^x={v}$?"
        dif = "M"
    fig = F(p.figura())
    return SM("04", f"Usa el gráfico para responder. {q}\\\\{fig}", c, d, dif)


def fe_modelo(r, F):
    C, a = r.choice([(1, 3), (2, 2), (2, 3), (3, 2), (1, 2)])
    p = g_exp(Q(a), a=C, xr=(-3, 3), yr=(-1, 10), puntos=[(0, C), (1, C * a)])
    fig = F(p.figura())
    c = m_(f"f(x)={C}\\cdot {a}^x" if C != 1 else f"f(x)={a}^x")
    d = tres(c, [(m_(f"f(x)={a}\\cdot {C}^x"), "intercambia el valor inicial y la base"), (m_(f"f(x)={C}\\cdot {C * a}^x"), "usa como base el segundo valor"),
                 (m_(f"f(x)={C * a}\\cdot {a}^x"), "toma como valor inicial el punto con $x=1$"), (m_(f"f(x)={a}x+{C}"), "usa un modelo lineal")])
    return SM("05", f"Los puntos marcados pertenecen a la gráfica de $f(x)=C\\cdot a^x$. ¿Cuál es la expresión de $f$?\\\\{fig}", c, d, "A", "Modelar")


def fe_vida(r, F):
    T0 = r.choice([2, 3, 5])
    M0 = r.choice([80, 160])
    p = A.Plano((0, 4 * T0), (0, M0 + M0 // 8), ancho=4.6, alto=4.0, paso=(T0 if T0 > 2 else 1, M0 // 8), marcas=(T0, M0 // 4),
                titulos=("Tiempo (años)", "Masa (g)"))
    p.curva(lambda t: M0 * 0.5 ** (t / T0), dom=(0, 4 * T0))
    for j in range(4):
        p.punto(j * T0, M0 / 2 ** j, color="azul")
    fig = F(p.figura())
    d = [(m_(str(2 * T0)) + " años", "busca cuándo queda la cuarta parte"), (m_(str(M0 // 2)) + " años", "da la masa en vez del tiempo"),
         (m_(str(T0 + 1)) + " años", "lee mal la escala")]
    return SM("07", f"El gráfico muestra la masa de una sustancia radiactiva según el tiempo. ¿Cuál es su vida media (el tiempo en que la masa se reduce a la mitad)?\\\\{fig}",
              m_(str(T0)) + " años", d, "M", "Modelar")


def fe_duplica(r, F):
    T0 = r.choice([2, 3, 4])
    N0 = r.choice([100, 200])
    p = A.Plano((0, 3 * T0), (0, N0 * 9), ancho=4.6, alto=4.0, paso=(1, N0), marcas=(T0, N0 * 2), titulos=("Tiempo (h)", "Bacterias"))
    p.curva(lambda t: N0 * 2 ** (t / T0), dom=(0, 3 * T0))
    for j in range(4):
        p.punto(j * T0, N0 * 2 ** j, color="azul")
    fig = F(p.figura())
    c = m_(f"N(t)={N0}\\cdot 2^{{t/{T0}}}")
    d = tres(c, [(m_(f"N(t)={N0}\\cdot 2^{{{T0}t}}"), "multiplica por el tiempo de duplicación en vez de dividir"), (m_(f"N(t)={N0}\\cdot {T0}^t"), "usa el tiempo de duplicación como base"),
                 (m_(f"N(t)={N0}+{N0}t"), "usa un modelo lineal")])
    return SM("07", f"El gráfico muestra la cantidad de bacterias de un cultivo según el tiempo. ¿Qué función modela la situación?\\\\{fig}", c, d, "A", "Modelar")


def de_fexp(r, F):
    b = r.choice([Q(2), Q(3), Q(1, 2)])
    k = Q(r.choice([-3, -2, -1, 1, 2]))
    pts = [(0, float(1 + k)), (1 if b > 1 else -1, float((b if b > 1 else 1 / b) + k))]
    p = g_exp(b, k=k, xr=(-4, 4), puntos=pts)
    fig = F(p.figura())
    rec = intervalo(k, None, False)
    e = (f"La gráfica corresponde a $f(x)=a^x+k$; los puntos marcados pertenecen a ella.\\\\{fig}\\\\ a) Escribe la ecuación de la asíntota y el valor de $k$. "
         f"\\\\ b) ¿En qué punto corta al eje $Y$? \\\\ c) Calcula $a$ y escribe la expresión de $f$. \\\\ d) Escribe el recorrido y di si es creciente o decreciente.")
    s = (f"a) $\\ro{{y={T(k)}}}$, $k={T(k)}$. b) $\\ro{{{P(0, 1 + k)}}}$. c) $a=\\ro{{{T(b)}}}$; $\\ro{{f(x)={fe_base(b)}^x{'+' if k > 0 else '-'}{T(abs(k))}}}$. "
         f"d) $\\ro{{{rec}}}$; \\ro{{{'creciente' if b > 1 else 'decreciente'}}}.")
    return "03", "M" if b > 1 else "A", e, s, "Lee la asíntota y los puntos marcados en la gráfica."


def de_vida(r, F):
    T0 = r.choice([2, 3, 4, 5])
    M0 = r.choice([80, 160, 320])
    p = A.Plano((0, 4 * T0), (0, M0 + M0 // 8), ancho=4.6, alto=4.0, paso=(1, M0 // 8), marcas=(T0, M0 // 4), titulos=("Tiempo (años)", "Masa (g)"))
    p.curva(lambda t: M0 * 0.5 ** (t / T0), dom=(0, 4 * T0))
    for j in range(4):
        p.punto(j * T0, M0 / 2 ** j, color="azul")
    fig = F(p.figura())
    t = r.choice([5, 6]) * T0
    e = (f"El gráfico muestra la masa de una sustancia radiactiva.\\\\{fig}\\\\ a) ¿Cuál es la masa inicial? \\\\ b) ¿Cuál es la vida media? \\\\ c) Escribe la función "
         f"$M(t)$. \\\\ d) ¿Qué masa quedará a los ${t}$ años?")
    mt = Q(M0, 2 ** (t // T0))
    s = (f"a) $\\ro{{{M0}}}$ g. b) $\\ro{{{T0}}}$ años. c) $\\ro{{M(t)={M0}\\cdot \\left(\\dfrac{{1}}{{2}}\\right)^{{t/{T0}}}}}$. d) $M({t})={M0}\\cdot "
         f"\\left(\\dfrac{{1}}{{2}}\\right)^{{{t // T0}}}=\\ro{{{T(mt) if mt.denominator == 1 else dec(mt)}}}$ g.")
    return "07", "M", e, s, "Busca en el gráfico cuánto tarda la masa en reducirse a la mitad."


contenido("3M-ALG-FEXP", "contenido/algebra/3M/funcion_exponencial",
          sm=[(fe_funcion, 3), (fe_asintota, 1), (fe_panel, 2), (fe_k, 1), (fe_h, 2), (fe_ecuacion, 2), (fe_modelo, 2), (fe_vida, 1), (fe_duplica, 1)],
          des={de_fexp: 4, de_vida: 3},
          secciones=[("Leer la gráfica de una función exponencial", "Lee la asíntota y los puntos marcados en la gráfica.", "03", "representacion", ["de_fexp"]),
                     ("Vida media en un gráfico", "Busca en el gráfico cuánto tarda la masa en reducirse a la mitad.", "07", "problema_rutinario", ["de_vida"])],
          existentes=[(f"3M-ALG-FEXP-E{k:03d}", ex_auto) for k in list(range(83, 91)) + list(range(93, 101))])


# ================================================================== 3M-ALG-LOG · Función logarítmica
def lb(b):
    return f"\\log_{{{T(b)}}}" if Q(b).denominator == 1 else f"\\log_{{\\frac{{{Q(b).numerator}}}{{{Q(b).denominator}}}}}"


def g_log(b, h=0, k=0, xr=None, yr=(-3, 3), puntos=(), ancho=4.4):
    xr = xr or (math.floor(min(h, 0)) - 1, math.floor(h) + 9)
    f = lambda x: math.log(x - h, float(b)) + k if x > h else None
    p = g_fun(f, xr, yr, ancho=ancho, paso=(1, 1), marcas=(2 if xr[1] - xr[0] > 10 else 1, 1), puntos=puntos)
    p.asintota(x=float(h))
    return p


def lo_funcion(r, F):
    b = r.choice([Q(2), Q(3), Q(1, 2)])
    if b > 1:
        pts = [(1, 0), (float(b), 1), (float(b * b), 2)]
    else:
        pts = [(1, 0), (2, -1), (4, -2)]
    fig = F(g_log(b, xr=(-1, 10), yr=(-3, 3), puntos=pts).figura())
    B = b if b > 1 else 1 / b
    c = m_(f"f(x)={lb(b)}x")
    d = tres(c, [(m_(f"f(x)={lb(1 / b)}x"), "confunde la función creciente con la decreciente"), (m_(f"f(x)={fe_base(b)}^x"), "confunde el logaritmo con la exponencial"),
                 (m_(f"f(x)={lb(B + 1)}x"), "lee mal el punto donde $f(x)=1$"), (m_(f"f(x)=\\log x"), "supone base $10$")])
    return SM("02", f"Los puntos marcados pertenecen a la gráfica de una función logarítmica. ¿Cuál es su expresión?\\\\{fig}", c, d, "B")


def lo_inversa(r, F):
    b = r.choice([2, 3])
    p = A.Plano((-3, 8), (-3, 8), ancho=4.4)
    p.curva(lambda x: x, color="gris", grosor=0.6, punteada=True, nombre="$y=x$")
    p.curva(lambda x: b ** x, nombre=f"$f(x)={b}^x$")
    p.curva(lambda x: math.log(x, b) if x > 0 else None, color="rojo", nombre="$g$")
    fig = F(p.figura())
    c = m_(f"g(x)=\\log_{{{b}}}x")
    d = tres(c, [(m_(f"g(x)=\\log_{{x}}{b}"), "intercambia la base y el argumento"), (m_(f"g(x)={b}^{{-x}}"), "refleja respecto del eje $Y$"),
                 (m_(f"g(x)=-{b}^x"), "refleja respecto del eje $X$")])
    return SM("02", f"La curva $g$ es la reflexión de $f$ respecto de la recta $y=x$. ¿Cuál es la expresión de $g$?\\\\{fig}", c, d, "M")


def lo_asintota(r, F):
    h = Q(r.choice([-3, -2, -1, 1, 2, 3]))
    fig = F(g_log(Q(2), h=h, puntos=[(float(h + 1), 0), (float(h + 2), 1)]).figura())
    d = tres(m_(f"x={T(h)}"), [(m_(f"y={T(h)}"), "confunde la asíntota vertical con una horizontal"), (m_("x=0"), "da la asíntota de la función básica"),
                               (m_(f"x={T(h + 1)}"), "da el corte con el eje $X$")])
    return SM("06", f"¿Cuál es la ecuación de la asíntota de la función logarítmica representada?\\\\{fig}", m_(f"x={T(h)}"), d, "B")


def lo_dominio(r, F):
    h = Q(r.choice([-3, -2, -1, 1, 2, 3]))
    fig = F(g_log(Q(2), h=h).figura())
    c = m_(intervalo(h, None, False))
    d = tres(c, [(m_(intervalo(h, None, True)), "incluye el valor de la asíntota"), (m_(intervalo(0, None, False)), "usa el dominio de la función básica"),
                 (m_("\\mathbb{R}"), "da el recorrido en vez del dominio"), (m_(intervalo(None, h, cb=False)), "toma el lado equivocado")])
    return SM("06", f"¿Cuál es el dominio de la función logarítmica representada?\\\\{fig}", c, d, "M")


def lo_cero(r, F):
    h = Q(r.choice([-2, -1, 0, 1, 2]))
    k = Q(r.choice([-1, -2]))
    cero = h + 2 ** (-k)
    fig = F(g_log(Q(2), h=h, k=k).figura())
    d = tres(m_(P(cero, 0)), [(m_(P(0, cero)), "invierte las coordenadas"), (m_(P(h + 1, 0)), "usa el corte de la función básica trasladada"),
                              (m_(P(h, 0)), "da el pie de la asíntota"), (m_(P(cero + 1, 0)), "lee mal la escala")])
    return SM("06", f"¿En qué punto corta la gráfica al eje $X$?\\\\{fig}", m_(P(cero, 0)), d, "M")


def lo_transf(r, F):
    h = Q(r.choice([-2, -1, 1, 2, 3]))
    k = Q(r.choice([-2, -1, 1, 2]))
    fig = F(g_log(Q(2), h=h, k=k, yr=(-4, 4), puntos=[(float(h + 1), float(k)), (float(h + 2), float(k + 1))]).figura())
    def ff(hh, kk):
        return f"f(x)=\\log_{{2}}({ex_pot(hh)}){'+' if kk > 0 else '-'}{T(abs(kk))}"
    c = m_(ff(h, k))
    d = tres(c, [(m_(ff(-h, k)), "se equivoca en el sentido de la traslación horizontal"), (m_(ff(h, -k)), "se equivoca en el sentido de la traslación vertical"),
                 (m_(ff(k, h)), "intercambia las traslaciones")])
    return SM("05", f"La gráfica es una traslación de $y=\\log_2 x$ y pasa por los puntos marcados. ¿Cuál es su expresión?\\\\{fig}", c, d, "M")


def lo_panel(r, F):
    h = r.choice([-2, 2])
    pl = []
    for f, e, hh in [(lambda x: math.log2(x - h) if x > h else None, None, h), (lambda x: math.log2(x + h) if x > -h else None, "traslada en el sentido contrario", -h),
                     (lambda x: math.log2(x) + h if x > 0 else None, "traslada verticalmente", 0),
                     (lambda x: -math.log2(x - h) if x > h else None, "refleja respecto del eje $X$", h)]:
        q = mini((-4, 5), (-3, 3))
        q.curva(f)
        q.asintota(x=hh)
        pl.append((q, e))
    return paneles_sm(r, F, "05", f"¿Cuál de los gráficos corresponde a $f(x)=\\log_2({ex_pot(Q(h))})$?", pl, "M")


def lo_ecuacion(r, F):
    caso = r.choice(["a", "b"])
    p = A.Plano((-1, 6), (-3, 4), ancho=4.4)
    p.curva(lambda x: math.log2(x) if x > 0 else None, nombre="$y=\\log_2 x$")
    if caso == "a":
        p.curva(lambda x: 3 - x, color="rojo", nombre="$y=3-x$")
        c, q = "$x=2$", "¿Cuál es la solución de la ecuación $\\log_2 x=3-x$?"
        d = [("$x=1$", "da la ordenada del punto de corte"), ("$x=3$", "da el corte de la recta con el eje $X$"), ("$x=0$", "cree que se cortan en el origen")]
    else:
        p.curva(lambda x: x - 1, color="rojo", nombre="$y=x-1$")
        c, q = "$x=1$ y $x=2$", "¿Cuáles son las soluciones de la ecuación $\\log_2 x=x-1$?"
        d = [("$x=2$", "ve solo uno de los puntos de corte"), ("$x=0$ y $x=1$", "da las ordenadas de los cortes"), ("$x=1$", "ve solo uno de los puntos de corte")]
    fig = F(p.figura())
    return SM("07", f"Usa el gráfico para responder. {q}\\\\{fig}", c, d, "A")


def lo_valor(r, F):
    b = r.choice([2, 3])
    v = r.choice([b * b, b ** 3] if b == 2 else [b * b])
    p = g_log(Q(b), xr=(-1, 10), yr=(-3, 4))
    fig = F(p.figura())
    s = round(math.log(v, b))
    d = tres(m_(str(s)), [(m_(str(v)), "da el argumento en vez del logaritmo"), (m_(str(v // b)), "divide por la base"), (m_(str(s + 1)), "lee mal la gráfica"),
                          (m_(str(b)), "da la base")])
    return SM("01", f"La gráfica corresponde a $f(x)=\\log_{{{b}}}x$. Según la gráfica, ¿cuál es el valor de $\\log_{{{b}}}{v}$?\\\\{fig}", m_(str(s)), d, "B")


def de_log(r, F):
    h = Q(r.choice([-2, -1, 1, 2]))
    k = Q(r.choice([-1, 1, 2]))
    fig = F(g_log(Q(2), h=h, k=k, yr=(-3, 5), puntos=[(float(h + 1), float(k)), (float(h + 2), float(k + 1))]).figura())
    cero = h + Q(2) ** (-k)
    e = (f"La gráfica corresponde a $f(x)=\\log_2(x-h)+k$; los puntos marcados pertenecen a ella.\\\\{fig}\\\\ a) Escribe la ecuación de la asíntota y el dominio. "
         f"\\\\ b) Calcula $h$ y $k$, y escribe la expresión de $f$. \\\\ c) Calcula el punto donde la gráfica corta al eje $X$. \\\\ d) ¿Es creciente o decreciente?")
    s = (f"a) $\\ro{{x={T(h)}}}$; dominio $\\ro{{{intervalo(h, None, False)}}}$. b) $h={T(h)}$, $k={T(k)}$: $\\ro{{f(x)=\\log_2({ex_pot(h)}){'+' if k > 0 else '-'}{T(abs(k))}}}$. "
         f"c) $\\log_2({ex_pot(h)})={T(-k)}\\Rightarrow x={T(h)}+2^{{{T(-k)}}}$: $\\ro{{{P(cero, 0)}}}$. d) \\ro{{Creciente}}.")
    return "06", "A", e, s, "Lee la asíntota y los puntos marcados en la gráfica."


contenido("3M-ALG-LOG", "contenido/algebra/3M/funcion_logaritmica",
          sm=[(lo_valor, 1), (lo_funcion, 3), (lo_inversa, 1), (lo_transf, 2), (lo_panel, 1), (lo_asintota, 1), (lo_dominio, 1), (lo_cero, 1), (lo_ecuacion, 2)],
          des={de_log: 4},
          secciones=[("Leer la gráfica de una función logarítmica", "Lee la asíntota y los puntos marcados en la gráfica.", "06", "representacion", ["de_log"])],
          existentes=[(f"3M-ALG-LOG-E{k:03d}", ex_auto) for k in list(range(97, 105)) + list(range(136, 144)) + [197, 198, 217]])


# ================================================================== 4M-ALG-POT · Funciones potencia
def pot_tex(a, n, h=0, k=0):
    a = Q(a)
    base = "x" if h == 0 else f"({ex_pot(h)})"
    s = ("" if a == 1 else "-" if a == -1 else T(a)) + (base if n == 1 else f"{base}^{{{n}}}")
    if k:
        s += ("+" if k > 0 else "-") + T(abs(k))
    return f"f(x)={s}"


def fpot(a, n, h=0, k=0):
    def f(x):
        if n < 0 and abs(x - h) < 1e-9:
            return None
        return float(a) * (x - h) ** n + float(k)
    return f


def po_panel(r, F):
    n = r.choice([3, 4])
    if n == 3:
        ops = [(fpot(1, 3), None), (fpot(1, 2), "confunde exponente impar con par"), (fpot(-1, 3), "refleja respecto del eje $X$"),
               (fpot(1, -1), "confunde con exponente negativo")]
        sub = "03"
    else:
        ops = [(fpot(1, 4), None), (fpot(1, 3), "confunde exponente par con impar"), (fpot(-1, 4), "refleja respecto del eje $X$"),
               (fpot(1, -2), "confunde con exponente negativo")]
        sub = "02"
    pl = []
    for f, e in ops:
        q = mini((-3, 3), (-3, 3))
        q.curva(f)
        pl.append((q, e))
    return paneles_sm(r, F, sub, f"¿Cuál de los gráficos corresponde a $f(x)=x^{n}$?", pl, "B")


def po_negativo(r, F):
    n = r.choice([-1, -2])
    a = r.choice([1, -1])
    p = A.Plano((-4, 4), (-4, 4), ancho=4.2)
    p.curva(fpot(a, n))
    p.asintota(x=0)
    fig = F(p.figura())
    c = m_(pot_tex(a, n))
    otro = -3 - n
    d = tres(c, [(m_(pot_tex(a, otro)), "confunde exponente par con impar"), (m_(pot_tex(-a, n)), "se equivoca en el signo del coeficiente"),
                 (m_(pot_tex(a, -n)), "olvida que el exponente es negativo")])
    return SM("04", f"¿Cuál es la expresión de la función potencia representada?\\\\{fig}", c, d, "B" if a == 1 else "M")


def po_a(r, F):
    n = r.choice([2, 3])
    a = r.choice([Q(2), Q(3), Q(-2), Q(1, 2), Q(-1)])
    xa = 2 if a.denominator == 2 else 1
    p = A.Plano((-4, 4), (-5, 5), ancho=4.2)
    p.curva(lambda x: x ** n, color="gris", punteada=True, grosor=0.9, nombre=f"$y=x^{n}$")
    p.curva(fpot(a, n), nombre="$f$")
    p.punto(xa, float(a * xa ** n))
    fig = F(p.figura())
    c = m_(f"a={T(a)}")
    d = tres(c, [(m_(f"a={T(1 / a)}"), "confunde estiramiento con compresión"), (m_(f"a={T(-a)}"), "se equivoca en el signo"),
                 (m_(f"a={T(a * xa ** n)}") if xa != 1 else m_(f"a={T(a + 1)}"), "lee el valor de $f$ en el punto sin dividir"), (m_(f"a={T(a * 2)}"), "lee mal el punto")])
    return SM("05", f"La gráfica de $f(x)=ax^{n}$ pasa por el punto marcado. ¿Cuál es el valor de $a$?\\\\{fig}", c, d, "B" if xa == 1 else "M")


def po_traslacion(r, F):
    n = r.choice([2, 3])
    h, k = Q(r.choice([-2, -1, 1, 2])), Q(r.choice([-2, -1, 1, 2]))
    p = A.Plano((-4, 4), (-4, 4), ancho=4.2)
    p.curva(fpot(1, n, h, k))
    p.punto(float(h), float(k))
    fig = F(p.figura())
    c = m_(pot_tex(1, n, h, k))
    d = tres(c, [(m_(pot_tex(1, n, -h, k)), "se equivoca en el sentido de la traslación horizontal"), (m_(pot_tex(1, n, h, -k)), "se equivoca en el sentido de la traslación vertical"),
                 (m_(pot_tex(1, n, k, h)), "intercambia las traslaciones")])
    return SM("07", f"La gráfica es una traslación de $y=x^{n}$; el punto marcado es su {'vértice' if n == 2 else 'centro'}. ¿Cuál es su expresión?\\\\{fig}", c, d, "M")


def po_simetria(r, F):
    n = r.choice([4, 3, -1, -2])
    p = A.Plano((-3, 3), (-4, 4), ancho=4.0)
    p.curva(fpot(1, n))
    if n < 0:
        p.asintota(x=0)
    fig = F(p.figura())
    PAR = "Es simétrica respecto del eje $Y$ (función par)."
    IMP = "Es simétrica respecto del origen (función impar)."
    CRE = "Es creciente en todo su dominio."
    REC = "Su recorrido es $\\mathbb{R}$."
    c = PAR if n % 2 == 0 else IMP
    if n == 3:
        c = r.choice([IMP, CRE])
    malas = {PAR: "confunde la simetría de las potencias pares e impares", IMP: "confunde la simetría de las potencias pares e impares",
             CRE: "no mira la monotonía en cada parte del dominio", REC: "no ve los valores que la función no alcanza"}
    d = [(t, e) for t, e in malas.items() if t != c and not (n == 3 and t in (IMP, CRE, REC))][:3]
    if n == 3:
        d = [(PAR, malas[PAR]), ("Tiene una asíntota vertical en $x=0$.", "confunde con la potencia de exponente negativo"),
             ("Su recorrido es $\\left[0,+\\infty\\right[$.", "confunde con una potencia de exponente par")]
    return SM("06", f"¿Qué característica tiene la función potencia representada?\\\\{fig}", c, d, "M", "Argumentar")


def po_comparar(r, F):
    p = A.Plano((-2, 2), (-1, 3), ancho=4.4, paso=(0.5, 0.5), marcas=(1, 1))
    p.curva(lambda x: x ** 2, nombre="$f$")
    p.curva(lambda x: x ** 4, color="rojo", nombre="$g$")
    fig = F(p.figura())
    c = "$f(x)=x^2$ y $g(x)=x^4$, porque entre $-1$ y $1$ la potencia de exponente mayor queda más cerca del eje $X$."
    d = [("$f(x)=x^4$ y $g(x)=x^2$, porque $x^4$ crece más rápido.", "no distingue lo que pasa entre $-1$ y $1$"),
         ("$f(x)=x^2$ y $g(x)=x^3$, porque $g$ es más plana cerca del origen.", "no ve que $g$ es simétrica respecto del eje $Y$"),
         ("No se puede saber, porque las dos pasan por $(1,1)$.", "no compara las gráficas entre $-1$ y $1$")]
    return SM("02", f"El gráfico muestra $f(x)=x^2$ y $g(x)=x^4$, pero no se sabe cuál es cuál. ¿Qué afirmación es correcta?\\\\{fig}", c, d, "A", "Argumentar")


def po_modelo(r, F):
    caso = r.choice(["area", "vol"])
    if caso == "area":
        p = A.Plano((0, 7), (0, 40), ancho=4.4, alto=4.0, paso=(1, 4), marcas=(1, 8), titulos=("Lado (cm)", "Área (cm$^2$)"))
        p.curva(lambda x: x * x, dom=(0, 6.3))
        A0 = r.choice([16, 25, 36])
        L = math.isqrt(A0)
        p.punto(L, A0, color="azul")
        q = f"¿Cuánto mide el lado de un cuadrado de área ${A0}$ cm$^2$?"
        d = [(m_(str(A0 // 2)) + " cm", "divide el área por $2$"), (m_(str(A0 // 4)) + " cm", "divide el área por $4$ (confunde con el perímetro)"),
             (m_(str(L + 1)) + " cm", "lee mal la escala")]
        ctx = "el área de un cuadrado según la medida de su lado"
    else:
        p = A.Plano((0, 4), (0, 30), ancho=4.4, alto=4.0, paso=(0.5, 2), marcas=(1, 4), titulos=("Arista (cm)", "Volumen (cm$^3$)"))
        p.curva(lambda x: x ** 3, dom=(0, 3.1))
        A0 = r.choice([8, 27])
        L = round(A0 ** (1 / 3))
        p.punto(L, A0, color="azul")
        q = f"¿Cuánto mide la arista de un cubo de volumen ${A0}$ cm$^3$?"
        d = [(m_(str(A0 // 3 if A0 % 3 == 0 else A0 // 2)) + " cm", "divide el volumen en vez de extraer la raíz cúbica"),
             (m_(f"\\sqrt{{{A0}}}") + " cm", "extrae la raíz cuadrada"), (m_(str(L + 1)) + " cm", "lee mal la escala")]
        ctx = "el volumen de un cubo según la medida de su arista"
    fig = F(p.figura())
    return SM("08", f"El gráfico muestra {ctx}. {q}\\\\{fig}", m_(str(L)) + " cm", d, "M", "Modelar")


def de_pot(r, F):
    n = r.choice([2, 3, -1])
    a = Q(r.choice([1, -1, 2]))
    h, k = Q(r.choice([-2, -1, 1, 2])), Q(r.choice([-2, -1, 1, 2]))
    p = A.Plano((-5, 5), (-5, 5), ancho=4.6)
    p.curva(fpot(a, n, h, k))
    if n < 0:
        p.asintota(x=float(h)); p.asintota(y=float(k))
        p.punto(float(h + 1), float(a + k))
    else:
        p.punto(float(h), float(k)); p.punto(float(h + 1), float(a + k))
    fig = F(p.figura())
    if n < 0:
        e = (f"La gráfica corresponde a $f(x)=a(x-h)^{{-1}}+k$; el punto marcado pertenece a ella.\\\\{fig}\\\\ a) Escribe las ecuaciones de las asíntotas. "
             f"\\\\ b) Calcula $h$, $k$ y $a$, y escribe la expresión de $f$. \\\\ c) Escribe el dominio y el recorrido.")
        s = (f"a) $\\ro{{x={T(h)}}}$ y $\\ro{{y={T(k)}}}$. b) $\\ro{{{pot_tex(a, -1, h, k)}}}$. c) Dominio $\\ro{{\\mathbb{{R}}-\\{{{T(h)}\\}}}}$; "
             f"recorrido $\\ro{{\\mathbb{{R}}-\\{{{T(k)}\\}}}}$.")
    else:
        clave = "vértice" if n == 2 else "centro"
        e = (f"La gráfica corresponde a $f(x)=a(x-h)^{n}+k$; los puntos marcados son su {clave} y otro punto.\\\\{fig}\\\\ a) Escribe las coordenadas del {clave}. "
             f"\\\\ b) Calcula $a$ y escribe la expresión de $f$. \\\\ c) Describe las transformaciones respecto de $y=x^{n}$.")
        mov = []
        mov.append(f"{T(abs(h))} {'a la derecha' if h > 0 else 'a la izquierda'}")
        mov.append(f"{T(abs(k))} {'hacia arriba' if k > 0 else 'hacia abajo'}")
        if a == -1:
            mov.append("reflexión respecto del eje $X$")
        if a == 2:
            mov.append("estiramiento vertical por $2$")
        s = f"a) $\\ro{{{P(h, k)}}}$. b) $a=\\ro{{{T(a)}}}$: $\\ro{{{pot_tex(a, n, h, k)}}}$. c) \\ro{{{', '.join(mov)}}}."
    return "07", "A" if n < 0 or a != 1 else "M", e, s, "Lee el punto clave y las asíntotas en la gráfica."


contenido("4M-ALG-POT", "contenido/algebra/4M/funcion_potencia",
          sm=[(po_panel, 2), (po_comparar, 1), (po_negativo, 2), (po_a, 2), (po_simetria, 2), (po_traslacion, 2), (po_modelo, 2)],
          des={de_pot: 4},
          secciones=[("Leer la gráfica de una función potencia", "Lee el punto clave y las asíntotas en la gráfica.", "07", "representacion", ["de_pot"])],
          existentes=[(f"4M-ALG-POT-E{k:03d}", ex_auto) for k in list(range(19, 27)) + list(range(31, 39)) + list(range(43, 51)) + list(range(73, 81))]
          + [(f"4M-ALG-POT-E{k:03d}", ex_base) for k in range(55, 63)])


# ================================================================== armado
def cargar(carpeta, n):
    return json.load(open(os.path.join(RAIZ, carpeta, n), encoding="utf-8"))


def guardar(carpeta, n, d):
    with open(os.path.join(RAIZ, carpeta, n), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


MARCA_SOL = re.compile(r" Gráfica:\\\\\[\[fig:[A-Z0-9]+-[A-Z]+-[A-Z]+-H\d+\]\]$")


def orden_subtemas(cod):
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "algebra.json"), encoding="utf-8"))
    c = next(c for c in cat["contenidos"] if c["id"] == cod)
    return {s["id"]: k for k, s in enumerate(c["subtemas"])}


def armar(cod, cfg):
    r = random.Random(cfg["semilla"])
    F = Reg(cod)
    carpeta = cfg["carpeta"]
    # ---- ítems
    di = cargar(carpeta, "items.json")
    base = [i for i in di["items"] if i.get("origen") != ORIGEN]
    nsm = max(int(mm.group(1)) for i in base if (mm := re.search(r"-SM(\d+)$", i["id"])))
    vistos = {i["enunciado"] for i in base}
    nuevos = []
    for gen, cuantos in cfg["sm"]:
        hechos = 0
        for _ in range(400):
            if hechos == cuantos:
                break
            g = gen(r, F)
            if not g or g.get("huella", g["enun"]) in vistos:
                continue
            vistos.add(g.get("huella", g["enun"]))
            hechos += 1
            nuevos.append(g)
        assert hechos == cuantos, (cod, gen.__name__)
    assert nsm + len(nuevos) <= 99, "los ids SM tienen dos dígitos"
    orden = orden_subtemas(cod)
    nuevos.sort(key=lambda g: (orden[f"{cod}-{g['sub']}"], "BMA".index(g["dif"])))  # ids nuevos en el orden del banco
    # claves: cada ítem nuevo toma la letra menos usada hasta ahora en el banco (empates al azar), para que A, B, C y D
    # queden parejas en todo el banco de selección múltiple
    usadas = {L: sum(1 for i in base if i["tipo"] == "seleccion_multiple" and i["clave"] == L) for L in "ABCD"}
    out = []
    for k, g in enumerate(nuevos):
        menor = min(usadas.values())
        clave = r.choice([L for L in "ABCD" if usadas[L] == menor])
        usadas[clave] += 1
        if g.get("romanos"):  # alternativas I a IV en orden: el gráfico correcto se dibuja en la posición de la clave
            armar_paneles(g, r, F, clave)
            alts = ROM[:]
            errs = g["errs"]
        else:
            pos = "ABCD".index(clave)
            alts = [a for a, _ in g["d"]]
            es = [e for _, e in g["d"]]
            alts.insert(pos, g["c"])
            es.insert(pos, None)
            errs = {"ABCD"[i]: e for i, e in enumerate(es) if e}
        out.append({"id": f"{cod}-SM{nsm + k + 1:02d}", "subtema": f"{cod}-{g['sub']}", "tipo": "seleccion_multiple", "dificultad": g["dif"],
                    "enunciado": g["enun"], "alternativas": alts, "clave": clave, "errores": errs, "habilidad": g["hab"],
                    "habilidad_verificada": False, "verificado": True, "origen": ORIGEN})
    # orden del banco de ítems (pedido del docente): por tipo, por subtema en el orden de la ficha y de B a A;
    # dentro de eso, primero los que ya estaban. Los ids no cambian (el PDF numera por posición).
    tipos = {"seleccion_multiple": 0, "verdadero_falso": 1, "terminos_pareados": 2}
    todos = base + out
    pos = {i["id"]: k for k, i in enumerate(todos)}
    todos.sort(key=lambda i: (tipos.get(i["tipo"], 9), orden.get(i["subtema"], 99), "BMA".index(i.get("dificultad", "M")),
                              i.get("origen") == ORIGEN, pos[i["id"]]))
    di["items"] = todos
    guardar(carpeta, "items.json", di)

    # ---- ejercicios nuevos
    de = cargar(carpeta, "ejercicios.json")
    ej = [e for e in de["ejercicios"] if e.get("origen") != ORIGEN]
    secs = [s for s in de["banco"]["secciones"] if s.get("origen") != ORIGEN]
    n_id = max(800, max(int(e["id"][-3:]) for e in ej))
    n_sec = max(s["n"] for s in secs)
    gens = {f.__name__: (f, c) for f, c in cfg["des"].items()}
    vistos = {e["enunciado"] for e in ej}
    agregados = []
    for t, ins, sub, act, nombres in cfg["secciones"]:
        n_sec += 1
        secs.append({"n": n_sec, "titulo": t, "instruccion": ins, "columnas": 1, "columnas_solucion": 1, "nota": "",
                     "subtema": f"{cod}-{sub}", "actividad": act, "origen": ORIGEN})
        for nombre in nombres:
            f, cuantos = gens[nombre]
            hechos = 0
            for _ in range(400):
                if hechos == cuantos:
                    break
                x = f(r, F)
                if not x or x[2] in vistos:
                    continue
                s_, dif, enun, sol, instr = x
                enun, sol = TRAS_FIG.sub("]]", enun), TRAS_FIG.sub("]]", sol)
                assert s_ == sub, (nombre, s_, sub)
                vistos.add(enun)
                hechos += 1
                n_id += 1
                agregados.append({"id": f"{cod}-E{n_id:03d}", "subtema": f"{cod}-{sub}", "actividad": act, "dificultad": dif,
                                  "instruccion": instr, "instruccion_original": instr, "enunciado": enun, "solucion": sol,
                                  "verificado": True, "seccion": n_sec,
                                  "habilidad": {"problema_rutinario": "Modelar", "representacion": "Representar"}.get(act, "Resolver problemas"),
                                  "habilidad_verificada": False, "origen": ORIGEN})
            assert hechos == cuantos, (cod, nombre)

    # ---- gráfica en la solución de ejercicios existentes
    tocados = []
    por_id = {e["id"]: e for e in ej}
    for e in ej:
        e["solucion"] = MARCA_SOL.sub("", e["solucion"])
    for id_, dibujar in cfg["existentes"]:
        e = por_id[id_]
        p = dibujar(e)
        e["solucion"] = e["solucion"].rstrip() + f" Gráfica:\\\\{F(p.figura())}"
        tocados.append(id_)
    # orden del banco: secciones agrupadas por subtema (orden de la ficha): primero las de la ficha, luego la ampliación
    # y luego las de gráficas. Los números de sección no cambian (las aprobaciones los usan); el PDF numera por posición.
    rango = {None: 0, "ampliacion": 1, ORIGEN: 2}
    secs.sort(key=lambda s_: (orden.get(s_["subtema"], 99), rango.get(s_.get("origen"), 1), s_["n"]))
    lugar = {s_["n"]: k for k, s_ in enumerate(secs)}
    todos = ej + agregados
    pos = {e["id"]: k for k, e in enumerate(todos)}
    todos.sort(key=lambda e: (lugar[e["seccion"]], "BMA".index(e["dificultad"]) if e.get("origen") == ORIGEN else 0, pos[e["id"]]))
    de["ejercicios"] = todos
    de["banco"]["secciones"] = secs
    guardar(carpeta, "ejercicios.json", de)
    nf = F.escribir()
    cd = {d: sum(1 for g in out if g["dificultad"] == d) for d in "BMA"}
    print(f"{cod}: +{len(out)} ítems con gráfica {cd} · +{len(agregados)} ejercicios en {len(cfg['secciones'])} secciones · "
          f"gráfica en {len(tocados)} soluciones existentes · {nf} figuras")
    return tocados


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    tocados = []
    for cod, cfg in CONTENIDOS.items():
        if solo and cod not in solo:
            continue
        tocados += armar(cod, cfg)
    with open(os.path.join(RAIZ, "salida", "graficos_existentes.txt") if os.path.isdir(os.path.join(RAIZ, "salida"))
              else os.devnull, "w") as fh:
        fh.write("\n".join(tocados))


if __name__ == "__main__":
    main()
