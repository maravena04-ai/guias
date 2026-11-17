"""Datos y Azar 1.º medio: reglas de la probabilidad y azar (1M-EST-PROB), tablas de doble entrada y nubes de puntos
(1M-EST-DOS) y datos agrupados en intervalos (1M-EST-AGRU, ampliación PAES).

Fuentes: «Ficha de trabajo N°1» (intersección, eventos independientes y dependientes), «Ficha de trabajo N°2»
(preguntas de alternativas) y «Medidas de tendencia central / posición para datos agrupados» (fórmulas de moda,
mediana y percentiles con L, A, f y F). Galton, paseos aleatorios, doble entrada y nubes de puntos se redactaron aparte.
Uso (desde la raíz):  python3 herramientas/fabricas/est_1m.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, N, PC, R, arbol, datos_txt, figm, galton, histograma, nube, nuevo, serie, tabla)  # noqa: E402
from est_7b import frecs_total, sec  # noqa: E402


def conj(xs):
    return "\\{" + ",".join(str(x) for x in sorted(xs)) + "\\}" if xs else "\\varnothing"


EVENTOS = [("par", lambda x: x % 2 == 0), ("impar", lambda x: x % 2 == 1), ("múltiplo de $3$", lambda x: x % 3 == 0),
           ("múltiplo de $4$", lambda x: x % 4 == 0), ("múltiplo de $5$", lambda x: x % 5 == 0),
           ("primo", lambda x: x > 1 and all(x % k for k in range(2, int(x ** .5) + 1))), ("mayor que $6$", lambda x: x > 6),
           ("menor que $5$", lambda x: x < 5), ("divisor de $12$", lambda x: 12 % x == 0), ("cuadrado perfecto", lambda x: int(x ** .5) ** 2 == x)]


# ====================================================================================== 1M-EST-PROB
def gens_prob(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def operaciones(d, r):
        n = r.choice([10, 12, 15, 20])
        (na, fa), (nb, fb) = r.sample(EVENTOS, 2)
        A = {x for x in range(1, n + 1) if fa(x)}
        B = {x for x in range(1, n + 1) if fb(x)}
        if not A or not B:
            return None
        intro = f"Se elige al azar un número del $1$ al ${n}$. Sean $A$: «es {na}» y $B$: «es {nb}»."
        if d == "B":
            return f"{intro} Escribe $A\\cup B$ y $A\\cap B$.", f"$A\\cup B={R(conj(A | B))}$; $A\\cap B={R(conj(A & B))}$"
        if d == "M":
            Ac = set(range(1, n + 1)) - A
            return f"{intro} Escribe $A^c$ y calcula $P(A^c)$.", f"$A^c={conj(Ac)}$: $P(A^c)={R(FR(Q(len(Ac), n)))}$"
        return (f"{intro} Calcula $P(A\\cap B)$ y $P(A\\cup B)$. ¿Son $A$ y $B$ mutuamente excluyentes?",
                f"$P(A\\cap B)={R(FR(Q(len(A & B), n)))}$, $P(A\\cup B)={R(FR(Q(len(A | B), n)))}$; " + (R("sí son excluyentes") if not A & B else R("no son excluyentes")) + ".")

    def aditiva(d, r):
        if d == "B":
            a, b, c = r.randint(2, 7), r.randint(2, 7), r.randint(2, 7)
            t = a + b + c
            return (f"Una urna tiene ${a}$ bolitas rojas, ${b}$ azules y ${c}$ verdes. ¿Cuál es la probabilidad de sacar una roja o una azul?",
                    f"Son excluyentes: $\\dfrac{{{a}}}{{{t}}}+\\dfrac{{{b}}}{{{t}}}={R(FR(Q(a + b, t)))}$")
        if d == "M":
            n = r.choice([20, 30, 40, 50])
            (na, fa), (nb, fb) = r.sample(EVENTOS[:6], 2)
            A = {x for x in range(1, n + 1) if fa(x)}
            B = {x for x in range(1, n + 1) if fb(x)}
            if not A & B:
                return None
            return (f"Se elige al azar un número del $1$ al ${n}$. Calcula la probabilidad de que sea {na} o {nb}, usando la regla aditiva.",
                    f"$\\dfrac{{{len(A)}}}{{{n}}}+\\dfrac{{{len(B)}}}{{{n}}}-\\dfrac{{{len(A & B)}}}{{{n}}}={R(FR(Q(len(A | B), n)))}$")
        ev = r.choice([("un corazón o una figura (J, Q o K)", 13, 12, 3), ("un as o una carta roja", 4, 26, 2), ("un trébol o un número par", 13, 20, 5),
                       ("una carta negra o un rey", 26, 4, 2), ("un diamante o un as", 13, 4, 1)])
        return (f"Se saca una carta de un naipe inglés de $52$ cartas. Calcula la probabilidad de obtener {ev[0]}.",
                f"$\\dfrac{{{ev[1]}}}{{52}}+\\dfrac{{{ev[2]}}}{{52}}-\\dfrac{{{ev[3]}}}{{52}}={R(FR(Q(ev[1] + ev[2] - ev[3], 52)))}$")

    def aditiva_datos(d, r):
        pa, pb = Q(r.randint(2, 7), 10), Q(r.randint(2, 7), 10)
        pab = Q(r.randint(1, int(min(pa, pb) * 10)), 10)
        pu = pa + pb - pab
        if pu > 1:
            return None
        if d == "B":
            return (f"Si $P(A)={N(pa)}$, $P(B)={N(pb)}$ y $P(A\\cap B)={N(pab)}$, calcula $P(A\\cup B)$.", f"${N(pa)}+{N(pb)}-{N(pab)}={R(N(pu))}$")
        if d == "M":
            return (f"Si $P(A\\cup B)={N(pu)}$, $P(A)={N(pa)}$ y $P(B)={N(pb)}$, calcula $P(A\\cap B)$.", f"${N(pa)}+{N(pb)}-{N(pu)}={R(N(pab))}$")
        a, b, ab, n = r.randint(12, 25), r.randint(10, 20), r.randint(3, 9), r.choice([40, 50, 60])
        if a + b - ab > n:
            return None
        return (f"En un curso de ${n}$ estudiantes, ${a}$ practican fútbol, ${b}$ básquetbol y ${ab}$ ambos deportes. Se elige uno al azar. ¿Cuál es la probabilidad de que practique al menos uno de los dos? ¿Y ninguno?",
                f"$P(F\\cup B)=\\dfrac{{{a}+{b}-{ab}}}{{{n}}}={R(FR(Q(a + b - ab, n)))}$; ninguno: ${R(FR(Q(n - a - b + ab, n)))}$")

    def independientes(d, r):
        if d == "B":
            ev = r.choice([("cara y un $5$", Q(1, 2), Q(1, 6)), ("sello y un número par", Q(1, 2), Q(1, 2)), ("cara y un número mayor que $4$", Q(1, 2), Q(1, 3))])
            return (f"Se lanzan una moneda y un dado. Usa la regla multiplicativa para calcular la probabilidad de obtener {ev[0]}.",
                    f"$P={FR(ev[1])}\\cdot{FR(ev[2])}={R(FR(ev[1] * ev[2]))}$")
        if d == "M":
            a, b = r.randint(2, 6), r.randint(2, 6)
            k = r.choice([2, 3])
            p = Q(a, a + b)
            return (f"Una urna tiene ${a}$ bolitas blancas y ${b}$ negras. Se saca una, se devuelve y se repite hasta completar ${k}$ extracciones. ¿Cuál es la probabilidad de que todas sean blancas?",
                    f"Con reposición son independientes: $\\left({FR(p)}\\right)^{k}={R(FR(p ** k))}$")
        p = Q(r.choice([60, 70, 75, 80, 90]), 100)
        k = r.choice([2, 3])
        return (f"Un tirador acierta al blanco con probabilidad ${N(p)}$ en cada disparo, de forma independiente. Si dispara ${k}$ veces, ¿cuál es la probabilidad de que falle todas? ¿Y de que acierte al menos una?",
                f"Falla todas: ${N(1 - p)}^{k}={R(N((1 - p) ** k, 4))}$; al menos una: $1-{N((1 - p) ** k, 4)}={R(N(1 - (1 - p) ** k, 4))}$")

    def dependientes(d, r):
        a, b = r.randint(3, 8), r.randint(3, 8)
        t = a + b
        if d == "B":
            return (f"Una caja tiene ${a}$ fichas rojas y ${b}$ azules. Se sacan dos, sin reposición. ¿Cuál es la probabilidad de que ambas sean rojas?",
                    f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{a - 1}}}{{{t - 1}}}={R(FR(Q(a * (a - 1), t * (t - 1))))}$")
        if d == "M":
            return (f"Una caja tiene ${a}$ fichas rojas y ${b}$ azules. Se sacan dos, sin reposición. ¿Cuál es la probabilidad de que la primera sea roja y la segunda azul?",
                    f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}={R(FR(Q(a * b, t * (t - 1))))}$")
        c = r.randint(2, 5)
        t = a + b + c
        return (f"En una bolsa hay ${a}$ caramelos de menta, ${b}$ de frutilla y ${c}$ de limón. Se sacan tres sin reposición. ¿Cuál es la probabilidad de que sean uno de cada sabor en el orden menta, frutilla, limón?",
                f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}\\cdot\\dfrac{{{c}}}{{{t - 2}}}={R(FR(Q(a * b * c, t * (t - 1) * (t - 2))))}$")

    def arboles(d, r):
        a, b = r.randint(2, 6), r.randint(2, 6)
        t = a + b
        rep = d == "B"
        if rep:
            pa, pb = Q(a, t), Q(b, t)
            niv = [[("$R$", f"${FR(pa)}$"), ("$A$", f"${FR(pb)}$")], [("$R$", f"${FR(pa)}$"), ("$A$", f"${FR(pb)}$")]]
            p = 2 * pa * pb
            txt = "con reposición"
            sol = f"$P=2\\cdot{FR(pa)}\\cdot{FR(pb)}={R(FR(p))}$"
        else:
            niv = [[("$R$", f"${FR(Q(a, t))}$"), ("$A$", f"${FR(Q(b, t))}$")],
                   [[("$R$", f"${FR(Q(a - 1, t - 1))}$"), ("$A$", f"${FR(Q(b, t - 1))}$")], [("$R$", f"${FR(Q(a, t - 1))}$"), ("$A$", f"${FR(Q(b - 1, t - 1))}$")]]]
            p = Q(a, t) * Q(b, t - 1) + Q(b, t) * Q(a, t - 1)
            txt = "sin reposición"
            sol = f"$P={FR(Q(a, t))}\\cdot{FR(Q(b, t - 1))}+{FR(Q(b, t))}\\cdot{FR(Q(a, t - 1))}={R(FR(p))}$"
        g = arbol(niv, finales=["$RR$", "$RA$", "$AR$", "$AA$"])
        if d == "A":
            p2 = Q(a, t) * Q(a - 1, t - 1) + Q(b, t) * Q(b - 1, t - 1)
            return (f"Una urna tiene ${a}$ bolitas rojas ($R$) y ${b}$ azules ($A$). Se sacan dos {txt}. Con el árbol, calcula la probabilidad de que sean del mismo color.\\\\{fig(g)}",
                    f"$P(RR)+P(AA)={R(FR(p2))}$")
        return (f"Una urna tiene ${a}$ bolitas rojas ($R$) y ${b}$ azules ($A$). Se sacan dos {txt}. Con el árbol, calcula la probabilidad de obtener una de cada color.\\\\{fig(g)}",
                sol)

    def galton_g(d, r):
        n = {"B": 3, "M": 4, "A": r.choice([5, 6])}[d]
        k = r.randint(0, n)
        if d == "B":
            camino = "".join(r.choice("ID") for _ in range(n))
            g = galton(n, camino)
            return (f"En la tabla de Galton de ${n}$ filas, en cada clavo la bolita va a la izquierda (I) o a la derecha (D) con igual probabilidad. ¿En qué casillero cae la bolita del camino {camino} y cuántos caminos posibles hay en total?\\\\{fig(g)}",
                    f"Casillero ${R(camino.count('D'))}$ (cantidad de D); caminos: $2^{n}={R(2 ** n)}$")
        g = galton(n)
        c = math.comb(n, k)
        if d == "M":
            return (f"En una tabla de Galton de ${n}$ filas, ¿cuál es la probabilidad de que una bolita caiga en el casillero ${k}$ (es decir, que vaya ${k}$ veces a la derecha)?\\\\{fig(g)}",
                    f"Caminos con ${k}$ D: ${c}$ de $2^{n}={2 ** n}$: $P={R(FR(Q(c, 2 ** n)))}$")
        m = r.choice([100, 200, 256, 500, 640])
        return (f"Se dejan caer ${m}$ bolitas en una tabla de Galton de ${n}$ filas. ¿Cuántas se espera que caigan en el casillero ${k}$?",
                f"$P={FR(Q(c, 2 ** n))}$: ${R(N(Q(c * m, 2 ** n), 1))}$ bolitas")

    def paseo(d, r):
        n = {"B": 2, "M": r.choice([3, 4]), "A": r.choice([4, 5, 6])}[d]
        if d == "B":
            return ("Una ficha parte en $0$ y en cada paso avanza $1$ a la derecha o $1$ a la izquierda, con igual probabilidad, según una moneda. Después de $2$ pasos, ¿en qué posiciones puede estar y con qué probabilidad?",
                    "$-2$: $\\dfrac14$; $0$: $\\dfrac12$; $2$: $\\dfrac14$ (" + R("caminos $II$, $ID$, $DI$, $DD$") + ")")
        pos = r.choice([p for p in range(-n, n + 1) if (p + n) % 2 == 0])
        k = (n + pos) // 2
        c = math.comb(n, k)
        if d == "M":
            return (f"Una ficha parte en $0$ y en cada paso avanza $1$ a la derecha o $1$ a la izquierda con igual probabilidad. Después de ${n}$ pasos, ¿cuál es la probabilidad de estar en la posición ${pos}$?",
                    f"Necesita ${k}$ pasos a la derecha: $\\dfrac{{{c}}}{{2^{n}}}={R(FR(Q(c, 2 ** n)))}$")
        return (f"En un paseo aleatorio de ${n}$ pasos ($+1$ o $-1$ con igual probabilidad) desde $0$, ¿cuál es la probabilidad de terminar en $0$? ¿Y de terminar lejos del origen, a más de $2$ unidades?",
                (f"En $0$: $\\dfrac{{{math.comb(n, n // 2)}}}{{{2 ** n}}}={R(FR(Q(math.comb(n, n // 2), 2 ** n)))}$" if n % 2 == 0 else f"En $0$: {R('imposible')} (con ${n}$ pasos impares)") +
                f"; a más de $2$: ${R(FR(Q(sum(math.comb(n, j) for j in range(n + 1) if abs(2 * j - n) > 2), 2 ** n)))}$")

    def problemas(d, r):
        if d == "B":
            p = Q(r.choice([1, 2]), 3)
            return (f"De una población, ${FR(p)}$ trabaja en la agricultura y el resto en la construcción. Se eligen dos personas al azar, de forma independiente. ¿Cuál es la probabilidad de que ambas trabajen en la construcción?",
                    f"$\\left({FR(1 - p)}\\right)^2={R(FR((1 - p) ** 2))}$")
        if d == "M":
            pl, ps = Q(r.randint(2, 6), 10), Q(r.randint(5, 9), 10)
            return (f"La probabilidad de que llueva el sábado es ${N(pl)}$ y la de que el equipo gane, si no llueve, es ${N(ps)}$ (si llueve, se suspende). ¿Cuál es la probabilidad de que el equipo gane el sábado?",
                    f"$(1-{N(pl)})\\cdot{N(ps)}={R(N((1 - pl) * ps, 3))}$")
        p = Q(r.choice([1, 2, 3]), r.choice([10, 20]))
        return (f"Un examen de verdadero o falso tiene $3$ preguntas y Pedro responde al azar. ¿Cuál es la probabilidad de que acierte al menos una?",
                f"$1-\\left(\\dfrac12\\right)^3={R(FR(Q(7, 8)))}$")

    return dict(operaciones=operaciones, aditiva=aditiva, aditiva_datos=aditiva_datos, independientes=independientes, dependientes=dependientes,
                arboles=arboles, galton=galton_g, paseo=paseo, problemas=problemas)


def prob():
    COD = "1M-EST-PROB"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Reglas de la probabilidad y azar", "Reglas de probabilidad (OA 14 y 15)",
                 "Unión, intersección y complemento; reglas aditiva y multiplicativa; eventos dependientes; árboles; tabla de Galton y paseos aleatorios", "OA 14 y OA 15")
    G = gens_prob(F)
    v = set()
    sec(K, "Unión, intersección y complemento", s(1), "practica", "Escribe los eventos como conjuntos y opera con ellos.",
        serie(G["operaciones"], "BBBBBMMMMMAAAA", 71, v), hab="Representar")
    L = serie(G["aditiva"], "BBBBMMMMMAAA", 72, v) + serie(G["aditiva_datos"], "BBMMA", 73, v)
    sec(K, "Regla aditiva", s(2), "practica", "Usa $P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$; si son excluyentes, la intersección es $0$.", L)
    L = serie(G["independientes"], "BBBBMMMMMAAA", 74, v)
    L += [("M", "Explica por qué al lanzar una moneda y un dado los resultados son independientes.", "Porque " + R("el resultado de uno no cambia las probabilidades del otro") + ".")]
    sec(K, "Eventos independientes: regla multiplicativa", s(3), "practica", "Si los eventos son independientes, multiplica sus probabilidades.", L)
    L = serie(G["dependientes"], "BBBBBMMMMMAAA", 75, v)
    sec(K, "Eventos dependientes", s(4), "practica", "Sin reposición, la segunda probabilidad cambia: descuenta lo que ya salió.", L)
    L = serie(G["arboles"], "BBBBMMMMMAAA", 76, v)
    sec(K, "Combinación de reglas con árboles", s(5), "representacion", "Multiplica a lo largo de cada rama y suma las ramas que cumplen el evento.", L, hab="Representar")
    L = serie(G["galton"], "BBBMMMMAA", 77, v) + serie(G["paseo"], "BMMMAA", 78, v)
    sec(K, "Tabla de Galton y paseos aleatorios", s(6), "problema_rutinario", "Cuenta los caminos que llegan al resultado y divide por el total de caminos.", L, hab="Modelar")
    L = serie(G["problemas"], "BBBMMMA", 79, v)
    L += [("M", "De una población de ${1.500}$ personas, $\\dfrac13$ trabaja en la agricultura y el resto en la construcción. Si se eligen dos personas al azar e independientes, ¿cuál es la probabilidad de que ambas trabajen en la construcción?",
           "$\\left(\\dfrac23\\right)^2=" + R("\\dfrac49") + "$"),
          ("A", "Un sistema tiene dos alarmas independientes que funcionan con probabilidad $0{,}9$ y $0{,}8$. ¿Cuál es la probabilidad de que al menos una funcione?", "$1-0{,}1\\cdot0{,}2=" + R("0{,}98") + "$"),
          ("A", "Se lanza un dado hasta obtener un $6$. ¿Cuál es la probabilidad de necesitar exactamente tres lanzamientos?", "$\\dfrac56\\cdot\\dfrac56\\cdot\\dfrac16=" + R("\\dfrac{25}{216}") + "$"),
          ("B", "¿Cuál es la probabilidad de obtener dos caras al lanzar dos monedas?", "$\\dfrac12\\cdot\\dfrac12=" + R("\\dfrac14") + "$")]
    sec(K, "Problemas de probabilidad", s(7), "problema_rutinario", "Decide qué regla usar: aditiva para «o», multiplicativa para «y».", L, hab="Modelar")

    K.bloque(s(1), "Unión, intersección y complemento",
             "Los eventos son conjuntos de resultados. La \\textbf{unión} $A\\cup B$ ocurre si ocurre $A$ o $B$ (o ambos); la \\textbf{intersección} $A\\cap B$, si ocurren ambos; el \\textbf{complemento} $A^c$, si no ocurre $A$. Dos eventos son \\textbf{mutuamente excluyentes} si no pueden ocurrir a la vez ($A\\cap B=\\varnothing$).",
             definicion="P(A^c)=1-P(A)",
             ejemplos=[("Dado: $A$ par, $B$ mayor que $3$.", "$A\\cup B=\\ro{\\{2,4,5,6\\}}$, $A\\cap B=\\ro{\\{4,6\\}}$."),
                       ("$A$ par.", "$A^c=\\ro{\\{1,3,5\\}}$.")], n_ej=6, cols=1)
    K.bloque(s(2), "Regla aditiva",
             "La probabilidad de que ocurra $A$ o $B$ es la suma de sus probabilidades menos la de que ocurran ambos (que se contó dos veces). Si son excluyentes, basta sumar.",
             definicion="P(A\\cup B)=P(A)+P(B)-P(A\\cap B)",
             ejemplos=[("Carta: corazón o figura.", "$\\dfrac{13}{52}+\\dfrac{12}{52}-\\dfrac{3}{52}=\\ro{\\dfrac{11}{26}}$."),
                       ("Urna $3R$, $4A$, $5V$: roja o azul.", "$\\ro{\\dfrac{7}{12}}$.")],
             importante=["Si los eventos no son excluyentes y no se resta la intersección, se cuentan dos veces los casos comunes."], n_ej=6, cols=1)
    K.bloque(s(3), "Eventos independientes: regla multiplicativa",
             "Dos eventos son \\textbf{independientes} si que ocurra uno no cambia la probabilidad del otro (lanzar una moneda y un dado, extraer con reposición). Entonces la probabilidad de que ocurran ambos es el producto.",
             definicion="P(A\\cap B)=P(A)\\cdot P(B)",
             ejemplos=[("Moneda y dado: cara y $5$.", "$\\dfrac12\\cdot\\dfrac16=\\ro{\\dfrac{1}{12}}$."),
                       ("Acierta con $0{,}8$; dos disparos fallados.", "$0{,}2^2=\\ro{0{,}04}$.")], n_ej=6, cols=1)
    K.bloque(s(4), "Eventos dependientes",
             "Si se extrae \\textbf{sin reposición}, lo que sale primero cambia la composición: la segunda probabilidad se calcula con lo que queda.",
             definicion="P(A\\cap B)=P(A)\\cdot P(B\\text{ dado que ocurrió }A)",
             ejemplos=[("$4$ rojas y $6$ azules; dos rojas sin reposición.", "$\\dfrac{4}{10}\\cdot\\dfrac39=\\ro{\\dfrac{2}{15}}$."),
                       ("Roja y luego azul.", "$\\dfrac{4}{10}\\cdot\\dfrac69=\\ro{\\dfrac{4}{15}}$.")],
             observacion=["Con reposición la urna vuelve a ser la misma y los eventos son independientes."], n_ej=6, cols=1)
    K.bloque(s(5), "Combinación de reglas con árboles",
             "En un diagrama de árbol con probabilidades, se \\textbf{multiplica} a lo largo de cada camino (regla multiplicativa) y se \\textbf{suman} los caminos que cumplen el evento (regla aditiva, porque los caminos son excluyentes).",
             definicion="P(\\text{evento})=\\sum\\left(\\text{producto de cada camino favorable}\\right)",
             ejemplos=[("$3R$ y $2A$, con reposición: una de cada color.", "$2\\cdot\\dfrac35\\cdot\\dfrac25=\\ro{\\dfrac{12}{25}}$."),
                       ("Sin reposición.", "$\\dfrac35\\cdot\\dfrac24+\\dfrac25\\cdot\\dfrac34=\\ro{\\dfrac35}$.")],
             ilustracion=F.fila([arbol([[("$R$", "$\\frac35$"), ("$A$", "$\\frac25$")], [[("$R$", "$\\frac24$"), ("$A$", "$\\frac24$")], [("$R$", "$\\frac34$"), ("$A$", "$\\frac14$")]]],
                                       finales=["$RR$", "$RA$", "$AR$", "$AA$"])]), n_ej=6, cols=1)
    K.bloque(s(6), "Tabla de Galton y paseos aleatorios",
             "En la \\textbf{tabla de Galton}, cada bolita choca con $n$ filas de clavos y en cada uno va a la izquierda o a la derecha con probabilidad $\\frac12$. Llega al casillero $k$ si va $k$ veces a la derecha; los casilleros centrales reciben más bolitas porque hay más caminos. Un \\textbf{paseo aleatorio} funciona igual: en cada paso se avanza $+1$ o $-1$ al azar.",
             definicion="P(\\text{casillero }k)=\\dfrac{\\text{caminos con }k\\text{ pasos a la derecha}}{2^n}",
             ejemplos=[("$4$ filas, casillero $2$.", "$6$ caminos de $16$: $\\ro{\\dfrac38}$."),
                       ("Paseo de $2$ pasos: terminar en $0$.", "$ID$ o $DI$: $\\ro{\\dfrac12}$.")],
             ilustracion=F.fila([galton(4, "DIDD")]), n_ej=6, cols=1)
    K.bloque(s(7), "Problemas",
             "Para resolver un problema de probabilidad: define los eventos, decide si se pide «y» (multiplicar) u «o» (sumar, restando la intersección), revisa si hay independencia y, si piden «al menos uno», usa el complemento.",
             definicion="P(\\text{al menos uno})=1-P(\\text{ninguno})",
             ejemplos=[("Tres preguntas V o F al azar: al menos un acierto.", "$1-\\dfrac18=\\ro{\\dfrac78}$."),
                       ("Alarmas con $0{,}9$ y $0{,}8$: al menos una.", "$1-0{,}02=\\ro{0{,}98}$.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "Al lanzar un dado, si $A$ es «par» y $B$ es «mayor que $3$», entonces $A\\cap B$ es:", "$\\{4,6\\}$",
         [("$\\{2,4,5,6\\}$", "calcula la unión"), ("$\\{2\\}$", "toma los pares que no son mayores que $3$"), ("$\\{1,3\\}$", "toma los complementos")], hab="Representar")
    K.vf(s(1), "M", "Si $A$ y $B$ son mutuamente excluyentes, $P(A\\cap B)=0$.", True, "No pueden ocurrir a la vez.")
    K.sm(s(2), "M", "Si $P(A)=0{,}5$, $P(B)=0{,}4$ y $P(A\\cap B)=0{,}2$, entonces $P(A\\cup B)$ es:", "$0{,}7$",
         [("$0{,}9$", "no resta la intersección"), ("$0{,}2$", "da la intersección"), ("$1{,}1$", "suma todo")])
    K.sm(s(2), "A", "Se saca una carta de un naipe inglés. La probabilidad de que sea un corazón o una figura es:", "$\\dfrac{11}{26}$",
         [("$\\dfrac{25}{52}$", "no resta las figuras de corazón"), ("$\\dfrac{3}{52}$", "calcula la intersección"), ("$\\dfrac{1}{4}$", "considera solo los corazones")])
    K.sm(s(3), "B", "Se lanzan una moneda y un dado. La probabilidad de obtener cara y un $5$ es:", "$\\dfrac{1}{12}$",
         [("$\\dfrac23$", "suma las probabilidades"), ("$\\dfrac18$", "suma los casos posibles"), ("$\\dfrac{1}{6}$", "considera solo el dado")])
    K.vf(s(3), "M", "Extraer con reposición produce eventos independientes.", True, "La urna vuelve a quedar igual.")
    K.sm(s(4), "M", "Una caja tiene $4$ fichas rojas y $6$ azules. Se sacan dos sin reposición. La probabilidad de que ambas sean rojas es:", "$\\dfrac{2}{15}$",
         [("$\\dfrac{4}{25}$", "calcula con reposición"), ("$\\dfrac{2}{5}$", "considera una sola extracción"), ("$\\dfrac{7}{45}$", "descuenta mal la segunda")])
    K.vf(s(4), "B", "Al extraer sin reposición, la probabilidad de la segunda extracción no cambia.", False, "Cambia, porque hay una ficha menos.")
    K.sm(s(5), "A", "Con $3$ bolitas rojas y $2$ azules, se sacan dos sin reposición. La probabilidad de que sean de distinto color es:", "$\\dfrac35$",
         [("$\\dfrac{3}{10}$", "considera solo el orden roja-azul"), ("$\\dfrac{12}{25}$", "calcula con reposición"), ("$\\dfrac25$", "calcula el mismo color")])
    K.sm(s(6), "M", "En una tabla de Galton de $4$ filas, la probabilidad de caer en el casillero $2$ es:", "$\\dfrac38$",
         [("$\\dfrac15$", "supone casilleros igualmente probables"), ("$\\dfrac{1}{16}$", "cuenta un solo camino"), ("$\\dfrac12$", "piensa que es el centro con la mitad")], hab="Modelar")
    K.vf(s(6), "M", "En la tabla de Galton, todos los casilleros reciben la misma cantidad de bolitas a la larga.", False, "Los centrales reciben más, porque hay más caminos.")
    K.vf(s(6), "A", "En un paseo aleatorio de $3$ pasos desde $0$ es imposible terminar en $0$.", True, "Con un número impar de pasos la posición es impar.")
    K.sm(s(7), "M", "De una población, $\\dfrac13$ trabaja en la agricultura y el resto en la construcción. Se eligen dos personas independientes. La probabilidad de que ambas trabajen en la construcción es:", "$\\dfrac49$",
         [("$\\dfrac23$", "no multiplica"), ("$\\dfrac19$", "usa la agricultura"), ("$\\dfrac43$", "suma")], hab="Modelar")
    K.sm(s(7), "A", "Pedro responde al azar $3$ preguntas de verdadero o falso. La probabilidad de que acierte al menos una es:", "$\\dfrac78$",
         [("$\\dfrac18$", "calcula todas"), ("$\\dfrac32$", "suma $3$ veces $\\frac12$"), ("$\\dfrac12$", "considera una pregunta")], hab="Modelar")
    K.tp(s(2), "M", "Relaciona cada expresión con su nombre.",
         [("$P(A)+P(B)-P(A\\cap B)$", "regla aditiva"), ("$P(A)\\cdot P(B)$", "regla multiplicativa (independientes)"), ("$1-P(A)$", "probabilidad del complemento")], ["regla de tres"])
    K.tp(s(1), "B", "Relaciona cada evento con su descripción.", [("$A\\cup B$", "ocurre $A$ o $B$"), ("$A\\cap B$", "ocurren $A$ y $B$"), ("$A^c$", "no ocurre $A$")], ["$A$ menos $B$"])
    ficha = {"numero": 1, "titulo": "Reglas de la probabilidad y azar",
             "oa": {"numero": "14 y 15", "texto": "Desarrollar las reglas de las probabilidades, la regla aditiva, la regla multiplicativa y la combinación de ambas, de manera concreta, pictórica y simbólica, de manera manual y/o con software educativo, en el contexto de la resolución de problemas. Mostrar que comprenden el concepto de azar: experimentando con la tabla de Galton y con paseos aleatorios sencillos de manera manual y/o con software educativo; realizando análisis estadísticos, empezando por frecuencias relativas; utilizando probabilidades para describir el comportamiento azaroso; resolviendo problemas de la vida diaria y de otras asignaturas."},
             "objetivo": "Aplicar las reglas aditiva y multiplicativa, y su combinación en diagramas de árbol, para resolver problemas, y describir el azar con la tabla de Galton y los paseos aleatorios.",
             "indicadores": ["Operan eventos con unión, intersección y complemento.", "Aplican la regla aditiva.", "Aplican la regla multiplicativa en eventos independientes.",
                             "Calculan probabilidades de eventos dependientes.", "Combinan ambas reglas en diagramas de árbol.", "Calculan probabilidades en la tabla de Galton y en paseos aleatorios.",
                             "Resuelven problemas de la vida diaria."],
             "definicion": "$P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$ y, si $A$ y $B$ son independientes, $P(A\\cap B)=P(A)\\cdot P(B)$.",
             "ejemplo": "Moneda y dado: $P(\\text{cara y }6)=\\dfrac12\\cdot\\dfrac16=\\dfrac{1}{12}$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_prob():
    F = reg("1M-EST-PROB")
    G = gens_prob(F)
    return [
        S("01", "Operar con eventos", "representacion", "Escribe la unión, la intersección o el complemento.", G["operaciones"]),
        S("02", "Aplicar la regla aditiva", "practica", "Suma y resta la intersección.", G["aditiva"]),
        S("02", "Regla aditiva con datos", "numero_que_falta", "Despeja en $P(A\\cup B)=P(A)+P(B)-P(A\\cap B)$.", G["aditiva_datos"]),
        S("03", "Eventos independientes", "practica", "Multiplica las probabilidades.", G["independientes"]),
        S("04", "Extracciones sin reposición", "practica", "Actualiza la urna después de cada extracción.", G["dependientes"]),
        S("05", "Árboles de probabilidad", "representacion", "Multiplica en cada rama y suma las ramas favorables.", G["arboles"]),
        S("06", "Tabla de Galton", "problema_rutinario", "Cuenta los caminos al casillero.", G["galton"]),
        S("06", "Paseos aleatorios", "problema_rutinario", "Cuenta los pasos a la derecha necesarios.", G["paseo"]),
        S("07", "Problemas con reglas", "problema_rutinario", "Decide si sumar o multiplicar.", G["problemas"]),
    ]


# ====================================================================================== 1M-EST-DOS
VARS2 = [(("Hombres", "Mujeres"), ("Fútbol", "Básquetbol", "Vóleibol"), "deporte favorito"),
         (("7° básico", "8° básico"), ("Micro", "Auto", "A pie"), "medio de transporte"),
         (("Sí lee", "No lee"), ("Celular", "Tablet", "Computador"), "dispositivo que más usa"),
         (("Primer ciclo", "Segundo ciclo"), ("Fruta", "Galletas", "Yogur"), "colación preferida")]


def gens_dos(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def tabla2(r):
        filas, cols, tema = r.choice(VARS2)
        M = [[r.randint(3, 18) for _ in cols] for _ in filas]
        return filas, cols, tema, M

    def mostrar(filas, cols, M, ocultar=()):
        tf = [sum(f) for f in M]
        tc = [sum(M[i][j] for i in range(len(filas))) for j in range(len(cols))]
        T = sum(tf)
        rows = []
        for i, f in enumerate(filas):
            rows.append([f] + [("$x$" if (i, j) in ocultar else M[i][j]) for j in range(len(cols))] + [("$y$" if (i, "T") in ocultar else tf[i])])
        rows.append(["Total"] + [("$z$" if ("T", j) in ocultar else tc[j]) for j in range(len(cols))] + [T])
        return tabla([""] + list(cols) + ["Total"], rows, linea_total=True), tf, tc, T

    def leer(d, r):
        filas, cols, tema, M = tabla2(r)
        t, tf, tc, T = mostrar(filas, cols, M)
        i, j = r.randrange(len(filas)), r.randrange(len(cols))
        if d == "B":
            return (f"La tabla muestra el {tema} según grupo. ¿Cuántos del grupo «{filas[i]}» eligieron «{cols[j]}»? ¿Cuántos eligieron «{cols[j]}» en total?\\\\{t}",
                    f"${R(M[i][j])}$ y ${R(tc[j])}$")
        if d == "M":
            k = max(range(len(cols)), key=lambda c: M[i][c])
            return (f"La tabla muestra el {tema} según grupo. ¿Qué opción prefiere la mayoría del grupo «{filas[i]}»? ¿Cuántas personas fueron encuestadas?\\\\{t}",
                    f"{R(cols[k])} (${M[i][k]}$); total ${R(T)}$")
        t, tf, tc, T = mostrar(filas, cols, M, ocultar={(i, j), (1 - i, "T")})
        return (f"Completa la tabla del {tema} según grupo: calcula $x$ e $y$.\\\\{t}",
                f"$x={tc[j]}-{M[1 - i][j]}={R(M[i][j])}$; $y={R(tf[1 - i])}$")

    def construir(d, r):
        filas, cols, tema, _ = tabla2(r)
        n = {"B": 12, "M": 16, "A": 20}[d]
        datos = [(r.choice(filas), r.choice(cols)) for _ in range(n)]
        M = [[sum(1 for a, b in datos if a == f and b == c) for c in cols] for f in filas]
        lista = "; ".join(f"({a}, {b})" for a, b in datos)
        t, *_ = mostrar(filas, cols, M)
        return f"Se registró el grupo y el {tema} de ${n}$ personas: {lista}. Organiza los datos en una tabla de doble entrada.", t

    def porcentajes(d, r):
        filas, cols, tema, M = tabla2(r)
        t, tf, tc, T = mostrar(filas, cols, M)
        i, j = r.randrange(len(filas)), r.randrange(len(cols))
        if d == "B":
            return (f"Según la tabla del {tema}, ¿qué porcentaje del total son del grupo «{filas[i]}» y eligieron «{cols[j]}»? Aproxima a la décima.\\\\{t}",
                    f"$\\dfrac{{{M[i][j]}}}{{{T}}}\\cdot100\\approx{R(PC(Q(100 * M[i][j], T), 1))}$")
        if d == "M":
            return (f"Según la tabla del {tema}, ¿qué porcentaje del grupo «{filas[i]}» eligió «{cols[j]}»? Aproxima a la décima.\\\\{t}",
                    f"$\\dfrac{{{M[i][j]}}}{{{tf[i]}}}\\cdot100\\approx{R(PC(Q(100 * M[i][j], tf[i]), 1))}$")
        return (f"Según la tabla del {tema}, ¿en qué grupo es mayor la preferencia por «{cols[j]}», en porcentaje? Compara.\\\\{t}",
                f"«{filas[0]}»: ${PC(Q(100 * M[0][j], tf[0]), 1)}$; «{filas[1]}»: ${PC(Q(100 * M[1][j], tf[1]), 1)}$: mayor en " +
                R(filas[0] if Q(M[0][j], tf[0]) > Q(M[1][j], tf[1]) else filas[1]) + ".")

    def nube_leer(d, r):
        n = 10
        xs = r.sample(range(1, 11), n)
        m = r.choice([1, -1, 0])
        pts = [(x, max(1, min(10, round(5 + m * (x - 5.5) * 0.8 + r.randint(-2, 2))))) for x in xs]
        tit = r.choice([("Horas de estudio", "Nota (×10)"), ("Horas de sueño", "Rendimiento"), ("Edad (años)", "Estatura (dm)")])
        g = nube(pts, (0, 11), (0, 11), (1, 1), tit)
        if d == "B":
            a = r.randint(3, 7)
            k = sum(1 for x, y in pts if y > a)
            return (f"En la nube de puntos, ¿cuántos puntos tienen $y$ mayor que ${a}$?\\\\{fig(g)}", f"${R(k)}$ puntos")
        if d == "M":
            a, b = r.randint(3, 6), r.randint(4, 7)
            k = sum(1 for x, y in pts if x <= a and y >= b)
            return (f"En la nube de puntos, ¿cuántos puntos tienen $x\\le{a}$ e $y\\ge{b}$?\\\\{fig(g)}", f"${R(k)}$ puntos")
        tipo = {1: "positiva: al aumentar $x$, aumenta $y$", -1: "negativa: al aumentar $x$, disminuye $y$", 0: "no se observa relación clara"}[m]
        return (f"Describe la relación entre las variables que muestra la nube de puntos.\\\\{fig(g)}", R(tipo[0].upper() + tipo[1:]) + ".")

    def nube_construir(d, r):
        n = {"B": 5, "M": 7, "A": 8}[d]
        xs = r.sample(range(1, 11), n)
        pts = [(x, r.randint(1, 10)) for x in xs]
        t = tabla(["$x$"] + [str(x) for x, _ in pts], [["$y$"] + [str(y) for _, y in pts]])
        g = nube(pts, (0, 11), (0, 11), (1, 1), ("$x$", "$y$"))
        return f"Construye la nube de puntos con los datos de la tabla.\\\\{t}", fig(g)

    def tendencia(d, r):
        m = Q(r.choice([2, 3, 4, 5, -2, -3]), 1) if d != "A" else Q(r.choice([1, 3, 5, -1, -3]), 2)
        b = r.randint(10, 40)
        x = r.randint(5, 15)
        pos = [("las horas de estudio", "el puntaje"), ("la temperatura (°C)", "la venta de helados (unidades)"), ("las horas de entrenamiento semanal", "la distancia recorrida (km)")]
        neg = [("los años de uso de un auto", "su precio (cientos de miles)"), ("las horas frente a pantallas", "las horas de sueño"), ("la altitud (cientos de m)", "la temperatura (°C)")]
        ctx = r.choice(pos if m > 0 else neg)
        if m < 0:
            b += 40
        y = m * x + b
        if d == "B":
            return (f"La recta de tendencia de una nube de puntos es $y={FR(m)}x+{b}$, donde $x$ es {ctx[0]} e $y$ es {ctx[1]}. Estima $y$ para $x={x}$.",
                    f"$y={FR(m)}\\cdot{x}+{b}={R(N(y))}$")
        if d == "M":
            return (f"La recta de tendencia de una nube de puntos es $y={FR(m)}x+{b}$, donde $x$ es {ctx[0]} e $y$ es {ctx[1]}. ¿La relación es positiva o negativa? Interpreta la pendiente en el contexto.",
                    f"{R('Positiva' if m > 0 else 'Negativa')}: por cada unidad que aumenta $x$, $y$ {'aumenta' if m > 0 else 'disminuye'} en ${N(abs(m))}$ en promedio.")
        yy = m * x + b
        return (f"Con la recta de tendencia $y={FR(m)}x+{b}$ se predice $y$ para $x={x}$ y $x={x * 10}$. ¿Cuál predicción es más confiable si los datos observados tenían $x$ entre $0$ y $20$?",
                f"$y({x})={N(yy)}$ es más confiable: ${R(f'x={x * 10}')}$ está lejos de los datos (extrapolación).")

    def dos_colores(d, r):
        A = [(r.randint(1, 5), r.randint(5, 10)) for _ in range(6)]
        B = [(r.randint(5, 10), r.randint(1, 6)) for _ in range(6)]
        g = nube(A, (0, 11), (0, 11), (1, 1), ("Horas de deporte", "Horas de pantalla"), pts2=B, recta=((0, 1), (11, 10)), ley=("Curso A", "Curso B"))
        arriba = lambda p: p[1] > 1 + 9 * p[0] / 11  # noqa: E731
        ka, kb = sum(map(arriba, A)), sum(map(arriba, B))
        if d == "B":
            return (f"La nube muestra dos cursos en dos colores. ¿Qué curso tiende a tener más horas de deporte?\\\\{fig(g)}", f"El {R('curso B')}: sus puntos están más a la derecha.")
        if d == "M":
            return (f"La recta separa la nube de los dos cursos. ¿Cuántos puntos de cada curso quedan sobre la recta?\\\\{fig(g)}", f"Curso A: ${R(ka)}$; curso B: ${R(kb)}$")
        return (f"La recta separa la nube de los dos cursos. ¿Qué porcentaje de los puntos del curso A queda bien clasificado (sobre la recta)? ¿Qué tan buena es la separación?\\\\{fig(g)}",
                f"${R(PC(Q(100 * ka, 6), 1))}$ del curso A y ${PC(Q(100 * (6 - kb), 6), 1)}$ del B quedan del lado de su curso.")

    return dict(leer=leer, construir=construir, porcentajes=porcentajes, nube_leer=nube_leer, nube_construir=nube_construir, tendencia=tendencia, dos_colores=dos_colores)


def dos():
    COD = "1M-EST-DOS"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Tablas de doble entrada y nubes de puntos", "Dos variables (OA 12 y 13)",
                 "Tablas de doble entrada, porcentajes por fila y columna, nubes de puntos, tendencia y comparación de dos poblaciones", "OA 12 y OA 13")
    G = gens_dos(F)
    v = set()
    sec(K, "Tabla de doble entrada", s(1), "representacion", "Lee la celda que cruza la fila y la columna pedidas, o usa los totales para completar.",
        serie(G["leer"], "BBBBBMMMMMAAA", 81, v) + serie(G["construir"], "BMA", 82, v), hab="Representar")
    sec(K, "Porcentajes en tablas de doble entrada", s(2), "practica", "Decide si el porcentaje es respecto del total, de la fila o de la columna.",
        serie(G["porcentajes"], "BBBBMMMMMAAA", 83, v))
    sec(K, "Nube de puntos", s(3), "representacion", "Cada par $(x,y)$ es un punto del plano.",
        serie(G["nube_leer"], "BBBBMMMM", 84, v) + serie(G["nube_construir"], "BBMMA", 85, v), hab="Representar")
    L = serie(G["tendencia"], "BBBBMMMMMAAA", 86, v) + serie(G["nube_leer"], "AAA", 87, v)
    L += [("A", "En una nube se observa que a más helados vendidos hay más personas con insolación. ¿Comer helado causa insolación?",
           R("No") + ": ambas aumentan con el calor. Una relación entre variables no implica que una cause la otra.")]
    sec(K, "Tendencia y relación entre variables", s(4), "problema_rutinario", "Observa si al aumentar $x$ la variable $y$ tiende a aumentar, disminuir o no cambia.", L, hab="Argumentar")
    sec(K, "Comparar poblaciones en una nube de dos colores", s(5), "representacion", "Compara dónde se concentran los puntos de cada color y usa la recta para separarlos.",
        serie(G["dos_colores"], "BBBBMMMMMAAA", 88, v), hab="Representar")
    L = [("B", "Una encuesta a $200$ personas cruza «fuma» con «hace deporte». ¿Qué tipo de tabla conviene usar?", "Una " + R("tabla de doble entrada") + "."),
         ("M", "En una tabla de doble entrada de $2\\times3$, ¿cuántas celdas interiores hay y cuánto suman todas?", R("$6$ celdas") + "; suman el " + R("total general") + "."),
         ("M", "Si en un curso el $60\\%$ son mujeres y el $40\\%$ de las mujeres usa lentes, ¿qué porcentaje del curso son mujeres con lentes?", "$0{,}6\\cdot0{,}4=" + R("24\\%") + "$"),
         ("A", "Un estudio muestra que en un grupo el $70\\%$ de quienes duermen más de $8$ horas aprueba, y solo el $45\\%$ de quienes duermen menos. ¿Se puede afirmar que dormir más hace aprobar?",
          R("No necesariamente") + ": muestra una asociación; puede haber otras variables (horas de estudio, hábitos)."),
         ("A", "Inventa una tabla de doble entrada con $50$ personas en que el $30\\%$ sean mujeres que prefieren el té.", "Por ejemplo, " + R("$15$ mujeres con té") + " y el resto distribuido de modo que el total sea $50$."),
         ("B", "¿Qué gráfico representa dos variables cuantitativas de cada persona, como estatura y masa?", "Una " + R("nube de puntos") + ".")]
    L += serie(G["porcentajes"], "MMA", 89, v)
    sec(K, "Problemas con dos variables", s(6), "problema_rutinario", "Organiza la información en una tabla o en una nube y responde con los datos.", L, hab="Modelar")

    t_ej = tabla(["", "Fútbol", "Básquetbol", "Total"], [["Hombres", 12, 5, 17], ["Mujeres", 6, 9, 15], ["Total", 18, 14, 32]], linea_total=True)
    K.bloque(s(1), "Tabla de doble entrada",
             "Una \\textbf{tabla de doble entrada} registra dos características de una misma población: una en las filas y otra en las columnas. Cada celda interior es una \\textbf{frecuencia conjunta}; los totales de filas y columnas son las \\textbf{frecuencias marginales}.",
             definicion="\\sum\\text{celdas}=\\sum\\text{totales de fila}=\\sum\\text{totales de columna}=n",
             ejemplos=[(f"Deporte según sexo:{t_ej}", "Mujeres que prefieren básquetbol: \\ro{$9$}; total fútbol: \\ro{$18$}."),
                       ("Si el total de una fila es $17$ y una celda es $12$.", "La otra celda es \\ro{$5$}.")], n_ej=6, cols=1)
    K.bloque(s(2), "Porcentajes en tablas de doble entrada",
             "Un porcentaje puede calcularse respecto del \\textbf{total general}, del \\textbf{total de la fila} o del \\textbf{total de la columna}. Para comparar grupos de distinto tamaño se usan los porcentajes por fila (o por columna), no las cantidades.",
             definicion="\\%\\text{ de la fila}=\\dfrac{\\text{celda}}{\\text{total de la fila}}\\cdot100",
             ejemplos=[("Mujeres que prefieren básquetbol, respecto de las mujeres.", "$\\dfrac{9}{15}=\\ro{60\\%}$."),
                       ("Respecto del total.", "$\\dfrac{9}{32}\\approx\\ro{28{,}1\\%}$.")],
             importante=["Antes de calcular, pregúntate: ¿el porcentaje de quiénes?"], n_ej=6, cols=1)
    K.bloque(s(3), "Nube de puntos",
             "Cuando se miden dos variables cuantitativas en cada persona u objeto, cada par $(x,y)$ se representa como un punto. El conjunto de puntos es la \\textbf{nube de puntos} o diagrama de dispersión.",
             definicion="(x_i,y_i)\\ \\to\\ \\text{un punto por cada dato}",
             ejemplos=[("Horas de estudio $3$ y nota $6$.", "Punto $\\ro{(3,6)}$."),
                       ("¿Cuántos puntos tienen $y>5$?", "Se cuentan los que están \\ro{sobre la recta $y=5$}.")],
             ilustracion=F.fila([nube([(1, 2), (2, 3), (3, 3), (4, 5), (5, 4), (6, 6), (7, 7), (8, 7)], (0, 9), (0, 9), (1, 1), ("Horas de estudio", "Puntaje"))]), n_ej=6, cols=1)
    K.bloque(s(4), "Tendencia y relación entre variables",
             "Si al aumentar $x$ la variable $y$ tiende a aumentar, la relación es \\textbf{positiva}; si tiende a disminuir, \\textbf{negativa}; si no hay patrón, no hay relación. Una recta de tendencia trazada a mano permite estimar valores dentro del rango de los datos.",
             definicion="\\text{relación positiva, negativa o nula}",
             ejemplos=[("Temperatura y venta de helados.", "Relación \\ro{positiva}."),
                       ("Tendencia $y=3x+20$, $x=10$.", "$y=\\ro{50}$.")],
             importante=["Una relación entre dos variables no prueba que una cause la otra."], n_ej=6, cols=1)
    K.bloque(s(5), "Comparar poblaciones en una nube de dos colores",
             "Si en una misma nube se dibujan dos poblaciones con colores distintos, se puede ver si ocupan zonas diferentes. Una recta trazada a mano que deje cada color a un lado ayuda a separarlas y a clasificar un dato nuevo.",
             definicion="\\text{sobre la recta: grupo 1}\\qquad\\text{bajo la recta: grupo 2}",
             ejemplos=[("Curso A arriba a la izquierda, curso B abajo a la derecha.", "El curso B hace \\ro{más deporte}."),
                       ("Un punto nuevo queda bajo la recta.", "Se clasifica en el \\ro{curso B}.")],
             ilustracion=F.fila([nube([(2, 8), (3, 7), (1, 9), (4, 8)], (0, 11), (0, 11), (2, 2), ("Deporte", "Pantalla"), pts2=[(7, 3), (8, 2), (9, 4), (6, 2)], recta=((0, 1), (11, 10)), ley=("A", "B"))]),
             n_ej=6, cols=1)
    K.bloque(s(6), "Problemas con dos variables",
             "Para resolver problemas con dos variables: organiza los datos en una tabla de doble entrada (variables cualitativas) o en una nube de puntos (cuantitativas), calcula los porcentajes del grupo adecuado y concluye con cuidado: asociación no es causa.",
             definicion="\\text{cualitativas: tabla}\\qquad\\text{cuantitativas: nube}",
             ejemplos=[("$60\\%$ mujeres y $40\\%$ de ellas con lentes.", "$\\ro{24\\%}$ del curso."),
                       ("Estatura y masa.", "\\ro{Nube de puntos}.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "En una tabla de doble entrada, el total de una fila es $17$ y una de sus dos celdas es $12$. La otra celda es:", "$5$",
         [("$29$", "suma en vez de restar"), ("$12$", "repite el dato"), ("$17$", "da el total")], hab="Representar")
    K.vf(s(1), "B", "La suma de los totales de fila es igual a la suma de los totales de columna.", True, "Ambas son el total general.")
    K.sm(s(2), "M", "De $15$ mujeres, $9$ prefieren básquetbol; el curso tiene $32$ personas. El porcentaje de mujeres que prefiere básquetbol, respecto de las mujeres, es:", "$60\\%$",
         [("$28{,}1\\%$", "usa el total general"), ("$9\\%$", "no divide"), ("$46{,}9\\%$", "usa el total de mujeres sobre el total")])
    K.sm(s(2), "A", "En un curso el $60\\%$ son mujeres y el $40\\%$ de ellas usa lentes. ¿Qué porcentaje del curso son mujeres con lentes?", "$24\\%$",
         [("$40\\%$", "toma el porcentaje de la fila"), ("$100\\%$", "suma los porcentajes"), ("$20\\%$", "resta los porcentajes")])
    K.vf(s(2), "M", "Para comparar dos grupos de distinto tamaño conviene usar porcentajes y no cantidades.", True, "Las cantidades dependen del tamaño de cada grupo.")
    K.sm(s(3), "B", "Para representar la estatura y la masa de $30$ estudiantes conviene usar:", "una nube de puntos",
         [("un gráfico circular", "lo usa para partes de un todo"), ("una tabla de doble entrada", "las variables son cuantitativas"), ("un gráfico de líneas", "no hay tiempo")], hab="Representar")
    K.sm(s(4), "M", "En una nube de puntos, al aumentar $x$ los puntos tienden a bajar. La relación es:", "negativa",
         [("positiva", "lee al revés"), ("nula", "no mira la tendencia"), ("causal", "confunde relación con causa")], hab="Argumentar")
    K.sm(s(4), "M", "La recta de tendencia es $y=3x+20$. Para $x=10$ se estima:", "$y=50$", [("$y=33$", "suma $3+10+20$"), ("$y=230$", "multiplica $(3x+20)$ por $10$ mal"), ("$y=23$", "omite el $x$")])
    K.vf(s(4), "A", "Si dos variables tienen una relación positiva, una es la causa de la otra.", False, "La relación no implica causalidad; puede haber una tercera variable.")
    K.vf(s(4), "A", "Una recta de tendencia permite estimar bien valores muy lejanos a los datos observados.", False, "Fuera del rango de los datos la estimación (extrapolación) es poco confiable.")
    K.sm(s(5), "M", "En una nube de dos colores, la recta separadora sirve para:", "clasificar un dato nuevo en uno de los dos grupos",
         [("calcular la media de cada grupo", "confunde con medidas"), ("unir todos los puntos", "confunde con gráfico de líneas"), ("contar el total de datos", "no usa la recta")], hab="Argumentar")
    K.vf(s(5), "B", "En una nube de dos colores, cada color representa una población distinta.", True, "Así se comparan las dos poblaciones.")
    K.sm(s(6), "A", "En un grupo, el $70\\%$ de quienes duermen más de $8$ horas aprueba y solo el $45\\%$ de quienes duermen menos. Se puede concluir que:", "hay una asociación entre dormir más y aprobar",
         [("dormir más causa aprobar", "confunde asociación con causa"), ("no hay relación", "ignora la diferencia"), ("el $115\\%$ aprueba", "suma porcentajes de grupos distintos")], hab="Argumentar")
    K.tp(s(1), "M", "Relaciona cada término con su significado en una tabla de doble entrada.",
         [("frecuencia conjunta", "celda interior"), ("frecuencia marginal", "total de una fila o columna"), ("total general", "suma de todas las celdas")], ["promedio de la fila"])
    K.tp(s(4), "B", "Relaciona cada situación con el tipo de relación.",
         [("temperatura y venta de helados", "positiva"), ("años de un auto y su precio", "negativa"), ("número de calzado y nota en Matemática", "sin relación")], ["causal"])
    ficha = {"numero": 2, "titulo": "Tablas de doble entrada y nubes de puntos",
             "oa": {"numero": "12 y 13", "texto": "Registrar distribuciones de dos características distintas, de una misma población, en una tabla de doble entrada y en una nube de puntos. Comparar poblaciones mediante la confección de gráficos «xy» para dos atributos de muestras, de manera concreta y pictórica: utilizando nubes de puntos en dos colores; separando la nube por medio de una recta trazada de manera intuitiva."},
             "objetivo": "Registrar dos características de una población en tablas de doble entrada y nubes de puntos, describir su relación y comparar poblaciones.",
             "indicadores": ["Construyen y leen tablas de doble entrada.", "Calculan porcentajes por fila, por columna y del total.", "Construyen y leen nubes de puntos.",
                             "Describen la tendencia y estiman con una recta.", "Comparan dos poblaciones en una nube de dos colores.", "Distinguen asociación de causalidad."],
             "definicion": "Una tabla de doble entrada cruza dos variables cualitativas; una nube de puntos representa dos variables cuantitativas.",
             "ejemplo": "Si de $15$ mujeres $9$ prefieren básquetbol, el $60\\%$ de las mujeres lo prefiere.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_dos():
    F = reg("1M-EST-DOS")
    G = gens_dos(F)
    return [
        S("01", "Leer y completar tablas de doble entrada", "representacion", "Usa las celdas y los totales.", G["leer"]),
        S("01", "Construir tablas de doble entrada", "representacion", "Cuenta los datos de cada combinación.", G["construir"]),
        S("02", "Porcentajes de fila, columna y total", "practica", "Divide por el total que corresponde.", G["porcentajes"]),
        S("03", "Leer nubes de puntos", "representacion", "Cuenta los puntos que cumplen la condición.", G["nube_leer"]),
        S("03", "Construir nubes de puntos", "representacion", "Ubica cada par $(x,y)$.", G["nube_construir"]),
        S("04", "Rectas de tendencia", "problema_rutinario", "Reemplaza $x$ en la recta de tendencia.", G["tendencia"]),
        S("05", "Nubes de dos colores", "representacion", "Compara la ubicación de cada grupo.", G["dos_colores"]),
    ]


# ====================================================================================== 1M-EST-AGRU
CTX_AGR = [("la estatura (cm) de", 140, 5, "estudiantes"), ("la masa (kg) de", 40, 5, "estudiantes"), ("el puntaje de", 20, 10, "postulantes"),
           ("la edad de", 10, 10, "socios de un club"), ("el tiempo (min) de traslado de", 0, 10, "trabajadores"), ("la nota (×10) de", 10, 10, "estudiantes")]


def campana(r, k, n):
    """Frecuencias de forma realista (una moda, a veces sesgada) que suman n, todas positivas."""
    c = r.uniform(0.8, k - 1.8)
    w = [math.exp(-((i - c) / r.uniform(1.0, 1.8)) ** 2) + r.uniform(0.05, 0.25) for i in range(k)]
    fs = [max(1, round(n * x / sum(w))) for x in w]
    fs[fs.index(max(fs))] += n - sum(fs)
    return fs


def gens_agru(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def tabla_int(r, k=None, n_rng=(30, 60), extra=("mc",)):
        var, l0, a, quien = r.choice(CTX_AGR)
        k = k or r.choice([4, 5, 6])
        lims = [l0 + a * i for i in range(k + 1)]
        n = r.randint(*n_rng)
        fs = campana(r, k, n)
        return var, quien, lims, fs, a

    def mostrar(lims, fs, cols=("f",)):
        cab = ["Intervalo"] + [{"f": "$f_i$", "mc": "$x_i$", "F": "$F_i$"}[c] for c in cols]
        F_ = [sum(fs[:i + 1]) for i in range(len(fs))]
        filas = []
        for i, f in enumerate(fs):
            fila = [f"$[{N(lims[i])},{N(lims[i + 1])})$"]
            for c in cols:
                fila.append({"f": f, "mc": N(Q(lims[i] + lims[i + 1], 2)), "F": F_[i]}[c])
            filas.append(fila)
        return tabla(cab, filas)

    def intervalos(d, r):
        var, quien, lims, fs, a = tabla_int(r)
        i = r.randrange(len(fs))
        if d == "B":
            return (f"En el intervalo $[{N(lims[i])},{N(lims[i + 1])})$, ¿cuál es la amplitud y la marca de clase?",
                    f"Amplitud ${N(lims[i + 1])}-{N(lims[i])}={R(N(a))}$; marca de clase ${R(N(Q(lims[i] + lims[i + 1], 2)))}$")
        if d == "M":
            mn, mx = lims[0] + r.randint(0, a - 1), lims[-1] - r.randint(1, a)
            k = len(fs)
            return (f"Los datos van de ${N(mn)}$ a ${N(mx)}$ y se quieren agrupar en ${k}$ intervalos de igual amplitud, empezando en ${N(lims[0])}$. ¿Qué amplitud conviene usar? Escribe los intervalos.",
                    f"Amplitud ${R(N(a))}$: " + ", ".join(f"$[{N(lims[j])},{N(lims[j + 1])})$" for j in range(k)))
        x = r.choice([lims[i], lims[i + 1]]) if i < len(fs) - 1 else lims[i]
        j = lims.index(x)
        return (f"Con intervalos {', '.join(f'$[{N(lims[t])},{N(lims[t + 1])})$' for t in range(len(fs)))}, ¿en qué intervalo se anota el dato ${N(x)}$? Explica.",
                f"En $[{N(lims[j])},{N(lims[j + 1])})$: el corchete incluye el límite inferior y el paréntesis excluye el superior.")

    def construir(d, r):
        var, l0, a, quien = r.choice(CTX_AGR)
        k = {"B": 4, "M": 5, "A": 5}[d]
        n = {"B": 16, "M": 20, "A": 25}[d]
        lims = [l0 + a * i for i in range(k + 1)]
        datos = [r.randint(lims[0], lims[-1] - 1) for _ in range(n)]
        fs = [sum(lims[i] <= x < lims[i + 1] for x in datos) for i in range(k)]
        if 0 in fs:
            return None
        cols = ("f",) if d == "B" else ("mc", "f") if d == "M" else ("mc", "f", "F")
        return (f"Se registró {var} ${n}$ {quien}: {datos_txt(datos)}. Agrúpalos en una tabla con los intervalos " +
                ", ".join(f"$[{N(lims[i])},{N(lims[i + 1])})$" for i in range(k)) + ".", mostrar(lims, fs, cols))

    def media_agr(d, r):
        var, quien, lims, fs, a = tabla_int(r, k={"B": 4, "M": 5, "A": 6}[d])
        mc = [Q(lims[i] + lims[i + 1], 2) for i in range(len(fs))]
        n = sum(fs)
        s_ = sum(m * f for m, f in zip(mc, fs))
        t = mostrar(lims, fs, ("mc", "f") if d == "B" else ("f",))
        return (f"La tabla muestra {var} ${n}$ {quien}. Calcula la media" + (" usando las marcas de clase." if d == "B" else ".") + f"\\\\{t}",
                f"$\\bar x=\\dfrac{{\\sum x_i f_i}}{{n}}=\\dfrac{{{N(s_)}}}{{{n}}}" + ("=" if (s_ / n * 100).denominator == 1 else "\\approx") + f"{R(N(s_ / n, 2))}$")

    def moda_mediana(d, r):
        var, quien, lims, fs, a = tabla_int(r, k=5)
        n = sum(fs)
        F_ = [sum(fs[:i + 1]) for i in range(len(fs))]
        t = mostrar(lims, fs, ("f", "F"))
        if d in "BM" and d == "B":
            i = fs.index(max(fs))
            if fs.count(max(fs)) > 1:
                return None
            fa = fs[i - 1] if i > 0 else 0
            fb = fs[i + 1] if i < len(fs) - 1 else 0
            mo = lims[i] + Q(fs[i] - fa, (fs[i] - fa) + (fs[i] - fb)) * a
            return (f"La tabla muestra {var} ${n}$ {quien}. Identifica el intervalo modal y calcula la moda.\\\\{t}",
                    f"Intervalo modal $[{N(lims[i])},{N(lims[i + 1])})$: $Mo={N(lims[i])}+\\dfrac{{{fs[i] - fa}}}{{{fs[i] - fa}+{fs[i] - fb}}}\\cdot{a}\\approx{R(N(mo, 2))}$")
        h = Q(n, 2)
        i = next(j for j in range(len(fs)) if F_[j] >= h)
        Fa = F_[i - 1] if i else 0
        me = lims[i] + (h - Fa) / fs[i] * a
        if d == "M":
            return (f"La tabla muestra {var} ${n}$ {quien}. Calcula la mediana.\\\\{t}",
                    f"$\\dfrac{{n}}{{2}}={N(h)}$: intervalo $[{N(lims[i])},{N(lims[i + 1])})$; $Me={N(lims[i])}+\\dfrac{{{N(h)}-{Fa}}}{{{fs[i]}}}\\cdot{a}\\approx{R(N(me, 2))}$")
        i2 = fs.index(max(fs))
        return (f"La tabla muestra {var} ${n}$ {quien}. Calcula la mediana e indica en qué intervalo está la moda.\\\\{t}",
                f"$Me\\approx{R(N(me, 2))}$; intervalo modal ${R(f'[{N(lims[i2])},{N(lims[i2 + 1])})')}$")

    def posicion_agr(d, r):
        var, quien, lims, fs, a = tabla_int(r, k=5, n_rng=(40, 80))
        n = sum(fs)
        F_ = [sum(fs[:i + 1]) for i in range(len(fs))]
        t = mostrar(lims, fs, ("f", "F"))
        k, K_, sim = {"B": (r.choice([1, 3]), 4, "Q"), "M": (r.choice([2, 3, 7, 8]), 10, "D"), "A": (r.choice([15, 35, 65, 85, 90]), 100, "P")}[d]
        h = Q(k * n, K_)
        i = next(j for j in range(len(fs)) if F_[j] >= h)
        Fa = F_[i - 1] if i else 0
        v = lims[i] + (h - Fa) / fs[i] * a
        nom = {"Q": "cuartil", "D": "decil", "P": "percentil"}[sim]
        return (f"La tabla muestra {var} ${n}$ {quien}. Calcula el {nom} ${sim}_{{{k}}}$.\\\\{t}",
                f"Posición ${k}\\cdot\\dfrac{{{n}}}{{{K_}}}={N(h, 2)}$: intervalo $[{N(lims[i])},{N(lims[i + 1])})$; ${sim}_{{{k}}}={N(lims[i])}+\\dfrac{{{N(h, 2)}-{Fa}}}{{{fs[i]}}}\\cdot{a}\\approx{R(N(v, 2))}$")

    def graficos(d, r):
        var, quien, lims, fs, a = tabla_int(r, k=5)
        n = sum(fs)
        if d == "B":
            g = histograma(lims, fs, titulo_x=var.replace(" de", "").capitalize(), titulo_y="Frecuencia")
            i = r.randrange(5)
            return (f"El histograma muestra {var} ${n}$ {quien}. ¿Cuántos datos hay desde ${N(lims[i])}$ en adelante?\\\\{fig(g)}",
                    f"${'+'.join(str(f) for f in fs[i:])}={R(sum(fs[i:]))}$")
        if d == "M":
            g = histograma(lims, fs, titulo_x=var.replace(" de", "").capitalize(), titulo_y="Frecuencia acumulada", ojiva=True)
            i = r.randrange(1, 5)
            return (f"La ojiva (polígono de frecuencias acumuladas) muestra {var} ${n}$ {quien}. ¿Cuántos datos son menores que ${N(lims[i])}$?\\\\{fig(g)}",
                    f"${R(sum(fs[:i]))}$")
        sim = [r.randint(2, 4), r.randint(6, 9), r.randint(10, 14), r.randint(6, 9), r.randint(2, 4)]
        sesgo = sorted([r.randint(1, 15) for _ in range(5)], reverse=r.random() < 0.5)
        fs2 = r.choice([sim, sesgo])
        g = histograma(lims, fs2, titulo_x=var.replace(" de", "").capitalize())
        tipo = "aproximadamente simétrica: media, mediana y moda parecidas" if fs2 is sim else (
            "asimétrica a la derecha (cola a la derecha): la media es mayor que la mediana" if fs2[0] > fs2[-1] else "asimétrica a la izquierda (cola a la izquierda): la media es menor que la mediana")
        return (f"Describe la forma de la distribución del histograma y qué relación esperas entre la media y la mediana.\\\\{fig(g)}", R(tipo.split(':')[0]) + ":" + tipo.split(':')[1] + ".")

    return dict(intervalos=intervalos, construir=construir, media=media_agr, moda_mediana=moda_mediana, posicion=posicion_agr, graficos=graficos)


def agru():
    COD = "1M-EST-AGRU"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Datos agrupados en intervalos", "Datos agrupados (ampliación)",
                 "Intervalos y marca de clase; tablas de datos agrupados; media, moda, mediana, cuartiles y percentiles; histograma y ojiva", "Ampliación")
    G = gens_agru(F)
    v = set()
    sec(K, "Intervalos, amplitud y marca de clase", s(1), "practica", "La amplitud es la diferencia entre los límites y la marca de clase, su punto medio.",
        serie(G["intervalos"], "BBBBBMMMMMAAA", 91, v))
    sec(K, "Tabla de frecuencias con datos agrupados", s(2), "representacion", "Cuenta cuántos datos caen en cada intervalo: incluye el límite inferior y excluye el superior.",
        serie(G["construir"], "BBBBMMMMMAAA", 92, v), hab="Representar")
    sec(K, "Media de datos agrupados", s(3), "practica", "Multiplica cada marca de clase por su frecuencia, suma y divide por $n$.", serie(G["media"], "BBBBBMMMMMAAA", 93, v))
    sec(K, "Moda y mediana de datos agrupados", s(4), "practica", "Ubica el intervalo modal o mediano y aplica la fórmula.", serie(G["moda_mediana"], "BBBBBMMMMMAAA", 94, v))
    sec(K, "Cuartiles y percentiles de datos agrupados", s(5), "practica", "Calcula la posición $k\\cdot\\frac{n}{K}$, ubica el intervalo con $F_i$ y aplica la fórmula.", serie(G["posicion"], "BBBBBMMMMMAAA", 95, v))
    sec(K, "Histograma, ojiva y simetría", s(6), "representacion", "Lee las frecuencias en el gráfico o describe su forma.", serie(G["graficos"], "BBBBMMMMMAAAA", 96, v), hab="Representar")

    t = tabla(["Intervalo", "$x_i$", "$f_i$", "$F_i$"], [["$[4,8)$", 6, 5, 5], ["$[8,12)$", 10, 8, 13], ["$[12,16)$", 14, 14, 27], ["$[16,20)$", 18, 9, 36], ["$[20,24)$", 22, 4, 40]])
    K.bloque(s(1), "Intervalos, amplitud y marca de clase",
             "Cuando hay muchos datos distintos (estaturas, tiempos, puntajes), se agrupan en \\textbf{intervalos} de igual \\textbf{amplitud} $A$. Cada intervalo $[L_i, L_s)$ incluye su límite inferior y excluye el superior. La \\textbf{marca de clase} $x_i$ es su punto medio y representa a todos los datos del intervalo.",
             definicion="A=L_s-L_i\\qquad x_i=\\dfrac{L_i+L_s}{2}",
             ejemplos=[("Intervalo $[150,155)$.", "$A=\\ro{5}$, $x_i=\\ro{152{,}5}$."),
                       ("¿Dónde va el dato $155$?", "En \\ro{$[155,160)$}.")], n_ej=6, cols=1)
    K.bloque(s(2), "Tabla de frecuencias con datos agrupados",
             "La tabla de datos agrupados tiene una fila por intervalo, con su marca de clase $x_i$, su frecuencia absoluta $f_i$ y la acumulada $F_i$.",
             definicion="\\text{Intervalo}\\ \\mid\\ x_i\\ \\mid\\ f_i\\ \\mid\\ F_i",
             ejemplos=[(f"Edades de $40$ personas:{t}", "La última $F_i$ es $\\ro{40}$, el total."),
                       ("¿Cuántos tienen menos de $16$ años?", "$F_3=\\ro{27}$.")], n_ej=6, cols=1)
    K.bloque(s(3), "Media de datos agrupados",
             "Para calcular la media con datos agrupados se supone que todos los datos de un intervalo valen su marca de clase.",
             definicion="\\bar x=\\dfrac{\\sum x_i\\cdot f_i}{n}",
             ejemplos=[("Tabla anterior.", "$\\bar x=\\dfrac{30+80+196+162+88}{40}=\\dfrac{556}{40}=\\ro{13{,}9}$."),
                       ("Marcas $5$ y $15$ con frecuencias $3$ y $7$.", "$\\bar x=\\dfrac{15+105}{10}=\\ro{12}$.")],
             observacion=["Es una aproximación: con los datos originales la media puede ser algo distinta."], n_ej=6, cols=1)
    K.bloque(s(4), "Moda y mediana de datos agrupados",
             "El \\textbf{intervalo modal} es el de mayor frecuencia; la moda se ajusta dentro de él según las frecuencias vecinas ($f_a$ anterior, $f_b$ siguiente). El \\textbf{intervalo mediano} es el primero cuya $F_i$ alcanza $\\frac{n}{2}$.",
             definicion="Mo=L+\\dfrac{f_m-f_a}{(f_m-f_a)+(f_m-f_b)}\\cdot A\\qquad Me=L+\\dfrac{\\frac{n}{2}-F_a}{f_m}\\cdot A",
             ejemplos=[("Tabla anterior: moda.", "Modal $[12,16)$: $Mo=12+\\dfrac{6}{6+5}\\cdot4\\approx\\ro{14{,}18}$."),
                       ("Mediana.", "$\\frac{n}{2}=20$, en $[12,16)$: $Me=12+\\dfrac{20-13}{14}\\cdot4=\\ro{14}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Cuartiles y percentiles de datos agrupados",
             "Las medidas de posición se calculan igual que la mediana: se obtiene la posición $k\\cdot\\frac{n}{K}$ ($K=4$ cuartiles, $10$ deciles, $100$ percentiles), se ubica el intervalo con $F_i$ y se interpola.",
             definicion="P=L+\\dfrac{k\\cdot\\frac{n}{K}-F_a}{f_i}\\cdot A",
             ejemplos=[("Tabla anterior: $Q_3$.", "Posición $30$, en $[16,20)$: $Q_3=16+\\dfrac{30-27}{9}\\cdot4\\approx\\ro{17{,}33}$."),
                       ("$Q_1$.", "Posición $10$, en $[8,12)$: $Q_1=8+\\dfrac{10-5}{8}\\cdot4=\\ro{10{,}5}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Histograma, ojiva y simetría",
             "El \\textbf{histograma} representa las frecuencias de los intervalos; la \\textbf{ojiva} une las frecuencias acumuladas en los límites superiores. Si el histograma es simétrico, la media, la mediana y la moda son parecidas; si tiene una cola a la derecha, la media es mayor que la mediana.",
             definicion="\\text{cola a la derecha: }\\bar x>Me\\qquad\\text{cola a la izquierda: }\\bar x<Me",
             ejemplos=[("Ingresos de una población.", "Cola a la derecha: \\ro{media mayor que la mediana}."),
                       ("Ojiva: valor en $16$.", "$F=\\ro{27}$ datos menores que $16$.")],
             ilustracion=F.fila([histograma([4, 8, 12, 16, 20, 24], [5, 8, 14, 9, 4], "Edad", "Personas", poligono=True),
                                 histograma([4, 8, 12, 16, 20, 24], [5, 8, 14, 9, 4], "Edad", "Acumulada", ojiva=True)]), n_ej=6, cols=1)

    K.sm(s(1), "B", "La marca de clase del intervalo $[150,155)$ es:", "$152{,}5$", [("$5$", "da la amplitud"), ("$305$", "suma sin dividir"), ("$150$", "da el límite inferior")])
    K.vf(s(1), "M", "El dato $155$ pertenece al intervalo $[150,155)$.", False, "El paréntesis excluye el $155$, que va en $[155,160)$.")
    K.sm(s(2), "B", "En una tabla agrupada, la última frecuencia acumulada es igual a:", "el total de datos", [("la mayor frecuencia", "confunde con la moda"), ("la amplitud", "confunde con el intervalo"), ("la media", "confunde con una medida")], hab="Representar")
    K.sm(s(3), "M", "Marcas de clase $6$, $10$, $14$ con frecuencias $2$, $5$ y $3$. La media es:", "$10{,}4$",
         [("$10$", "promedia las marcas sin frecuencias"), ("$3{,}33$", "promedia las frecuencias"), ("$104$", "no divide por $n$")])
    K.vf(s(3), "M", "La media calculada con datos agrupados siempre es exactamente igual a la de los datos originales.", False, "Es una aproximación: se usan las marcas de clase.")
    K.sm(s(4), "M", "En una tabla con $n=40$ y $F_i$: $5$, $13$, $27$, $36$, $40$, el intervalo mediano es el:", "tercero", [("segundo", "busca $F_i$ menor que $20$"), ("cuarto", "busca $F_i$ mayor que $30$"), ("primero", "toma el primero")])
    K.sm(s(4), "A", "Intervalo modal $[12,16)$ con $f_m=14$, $f_a=8$ y $f_b=9$. La moda es aproximadamente:", "$14{,}18$",
         [("$14$", "da la marca de clase"), ("$12$", "da el límite inferior"), ("$13{,}82$", "intercambia $f_a$ y $f_b$")])
    K.sm(s(5), "A", "Con $n=40$, $Q_3$ está en $[16,20)$ con $F_a=27$ y $f_i=9$. Entonces $Q_3$ es aproximadamente:", "$17{,}33$",
         [("$16{,}33$", "olvida multiplicar por la amplitud"), ("$18$", "da la marca de clase"), ("$30$", "da la posición")])
    K.vf(s(5), "M", "Para el percentil $P_{90}$ con $n=60$ la posición es $54$.", True, "$90\\cdot\\frac{60}{100}=54$.")
    K.sm(s(6), "M", "Si un histograma tiene una cola larga a la derecha, entonces:", "la media es mayor que la mediana",
         [("la media es menor que la mediana", "invierte el efecto de la cola"), ("la media y la mediana son iguales", "supone simetría"), ("no tiene moda", "confunde forma con moda")], hab="Argumentar")
    K.vf(s(6), "B", "La ojiva representa las frecuencias acumuladas.", True, "Une las $F_i$ en los límites superiores.")
    K.tp(s(4), "M", "Relaciona cada medida con su intervalo de referencia.", [("moda", "intervalo de mayor frecuencia"), ("mediana", "primer intervalo con $F_i\\ge\\frac{n}{2}$"), ("$Q_1$", "primer intervalo con $F_i\\ge\\frac{n}{4}$")], ["último intervalo"])
    K.tp(s(1), "B", "Relaciona cada término con su cálculo para $[20,30)$.", [("amplitud", "$10$"), ("marca de clase", "$25$"), ("límite inferior", "$20$")], ["$50$"])
    ficha = {"numero": 3, "titulo": "Datos agrupados en intervalos",
             "oa": {"numero": "—", "texto": "Ampliación (preparación PAES): organizar datos en intervalos y calcular medidas de tendencia central y de posición para datos agrupados."},
             "objetivo": "Organizar datos en intervalos y calcular e interpretar la media, la moda, la mediana y las medidas de posición de datos agrupados.",
             "indicadores": ["Determinan amplitud y marca de clase.", "Construyen tablas de datos agrupados.", "Calculan la media de datos agrupados.",
                             "Calculan la moda y la mediana con sus fórmulas.", "Calculan cuartiles y percentiles de datos agrupados.", "Leen histogramas y ojivas y describen la simetría."],
             "definicion": "Con datos agrupados, cada intervalo se representa por su marca de clase y las medidas se calculan con las frecuencias de los intervalos.",
             "ejemplo": "Con marcas $6$, $10$, $14$ y frecuencias $2$, $5$, $3$: $\\bar x=\\dfrac{12+50+42}{10}=10{,}4$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_agru():
    F = reg("1M-EST-AGRU")
    G = gens_agru(F)
    return [
        S("01", "Amplitud y marca de clase", "practica", "Resta los límites y calcula el punto medio.", G["intervalos"]),
        S("02", "Agrupar datos", "representacion", "Cuenta los datos de cada intervalo.", G["construir"]),
        S("03", "Calcular la media agrupada", "practica", "Usa $\\bar x=\\frac{\\sum x_i f_i}{n}$.", G["media"]),
        S("04", "Moda y mediana agrupadas", "practica", "Aplica las fórmulas en el intervalo correspondiente.", G["moda_mediana"]),
        S("05", "Medidas de posición agrupadas", "practica", "Ubica la posición en $F_i$ e interpola.", G["posicion"]),
        S("06", "Histogramas y ojivas", "representacion", "Lee el gráfico o describe su forma.", G["graficos"]),
    ]


SPECS = {"1M-EST-PROB": amp_prob, "1M-EST-DOS": amp_dos, "1M-EST-AGRU": amp_agru}

if __name__ == "__main__":
    prob()
    dos()
    agru()
