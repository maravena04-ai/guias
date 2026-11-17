"""Datos y Azar 2.º medio: permutaciones y combinatoria (2M-EST-COMB) y variables aleatorias finitas (2M-EST-VAD).

Fuentes: fichas del profesor de combinatoria (factorial, permutaciones, variaciones, combinaciones) y de variable
aleatoria (recorrido, función de probabilidad y de distribución, valor esperado). La varianza de la variable aleatoria
y las decisiones con probabilidades se redactaron aparte, siguiendo el mismo formato.
Uso (desde la raíz):  python3 herramientas/fabricas/est_2m.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, N, R, bastones, escalera, figm, nuevo, serie, tabla)  # noqa: E402
from est_7b import sec  # noqa: E402

C = math.comb
P = math.perm
f_ = math.factorial


def fac(n):
    return f"{n}!"


# ====================================================================================== 2M-EST-COMB
PALABRAS = ["CASA", "PAPA", "MAMA", "OSO", "ANANA", "BANANA", "CARRERA", "TOMATE", "PERRO", "ARROZ", "LLAMA", "ALAMEDA", "PASTEL", "COCO", "MANZANA", "TETERA"]
OBJETOS = [("libros distintos en un estante", "libros"), ("personas en una fila", "personas"), ("autos en un estacionamiento de una fila", "autos"),
           ("cuadros en una pared", "cuadros"), ("corredores en la línea de llegada", "corredores")]


def anagramas(w):
    cuenta = {}
    for c in w:
        cuenta[c] = cuenta.get(c, 0) + 1
    reps = [v for v in cuenta.values() if v > 1]
    return f_(len(w)) // math.prod(f_(v) for v in reps), reps


def gens_comb(F):
    def factorial(d, r):
        if d == "B":
            n = r.randint(3, 7)
            return f"Calcula ${n}!$.", f"${'\\cdot'.join(str(i) for i in range(n, 0, -1))}={R(f_(n))}$"
        if d == "M":
            n, k = r.randint(6, 12), r.randint(2, 4)
            return (f"Calcula $\\dfrac{{{n}!}}{{{n - k}!}}$ sin calcular cada factorial.",
                    f"${'\\cdot'.join(str(i) for i in range(n, n - k, -1))}={R(f_(n) // f_(n - k))}$")
        n = r.randint(4, 12)
        tipo = r.choice([1, 2])
        if tipo == 1:
            return (f"Resuelve la ecuación $\\dfrac{{(n+1)!}}{{(n-1)!}}={(n + 1) * n}$.", f"$(n+1)n={(n + 1) * n}$: $n={R(n)}$")
        return (f"Simplifica $\\dfrac{{(n+2)!}}{{n!}}$ y evalúa para $n={n}$.", f"$(n+2)(n+1)={R((n + 2) * (n + 1))}$")

    def permutaciones(d, r):
        n = r.randint(4, 8)
        obj, nom = r.choice(OBJETOS)
        if d == "B":
            return f"¿De cuántas formas se pueden ordenar ${n}$ {obj}?", f"$P_{{{n}}}={n}!={R(f_(n))}$"
        if d == "M":
            return (f"¿De cuántas formas se pueden ordenar ${n}$ {nom} en una fila si dos de ellos deben quedar juntos?",
                    f"Se unen en un bloque: $2\\cdot{n - 1}!={R(2 * f_(n - 1))}$")
        t = r.choice([1, 2, 3])
        if t == 1:
            return (f"¿De cuántas formas se pueden sentar ${n}$ personas alrededor de una mesa redonda (solo importa quién está al lado de quién)?",
                    f"$({n}-1)!={R(f_(n - 1))}$")
        if t == 2:
            return (f"¿De cuántas formas se pueden ordenar ${n}$ {nom} en una fila si dos de ellos no pueden quedar juntos?",
                    f"${n}!-2\\cdot{n - 1}!={R(f_(n) - 2 * f_(n - 1))}$")
        h, m = r.randint(2, 4), r.randint(2, 4)
        return (f"¿De cuántas formas se pueden ordenar ${h}$ libros de Historia y ${m}$ de Matemática en un estante si los de cada asignatura deben quedar juntos?",
                f"$2!\\cdot{h}!\\cdot{m}!={R(2 * f_(h) * f_(m))}$")

    def con_repeticion(d, r):
        if d in "BM":
            w = r.choice([p for p in PALABRAS if (len(p) <= 5) == (d == "B")])
            tot, reps = anagramas(w)
            if not reps:
                return None
            return (f"¿Cuántas palabras distintas (con o sin sentido) se pueden formar con todas las letras de {w}?",
                    f"$\\dfrac{{{len(w)}!}}{{{'\\cdot'.join(f'{v}!' for v in reps)}}}={R(tot)}$")
        t = r.choice([1, 2])
        if t == 1:
            a, b = r.randint(2, 5), r.randint(2, 5)
            return (f"En una cuadrícula, ¿cuántos caminos distintos llevan de una esquina a la opuesta avanzando solo ${a}$ cuadras a la derecha y ${b}$ hacia arriba?",
                    f"$\\dfrac{{{a + b}!}}{{{a}!\\cdot{b}!}}={R(f_(a + b) // (f_(a) * f_(b)))}$")
        a, b, c = r.randint(2, 4), r.randint(1, 3), r.randint(1, 3)
        return (f"¿De cuántas formas se pueden colgar en fila ${a}$ banderas rojas, ${b}$ azules y ${c}$ blancas (las del mismo color son iguales)?",
                f"$\\dfrac{{{a + b + c}!}}{{{a}!\\cdot{b}!\\cdot{c}!}}={R(f_(a + b + c) // (f_(a) * f_(b) * f_(c)))}$")

    def variaciones(d, r):
        n, k = r.randint(5, 12), r.choice([2, 3])
        if d == "B":
            return (f"En una carrera participan ${n}$ atletas. ¿De cuántas formas se pueden repartir el primer, segundo y tercer lugar?",
                    f"$V^{{{n}}}_{{3}}={n}\\cdot{n - 1}\\cdot{n - 2}={R(P(n, 3))}$")
        if d == "M":
            cargos = r.choice([("presidente y secretario", 2), ("presidente, secretario y tesorero", 3)])
            return (f"De un curso de ${n + 20}$ estudiantes se elige un {cargos[0]}. ¿De cuántas formas se puede hacer?",
                    f"$V^{{{n + 20}}}_{{{cargos[1]}}}={R(P(n + 20, cargos[1]))}$")
        k = r.choice([3, 4])
        return (f"¿Cuántos códigos de ${k}$ dígitos (del $0$ al $9$) se pueden formar si los dígitos no se repiten? ¿Y si se pueden repetir?",
                f"Sin repetir: ${R(P(10, k))}$; con repetición: $10^{k}={R(10 ** k)}$")

    def combinaciones(d, r):
        n, k = r.randint(6, 15), r.randint(2, 4)
        if d == "B":
            ctx = r.choice([f"De ${n}$ estudiantes se elige una comisión de ${k}$", f"De ${n}$ sabores de helado se eligen ${k}$ para una copa", f"De ${n}$ libros se eligen ${k}$ para leer en vacaciones"])
            return f"{ctx}. ¿De cuántas formas se puede hacer?", f"$C^{{{n}}}_{{{k}}}=\\dbinom{{{n}}}{{{k}}}={R(C(n, k))}$"
        h, m = r.randint(4, 8), r.randint(4, 8)
        a, b = r.randint(2, 3), r.randint(2, 3)
        if d == "M":
            return (f"Un curso tiene ${h}$ hombres y ${m}$ mujeres. ¿De cuántas formas se puede formar una comisión de ${a}$ hombres y ${b}$ mujeres?",
                    f"$\\dbinom{{{h}}}{{{a}}}\\cdot\\dbinom{{{m}}}{{{b}}}={C(h, a)}\\cdot{C(m, b)}={R(C(h, a) * C(m, b))}$")
        k = r.randint(3, 4)
        return (f"Un curso tiene ${h}$ hombres y ${m}$ mujeres. ¿De cuántas formas se puede formar una comisión de ${k}$ personas con al menos una mujer?",
                f"$\\dbinom{{{h + m}}}{{{k}}}-\\dbinom{{{h}}}{{{k}}}={C(h + m, k)}-{C(h, k)}={R(C(h + m, k) - C(h, k))}$")

    def elegir(d, r):
        n, k = r.randint(5, 10), r.randint(2, 4)
        casos = [("elegir ${k}$ delegados de un curso de ${n}$", "combinación (no importa el orden)", C(n, k)),
                 ("repartir oro, plata y bronce entre ${n}$ competidores", "variación (importa el orden)", P(n, 3)),
                 ("ordenar ${n}$ fotos en un álbum", "permutación (se usan todas)", f_(n)),
                 ("formar claves de ${k}$ letras distintas con ${n}$ letras", "variación (importa el orden)", P(n, k)),
                 ("escoger ${k}$ cartas de un mazo de ${n}$", "combinación (no importa el orden)", C(n, k)),
                 ("asignar ${k}$ cargos distintos entre ${n}$ personas", "variación (importa el orden)", P(n, k))]
        t, tec, val = r.choice(casos)
        t = t.replace("${k}$", f"${k}$").replace("${n}$", f"${n}$")
        if d == "B":
            return f"¿Qué técnica de conteo corresponde a {t}? Justifica.", R(tec[0].upper() + tec[1:]) + "."
        if d == "M":
            return f"Identifica la técnica de conteo y calcula de cuántas formas se puede {t}.", f"{tec[0].upper() + tec[1:]}: ${R(val)}$"
        return (f"Para {t}, Sofía usó una combinación y Tomás una variación. ¿Quién tiene razón? Calcula el resultado correcto.",
                f"{R('Tomás' if 'variación' in tec else 'Sofía' if 'combinación' in tec else 'ninguno: es permutación')}: ${val}$ formas.")

    def prob_conteo(d, r):
        if d == "B":
            n = r.randint(4, 7)
            return (f"Se ordenan al azar ${n}$ personas en una fila. ¿Cuál es la probabilidad de que Ana quede primera?",
                    f"$\\dfrac{{{n - 1}!}}{{{n}!}}={R(FR(Q(1, n)))}$")
        h, m, k = r.randint(4, 8), r.randint(4, 8), r.randint(2, 4)
        if d == "M":
            return (f"De un grupo de ${h}$ hombres y ${m}$ mujeres se eligen ${k}$ personas al azar. ¿Cuál es la probabilidad de que todas sean mujeres?",
                    f"$\\dfrac{{\\binom{{{m}}}{{{k}}}}}{{\\binom{{{h + m}}}{{{k}}}}}=\\dfrac{{{C(m, k)}}}{{{C(h + m, k)}}}={R(FR(Q(C(m, k), C(h + m, k))))}$")
        t = r.choice([1, 2])
        if t == 1:
            n = r.randint(5, 8)
            return (f"Se ordenan al azar ${n}$ personas en una fila. ¿Cuál es la probabilidad de que Ana y Beto queden juntos?",
                    f"$\\dfrac{{2\\cdot{n - 1}!}}{{{n}!}}={R(FR(Q(2, n)))}$")
        n, k = r.choice([(20, 3), (25, 4), (30, 5), (15, 3)])
        return (f"En un sorteo se eligen ${k}$ números distintos de ${n}$. Si compras un cartón con ${k}$ números, ¿cuál es la probabilidad de ganar?",
                f"$\\dfrac{{1}}{{\\binom{{{n}}}{{{k}}}}}={R(FR(Q(1, C(n, k))))}$")

    return dict(factorial=factorial, permutaciones=permutaciones, con_repeticion=con_repeticion, variaciones=variaciones,
                combinaciones=combinaciones, elegir=elegir, prob_conteo=prob_conteo)


def comb():
    COD = "2M-EST-COMB"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Permutaciones y combinatoria", "Combinatoria (OA 11)",
                 "Factorial; permutaciones simples y con elementos repetidos; variaciones; combinaciones; probabilidad con técnicas de conteo", "OA 11")
    G = gens_comb(F)
    v = set()
    sec(K, "Factorial de un número", s(1), "practica", "Multiplica todos los naturales desde $n$ hasta $1$; simplifica antes de calcular.", serie(G["factorial"], "BBBBBMMMMMAAAA", 21, v))
    L = serie(G["permutaciones"], "BBBBBMMMMMAAAA", 22, v)
    sec(K, "Permutaciones", s(2), "practica", "Para ordenar $n$ elementos distintos hay $n!$ formas.", L)
    sec(K, "Permutaciones con elementos repetidos", s(3), "practica", "Divide $n!$ por el factorial de las repeticiones de cada elemento.", serie(G["con_repeticion"], "BBBBBMMMMMAAAA", 23, v))
    sec(K, "Variaciones", s(4), "practica", "Se eligen $k$ de $n$ y el orden importa.", serie(G["variaciones"], "BBBBBMMMMMAAAA", 24, v))
    sec(K, "Combinaciones", s(5), "practica", "Se eligen $k$ de $n$ y el orden no importa.", serie(G["combinaciones"], "BBBBBMMMMMAAAA", 25, v))
    sec(K, "Elegir la técnica de conteo", s(6), "problema_rutinario", "Pregúntate: ¿se usan todos?, ¿importa el orden?, ¿hay repetidos?", serie(G["elegir"], "BBBBMMMMMAAAA", 26, v), hab="Argumentar")
    L = serie(G["prob_conteo"], "BBBMMMMMAAAA", 27, v)
    L += [("A", "En un curso de $30$ estudiantes se elige al azar una directiva de presidente, secretario y tesorero. ¿Cuál es la probabilidad de que Ana sea la presidenta?", "$\\dfrac{29\\cdot28}{30\\cdot29\\cdot28}=" + R("\\dfrac{1}{30}") + "$")]
    sec(K, "Probabilidad con técnicas de conteo", s(7), "problema_rutinario", "Cuenta los casos favorables y los posibles con la técnica adecuada.", L, hab="Modelar")

    K.bloque(s(1), "Factorial de un número",
             "El \\textbf{factorial} de un número natural $n$ es el producto de todos los naturales desde $n$ hasta $1$. Se define además $0!=1$.",
             definicion="n!=n\\cdot(n-1)\\cdot(n-2)\\cdots2\\cdot1",
             ejemplos=[("$5!$", "$5\\cdot4\\cdot3\\cdot2\\cdot1=\\ro{120}$."), ("$\\dfrac{8!}{6!}$", "$8\\cdot7=\\ro{56}$.")],
             importante=["$n!=n\\cdot(n-1)!$: para simplificar cocientes se «corta» el factorial mayor."], n_ej=6, cols=1)
    K.bloque(s(2), "Permutaciones",
             "Una \\textbf{permutación} es una forma de ordenar \\textbf{todos} los elementos de un conjunto. Si los $n$ elementos son distintos, hay $n!$ ordenamientos.",
             definicion="P_n=n!",
             ejemplos=[("Ordenar $5$ libros.", "$5!=\\ro{120}$."), ("$5$ personas en fila, dos juntas.", "$2\\cdot4!=\\ro{48}$.")],
             observacion=["En una mesa redonda se fija una persona y se ordenan las demás: $(n-1)!$."], n_ej=6, cols=1)
    K.bloque(s(3), "Permutaciones con elementos repetidos",
             "Si entre los $n$ elementos hay uno que se repite $a$ veces, otro $b$ veces, etc., los ordenamientos distintos se obtienen dividiendo $n!$ por los factoriales de las repeticiones.",
             definicion="P_n^{a,b,\\ldots}=\\dfrac{n!}{a!\\cdot b!\\cdots}",
             ejemplos=[("Anagramas de CASA.", "$\\dfrac{4!}{2!}=\\ro{12}$."), ("Caminos $3$ derecha y $2$ arriba.", "$\\dfrac{5!}{3!\\,2!}=\\ro{10}$.")], n_ej=6, cols=1)
    K.bloque(s(4), "Variaciones",
             "Una \\textbf{variación} de $n$ elementos tomados de $k$ en $k$ es una selección \\textbf{ordenada} de $k$ elementos distintos. Si los elementos se pueden repetir, son $n^k$.",
             definicion="V^n_k=\\dfrac{n!}{(n-k)!}=n(n-1)\\cdots(n-k+1)",
             ejemplos=[("Podio entre $8$ atletas.", "$8\\cdot7\\cdot6=\\ro{336}$."), ("Claves de $3$ dígitos con repetición.", "$10^3=\\ro{1.000}$.")], n_ej=6, cols=1)
    K.bloque(s(5), "Combinaciones",
             "Una \\textbf{combinación} de $n$ elementos tomados de $k$ en $k$ es una selección de $k$ elementos en la que \\textbf{no importa el orden}. Cada grupo se cuenta una vez, por eso se divide la variación por $k!$.",
             definicion="C^n_k=\\dbinom{n}{k}=\\dfrac{n!}{k!\\,(n-k)!}",
             ejemplos=[("Comisión de $3$ entre $10$.", "$\\dbinom{10}{3}=\\ro{120}$."), ("$2$ hombres de $5$ y $1$ mujer de $4$.", "$10\\cdot4=\\ro{40}$.")],
             importante=["«Al menos uno» se calcula como el total menos los casos en que no hay ninguno."], n_ej=6, cols=1)
    K.bloque(s(6), "Elegir la técnica de conteo",
             "Para decidir: si se usan \\textbf{todos} los elementos y se ordenan, es permutación (con repetidos, se divide); si se eligen \\textbf{algunos} e \\textbf{importa el orden}, es variación; si \\textbf{no importa}, es combinación.",
             definicion="\\text{todos: }P_n\\qquad\\text{algunos con orden: }V^n_k\\qquad\\text{algunos sin orden: }C^n_k",
             ejemplos=[("Elegir $3$ delegados de $30$.", "\\ro{Combinación}: los delegados no tienen cargo."), ("Presidente y secretario de $30$.", "\\ro{Variación}: los cargos son distintos.")], n_ej=6, cols=1)
    K.bloque(s(7), "Probabilidad con técnicas de conteo",
             "Cuando los casos son equiprobables, la probabilidad es la razón entre casos favorables y casos posibles; ambos se cuentan con las técnicas de combinatoria.",
             definicion="P(A)=\\dfrac{\\text{casos favorables}}{\\text{casos posibles}}",
             ejemplos=[("De $5$ hombres y $4$ mujeres se eligen $2$: ambas mujeres.", "$\\dfrac{\\binom42}{\\binom92}=\\dfrac{6}{36}=\\ro{\\dfrac16}$."),
                       ("$6$ personas en fila: Ana primera.", "$\\dfrac{5!}{6!}=\\ro{\\dfrac16}$.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "El valor de $\\dfrac{8!}{6!}$ es:", "$56$", [("$\\dfrac43$", "divide $8$ entre $6$"), ("$2$", "resta los números"), ("$2!$", "resta los factoriales")])
    K.vf(s(1), "M", "$0!=0$.", False, "Por definición $0!=1$.")
    K.sm(s(2), "B", "¿De cuántas formas se pueden ordenar $5$ libros distintos en un estante?", "$120$", [("$25$", "calcula $5^2$"), ("$15$", "suma $1+2+3+4+5$"), ("$5$", "cuenta los libros")])
    K.sm(s(2), "A", "¿De cuántas formas se pueden sentar $6$ personas alrededor de una mesa redonda?", "$120$", [("$720$", "las ordena en fila"), ("$36$", "calcula $6^2$"), ("$6$", "cuenta las personas")])
    K.sm(s(3), "M", "La cantidad de palabras distintas que se forman con las letras de PAPA es:", "$6$", [("$24$", "no considera las letras repetidas"), ("$12$", "divide solo por una repetición"), ("$4$", "cuenta las letras")])
    K.sm(s(4), "M", "En una carrera de $8$ atletas, ¿de cuántas formas se puede formar el podio (1.°, 2.° y 3.°)?", "$336$", [("$56$", "no considera el orden"), ("$512$", "permite repetir atletas"), ("$24$", "calcula $3!\\cdot4$")])
    K.vf(s(4), "B", "En una variación el orden de los elementos elegidos importa.", True, "Por eso $V^n_k$ es mayor que $C^n_k$.")
    K.sm(s(5), "M", "¿De cuántas formas se puede elegir una comisión de $3$ personas entre $10$?", "$120$", [("$720$", "considera el orden"), ("$30$", "multiplica $10\\cdot3$"), ("$1.000$", "permite repetir personas")])
    K.sm(s(5), "A", "Un curso tiene $6$ hombres y $5$ mujeres. Las comisiones de $3$ personas con al menos una mujer son:", "$145$",
         [("$165$", "no resta las comisiones solo de hombres"), ("$20$", "cuenta solo las de hombres"), ("$10$", "cuenta solo las de mujeres")])
    K.vf(s(5), "M", "$\\dbinom{n}{k}=\\dbinom{n}{n-k}$.", True, "Elegir los $k$ que entran equivale a elegir los $n-k$ que quedan fuera.")
    K.sm(s(6), "M", "Para elegir presidente y secretario entre $20$ socios se usa:", "una variación", [("una combinación", "no ve que los cargos son distintos"), ("una permutación de $20$", "ordena a todos"), ("una suma", "confunde con principio aditivo")], hab="Argumentar")
    K.sm(s(7), "A", "De $5$ hombres y $4$ mujeres se eligen $2$ al azar. La probabilidad de que ambas sean mujeres es:", "$\\dfrac16$",
         [("$\\dfrac49$", "considera una sola elección"), ("$\\dfrac{16}{81}$", "calcula con reposición"), ("$\\dfrac{6}{9}$", "divide por $9$ y no por las combinaciones")], hab="Modelar")
    K.vf(s(7), "A", "Si $6$ personas se ordenan al azar, la probabilidad de que Ana quede primera es $\\dfrac16$.", True, "$\\dfrac{5!}{6!}=\\dfrac16$.")
    K.tp(s(6), "M", "Relaciona cada situación con la técnica de conteo.",
         [("ordenar $7$ fotos", "permutación"), ("elegir $3$ delegados de $30$", "combinación"), ("repartir oro, plata y bronce", "variación")], ["principio aditivo"])
    K.tp(s(1), "B", "Relaciona cada expresión con su valor.", [("$4!$", "$24$"), ("$\\dbinom52$", "$10$"), ("$V^5_2$", "$20$")], ["$9$"])
    ficha = {"numero": 1, "titulo": "Permutaciones y combinatoria",
             "oa": {"numero": "11", "texto": "Utilizar permutaciones y la combinatoria sencilla para calcular probabilidades de eventos y resolver problemas."},
             "objetivo": "Calcular permutaciones, variaciones y combinaciones, elegir la técnica adecuada y usarlas para calcular probabilidades.",
             "indicadores": ["Calculan y simplifican factoriales.", "Calculan permutaciones simples y circulares.", "Calculan permutaciones con elementos repetidos.",
                             "Calculan variaciones con y sin repetición.", "Calculan combinaciones.", "Eligen la técnica de conteo adecuada.", "Calculan probabilidades con técnicas de conteo."],
             "definicion": "$P_n=n!$, $V^n_k=\\dfrac{n!}{(n-k)!}$ y $C^n_k=\\dbinom{n}{k}=\\dfrac{n!}{k!(n-k)!}$.",
             "ejemplo": "Una comisión de $3$ entre $10$: $\\dbinom{10}{3}=120$; un podio entre $10$: $10\\cdot9\\cdot8=720$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_comb():
    F = reg("2M-EST-COMB")
    G = gens_comb(F)
    return [
        S("01", "Calcular factoriales", "practica", "Simplifica antes de multiplicar.", G["factorial"]),
        S("02", "Contar ordenamientos", "practica", "Usa $n!$ y considera las restricciones.", G["permutaciones"]),
        S("03", "Ordenamientos con repetidos", "practica", "Divide por los factoriales de las repeticiones.", G["con_repeticion"]),
        S("04", "Contar selecciones ordenadas", "practica", "Usa $V^n_k$.", G["variaciones"]),
        S("05", "Contar grupos", "practica", "Usa $\\binom{n}{k}$.", G["combinaciones"]),
        S("06", "Decidir la técnica", "problema_rutinario", "Decide si importa el orden.", G["elegir"]),
        S("07", "Probabilidad por conteo", "problema_rutinario", "Divide casos favorables por posibles.", G["prob_conteo"]),
    ]


# ====================================================================================== 2M-EST-VAD
def reparto(r, k, D):
    """k probabilidades positivas con denominador D que suman 1."""
    if D < k:
        return None
    cortes = sorted(r.sample(range(1, D), k - 1))
    partes = [b - a for a, b in zip([0] + cortes, cortes + [D])]
    return [Q(p, D) for p in partes]


def dist_azar(r, k=None):
    k = k or r.randint(3, 5)
    x0 = r.choice([0, 0, 1, -1])
    xs = list(range(x0, x0 + k))
    D = r.choice([8, 10, 12, 16, 20])
    ps = reparto(r, k, D)
    return xs, ps


def tabla_dist(xs, ps, ocultar=None):
    return tabla(["$x$"] + [f"${x}$" for x in xs], [["$P(X=x)$"] + [("$p$" if i == ocultar else f"${FR(p).replace('dfrac', 'frac')}$") for i, p in enumerate(ps)]])


EXPERIMENTOS = [
    ("Se lanzan $3$ monedas y $X$ es el número de caras.", [0, 1, 2, 3], [Q(1, 8), Q(3, 8), Q(3, 8), Q(1, 8)]),
    ("Se lanzan $2$ monedas y $X$ es el número de sellos.", [0, 1, 2], [Q(1, 4), Q(1, 2), Q(1, 4)]),
    ("Se lanzan $4$ monedas y $X$ es el número de caras.", [0, 1, 2, 3, 4], [Q(C(4, k), 16) for k in range(5)]),
    ("Se lanzan $2$ dados y $X$ es la diferencia (mayor menos menor) de los puntos.", list(range(6)), [Q(6, 36), Q(10, 36), Q(8, 36), Q(6, 36), Q(4, 36), Q(2, 36)]),
    ("Se lanza un dado y $X$ es el resto de dividir el resultado por $3$.", [0, 1, 2], [Q(1, 3)] * 3),
    ("Se lanzan $2$ dados y $X$ es el número de seises obtenidos.", [0, 1, 2], [Q(25, 36), Q(10, 36), Q(1, 36)]),
]


def gens_vad(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def recorrido(d, r):
        if d == "B":
            n = r.randint(2, 5)
            return f"Se lanzan ${n}$ monedas y $X$ es el número de caras. ¿Cuál es el recorrido de $X$?", f"$\\{{{','.join(str(i) for i in range(n + 1))}\\}}$"
        if d == "M":
            t = r.choice([("la suma de los puntos al lanzar $2$ dados", "\\{2,3,\\ldots,12\\}"), ("el mayor de los puntos al lanzar $2$ dados", "\\{1,2,3,4,5,6\\}"),
                          ("la diferencia (mayor menos menor) de los puntos al lanzar $2$ dados", "\\{0,1,2,3,4,5\\}"), ("el producto de los puntos al lanzar una moneda ($0$ o $1$) y un dado", "\\{0,1,2,3,4,5,6\\}")])
            return f"Sea $X$ {t[0]}. ¿Cuál es su recorrido?", f"${R(t[1])}$"
        a, b = r.randint(2, 4), r.randint(2, 4)
        return (f"Una urna tiene ${a}$ bolitas rojas y ${b}$ azules. Se sacan $3$ sin reposición y $X$ es la cantidad de rojas. ¿Cuál es el recorrido de $X$? Explica.",
                f"$\\{{{','.join(str(i) for i in range(max(0, 3 - b), min(a, 3) + 1))}\\}}$: no puede haber menos de ${max(0, 3 - b)}$ ni más de ${min(a, 3)}$ rojas.")

    def funcion(d, r):
        if d == "B":
            t, xs, ps = r.choice(EXPERIMENTOS[:3])
            i = r.randrange(len(xs))
            return f"{t} Calcula $P(X={xs[i]})$.", f"${R(FR(ps[i]))}$"
        if d == "M":
            xs, ps = dist_azar(r)
            i = r.randrange(len(xs))
            return (f"La tabla muestra la función de probabilidad de $X$. Calcula el valor de $p$.\\\\{tabla_dist(xs, ps, i)}",
                    f"$p=1-\\left({'+'.join(FR(p) for j, p in enumerate(ps) if j != i)}\\right)={R(FR(ps[i]))}$")
        t, xs, ps = r.choice(EXPERIMENTOS)
        g = bastones(xs, ps, fmt=lambda v: N(v, 2))
        return (f"{t} Construye la función de probabilidad de $X$ y represéntala con un gráfico de bastones.",
                f"{tabla_dist(xs, ps)}\\\\{fig(g)}")

    def distribucion(d, r):
        xs, ps = dist_azar(r)
        Fs = [sum(ps[:i + 1]) for i in range(len(ps))]
        if d == "B":
            i = r.randrange(len(xs) - 1)
            return (f"Con la función de probabilidad de la tabla, calcula $F({xs[i]})=P(X\\le{xs[i]})$.\\\\{tabla_dist(xs, ps)}",
                    f"${'+'.join(FR(p) for p in ps[:i + 1])}={R(FR(Fs[i]))}$")
        if d == "M":
            a, b = sorted(r.sample(xs, 2))
            return (f"Con la tabla, calcula $P({a}<X\\le{b})$ usando $F(b)-F(a)$.\\\\{tabla_dist(xs, ps)}",
                    f"$F({b})-F({a})={FR(Fs[xs.index(b)])}-{FR(Fs[xs.index(a)])}={R(FR(Fs[xs.index(b)] - Fs[xs.index(a)]))}$")
        g = escalera(xs, Fs)
        return (f"Construye la función de distribución $F(x)$ de la variable de la tabla y grafícala.\\\\{tabla_dist(xs, ps)}",
                tabla(["$x$"] + [f"${x}$" for x in xs], [["$F(x)$"] + [f"${FR(Fv).replace('dfrac', 'frac')}$" for Fv in Fs]]) + f"\\\\{fig(g)}")

    def esperanza(d, r):
        if d == "B":
            xs, ps = dist_azar(r)
            E = sum(x * p for x, p in zip(xs, ps))
            return (f"Calcula el valor esperado $E(X)$ de la variable de la tabla.\\\\{tabla_dist(xs, ps)}",
                    f"$E(X)=\\sum x\\cdot P(X=x)={R(FR(E) if E.denominator != 1 else E)}$" + (f"$\\approx{N(E)}$" if E.denominator not in (1, 2, 4, 5, 10, 20) else ""))
        if d == "M":
            t, xs, ps = r.choice(EXPERIMENTOS)
            E = sum(x * p for x, p in zip(xs, ps))
            return f"{t} Calcula el valor esperado de $X$ e interprétalo.", f"$E(X)={R(FR(E))}$" + ("" if E.denominator == 1 else f"$\\approx{N(E)}$") + ": es el promedio de $X$ a la larga."
        apuesta = r.choice([500, 1000, 2000])
        premio = r.choice([2000, 3000, 5000, 6000])
        k = r.choice([1, 2])
        pg = Q(k, 6)
        E = pg * (premio - apuesta) - (1 - pg) * apuesta
        return (f"En un juego se paga $\\${N(apuesta)}$ por lanzar un dado. Si sale {'un $6$' if k == 1 else 'un $5$ o un $6$'} se recibe $\\${N(premio)}$ (y se recupera la apuesta); si no, se pierde. Sea $X$ la ganancia. Calcula $E(X)$. ¿Es un juego justo?",
                f"$E(X)={FR(pg)}\\cdot{premio - apuesta}-{FR(1 - pg)}\\cdot{apuesta}\\approx{N(E)}$: " + R("justo" if E == 0 else "favorable al jugador" if E > 0 else "desfavorable al jugador") + ".")

    def varianza_va(d, r):
        k = {"B": 3, "M": 4, "A": 4}[d]
        xs, ps = dist_azar(r, k)
        E = sum(x * p for x, p in zip(xs, ps))
        E2 = sum(x * x * p for x, p in zip(xs, ps))
        V = E2 - E ** 2
        if d == "B":
            return (f"Para la variable de la tabla, $E(X)={N(E, 3)}$ y $E(X^2)={N(E2, 3)}$. Calcula la varianza $V(X)=E(X^2)-E(X)^2$.\\\\{tabla_dist(xs, ps)}",
                    f"$V(X)={N(E2, 3)}-{N(E, 3)}^2\\approx{R(N(V, 3))}$")
        if d == "M":
            return (f"Calcula la varianza y la desviación estándar de la variable de la tabla.\\\\{tabla_dist(xs, ps)}",
                    f"$E(X)={N(E, 3)}$, $V(X)\\approx{R(N(V, 3))}$, $\\sigma\\approx{R(N(math.sqrt(V), 3))}$")
        xs2, ps2 = dist_azar(r, 4)
        E_ = sum(x * p for x, p in zip(xs2, ps2))
        V_ = sum(x * x * p for x, p in zip(xs2, ps2)) - E_ ** 2
        return (f"Compara las dos variables: ¿cuál tiene mayor valor esperado y cuál es más dispersa?\\\\$X$:{tabla_dist(xs, ps)}\\\\$Y$:{tabla_dist(xs2, ps2)}",
                f"$E(X)={N(E, 3)}$, $V(X)\\approx{N(V, 3)}$; $E(Y)={N(E_, 3)}$, $V(Y)\\approx{N(V_, 3)}$: más dispersa {R('$X$' if V > V_ else '$Y$')}.")

    def decisiones(d, r):
        if d == "B":
            p = r.choice([10, 20, 30, 70, 80, 90])
            return (f"El pronóstico dice que hay un ${p}\\%$ de probabilidad de lluvia mañana. Si no llueve, ¿se equivocó el pronóstico? Explica.",
                    R("No necesariamente") + f": un ${p}\\%$ significa que en días con condiciones similares llueve en ${p}$ de cada $100$; no asegura lo que pasará un día.")
        if d == "M":
            a, b = r.choice([(Q(1, 2), Q(1, 10)), (Q(1, 3), Q(1, 12)), (Q(1, 4), Q(1, 20))])
            g1, g2 = r.choice([2000, 3000]), r.choice([10000, 15000, 20000])
            E1, E2 = a * g1, b * g2
            return (f"Debes elegir entre el juego A: ganar $\\${N(g1)}$ con probabilidad ${FR(a)}$, y el juego B: ganar $\\${N(g2)}$ con probabilidad ${FR(b)}$ (si no ganas, no pierdes nada). ¿Cuál conviene según el valor esperado?",
                    f"$E_A={N(E1)}$, $E_B={N(E2)}$: conviene " + R("A" if E1 > E2 else "B" if E2 > E1 else "cualquiera") + ".")
        p = r.choice([Q(1, 100), Q(2, 100), Q(5, 1000)])
        dano = r.choice([2000000, 5000000, 8000000])
        prima = r.choice([30000, 60000, 90000])
        E = p * dano
        return (f"Un seguro anual cuesta $\\${N(prima)}$. La probabilidad de un accidente es ${N(p, 3)}$ y su costo, $\\${N(dano)}$. ¿Cuál es la pérdida esperada sin seguro? ¿Por qué la aseguradora gana dinero y aun así a una persona le puede convenir asegurarse?",
                f"Pérdida esperada ${R(N(E))}$: la aseguradora cobra {'más' if prima > E else 'cerca de lo'} que eso y gana con muchos clientes; a la persona le conviene porque evita una pérdida grande, aunque improbable.")

    return dict(recorrido=recorrido, funcion=funcion, distribucion=distribucion, esperanza=esperanza, varianza=varianza_va, decisiones=decisiones)


def vad():
    COD = "2M-EST-VAD"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Variables aleatorias finitas", "Variable aleatoria (OA 10 y 12)",
                 "Variable aleatoria y recorrido; función de probabilidad y de distribución; valor esperado, varianza y decisiones con probabilidades", "OA 10 y OA 12")
    G = gens_vad(F)
    v = set()
    L = serie(G["recorrido"], "BBBBMMMMMAAA", 31, v)
    L += [("B", "Se lanza un dado. ¿Es «el color del dado» una variable aleatoria? Explica.", R("No") + ": una variable aleatoria asigna un número a cada resultado del experimento."),
          ("M", "Se lanzan dos monedas. Escribe el espacio muestral y el valor de $X$ (número de caras) para cada resultado.", "$CC\\to2$, $CS\\to1$, $SC\\to1$, $SS\\to0$")]
    sec(K, "Variable aleatoria y recorrido", s(1), "representacion", "Asigna a cada resultado del experimento el valor de la variable.", L, hab="Representar")
    sec(K, "Función de probabilidad", s(2), "practica", "Las probabilidades de todos los valores suman $1$.", serie(G["funcion"], "BBBBBMMMMMAAA", 32, v))
    sec(K, "Función de distribución", s(3), "practica", "Suma las probabilidades de los valores menores o iguales que $x$.", serie(G["distribucion"], "BBBBBMMMMMAAA", 33, v), hab="Representar")
    sec(K, "Valor esperado", s(4), "practica", "Multiplica cada valor por su probabilidad y suma.", serie(G["esperanza"], "BBBBBMMMMMAAAA", 34, v))
    sec(K, "Varianza y desviación estándar", s(5), "practica", "Usa $V(X)=E(X^2)-E(X)^2$ y $\\sigma=\\sqrt{V(X)}$.", serie(G["varianza"], "BBBBMMMMMAAA", 35, v))
    L = serie(G["decisiones"], "BBBMMMMAAA", 36, v)
    L += [("M", "Un titular dice: «Con nuestro producto, $9$ de cada $10$ usuarios mejoró». ¿Qué información falta para evaluar la afirmación?",
           R("El tamaño de la muestra, cómo se eligió y si hubo un grupo de comparación") + "."),
          ("A", "Después de $5$ caras seguidas, Juan apuesta a sello porque «ya le toca». ¿Tiene razón?", R("No") + ": los lanzamientos son independientes; la probabilidad de sello sigue siendo $\\dfrac12$."),
          ("A", "Explica cómo una misma probabilidad, por ejemplo un $5\\%$ de efectos adversos, puede usarse para defender posturas opuestas.",
           "Un grupo destaca que el " + R("$95\\%$ no tiene efectos") + "; otro, que en una población grande el $5\\%$ son " + R("muchas personas") + ".")]
    sec(K, "Probabilidad y decisiones", s(6), "problema_rutinario", "Usa probabilidades y valores esperados para justificar decisiones.", L, hab="Argumentar")

    xs, ps = [0, 1, 2, 3], [Q(1, 8), Q(3, 8), Q(3, 8), Q(1, 8)]
    K.bloque(s(1), "Variable aleatoria y recorrido",
             "Una \\textbf{variable aleatoria} $X$ asigna un número a cada resultado de un experimento aleatorio. Su \\textbf{recorrido} es el conjunto de valores que puede tomar. Es \\textbf{finita} si toma una cantidad finita de valores.",
             definicion="X:\\Omega\\to\\mathbb{R}",
             ejemplos=[("$3$ monedas, $X$ = número de caras.", "Recorrido $\\ro{\\{0,1,2,3\\}}$."), ("Resultado $CSC$.", "$X(CSC)=\\ro{2}$.")], n_ej=6, cols=1)
    K.bloque(s(2), "Función de probabilidad",
             "La \\textbf{función de probabilidad} indica la probabilidad de cada valor del recorrido: $f(x)=P(X=x)$. Cada valor está entre $0$ y $1$ y todos suman $1$. Se representa con una tabla o un gráfico de bastones.",
             definicion="\\sum P(X=x)=1",
             ejemplos=[(f"$3$ monedas:{tabla_dist(xs, ps)}", "$P(X=2)=\\ro{\\dfrac38}$."), ("Si faltara $P(X=3)$.", "$1-\\dfrac78=\\ro{\\dfrac18}$.")],
             ilustracion=F.fila([bastones(xs, ps)]), n_ej=6, cols=1)
    K.bloque(s(3), "Función de distribución",
             "La \\textbf{función de distribución} acumula probabilidades: $F(x)=P(X\\le x)$. Es creciente, parte en $0$, llega a $1$ y su gráfico es escalonado.",
             definicion="F(x)=P(X\\le x)\\qquad P(a<X\\le b)=F(b)-F(a)",
             ejemplos=[("$3$ monedas: $F(1)$.", "$\\dfrac18+\\dfrac38=\\ro{\\dfrac12}$."), ("$P(0<X\\le2)$.", "$F(2)-F(0)=\\dfrac78-\\dfrac18=\\ro{\\dfrac34}$.")],
             ilustracion=F.fila([escalera(xs, [Q(1, 8), Q(1, 2), Q(7, 8), Q(1)])]), n_ej=6, cols=1)
    K.bloque(s(4), "Valor esperado",
             "El \\textbf{valor esperado} o esperanza $E(X)$ es el promedio ponderado de los valores de $X$ por sus probabilidades: el valor medio que se obtendría al repetir muchas veces el experimento. Un juego es \\textbf{justo} si la ganancia esperada es $0$.",
             definicion="E(X)=\\sum x\\cdot P(X=x)",
             ejemplos=[("$3$ monedas.", "$0\\cdot\\frac18+1\\cdot\\frac38+2\\cdot\\frac38+3\\cdot\\frac18=\\ro{1{,}5}$."),
                       ("Pagar $\\$1.000$ y ganar $\\$6.000$ si sale $6$.", "$\\dfrac16\\cdot5.000-\\dfrac56\\cdot1.000=\\ro{0}$: justo.")], n_ej=6, cols=1)
    K.bloque(s(5), "Varianza y desviación estándar",
             "La \\textbf{varianza} mide cuánto se alejan los valores de $X$ de su valor esperado; la \\textbf{desviación estándar} es su raíz y tiene la misma unidad que $X$.",
             definicion="V(X)=E(X^2)-E(X)^2\\qquad\\sigma=\\sqrt{V(X)}",
             ejemplos=[("$3$ monedas: $E(X^2)=3$.", "$V(X)=3-1{,}5^2=\\ro{0{,}75}$."), ("Desviación.", "$\\sigma=\\sqrt{0{,}75}\\approx\\ro{0{,}87}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Probabilidad y decisiones",
             "Las probabilidades ayudan a tomar decisiones (seguros, juegos, tratamientos), pero se deben leer con cuidado: un evento probable puede no ocurrir, una misma probabilidad puede usarse para defender posturas opuestas y las noticias pueden omitir información clave.",
             definicion="\\text{decidir: comparar valores esperados y riesgos}",
             ejemplos=[("$70\\%$ de lluvia y no llovió.", "El pronóstico \\ro{no necesariamente falló}."), ("Cinco caras seguidas.", "Sello sigue con $\\ro{\\dfrac12}$.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "Se lanzan $3$ monedas y $X$ es el número de caras. El recorrido de $X$ es:", "$\\{0,1,2,3\\}$",
         [("$\\{1,2,3\\}$", "olvida el $0$"), ("$\\{CCC,\\ldots,SSS\\}$", "da el espacio muestral"), ("$\\{0,1\\}$", "piensa en una moneda")], hab="Representar")
    K.vf(s(1), "M", "Una variable aleatoria asigna un número a cada resultado de un experimento.", True, "Es una función del espacio muestral en los reales.")
    K.sm(s(2), "M", "En una función de probabilidad, $P(X=0)=0{,}2$, $P(X=1)=0{,}5$ y $P(X=2)=p$. Entonces $p$ es:", "$0{,}3$",
         [("$0{,}7$", "suma los datos"), ("$0{,}35$", "promedia"), ("$1$", "piensa que cualquier valor sirve")])
    K.vf(s(2), "B", "Una probabilidad de la función de probabilidad puede ser mayor que $1$.", False, "Cada probabilidad está entre $0$ y $1$.")
    K.sm(s(3), "M", "Con $P(X=0)=\\frac18$, $P(X=1)=\\frac38$, $P(X=2)=\\frac38$ y $P(X=3)=\\frac18$, el valor de $F(1)$ es:", "$\\dfrac12$",
         [("$\\dfrac38$", "da $P(X=1)$"), ("$\\dfrac78$", "da $F(2)$"), ("$1$", "da $F(3)$")])
    K.vf(s(3), "M", "La función de distribución nunca disminuye.", True, "Acumula probabilidades no negativas.")
    K.sm(s(4), "M", "Se lanzan $3$ monedas y $X$ es el número de caras. $E(X)$ es:", "$1{,}5$", [("$1$", "toma el valor más probable menor"), ("$2$", "toma el mayor más probable"), ("$6$", "suma los valores")])
    K.sm(s(4), "A", "Se paga $\\$1.000$ por lanzar un dado y se recibe $\\$6.000$ si sale $6$ (recuperando la apuesta). La ganancia esperada es:", "$\\$0$",
         [("$\\$1.000$", "no descuenta la pérdida"), ("$\\$5.000$", "toma solo la ganancia"), ("$-\\$1.000$", "supone que siempre pierde")], hab="Modelar")
    K.sm(s(5), "A", "Si $E(X)=2$ y $E(X^2)=5$, la varianza de $X$ es:", "$1$", [("$3$", "resta $E(X^2)-E(X)$"), ("$1{,}5$", "divide en vez de restar"), ("$9$", "suma $E(X^2)+E(X)^2$")])
    K.vf(s(5), "M", "La desviación estándar es la raíz cuadrada de la varianza.", True, "$\\sigma=\\sqrt{V(X)}$.")
    K.sm(s(6), "M", "Después de $5$ caras seguidas, la probabilidad de obtener sello en el siguiente lanzamiento es:", "$\\dfrac12$",
         [("mayor que $\\dfrac12$", "cree que «le toca»"), ("menor que $\\dfrac12$", "cree que la racha sigue"), ("$\\dfrac{1}{64}$", "calcula la racha completa")], hab="Argumentar")
    K.vf(s(6), "A", "Si el pronóstico dice $80\\%$ de lluvia y no llueve, el pronóstico estaba equivocado.", False, "Un evento probable puede no ocurrir.")
    K.tp(s(4), "M", "Relaciona cada concepto con su fórmula.", [("valor esperado", "$\\sum x\\,P(X=x)$"), ("varianza", "$E(X^2)-E(X)^2$"), ("función de distribución", "$P(X\\le x)$")], ["$\\sum P(X=x)$"])
    K.tp(s(1), "B", "Relaciona cada variable con su recorrido.", [("caras en $2$ monedas", "$\\{0,1,2\\}$"), ("suma de $2$ dados", "$\\{2,\\ldots,12\\}$"), ("resultado de un dado", "$\\{1,\\ldots,6\\}$")], ["$\\{0,\\ldots,6\\}$"])
    ficha = {"numero": 2, "titulo": "Variables aleatorias finitas",
             "oa": {"numero": "10 y 12", "texto": "Mostrar que comprenden las variables aleatorias finitas: definiendo la variable aleatoria; graficando sus distribuciones e interpretándolas; aplicando la variable aleatoria en experimentos sencillos. Mostrar que comprenden el rol de la probabilidad en la sociedad: revisando informaciones de los medios de comunicación; identificando suposiciones basadas en probabilidades; explicando cómo una probabilidad puede sustentar suposiciones opuestas; explicando decisiones basadas en situaciones subjetivas o en probabilidades."},
             "objetivo": "Definir variables aleatorias finitas, construir y graficar sus funciones de probabilidad y distribución, calcular su valor esperado y varianza, y usar probabilidades para analizar decisiones.",
             "indicadores": ["Definen una variable aleatoria y su recorrido.", "Construyen la función de probabilidad.", "Construyen y grafican la función de distribución.",
                             "Calculan e interpretan el valor esperado.", "Calculan la varianza y la desviación estándar.", "Analizan decisiones e informaciones con probabilidades."],
             "definicion": "$E(X)=\\sum x\\cdot P(X=x)$ y $V(X)=E(X^2)-E(X)^2$.",
             "ejemplo": "Al lanzar $3$ monedas, el número esperado de caras es $1{,}5$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_vad():
    F = reg("2M-EST-VAD")
    G = gens_vad(F)
    return [
        S("01", "Determinar el recorrido", "representacion", "Lista los valores posibles de $X$.", G["recorrido"]),
        S("02", "Función de probabilidad", "practica", "Usa que las probabilidades suman $1$.", G["funcion"]),
        S("03", "Función de distribución", "practica", "Acumula las probabilidades.", G["distribucion"]),
        S("04", "Calcular el valor esperado", "practica", "Suma $x\\cdot P(X=x)$.", G["esperanza"]),
        S("05", "Varianza de una variable aleatoria", "practica", "Usa $E(X^2)-E(X)^2$.", G["varianza"]),
        S("06", "Decidir con probabilidades", "problema_rutinario", "Compara valores esperados y riesgos.", G["decisiones"]),
    ]


SPECS = {"2M-EST-COMB": amp_comb, "2M-EST-VAD": amp_vad}

if __name__ == "__main__":
    comb()
    vad()
