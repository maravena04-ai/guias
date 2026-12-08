"""variedad_4m.py · Plantillas de variedad para 4° medio (ver variedad.py)."""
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


# ================================================================== 4M-ALG-POT
def pot02_e(r):
    a = r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} dice que $f(x)=x^4$ es creciente en todo $\\mathbb{{R}}$ porque $f({a})>f(1)$.", f"Con exponente par: $f(-{a})=f({a})$; decrece en $x<0$ y crece en $x>0$. " + RO("No es creciente en todo $\\mathbb{R}$") + ".")


def pot03_e(r):
    q = nom(r)
    return E("M", f"{q} dice que el gráfico de $f(x)=x^3$ es simétrico respecto del eje $Y$.", "$(-x)^3=-x^3$: es " + RO("simétrico respecto del origen") + " (función impar).")


def pot04_e(r):
    q = nom(r)
    return E("M", f"{q} dice que $f(x)=x^{{-2}}$ vale $0$ en $x=0$.", "$x^{-2}=\\dfrac{1}{x^2}$ no está definida en $0$: " + RO("$x=0$ no pertenece al dominio") + " (asíntota vertical).")


def pot07_e(r):
    h, k = r.randint(2, 5), r.randint(1, 5)
    q = nom(r)
    return E("M", f"{q} dice que $f(x)=(x-{h})^3+{k}$ es $x^3$ trasladada ${h}$ unidades a la izquierda.", f"$(x-{h})$ traslada " + RO(f"${h}$ a la derecha") + f" y ${k}$ hacia arriba.")


def pot08_c(r):
    k = r.choice([2, 3])
    return C("M", f"El volumen de un cubo es $V(a)=a^3$. Si la arista se multiplica por ${k}$, ¿por cuánto se multiplica el volumen? Explica con la función potencia.",
             f"$V({k}a)=({k}a)^3={k ** 3}a^3$: " + RO(f"se multiplica por ${k ** 3}$") + ".", hab="Modelar")


# ================================================================== 4M-EST-BIN
def bin01_e(r):
    q = nom(r)
    return E("M", f"{q} dice que sacar tres bolitas sin reposición de una bolsa con $5$ rojas y $5$ azules es un experimento binomial.",
             "Sin reposición la probabilidad cambia en cada extracción: los ensayos " + RO("no son independientes") + "; no es binomial.")


def bin03_e(r):
    nn, k = r.randint(4, 6), r.randint(1, 3)
    p = F(1, 2)
    q = nom(r)
    return E("M", f"Para $X\\sim B({nn};\\,0{{,}}5)$, {q} calculó $P(X={k})=0{{,}}5^{k}\\cdot0{{,}}5^{{{nn - k}}}$.",
             f"Falta el coeficiente binomial: $\\binom{{{nn}}}{{{k}}}\\cdot0{{,}}5^{{{nn}}}=" + RO(rq(math.comb(nn, k) * p ** nn)) + "$.")


def bin04_e(r):
    nn = r.randint(4, 6)
    q = nom(r)
    return E("M", f"Para «al menos un éxito» en $B({nn};\\,0{{,}}5)$, {q} calculó solo $P(X=1)$.", f"Al menos uno es $1-P(X=0)=1-0{{,}}5^{{{nn}}}=" + RO(rq(1 - F(1, 2 ** nn))) + "$.")


def bin05_c(r):
    nn, p = r.choice([(100, 0.3), (200, 0.15), (50, 0.4)])
    return C("M", f"El ${int(p * 100)}\\%$ de los estudiantes de un liceo llega en bicicleta. Si se eligen ${nn}$ al azar, ¿cuántos se espera que lleguen en bicicleta y cuál es la desviación estándar?",
             f"$E=np=" + RO(d(nn * p, 1)) + f"$; $\\sigma=\\sqrt{{np(1-p)}}\\approx" + RO(d(math.sqrt(nn * p * (1 - p)), 2)) + "$.")


def bin06_d(r):
    return D("A", "Una moneda se lanza $10$ veces y sale cara $9$ veces. ¿Es razonable sospechar que está cargada? Usa la binomial.",
             "$P(X\\ge9)=\\dfrac{\\binom{10}{9}+\\binom{10}{10}}{2^{10}}=\\dfrac{11}{1024}\\approx" + RO("0{,}011") + "$: es muy poco probable con una moneda justa, así que es razonable sospechar.")


