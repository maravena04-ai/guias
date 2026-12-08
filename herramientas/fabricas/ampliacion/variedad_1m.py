"""variedad_1m.py · Plantillas de variedad para 1° medio (ver variedad.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n, par
from variedad_7b import C, D, E, RO, nom
from variedad_8b import rq, sg


def mono(k, x="x"):
    return sg(k, x)


def poli(*coef, x="x"):
    """poli(a, b, c) -> ax^2+bx+c (grado = len-1), sin términos nulos."""
    g = len(coef) - 1
    out = ""
    for i, a in enumerate(coef):
        e = g - i
        if a == 0:
            continue
        v = "" if e == 0 else (x if e == 1 else f"{x}^{e}")
        t = str(a) if e == 0 else sg(a, v)
        out += t if not out or t.startswith("-") else "+" + t
    return out or "0"


# ================================================================== 1M-NUM-RAC
def rac01_d(r):
    a, b = r.choice([(1, 3), (2, 5), (3, 7)])
    return D("M", f"¿Cuántos números racionales hay entre $\\dfrac{{{a}}}{{{b}}}$ y $\\dfrac{{{a + 1}}}{{{b}}}$? Escribe dos de ellos.",
             RO("Infinitos") + f" (densidad). Por ejemplo, $\\dfrac{{{2 * a + 1}}}{{{2 * b}}}$ y $\\dfrac{{{4 * a + 1}}}{{{4 * b}}}$.")


def rac02_e(r):
    a, b, c = r.randint(2, 5), r.randint(2, 4), r.randint(2, 6)
    q = nom(r)
    return E("M", f"{q} calculó $\\dfrac{{1}}{{{a}}}+\\dfrac{{1}}{{{b}}}:{c}$ dividiendo al final: "
                  f"$\\left(\\dfrac{{1}}{{{a}}}+\\dfrac{{1}}{{{b}}}\\right):{c}={rq((F(1, a) + F(1, b)) / c)}$.",
             f"Primero la división: $\\dfrac{{1}}{{{a}}}+\\dfrac{{1}}{{{b * c}}}=" + RO(rq(F(1, a) + F(1, b * c))) + "$.")


def rac03_e(r):
    a, b = r.randint(2, 5), r.randint(2, 7)
    q = nom(r)
    return E("A", f"{q} simplificó la fracción compuesta $\\dfrac{{1}}{{1+\\dfrac{{1}}{{{a}}}}}$ como $1+{a}={a + 1}$.",
             f"$1+\\dfrac{{1}}{{{a}}}=\\dfrac{{{a + 1}}}{{{a}}}$; su inverso es " + RO(f"$\\dfrac{{{a}}}{{{a + 1}}}$") + ".")


def rac04_e(r):
    a, b = r.choice([(1, 3), (2, 3), (5, 6), (1, 6), (4, 9)])
    q = nom(r)
    v = F(a, b)
    return E("M", f"{q} dice que $\\dfrac{{{a}}}{{{b}}}$ tiene desarrollo decimal finito porque «la división se puede hacer».",
             f"Como el denominador tiene factores distintos de $2$ y $5$, es " + RO("periódico o semiperiódico") + f": ${d(float(v), 4)}\\ldots$")


def rac05_e(r):
    a = r.randint(1, 8)
    q = nom(r)
    return E("M", f"{q} escribió $0{{,}}\\overline{{{a}}}=\\dfrac{{{a}}}{{10}}$.",
             f"Eso es $0{{,}}{a}$. Para el periódico: $0{{,}}\\overline{{{a}}}=" + RO(rq(F(a, 9))) + "$.")


def rac05_d(r):
    return D("A", "¿Es $0{,}\\overline{9}$ igual a $1$? Usa el método de transformar un periódico en fracción.",
             "$x=0{,}\\overline{9}$, $10x=9{,}\\overline{9}$; restando, $9x=9$: " + RO("$x=1$") + ".")


def rac06_e(r):
    a, b = r.randint(1, 8), r.randint(1, 8)
    q = nom(r)
    return E("A", f"{q} sumó $0{{,}}\\overline{{{a}}}+0{{,}}\\overline{{{b}}}$ como $\\dfrac{{{a}}}{{10}}+\\dfrac{{{b}}}{{10}}$.",
             f"Hay que transformar cada periódico: $\\dfrac{{{a}}}{{9}}+\\dfrac{{{b}}}{{9}}=" + RO(rq(F(a + b, 9))) + "$.")


def rac07_c(r):
    a, b = r.choice([(1, 3), (2, 5), (1, 4)])
    c, e = r.choice([(1, 2), (2, 3), (3, 4)])
    t = r.randint(4, 12) * 12000
    rest = t * (1 - F(a, b)) * (1 - F(c, e))
    return C("M", f"De una herencia de $\\${n(t)}$ se gasta $\\dfrac{{{a}}}{{{b}}}$ en una deuda y $\\dfrac{{{c}}}{{{e}}}$ de lo que queda "
                  f"en arreglos. ¿Cuánto dinero queda?",
             f"${n(t)}\\cdot\\dfrac{{{b - a}}}{{{b}}}\\cdot\\dfrac{{{e - c}}}{{{e}}}=" + RO(f"\\${n(int(rest))}") + "$" if rest.denominator == 1 else None)


# ================================================================== 1M-NUM-POT
def pot01_e(r):
    b = r.randint(2, 5)
    e = 2 * r.randint(1, 2)
    q = nom(r)
    return E("B", f"{q} escribió $(-{b})^{e}=-{b ** e}$.", f"Exponente par con base negativa da positivo: " + RO(f"${b ** e}$") + ".")


def pot02_e(r):
    a, b, e = r.randint(1, 4), r.randint(2, 5), r.randint(2, 3)
    if math.gcd(a, b) > 1:
        return None
    q = nom(r)
    return E("B", f"{q} calculó $\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{e}=\\dfrac{{{a}}}{{{b ** e}}}$.",
             f"Se elevan numerador y denominador: " + RO(f"$\\dfrac{{{a ** e}}}{{{b ** e}}}$") + ".")


def pot03_e(r):
    a = r.randint(1, 3)
    q = nom(r)
    return E("M", f"{q} calculó $(0{{,}}{a})^2=0{{,}}{a * a}$.",
             f"$0{{,}}{a}\\cdot0{{,}}{a}=" + RO(d((a / 10) ** 2, 2)) + "$: el resultado tiene dos decimales.")


def pot04_e(r):
    a = r.randint(2, 15)
    q = nom(r)
    return E("B", f"{q} escribió $(-{a})^0=-1$.", f"Toda base distinta de cero con exponente cero vale $1$: " + RO("$1$") + ".")


def pot05_e(r):
    b, e = r.randint(2, 5), r.randint(2, 3)
    q = nom(r)
    return E("M", f"{q} calculó ${b}^{{-{e}}}=-{b ** e}$.",
             f"El exponente negativo invierte la base: ${b}^{{-{e}}}=\\dfrac{{1}}{{{b}^{e}}}=" + RO(f"\\dfrac{{1}}{{{b ** e}}}") + "$.")


def pot05_d(r):
    a, b = r.choice([(2, 3), (3, 4), (2, 5)])
    e = r.randint(2, 3)
    return D("M", f"¿Por qué $\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{{-{e}}}=\\left(\\dfrac{{{b}}}{{{a}}}\\right)^{e}$? Explícalo y calcula su valor.",
             f"Porque $x^{{-n}}=\\dfrac{{1}}{{x^n}}$ y dividir por una fracción es multiplicar por su inverso: " + RO(f"$\\dfrac{{{b ** e}}}{{{a ** e}}}$") + ".")


def pot06_e(r):
    b, m, k = r.randint(2, 5), r.randint(2, 6), -r.randint(1, 4)
    q = nom(r)
    return E("M", f"{q} calculó ${b}^{m}\\cdot{b}^{{{k}}}={b}^{{{m * k}}}$.", f"Se suman los exponentes: " + RO(f"${b}^{{{m + k}}}$") + ".")


def pot07_e(r):
    b, m, k = r.randint(2, 5), r.randint(2, 5), -r.randint(1, 4)
    q = nom(r)
    return E("M", f"{q} calculó ${b}^{m}:{b}^{{{k}}}={b}^{{{m + k}}}$.", f"Se restan los exponentes: ${m}-({k})={m - k}$: " + RO(f"${b}^{{{m - k}}}$") + ".")


def pot08_e(r):
    b, m, k = r.randint(2, 5), r.randint(2, 4), r.randint(2, 4)
    q = nom(r)
    return E("M", f"{q} calculó $({b}^{m})^{k}={b}^{{{m + k}}}$.", f"En la potencia de una potencia se multiplican: " + RO(f"${b}^{{{m * k}}}$") + ".")


def pot09_e(r):
    a = r.randint(2, 5)
    q = nom(r)
    return E("A", f"{q} redujo $\\dfrac{{x^{a}\\cdot x^{{-2}}}}{{x^{{-1}}}}=x^{{{a - 2 - 1}}}$.",
             f"Dividir por $x^{{-1}}$ suma $1$ al exponente: $x^{{{a}-2-(-1)}}=" + RO(f"x^{{{a - 1}}}") + "$.")


def pot10_e(r):
    m, e = r.randint(11, 99), r.randint(3, 6)
    q = nom(r)
    return E("M", f"{q} escribió $0{{,}}{'0' * (e - 1)}{m}$ en notación científica como ${m}\\cdot10^{{-{e}}}$.",
             f"La mantisa debe estar entre $1$ y $10$: " + RO(f"${d(m / 10, 1)}\\cdot10^{{-{e}}}$") + ".")


def pot10_c(r):
    m, e = r.choice([(7, -7), (1, -9), (5, -5), (2, -10)])
    obj = {-7: "un virus", -9: "una molécula pequeña", -5: "una célula", -10: "un átomo"}[e]
    return C("B", f"El tamaño de {obj} es del orden de ${m}\\cdot10^{{{e}}}$ m. Escríbelo como número decimal.",
             RO(f"$0{{,}}{'0' * (-e - 1)}{m}$") + " m.")


def pot11_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    e1, e2 = r.randint(3, 8), r.randint(3, 8)
    q = nom(r)
    p = a * b
    return E("M", f"{q} multiplicó $({a}\\cdot10^{e1})\\cdot({b}\\cdot10^{e2})={p}\\cdot10^{{{e1 * e2}}}$.",
             f"Se multiplican mantisas y se suman exponentes: ${p}\\cdot10^{{{e1 + e2}}}=" + RO(f"{d(p / 10, 1) if p >= 10 else p}\\cdot10^{{{e1 + e2 + (1 if p >= 10 else 0)}}}") + "$.")


def pot12_c(r):
    p, k = r.choice([(1000, 2), (500, 3), (2000, 2)])
    h = r.randint(3, 6)
    return C("M", f"Una colonia de ${n(p)}$ bacterias se duplica cada hora. Escribe una expresión con potencias para la cantidad después "
                  f"de $t$ horas y calcula la cantidad tras ${h}$ horas.",
             f"$N(t)={n(p)}\\cdot2^t$; $N({h})=" + RO(n(p * 2 ** h)) + "$ bacterias.", hab="Modelar")


def pot13_d(r):
    return D("A", "Una hoja de papel tiene $0{,}1$ mm de grosor. Si se pudiera doblar $42$ veces, el grosor sería $0{,}1\\cdot2^{42}$ mm. "
                  "Sabiendo que $2^{10}\\approx10^3$, estima ese grosor en kilómetros.",
             "$2^{42}=4\\cdot(2^{10})^4\\approx4\\cdot10^{12}$; grosor $\\approx4\\cdot10^{11}$ mm $=" + RO("4\\cdot10^{5}") + "$ km (llega a la Luna).",
             hab="Resolver problemas")


# ================================================================== 1M-ALG-PNOT · productos notables
def pnot01_e(r):
    a, b, m, k = r.randint(2, 6), r.randint(2, 6), r.randint(2, 4), r.randint(2, 4)
    q = nom(r)
    return E("B", f"{q} multiplicó ${a}x^{m}\\cdot{b}x^{k}={a * b}x^{{{m * k}}}$.", f"Se suman los exponentes: " + RO(f"${a * b}x^{{{m + k}}}$") + ".")


def pnot02_e(r):
    a, b, c = r.randint(2, 5), r.randint(2, 6), r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} calculó ${a}x({b}x-{c})={a * b}x^2-{c}$.", f"El ${a}x$ multiplica a ambos términos: " + RO(f"${a * b}x^2-{a * c}x$") + ".")


def pnot03_e(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    q = nom(r)
    return E("M", f"{q} multiplicó $(x+{a})(x-{b})=x^2-{a * b}$.",
             f"Faltan los términos centrales: $x^2-{b}x+{a}x-{a * b}=" + RO(poli(1, a - b, -a * b)) + "$." if a != b else None)


def pnot04_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} escribió $(x+{a})^2=x^2+{a * a}$.", f"Falta el doble producto: " + RO(f"$x^2+{2 * a}x+{a * a}$") + ".")


def pnot04_c(r):
    a, k = r.randint(5, 12), r.randint(1, 3)
    return C("M", f"Un jardín cuadrado de ${a}$ m de lado se agranda ${k}$ m por cada lado (el lado pasa a ${a + k}$ m). "
                  f"¿Cuántos m$^2$ aumenta su área? Usa el cuadrado de binomio.",
             f"$({a}+{k})^2-{a}^2=2\\cdot{a}\\cdot{k}+{k}^2=" + RO(str(2 * a * k + k * k)) + "$ m$^2$.", hab="Modelar")


def pnot05_d(r):
    a = r.randint(21, 49)
    return D("M", f"Calcula mentalmente ${a}\\cdot{100 - a}$ usando una suma por diferencia. (Pista: $50+{a - 50 if a > 50 else 50 - a}$ y "
                  f"$50-{abs(a - 50)}$.)",
             f"$(50-{50 - a})(50+{50 - a})=2{{.}}500-{(50 - a) ** 2}=" + RO(n(a * (100 - a))) + "$.")


def pnot06_e(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    if a == b:
        return None
    q = nom(r)
    return E("M", f"{q} calculó $(x+{a})(x+{b})=x^2+{a * b}x+{a + b}$.",
             f"La suma va con $x$ y el producto es el término libre: " + RO(f"$x^2+{a + b}x+{a * b}$") + "." if a * b != a + b else None)


def pnot07_e(r):
    a = r.randint(2, 4)
    q = nom(r)
    return E("A", f"{q} escribió $(x+{a})^3=x^3+{a ** 3}$.", f"Cubo de binomio: " + RO(f"$x^3+{3 * a}x^2+{3 * a * a}x+{a ** 3}$") + ".")


def pnot08_d(r):
    k = r.randint(4, 6)
    fila = [math.comb(k, i) for i in range(k + 1)]
    return D("A", f"Usando el triángulo de Pascal, ¿cuál es el coeficiente de $x^{k - 2}$ en $(x+1)^{k}$? ¿Cuánto suman todos los coeficientes?",
             f"Fila ${k}$: ${', '.join(map(str, fila))}$. Coeficiente " + RO(f"${fila[2]}$") + "; suma " + RO(f"$2^{k}={2 ** k}$") + ".")


# ================================================================== 1M-ALG-FACT
def fact01_e(r):
    a, b, k = r.randint(2, 6), r.randint(2, 6), r.choice([2, 3, 4])
    q = nom(r)
    return E("B", f"{q} factorizó ${a * k}x^2+{b * k}x={k}(x^2+{b * k}x)$.",
             f"El factor común es ${k}x$ y se divide cada término: " + RO(f"${k}x({a}x+{b})$") + "." if math.gcd(a, b) == 1 else None)


def fact02_e(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    q = nom(r)
    return E("M", f"{q} factorizó $x(a+{a})+{b}(a+{a})=(x+{b})(a+{a})^2$.", "El factor común aparece una sola vez: " + RO(f"$(a+{a})(x+{b})$") + ".")


def fact03_d(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return D("M", f"Factoriza $ax+{b}a+{a}x+{a * b}$ agrupando. ¿Funciona si agrupas el primer término con el tercero?",
             f"$a(x+{b})+{a}(x+{b})=" + RO(f"(x+{b})(a+{a})") + f"$. Sí: $x(a+{a})+{b}(a+{a})$ da lo mismo.")


def fact04_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} factorizó $x^2+{a * a}=(x+{a})^2$.",
             f"$(x+{a})^2=x^2+{2 * a}x+{a * a}$: falta el término central. $x^2+{a * a}$ " + RO("no se factoriza en los reales") + ".")


def fact05_e(r):
    a, b = r.randint(2, 7), r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} factorizó ${a * a}x^2-{b * b}=({a}x-{b})^2$.", f"Es diferencia de cuadrados: " + RO(f"$({a}x+{b})({a}x-{b})$") + ".")


def fact05_c(r):
    a = r.randint(6, 15)
    b = r.randint(1, a - 2)
    return C("M", f"A un cuadrado de ${a}$ cm de lado se le recorta un cuadrado de ${b}$ cm de lado en una esquina. Usa una diferencia de "
                  f"cuadrados para calcular el área que queda.",
             f"${a}^2-{b}^2=({a}+{b})({a}-{b})={a + b}\\cdot{a - b}=" + RO(str(a * a - b * b)) + "$ cm$^2$.", hab="Modelar")


def fact06_e(r):
    p, s_ = r.randint(2, 7), r.randint(2, 7)
    if p * s_ == p + s_:
        return None
    q = nom(r)
    return E("M", f"{q} factorizó $x^2+{p + s_}x+{p * s_}=(x+{p + s_})(x+1)$.",
             f"Se buscan dos números que sumen ${p + s_}$ y multipliquen ${p * s_}$: " + RO(f"$(x+{p})(x+{s_})$") + ".")


def fact07_e(r):
    a = r.randint(2, 5)
    q = nom(r)
    return E("A", f"{q} factorizó $x^3+{a ** 3}=(x+{a})(x^2+{a * a})$.",
             f"Suma de cubos: " + RO(f"$(x+{a})(x^2-{a}x+{a * a})$") + ".")


def fact08_e(r):
    a, b = r.choice([(2, 3), (3, 2), (2, 5)])
    c = r.randint(1, 4)
    # (ax+b)(x+c) = a x^2 + (ac+b) x + bc
    q = nom(r)
    return E("A", f"{q} factorizó ${poli(a, a * c + b, b * c)}=(x+{b})(x+{c})$.",
             f"Multiplicando se obtiene $x^2+{b + c}x+{b * c}$, no lo pedido. Correcto: " + RO(f"$({a}x+{b})(x+{c})$") + ".")


def fact09_d(r):
    a = r.randint(2, 4)
    return D("A", f"Factoriza completamente $x^4-{a ** 4}$. ¿Cuántas veces aplicaste diferencia de cuadrados?",
             f"$(x^2+{a * a})(x^2-{a * a})=" + RO(f"(x^2+{a * a})(x+{a})(x-{a})") + "$: dos veces.")


# ================================================================== 1M-ALG-SIST
def sist01_e(r):
    x, y = r.randint(-3, 5), r.randint(-3, 5)
    a, b = r.randint(1, 3), r.randint(1, 3)
    q = nom(r)
    return E("M", f"Para el sistema $x+y={x + y}$, ${sg(a)}-{sg(b, 'y')}={a * x - b * y}$, {q} dice que $({y},{x})$ es solución porque cumple la primera ecuación.",
             f"Debe cumplir ambas: ${a}\\cdot{par(y)}-{b}\\cdot{par(x)}={a * y - b * x}\\ne{a * x - b * y}$. La solución es " + RO(f"$({x},{y})$") + "." if a * y - b * x != a * x - b * y else None)


def sist02_e(r):
    a, b, c = r.randint(1, 4), r.randint(1, 4), r.randint(1, 9)
    k = r.randint(2, 3)
    q = nom(r)
    return E("M", f"{q} dice que el sistema ${a}x+{b}y={c}$, ${a * k}x+{b * k}y={c * k + 1}$ tiene infinitas soluciones «porque las ecuaciones se parecen».",
             "Los coeficientes son proporcionales pero los términos libres no: son rectas paralelas, " + RO("sin solución") + ".")


def sist03_d(r):
    a, b = r.randint(1, 4), r.randint(1, 4)
    return D("A", f"¿Para qué valor de $k$ el sistema ${a}x+{b}y=5$, $kx+{2 * b}y=7$ no tiene solución?",
             f"Las rectas deben ser paralelas: $\\dfrac{{k}}{{{a}}}=\\dfrac{{{2 * b}}}{{{b}}}$, " + RO(f"$k={2 * a}$") + " (y $10\\ne7$).")


def sist04_e(r):
    x, y = r.randint(1, 5), r.randint(1, 5)
    a = r.randint(2, 4)
    q = nom(r)
    return E("M", f"Para resolver $y={a}x-{a * x - y}$, $x+y={x + y}$, {q} sustituyó: $x+{a}x-{a * x - y}={x + y}$, y luego escribió ${a}x={x + y + a * x - y}$.",
             f"Hay que juntar $x+{a}x={a + 1}x$: ${a + 1}x={x + y + a * x - y}$, $x=" + RO(str(x)) + f"$ e $y=" + RO(str(y)) + "$.")


def sist06_e(r):
    x, y = r.randint(1, 6), r.randint(1, 6)
    q = nom(r)
    return E("M", f"Para resolver $x+y={x + y}$ y $x-y={x - y}$, {q} restó las ecuaciones y obtuvo $2x={(x + y) - (x - y)}$.",
             f"Al restar se elimina $x$: $2y={2 * y}$. Al sumar, $2x={2 * x}$. Solución " + RO(f"$({x},{y})$") + ".")


def sist07_c(r):
    a, b = r.randint(5, 15), r.randint(5, 15)
    pa, pb = r.choice([(1500, 2500), (1200, 2000), (2000, 3000)])
    return C("M", f"En un cine se vendieron ${a + b}$ entradas, de niño a $\\${n(pa)}$ y de adulto a $\\${n(pb)}$, y se recaudaron "
                  f"$\\${n(a * pa + b * pb)}$. ¿Cuántas de cada tipo se vendieron?",
             f"$x+y={a + b}$, ${n(pa)}x+{n(pb)}y={n(a * pa + b * pb)}$: " + RO(f"${a}$ de niño y ${b}$ de adulto") + ".", hab="Modelar")


# ================================================================== 1M-ALG-RECTA
def rec02_e(r):
    x1, y1 = r.randint(-3, 3), r.randint(-3, 3)
    dx, dy = r.choice([(3, 4), (6, 8), (5, 12)])
    q = nom(r)
    return E("M", f"{q} calculó la distancia entre $({x1},{y1})$ y $({x1 + dx},{y1 + dy})$ como ${dx}+{dy}={dx + dy}$.",
             f"Se usa Pitágoras: $\\sqrt{{{dx}^2+{dy}^2}}=" + RO(str(int(math.hypot(dx, dy)))) + "$.")


def rec03_e(r):
    m = r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} dice que la recta $y={m}x$ es menos inclinada que $y=-{m + 2}x$ porque ${m}>-{m + 2}$.",
             f"La inclinación depende del valor absoluto: $|-{m + 2}|>{m}$, así que " + RO(f"$y=-{m + 2}x$ es más inclinada") + ".")


def rec04_e(r):
    a, b, c = r.randint(2, 5), r.randint(2, 6), r.randint(1, 9)
    if a == b:
        return None
    q = nom(r)
    return E("M", f"Para escribir ${a}x+{b}y={c}$ en forma explícita, {q} escribió $y=-{a}x+{c}$.",
             f"Hay que dividir todo por ${b}$: " + RO(f"$y=-{rq(F(a, b))}x+{rq(F(c, b))}$") + ".")


def rec05_e(r):
    m, x0, y0 = r.randint(2, 4), r.randint(1, 4), r.randint(1, 6)
    q = nom(r)
    return E("M", f"{q} escribió la recta de pendiente ${m}$ que pasa por $({x0},{y0})$ como $y-{x0}={m}(x-{y0})$.",
             f"Se usa $y-y_0=m(x-x_0)$: $y-{y0}={m}(x-{x0})$, es decir, " + RO(f"$y={poli(m, y0 - m * x0)}$") + ".")


def rec06_c(r):
    a, b = r.randint(20, 40), r.randint(3, 8)
    t1, t2 = 2, 5
    return C("M", f"Un estanque tiene ${a + b * t1}$ L a los ${t1}$ minutos y ${a + b * t2}$ L a los ${t2}$ minutos, llenándose a ritmo constante. "
                  f"Encuentra la ecuación de la recta $V(t)$ y la cantidad inicial.",
             f"Pendiente $\\dfrac{{{b * (t2 - t1)}}}{{{t2 - t1}}}={b}$: $V(t)={b}t+{a}$; inicial " + RO(f"${a}$ L") + ".", hab="Modelar")


def rec07_e(r):
    a, b, c = r.randint(1, 5), r.randint(1, 5), r.randint(1, 9)
    if a == b:
        return None
    q = nom(r)
    return E("M", f"{q} dice que la pendiente de ${a}x+{b}y-{c}=0$ es ${a}$.", f"Despejando $y$: $m=-\\dfrac{{A}}{{B}}=" + RO(f"-{rq(F(a, b))}") + "$.")


def rec08_e(r):
    k = r.randint(-5, 5)
    q = nom(r)
    return E("M", f"{q} dice que la recta $x={k}$ es horizontal.", f"Todos sus puntos tienen abscisa ${k}$: es " + RO("vertical") + ".")


def rec09_d(r):
    m = r.randint(2, 4)
    return D("A", f"¿Qué condición cumplen las pendientes de dos rectas perpendiculares? Da la pendiente de una recta perpendicular a $y={m}x+1$.",
             f"Su producto es $-1$: " + RO(f"$m=-\\dfrac{{1}}{{{m}}}$") + ".")


# ================================================================== 1M-EST
def agru01_e(r):
    a, w = r.randint(10, 40), r.choice([5, 10])
    q = nom(r)
    return E("B", f"{q} dice que la marca de clase del intervalo $[{a},{a + w}[$ es ${a + w}$.", f"Es el punto medio: " + RO(f"${d(a + w / 2, 1)}$") + ".")


def agru03_e(r):
    ms, fs = [15, 25, 35], [r.randint(2, 8) for _ in range(3)]
    q = nom(r)
    m = sum(a * b for a, b in zip(ms, fs)) / sum(fs)
    return E("M", f"Con marcas de clase $15, 25, 35$ y frecuencias ${', '.join(map(str, fs))}$, {q} calculó la media como $\\dfrac{{15+25+35}}{{3}}=25$.",
             f"Hay que ponderar: $\\dfrac{{{sum(a * b for a, b in zip(ms, fs))}}}{{{sum(fs)}}}\\approx" + RO(d(m, 2)) + "$.")


def agru04_c(r):
    return C("M", "En una tabla de datos agrupados, el intervalo con mayor frecuencia es $[160,170[$ cm. ¿Qué se puede decir de la moda de las estaturas?",
             "La moda está en el " + RO("intervalo modal $[160,170[$") + "; con la fórmula se estima un valor dentro de él.")


def agru06_e(r):
    q = nom(r)
    return E("M", f"{q} dice que la ojiva de una tabla puede bajar en algún tramo.", "La ojiva se arma con frecuencias acumuladas: " + RO("nunca baja") + ".")


def dos01_e(r):
    a, b, c, e = [r.randint(5, 20) for _ in range(4)]
    q = nom(r)
    return E("M", f"En una tabla de doble entrada, ${a}$ hombres y ${b}$ mujeres prefieren té; ${c}$ hombres y ${e}$ mujeres, café. {q} dice que "
                  f"el porcentaje de hombres que prefiere té es $\\dfrac{{{a}}}{{{a + b + c + e}}}\\cdot100$.",
             f"Se divide por el total de hombres: $\\dfrac{{{a}}}{{{a + c}}}\\cdot100\\approx" + RO(f"{d(100 * a / (a + c), 1)}\\%") + "$.")


def dos04_e(r):
    q = nom(r)
    return E("M", f"{q} observa que en una nube de puntos las ventas de helados y los ahogamientos aumentan juntos, y concluye que los helados causan ahogamientos.",
             "Correlación no implica causalidad: ambas aumentan con el calor. " + RO("La conclusión no es válida") + ".")


def dos06_d(r):
    return D("A", "En un curso, quienes duermen más horas tienden a tener mejores notas. ¿Significa que dormir más sube las notas? ¿Qué otra explicación podría haber?",
             "No necesariamente: hay " + RO("relación, pero no se prueba causa") + "; otra variable (por ejemplo, la rutina de estudio) podría influir en ambas.")


def prob01_e(r):
    a, b, ab = r.randint(10, 20), r.randint(10, 20), r.randint(3, 8)
    q = nom(r)
    return E("M", f"En un curso, ${a}$ juegan fútbol, ${b}$ básquetbol y ${ab}$ ambos. {q} dice que ${a + b}$ practican al menos uno.",
             f"Los ${ab}$ se contaron dos veces: ${a}+{b}-{ab}=" + RO(str(a + b - ab)) + "$.")


def prob02_e(r):
    q = nom(r)
    return E("M", f"Al lanzar un dado, {q} calculó $P(\\text{{par o mayor que }}3)=\\dfrac{{3}}{{6}}+\\dfrac{{3}}{{6}}=1$.",
             "$\\{4,6\\}$ está en ambos: $\\dfrac{3}{6}+\\dfrac{3}{6}-\\dfrac{2}{6}=" + RO("\\dfrac{2}{3}") + "$.")


def prob03_e(r):
    p, q_ = r.choice([(F(1, 2), F(1, 6)), (F(1, 2), F(1, 2)), (F(1, 6), F(1, 6))])
    q = nom(r)
    return E("M", f"{q} dice que la probabilidad de obtener cara en una moneda y un $6$ en un dado es $\\dfrac{{1}}{{2}}+\\dfrac{{1}}{{6}}$.",
             "Son independientes y se pide que ocurran ambos: se multiplica, $\\dfrac{1}{2}\\cdot\\dfrac{1}{6}=" + RO("\\dfrac{1}{12}") + "$.")


def prob04_e(r):
    a, b = r.randint(3, 6), r.randint(3, 6)
    q = nom(r)
    return E("A", f"Una bolsa tiene ${a}$ rojas y ${b}$ azules. Se sacan dos sin reposición. {q} calculó $P(\\text{{dos rojas}})=\\left(\\dfrac{{{a}}}{{{a + b}}}\\right)^2$.",
             f"Sin reposición cambia el total: $\\dfrac{{{a}}}{{{a + b}}}\\cdot\\dfrac{{{a - 1}}}{{{a + b - 1}}}=" + RO(rq(F(a * (a - 1), (a + b) * (a + b - 1)))) + "$.")


def prob05_c(r):
    p = r.choice([F(7, 10), F(4, 5), F(3, 5)])
    return C("M", f"Un equipo gana un partido con probabilidad ${rq(p)}$, independiente de los demás. ¿Cuál es la probabilidad de ganar al menos uno de dos partidos?",
             f"$1-P(\\text{{perder ambos}})=1-\\left({rq(1 - p)}\\right)^2=" + RO(rq(1 - (1 - p) ** 2)) + "$", act="problema_no_rutinario")


def prob06_d(r):
    k = r.randint(3, 5)
    return D("A", f"En una tabla de Galton de ${k}$ filas, cada bolita va a la izquierda o a la derecha con igual probabilidad. ¿Cuántos caminos llegan al casillero central (o a cada uno de los dos centrales)?",
             f"Son los números del triángulo de Pascal en la fila ${k}$: " + RO(f"${math.comb(k, k // 2)}$") + f" caminos de un total de $2^{k}={2 ** k}$.")


# ================================================================== 1M-GEO
def hom02_e(r):
    k = r.choice([2, 3])
    q = nom(r)
    return E("M", f"{q} dice que una homotecia de razón $-{k}$ reduce la figura «porque la razón es negativa».",
             f"El signo indica que la imagen queda al otro lado del centro; el tamaño se multiplica por $|-{k}|={k}$: " + RO("se amplía") + ".")


def hom03_e(r):
    x, y, k = r.randint(1, 5), r.randint(1, 5), r.choice([2, 3, -2])
    q = nom(r)
    return E("M", f"{q} aplicó una homotecia de centro en el origen y razón ${k}$ a $P({x},{y})$ y obtuvo $({x + k},{y + k})$.",
             f"Se multiplican las coordenadas por la razón: " + RO(f"$({k * x},{k * y})$") + ".")


def hom04_e(r):
    k, A = r.choice([2, 3]), r.randint(5, 20)
    q = nom(r)
    return E("M", f"Una figura de ${A}$ cm$^2$ se amplía con razón ${k}$. {q} dice que la nueva área es ${k * A}$ cm$^2$.",
             f"El área se multiplica por $k^2={k * k}$: " + RO(f"${k * k * A}$ cm$^2$") + ".")


def hom06_c(r):
    e = r.choice([50, 100, 200])
    m = r.randint(3, 15)
    return C("B", f"En una maqueta a escala $1:{e}$, un edificio mide ${m}$ cm de alto. ¿Cuál es su altura real en metros?",
             f"${m}\\cdot{e}={m * e}$ cm $=" + RO(d(m * e / 100, 1)) + "$ m.")


def sem02_e(r):
    k = r.choice([2, 3])
    q = nom(r)
    return E("M", f"Dos cubos son semejantes con razón ${k}$. {q} dice que el volumen del mayor es ${k}$ veces el del menor.",
             f"Los volúmenes están en razón $k^3$: " + RO(f"${k ** 3}$ veces") + ".")


def sem03_e(r):
    q = nom(r)
    return E("M", f"{q} dice que dos triángulos con dos lados proporcionales son semejantes.",
             "Falta que el ángulo comprendido entre esos lados sea igual (criterio LAL), o que el tercer lado también sea proporcional (LLL). " + RO("No basta") + ".")


def sem05_e(r):
    a, b, c = r.randint(2, 6), r.randint(3, 8), r.randint(2, 6)
    q = nom(r)
    return E("M", f"Con el teorema de Tales, {q} planteó $\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{{c}}}$ cuando los segmentos correspondientes eran ${a}$ con ${c}$ y ${b}$ con $x$.",
             f"Se comparan los correspondientes: $\\dfrac{{{a}}}{{{c}}}=\\dfrac{{{b}}}{{x}}$, $x=" + RO(rq(F(b * c, a))) + "$.")


def sem06_e(r):
    p, q_ = r.randint(2, 9), r.randint(2, 9)
    if p == q_ or math.isqrt(p * q_) ** 2 == p * q_:
        return None
    q = nom(r)
    return E("A", f"En un triángulo rectángulo, la altura divide la hipotenusa en ${p}$ y ${q_}$. {q} calculó la altura como $\\sqrt{{{p}+{q_}}}$.",
             f"Teorema de Euclides: $h^2=p\\cdot q$, $h=\\sqrt{{{p * q_}}}\\approx" + RO(d(math.sqrt(p * q_), 2)) + "$.")


def sem07_c(r):
    h, s = r.choice([(2, 3), (1.5, 2), (1.8, 2.4)])
    S = r.randint(6, 20)
    return C("M", f"Una persona de ${d(h, 1)}$ m proyecta una sombra de ${d(s, 1)}$ m. A la misma hora, un árbol proyecta una sombra de ${S}$ m. ¿Cuánto mide el árbol?",
             f"$\\dfrac{{x}}{{{S}}}=\\dfrac{{{d(h, 1)}}}{{{d(s, 1)}}}$: $x=" + RO(d(h * S / s, 2)) + "$ m.")


def cono02_e(r):
    a, h = r.randint(3, 9), r.randint(4, 12)
    q = nom(r)
    return E("M", f"{q} calculó el volumen de una pirámide de base cuadrada de lado ${a}$ y altura ${h}$ como ${a}^2\\cdot{h}={a * a * h}$.",
             f"Falta dividir por $3$: $V=\\dfrac{{{a * a}\\cdot{h}}}{{3}}" + ("=" + RO(n(a * a * h // 3)) if a * a * h % 3 == 0 else "\\approx" + RO(d(a * a * h / 3, 2))) + "$.")


def cono04_e(r):
    rr, g = r.randint(2, 6), r.randint(7, 12)
    q = nom(r)
    return E("A", f"{q} calculó el área lateral de un cono de radio ${rr}$ y generatriz ${g}$ como $\\pi\\cdot{rr}^2\\cdot{g}$.",
             f"Área lateral $=\\pi r g=" + RO(f"{rr * g}\\pi") + "$.")


def cono05_c(r):
    rr, h = r.randint(3, 6), r.randint(8, 15)
    return C("M", f"Un barquillo de helado tiene forma de cono de ${rr}$ cm de radio y ${h}$ cm de altura. ¿Cuántos cm$^3$ de helado caben (sin contar lo que sobresale)?",
             f"$V=\\dfrac{{\\pi\\cdot{rr}^2\\cdot{h}}}{{3}}=" + RO(f"{rq(F(rr * rr * h, 3))}\\pi") + f"\\approx{d(math.pi * rr * rr * h / 3, 1)}$ cm$^3$.")


def cono06_d(r):
    rr, h = r.randint(2, 5), r.randint(4, 9)
    return D("A", f"Un cono y un cilindro tienen igual radio (${rr}$) y altura (${h}$). ¿Cuántos conos llenos de agua se necesitan para llenar el cilindro?",
             f"$V_{{cil}}=\\pi r^2h$ y $V_{{cono}}=\\dfrac{{\\pi r^2h}}{{3}}$: " + RO("$3$ conos") + ".")


PLANTILLAS = {
    "1M-NUM-RAC-01": [rac01_d], "1M-NUM-RAC-02": [rac02_e], "1M-NUM-RAC-03": [rac03_e], "1M-NUM-RAC-04": [rac04_e],
    "1M-NUM-RAC-05": [rac05_e, rac05_d], "1M-NUM-RAC-06": [rac06_e], "1M-NUM-RAC-07": [rac07_c],
    "1M-NUM-POT-01": [pot01_e], "1M-NUM-POT-02": [pot02_e], "1M-NUM-POT-03": [pot03_e], "1M-NUM-POT-04": [pot04_e],
    "1M-NUM-POT-05": [pot05_e, pot05_d], "1M-NUM-POT-06": [pot06_e], "1M-NUM-POT-07": [pot07_e], "1M-NUM-POT-08": [pot08_e],
    "1M-NUM-POT-09": [pot09_e], "1M-NUM-POT-10": [pot10_e, pot10_c], "1M-NUM-POT-11": [pot11_e], "1M-NUM-POT-12": [pot12_c],
    "1M-NUM-POT-13": [pot13_d],
    "1M-ALG-PNOT-01": [pnot01_e], "1M-ALG-PNOT-02": [pnot02_e], "1M-ALG-PNOT-03": [pnot03_e], "1M-ALG-PNOT-04": [pnot04_e, pnot04_c],
    "1M-ALG-PNOT-05": [pnot05_d], "1M-ALG-PNOT-06": [pnot06_e], "1M-ALG-PNOT-07": [pnot07_e], "1M-ALG-PNOT-08": [pnot08_d],
    "1M-ALG-FACT-01": [fact01_e], "1M-ALG-FACT-02": [fact02_e], "1M-ALG-FACT-03": [fact03_d], "1M-ALG-FACT-04": [fact04_e],
    "1M-ALG-FACT-05": [fact05_e, fact05_c], "1M-ALG-FACT-06": [fact06_e], "1M-ALG-FACT-07": [fact07_e], "1M-ALG-FACT-08": [fact08_e],
    "1M-ALG-FACT-09": [fact09_d],
    "1M-ALG-SIST-01": [sist01_e], "1M-ALG-SIST-02": [sist02_e], "1M-ALG-SIST-03": [sist03_d], "1M-ALG-SIST-04": [sist04_e],
    "1M-ALG-SIST-06": [sist06_e], "1M-ALG-SIST-07": [sist07_c],
    "1M-ALG-RECTA-02": [rec02_e], "1M-ALG-RECTA-03": [rec03_e], "1M-ALG-RECTA-04": [rec04_e], "1M-ALG-RECTA-05": [rec05_e],
    "1M-ALG-RECTA-06": [rec06_c], "1M-ALG-RECTA-07": [rec07_e], "1M-ALG-RECTA-08": [rec08_e], "1M-ALG-RECTA-09": [rec09_d],
    "1M-EST-AGRU-01": [agru01_e], "1M-EST-AGRU-03": [agru03_e], "1M-EST-AGRU-04": [agru04_c], "1M-EST-AGRU-06": [agru06_e],
    "1M-EST-DOS-01": [dos01_e], "1M-EST-DOS-04": [dos04_e], "1M-EST-DOS-06": [dos06_d],
    "1M-EST-PROB-01": [prob01_e], "1M-EST-PROB-02": [prob02_e], "1M-EST-PROB-03": [prob03_e], "1M-EST-PROB-04": [prob04_e],
    "1M-EST-PROB-05": [prob05_c], "1M-EST-PROB-06": [prob06_d],
    "1M-GEO-HOM-02": [hom02_e], "1M-GEO-HOM-03": [hom03_e], "1M-GEO-HOM-04": [hom04_e], "1M-GEO-HOM-06": [hom06_c],
    "1M-GEO-SEM-02": [sem02_e], "1M-GEO-SEM-03": [sem03_e], "1M-GEO-SEM-05": [sem05_e], "1M-GEO-SEM-06": [sem06_e],
    "1M-GEO-SEM-07": [sem07_c],
    "1M-GEO-CONO-02": [cono02_e], "1M-GEO-CONO-04": [cono04_e], "1M-GEO-CONO-05": [cono05_c], "1M-GEO-CONO-06": [cono06_d],
}
