"""Datos y Azar 4.º medio (Formación General, OA 2): distribución binomial (4M-EST-BIN) y distribución normal
(4M-EST-NORM, con intervalos de confianza, contenido que también evalúa la PAES M2).

Fuentes: fichas del docente de binomial y normal (tabla Z, estandarización y regla 68-95-99,7); el resto se redactó
con el mismo formato. Los valores de la tabla Z se dan en cada enunciado, como en la PAES.
Uso (desde la raíz):  python3 herramientas/fabricas/est_4m.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, N, PC, R, bastones, figm, normal, nuevo, phi, serie, tabla)  # noqa: E402
from est_7b import sec  # noqa: E402

C = math.comb


def binp(n, k, p):
    return C(n, k) * p ** k * (1 - p) ** (n - k)


def zt(z):
    """Valor de tabla P(Z<=z) con 4 decimales."""
    return round(phi(z), 4)


def dz(v):
    return N(v, 4)


CTX_B = [("un tirador acierte al blanco", "aciertos", "disparos"), ("un arquero ataje un penal", "atajadas", "penales"),
         ("una semilla germine", "semillas que germinan", "semillas sembradas"), ("un artículo salga defectuoso", "artículos defectuosos", "artículos revisados"),
         ("un cliente compre después de ver la publicidad", "clientes que compran", "clientes"), ("un estudiante responda bien al azar", "respuestas correctas", "preguntas")]
PS = [Q(1, 2), Q(1, 4), Q(1, 5), Q(3, 10), Q(3, 5), Q(7, 10), Q(4, 5), Q(1, 10), Q(9, 10), Q(2, 5)]


# ====================================================================================== 4M-EST-BIN
def gens_bin(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def bernoulli(d, r):
        if d == "B":
            ex = r.choice([("lanzar un dado", "sale un $6$", Q(1, 6)), ("lanzar una moneda", "sale cara", Q(1, 2)), ("sacar una carta de un naipe inglés", "es de corazón", Q(1, 4)),
                           ("sacar una bolita de una urna con $3$ rojas y $7$ azules", "es roja", Q(3, 10)), ("responder al azar una pregunta de $5$ alternativas", "acierta", Q(1, 5)),
                           ("lanzar un dado", "sale un número mayor que $4$", Q(1, 3))])
            return f"En el experimento «{ex[0]}», el éxito es «{ex[1]}». Calcula $p$ y $q$.", f"$p={R(FR(ex[2]))}$, $q={R(FR(1 - ex[2]))}$"
        p = r.choice(PS)
        if d == "M":
            return (f"Una variable de Bernoulli tiene $p={FR(p)}$. Calcula $E(X)$ y $V(X)$.", f"$E(X)=p={R(FR(p))}$; $V(X)=pq={R(FR(p * (1 - p)))}$")
        situ = r.choice([("Se lanza un dado $10$ veces y se cuenta cuántas veces sale $6$.", True, "ensayos independientes con igual $p$"),
                         ("Se sacan $3$ bolitas sin reposición de una urna con $4$ rojas y $6$ azules, y se cuentan las rojas.", False, "sin reposición $p$ cambia en cada extracción"),
                         ("Se responde al azar una prueba de $20$ preguntas de $4$ alternativas y se cuentan las correctas.", True, "ensayos independientes con $p=\\frac14$"),
                         ("Se lanza una moneda hasta obtener cara y se cuentan los lanzamientos.", False, "el número de ensayos no está fijo"),
                         ("Se eligen $5$ personas al azar, con reemplazo, y se cuentan las que usan lentes.", True, "$n$ fijo, ensayos independientes y $p$ constante")])
        return f"¿Es binomial la variable descrita? Justifica. {situ[0]}", (R("Sí") if situ[1] else R("No")) + f": {situ[2]}."

    def coeficiente(d, r):
        if d == "B":
            n, k = r.randint(4, 8), r.randint(1, 3)
            return f"Calcula $\\dbinom{{{n}}}{{{k}}}$.", f"$\\dfrac{{{n}!}}{{{k}!\\,{n - k}!}}={R(C(n, k))}$"
        if d == "M":
            n = r.randint(4, 7)
            return (f"Escribe la fila ${n}$ del triángulo de Pascal y úsala para obtener $\\dbinom{{{n}}}{{k}}$ para $k=0,\\ldots,{n}$.",
                    "$" + R(",\\ ".join(str(C(n, j)) for j in range(n + 1))) + "$")
        n = r.randint(5, 9)
        k = r.randint(2, n - 2)
        return (f"Verifica con números que $\\dbinom{{{n}}}{{{k}}}=\\dbinom{{{n - 1}}}{{{k - 1}}}+\\dbinom{{{n - 1}}}{{{k}}}$ y explica qué propiedad del triángulo de Pascal representa.",
                f"${C(n - 1, k - 1)}+{C(n - 1, k)}={R(C(n, k))}$: cada número es " + R("la suma de los dos que están sobre él") + ".")

    def funcion(d, r):
        n = {"B": r.randint(3, 4), "M": r.randint(5, 8), "A": r.randint(6, 10)}[d]
        p = r.choice(PS)
        k = r.randint(1, n - 1) if d == "B" else r.randint(2, n - 1)
        ctx = r.choice(CTX_B)
        val = binp(n, k, p)
        if d == "B":
            return (f"Si $X\\sim B({n};\\,{FR(p)})$, calcula $P(X={k})$.",
                    f"$\\dbinom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}\\left({FR(1 - p)}\\right)^{{{n - k}}}={R(FR(val))}$" + ("" if val.denominator < 200 else f"$\\approx{N(val, 4)}$"))
        return (f"La probabilidad de que {ctx[0]} es ${N(p)}$. Si se observan ${n}$ {ctx[2]} independientes, ¿cuál es la probabilidad de obtener exactamente ${k}$ {ctx[1]}?",
                f"$\\dbinom{{{n}}}{{{k}}}\\cdot{N(p)}^{{{k}}}\\cdot{N(1 - p)}^{{{n - k}}}\\approx{R(N(val, 4))}$")

    def acumuladas(d, r):
        n = {"B": r.randint(3, 5), "M": r.randint(4, 6), "A": r.randint(6, 10)}[d]
        p = r.choice(PS)
        ctx = r.choice(CTX_B)
        if d == "B":
            v = 1 - (1 - p) ** n
            return (f"Si $X\\sim B({n};\\,{FR(p)})$, calcula $P(X\\ge1)$ usando el complemento.", f"$1-\\left({FR(1 - p)}\\right)^{{{n}}}={R(FR(v))}$" + ("" if v.denominator < 500 else f"$\\approx{N(v, 4)}$"))
        k = r.randint(1, n - 2) if d == "M" else r.randint(2, n - 2)
        if d == "M":
            v = sum(binp(n, j, p) for j in range(k + 1))
            return (f"Si $X\\sim B({n};\\,{N(p)})$, calcula $P(X\\le{k})$.", f"$\\sum_{{j=0}}^{{{k}}}P(X=j)\\approx{R(N(v, 4))}$")
        v = sum(binp(n, j, p) for j in range(k, n + 1))
        return (f"La probabilidad de que {ctx[0]} es ${N(p)}$. En ${n}$ {ctx[2]}, ¿cuál es la probabilidad de obtener al menos ${k}$ {ctx[1]}?",
                f"$1-P(X\\le{k - 1})\\approx{R(N(v, 4))}$")

    def esperanza(d, r):
        n = r.choice([10, 20, 25, 40, 50, 100, 200])
        p = r.choice(PS)
        ctx = r.choice(CTX_B)
        if d == "B":
            return f"Si $X\\sim B({n};\\,{N(p)})$, calcula $E(X)$.", f"$np={n}\\cdot{N(p)}={R(N(n * p))}$"
        if d == "M":
            return (f"Si $X\\sim B({n};\\,{N(p)})$, calcula la varianza y la desviación estándar.", f"$npq={R(N(n * p * (1 - p)))}$; $\\sigma\\approx{R(N(math.sqrt(n * p * (1 - p))))}$")
        return (f"La probabilidad de que {ctx[0]} es ${N(p)}$. En ${n}$ {ctx[2]}, ¿cuál es el número esperado de {ctx[1]}? ¿Sería sorprendente obtener ${round(float(n * p + 3 * math.sqrt(n * p * (1 - p)))) + 1}$?",
                f"$E={N(n * p)}$, $\\sigma\\approx{N(math.sqrt(n * p * (1 - p)))}$: " + R("sí") + ", está a más de $3$ desviaciones de la media.")

    def grafico(d, r):
        n = r.randint(4, 6)
        p = r.choice([Q(1, 2), Q(1, 4), Q(3, 4), Q(1, 5), Q(4, 5)])
        ps = [binp(n, k, p) for k in range(n + 1)]
        g = bastones(list(range(n + 1)), ps)
        moda = max(range(n + 1), key=lambda k: ps[k])
        if d == "B":
            return f"El gráfico muestra la distribución $B({n};\\,{N(p)})$. ¿Qué valor de $X$ es el más probable?\\\\{fig(g)}", f"$X={R(moda)}$"
        if d == "M":
            forma = "simétrica" if p == Q(1, 2) else ("asimétrica a la derecha (cola a la derecha)" if p < Q(1, 2) else "asimétrica a la izquierda (cola a la izquierda)")
            return f"Describe la forma del gráfico de $B({n};\\,{N(p)})$ y relaciónala con el valor de $p$.\\\\{fig(g)}", R(forma[0].upper() + forma[1:]) + f": con $p{'=' if p == Q(1, 2) else '<' if p < Q(1, 2) else '>'}0{{,}}5$."
        k = r.choice([7, 8, 9])
        v = sum(binp(10, j, Q(1, 2)) for j in range(k, 11))
        return (f"Una persona dice adivinar el resultado de una moneda y acierta ${k}$ de $10$ veces. Si respondiera al azar, ¿cuál es la probabilidad de acertar ${k}$ o más? ¿Le crees?",
                f"$P(X\\ge{k})\\approx{N(v, 4)}$: " + R("es poco probable, pero no imposible") + "; harían falta más pruebas.")

    return dict(bernoulli=bernoulli, coeficiente=coeficiente, funcion=funcion, acumuladas=acumuladas, esperanza=esperanza, grafico=grafico)


def bino():
    COD = "4M-EST-BIN"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Distribución binomial", "Distribución binomial (OA 2)",
                 "Experimento de Bernoulli; coeficiente binomial y triángulo de Pascal; función binomial; probabilidades acumuladas; valor esperado y varianza; decisiones", "OA 2")
    G = gens_bin(F)
    v = set()
    sec(K, "Experimento de Bernoulli", s(1), "practica", "Identifica el éxito, su probabilidad $p$ y el fracaso $q=1-p$.", serie(G["bernoulli"], "BBBBBMMMMMAAAA", 61, v))
    sec(K, "Coeficiente binomial y triángulo de Pascal", s(2), "practica", "Usa $\\binom{n}{k}=\\dfrac{n!}{k!(n-k)!}$ o el triángulo de Pascal.", serie(G["coeficiente"], "BBBBBMMMMAAAA", 62, v))
    sec(K, "Función de probabilidad binomial", s(3), "practica", "Usa $P(X=k)=\\binom{n}{k}p^kq^{n-k}$.", serie(G["funcion"], "BBBBBMMMMMAAAA", 63, v), hab="Modelar")
    sec(K, "Probabilidades acumuladas", s(4), "practica", "Suma probabilidades o usa el complemento.", serie(G["acumuladas"], "BBBBBMMMMMAAAA", 64, v))
    sec(K, "Valor esperado y varianza", s(5), "practica", "$E(X)=np$, $V(X)=npq$.", serie(G["esperanza"], "BBBBBMMMMMAAAA", 65, v))
    L = serie(G["grafico"], "BBBBMMMMMAAA", 66, v)
    L += [("A", "Un laboratorio afirma que su vacuna protege al $90\\%$. En una muestra de $20$ vacunados, $4$ se enfermaron. ¿Es esto compatible con la afirmación? Usa $E(X)$ y $\\sigma$.",
           "Se esperan $2$ enfermos con $\\sigma\\approx1{,}34$: $4$ está a menos de $2$ desviaciones, " + R("es compatible") + ".")]
    sec(K, "Gráfico de la binomial y decisiones", s(6), "problema_rutinario", "Usa el gráfico, la media y la desviación para decidir si un resultado es sorprendente.", L, hab="Argumentar")

    ps = [binp(4, k, Q(1, 2)) for k in range(5)]
    K.bloque(s(1), "Experimento de Bernoulli",
             "Un \\textbf{experimento de Bernoulli} tiene solo dos resultados: \\textbf{éxito}, con probabilidad $p$, y \\textbf{fracaso}, con probabilidad $q=1-p$. La variable $X$ vale $1$ si hay éxito y $0$ si no.",
             definicion="P(X=1)=p\\qquad P(X=0)=q=1-p\\qquad E(X)=p\\qquad V(X)=pq",
             ejemplos=[("Lanzar un dado; éxito: sale $6$.", "$p=\\ro{\\dfrac16}$, $q=\\ro{\\dfrac56}$."), ("$V(X)$ con $p=0{,}2$.", "$0{,}2\\cdot0{,}8=\\ro{0{,}16}$.")], n_ej=6, cols=1)
    K.bloque(s(2), "Coeficiente binomial y triángulo de Pascal",
             "El \\textbf{coeficiente binomial} $\\binom{n}{k}$ cuenta las formas de ubicar $k$ éxitos en $n$ ensayos. Sus valores forman el \\textbf{triángulo de Pascal}: cada número es la suma de los dos que están sobre él.",
             definicion="\\dbinom{n}{k}=\\dfrac{n!}{k!\\,(n-k)!}\\qquad\\dbinom{n}{k}=\\dbinom{n-1}{k-1}+\\dbinom{n-1}{k}",
             ejemplos=[("$\\dbinom52$", "$\\ro{10}$."), ("Fila $4$ de Pascal.", "$\\ro{1,\\ 4,\\ 6,\\ 4,\\ 1}$.")], n_ej=6, cols=1)
    K.bloque(s(3), "Función de probabilidad binomial",
             "Si se repite $n$ veces, de forma independiente, un experimento de Bernoulli con probabilidad de éxito $p$, el número de éxitos $X$ tiene \\textbf{distribución binomial} $B(n;p)$.",
             definicion="P(X=k)=\\dbinom{n}{k}\\,p^k\\,q^{\\,n-k},\\quad k=0,1,\\ldots,n",
             ejemplos=[("$4$ monedas: exactamente $2$ caras.", "$6\\cdot\\left(\\dfrac12\\right)^4=\\ro{\\dfrac38}$."),
                       ("$B(5;\\,0{,}2)$: $P(X=1)$.", "$5\\cdot0{,}2\\cdot0{,}8^4\\approx\\ro{0{,}4096}$.")],
             importante=["Requisitos: $n$ fijo, ensayos independientes, dos resultados y $p$ constante."], n_ej=6, cols=1)
    K.bloque(s(4), "Probabilidades acumuladas",
             "Para «a lo más $k$» se suman las probabilidades de $0$ a $k$; para «al menos $k$» conviene usar el complemento.",
             definicion="P(X\\le k)=\\sum_{j=0}^{k}P(X=j)\\qquad P(X\\ge1)=1-q^n",
             ejemplos=[("$B(4;\\,0{,}5)$: $P(X\\le1)$.", "$\\dfrac{1}{16}+\\dfrac{4}{16}=\\ro{\\dfrac{5}{16}}$."), ("$B(3;\\,0{,}1)$: al menos un éxito.", "$1-0{,}9^3=\\ro{0{,}271}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Valor esperado y varianza",
             "En una binomial, el número esperado de éxitos es $np$ y la varianza es $npq$.",
             definicion="E(X)=np\\qquad V(X)=npq\\qquad\\sigma=\\sqrt{npq}",
             ejemplos=[("$B(100;\\,0{,}3)$.", "$E=\\ro{30}$, $V=\\ro{21}$."), ("$\\sigma$.", "$\\sqrt{21}\\approx\\ro{4{,}58}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Gráfico de la binomial y decisiones",
             "El gráfico de bastones de $B(n;p)$ es simétrico si $p=0{,}5$, tiene cola a la derecha si $p<0{,}5$ y a la izquierda si $p>0{,}5$. Un resultado alejado más de $2$ o $3$ desviaciones de $np$ es poco probable y hace dudar del modelo.",
             definicion="\\text{resultado sorprendente: }|x-np|>2\\sigma",
             ejemplos=[("$B(4;\\,0{,}5)$.", "Simétrica, máximo en $\\ro{X=2}$."), ("$9$ aciertos de $10$ al azar.", "$P\\approx\\ro{0{,}0107}$: poco probable.")],
             ilustracion=F.fila([bastones(list(range(5)), ps)]), n_ej=6, cols=1)

    K.sm(s(1), "B", "Al lanzar un dado, con éxito «sale un $6$», el valor de $q$ es:", "$\\dfrac56$", [("$\\dfrac16$", "da $p$"), ("$6$", "da el resultado"), ("$\\dfrac12$", "supone dos resultados equiprobables")])
    K.vf(s(1), "A", "Contar las bolitas rojas al sacar $3$ sin reposición es una variable binomial.", False, "Sin reposición $p$ cambia: los ensayos no son independientes.")
    K.sm(s(2), "B", "El valor de $\\dbinom{6}{2}$ es:", "$15$", [("$30$", "calcula $V^6_2$"), ("$12$", "multiplica $6\\cdot2$"), ("$3$", "divide $6$ entre $2$")])
    K.vf(s(2), "M", "La fila $4$ del triángulo de Pascal es $1$, $4$, $6$, $4$, $1$.", True, "Son $\\binom4k$ para $k=0,\\ldots,4$.")
    K.sm(s(3), "M", "Se lanzan $4$ monedas. La probabilidad de obtener exactamente $2$ caras es:", "$\\dfrac38$", [("$\\dfrac12$", "supone que $2$ es la mitad"), ("$\\dfrac{1}{16}$", "olvida el coeficiente binomial"), ("$\\dfrac14$", "calcula $\\left(\\frac12\\right)^2$")], hab="Modelar")
    K.sm(s(3), "A", "Un tirador acierta con probabilidad $0{,}8$. La probabilidad de que acierte exactamente $2$ de $3$ disparos es:", "$0{,}384$",
         [("$0{,}128$", "olvida el coeficiente binomial"), ("$0{,}64$", "calcula $0{,}8^2$"), ("$0{,}8$", "toma $p$")], hab="Modelar")
    K.sm(s(4), "M", "Si $X\\sim B(3;\\,0{,}1)$, $P(X\\ge1)$ es:", "$0{,}271$", [("$0{,}3$", "suma $0{,}1$ tres veces"), ("$0{,}729$", "calcula $P(X=0)$"), ("$0{,}001$", "calcula $P(X=3)$")])
    K.sm(s(5), "M", "Si $X\\sim B(100;\\,0{,}3)$, $E(X)$ y $V(X)$ son:", "$30$ y $21$", [("$30$ y $9$", "calcula $(np)\\cdot p$"), ("$0{,}3$ y $0{,}21$", "olvida $n$"), ("$70$ y $21$", "usa $q$ en la media")])
    K.vf(s(5), "B", "En una binomial, $E(X)=np$.", True, "Es el número esperado de éxitos.")
    K.sm(s(6), "M", "El gráfico de $B(10;\\,0{,}2)$ es:", "asimétrico, con cola a la derecha", [("simétrico", "solo con $p=0{,}5$"), ("asimétrico, con cola a la izquierda", "corresponde a $p>0{,}5$"), ("uniforme", "confunde con equiprobable")], hab="Argumentar")
    K.vf(s(6), "A", "Si una persona acierta $9$ de $10$ lanzamientos de moneda, queda probado que adivina.", False, "Es poco probable al azar, pero no imposible.")
    K.tp(s(5), "M", "Relaciona cada expresión de $B(n;p)$ con su significado.", [("$np$", "valor esperado"), ("$npq$", "varianza"), ("$\\binom{n}{k}p^kq^{n-k}$", "$P(X=k)$")], ["$P(X\\le k)$"])
    K.tp(s(1), "B", "Relaciona cada experimento con su $p$.", [("sale $6$ en un dado", "$\\frac16$"), ("sale cara", "$\\frac12$"), ("acierta al azar entre $5$ alternativas", "$\\frac15$")], ["$\\frac14$"])
    ficha = {"numero": 1, "titulo": "Distribución binomial",
             "oa": {"numero": "2", "texto": "Fundamentar decisiones en situaciones de incerteza a partir del análisis crítico de datos estadísticos y con base en los modelos binomial y normal."},
             "objetivo": "Reconocer y aplicar el modelo binomial: calcular probabilidades puntuales y acumuladas, su valor esperado y varianza, e interpretar su gráfico para tomar decisiones.",
             "indicadores": ["Identifican experimentos de Bernoulli y variables binomiales.", "Calculan coeficientes binomiales y usan el triángulo de Pascal.", "Calculan $P(X=k)$ en una binomial.",
                             "Calculan probabilidades acumuladas.", "Calculan $E(X)=np$ y $V(X)=npq$.", "Interpretan el gráfico de la binomial y fundamentan decisiones."],
             "definicion": "$X\\sim B(n;p)$: $P(X=k)=\\dbinom{n}{k}p^k(1-p)^{n-k}$, $E(X)=np$, $V(X)=np(1-p)$.",
             "ejemplo": "Al lanzar $4$ monedas, $P(\\text{exactamente }2\\text{ caras})=6\\cdot\\frac{1}{16}=\\frac38$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_bin():
    F = reg("4M-EST-BIN")
    G = gens_bin(F)
    return [
        S("01", "Reconocer ensayos de Bernoulli", "practica", "Identifica éxito, $p$ y $q$.", G["bernoulli"]),
        S("02", "Coeficientes binomiales", "practica", "Usa la fórmula o el triángulo de Pascal.", G["coeficiente"]),
        S("03", "Probabilidad binomial puntual", "practica", "Aplica $\\binom{n}{k}p^kq^{n-k}$.", G["funcion"]),
        S("04", "Probabilidad binomial acumulada", "practica", "Suma o usa el complemento.", G["acumuladas"]),
        S("05", "Media y varianza binomial", "practica", "Usa $np$ y $npq$.", G["esperanza"]),
        S("06", "Decidir con la binomial", "problema_rutinario", "Compara con la media y la desviación.", G["grafico"]),
    ]


# ====================================================================================== 4M-EST-NORM
CTX_N = [("la estatura de los estudiantes de un colegio", "cm", 165, 8), ("la masa de los paquetes de arroz de una envasadora", "g", 1000, 10),
         ("el puntaje de una prueba", "puntos", 500, 100), ("la duración de las baterías de una marca", "horas", 40, 4),
         ("el tiempo de traslado de los trabajadores", "min", 45, 10), ("la vida útil de las ampolletas de una marca", "horas", 1200, 150),
         ("el peso de los recién nacidos en un hospital", "g", 3300, 400), ("la temperatura máxima de enero en una ciudad", "°C", 28, 3)]
ZS = [Q(5, 10), 1, Q(15, 10), 2, Q(25, 10), Q(12, 10), Q(8, 10), Q(5, 10), Q(3, 10), Q(18, 10), Q(196, 100), Q(164, 100), Q(258, 100)]


def gens_norm(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def densidad(d, r):
        if d == "B":
            a, b = sorted(r.sample(range(0, 11), 2))
            return (f"Una variable continua $X$ tiene distribución uniforme entre $0$ y $10$ (densidad $f(x)=\\dfrac{{1}}{{10}}$). Calcula $P({a}\\le X\\le{b})$ como un área.",
                    f"Área del rectángulo: $({b}-{a})\\cdot\\dfrac{{1}}{{10}}={R(N(Q(b - a, 10)))}$")
        if d == "M":
            k = r.choice([4, 5, 8, 10, 20])
            return (f"Si $X$ es uniforme entre $0$ y ${k}$, ¿cuánto vale su densidad $f(x)$? ¿Cuánto vale $P(X={k // 2})$?",
                    f"$f(x)={R(FR(Q(1, k)))}$ (área total $1$); $P(X={k // 2})={R(0)}$: en una variable continua un punto tiene probabilidad $0$.")
        return ("Explica por qué en una variable continua $P(X\\le a)=P(X<a)$, y por qué la densidad $f(x)$ puede ser mayor que $1$ en algún punto.",
                "Porque " + R("un punto tiene área $0$") + "; $f(x)$ no es una probabilidad: lo que vale $1$ es el área total bajo la curva.")

    def parametros(d, r):
        var, u, mu, s = r.choice(CTX_N)
        if d == "B":
            return (f"{var[0].upper() + var[1:]} sigue una distribución $N({N(mu)};\\,{N(s)})$. ¿Cuál es la media, cuál la desviación estándar y dónde está el máximo de la curva?",
                    f"$\\mu={R(N(mu))}$ {u}, $\\sigma={R(N(s))}$ {u}; el máximo está en $x=\\mu$.")
        if d == "M":
            g = normal(mu, s)
            return (f"La curva representa {var}, con distribución normal. Lee en el gráfico la media y la desviación estándar.\\\\{fig(g)}",
                    f"$\\mu={R(N(mu))}$, $\\sigma={R(N(s))}$ (distancia entre marcas)")
        s2 = s * 2
        return (f"Dos distribuciones normales tienen media ${N(mu)}$; una con $\\sigma={N(s)}$ y otra con $\\sigma={N(s2)}$. ¿Cómo se diferencian sus curvas?",
                "La de mayor $\\sigma$ es " + R("más ancha y más baja") + "; ambas tienen el máximo en el mismo lugar y área $1$.")

    def regla(d, r):
        var, u, mu, s = r.choice(CTX_N)
        k = r.choice([1, 2, 3])
        pct = {1: "68", 2: "95", 3: "99{,}7"}[k]
        if d == "B":
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. ¿Entre qué valores está aproximadamente el ${pct}\\%$ central de los datos?",
                    f"Entre ${R(N(mu - k * s))}$ y ${R(N(mu + k * s))}$ {u}")
        if d == "M":
            caso = r.choice([("mayor que", mu + s, "16"), ("menor que", mu - 2 * s, "2{,}5"), ("entre", (mu - s, mu + 2 * s), "81{,}5"), ("mayor que", mu - s, "84")])
            g = normal(mu, s, *(caso[1] if isinstance(caso[1], tuple) else ((caso[1], None) if caso[0] == "mayor que" else (None, caso[1]))))
            txt = f"entre ${N(caso[1][0])}$ y ${N(caso[1][1])}$" if caso[0] == "entre" else f"{caso[0]} ${N(caso[1])}$"
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. Con la regla $68$-$95$-$99{{,}}7$, ¿qué porcentaje de los datos es {txt} {u}?\\\\{fig(g)}",
                    f"${R(caso[2] + '\\%')}$")
        n = r.choice([200, 500, 1000, 2000])
        return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. De ${N(n)}$ casos, ¿cuántos se espera que superen ${N(mu + 2 * s)}$ {u}?",
                f"$2{{,}}5\\%$ de ${N(n)}$: ${R(N(Q(25 * n, 1000)))}$")

    def tabla_z(d, r):
        z = Q(r.choice([5, 8, 10, 12, 15, 18, 20, 25]), 10)
        pz = zt(float(z))
        if d == "B":
            return f"Usa $P(Z\\le{N(z)})={dz(pz)}$ para calcular $P(Z>{N(z)})$.", f"$1-{dz(pz)}={R(dz(1 - pz))}$"
        if d == "M":
            return (f"Usa $P(Z\\le{N(z)})={dz(pz)}$ y la simetría de la curva para calcular $P(Z\\le-{N(z)})$ y $P(-{N(z)}\\le Z\\le{N(z)})$.",
                    f"$P(Z\\le-{N(z)})={R(dz(1 - pz))}$; $P(-{N(z)}\\le Z\\le{N(z)})=2\\cdot{dz(pz)}-1={R(dz(2 * pz - 1))}$")
        z2 = Q(r.choice([3, 5, 8, 10]), 10)
        if z2 >= z:
            z, z2 = z2 + Q(5, 10), z
        p1, p2 = zt(float(z)), zt(float(z2))
        g = normal(0, 1, float(z2), float(z), zs=True)
        return (f"Con $P(Z\\le{N(z)})={dz(p1)}$ y $P(Z\\le{N(z2)})={dz(p2)}$, calcula $P({N(z2)}\\le Z\\le{N(z)})$.\\\\{fig(g)}",
                f"${dz(p1)}-{dz(p2)}={R(dz(p1 - p2))}$")

    def estandarizar(d, r):
        var, u, mu, s = r.choice(CTX_N)
        z = r.choice(ZS)
        x = mu + z * s
        if d == "B":
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. Estandariza el valor $x={N(x)}$.",
                    f"$z=\\dfrac{{{N(x)}-{N(mu)}}}{{{N(s)}}}={R(N(z))}$")
        pz = zt(float(z))
        if d == "M":
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. Usa $P(Z\\le{N(z)})={dz(pz)}$ para calcular la probabilidad de que un caso sea menor que ${N(x)}$ {u}.",
                    f"$z={N(z)}$: $P(X<{N(x)})={R(dz(pz))}$")
        x2 = mu - z * s
        return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. Usa $P(Z\\le{N(z)})={dz(pz)}$ para calcular la probabilidad de que un caso esté entre ${N(x2)}$ y ${N(x)}$ {u}.",
                f"$z=\\pm{N(z)}$: $2\\cdot{dz(pz)}-1={R(dz(2 * pz - 1))}$")

    def aproximacion(d, r):
        n = r.choice([100, 200, 400, 500, 900])
        p = r.choice([Q(1, 2), Q(1, 5), Q(1, 10), Q(3, 10), Q(2, 5)])
        mu, s2 = n * p, n * p * (1 - p)
        s = math.sqrt(s2)
        if d == "B":
            return (f"Si $X\\sim B({n};\\,{N(p)})$, ¿qué normal la aproxima? Indica $\\mu$ y $\\sigma$.", f"$\\mu=np={R(N(mu))}$, $\\sigma=\\sqrt{{npq}}\\approx{R(N(s))}$")
        if d == "M":
            nn, pp = r.choice([(10, Q(1, 10)), (20, Q(1, 20)), (50, Q(1, 2)), (30, Q(1, 2)), (15, Q(1, 10)), (200, Q(3, 10))])
            ok = nn * pp >= 5 and nn * (1 - pp) >= 5
            return (f"¿Es adecuado aproximar $B({nn};\\,{N(pp)})$ por una normal? Usa el criterio $np\\ge5$ y $nq\\ge5$.",
                    f"$np={N(nn * pp)}$, $nq={N(nn * (1 - pp))}$: " + R("sí" if ok else "no") + ".")
        k = round(float(mu + r.choice([1, Q(15, 10), 2]) * s))
        z = round((k - float(mu)) / s, 2)
        pz = zt(z)
        return (f"Se repite ${n}$ veces, de forma independiente, un experimento con probabilidad de éxito ${N(p)}$. Aproxima con la normal la probabilidad de obtener más de ${k}$ éxitos. Usa $P(Z\\le{N(z)})={dz(pz)}$.",
                f"$\\mu={N(mu)}$, $\\sigma\\approx{N(s)}$, $z\\approx{N(z)}$: $P\\approx1-{dz(pz)}={R(dz(1 - pz))}$")

    def intervalos(d, r):
        var, u, mu, s = r.choice(CTX_N)
        n = r.choice([25, 36, 49, 64, 100, 144, 400])
        xb = mu + r.randint(-3, 3) * s / 10
        nivel = r.choice([(90, Q(164, 100)), (95, Q(196, 100)), (99, Q(258, 100))])
        e = nivel[1] * s / math.isqrt(n)
        if d == "B":
            return (f"Para un nivel de confianza del ${nivel[0]}\\%$ se usa $z={N(nivel[1])}$. Si $\\sigma={N(s)}$ y $n={n}$, calcula el error $E=z\\cdot\\dfrac{{\\sigma}}{{\\sqrt n}}$.",
                    f"$E={N(nivel[1])}\\cdot\\dfrac{{{N(s)}}}{{{math.isqrt(n)}}}\\approx{R(N(e))}$")
        if d == "M":
            return (f"En una muestra de ${n}$ casos de {var} se obtuvo $\\bar x={N(xb)}$ {u}. Si $\\sigma={N(s)}$, construye el intervalo de confianza del ${nivel[0]}\\%$ para $\\mu$ ($z={N(nivel[1])}$).",
                    f"$E\\approx{N(e)}$: $\\left[{R(N(xb - e))};\\ {R(N(xb + e))}\\right]$")
        n2 = 4 * n
        return (f"Con $n={n}$ el error del intervalo de confianza es ${N(e)}$ {u}. ¿Qué pasa con el error si la muestra se cuadruplica? ¿Y si se aumenta el nivel de confianza?",
                f"Con $n={n2}$ el error se reduce a la mitad: ${R(N(e / 2))}$; al aumentar el nivel de confianza, el intervalo " + R("se ensancha") + ".")

    def problemas(d, r):
        var, u, mu, s = r.choice(CTX_N)
        z = r.choice([Q(1), Q(15, 10), Q(2), Q(12, 10), Q(5, 10)])
        x = mu + z * s
        pz = zt(float(z))
        n = r.choice([500, 1000, 2000])
        if d == "B":
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. ¿Qué porcentaje supera ${N(x)}$ {u}? Usa $P(Z\\le{N(z)})={dz(pz)}$.",
                    f"$1-{dz(pz)}={dz(1 - pz)}$: ${R(PC(100 * (1 - pz), 2))}$")
        if d == "M":
            return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. De ${N(n)}$ casos, ¿cuántos se espera que estén bajo ${N(x)}$ {u}? Usa $P(Z\\le{N(z)})={dz(pz)}$.",
                    f"${N(n)}\\cdot{dz(pz)}\\approx{R(N(round(n * pz)))}$")
        z95 = Q(164, 100)
        return (f"{var[0].upper() + var[1:]} es normal con $\\mu={N(mu)}$ y $\\sigma={N(s)}$. ¿Sobre qué valor está el $5\\%$ superior? Usa $P(Z\\le1{{,}}64)\\approx0{{,}}95$.",
                f"$x=\\mu+1{{,}}64\\sigma={R(N(mu + z95 * s))}$ {u}")

    return dict(densidad=densidad, parametros=parametros, regla=regla, tabla_z=tabla_z, estandarizar=estandarizar,
                aproximacion=aproximacion, intervalos=intervalos, problemas=problemas)


def norm():
    COD = "4M-EST-NORM"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Distribución normal", "Distribución normal (OA 2)",
                 "Variable continua y densidad; normal y sus parámetros; regla 68-95-99,7; normal estándar y tabla Z; estandarización; aproximación de la binomial; intervalos de confianza", "OA 2")
    G = gens_norm(F)
    v = set()
    L = serie(G["densidad"], "BBBBMMMMAAA", 71, v)
    L += [("B", "¿Cuál de estas variables es continua: el número de hijos o la estatura?", R("La estatura") + ": puede tomar cualquier valor de un intervalo."),
          ("M", "Si $X$ es continua, ¿qué representa el área bajo la curva de densidad entre $a$ y $b$?", R("$P(a\\le X\\le b)$") + ".")]
    sec(K, "Variable aleatoria continua y densidad", s(1), "representacion", "En una variable continua, la probabilidad es un área bajo la curva de densidad.", L, hab="Representar")
    sec(K, "Distribución normal y sus parámetros", s(2), "representacion", "$\\mu$ ubica el centro de la campana y $\\sigma$ su ancho.", serie(G["parametros"], "BBBBMMMMMAAA", 72, v), hab="Representar")
    sec(K, "Regla 68-95-99,7", s(3), "practica", "Cuenta cuántas desviaciones estándar te alejas de la media.", serie(G["regla"], "BBBBBMMMMMAAA", 73, v))
    sec(K, "Normal estándar y tabla Z", s(4), "practica", "Usa el complemento y la simetría de la curva.", serie(G["tabla_z"], "BBBBBMMMMMAAA", 74, v))
    sec(K, "Estandarización", s(5), "practica", "Transforma con $z=\\dfrac{x-\\mu}{\\sigma}$ y usa la tabla.", serie(G["estandarizar"], "BBBBBMMMMMAAA", 75, v))
    sec(K, "Aproximación de la binomial a la normal", s(6), "practica", "Usa $\\mu=np$ y $\\sigma=\\sqrt{npq}$ cuando $np\\ge5$ y $nq\\ge5$.", serie(G["aproximacion"], "BBBBMMMMMAAAA", 76, v), hab="Modelar")
    sec(K, "Intervalos de confianza para la media", s(7), "practica", "El intervalo es $\\bar x\\pm z\\cdot\\dfrac{\\sigma}{\\sqrt n}$.", serie(G["intervalos"], "BBBBBMMMMMAAA", 77, v), hab="Modelar")
    L = serie(G["problemas"], "BBBBMMMMMAAA", 78, v)
    L += [("A", "Un fabricante garantiza baterías por $36$ horas. Si la duración es $N(40;\\,4)$, ¿qué porcentaje deberá reponer? ($P(Z\\le1)=0{,}8413$)", "$z=-1$: $1-0{,}8413=" + R("15{,}87\\%") + "$")]
    sec(K, "Problemas de aplicación", s(8), "problema_rutinario", "Estandariza, usa la tabla e interpreta el resultado en el contexto.", L, hab="Modelar")

    K.bloque(s(1), "Variable aleatoria continua y densidad",
             "Una variable \\textbf{continua} puede tomar cualquier valor de un intervalo (estatura, tiempo, masa). Se describe con una \\textbf{función de densidad} $f(x)\\ge0$: la probabilidad de un intervalo es el \\textbf{área} bajo la curva y el área total es $1$.",
             definicion="P(a\\le X\\le b)=\\text{área bajo }f\\text{ entre }a\\text{ y }b\\qquad P(X=a)=0",
             ejemplos=[("Uniforme entre $0$ y $10$: $P(2\\le X\\le5)$.", "$3\\cdot\\dfrac{1}{10}=\\ro{0{,}3}$."), ("$P(X=4)$.", "$\\ro{0}$.")], n_ej=6, cols=1)
    K.bloque(s(2), "Distribución normal y sus parámetros",
             "La \\textbf{distribución normal} $N(\\mu;\\sigma)$ tiene forma de campana, es simétrica respecto de la media $\\mu$ y su ancho depende de la desviación estándar $\\sigma$. Modela muchas mediciones naturales.",
             definicion="X\\sim N(\\mu;\\sigma)",
             ejemplos=[("Estaturas $N(165;\\,8)$.", "Centro en $\\ro{165}$ cm."), ("Mayor $\\sigma$.", "Curva \\ro{más ancha y baja}.")],
             ilustracion=F.fila([normal(165, 8)]), n_ej=6, cols=1)
    K.bloque(s(3), "Regla 68-95-99,7",
             "En toda distribución normal, aproximadamente el $68\\%$ de los datos está a menos de $1\\sigma$ de la media, el $95\\%$ a menos de $2\\sigma$ y el $99{,}7\\%$ a menos de $3\\sigma$.",
             definicion="\\mu\\pm\\sigma:\\ 68\\%\\qquad\\mu\\pm2\\sigma:\\ 95\\%\\qquad\\mu\\pm3\\sigma:\\ 99{,}7\\%",
             ejemplos=[("$N(165;\\,8)$: $95\\%$ central.", "Entre $\\ro{149}$ y $\\ro{181}$ cm."), ("Mayor que $173$.", "$\\dfrac{100-68}{2}=\\ro{16\\%}$.")],
             ilustracion=F.fila([normal(0, 1, -1, 1, zs=True, rotulos=[(0, "$68\\%$")])]), n_ej=6, cols=1)
    K.bloque(s(4), "Normal estándar y tabla Z",
             "La \\textbf{normal estándar} $Z\\sim N(0;1)$ tiene media $0$ y desviación $1$. La tabla Z entrega $P(Z\\le z)$; para otros casos se usan el complemento y la simetría.",
             definicion="P(Z>z)=1-P(Z\\le z)\\qquad P(Z\\le-z)=1-P(Z\\le z)",
             ejemplos=[("$P(Z\\le1)=0{,}8413$: $P(Z>1)$.", "$\\ro{0{,}1587}$."), ("$P(-1\\le Z\\le1)$.", "$2\\cdot0{,}8413-1=\\ro{0{,}6826}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Estandarización",
             "Para calcular probabilidades en cualquier normal se transforma el valor $x$ en su \\textbf{puntaje} $z$, que indica a cuántas desviaciones estándar está de la media.",
             definicion="z=\\dfrac{x-\\mu}{\\sigma}",
             ejemplos=[("$N(500;\\,100)$, $x=650$.", "$z=\\ro{1{,}5}$."), ("$P(X<650)$ con $P(Z\\le1{,}5)=0{,}9332$.", "$\\ro{0{,}9332}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Aproximación de la binomial a la normal",
             "Si $n$ es grande, la binomial $B(n;p)$ se parece a una normal con la misma media y desviación. Se acepta cuando $np\\ge5$ y $nq\\ge5$.",
             definicion="B(n;p)\\approx N\\left(np;\\ \\sqrt{npq}\\right)",
             ejemplos=[("$B(100;\\,0{,}5)$.", "$N(\\ro{50};\\ \\ro{5})$."), ("$B(10;\\,0{,}1)$.", "$np=1$: \\ro{no es adecuado}.")], n_ej=6, cols=1)
    K.bloque(s(7), "Intervalos de confianza para la media",
             "Con una muestra de tamaño $n$ y media $\\bar x$, el \\textbf{intervalo de confianza} estima la media poblacional $\\mu$. El valor $z$ depende del nivel de confianza: $1{,}64$ ($90\\%$), $1{,}96$ ($95\\%$), $2{,}58$ ($99\\%$).",
             definicion="\\left[\\bar x-z\\cdot\\dfrac{\\sigma}{\\sqrt n};\\ \\bar x+z\\cdot\\dfrac{\\sigma}{\\sqrt n}\\right]",
             ejemplos=[("$\\bar x=52$, $\\sigma=10$, $n=100$, $95\\%$.", "$E=1{,}96$: $\\ro{[50{,}04;\\ 53{,}96]}$."), ("Si $n$ se cuadruplica.", "El error \\ro{se reduce a la mitad}.")], n_ej=6, cols=1)
    K.bloque(s(8), "Problemas de aplicación",
             "Para resolver un problema con la normal: identifica $\\mu$ y $\\sigma$, dibuja la curva y sombrea el área pedida, estandariza, usa la tabla y responde en el contexto (porcentaje, cantidad esperada o valor límite).",
             definicion="x\\ \\to\\ z\\ \\to\\ \\text{tabla}\\ \\to\\ \\text{respuesta}",
             ejemplos=[("Baterías $N(40;\\,4)$: menos de $36$ horas.", "$z=-1$: $\\ro{15{,}87\\%}$."), ("Puntaje $N(500;\\,100)$: el $5\\%$ superior.", "Sobre $\\ro{664}$ puntos.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "Si $X$ es una variable continua, $P(X=3)$ es:", "$0$", [("$\\dfrac13$", "lo trata como discreta"), ("$1$", "confunde con el área total"), ("$f(3)$", "confunde densidad con probabilidad")])
    K.vf(s(1), "M", "El área total bajo una función de densidad es $1$.", True, "Es la probabilidad de todo el recorrido.")
    K.sm(s(2), "M", "Dos normales tienen la misma media; la de mayor $\\sigma$ es:", "más ancha y más baja", [("más angosta y más alta", "invierte el efecto"), ("desplazada a la derecha", "confunde $\\sigma$ con $\\mu$"), ("igual", "ignora $\\sigma$")], hab="Representar")
    K.sm(s(3), "M", "Si $X\\sim N(165;\\,8)$, ¿qué porcentaje de los datos supera $173$?", "$16\\%$", [("$34\\%$", "toma la mitad del $68\\%$"), ("$32\\%$", "toma las dos colas"), ("$68\\%$", "toma el centro")])
    K.vf(s(3), "B", "En una normal, cerca del $95\\%$ de los datos está entre $\\mu-2\\sigma$ y $\\mu+2\\sigma$.", True, "Es la regla $68$-$95$-$99{,}7$.")
    K.sm(s(4), "M", "Si $P(Z\\le1)=0{,}8413$, entonces $P(Z\\le-1)$ es:", "$0{,}1587$", [("$-0{,}8413$", "cambia el signo a la probabilidad"), ("$0{,}8413$", "ignora el signo"), ("$0{,}6826$", "calcula el intervalo central")])
    K.sm(s(5), "B", "Si $X\\sim N(500;\\,100)$, el puntaje $z$ de $x=650$ es:", "$1{,}5$", [("$6{,}5$", "divide $650$ por $100$"), ("$150$", "no divide por $\\sigma$"), ("$-1{,}5$", "resta al revés")])
    K.sm(s(5), "A", "Con $X\\sim N(40;\\,4)$ y $P(Z\\le1)=0{,}8413$, la probabilidad de que $X<36$ es:", "$0{,}1587$", [("$0{,}8413$", "no usa la simetría"), ("$0{,}36$", "usa el valor de $x$"), ("$0{,}68$", "aplica la regla sin pensar")], hab="Modelar")
    K.sm(s(6), "M", "La normal que aproxima a $B(100;\\,0{,}5)$ es:", "$N(50;\\,5)$", [("$N(50;\\,25)$", "usa la varianza como $\\sigma$"), ("$N(100;\\,0{,}5)$", "copia $n$ y $p$"), ("$N(0;\\,1)$", "usa la estándar")])
    K.vf(s(6), "M", "$B(10;\\,0{,}1)$ se puede aproximar bien por una normal.", False, "$np=1<5$.")
    K.sm(s(7), "A", "Con $\\bar x=52$, $\\sigma=10$, $n=100$ y $95\\%$ de confianza ($z=1{,}96$), el intervalo para $\\mu$ es:", "$[50{,}04;\\ 53{,}96]$",
         [("$[32{,}4;\\ 71{,}6]$", "no divide por $\\sqrt n$"), ("$[51{,}804;\\ 52{,}196]$", "divide por $n$"), ("$[42;\\ 62]$", "usa $\\pm\\sigma$")], hab="Modelar")
    K.vf(s(7), "A", "Si se aumenta el nivel de confianza, manteniendo $n$, el intervalo se hace más angosto.", False, "Aumenta $z$ y el intervalo se ensancha.")
    K.tp(s(4), "M", "Relaciona cada probabilidad con su cálculo, si $P(Z\\le1)=0{,}8413$.", [("$P(Z>1)$", "$0{,}1587$"), ("$P(Z\\le-1)$", "$0{,}1587$ por simetría"), ("$P(-1\\le Z\\le1)$", "$0{,}6826$")], ["$1{,}8413$"])
    K.tp(s(7), "M", "Relaciona cada nivel de confianza con su valor $z$.", [("$90\\%$", "$1{,}64$"), ("$95\\%$", "$1{,}96$"), ("$99\\%$", "$2{,}58$")], ["$3$"])
    ficha = {"numero": 2, "titulo": "Distribución normal",
             "oa": {"numero": "2", "texto": "Fundamentar decisiones en situaciones de incerteza a partir del análisis crítico de datos estadísticos y con base en los modelos binomial y normal."},
             "objetivo": "Usar la distribución normal para calcular probabilidades con la regla empírica y la tabla Z, aproximar la binomial y estimar la media poblacional con intervalos de confianza.",
             "indicadores": ["Interpretan la densidad de una variable continua.", "Describen la normal por sus parámetros.", "Aplican la regla $68$-$95$-$99{,}7$.",
                             "Usan la tabla Z con complemento y simetría.", "Estandarizan valores y calculan probabilidades.", "Aproximan la binomial por la normal.",
                             "Construyen e interpretan intervalos de confianza.", "Resuelven problemas en contexto."],
             "definicion": "$z=\\dfrac{x-\\mu}{\\sigma}$ y el intervalo de confianza para $\\mu$ es $\\bar x\\pm z\\dfrac{\\sigma}{\\sqrt n}$.",
             "ejemplo": "Si $X\\sim N(500;\\,100)$, $P(X<650)=P(Z<1{,}5)=0{,}9332$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_norm():
    F = reg("4M-EST-NORM")
    G = gens_norm(F)
    return [
        S("01", "Probabilidad como área", "representacion", "Calcula áreas bajo la densidad.", G["densidad"]),
        S("02", "Parámetros de la normal", "representacion", "Identifica $\\mu$ y $\\sigma$.", G["parametros"]),
        S("03", "Usar la regla empírica", "practica", "Usa $68$, $95$ y $99{,}7\\%$.", G["regla"]),
        S("04", "Usar la tabla Z", "practica", "Usa complemento y simetría.", G["tabla_z"]),
        S("05", "Estandarizar", "practica", "Calcula $z$ y usa la tabla.", G["estandarizar"]),
        S("06", "Aproximar la binomial", "practica", "Usa $np$ y $\\sqrt{npq}$.", G["aproximacion"]),
        S("07", "Intervalos de confianza", "practica", "Calcula $\\bar x\\pm z\\frac{\\sigma}{\\sqrt n}$.", G["intervalos"]),
        S("08", "Problemas con la normal", "problema_rutinario", "Estandariza e interpreta.", G["problemas"]),
    ]


SPECS = {"4M-EST-BIN": amp_bin, "4M-EST-NORM": amp_norm}

if __name__ == "__main__":
    bino()
    norm()