# ================================================================== 4M-EST-NORM
def norm03_e(r):
    mu, s = r.randint(50, 70), r.randint(5, 10)
    q = nom(r)
    return E("M", f"En una normal de media ${mu}$ y desviación ${s}$, {q} dice que el $95\\%$ de los datos está entre ${mu - s}$ y ${mu + s}$.",
             f"Entre $\\mu\\pm\\sigma$ está el $68\\%$; el $95\\%$ está entre " + RO(f"${mu - 2 * s}$ y ${mu + 2 * s}$") + ".")


def norm05_e(r):
    mu, s, x = r.randint(50, 70), r.randint(4, 10), None
    x = mu + s * r.choice([1, 2, -1])
    q = nom(r)
    return E("M", f"Para estandarizar $x={x}$ con $\\mu={mu}$ y $\\sigma={s}$, {q} calculó $z=\\dfrac{{{x}-{s}}}{{{mu}}}$.",
             f"$z=\\dfrac{{x-\\mu}}{{\\sigma}}=\\dfrac{{{x}-{mu}}}{{{s}}}=" + RO(str((x - mu) // s)) + "$.")


def norm07_e(r):
    nn = r.choice([100, 400])
    q = nom(r)
    return E("A", f"{q} dice que para reducir a la mitad el margen de error de un intervalo de confianza basta con duplicar la muestra de ${nn}$ a ${2 * nn}$.",
             f"El margen depende de $\\dfrac{{1}}{{\\sqrt n}}$: hay que " + RO(f"cuadruplicar la muestra (${4 * nn}$)") + ".")


def norm08_c(r):
    mu, s = r.choice([(500, 100), (170, 10), (60, 8)])
    return C("M", f"Los puntajes de una prueba siguen una normal con media ${mu}$ y desviación ${s}$. ¿Qué porcentaje aproximado obtiene más de ${mu + s}$?",
             f"Sobre $\\mu+\\sigma$ queda $\\dfrac{{100\\%-68\\%}}{{2}}\\approx" + RO("16\\%") + "$.")


# ================================================================== 4M-GEO-ANAL
def anal01_e(r):
    x1, y1 = r.randint(-3, 3), r.randint(-3, 3)
    dx, dy = r.choice([(3, 4), (6, 8), (5, 12)])
    q = nom(r)
    return E("M", f"{q} calculó la distancia entre $({x1},{y1})$ y $({x1 + dx},{y1 + dy})$ como $\\sqrt{{{dx}+{dy}}}$.", f"Se elevan las diferencias: $\\sqrt{{{dx}^2+{dy}^2}}=" + RO(str(int(math.hypot(dx, dy)))) + "$.")


def anal02_e(r):
    a, b, c, e = [r.randint(-6, 8) for _ in range(4)]
    q = nom(r)
    return E("B", f"{q} calculó el punto medio de $({a},{b})$ y $({c},{e})$ como $({c - a},{e - b})$.", f"Es el promedio de las coordenadas: " + RO(f"$\\left({rq(F(a + c, 2))},{rq(F(b + e, 2))}\\right)$") + ".")


def anal04_e(r):
    h, k, rr = r.randint(1, 5), r.randint(1, 5), r.randint(2, 6)
    q = nom(r)
    return E("M", f"{q} dice que $(x-{h})^2+(y-{k})^2={rr * rr}$ tiene centro $(-{h},-{k})$ y radio ${rr * rr}$.", f"Centro " + RO(f"$({h},{k})$") + " y radio " + RO(f"${rr}$") + ".")


def anal05_d(r):
    rr = r.randint(3, 6)
    return D("A", f"¿El punto $({rr},{rr})$ está dentro, sobre o fuera de la circunferencia $x^2+y^2={rr * rr}$? Justifica.",
             f"Su distancia al centro es ${rr}\\sqrt2>{rr}$: está " + RO("fuera") + ".")


# ================================================================== 4M-NUM-FIN
def fin02_e(r):
    c, i, t = r.randint(2, 9) * 100000, r.choice([3, 5]), r.randint(2, 4)
    q = nom(r)
    return E("M", f"Con interés simple del ${i}\\%$ anual, {q} calculó el monto de $\\${n(c)}$ en ${t}$ años como ${n(c)}\\cdot{d(1 + i / 100, 2)}^{t}$.",
             f"Eso es interés compuesto. Simple: ${n(c)}\\cdot(1+{d(i / 100, 2)}\\cdot{t})=" + RO(f"\\${n(c + c * i * t // 100)}") + "$.")


def fin05_e(r):
    i = r.choice([6, 12])
    q = nom(r)
    return E("A", f"Un banco ofrece ${i}\\%$ anual capitalizable mensualmente. {q} dice que la tasa mensual es ${i}\\%$.", f"Se divide por $12$: " + RO(f"${d(i / 12, 1)}\\%$ mensual") + ".")


def fin06_d(r):
    return D("A", "¿Es lo mismo un $1\\%$ mensual que un $12\\%$ anual? Calcula la tasa efectiva anual del $1\\%$ mensual compuesto.",
             "$1{,}01^{12}\\approx1{,}1268$: tasa efectiva " + RO("$\\approx12{,}68\\%$") + ", mayor que el $12\\%$.")


def fin08_c(r):
    f, i, t = r.randint(5, 20) * 100000, r.choice([4, 5, 6]), r.randint(2, 5)
    return C("M", f"¿Cuánto hay que depositar hoy, al ${i}\\%$ anual compuesto, para tener $\\${n(f)}$ en ${t}$ años?",
             f"$VP=\\dfrac{{{n(f)}}}{{{d(1 + i / 100, 2)}^{t}}}\\approx" + RO(f"\\${n(round(f / (1 + i / 100) ** t))}") + "$")


def fin11_e(r):
    cu, k, p = r.randint(80, 200) * 1000, r.choice([12, 24, 36]), r.randint(10, 30) * 100000
    if cu * k <= p:
        return None
    q = nom(r)
    return E("M", f"Un crédito de $\\${n(p)}$ se paga en ${k}$ cuotas de $\\${n(cu)}$. {q} dice que el costo total del crédito es $\\${n(cu)}$.",
             f"Costo total $={k}\\cdot{n(cu)}=" + RO(f"\\${n(cu * k)}") + f"$; los intereses pagados son $\\${n(cu * k - p)}$.")


def fin12_c(r):
    uf = r.choice([38500, 39000, 39500])
    x = r.choice([2.5, 3, 4.2])
    return C("B", f"Si la UF vale $\\${n(uf)}$, ¿cuánto se paga por un arriendo de ${d(x, 1)}$ UF?",
             f"${d(x, 1)}\\cdot{n(uf)}=" + RO(f"\\${n(round(x * uf))}") + "$")


def fin14_d(r):
    return D("A", "Con inflación de $4\\%$ anual y un sueldo que sube $3\\%$ anual, ¿aumenta o disminuye el poder de compra? ¿En cuánto, aproximadamente?",
             "$\\dfrac{1{,}03}{1{,}04}\\approx0{,}990$: el poder de compra " + RO("disminuye cerca de un $1\\%$") + ".")


PLANTILLAS = {
    "4M-ALG-POT-02": [pot02_e], "4M-ALG-POT-03": [pot03_e], "4M-ALG-POT-04": [pot04_e], "4M-ALG-POT-07": [pot07_e], "4M-ALG-POT-08": [pot08_c],
    "4M-EST-BIN-01": [bin01_e], "4M-EST-BIN-03": [bin03_e], "4M-EST-BIN-04": [bin04_e], "4M-EST-BIN-05": [bin05_c], "4M-EST-BIN-06": [bin06_d],
    "4M-EST-NORM-03": [norm03_e], "4M-EST-NORM-05": [norm05_e], "4M-EST-NORM-07": [norm07_e], "4M-EST-NORM-08": [norm08_c],
    "4M-GEO-ANAL-01": [anal01_e], "4M-GEO-ANAL-02": [anal02_e], "4M-GEO-ANAL-04": [anal04_e], "4M-GEO-ANAL-05": [anal05_d],
    "4M-NUM-FIN-02": [fin02_e], "4M-NUM-FIN-05": [fin05_e], "4M-NUM-FIN-06": [fin06_d], "4M-NUM-FIN-08": [fin08_c],
    "4M-NUM-FIN-11": [fin11_e], "4M-NUM-FIN-12": [fin12_c], "4M-NUM-FIN-14": [fin14_d],
}
