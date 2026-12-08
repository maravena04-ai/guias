"""variedad_3m.py · Plantillas de variedad para 3° medio (ver variedad.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n
from variedad_7b import C, D, E, RO, nom
from variedad_8b import rq


# ================================================================== 3M-NUM-COMP
def comp01_e(r):
    q = nom(r)
    return E("B", f"{q} escribió $i^2=1$.", "Por definición $i=\\sqrt{-1}$, así que " + RO("$i^2=-1$") + ".")


def comp02_e(r):
    k = r.randint(10, 60)
    q = nom(r)
    res = ["1", "i", "-1", "-i"][k % 4]
    return E("M", f"{q} calculó $i^{{{k}}}$ dividiendo ${k}$ por $2$ y dijo que da ${'1' if k % 2 == 0 else 'i'}$." if res not in ("1", "i") else None,
             f"Las potencias de $i$ se repiten cada $4$: ${k}=4\\cdot{k // 4}+{k % 4}$, así $i^{{{k}}}=i^{{{k % 4}}}=" + RO(res) + "$.")


def comp03_e(r):
    a, b = r.randint(-6, 6), r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} dice que la parte imaginaria de $z={a}+{b}i$ es ${b}i$.", f"La parte imaginaria es el número real que acompaña a $i$: " + RO(f"$\\operatorname{{Im}}(z)={b}$") + ".")


def comp05_e(r):
    a, b, c, e = [r.randint(-6, 6) for _ in range(4)]
    q = nom(r)
    return E("B", f"{q} calculó $({a}{'+' if b >= 0 else ''}{b}i)-({c}{'+' if e >= 0 else ''}{e}i)={a - c}{'+' if b + e >= 0 else ''}{b + e}i$.",
             f"Se restan también las partes imaginarias: " + RO(f"${a - c}{'+' if b - e >= 0 else ''}{b - e}i$") + "." if e != 0 else None)


def comp07_e(r):
    a, b, c, e = r.randint(1, 5), r.randint(1, 5), r.randint(1, 5), r.randint(1, 5)
    q = nom(r)
    re, im = a * c - b * e, a * e + b * c
    return E("M", f"{q} multiplicó $({a}+{b}i)({c}+{e}i)={a * c}+{b * e}i$.",
             f"Se distribuye todo y $i^2=-1$: ${a * c}+{a * e}i+{b * c}i+{b * e}i^2=" + RO(f"{re}{'+' if im >= 0 else ''}{im}i") + "$.")


def comp08_e(r):
    a, b = r.randint(1, 6), r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} dice que el conjugado de ${a}+{b}i$ es $-{a}-{b}i$.", f"Solo cambia el signo de la parte imaginaria: " + RO(f"${a}-{b}i$") + ".")


def comp09_e(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    q = nom(r)
    return E("M", f"{q} calculó el módulo de ${a}+{b}i$ como ${a + b}$.", f"$|z|=\\sqrt{{{a}^2+{b}^2}}=" + RO(str(int(math.hypot(a, b)))) + "$.")


def comp10_e(r):
    a, b, c = r.randint(1, 6), r.randint(2, 6), r.randint(1, 4)
    q = nom(r)
    return E("A", f"Para dividir $\\dfrac{{{a}+{b}i}}{{{c}+i}}$, {q} dividió parte real con parte real e imaginaria con imaginaria.",
             f"Se amplifica por el conjugado $({c}-i)$: $\\dfrac{{({a}+{b}i)({c}-i)}}{{{c * c + 1}}}=" + RO(f"\\dfrac{{{a * c + b}}}{{{c * c + 1}}}{'+' if b * c - a >= 0 else '-'}\\dfrac{{{abs(b * c - a)}}}{{{c * c + 1}}}i") + "$.")


def comp13_d(r):
    k = r.randint(2, 9)
    return D("A", f"¿Qué números complejos cumplen $x^2=-{k * k}$? ¿Por qué no hay soluciones reales?",
             f"Ningún real al cuadrado es negativo. En los complejos: " + RO(f"$x=\\pm{k}i$") + ".")


# ================================================================== 3M-ALG-FEXP
def fexp01_e(r):
    b = r.choice([2, 3, 4])
    q = nom(r)
    return E("B", f"{q} calculó $f(3)$ para $f(x)={b}^x$ como ${b}\\cdot3={3 * b}$.", f"$f(3)={b}^3=" + RO(str(b ** 3)) + "$.")


def fexp02_e(r):
    q = nom(r)
    return E("M", f"{q} dice que la función $f(x)=2^x$ corta al eje $X$ cuando $x$ es muy negativo.",
             "$2^x>0$ para todo $x$: se acerca al eje $X$ sin tocarlo (asíntota $y=0$). " + RO("Nunca lo corta") + ".")


def fexp03_e(r):
    k = r.randint(1, 5)
    q = nom(r)
    return E("M", f"{q} dice que la asíntota de $f(x)=2^x+{k}$ es $y=0$.", f"La traslación vertical mueve la asíntota: " + RO(f"$y={k}$") + ".")


def fexp04_e(r):
    a, k = r.choice([(2, 5), (3, 4), (5, 3)])
    q = nom(r)
    return E("M", f"Para resolver ${a}^x={a ** k}$, {q} dividió: $x=\\dfrac{{{a ** k}}}{{{a}}}={a ** (k - 1)}$.", f"Se iguala la base: ${a ** k}={a}^{k}$, " + RO(f"$x={k}$") + ".")


def fexp06_c(r):
    p, a = r.choice([(5, 20000), (8, 15000), (3, 50000)])
    t = r.randint(3, 8)
    return C("M", f"Una ciudad tiene ${n(a)}$ habitantes y crece un ${p}\\%$ anual. Escribe el modelo y estima la población en ${t}$ años.",
             f"$P(t)={n(a)}\\cdot{d(1 + p / 100, 2)}^t$; $P({t})\\approx" + RO(n(round(a * (1 + p / 100) ** t))) + "$ habitantes.", hab="Modelar")


def fexp07_d(r):
    v = r.choice([5, 8, 10, 30])
    return D("A", f"Una sustancia tiene vida media de ${v}$ años. ¿Qué fracción queda después de ${3 * v}$ años? ¿Cuándo queda menos del $1\\%$?",
             f"Tras $3$ vidas medias: " + RO("$\\left(\\dfrac12\\right)^3=\\dfrac18$") + f". Como $\\left(\\dfrac12\\right)^7<0{{,}}01$, después de " + RO(f"${7 * v}$ años") + ".", hab="Modelar")


# ================================================================== 3M-ALG-LOG
def log01_e(r):
    q = nom(r)
    return E("B", f"{q} dice que $\\log_1 5$ vale $5$.", "La base debe ser positiva y distinta de $1$: " + RO("$\\log_1 5$ no está definido") + ".")


def log03_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} escribió $\\dfrac{{\\log{a}}}{{\\log{b}}}=\\log{a}-\\log{b}$.",
             f"Esa resta es $\\log\\dfrac{{{a}}}{{{b}}}$; el cociente de logaritmos es un cambio de base: " + RO(f"$\\log_{{{b}}}{a}$") + "." if a != b else None)


def log06_e(r):
    k = r.randint(1, 6)
    q = nom(r)
    return E("M", f"{q} dice que el dominio de $f(x)=\\log(x-{k})$ es $x>0$.", f"El argumento debe ser positivo: $x-{k}>0$, " + RO(f"$x>{k}$") + ".")


def log07_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("A", f"{q} resolvió $\\log(x+{a})+\\log(x-{a})=\\log({a * a + 2 * a + 1})$ y obtuvo $x={a + 1}$ y $x=-{a + 1}$.",
             f"$x^2-{a * a}={a * a + 2 * a + 1}$ da $x=\\pm\\sqrt{{{2 * a * a + 2 * a + 1}}}$; además debe cumplirse $x>{a}$. " + RO(f"$x=\\sqrt{{{2 * a * a + 2 * a + 1}}}$") + ".")


def log08_c(r):
    m1, k = r.randint(4, 6), r.randint(1, 2)
    return C("M", f"La escala de Richter es logarítmica: cada punto más significa $10$ veces la amplitud. ¿Cuántas veces mayor es la amplitud de un sismo de ${m1 + k}$ que uno de ${m1}$?",
             f"$10^{{{k}}}=" + RO(n(10 ** k)) + "$ veces.")


def log08_d(r):
    return D("A", "El pH es $-\\log[H^+]$. Si una solución tiene pH $3$ y otra pH $5$, ¿cuántas veces más ácida es la primera?",
             "$[H^+]$ es $10^{-3}$ y $10^{-5}$: la primera es " + RO("$100$ veces") + " más ácida.")


# ================================================================== 3M-EST-COND
def cond01_e(r):
    a, b, c, e = [r.randint(5, 25) for _ in range(4)]
    q = nom(r)
    return E("M", f"En una tabla, ${a}$ hombres y ${b}$ mujeres usan bicicleta; ${c}$ hombres y ${e}$ mujeres no. {q} calculó $P(\\text{{bicicleta}}\\mid\\text{{mujer}})=\\dfrac{{{b}}}{{{a + b}}}$.",
             f"Se condiciona a las mujeres: $\\dfrac{{{b}}}{{{b + e}}}=" + RO(rq(F(b, b + e))) + "$. Lo que calculó es $P(\\text{mujer}\\mid\\text{bicicleta})$.")


def cond02_e(r):
    pa, pab = r.choice([(F(1, 2), F(1, 5)), (F(2, 5), F(1, 10)), (F(3, 4), F(1, 4))])
    q = nom(r)
    return E("M", f"Si $P(B)={rq(pa)}$ y $P(A\\cap B)={rq(pab)}$, {q} calculó $P(A\\mid B)={rq(pa)}\\cdot{rq(pab)}$.", f"$P(A\\mid B)=\\dfrac{{P(A\\cap B)}}{{P(B)}}=" + RO(rq(pab / pa)) + "$.")


def cond04_e(r):
    q = nom(r)
    return E("M", f"{q} dice que dos eventos mutuamente excluyentes (con probabilidad positiva) son independientes.",
             "Si ocurre uno, el otro no puede ocurrir: $P(A\\cap B)=0\\ne P(A)P(B)$. " + RO("Son dependientes") + ".")


def cond05_c(r):
    pa = r.choice([F(3, 5), F(7, 10), F(1, 2)])
    pfa, pfb = r.choice([(F(1, 20), F(1, 10)), (F(3, 100), F(1, 20)), (F(1, 50), F(1, 25))])
    tot = pa * pfa + (1 - pa) * pfb
    return C("M", f"Una fábrica tiene dos máquinas: la A hace el ${int(pa * 100)}\\%$ de las piezas con ${int(pfa * 100)}\\%$ de fallas, y la B el resto con ${int(pfb * 100)}\\%$ de fallas. ¿Qué porcentaje de las piezas falla?",
             f"Probabilidad total: ${d(float(pa), 2)}\\cdot{d(float(pfa), 2)}+{d(float(1 - pa), 2)}\\cdot{d(float(pfb), 2)}=" + RO(f"{d(float(tot) * 100, 1)}\\%") + "$.")


def cond06_d(r):
    return D("A", "Un test detecta una enfermedad en el $99\\%$ de los enfermos, pero da positivo en el $5\\%$ de los sanos. Si la enfermedad afecta al $1\\%$ de la población, ¿es muy probable estar enfermo al dar positivo?",
             "Bayes: $\\dfrac{0{,}01\\cdot0{,}99}{0{,}01\\cdot0{,}99+0{,}99\\cdot0{,}05}\\approx" + RO("0{,}17") + "$: solo un $17\\%$; la mayoría de los positivos son falsos.", hab="Argumentar")


# ================================================================== 3M-EST-DISP
def disp01_e(r):
    xs = sorted(r.sample(range(2, 40), 7))
    q = nom(r)
    return E("B", f"Para los datos ${', '.join(map(str, xs))}$, {q} dice que el rango es ${xs[3]}$, el dato del medio.", f"Rango $=$ mayor $-$ menor $=" + RO(str(xs[-1] - xs[0])) + "$.")


def disp03_e(r):
    xs = [r.randint(2, 9) for _ in range(5)]
    m = sum(xs) / 5
    q = nom(r)
    v = sum((x - m) ** 2 for x in xs) / 5
    return E("M", f"Para la varianza de ${', '.join(map(str, xs))}$, {q} sumó las desviaciones $x_i-\\bar x$ sin elevarlas al cuadrado y obtuvo $0$.",
             f"Las desviaciones siempre suman $0$; hay que elevarlas al cuadrado: $\\sigma^2=" + RO(d(v, 2)) + "$.")


def disp04_e(r):
    v = r.choice([16, 25, 36, 49])
    q = nom(r)
    return E("B", f"Si la varianza es ${v}$, {q} dice que la desviación estándar es ${v * v}$.", f"Es la raíz de la varianza: " + RO(f"$\\sqrt{{{v}}}={math.isqrt(v)}$") + ".")


def disp06_c(r):
    m1, s1, m2, s2 = r.choice([(60, 6, 30, 4.5), (160, 8, 55, 5.5), (5.5, 0.5, 70, 7)])
    c1, c2 = s1 / m1, s2 / m2
    return C("M", f"Un grupo A tiene media ${d(m1, 1)}$ y desviación ${d(s1, 1)}$; un grupo B, media ${d(m2, 1)}$ y desviación ${d(s2, 1)}$. ¿Cuál es relativamente más disperso?",
             f"$CV_A={d(100 * c1, 1)}\\%$ y $CV_B={d(100 * c2, 1)}\\%$: es más disperso el " + RO("grupo A" if c1 > c2 else "grupo B") + ".")


def disp07_d(r):
    return D("A", "Dos marcas de ampolletas duran en promedio $1{.}000$ horas. La A tiene desviación $50$ h y la B $200$ h. ¿Cuál comprarías si necesitas que dure al menos $900$ horas? Justifica.",
             "La " + RO("marca A") + ": con menor dispersión es más probable que cada ampolleta dure cerca de $1{.}000$ h, por sobre $900$.")


# ================================================================== 3M-GEO-CIRC
def circ02_e(r):
    a = r.randint(20, 80)
    q = nom(r)
    return E("M", f"Un ángulo inscrito subtiende un arco de ${2 * a}^\\circ$. {q} dice que mide ${4 * a}^\\circ$.", f"El inscrito mide la mitad del arco: " + RO(f"${a}^\\circ$") + ".")


def circ04_e(r):
    a = r.randint(60, 120)
    q = nom(r)
    return E("M", f"En un cuadrilátero inscrito un ángulo mide ${a}^\\circ$. {q} dice que el opuesto mide ${a}^\\circ$.", f"Los ángulos opuestos suman $180^\\circ$: " + RO(f"${180 - a}^\\circ$") + ".")


def circ05_e(r):
    a, b, c = r.randint(2, 6), r.randint(4, 9), r.randint(2, 6)
    q = nom(r)
    return E("A", f"Dos cuerdas se cortan: una queda dividida en ${a}$ y ${b}$, la otra en ${c}$ y $x$. {q} planteó ${a}+{b}={c}+x$.",
             f"Teorema de las cuerdas: ${a}\\cdot{b}={c}\\cdot x$, $x=" + RO(rq(F(a * b, c))) + "$.")


def circ06_c(r):
    rr, dd = r.randint(5, 13), r.randint(2, 4)
    import math as m
    if dd >= rr or math.isqrt(rr * rr - dd * dd) ** 2 == rr * rr - dd * dd:
        return None
    return C("M", f"Una cuerda está a ${dd}$ cm del centro de una circunferencia de radio ${rr}$ cm. ¿Cuánto mide la cuerda?",
             f"Media cuerda $=\\sqrt{{{rr}^2-{dd}^2}}=\\sqrt{{{rr * rr - dd * dd}}}$; cuerda $=" + RO(f"2\\sqrt{{{rr * rr - dd * dd}}}\\approx{d(2 * m.sqrt(rr * rr - dd * dd), 2)}") + "$ cm.")


PLANTILLAS = {
    "3M-NUM-COMP-01": [comp01_e], "3M-NUM-COMP-02": [comp02_e], "3M-NUM-COMP-03": [comp03_e], "3M-NUM-COMP-05": [comp05_e],
    "3M-NUM-COMP-07": [comp07_e], "3M-NUM-COMP-08": [comp08_e], "3M-NUM-COMP-09": [comp09_e], "3M-NUM-COMP-10": [comp10_e],
    "3M-NUM-COMP-13": [comp13_d],
    "3M-ALG-FEXP-01": [fexp01_e], "3M-ALG-FEXP-02": [fexp02_e], "3M-ALG-FEXP-03": [fexp03_e], "3M-ALG-FEXP-04": [fexp04_e],
    "3M-ALG-FEXP-06": [fexp06_c], "3M-ALG-FEXP-07": [fexp07_d],
    "3M-ALG-LOG-01": [log01_e], "3M-ALG-LOG-03": [log03_e], "3M-ALG-LOG-06": [log06_e], "3M-ALG-LOG-07": [log07_e],
    "3M-ALG-LOG-08": [log08_c, log08_d],
    "3M-EST-COND-01": [cond01_e], "3M-EST-COND-02": [cond02_e], "3M-EST-COND-04": [cond04_e], "3M-EST-COND-05": [cond05_c],
    "3M-EST-COND-06": [cond06_d],
    "3M-EST-DISP-01": [disp01_e], "3M-EST-DISP-03": [disp03_e], "3M-EST-DISP-04": [disp04_e], "3M-EST-DISP-06": [disp06_c],
    "3M-EST-DISP-07": [disp07_d],
    "3M-GEO-CIRC-02": [circ02_e], "3M-GEO-CIRC-04": [circ04_e], "3M-GEO-CIRC-05": [circ05_e], "3M-GEO-CIRC-06": [circ06_c],
}
