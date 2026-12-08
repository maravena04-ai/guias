"""Regla 30 · 4M-GEO-FTRIG (funciones seno y coseno): ejercicios y alternativas con formas nuevas (varias con gráfico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import alg_graficos as A  # noqa: E402
from figs import Figuras  # noqa: E402
from util import E, S, num  # noqa: E402

FIG = Figuras("4M-GEO-FTRIG")
SEN, COS = "\\operatorname{sen}", "\\cos"
VAL = {0: ("0", "1"), 30: ("\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}"), 45: ("\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}"),
       60: ("\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}"), 90: ("1", "0")}
NOT = [30, 45, 60, 120, 135, 150, 210, 225, 240, 300, 315, 330]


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


def pif(v):
    q = F(v).limit_denominator(6)
    if q == 0:
        return "0"
    n, d = q.numerator, q.denominator
    s = ("" if abs(n) == 1 else str(abs(n))) + "\\pi"
    s = s if d == 1 else f"\\frac{{{s}}}{{{d}}}"
    return ("-" if n < 0 else "") + s


def per(b):
    return pif(float(F(2) / F(b))).replace("\\frac", "\\dfrac")


def fun(a, b=1, d=0, fn="sen", var="x"):
    F_ = SEN if fn == "sen" else COS
    sa = "" if a == 1 else "-" if a == -1 else num(a)
    b = F(b)
    arg = f" {var}" if b == 1 else (f"({b.numerator}{var})" if b.denominator == 1 else f"\\left(\\dfrac{{{var}}}{{{b.denominator}}}\\right)")
    sd = "" if d == 0 else (f"+{num(d)}" if d > 0 else f"-{num(-d)}")
    return f"{sa}{F_}{arg}{sd}"


def graf(a, b=1, d=0, fn="sen"):
    xmax = min(4, max(2, 2 / float(b)))
    hi, lo = d + abs(a), d - abs(a)
    y0, y1 = min(-1, math.floor(lo) - 1), max(1, math.ceil(hi) + 1)
    P = A.Plano((0, xmax), (y0, y1), ux=4.6 / xmax, uy=min(0.55, 3.2 / (y1 - y0)), paso=(0.25 if xmax <= 2 else 0.5, 1),
                marcas=(0.5 if xmax <= 2 else 1, 1 if y1 - y0 <= 8 else 2), xfmt=pif, xabajo=True)
    g = math.sin if fn == "sen" else math.cos
    P.curva(lambda t: a * g(float(b) * math.pi * t) + d, color="azul")
    return FIG(P.figura())


def cfg(r):
    return r.choice([1, 2, 3]), r.choice([1, 2, F(1, 2)]), r.choice([0, 1, 2, -1]), r.choice(["sen", "cos"])


# ================================================================== 01 · grados y radianes
def e1_arco(r):
    rr, g = r.randint(2, 10), r.choice([60, 90, 120, 180, 45])
    return E("Calcula la longitud del arco con $s=r\\cdot\\theta$ ($\\theta$ en radianes); deja el resultado con $\\pi$.",
             f"Radio ${rr}$ cm y ángulo central de ${g}^\\circ$.", f"$\\theta={rad(g)}$; $s={rr}\\cdot{rad(g)}=\\ro{{{rad(g * rr).replace(chr(92) + 'pi', chr(92) + 'pi')}}}$ cm.",
             "M", "Resolver problemas", "problema_rutinario")


def e1_vueltas(r):
    v = r.choice([2, 3, F(3, 2), F(5, 2), F(1, 4)])
    g = int(360 * v)
    return E("Expresa el giro en grados y en radianes.", f"${num(v) if F(v).denominator == 1 else chr(92) + 'dfrac{' + str(F(v).numerator) + '}{' + str(F(v).denominator) + '}'}$ vuelta(s)",
             f"${g}^\\circ$ y $\\ro{{{rad(g)}}}$ rad.", "B", "Resolver problemas")


def e1_decimal(r):
    g = r.choice([10, 20, 36, 72, 100, 150])
    return E("Expresa el ángulo en radianes con dos decimales.", f"Ángulo de ${g}^\\circ$, con $\\pi\\approx3{{,}}14$",
             f"${rad(g)}\\approx\\ro{{{num(round(g * 3.14 / 180, 2))}}}$ rad", "M")


def e1_reloj(r):
    h = r.choice([1, 2, 3, 4, 5])
    return E("Calcula el ángulo que barre el horario del reloj en el tiempo indicado, en grados y radianes.", f"${h}$ hora(s)",
             f"${30 * h}^\\circ=\\ro{{{rad(30 * h)}}}$ rad", "M", "Modelar", "problema_rutinario")


def e1_compara(r):
    g = r.choice([50, 60, 70, 80])
    gana = f"${g}^\\circ$" if g > 57 else "$1$ rad"
    return E("Decide qué ángulo es mayor y justifica convirtiendo a la misma unidad.", f"$1$ rad y ${g}^\\circ$",
             f"$1$ rad $\\approx57{{,}}3^\\circ$: es mayor \\ro{{{gana}}}.", "A", "Argumentar")


def s1_reloj(r):
    h = r.choice([1, 2, 4, 5])
    return S(f"¿Qué ángulo, en radianes, barre el horario de un reloj en ${h}$ hora(s)?", f"${rad(30 * h)}$",
             [(f"${rad(6 * h)}$", "usa los grados del minutero por minuto"), (f"${rad(15 * h)}$", "usa $180^\\circ$ por vuelta"), (f"${30 * h}\\pi$", "no divide por $180$")],
             f"Cada hora son $30^\\circ$: ${30 * h}^\\circ={rad(30 * h)}$.", "M", "Modelar")


def s1_arco(r):
    rr = r.randint(2, 9)
    return S(f"¿Cuál es la longitud del arco de una circunferencia de radio ${rr}$ cm que subtiende un ángulo de ${chr(92)}dfrac{{{chr(92)}pi}}{{2}}$ rad?",
             f"$\\dfrac{{{rr}\\pi}}{{2}}$ cm", [(f"${2 * rr}\\pi$ cm", "calcula el perímetro completo"), (f"${rr}\\pi$ cm", "usa media vuelta"),
                                                (f"$\\dfrac{{\\pi}}{{{2 * rr}}}$ cm", "divide por el radio")], "$s=r\\theta$.", "M")


def s1_vuelta(r):
    v = r.choice([2, 3, 4])
    return S(f"¿Cuántos radianes mide un giro de ${v}$ vueltas completas?", f"${2 * v}\\pi$",
             [(f"${v}\\pi$", "usa $\\pi$ por vuelta"), (f"${360 * v}\\pi$", "multiplica los grados por $\\pi$"), (f"${v * 90}$", "usa grados de un cuarto")],
             "Una vuelta es $2\\pi$.", "B")


def s1_decimal(r):
    return S("¿Cuál es el valor aproximado de $\\dfrac{\\pi}{3}$ radianes en grados?", "$60^\\circ$",
             [("$1{,}05^\\circ$", "calcula el número decimal sin convertir"), ("$120^\\circ$", "usa $\\pi=360^\\circ$"), ("$30^\\circ$", "divide por $6$")],
             "$\\dfrac{180^\\circ}{3}=60^\\circ$.", "B") if r.random() < 2 else None


# ================================================================== 02 · circunferencia unitaria
def e2_signo(r):
    g = r.choice(NOT)
    s, c = trig(g)
    return E("Indica los signos de las coordenadas del punto asociado al ángulo y justifica con el cuadrante.", f"Signos de $(\\cos\\theta;\\,{SEN}\\theta)$ para $\\theta={rad(g)}$",
             f"$\\cos\\theta{'<' if c.startswith('-') else '>'}0$ y ${SEN}\\theta{'<' if s.startswith('-') else '>'}0$ (cuadrante \\ro{{{['I', 'II', 'III', 'IV'][g // 90]}}}).", "B", "Representar")


def e2_simetrico(r):
    g = r.choice([30, 45, 60])
    s, c = trig(g)
    return E("Escribe las coordenadas del punto simétrico respecto del eje $y$ y el ángulo que le corresponde.", f"$P=\\left({c};\\,{s}\\right)$, asociado a ${rad(g)}$",
             f"$\\left({neg(c)};\\,{s}\\right)$, ángulo $\\ro{{{rad(180 - g)}}}$.", "M", "Representar")


def e2_completa(r):
    g = r.choice([30, 60, 120, 150, 210, 240, 300, 330])
    s, c = trig(g)
    return E("Usa la identidad $\\operatorname{sen}^2\\theta+\\cos^2\\theta=1$ para encontrar el valor que falta, considerando el cuadrante.",
             f"${SEN}\\theta={s}$ y $\\theta$ está en el cuadrante {['I', 'II', 'III', 'IV'][g // 90]}.", f"$\\cos\\theta=\\ro{{{c}}}$", "A", "Argumentar")


def e2_esta(r):
    a, b = r.choice([(F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(1, 2), F(1, 2)), (F(8, 17), F(15, 17))])
    esta = a * a + b * b == 1
    tx = lambda q: f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"  # noqa: E731
    return E("Decide si el punto pertenece a la circunferencia unitaria y justifica con un cálculo.", f"$\\left({tx(a)};\\,{tx(b)}\\right)$",
             f"${tx(a * a)}+{tx(b * b)}={tx(a * a + b * b) if a * a + b * b != 1 else '1'}$: \\ro{{{'sí pertenece' if esta else 'no pertenece'}}}.", "M", "Argumentar")


def e2_angulo(r):
    g = r.choice([90, 180, 270, 360])
    s, c = trig(g)
    return E("Escribe el ángulo entre $0$ (sin incluir) y $2\\pi$ (incluido) que corresponde al punto de la circunferencia unitaria.", f"$P=({c};\\,{s})$",
             f"$\\theta=\\ro{{{rad(g)}}}$", "B", "Representar")


def s2_signo(r):
    g = r.choice([120, 135, 150, 210, 225, 240, 300, 315, 330])
    s, c = trig(g)
    return S(f"El punto asociado a $\\theta={rad(g)}$ en la circunferencia unitaria, ¿qué signos tienen sus coordenadas $(\\cos\\theta;\\,\\operatorname{{sen}}\\theta)$?",
             f"$({'-' if c.startswith('-') else '+'};\\,{'-' if s.startswith('-') else '+'})$",
             [(f"$({'+' if c.startswith('-') else '-'};\\,{'-' if s.startswith('-') else '+'})$", "se equivoca en el signo del coseno"),
              (f"$({'-' if c.startswith('-') else '+'};\\,{'+' if s.startswith('-') else '-'})$", "se equivoca en el signo del seno"),
              (f"$({'+' if c.startswith('-') else '-'};\\,{'+' if s.startswith('-') else '-'})$", "invierte ambos signos")],
             f"El ángulo está en el cuadrante {['I', 'II', 'III', 'IV'][g // 90]}.", "M", "Representar")


def s2_identidad(r):
    g = r.choice([30, 60, 150, 210, 300])
    s, c = trig(g)
    return S(f"Si ${SEN}\\theta={s}$ y $\\theta$ está en el cuadrante {['I', 'II', 'III', 'IV'][g // 90]}, ¿cuánto vale $\\cos\\theta$?", f"${c}$",
             [(f"${neg(c)}$", "olvida el signo del cuadrante"), (f"${neg(s)}$" if neg(s) != c else "$1$", "cambia solo el signo del seno"), (f"${s}$" if s != c else "$0$", "cree que seno y coseno son iguales")],
             "$\\cos^2\\theta=1-\\operatorname{sen}^2\\theta$ y el signo depende del cuadrante.", "A", "Argumentar")


def s2_pertenece(r):
    return S("¿Cuál de los siguientes puntos pertenece a la circunferencia unitaria?", "$\\left(\\dfrac{3}{5};\\,\\dfrac{4}{5}\\right)$",
             [("$\\left(\\dfrac{1}{2};\\,\\dfrac{1}{2}\\right)$", "suma las coordenadas sin elevar"), ("$(1;\\,1)$", "cree que basta con coordenadas iguales a $1$"),
              ("$\\left(\\dfrac{3}{4};\\,\\dfrac{1}{4}\\right)$", "busca que las coordenadas sumen $1$")], "$\\dfrac{9}{25}+\\dfrac{16}{25}=1$.", "M", "Argumentar") if r.random() < 2 else None


# ================================================================== 03 · valores notables
def e3_tabla(r):
    gs = r.sample([0, 30, 45, 60, 90], 3)
    return E("Completa los valores exactos del seno y el coseno de los ángulos.", ",\\ ".join(f"${rad(g)}$" for g in gs),
             "; ".join(f"${rad(g)}$: $\\ro{{{trig(g)[0]}}}$ y $\\ro{{{trig(g)[1]}}}$" for g in gs) + ".", "B")


def e3_expresion(r):
    g1, g2 = r.sample([30, 60, 90, 180], 2)
    s1, c2 = trig(g1)[0], trig(g2)[1]
    val = {"0": 0, "1": 1, "-1": -1, "\\dfrac{1}{2}": 0.5, "-\\dfrac{1}{2}": -0.5}
    if s1 not in val or c2 not in val:
        return None
    t = val[s1] * 2 + val[c2]
    return E("Calcula el valor exacto de la expresión.", f"$2{SEN}\\left({rad(g1)}\\right)+\\cos\\left({rad(g2)}\\right)$", f"$\\ro{{{num(t)}}}$", "M")


def e3_referencia(r):
    g = r.choice([120, 135, 150, 210, 225, 240, 300, 315, 330])
    ref = [g, 180 - g, g - 180, 360 - g][g // 90]
    return E("Escribe el ángulo de referencia y el cuadrante del ángulo.", f"${rad(g)}$", f"Referencia $\\ro{{{rad(ref)}}}$; cuadrante \\ro{{{['I', 'II', 'III', 'IV'][g // 90]}}}.", "B", "Representar")


def e3_mayor(r):
    g1, g2 = r.sample([30, 45, 60, 120, 150], 2)
    v1, v2 = math.sin(math.radians(g1)), math.sin(math.radians(g2))
    if abs(v1 - v2) < 1e-9:
        return None
    return E("Sin calculadora, decide cuál valor es mayor y justifica con los valores exactos.", f"${SEN}\\left({rad(g1)}\\right)$ y ${SEN}\\left({rad(g2)}\\right)$",
             f"${trig(g1)[0]}$ y ${trig(g2)[0]}$: es mayor \\ro{{${SEN}\\left({rad(g1 if v1 > v2 else g2)}\\right)$}}.", "M", "Argumentar")


def e3_cuadrado(r):
    g = r.choice([30, 45, 60, 120, 210, 300])
    return E("Comprueba la identidad con los valores exactos.", f"${SEN}^2\\left({rad(g)}\\right)+\\cos^2\\left({rad(g)}\\right)$",
             "Al elevar al cuadrado y sumar se obtiene $\\ro{1}$.", "A", "Argumentar")


def s3_expr(r):
    return S("¿Cuál es el valor de $\\operatorname{sen}\\dfrac{\\pi}{2}+\\cos\\pi$?", "$0$", [("$2$", "toma $\\cos\\pi=1$"), ("$1$", "toma $\\cos\\pi=0$"), ("$-2$", "toma $\\operatorname{sen}\\dfrac{\\pi}{2}=-1$")],
             "$1+(-1)=0$.", "M") if r.random() < 2 else None


def s3_ref(r):
    g = r.choice([120, 135, 210, 225, 300, 315])
    ref = [g, 180 - g, g - 180, 360 - g][g // 90]
    otros = [x for x in (30, 45, 60) if x != ref]
    return S(f"¿Cuál es el ángulo de referencia de ${rad(g)}$?", f"${rad(ref)}$",
             [(f"${rad(otros[0])}$", "resta el ángulo equivocado"), (f"${rad(otros[1])}$", "usa el complemento"), (f"${rad(g % 180 if g % 180 else 90)}$" if g % 180 != ref else "$\\pi$", "resta solo media vuelta")],
             f"Ángulo agudo con el eje $x$: ${rad(ref)}$.", "M", "Representar")


def s3_signo(r):
    return S("¿En qué cuadrantes el seno y el coseno tienen el mismo signo?", "I y III", [("I y II", "solo mira el seno"), ("II y IV", "da los cuadrantes de signos distintos"),
                                                                                     ("Solo en el I", "olvida el cuadrante III")],
             "En I ambos son positivos y en III ambos negativos.", "B", "Argumentar") if r.random() < 2 else None


def s3_cos(r):
    g = r.choice([150, 210, 240, 300, 330])
    s, c = trig(g)
    return S(f"Si $\\theta={rad(g)}$, ¿cuánto vale $\\cos\\theta$?", f"${c}$", [(f"${neg(c)}$", "olvida el signo del cuadrante"), (f"${s}$", "da el seno"), (f"${neg(s)}$" if neg(s) not in (c,) else "$0$", "da el seno con el signo cambiado")],
             f"Referencia y signo del cuadrante {['I', 'II', 'III', 'IV'][g // 90]}.", "M")


# ================================================================== 04 y 05 · gráficas de seno y coseno
def _familia(fn):
    F_ = SEN if fn == "sen" else COS
    g = math.sin if fn == "sen" else math.cos

    def e_negativo(r):
        x = r.choice([-90, -180, -270, -360])
        val = round(g(math.radians(x)))
        return E("Calcula el valor de la función en el número negativo indicado.", f"$f(x)={F_} x$, con $x=-{rad(-x)}$", f"$\\ro{{{val}}}$", "M")

    def e_intervalo(r):
        k = r.choice([3, 4])
        return E("Indica cuántas veces la función alcanza su valor máximo en el intervalo dado.", f"$f(x)={F_} x$ en $[0,{k}\\pi]$",
                 f"\\ro{{{(k // 2) + (1 if fn == 'cos' else 0) if fn == 'cos' else (k + 1) // 2}}} veces.", "A", "Representar")

    def e_compara(r):
        a, b = sorted(r.sample([0, 30, 60, 90, 120, 150, 180], 2))
        va, vb = g(math.radians(a)), g(math.radians(b))
        if abs(va - vb) < 1e-9:
            return None
        return E("Sin calcular, decide qué valor es mayor usando la gráfica de la función.", f"$f\\left({rad(a)}\\right)$ y $f\\left({rad(b)}\\right)$ para $f(x)={F_} x$",
                 f"Es mayor \\ro{{$f\\left({rad(a if va > vb else b)}\\right)$}}.", "M", "Argumentar")

    def e_simetria(r):
        if fn == "cos":
            return E("Explica por qué la gráfica de $y=\\cos x$ es simétrica respecto del eje $y$ y verifícalo en un punto.", "$\\cos(-x)$ y $\\cos x$",
                     "En la circunferencia unitaria, $x$ y $-x$ tienen la misma abscisa: $\\ro{\\cos(-x)=\\cos x}$; por ejemplo $\\cos(-\\pi)=\\cos\\pi=-1$.", "A", "Argumentar")
        return E("Explica por qué la gráfica de $y=\\operatorname{sen}x$ es simétrica respecto del origen y verifícalo en un punto.", "$\\operatorname{sen}(-x)$ y $\\operatorname{sen}x$",
                 "Los puntos de $x$ y $-x$ tienen ordenadas opuestas: $\\ro{\\operatorname{sen}(-x)=-\\operatorname{sen}x}$; por ejemplo $\\operatorname{sen}\\left(-\\dfrac{\\pi}{2}\\right)=-1$.", "A", "Argumentar")

    def e_aprox(r):
        x = r.choice([1, 2, 3])
        return E("Usa la calculadora en modo radianes y aproxima a la centésima.", f"${F_}({x})$", f"$\\ro{{{num(round(g(x), 2))}}}$", "B")

    def s_grafico_valor(r):
        x = r.choice([90, 180, 270])
        val = round(g(math.radians(x)))
        return S(f"Según la gráfica de $y={F_} x$, ¿cuál es el valor de $y$ cuando $x={rad(x)}$?\\\\{graf(1, 1, 0, fn)}", f"${val}$",
                 [(f"${-val}$" if val else "$1$", "lee el valor con el signo cambiado"), ("$\\dfrac{1}{2}$", "estima en vez de leer"), (f"${rad(x)}$", "confunde $x$ con $y$")],
                 f"${F_}\\left({rad(x)}\\right)={val}$.", "B", "Representar")

    def s_grafico_crece(r):
        if fn == "sen":
            ok, d = "$\\left[\\dfrac{\\pi}{2},\\dfrac{3\\pi}{2}\\right]$", [("$\\left[0,\\dfrac{\\pi}{2}\\right]$", "da un intervalo creciente"), ("$[\\pi,2\\pi]$", "da el intervalo decreciente del coseno"), ("$[0,\\pi]$", "toma media vuelta")]
        else:
            ok, d = "$[0,\\pi]$", [("$[\\pi,2\\pi]$", "da el intervalo creciente"), ("$\\left[\\dfrac{\\pi}{2},\\dfrac{3\\pi}{2}\\right]$", "da el intervalo decreciente del seno"), ("$\\left[0,\\dfrac{\\pi}{2}\\right]$", "toma solo una parte")]
        return S(f"Observa la gráfica. ¿En qué intervalo la función es decreciente?\\\\{graf(1, 1, 0, fn)}", ok, d, "Se lee dónde la curva baja.", "M", "Representar")

    def s_negativo(r):
        x = r.choice([-90, -180, -270])
        val = round(g(math.radians(x)))
        return S(f"¿Cuál es el valor de ${F_}\\left(-{rad(-x)}\\right)$?", f"${val}$", [(f"${-val}$" if val else "$1$", "ignora el signo del ángulo"), ("$\\dfrac{1}{2}$", "usa un ángulo notable"), (f"$-{rad(-x)}$", "devuelve el ángulo")],
                 "Se mide el ángulo en sentido horario.", "M") if round(g(math.radians(x))) != 0 or True else None

    e_negativo.__name__ = f"e_neg_{fn}"
    e_intervalo.__name__ = f"e_int_{fn}"
    e_compara.__name__ = f"e_cmp_{fn}"
    e_simetria.__name__ = f"e_sim_{fn}"
    e_aprox.__name__ = f"e_apr_{fn}"
    s_grafico_valor.__name__ = f"s_gv_{fn}"
    s_grafico_crece.__name__ = f"s_gc_{fn}"
    s_negativo.__name__ = f"s_neg_{fn}"
    return [e_aprox, e_negativo, e_compara, e_intervalo, e_simetria], [s_grafico_valor, s_grafico_crece, s_negativo]


EJ4, SM4 = _familia("sen")
EJ5, SM5 = _familia("cos")


def s45_cual(r, fn):
    a = 1
    return S(f"¿Cuál es la función graficada?\\\\{graf(a, 1, 0, fn)}", f"$y={fun(1, 1, 0, fn)}$",
             [(f"$y={fun(1, 1, 0, 'cos' if fn == 'sen' else 'sen')}$", "no revisa el valor en $x=0$"), (f"$y={fun(-1, 1, 0, fn)}$", "no ve si la curva sube o baja"),
              (f"$y={fun(1, 2, 0, fn)}$", "lee mal el período")], "Se revisa el valor en $x=0$ y el sentido de la curva.", "M", "Representar")


# ================================================================== 06 · amplitud
def e6_grafico(r):
    a = r.choice([2, 3, 4])
    return E("Escribe la amplitud y el recorrido de la función descrita.", f"Una función $y=a\\operatorname{{sen}}x$ ($a>0$) tiene máximo ${a}$.",
             f"Amplitud $\\ro{{{a}}}$; recorrido $\\ro{{[-{a},{a}]}}$; $y={a}\\operatorname{{sen}}x$.", "B", "Representar")


def e6_compara(r):
    a, b = r.sample([2, 3, 4, 5], 2)
    return E("Compara las amplitudes y explica qué gráfica oscila más.", f"$y={a}\\operatorname{{sen}}x$ y $y={b}\\cos x$",
             f"Amplitudes ${a}$ y ${b}$: oscila más \\ro{{la de amplitud {max(a, b)}}}.", "M", "Argumentar")


def e6_valor(r):
    a = r.choice([2, 3, 4, 5])
    g = r.choice([30, 90, 150, 270])
    s, _ = trig(g)
    val = {"\\dfrac{1}{2}": F(1, 2), "1": 1, "-1": -1}[s]
    return E("Calcula el valor de la función en el punto indicado.", f"$y={a}\\operatorname{{sen}}x$, con $x={rad(g)}$", f"$y={a}\\cdot{s}=\\ro{{{num(a * val)}}}$", "M")


def e6_dist(r):
    a = r.choice([2, 3, 5, 6])
    return E("Calcula la distancia vertical entre el punto más alto y el más bajo de la gráfica.", f"$y=-{a}\\cos x$", f"$\\ro{{{2 * a}}}$ (el doble de la amplitud).", "M")


def e6_refleja(r):
    a = r.choice([2, 3, 4])
    return E("Describe la diferencia entre las dos gráficas.", f"$y={a}\\operatorname{{sen}}x$ y $y=-{a}\\operatorname{{sen}}x$",
             "Tienen la misma amplitud; la segunda es \\ro{la reflexión} de la primera respecto del eje $x$.", "A", "Argumentar")


def s6_grafico(r):
    a = r.choice([2, 3, 4])
    fn = r.choice(["sen", "cos"])
    return S(f"¿Cuál es la amplitud de la función graficada?\\\\{graf(a, 1, 0, fn)}", f"${a}$",
             [(f"${2 * a}$", "mide la distancia entre máximo y mínimo"), ("$2\\pi$", "da el período"), ("$1$", "da la amplitud de la función básica")],
             "Se mide desde el eje central hasta el máximo.", "B", "Representar")


def s6_valor(r):
    a = r.choice([2, 3, 4, 6])
    return S(f"¿Cuál es el valor de $y={a}\\operatorname{{sen}}x$ en $x=\\dfrac{{\\pi}}{{6}}$?", f"${num(F(a, 2))}$",
             [(f"${a}$", "toma $\\operatorname{sen}\\dfrac{\\pi}{6}=1$"), (f"${num(F(a, 6))}$", "divide por $6$"), (f"${num(F(a, 2) + 1)}$", "suma en vez de multiplicar")],
             f"${a}\\cdot\\dfrac{{1}}{{2}}$.", "M")


def s6_dist(r):
    a = r.choice([2, 3, 5])
    return S(f"¿Cuál es la distancia vertical entre el máximo y el mínimo de $y={a}\\cos x$?", f"${2 * a}$",
             [(f"${a}$", "da la amplitud"), ("$2$", "da la distancia de la función básica"), (f"${a + 1}$", "suma $1$ a la amplitud")], "Del mínimo al máximo hay dos amplitudes.", "M")


def s6_refl(r):
    a = r.choice([2, 3])
    return S(f"¿Qué función tiene la gráfica?\\\\{graf(-a, 1, 0, 'sen')}", f"$y=-{a}\\operatorname{{sen}}x$",
             [(f"$y={a}\\operatorname{{sen}}x$", "no ve que la curva baja al comenzar"), (f"$y=-{a}\\cos x$", "confunde seno y coseno"), (f"$y=-{2 * a}\\operatorname{{sen}}x$", "mide mal la amplitud")],
             "Comienza en $0$ y baja: seno con coeficiente negativo.", "M", "Representar")


# ================================================================== 07 · período
def e7_ciclos(r):
    b = r.choice([2, 3, 4])
    return E("Indica cuántos ciclos completos tiene la función entre $0$ y $2\\pi$.", f"$y=\\cos({b}x)$", f"Período $\\dfrac{{2\\pi}}{{{b}}}$: \\ro{{{b}}} ciclos.", "B")


def e7_frecuencia(r):
    T = r.choice([2, 4, 6, 12])
    return E("Escribe una función seno con el período indicado (en segundos) y amplitud $1$.", f"Período ${T}$ s",
             f"$b=\\dfrac{{2\\pi}}{{{T}}}$: $\\ro{{y=\\operatorname{{sen}}\\left(\\dfrac{{\\pi t}}{{{T // 2}}}\\right)}}$" if T > 2 else "$b=\\pi$: $\\ro{y=\\operatorname{sen}(\\pi t)}$", "A", "Modelar")


def e7_ceros(r):
    b = r.choice([2, 3])
    zs = [F(k, b) for k in range(0, 2 * b + 1)]
    return E("Escribe los ceros de la función en el intervalo indicado.", f"Ceros de $y=\\operatorname{{sen}}({b}x)$ en $[0,2\\pi]$",
             "$" + ",\\ ".join(pif(float(z)).replace("\\frac", "\\dfrac") for z in zs) + "$: \\ro{" + str(len(zs)) + " ceros}.", "A")


def e7_compara(r):
    b1, b2 = r.sample([2, 3, 4, F(1, 2)], 2)
    return E("Compara los períodos y explica cuál función oscila más rápido.", f"$y={fun(1, b1)}$ y $y={fun(1, b2)}$",
             f"Períodos ${per(b1)}$ y ${per(b2)}$: oscila más rápido \\ro{{la de menor período}}.", "M", "Argumentar")


def e7_punto(r):
    b = r.choice([2, 3, 4])
    return E("Calcula el primer valor positivo de $x$ donde la función alcanza su máximo.", f"Primer máximo positivo de $y=\\operatorname{{sen}}({b}x)$",
             f"${b}x=\\dfrac{{\\pi}}{{2}}$: $x=\\ro{{\\dfrac{{\\pi}}{{{2 * b}}}}}$", "A")


def s7_grafico(r):
    b = r.choice([2, F(1, 2)])
    return S(f"¿Cuál es el período de la función graficada?\\\\{graf(1, b, 0, 'cos')}", f"${per(b)}$",
             [("$2\\pi$", "da el período de la función básica"), (f"${per(1 / F(b))}$", "invierte el efecto de $b$"), ("$1$", "da la amplitud")],
             "Se mide la duración de un ciclo completo.", "M", "Representar")


def s7_ciclos(r):
    b = r.choice([3, 4, 5])
    return S(f"¿Cuántos ciclos completos tiene $y=\\cos({b}x)$ entre $0$ y $2\\pi$?", f"${b}$",
             [("$1$", "usa el período de la función básica"), (f"${2 * b}$", "cuenta medios ciclos"), (f"$\\dfrac{{1}}{{{b}}}$", "invierte la relación")], f"Período $\\dfrac{{2\\pi}}{{{b}}}$.", "B")


def s7_maximo(r):
    b = r.choice([2, 3, 4])
    return S(f"¿Cuál es el primer valor positivo de $x$ donde $y=\\operatorname{{sen}}({b}x)$ alcanza su máximo?", f"$\\dfrac{{\\pi}}{{{2 * b}}}$",
             [("$\\dfrac{\\pi}{2}$", "ignora el coeficiente"), (f"$\\dfrac{{{b}\\pi}}{{2}}$", "multiplica en vez de dividir"), (f"$\\dfrac{{\\pi}}{{{b}}}$", "da un cero")],
             f"${b}x=\\dfrac{{\\pi}}{{2}}$.", "A")


# ================================================================== 08 · desplazamiento vertical
def e8_eje(r):
    a, d = r.choice([1, 2, 3]), r.choice([-2, -1, 1, 2, 3, 4])
    return E("Escribe la ecuación del eje central de la gráfica.", f"$y={fun(a, 1, d, r.choice(['sen', 'cos']))}$", f"$\\ro{{y={d}}}$", "B")


def e8_corta(r):
    a, d = r.choice([1, 2, 3]), r.choice([-1, 1, 2, 3])
    return E("Encuentra el punto donde la gráfica corta al eje $y$.", f"$y={fun(a, 1, d, 'cos')}$", f"$x=0$: $y={a}+{d}$; punto $\\ro{{(0;\\,{a + d})}}$".replace("+-", "-"), "M")


def e8_corta_x(r):
    a, d = r.choice([2, 3, 4]), r.choice([5, 6])
    return E("Decide si la gráfica corta al eje $x$ y justifica con el recorrido.", f"$y={a}\\operatorname{{sen}}x+{d}$",
             f"Recorrido $[{d - a},{d + a}]$; como ${d - a}>0$, \\ro{{no corta}} al eje $x$.", "A", "Argumentar")


def e8_desde(r):
    M, m = r.choice([(6, 2), (5, 1), (8, 2), (4, -2), (7, 3)])
    return E("Escribe la función $y=a\\cos x+d$ ($a>0$) con el máximo y el mínimo dados.", f"Máximo ${M}$, mínimo ${m}$",
             f"$d={num(F(M + m, 2))}$, $a={num(F(M - m, 2))}$: $\\ro{{y={fun(F(M - m, 2), 1, F(M + m, 2), 'cos')}}}$", "M", "Modelar")


def e8_completo(r):
    a, b, d = r.choice([2, 3]), r.choice([2, 4]), r.choice([1, 2, -1])
    return E("Indica la amplitud, el período, el eje central y el recorrido.", f"$y={fun(a, b, d, 'cos')}$",
             f"Amplitud $\\ro{{{a}}}$; período $\\ro{{{per(b)}}}$; eje $\\ro{{y={d}}}$; recorrido $\\ro{{[{d - a},{d + a}]}}$.", "A")


def s8_grafico(r):
    a, d = r.choice([1, 2]), r.choice([1, 2, -1])
    fn = r.choice(["sen", "cos"])
    return S(f"¿Cuál es el valor máximo de la función graficada?\\\\{graf(a, 1, d, fn)}", f"${d + a}$",
             [(f"${d}$", "da el eje central"), (f"${a}$", "da la amplitud"), (f"${d - a}$", "da el mínimo")], "Se lee el punto más alto.", "B", "Representar")


def s8_eje(r):
    a, d = r.choice([1, 2, 3]), r.choice([2, 3, 4])
    return S(f"¿Cuál es la ecuación del eje central de $y={fun(a, 1, d, 'sen')}$?", f"$y={d}$",
             [(f"$y={a}$", "da la amplitud"), (f"$y={d + a}$", "da el máximo"), ("$y=0$", "olvida el desplazamiento")], "El eje central es $y=d$.", "B")


def s8_corta(r):
    a, d = r.choice([2, 3]), r.choice([1, 2])
    return S(f"¿En qué punto corta la gráfica de $y={fun(a, 1, d, 'cos')}$ al eje $y$?", f"$(0;\\,{a + d})$",
             [(f"$(0;\\,{d})$", "olvida que $\\cos0=1$"), (f"$(0;\\,{a})$", "olvida el desplazamiento"), (f"$({a + d};\\,0)$", "intercambia las coordenadas")],
             f"$y={a}\\cos0+{d}={a + d}$.", "M")


def s8_cual(r):
    a, d = r.choice([1, 2]), r.choice([2, -1, 1])
    return S(f"¿Qué función tiene la gráfica?\\\\{graf(a, 1, d, 'cos')}", f"$y={fun(a, 1, d, 'cos')}$",
             [(f"$y={fun(a, 1, -d, 'cos')}$", "se equivoca en el sentido del desplazamiento"), (f"$y={fun(a, 1, d, 'sen')}$", "confunde seno y coseno"),
              (f"$y={fun(a + abs(d), 1, 0, 'cos')}$", "toma el máximo como amplitud")], "Eje central, amplitud y valor inicial.", "M", "Representar")


# ================================================================== 09 · modelos
def e9_rueda(r):
    R_, h, T = r.choice([8, 10, 12, 15]), r.choice([2, 3]), r.choice([20, 24, 30])
    return E("Escribe un modelo $h(t)=d-a\\cos(bt)$ para la altura de la cabina, que parte en el punto más bajo.",
             f"Rueda de radio ${R_}$ m cuyo punto más bajo está a ${h}$ m del suelo; da una vuelta cada ${T}$ minutos.",
             f"$d={R_ + h}$, $a={R_}$, $b=\\dfrac{{2\\pi}}{{{T}}}$: $\\ro{{h(t)={R_ + h}-{R_}\\cos\\left(\\dfrac{{\\pi t}}{{{T // 2}}}\\right)}}$.", "A", "Modelar", "problema_no_rutinario")


def e9_marea(r):
    d, a = r.choice([(3, 1), (4, 2), (2.5, 1.5)])
    return E("Usa el modelo de la marea $h(t)=d+a\\operatorname{sen}\\left(\\dfrac{\\pi t}{6}\\right)$ y calcula la altura máxima y la hora en que se alcanza por primera vez.",
             f"$d={num(d)}$ m y $a={num(a)}$ m", f"Máxima $\\ro{{{num(d + a)}}}$ m, en $t=\\ro{{3}}$ horas.", "M", "Modelar", "problema_rutinario")


def e9_temp(r):
    M, m = r.choice([(24, 10), (30, 14), (20, 6)])
    return E("Calcula la amplitud y el eje central de un modelo de la temperatura del día.", f"Temperatura máxima ${M}\\,^\\circ$C y mínima ${m}\\,^\\circ$C.",
             f"Amplitud $\\ro{{{(M - m) // 2}}}$; eje central $\\ro{{{(M + m) // 2}}}$.", "B", "Modelar", "problema_rutinario")


def e9_verifica(r):
    d, a = r.choice([(10, 4), (15, 5), (8, 3)])
    lim = d + a + r.choice([1, 2])
    return E("Verifica con el modelo la afirmación publicada y responde.", f"Una noticia dice que la cantidad modelada por $C(t)={d}+{a}\\operatorname{{sen}}t$ llegó a ${lim}$.",
             f"El máximo es ${d + a}$: la afirmación es \\ro{{falsa}}.", "M", "Argumentar", "problema_rutinario")


def e9_periodo(r):
    T = r.choice([10, 12, 24, 365])
    return E("Calcula el valor de $b$ del modelo $y=a\\operatorname{sen}(bt)+d$ según el período del fenómeno.", f"El fenómeno se repite cada ${T}$ unidades de tiempo.",
             f"$b=\\ro{{\\dfrac{{2\\pi}}{{{T}}}}}$" if T % 2 else f"$b=\\dfrac{{2\\pi}}{{{T}}}=\\ro{{\\dfrac{{\\pi}}{{{T // 2}}}}}$", "B", "Modelar")


def e9_cuando(r):
    return E("Usa el modelo para encontrar el primer instante en que la cabina está en el punto más alto.", "$h(t)=12-10\\cos\\left(\\dfrac{\\pi t}{15}\\right)$, $t$ en minutos",
             "$\\cos\\left(\\dfrac{\\pi t}{15}\\right)=-1$ cuando $\\dfrac{\\pi t}{15}=\\pi$: $t=\\ro{15}$ minutos.", "A", "Modelar", "problema_no_rutinario") if r.random() < 2 else None


def s9_temp(r):
    M, m = r.choice([(24, 10), (30, 14), (20, 6)])
    return S(f"La temperatura de un día oscila entre ${m}\\,^\\circ$C y ${M}\\,^\\circ$C. ¿Cuál es la amplitud del modelo?", f"${(M - m) // 2}$",
             [(f"${M - m}$", "no divide por $2$"), (f"${(M + m) // 2}$", "da el eje central"), (f"${M}$", "da el máximo")], "Amplitud $=\\dfrac{M-m}{2}$.", "B", "Modelar")


def s9_rueda(r):
    R_, h = r.choice([8, 10, 12]), r.choice([2, 3])
    return S(f"Una rueda de radio ${R_}$ m tiene su punto más bajo a ${h}$ m del suelo. ¿A qué altura está su eje?", f"${R_ + h}$ m",
             [(f"${R_}$ m", "da el radio"), (f"${2 * R_ + h}$ m", "da la altura máxima"), (f"${h}$ m", "da la altura mínima")], "Eje $=$ mínimo $+$ radio.", "M", "Modelar")


def s9_periodo(r):
    T = r.choice([12, 24, 20])
    return S(f"Un fenómeno se repite cada ${T}$ horas. ¿Qué valor de $b$ corresponde en $y=a\\operatorname{{sen}}(bt)+d$?", f"$\\dfrac{{\\pi}}{{{T // 2}}}$",
             [(f"${T}$", "usa el período como $b$"), (f"$\\dfrac{{{T}}}{{2\\pi}}$", "invierte la relación"), (f"$\\dfrac{{\\pi}}{{{T}}}$", "olvida el factor $2$")],
             f"$b=\\dfrac{{2\\pi}}{{{T}}}$.", "M", "Modelar")


def s9_grafico(r):
    a, d = r.choice([1, 2]), r.choice([2, 3])
    return S(f"La gráfica muestra la altura (en m) del agua en un puerto. ¿Cuál es la altura mínima?\\\\{graf(a, 1, d, 'sen')}", f"${d - a}$ m",
             [(f"${d}$ m", "da el nivel medio"), (f"${d + a}$ m", "da la altura máxima"), (f"${a}$ m", "da la amplitud")], "Se lee el punto más bajo.", "B", "Modelar")


def e2_cuadrante(r):
    g = r.choice([100, 160, 200, 250, 290, 340, 400, 500])
    q = ["I", "II", "III", "IV"][(g % 360) // 90]
    return E("Indica en qué cuadrante termina el ángulo, medido desde el eje $x$ en sentido antihorario.", f"Un giro de ${g}^\\circ$",
             f"Cuadrante \\ro{{{q}}}" + (f" (equivale a ${g % 360}^\\circ$)." if g > 360 else "."), "B", "Representar")


def e2_coord(r):
    g = r.choice([30, 45, 60])
    s, c = trig(g)
    rr = r.choice([2, 4, 10])
    return E("Calcula las coordenadas del punto de la circunferencia de radio dado (centro en el origen) asociado al ángulo.", f"Radio ${rr}$ y ángulo ${rad(g)}$",
             f"$({rr}\\cos\\theta;\\,{rr}\\operatorname{{sen}}\\theta)=\\ro{{\\left({rr}\\cdot{c};\\,{rr}\\cdot{s}\\right)}}$", "A", "Representar")


def s3_neg(r):
    g = r.choice([30, 60, 90])
    s, _ = trig(g)
    return S(f"¿Cuál es el valor de ${SEN}\\left(-{rad(g)}\\right)$?", f"${neg(s)}$",
             [(f"${s}$", "ignora el signo del ángulo"), (f"${trig(g)[1]}$" if trig(g)[1] not in (s, neg(s)) else "$0$", "da el coseno"), ("$1$" if s != "1" else "$\\dfrac{1}{2}$", "usa el valor máximo")],
             "El seno de un ángulo negativo es el opuesto: $\\operatorname{sen}(-x)=-\\operatorname{sen}x$.", "A")


def s3_suma(r):
    return S("¿Cuál es el valor de $\\cos^2\\dfrac{\\pi}{6}$?", "$\\dfrac{3}{4}$", [("$\\dfrac{\\sqrt{3}}{4}$", "no eleva la raíz"), ("$\\dfrac{1}{4}$", "usa el seno"), ("$\\dfrac{\\sqrt{3}}{2}$", "no eleva al cuadrado")],
             "$\\left(\\dfrac{\\sqrt{3}}{2}\\right)^2=\\dfrac{3}{4}$.", "M") if r.random() < 2 else None


def e6_desde(r):
    a = r.choice([2, 3, 5, 7])
    return E("Encuentra el valor de $a$ sabiendo que la gráfica de $y=a\\operatorname{sen}x$ pasa por el punto dado.", f"Punto $\\left(\\dfrac{{\\pi}}{{2}};\\,{a}\\right)$",
             f"${a}=a\\operatorname{{sen}}\\dfrac{{\\pi}}{{2}}=a$: $a=\\ro{{{a}}}$.", "M")


def e7_desde(r):
    T = r.choice([3, 6, 8])
    return E("Encuentra el valor positivo de $b$ para que $y=\\cos(bx)$ tenga el período dado.", f"Período ${T}\\pi$",
             f"$b=\\dfrac{{2\\pi}}{{{T}\\pi}}=\\ro{{\\dfrac{{2}}{{{T}}}}}$" if T % 2 else f"$b=\\dfrac{{2\\pi}}{{{T}\\pi}}=\\ro{{\\dfrac{{1}}{{{T // 2}}}}}$", "M")


def e7_tabla(r):
    b = r.choice([2, 4])
    return E("Completa la tabla de la función en los puntos que dividen su período en cuatro partes iguales.", f"$y=\\operatorname{{sen}}({b}x)$",
             f"En $0$, $\\dfrac{{\\pi}}{{{2 * b}}}$, $\\dfrac{{\\pi}}{{{b}}}$, $\\dfrac{{3\\pi}}{{{2 * b}}}$ y $\\dfrac{{2\\pi}}{{{b}}}$ vale $\\ro{{0;\\ 1;\\ 0;\\ -1;\\ 0}}$.", "M", "Representar")


def e9_pendulo(r):
    a, k = r.choice([4, 6, 10]), r.choice([1, 2])
    return E("Usa el modelo del péndulo para encontrar la mayor distancia al equilibrio y el período.", f"$d(t)={a}\\operatorname{{sen}}({'' if k == 1 else k}\\pi t)$ cm, $t$ en segundos",
             f"Mayor distancia $\\ro{{{a}}}$ cm; período $\\ro{{{num(F(2, k))}}}$ s.", "M", "Modelar", "problema_rutinario")


def s2_cuadrante(r):
    g = r.choice([100, 160, 200, 250, 290, 340])
    q = (g % 360) // 90
    nom = ["I", "II", "III", "IV"]
    return S(f"¿En qué cuadrante termina un giro de ${g}^\\circ$ medido desde el eje $x$ en sentido antihorario?", nom[q],
             [(nom[(q + 1) % 4], "cuenta un cuadrante de más"), (nom[(q + 3) % 4], "cuenta un cuadrante de menos"), (nom[(q + 2) % 4], "gira en sentido horario")],
             "Cada cuadrante abarca $90^\\circ$.", "B", "Representar")


PLANTILLAS = {
    1: {"ej": [e1_vueltas, e1_decimal, e1_reloj, e1_arco, e1_compara], "sm": [s1_vuelta, s1_decimal, s1_reloj, s1_arco]},
    2: {"ej": [e2_cuadrante, e2_coord, e2_signo, e2_angulo, e2_simetrico, e2_esta, e2_completa], "sm": [s2_cuadrante, s2_signo, s2_pertenece, s2_identidad]},
    3: {"ej": [e3_tabla, e3_referencia, e3_expresion, e3_mayor, e3_cuadrado], "sm": [s3_signo, s3_ref, s3_cos, s3_expr, s3_neg, s3_suma]},
    4: {"ej": EJ4, "sm": SM4 + [lambda r: s45_cual(r, "sen")]},
    5: {"ej": EJ5, "sm": SM5 + [lambda r: s45_cual(r, "cos")]},
    6: {"ej": [e6_desde, e6_grafico, e6_valor, e6_compara, e6_dist, e6_refleja], "sm": [s6_grafico, s6_valor, s6_dist, s6_refl]},
    7: {"ej": [e7_desde, e7_tabla, e7_ciclos, e7_compara, e7_frecuencia, e7_punto, e7_ceros], "sm": [s7_grafico, s7_ciclos, s7_maximo]},
    8: {"ej": [e8_eje, e8_corta, e8_desde, e8_corta_x, e8_completo], "sm": [s8_grafico, s8_eje, s8_corta, s8_cual]},
    9: {"ej": [e9_pendulo, e9_temp, e9_periodo, e9_marea, e9_verifica, e9_rueda, e9_cuando], "sm": [s9_temp, s9_grafico, s9_rueda, s9_periodo]},
}
