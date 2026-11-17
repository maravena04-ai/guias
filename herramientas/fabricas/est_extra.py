"""est_extra.py · Plantillas adicionales para los contenidos de Datos y Azar que no llegaban al triple en la ampliación
(8B-EST-COMB, 2M-EST-COMB, 2M-EST-VAD, 4M-EST-BIN y 4M-EST-NORM). datos_ampliacion.py las suma a las de cada fábrica.
Cada generador gen(d, rng) devuelve (enunciado, solución) con la respuesta calculada, o None si los datos no sirven."""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from est import FR, N, PC, R, phi  # noqa: E402

C = math.comb
P = math.perm
f_ = math.factorial


def dz(v):
    return N(round(v, 4), 4)


# ============================================================ 8B-EST-COMB
def comb8():
    def patentes(d, r):
        if d == "B":
            a, b = r.randint(2, 5), r.randint(2, 6)
            return (f"Una clave tiene una letra elegida entre ${a}$ letras y un dígito elegido entre ${b}$ dígitos. ¿Cuántas claves distintas hay?",
                    f"${a}\\cdot{b}={R(a * b)}$")
        if d == "M":
            l, k = r.choice([(2, 2), (2, 3), (3, 2), (1, 4), (3, 3)])
            return (f"Una patente tiene ${l}$ letras (de $26$) seguidas de ${k}$ dígitos (de $10$), que se pueden repetir. ¿Cuántas patentes distintas hay?",
                    f"$26^{{{l}}}\\cdot10^{{{k}}}={R(26 ** l * 10 ** k)}$")
        k = r.choice([3, 4])
        return (f"Una clave de ${k}$ dígitos no puede empezar con $0$ y los dígitos se pueden repetir. ¿Cuántas claves hay? ¿Cuántas si además no se repiten?",
                f"Con repetición: $9\\cdot10^{{{k - 1}}}={R(9 * 10 ** (k - 1))}$; sin repetir: $9\\cdot{'\\cdot'.join(str(9 - i) for i in range(k - 1))}={R(9 * P(9, k - 1))}$")

    def vestir(d, r):
        a, b, c = r.randint(2, 5), r.randint(2, 4), r.randint(2, 3)
        if d == "B":
            return (f"Sofía tiene ${a}$ poleras y ${b}$ pantalones. ¿De cuántas formas distintas puede vestirse con una polera y un pantalón?", f"${a}\\cdot{b}={R(a * b)}$")
        v = r.randint(2, 4)
        if d == "M":
            return (f"Sofía tiene ${a}$ poleras, ${b}$ pantalones y ${c}$ pares de zapatillas. ¿De cuántas formas puede vestirse con una prenda de cada tipo?",
                    f"${a}\\cdot{b}\\cdot{c}={R(a * b * c)}$")
        return (f"Sofía puede vestirse con una polera y un pantalón (tiene ${a}$ y ${b}$) o con uno de sus ${v}$ vestidos; en ambos casos elige uno de sus ${c}$ pares de zapatos. ¿Cuántas tenidas distintas puede formar?",
                f"$({a}\\cdot{b}+{v})\\cdot{c}={R((a * b + v) * c)}$")

    def rutas(d, r):
        m, n = r.randint(2, 5), r.randint(2, 5)
        if d == "B":
            return f"De la ciudad A a la B hay ${m}$ caminos y de la B a la C hay ${n}$. ¿Cuántas rutas hay de A a C pasando por B?", f"${m}\\cdot{n}={R(m * n)}$"
        k = r.randint(1, 3)
        if d == "M":
            return (f"De A a B hay ${m}$ caminos, de B a C hay ${n}$ y además hay ${k}$ caminos directos de A a C. ¿Cuántas rutas hay de A a C?",
                    f"${m}\\cdot{n}+{k}={R(m * n + k)}$")
        return (f"De A a B hay ${m}$ caminos y de B a C hay ${n}$. ¿Cuántos viajes de ida y vuelta A–C–A hay si no se puede volver por ningún camino usado en la ida?",
                f"Ida: ${m * n}$; vuelta: $({n}-1)({m}-1)={(n - 1) * (m - 1)}$; total ${R(m * n * (n - 1) * (m - 1))}$")

    def numeros(d, r):
        dig = sorted(r.sample(range(1, 10), r.randint(4, 6)))
        n = len(dig)
        txt = ", ".join(f"${x}$" for x in dig[:-1]) + f" y ${dig[-1]}$"
        if d == "B":
            return f"¿Cuántos números de dos cifras se pueden formar con los dígitos {txt}, si se pueden repetir?", f"${n}\\cdot{n}={R(n * n)}$"
        if d == "M":
            return f"¿Cuántos números de tres cifras distintas se pueden formar con los dígitos {txt}?", f"${n}\\cdot{n - 1}\\cdot{n - 2}={R(n * (n - 1) * (n - 2))}$"
        pares = sum(1 for x in dig if x % 2 == 0)
        if pares == 0:
            return None
        return (f"¿Cuántos números pares de tres cifras distintas se pueden formar con los dígitos {txt}?",
                f"Última cifra par (${pares}$ opciones), luego ${n - 1}$ y ${n - 2}$: ${pares}\\cdot{n - 1}\\cdot{n - 2}={R(pares * (n - 1) * (n - 2))}$")

    def compuestos(d, r):
        if d == "B":
            ev = r.choice([("cara y un número par", Q(1, 4)), ("sello y un $6$", Q(1, 12)), ("cara y un número mayor que $2$", Q(1, 3)), ("sello y un número primo", Q(1, 4))])
            return f"Se lanzan una moneda y un dado. Cuenta los casos y calcula la probabilidad de obtener {ev[0]}.", f"${R(FR(ev[1]))}$"
        s = r.randint(3, 11)
        k = 6 - abs(7 - s)
        if d == "M":
            return f"Se lanzan dos dados. Con una tabla de $6\\times6$, calcula la probabilidad de que la suma sea ${s}$.", f"${k}$ casos de $36$: ${R(FR(Q(k, 36)))}$"
        a = r.randint(4, 9)
        kk = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j >= a)
        return f"Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea al menos ${a}$?", f"${kk}$ casos de $36$: ${R(FR(Q(kk, 36)))}$"

    def listas(d, r):
        A = r.sample(["A", "B", "C", "D"], {"B": 2, "M": 3, "A": 3}[d])
        B = r.sample(["1", "2", "3"], {"B": 2, "M": 2, "A": 3}[d])
        pares = ", ".join(f"{a}{b}" for a in sorted(A) for b in sorted(B))
        return (f"Escribe todos los códigos formados por una letra de $\\{{{','.join(sorted(A))}\\}}$ seguida de un número de $\\{{{','.join(sorted(B))}\\}}$. ¿Cuántos son?",
                f"{pares}: ${R(len(A) * len(B))}$ códigos")

    return [S("03", "Claves y patentes", "practica", "Multiplica las opciones de cada posición.", patentes),
            S("04", "Formas de vestirse", "problema_rutinario", "Multiplica dentro de cada caso y suma los casos.", vestir),
            S("04", "Rutas entre ciudades", "problema_rutinario", "Multiplica las etapas y suma los caminos alternativos.", rutas),
            S("06", "Números con dígitos dados", "practica", "Empieza por la posición con restricción.", numeros),
            S("05", "Probabilidad contando casos", "practica", "Cuenta los casos favorables en la tabla de resultados.", compuestos),
            S("01", "Listar todos los casos", "representacion", "Escribe los casos de forma ordenada.", listas, cols=1, cols_sol=1)]


