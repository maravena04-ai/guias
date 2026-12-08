"""Regla 30 · 4M-EST-NORM (distribución normal, 4° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, S, num


def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def d(x, k=4):
    return num(round(float(x), k))


# 01 continua
def e1_uniforme(r):
    a, b = 0, r.choice([10, 20, 5]); x1, x2 = sorted(r.sample(range(1, b), 2))
    return E("Calcula la probabilidad como un área bajo la función de densidad.", f"$X$ es uniforme entre $0$ y ${b}$ (densidad $f(x)=\\dfrac{{1}}{{{b}}}$). Calcula $P({x1}\\le X\\le{x2})$.",
             f"Área de un rectángulo: $({x2}-{x1})\\cdot\\dfrac{{1}}{{{b}}}=\\ro{{{d((x2 - x1) / b, 3)}}}$.", "M")


def e1_puntual(r):
    k = r.randint(1, 9)
    return E("Responde y justifica.", f"$X$ es una variable continua. ¿Cuánto vale $P(X={k})$? ¿Es lo mismo $P(X<{k})$ que $P(X\\le{k})$?",
             f"$P(X={k})=0$ porque el área sobre un punto es cero; por eso $P(X<{k})=P(X\\le{k})$.", "M", "Argumentar")


def e1_area(r):
    b = r.choice([2, 4, 5])
    return E("Encuentra el valor que hace que la función sea una densidad (área total $1$).", f"$f(x)=c$ para $0\\le x\\le{b}$ y $0$ fuera.",
             f"$c\\cdot{b}=1\\Rightarrow c=\\ro{{\\dfrac{{1}}{{{b}}}}}$.", "M")


def s1_cual(r):
    return S("¿Cuál de estas variables es continua?", r.choice(["El tiempo que tarda un bus en llegar", "La masa de una manzana"]),
             [("El número de hijos de una familia", "confunde con una discreta"), ("La cantidad de goles en un partido", "no ve que se cuenta"), ("El número de alumnos de un curso", "confunde tamaño con medición continua")], "Puede tomar cualquier valor en un intervalo.", "B") if r else None


# 02 parámetros
def s2_media(r):
    mu, s = r.choice([(500, 100), (170, 8), (1000, 10), (60, 5)])
    return S(f"Si $X\\sim N({num(mu)};\\,{s})$, ¿dónde está el centro de la curva?", f"En ${num(mu)}$",
             [(f"En ${s}$", "confunde la media con la desviación"), (f"En ${num(mu + s)}$", "suma una desviación"), ("En $0$", "la confunde con la normal estándar")], "La media ubica el centro.", "B")


def s2_ancha(r):
    a, b = r.sample([2, 5, 10, 15], 2)
    return S(f"Dos variables normales tienen la misma media; una con $\\sigma={a}$ y otra con $\\sigma={b}$. ¿Cuál tiene la curva más ancha y baja?", f"La de $\\sigma={max(a, b)}$",
             [(f"La de $\\sigma={min(a, b)}$", "invierte el efecto de $\\sigma$"), ("Son iguales", "cree que solo importa la media"), ("No se puede saber", "no conoce el papel de $\\sigma$")], "Mayor $\\sigma$, más dispersa.", "M", "Representar")


def s2_regla(r):
    mu, s = r.choice([(500, 100), (170, 8), (60, 5)])
    return S(f"Si $X\\sim N({num(mu)};\\,{s})$, aproximadamente qué porcentaje de los datos está entre ${num(mu - s)}$ y ${num(mu + s)}$?".replace("aproximadamente qué", "¿aproximadamente qué"), "$68\\%$",
             [("$95\\%$", "usa dos desviaciones"), ("$50\\%$", "piensa en la mitad"), ("$99{,}7\\%$", "usa tres desviaciones")], "Regla 68-95-99,7.", "M")


# 04 tabla Z
def e4_estandariza(r):
    mu, s = r.choice([(500, 100), (170, 10), (60, 5)]); z = r.choice([1, 1.5, 2, -1, 0.5])
    x = mu + z * s
    return E("Estandariza el valor y calcula la probabilidad con la tabla de la normal estándar.", f"$X\\sim N({num(mu)};\\,{s})$. Calcula $P(X\\le{num(x)})$.",
             f"$z=\\dfrac{{{num(x)}-{num(mu)}}}{{{s}}}={num(z)}$; $P(Z\\le{num(z)})\\approx\\ro{{{d(phi(z))}}}$.", "M")


def e4_mayor(r):
    z = r.choice([0.5, 1, 1.2, 1.5, 2])
    return E("Calcula usando el complemento y la tabla.", f"Usa $P(Z\\le{num(z)})={d(phi(z))}$ para calcular $P(Z>{num(z)})$.",
             f"$1-{d(phi(z))}=\\ro{{{d(1 - phi(z))}}}$.", "B")


def e4_negativo(r):
    z = r.choice([0.5, 1, 1.5, 2])
    return E("Calcula usando la simetría de la normal estándar.", f"Usa $P(Z\\le{num(z)})={d(phi(z))}$ para calcular $P(Z\\le-{num(z)})$.",
             f"Por simetría, $P(Z\\le-{num(z)})=1-{d(phi(z))}=\\ro{{{d(1 - phi(z))}}}$.", "M")


def e4_entre(r):
    z = r.choice([1, 1.5, 2])
    return E("Calcula la probabilidad de estar entre dos valores simétricos.", f"Usa $P(Z\\le{num(z)})={d(phi(z))}$ para calcular $P(-{num(z)}\\le Z\\le{num(z)})$.",
             f"$2\\cdot{d(phi(z))}-1=\\ro{{{d(2 * phi(z) - 1)}}}$.", "M")


def e4_problema(r):
    mu, s, x = r.choice([(170, 10, 185), (500, 100, 650), (60, 4, 66)])
    z = (x - mu) / s
    return E("Resuelve el problema estandarizando y usando la tabla.", f"La estatura de un grupo sigue $N({mu};\\,{s})$. ¿Qué porcentaje mide más de ${x}$?" if mu == 170 else f"Un puntaje sigue $N({mu};\\,{s})$. ¿Qué porcentaje supera ${x}$?",
             f"$z={num(z)}$; $P(Z>{num(z)})=1-{d(phi(z))}\\approx\\ro{{{num(round(100 * (1 - phi(z)), 2))}\\%}}$.", "A", "Modelar")


def e4_cantidad(r):
    mu, s, n = 500, 100, r.choice([1000, 2000, 5000]); x = r.choice([600, 700])
    z = (x - mu) / s
    return E("Calcula cuántas personas se espera que cumplan la condición.", f"Los puntajes de ${num(n)}$ postulantes siguen $N(500;\\,100)$. ¿Cuántos se espera que obtengan menos de ${x}$?",
             f"$z={num(z)}$; $P(Z<{num(z)})\\approx{d(phi(z))}$; ${num(n)}\\cdot{d(phi(z))}\\approx\\ro{{{num(round(n * phi(z)))}}}$ postulantes.", "A", "Modelar")


def e4_entre_x(r):
    mu, s = r.choice([(170, 10), (60, 5)]); a, b = mu - s, mu + 2 * s
    v = phi(2) - phi(-1)
    return E("Calcula la probabilidad de estar entre dos valores, estandarizando ambos.", f"$X\\sim N({mu};\\,{s})$. Calcula $P({a}\\le X\\le{b})$.",
             f"$z_1=-1$, $z_2=2$: ${d(phi(2))}-{d(phi(-1))}=\\ro{{{d(v)}}}$.", "A")


def e4_valor(r):
    mu, s = r.choice([(500, 100), (60, 5)]); z, p = r.choice([(1.28, 0.90), (1.64, 0.95), (0.84, 0.80)])
    return E("Encuentra el valor de $X$ que deja bajo él la probabilidad indicada.", f"$X\\sim N({mu};\\,{s})$ y $P(Z\\le{num(z)})\\approx{d(p, 2)}$. ¿Qué valor deja bajo él el ${num(round(100 * p))}\\%$ de los datos?",
             f"$x={mu}+{num(z)}\\cdot{s}=\\ro{{{num(round(mu + z * s, 1))}}}$.", "A")


# 06 aproximación de la binomial
def e6_aprox(r):
    n, p = r.choice([(100, 0.5), (200, 0.4), (400, 0.2), (600, 0.1)])
    mu, s = n * p, math.sqrt(n * p * (1 - p))
    return E("Verifica que se puede aproximar por una normal ($np\\ge5$ y $n(1-p)\\ge5$) e indica sus parámetros.", f"$X\\sim B({n};\\,{d(p, 2)})$",
             f"$np={num(mu)}$ y $n(1-p)={num(n - mu)}$, ambos $\\ge5$. $N({num(mu)};\\,{d(s, 2)})$.", "M")


def e6_prob(r):
    n, p, x = r.choice([(100, 0.5, 60), (400, 0.5, 220), (100, 0.2, 30)])
    mu, s = n * p, math.sqrt(n * p * (1 - p)); z = (x - mu) / s
    return E("Aproxima con la normal (sin corrección por continuidad) y calcula la probabilidad.", f"$X\\sim B({n};\\,{d(p, 2)})$. Calcula aproximadamente $P(X\\ge{x})$.",
             f"$\\mu={num(mu)}$, $\\sigma={d(s, 2)}$, $z={d(z, 2)}$: $P\\approx1-{d(phi(z))}=\\ro{{{d(1 - phi(z))}}}$.", "A")


def e6_condicion(r):
    n, p = r.choice([(30, 0.1), (20, 0.2), (50, 0.05)])
    return E("Decide si es adecuado aproximar la binomial por una normal y justifica.", f"$X\\sim B({n};\\,{d(p, 2)})$",
             f"$np={num(round(n * p, 2))}$: {'no' if n * p < 5 else 'sí'} cumple $np\\ge5$, así que {'no conviene' if n * p < 5 else 'se puede'} aproximar.", "M", "Argumentar")


def e6_monedas(r):
    n = r.choice([100, 400])
    return E("Usa la aproximación normal para estimar.", f"Se lanzan ${n}$ monedas. ¿Entre qué valores estará el número de caras con probabilidad cercana al $95\\%$?",
             f"$\\mu={n // 2}$, $\\sigma={d(math.sqrt(n * 0.25), 1)}$: entre ${num(n // 2 - 2 * math.sqrt(n * 0.25))}$ y ${num(n // 2 + 2 * math.sqrt(n * 0.25))}$ caras.", "A", "Modelar")


def e6_dado(r):
    n = r.choice([180, 360, 600])
    mu, s = n / 6, math.sqrt(n * 5 / 36)
    return E("Indica la normal que aproxima al número de seis y calcula su media y desviación.", f"Se lanza un dado ${n}$ veces y $X$ es el número de veces que sale $6$.",
             f"$X\\sim B({n};\\,\\tfrac16)$; $\\mu={num(mu)}$, $\\sigma\\approx{d(s, 2)}$: $N({num(mu)};\\,{d(s, 2)})$.", "M")


def e6_encuesta(r):
    n, p = r.choice([(400, 0.6), (900, 0.3)])
    mu, s = n * p, math.sqrt(n * p * (1 - p))
    return E("Usa la aproximación normal para responder.", f"El ${num(round(100 * p))}\\%$ de una ciudad apoya un proyecto. En una muestra de ${n}$ personas, ¿cuántas se espera que lo apoyen y con qué desviación?",
             f"$\\mu={num(mu)}$, $\\sigma\\approx{d(s, 2)}$.", "M", "Modelar")


def e6_porque(r):
    return E("Explica con tus palabras por qué una binomial con $n$ grande se parece a una normal.", f"Piensa en el gráfico de $B({r.choice([50, 100, 200])};\\,0{{,}}5)$.",
             "Al aumentar $n$, las barras se vuelven muchas y angostas y el contorno toma forma de campana, simétrica alrededor de $np$.", "M", "Argumentar")


def e6_calidad(r):
    n, p, x = r.choice([(200, 0.1, 30), (400, 0.05, 30)])
    mu, s = n * p, math.sqrt(n * p * (1 - p)); z = (x - mu) / s
    return E("Aproxima con la normal y decide si el resultado es sospechoso.", f"Una máquina produce un ${num(round(100 * p))}\\%$ de piezas defectuosas. En un lote de ${n}$ aparecen ${x}$ defectuosas. ¿Es un resultado raro?",
             f"$\\mu={num(mu)}$, $\\sigma\\approx{d(s, 2)}$, $z\\approx{d(z, 2)}$: está a más de dos desviaciones, así que es poco común y conviene revisar la máquina.", "A", "Argumentar")


def s6_param(r):
    n, p = r.choice([(100, 0.5), (400, 0.5), (200, 0.3)])
    mu, s = n * p, math.sqrt(n * p * (1 - p))
    return S(f"¿Qué normal aproxima a $B({n};\\,{d(p, 2)})$?", f"$N({num(mu)};\\,{d(s, 2)})$",
             [(f"$N({num(mu)};\\,{d(n * p * (1 - p), 2)})$", "usa la varianza en vez de la desviación"), (f"$N({n};\\,{d(p, 2)})$", "copia los parámetros"), (f"$N({num(mu)};\\,{d(math.sqrt(n * p), 2)})$", "olvida el factor $1-p$")], "$\\mu=np$, $\\sigma=\\sqrt{np(1-p)}$.", "M")


def s6_condicion(r):
    n, p = r.choice([(40, 0.1), (60, 0.05), (20, 0.2)])
    return S(f"Para aproximar $B({n};\\,{d(p, 2)})$ por una normal se exige $np\\ge5$ y $n(1-p)\\ge5$. ¿Se puede?", "No, porque $np<5$" if n * p < 5 else "Sí, cumple ambas condiciones",
             [("Sí, cumple ambas condiciones" if n * p < 5 else "No, porque $np<5$", "calcula mal $np$"), ("Siempre se puede", "ignora las condiciones"), ("Solo si $p=0{,}5$", "cree que $p$ debe ser 0,5")], f"$np={num(round(n * p, 2))}$.", "M")


def s6_media(r):
    n, p = r.choice([(300, 0.2), (500, 0.4), (800, 0.25)])
    return S(f"¿Cuál es la media de la normal que aproxima a $B({n};\\,{d(p, 2)})$?", f"${num(n * p)}$",
             [(f"${num(n * p * (1 - p))}$", "da la varianza"), (f"${num(n * (1 - p))}$", "usa $1-p$"), (f"${d(p, 2)}$", "da la probabilidad")], "$\\mu=np$.", "B")


def s6_monedas(r):
    return S("Se lanzan $100$ monedas. ¿Cuál es la desviación estándar del número de caras?", "$5$",
             [("$25$", "da la varianza"), ("$50$", "da la media"), ("$10$", "saca raíz de 100")], "$\\sqrt{100\\cdot0{,}5\\cdot0{,}5}=5$.", "M") if r else None


# 07 intervalos de confianza
def s7_intervalo(r):
    x, s, n = r.choice([(60, 10, 100), (50, 8, 64), (120, 15, 225), (75, 12, 144)])
    e = 1.96 * s / math.sqrt(n)
    return S(f"Con $\\bar x={x}$, $\\sigma={s}$, $n={n}$ y $95\\%$ de confianza ($z=1{{,}}96$), ¿cuál es el intervalo para $\\mu$?", f"$[{d(x - e, 2)};\\ {d(x + e, 2)}]$",
             [(f"$[{d(x - 1.96 * s, 2)};\\ {d(x + 1.96 * s, 2)}]$", "no divide por $\\sqrt n$"), (f"$[{d(x - s / math.sqrt(n), 2)};\\ {d(x + s / math.sqrt(n), 2)}]$", "olvida el valor $z$"), (f"$[{d(x - 1.96 * s / n, 2)};\\ {d(x + 1.96 * s / n, 2)}]$", "divide por $n$")], f"$E=1{{,}}96\\cdot\\dfrac{{{s}}}{{\\sqrt{{{n}}}}}={d(e, 2)}$.", "A")


def s7_error(r):
    s, n = r.choice([(10, 100), (6, 36), (20, 400), (12, 144)])
    return S(f"Con $\\sigma={s}$, $n={n}$ y $z=1{{,}}96$, ¿cuál es el error del intervalo?", f"${d(1.96 * s / math.sqrt(n), 3)}$",
             [(f"${d(1.96 * s, 2)}$", "no divide por $\\sqrt n$"), (f"${d(s / math.sqrt(n), 3)}$", "olvida $z$"), (f"${d(1.96 * s / n, 3)}$", "divide por $n$")], "$E=z\\dfrac{\\sigma}{\\sqrt n}$.", "M")


def s7_tamano(r):
    return S("Si se cuadruplica el tamaño de la muestra, el error del intervalo de confianza:", "se reduce a la mitad",
             [("se reduce a la cuarta parte", "olvida la raíz cuadrada"), ("se duplica", "invierte el efecto"), ("no cambia", "no ve la dependencia de $n$")], "El error es proporcional a $\\dfrac{1}{\\sqrt n}$.", "A", "Argumentar") if r else None


def s7_nivel(r):
    return S("Si se aumenta el nivel de confianza de $90\\%$ a $99\\%$ con la misma muestra, el intervalo:", "se hace más ancho",
             [("se hace más angosto", "cree que más confianza da más precisión"), ("no cambia", "no considera el valor $z$"), ("se desplaza", "confunde ancho con centro")], "Un $z$ mayor aumenta el error.", "M", "Argumentar") if r else None


def s7_interpreta(r):
    a, b = r.choice([(58, 62), (48, 52)])
    return S(f"Un intervalo del $95\\%$ para la media es $[{a};\\,{b}]$. ¿Qué significa?", "Con el método usado, en el $95\\%$ de las muestras el intervalo contiene a la media real",
             [(f"El $95\\%$ de los datos está entre ${a}$ y ${b}$", "confunde la media con los datos"), (f"La media real es exactamente ${(a + b) // 2}$", "confunde estimación con certeza"), (f"Hay $95$ datos entre ${a}$ y ${b}$", "lee el porcentaje como cantidad")], "La confianza se refiere al método.", "A", "Argumentar")


PLANTILLAS = {
    1: {"ej": [e1_uniforme, e1_puntual, e1_area], "sm": [s1_cual]},
    2: {"sm": [s2_media, s2_ancha, s2_regla]},
    4: {"ej": [e4_estandariza, e4_mayor, e4_negativo, e4_entre, e4_problema, e4_cantidad, e4_entre_x, e4_valor]},
    6: {"ej": [e6_aprox, e6_prob, e6_condicion, e6_monedas, e6_dado, e6_encuesta, e6_porque, e6_calidad], "sm": [s6_param, s6_condicion, s6_media, s6_monedas]},
    7: {"sm": [s7_intervalo, s7_error, s7_tamano, s7_nivel, s7_interpreta]},
}
