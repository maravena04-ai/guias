"""Regla 30 · 4M-EST-BIN (distribución binomial, 4° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from util import E, S, num


def d(x, k=4):
    return num(round(float(x), k))


def B(n, p, k):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


# 01 Bernoulli
def e1_bern(r):
    exp = r.choice([("lanzar un dado", "sale un número primo", F(3, 6)), ("sacar una carta de un mazo de $52$", "es un as", F(4, 52)), ("responder al azar una pregunta de $5$ alternativas", "acierta", F(1, 5))])
    p = exp[2]
    return E("Identifica el éxito, calcula $p$ y $q$, y escribe la esperanza y la varianza de la variable de Bernoulli.", f"Experimento: {exp[0]}. Éxito: {exp[1]}.",
             f"$p={d(p, 3)}$, $q={d(1 - p, 3)}$, $E(X)=p={d(p, 3)}$, $V(X)=pq={d(p * (1 - p), 4)}$.", "M")


def e1_varianza(r):
    p = r.choice([0.1, 0.2, 0.3, 0.4, 0.5])
    return E("Calcula la varianza de la variable de Bernoulli y explica para qué valor de $p$ es máxima.", f"$p={d(p, 1)}$",
             f"$V(X)=p(1-p)={d(p * (1 - p), 2)}$. Es máxima cuando $p=0{{,}}5$ (vale $0{{,}}25$).", "A", "Argumentar")


def e1_es(r):
    return E("Decide si el experimento es de Bernoulli y justifica.", f"{r.choice(['Lanzar un dado y anotar el número que sale', 'Medir la estatura de una persona'])}.",
             "No es de Bernoulli tal como está: tiene más de dos resultados. Se convierte en Bernoulli si se define un éxito (por ejemplo, «sale 6») y un fracaso.", "M", "Argumentar")


# 02 coeficiente binomial
def e2_pascal(r):
    n = r.randint(4, 7)
    fila = [math.comb(n, k) for k in range(n + 1)]
    return E("Escribe la fila del triángulo de Pascal y úsala para responder.", f"Fila ${n}$. ¿Cuánto vale $\\dbinom{{{n}}}{{2}}$?",
             f"Fila ${n}$: ${', '.join(map(str, fila))}$. $\\dbinom{{{n}}}{{2}}=\\ro{{{fila[2]}}}$.", "M", "Representar")


def e2_simetria(r):
    n = r.randint(6, 12); k = r.randint(1, 3)
    return E("Usa la simetría $\\dbinom{n}{k}=\\dbinom{n}{n-k}$ para calcular con menos operaciones.", f"$\\dbinom{{{n}}}{{{n - k}}}$",
             f"$\\dbinom{{{n}}}{{{n - k}}}=\\dbinom{{{n}}}{{{k}}}=\\ro{{{math.comb(n, k)}}}$.", "M")


def e2_suma(r):
    n = r.randint(3, 6)
    return E("Calcula la suma de todos los coeficientes de la fila y explica el resultado.", f"$\\dbinom{{{n}}}{{0}}+\\dbinom{{{n}}}{{1}}+\\cdots+\\dbinom{{{n}}}{{{n}}}$",
             f"La suma es $2^{{{n}}}=\\ro{{{2 ** n}}}$: es la cantidad total de subconjuntos (o de resultados de ${n}$ monedas).", "A", "Argumentar")


def e2_comite(r):
    n, k = r.randint(6, 10), r.choice([2, 3])
    return E("Calcula usando el coeficiente binomial.", f"¿De cuántas formas se puede elegir una comisión de ${k}$ personas de un grupo de ${n}$?",
             f"$\\dbinom{{{n}}}{{{k}}}=\\ro{{{math.comb(n, k)}}}$.", "B")


def s2_valor(r):
    n, k = r.randint(5, 10), r.choice([2, 3])
    return S(f"¿Cuál es el valor de $\\dbinom{{{n}}}{{{k}}}$?", f"${math.comb(n, k)}$",
             [(f"${math.perm(n, k)}$", "no divide por $k!$"), (f"${n * k}$", "multiplica"), (f"${math.comb(n, k + 1)}$", "usa otro $k$")], f"$\\dfrac{{{n}!}}{{{k}!\\,{n - k}!}}$.", "M") if len({math.comb(n, k), math.perm(n, k), n * k, math.comb(n, k + 1)}) == 4 else None


def s2_simetria(r):
    n, k = r.randint(7, 12), r.randint(1, 3)
    return S(f"¿Cuál de estos números es igual a $\\dbinom{{{n}}}{{{k}}}$?", f"$\\dbinom{{{n}}}{{{n - k}}}$",
             [(f"$\\dbinom{{{n}}}{{{k + 1}}}$", "aumenta $k$"), (f"$\\dbinom{{{k}}}{{{n}}}$", "invierte $n$ y $k$"), (f"$\\dbinom{{{n - 1}}}{{{k}}}$", "disminuye $n$")], "Simetría del triángulo de Pascal.", "M")


def s2_pascal(r):
    n = r.randint(4, 6)
    fila = [math.comb(n, k) for k in range(n + 1)]
    mal = [math.comb(n - 1, k) for k in range(n)]
    return S(f"¿Cuál es la fila ${n}$ del triángulo de Pascal?", f"${'\\ '.join(map(str, fila))}$",
             [(f"${'\\ '.join(map(str, mal))}$", "escribe la fila anterior"), (f"${'\\ '.join(str(k + 1) for k in range(n + 1))}$", "cuenta de uno en uno"), (f"${'\\ '.join(str(2 * c) for c in mal)}$", "duplica la fila anterior")], "Cada número es la suma de los dos de arriba.", "M", "Representar")


def s2_suma(r):
    n = r.randint(3, 7)
    return S(f"¿Cuánto suman todos los números de la fila ${n}$ del triángulo de Pascal?", f"${2 ** n}$",
             [(f"${n * n}$", "eleva al cuadrado"), (f"${2 * n}$", "multiplica por 2"), (f"${2 ** (n - 1)}$", "usa la fila anterior")], f"$2^{{{n}}}$.", "M") if len({2 ** n, n * n, 2 * n, 2 ** (n - 1)}) == 4 else None


def s2_comite(r):
    n = r.randint(6, 9)
    return S(f"¿De cuántas formas se pueden elegir $2$ delegados (sin cargos distintos) en un grupo de ${n}$ personas?", f"${math.comb(n, 2)}$",
             [(f"${n * (n - 1)}$", "considera el orden"), (f"${2 * n}$", "multiplica"), (f"${n}$", "elige solo uno")], f"$\\dbinom{{{n}}}{{2}}$.", "M")


def s2_uno(r):
    n = r.randint(5, 20)
    return S(f"¿Cuál es el valor de $\\dbinom{{{n}}}{{1}}$?", f"${n}$", [("$1$", "confunde con $\\binom{n}{0}$"), (f"${n - 1}$", "resta"), (f"${n}!$", "calcula el factorial")], "Hay $n$ formas de elegir uno.", "B")


# 04 acumuladas
def s4_alguno(r):
    n, p = r.choice([3, 4]), r.choice([0.1, 0.2, 0.3])
    v = 1 - (1 - p) ** n
    return S(f"Si $X\\sim B({n};\\,{d(p, 1)})$, ¿cuánto vale $P(X\\ge1)$?", f"${d(v)}$",
             [(f"${d((1 - p) ** n)}$", "calcula $P(X=0)$"), (f"${d(n * p, 2)}$", "multiplica $n$ por $p$"), (f"${d(p ** n)}$", "calcula $P(X={n})$")], f"$1-{d(1 - p, 1)}^{{{n}}}$.", "A")


def s4_menor(r):
    n, p = r.choice([4, 5]), 0.5
    v = sum(B(n, p, k) for k in range(2))
    return S(f"Si $X\\sim B({n};\\,0{{,}}5)$, ¿cuánto vale $P(X\\le1)$?", f"${d(v)}$",
             [(f"${d(B(n, p, 1))}$", "calcula solo $P(X=1)$"), (f"${d(1 - v)}$", "calcula $P(X\\ge2)$"), (f"${d(B(n, p, 0))}$", "calcula solo $P(X=0)$")], "$P(X=0)+P(X=1)$.", "A")


def s4_expresion(r):
    n, p, k = r.choice([5, 6]), r.choice([0.2, 0.4]), r.choice([2, 3])
    return S(f"Si $X\\sim B({n};\\,{d(p, 1)})$, ¿qué expresión representa $P(X>{k})$?", f"$1-P(X\\le{k})$",
             [(f"$1-P(X\\le{k - 1})$", "incluye mal el borde"), (f"$P(X\\le{k})$", "no usa el complemento"), (f"$1-P(X={k})$", "resta un solo valor")], "Mayor que $k$ es lo contrario de menor o igual que $k$.", "M")


def s4_complemento(r):
    n, p = r.choice([5, 8, 10]), r.choice([0.1, 0.05])
    return S(f"Para calcular $P(X\\ge1)$ con $X\\sim B({n};\\,{d(p, 2)})$, lo más rápido es:", "calcular $1-P(X=0)$",
             [(f"sumar desde $P(X=1)$ hasta $P(X={n})$ sin usar el complemento", "no usa el complemento"), ("calcular $P(X=1)$", "toma un solo valor"), ("calcular $1-P(X=1)$", "resta el valor equivocado")], "El único caso que no cumple es $X=0$.", "M", "Argumentar")


def s4_entre(r):
    n = 4
    v = B(n, 0.5, 1) + B(n, 0.5, 2)
    return S("Si $X\\sim B(4;\\,0{,}5)$, ¿cuánto vale $P(1\\le X\\le2)$?", f"${d(v)}$",
             [(f"${d(B(n, 0.5, 2))}$", "toma solo $X=2$"), (f"${d(B(n, 0.5, 0) + B(n, 0.5, 1) + B(n, 0.5, 2))}$", "incluye $X=0$"), (f"${d(B(n, 0.5, 1))}$", "toma solo $X=1$")], "$P(X=1)+P(X=2)$.", "A") if r else None


# 06 gráfico
def s6_moda(r):
    n, p = r.choice([(4, 0.75), (5, 0.25), (6, 0.5), (5, 0.6)])
    probs = [B(n, p, k) for k in range(n + 1)]
    m = probs.index(max(probs))
    otros = [k for k in range(n + 1) if k != m]
    return S(f"Para $X\\sim B({n};\\,{d(p, 2)})$, ¿qué valor de $X$ es el más probable?", f"${m}$",
             [(f"${otros[0]}$", "elige el menor"), (f"${otros[-1]}$", "elige el mayor"), (f"${num(round(n * p, 2))}$" if n * p != m else f"${otros[len(otros) // 2]}$", "da la media aunque no sea entera")], f"El más probable está cerca de $np={num(round(n * p, 2))}$.", "M") if len({m, otros[0], otros[-1]}) == 3 else None


def s6_simetria(r):
    n = r.choice([4, 6, 8, 10])
    return S(f"¿Cómo es el gráfico de $B({n};\\,0{{,}}5)$?", "Simétrico respecto de su centro",
             [("Asimétrico hacia la derecha", "confunde con $p$ pequeño"), ("Asimétrico hacia la izquierda", "confunde con $p$ grande"), ("Una recta horizontal", "cree que todos los valores tienen igual probabilidad")], "Con $p=0{,}5$ la distribución es simétrica.", "M", "Representar")


def s6_decision(r):
    n, p, k = r.choice([(10, 0.5, 9), (8, 0.5, 8), (10, 0.5, 10)])
    v = sum(B(n, p, j) for j in range(k, n + 1))
    return S(f"Una moneda que se supone equilibrada se lanza ${n}$ veces y salen ${k}$ o más caras. La probabilidad de eso es ${d(v)}$. ¿Qué se puede pensar?", "Es muy poco probable: hay motivos para sospechar que la moneda no es equilibrada",
             [("Es un resultado común", "no interpreta la probabilidad pequeña"), ("La moneda está cargada con seguridad", "confunde poco probable con imposible"), ("La próxima saldrá sello seguro", "cree que el azar compensa")], "Un resultado muy improbable bajo el supuesto hace dudar del supuesto.", "A", "Argumentar")


def e6_media(r):
    n, p = r.choice([(20, 0.3), (50, 0.1), (40, 0.25), (100, 0.4)])
    return E("Calcula la media y la desviación estándar de la binomial e interpreta la media.", f"$X\\sim B({n};\\,{d(p, 2)})$",
             f"$\\mu=np={num(round(n * p, 2))}$, $\\sigma=\\sqrt{{np(1-p)}}\\approx{d(math.sqrt(n * p * (1 - p)), 2)}$. En promedio se esperan ${num(round(n * p, 2))}$ éxitos.", "M")


def e6_grafico(r):
    p = r.choice([0.2, 0.8])
    return E("Describe la forma del gráfico de la distribución y explica por qué.", f"$X\\sim B(10;\\,{d(p, 1)})$",
             f"Es asimétrico: las probabilidades se concentran cerca de $np={num(10 * p)}$, {'a la izquierda' if p < 0.5 else 'a la derecha'}, porque $p$ está lejos de $0{{,}}5$.", "M", "Representar")


def e6_control(r):
    n, p = r.choice([(20, 0.05), (10, 0.1)])
    v0 = (1 - p) ** n
    return E("Calcula la probabilidad e interpreta para tomar una decisión.", f"El ${num(round(100 * p))}\\%$ de las piezas de una fábrica son defectuosas. Se revisa un lote de ${n}$. ¿Cuál es la probabilidad de que no haya ninguna defectuosa?",
             f"$P(X=0)={d(1 - p, 2)}^{{{n}}}\\approx\\ro{{{d(v0)}}}$.", "A", "Modelar")


PLANTILLAS = {
    1: {"ej": [e1_bern, e1_varianza, e1_es]},
    2: {"ej": [e2_pascal, e2_simetria, e2_suma, e2_comite], "sm": [s2_valor, s2_simetria, s2_pascal, s2_suma, s2_comite, s2_uno]},
    4: {"sm": [s4_alguno, s4_menor, s4_expresion, s4_complemento, s4_entre]},
    6: {"ej": [e6_media, e6_grafico, e6_control], "sm": [s6_moda, s6_simetria, s6_decision]},
}