# ============================================================ 2M-EST-COMB
def comb2():
    def factoriales(d, r):
        n = r.randint(5, 12)
        if d == "B":
            k = r.randint(1, 3)
            return f"Simplifica $\\dfrac{{{n}!}}{{{n - k}!}}$.", f"${'\\cdot'.join(str(n - i) for i in range(k))}={R(f_(n) // f_(n - k))}$"
        if d == "M":
            k = r.randint(2, 4)
            return f"Calcula $\\dfrac{{{n}!}}{{{k}!\\,{n - k}!}}$.", f"${R(C(n, k))}$"
        m = r.choice([10, 12, 15, 20, 25, 30])
        ceros = sum(m // 5 ** i for i in range(1, 4))
        return f"¿En cuántos ceros termina ${m}!$? Explica.", f"Cada cero viene de un factor $5\\cdot2$; hay ${ceros}$ factores $5$: ${R(ceros)}$ ceros."

    def anagramas(d, r):
        w = r.choice(["AMOR", "LIBRO", "MESA", "PLUMA", "CIELO", "NUBE", "GATO", "TIGRE"])
        n = len(w)
        voc = sum(1 for c in w if c in "AEIOU")
        if d == "B":
            return f"¿Cuántos ordenamientos distintos tienen las letras de {w}?", f"${n}!={R(f_(n))}$"
        if d == "M":
            return f"¿Cuántos ordenamientos de las letras de {w} empiezan con vocal?", f"${voc}\\cdot{n - 1}!={R(voc * f_(n - 1))}$"
        return (f"¿Cuántos ordenamientos de las letras de {w} tienen todas las vocales juntas?",
                f"Bloque de vocales: $({n - voc}+1)!\\cdot{voc}!={R(f_(n - voc + 1) * f_(voc))}$")

    def digitos_rep(d, r):
        ms = r.choice([(2, 2, 1), (3, 1, 1), (2, 1, 1), (2, 2, 2), (3, 2, 1), (4, 1, 1)])
        n = sum(ms)
        dig = ["1", "2", "3"]
        txt = ", ".join(f"${x}$" * 1 for x, k in zip(dig, ms) for _ in range(k))
        tot = f_(n) // math.prod(f_(k) for k in ms)
        if d in "BM":
            return (f"¿Cuántos números distintos de ${n}$ cifras se forman usando todos los dígitos {txt}?",
                    f"$\\dfrac{{{n}!}}{{{'\\cdot'.join(f'{k}!' for k in ms)}}}={R(tot)}$")
        par = f_(n - 1) // math.prod(f_(k - (1 if x == '2' else 0)) for x, k in zip(dig, ms))
        return (f"¿Cuántos números distintos de ${n}$ cifras, que terminen en $2$, se forman usando todos los dígitos {txt}?",
                f"Se fija un $2$ al final y se ordenan las otras ${n - 1}$: ${R(par)}$")

    def var_cond(d, r):
        n = r.randint(6, 10)
        if d == "B":
            return f"En una carrera de ${n}$ caballos, ¿de cuántas formas pueden llegar los dos primeros?", f"${n}\\cdot{n - 1}={R(n * (n - 1))}$"
        if d == "M":
            return (f"Un club de ${n}$ socios elige presidente, vicepresidente y tesorero. ¿De cuántas formas, si Ana debe ser la presidenta?",
                    f"Quedan $V^{{{n - 1}}}_2={R((n - 1) * (n - 2))}$")
        return (f"Un club de ${n}$ socios elige presidente, vicepresidente y tesorero. ¿De cuántas formas, si Ana y Beto no pueden estar juntos en la directiva?",
                f"Total ${P(n, 3)}$ menos las que los tienen a ambos ($3\\cdot2\\cdot{n - 2}={6 * (n - 2)}$): ${R(P(n, 3) - 6 * (n - 2))}$")

    def comb_geom(d, r):
        n = r.randint(5, 15)
        if d == "B":
            return f"En una reunión de ${n}$ personas, todas se saludan con un apretón de manos una vez. ¿Cuántos saludos hay?", f"$\\dbinom{{{n}}}{{2}}={R(C(n, 2))}$"
        if d == "M":
            return f"¿Cuántas diagonales tiene un polígono de ${n}$ lados?", f"$\\dbinom{{{n}}}{{2}}-{n}={R(C(n, 2) - n)}$"
        return f"¿Cuántos triángulos se pueden formar con ${n}$ puntos de una circunferencia como vértices?", f"$\\dbinom{{{n}}}{{3}}={R(C(n, 3))}$"

    def comites(d, r):
        n, k = r.randint(8, 14), r.randint(3, 5)
        if d == "B":
            return f"¿De cuántas formas se puede elegir un equipo de ${k}$ personas entre ${n}$?", f"$\\dbinom{{{n}}}{{{k}}}={R(C(n, k))}$"
        if d == "M":
            return (f"De ${n}$ personas se elige un equipo de ${k}$. ¿De cuántas formas, si Pedro debe estar en el equipo? ¿Y si no puede estar?",
                    f"Con Pedro: $\\dbinom{{{n - 1}}}{{{k - 1}}}={R(C(n - 1, k - 1))}$; sin Pedro: $\\dbinom{{{n - 1}}}{{{k}}}={R(C(n - 1, k))}$")
        return (f"De ${n}$ personas se elige un equipo de ${k}$ con un capitán entre ellos. ¿De cuántas formas se puede hacer?",
                f"$\\dbinom{{{n}}}{{{k}}}\\cdot{k}={R(C(n, k) * k)}$")

    def prob_cartas(d, r):
        k = {"B": 1, "M": 2, "A": 3}[d]
        palo = r.choice(["corazones", "tréboles", "diamantes", "picas"])
        if k == 1:
            return f"Se saca una carta de un naipe inglés. ¿Cuál es la probabilidad de que sea de {palo}?", f"$\\dfrac{{13}}{{52}}={R(FR(Q(1, 4)))}$"
        p = Q(C(13, k), C(52, k))
        return (f"Se sacan ${k}$ cartas al azar de un naipe inglés. ¿Cuál es la probabilidad de que todas sean de {palo}?",
                f"$\\dfrac{{\\binom{{13}}{{{k}}}}}{{\\binom{{52}}{{{k}}}}}=\\dfrac{{{C(13, k)}}}{{{C(52, k)}}}={R(FR(p))}$")

    return [S("01", "Simplificar factoriales", "practica", "Corta el factorial menor.", factoriales),
            S("02", "Ordenar letras", "practica", "Usa $n!$ y fija las posiciones con restricción.", anagramas),
            S("03", "Números con cifras repetidas", "practica", "Divide por los factoriales de las repeticiones.", digitos_rep),
            S("04", "Cargos con restricciones", "problema_rutinario", "Fija lo obligatorio o resta los casos prohibidos.", var_cond),
            S("05", "Combinaciones en geometría y saludos", "problema_rutinario", "Cuenta pares o tríos sin orden.", comb_geom),
            S("05", "Equipos con condiciones", "problema_rutinario", "Incluye o excluye a la persona y cuenta el resto.", comites),
            S("07", "Probabilidad con naipes", "problema_rutinario", "Divide las combinaciones favorables por las posibles.", prob_cartas)]


# ============================================================ 2M-EST-VAD
def vad():
    def tetra(d, r):
        s = r.randint(2, 8)
        k = 4 - abs(5 - s)
        if d == "B":
            return "Se lanzan dos dados de $4$ caras (del $1$ al $4$) y $X$ es la suma. ¿Cuál es el recorrido de $X$?", f"${R('\\{2,3,4,5,6,7,8\\}')}$"
        if d == "M":
            return f"Se lanzan dos dados de $4$ caras y $X$ es la suma. Calcula $P(X={s})$.", f"${k}$ casos de $16$: ${R(FR(Q(k, 16)))}$"
        E = 5
        return "Se lanzan dos dados de $4$ caras y $X$ es la suma. Calcula $E(X)$ sin construir la tabla completa. Explica.", f"Cada dado tiene media $2{{,}}5$: $E(X)={R(E)}$"

    def rifa(d, r):
        n = r.choice([100, 200, 500, 1000])
        c = r.choice([500, 1000, 2000])
        pr = r.choice([20000, 50000, 100000, 300000])
        if d == "B":
            return f"En una rifa se venden ${N(n)}$ números y hay un premio. Si compras un número, ¿cuál es la probabilidad de ganar?", f"${R(FR(Q(1, n)))}$"
        E = Q(pr, n) - c
        if d == "M":
            return (f"En una rifa de ${N(n)}$ números, cada uno cuesta $\\${N(c)}$ y el premio es $\\${N(pr)}$. Calcula la ganancia esperada de quien compra un número.",
                    f"$E=\\dfrac{{{N(pr)}}}{{{N(n)}}}-{N(c)}={R(N(E))}$")
        return (f"En una rifa de ${N(n)}$ números con un premio de $\\${N(pr)}$, ¿cuánto debería costar cada número para que el juego sea justo? ¿Cuánto gana el organizador si cobra $\\${N(c)}$?",
                f"Justo: $\\${R(N(Q(pr, n)))}$; el organizador gana ${N(n)}\\cdot{N(c)}-{N(pr)}={R(N(n * c - pr))}$")

    def de_F(d, r):
        k = 4
        D = r.choice([10, 20])
        cortes = sorted(r.sample(range(1, D), k - 1))
        Fs = [Q(c, D) for c in cortes] + [Q(1)]
        xs = list(range(k))
        i = r.randrange(1, k)
        tab = ", ".join(f"$F({x})={FR(F).replace('dfrac', 'frac')}$" for x, F in zip(xs, Fs))
        if d == "B":
            return f"La función de distribución de $X$ es {tab}. Calcula $P(X\\le{xs[i - 1]})$.", f"${R(FR(Fs[i - 1]))}$"
        if d == "M":
            return f"La función de distribución de $X$ es {tab}. Calcula $P(X={xs[i]})$.", f"$F({xs[i]})-F({xs[i - 1]})={R(FR(Fs[i] - Fs[i - 1]))}$"
        return (f"La función de distribución de $X$ es {tab}. Calcula $P(X>{xs[i - 1]})$ y $E(X)$.",
                f"$1-F({xs[i - 1]})={R(FR(1 - Fs[i - 1]))}$; $E(X)={R(FR(sum(x * (Fs[j] - (Fs[j - 1] if j else 0)) for j, x in enumerate(xs))))}$")

    def dos_valores(d, r):
        a, b = sorted(r.sample(range(-5, 11), 2))
        p = Q(r.randint(1, 9), 10)
        E = a * p + b * (1 - p)
        V = p * (1 - p) * (b - a) ** 2
        if d == "B":
            return f"$X$ vale ${a}$ con probabilidad ${N(p)}$ y ${b}$ con probabilidad ${N(1 - p)}$. Calcula $E(X)$.", f"${R(N(E))}$"
        if d == "M":
            return f"$X$ vale ${a}$ con probabilidad ${N(p)}$ y ${b}$ con probabilidad ${N(1 - p)}$. Calcula $V(X)$.", f"$E(X)={N(E)}$; $V(X)={R(N(V))}$"
        return (f"$X$ vale ${a}$ con probabilidad $p$ y ${b}$ con probabilidad $1-p$. Si $E(X)={N(E)}$, calcula $p$.",
                f"${a}p+{b}(1-p)={N(E)}$: $p={R(N(p))}$")

    def familias(d, r):
        n = {"B": 2, "M": 3, "A": 4}[d]
        k = r.randint(0, n)
        if d == "B":
            return f"En familias de ${n}$ hijos, $X$ es la cantidad de hijas (con igual probabilidad de niño o niña). ¿Cuál es el recorrido de $X$ y $P(X={k})$?", f"$\\{{0,\\ldots,{n}\\}}$; ${R(FR(Q(C(n, k), 2 ** n)))}$"
        return (f"En familias de ${n}$ hijos, $X$ es la cantidad de hijas. Construye la función de probabilidad de $X$.",
                ", ".join(f"$P(X={j})={FR(Q(C(n, j), 2 ** n))}$" for j in range(n + 1)))

    def juego(d, r):
        g = r.choice([2, 3, 4, 5])
        c = r.choice([1, 2])
        if d == "B":
            return (f"En un juego se lanza un dado: si sale $6$ ganas ${g}$ fichas y si no, pierdes ${c}$. ¿Cuál es el recorrido de la ganancia $X$?", f"$\\{{-{c},{g}\\}}$")
        E = Q(g, 6) - Q(5 * c, 6)
        if d == "M":
            return (f"En un juego se lanza un dado: si sale $6$ ganas ${g}$ fichas y si no, pierdes ${c}$. Calcula la ganancia esperada.", f"$\\dfrac{{{g}}}{{6}}-\\dfrac{{{5 * c}}}{{6}}={R(FR(E))}$")
        return (f"En un juego se lanza un dado: si sale $6$ ganas $g$ fichas y si no, pierdes ${c}$. ¿Qué valor de $g$ hace que el juego sea justo?", f"$\\dfrac{{g}}{{6}}=\\dfrac{{{5 * c}}}{{6}}$: $g={R(5 * c)}$")

    return [S("01", "Dados de cuatro caras", "practica", "Cuenta los casos en la tabla de $4\\times4$.", tetra),
            S("04", "Rifas y ganancia esperada", "problema_rutinario", "Compara el premio esperado con el costo.", rifa),
            S("03", "De la función de distribución a la de probabilidad", "practica", "Resta valores consecutivos de $F$.", de_F),
            S("05", "Variables con dos valores", "practica", "Usa las fórmulas de $E$ y $V$.", dos_valores),
            S("02", "Hijas en una familia", "representacion", "Cuenta los casos de cada valor.", familias),
            S("06", "Juegos justos", "problema_rutinario", "Iguala la ganancia esperada a $0$.", juego)]


# ============================================================ 4M-EST-BIN
def bino():
    def prueba(d, r):
        n = {"B": r.randint(3, 4), "M": r.randint(5, 8), "A": r.randint(8, 12)}[d]
        alt = r.choice([2, 4, 5])
        p = Q(1, alt)
        k = r.randint(1, max(1, n // 2))
        if d == "A":
            v = sum(C(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))
            return (f"Una prueba tiene ${n}$ preguntas de ${alt}$ alternativas y se responde al azar. ¿Cuál es la probabilidad de acertar al menos ${k}$?",
                    f"$1-\\sum_{{j=0}}^{{{k - 1}}}P(X=j)\\approx{R(N(v, 4))}$")
        v = C(n, k) * p ** k * (1 - p) ** (n - k)
        return (f"Una prueba tiene ${n}$ preguntas de ${alt}$ alternativas y se responde al azar. ¿Cuál es la probabilidad de acertar exactamente ${k}$?",
                f"$\\dbinom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}\\left({FR(1 - p)}\\right)^{{{n - k}}}\\approx{R(N(v, 4))}$")

    def lote(d, r):
        n = r.choice([5, 8, 10, 12])
        p = Q(r.choice([2, 5, 10]), 100)
        k = {"B": 0, "M": 1, "A": 2}[d]
        v = sum(C(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k + 1))
        txt = "ningún artículo defectuoso" if k == 0 else f"a lo más ${k}$ defectuosos"
        return (f"El ${N(100 * p)}\\%$ de los artículos de una fábrica es defectuoso. Se revisa una muestra de ${n}$ y el lote se acepta si hay {txt}. ¿Cuál es la probabilidad de aceptar el lote?",
                f"$P(X\\le{k})\\approx{R(N(v, 4))}$")

    def parametros(d, r):
        p = r.choice([Q(1, 5), Q(1, 4), Q(1, 2), Q(2, 5), Q(3, 10), Q(1, 10)])
        n = r.choice([20, 40, 50, 80, 100])
        E, V = n * p, n * p * (1 - p)
        if d == "B":
            return f"Si $X\\sim B({n};\\,{N(p)})$, calcula $E(X)$ y $V(X)$.", f"$E={R(N(E))}$, $V={R(N(V))}$"
        if d == "M":
            return f"Una binomial tiene $n={n}$ y $E(X)={N(E)}$. Calcula $p$ y $V(X)$.", f"$p={R(N(p))}$; $V={R(N(V))}$"
        return f"Una binomial tiene $E(X)={N(E)}$ y $V(X)={N(V)}$. Calcula $n$ y $p$.", f"$1-p=\\dfrac{{V}}{{E}}={N(1 - p)}$: $p={R(N(p))}$, $n={R(n)}$"

    def pascal(d, r):
        n = r.randint(4, 8)
        if d == "B":
            return f"¿Cuánto suman los números de la fila ${n}$ del triángulo de Pascal?", f"$2^{{{n}}}={R(2 ** n)}$"
        k = r.randint(1, n - 1)
        if d == "M":
            return f"¿Cuál es el coeficiente de $a^{{{n - k}}}b^{{{k}}}$ en el desarrollo de $(a+b)^{{{n}}}$?", f"$\\dbinom{{{n}}}{{{k}}}={R(C(n, k))}$"
        return (f"¿Cuál es el coeficiente de $x^{{{k}}}$ en el desarrollo de $(x+2)^{{{n}}}$?", f"$\\dbinom{{{n}}}{{{k}}}\\cdot2^{{{n - k}}}={R(C(n, k) * 2 ** (n - k))}$")

    def moda(d, r):
        n = r.randint(5, 12)
        p = r.choice([Q(1, 4), Q(1, 3), Q(1, 2), Q(2, 3), Q(3, 4), Q(1, 5)])
        ps = [C(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)]
        mo = max(range(n + 1), key=lambda k: ps[k])
        if d in "BM":
            return (f"Si $X\\sim B({n};\\,{FR(p)})$, ¿cuál es el valor más probable de $X$? Compara con $E(X)$.", f"Moda ${R(mo)}$; $E(X)={N(n * p)}$")
        return (f"Si $X\\sim B({n};\\,{FR(p)})$, ¿es más probable obtener ${mo}$ o ${mo + 1 if mo < n else mo - 1}$ éxitos? Calcula ambas.",
                f"$P(X={mo})\\approx{N(ps[mo], 4)}$ y $P(X={mo + 1 if mo < n else mo - 1})\\approx{N(ps[mo + 1 if mo < n else mo - 1], 4)}$: más probable ${R(mo)}$.")

    return [S("03", "Pruebas respondidas al azar", "problema_rutinario", "Identifica $n$ y $p=\\frac{1}{\\text{alternativas}}$.", prueba),
            S("04", "Control de calidad", "problema_rutinario", "Suma las probabilidades hasta el máximo de defectuosos permitido.", lote),
            S("05", "Parámetros de la binomial", "numero_que_falta", "Usa $E=np$ y $V=npq$.", parametros),
            S("02", "Triángulo de Pascal y binomio", "practica", "Usa $\\binom{n}{k}$ como coeficiente.", pascal),
            S("06", "Valor más probable", "practica", "Compara las probabilidades vecinas.", moda)]


# ============================================================ 4M-EST-NORM
CTX = [("la estatura de los estudiantes", "cm", 165, 8), ("el puntaje de una prueba", "puntos", 500, 100), ("la duración de unas baterías", "horas", 40, 4),
       ("la masa de unos paquetes", "g", 1000, 10), ("el tiempo de traslado", "min", 45, 10), ("la nota de un curso", "", 5, Q(1, 2))]


def norm():
    def inversa(d, r):
        var, u, mu, s = r.choice(CTX)
        z, pct = r.choice([(Q(128, 100), 90), (Q(164, 100), 95), (Q(233, 100), 99), (Q(84, 100), 80), (Q(-128, 100), 10), (Q(-164, 100), 5)])
        x = mu + z * s
        if d == "B":
            return (f"Si $P(Z\\le{N(z)})\\approx{N(Q(pct, 100))}$, ¿qué puntaje $z$ deja el ${pct}\\%$ de los datos por debajo?", f"$z={R(N(z))}$")
        return (f"{var[0].upper() + var[1:]} es $N({N(mu)};\\,{N(s)})$. ¿Bajo qué valor está el ${pct}\\%$ de los datos? Usa $P(Z\\le{N(z)})\\approx{N(Q(pct, 100))}$.",
                f"$x={N(mu)}+{N(z)}\\cdot{N(s)}={R(N(x))}$ {u}")

    def comparar_z(d, r):
        m1, s1, m2, s2 = r.choice([(60, 10, 500, 100), (5, Q(1, 2), 70, 8), (40, 5, 120, 15)])
        x1 = m1 + Q(r.randint(-10, 20), 10) * s1
        x2 = m2 + Q(r.randint(-10, 20), 10) * s2
        z1, z2 = (x1 - m1) / s1, (x2 - m2) / s2
        if z1 == z2:
            return None
        if d == "B":
            return f"Ana obtuvo ${N(x1)}$ en una prueba con media ${N(m1)}$ y desviación ${N(s1)}$. ¿Cuál es su puntaje $z$?", f"$z={R(N(z1))}$"
        return (f"Ana obtuvo ${N(x1)}$ en una prueba ($\\mu={N(m1)}$, $\\sigma={N(s1)}$) y Beto ${N(x2)}$ en otra ($\\mu={N(m2)}$, $\\sigma={N(s2)}$). ¿Quién tuvo un mejor desempeño relativo?",
                f"$z_A={N(z1)}$, $z_B={N(z2)}$: {R('Ana' if z1 > z2 else 'Beto')}.")

    def entre(d, r):
        var, u, mu, s = r.choice(CTX)
        z1, z2 = sorted(r.sample([Q(-2), Q(-15, 10), Q(-1), Q(-5, 10), Q(5, 10), Q(1), Q(15, 10), Q(2)], 2))
        p1, p2 = round(phi(float(z1)), 4), round(phi(float(z2)), 4)
        a, b = mu + z1 * s, mu + z2 * s
        return (f"{var[0].upper() + var[1:]} es $N({N(mu)};\\,{N(s)})$. Calcula la probabilidad de un valor entre ${N(a)}$ y ${N(b)}$. Usa $P(Z\\le{N(z1)})={dz(p1)}$ y $P(Z\\le{N(z2)})={dz(p2)}$.",
                f"$z$ entre ${N(z1)}$ y ${N(z2)}$: ${dz(p2)}-{dz(p1)}={R(dz(p2 - p1))}$")

    def tamano(d, r):
        s = r.choice([5, 8, 10, 12, 15, 20])
        e = r.choice([1, 2, Q(5, 2), 4, 5])
        z = r.choice([Q(196, 100), Q(258, 100), Q(164, 100)])
        n = math.ceil((z * s / e) ** 2)
        if d == "B":
            return f"Con $\\sigma={s}$ y $n=100$, ¿cuánto vale $\\dfrac{{\\sigma}}{{\\sqrt n}}$?", f"$\\dfrac{{{s}}}{{10}}={R(N(Q(s, 10)))}$"
        return (f"Se quiere estimar una media con un error máximo de ${N(e)}$, con $\\sigma={s}$ y $z={N(z)}$. ¿Qué tamaño de muestra mínimo se necesita?",
                f"$n\\ge\\left(\\dfrac{{z\\sigma}}{{E}}\\right)^2={N((z * s / e) ** 2, 2)}$: $n={R(n)}$")

    def regla2(d, r):
        var, u, mu, s = r.choice(CTX)
        casos = [("menor que", mu - s, "16\\%"), ("mayor que", mu + 2 * s, "2{,}5\\%"), ("menor que", mu + s, "84\\%"), ("mayor que", mu - 2 * s, "97{,}5\\%"),
                 ("entre", (mu - 2 * s, mu + s), "81{,}5\\%"), ("entre", (mu, mu + 2 * s), "47{,}5\\%"), ("mayor que", mu + 3 * s, "0{,}15\\%")]
        c = r.choice(casos[:4] if d == "B" else casos)
        txt = f"entre ${N(c[1][0])}$ y ${N(c[1][1])}$" if c[0] == "entre" else f"{c[0]} ${N(c[1])}$"
        return (f"{var[0].upper() + var[1:]} es $N({N(mu)};\\,{N(s)})$. Con la regla $68$-$95$-$99{{,}}7$, ¿qué porcentaje de los valores es {txt} {u}?", f"${R(c[2])}$")

    def uniforme(d, r):
        a, b = sorted(r.sample(range(0, 21), 2))
        if b - a < 4:
            return None
        c = r.randint(a + 1, b - 1)
        if d == "B":
            return f"$X$ es uniforme entre ${a}$ y ${b}$. ¿Cuánto vale su densidad?", f"$f(x)=\\dfrac{{1}}{{{b - a}}}$: ${R(FR(Q(1, b - a)))}$"
        if d == "M":
            return f"$X$ es uniforme entre ${a}$ y ${b}$. Calcula $P(X>{c})$.", f"$\\dfrac{{{b}-{c}}}{{{b - a}}}={R(FR(Q(b - c, b - a)))}$"
        return f"$X$ es uniforme entre ${a}$ y ${b}$. Calcula su media y la probabilidad de que esté a menos de $1$ de la media.", f"$\\mu={R(N(Q(a + b, 2)))}$; $P={R(FR(Q(2, b - a)))}$"

    return [S("08", "Valores que dejan un porcentaje", "problema_rutinario", "Despeja $x=\\mu+z\\sigma$.", inversa),
            S("05", "Comparar con puntajes z", "problema_rutinario", "Estandariza cada valor y compara.", comparar_z),
            S("05", "Probabilidad entre dos valores", "practica", "Resta las probabilidades acumuladas.", entre),
            S("07", "Tamaño de la muestra", "problema_rutinario", "Usa $n\\ge\\left(\\frac{z\\sigma}{E}\\right)^2$.", tamano),
            S("03", "Más casos de la regla empírica", "practica", "Divide los porcentajes por la simetría.", regla2),
            S("01", "Distribución uniforme continua", "practica", "La probabilidad es el área del rectángulo.", uniforme)]


EXTRA = {"8B-EST-COMB": comb8, "2M-EST-COMB": comb2, "2M-EST-VAD": vad, "4M-EST-BIN": bino, "4M-EST-NORM": norm}
