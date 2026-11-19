"""datos_items.py · Amplía los ítems de Datos y Azar (selección múltiple y verdadero o falso) con plantillas.

Cada plantilla calcula la alternativa correcta y tres distractores, cada uno con el error que lo produce, a partir
de datos al azar (semilla fija). Los ítems agregados llevan "origen": "generado"; si se vuelve a ejecutar, primero
quita los que agregó (es idempotente). Va después de las fábricas est_*.py.

Uso (desde la raíz):  python3 herramientas/fabricas/datos_items.py [7B-EST-TABL ...]"""
import json
import math
import os
import random
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from est import FR, N, PC, RAIZ, cuartiles, media, mediana, modas, percentil, phi, varianza  # noqa: E402

ORIGEN = "generado"
META = 45                      # ítems nuevos por contenido
PLAN = "BBBBBBBMMMMMMMMMAAAA"   # mezcla 35 / 45 / 20


def m(x):
    return f"${x}$"


def SM(sub, enun, correcta, dist, hab="Resolver problemas"):
    alts = [correcta] + [a for a, _ in dist]
    if len(set(alts)) < 4:
        return None
    return {"tipo": "sm", "sub": sub, "enun": enun, "c": correcta, "d": dist, "hab": hab}


def VF(sub, enun, valor, just, hab="Argumentar"):
    return {"tipo": "vf", "sub": sub, "enun": enun, "v": valor, "j": just, "hab": hab}


def dl(xs):
    return ", ".join(f"${N(x)}$" for x in xs[:-1]) + f" y ${N(xs[-1])}$"


def fr(q):
    return m(FR(q))


def nn(v, k=2):
    return m(N(v, k))


# ============================================================ 7° básico
def g_tabl(d, r):
    t = r.choice({'B': [0,2,3,5], 'M': [1,3,4,6], 'A': [1,4,6]}[d])
    if t == 0:
        var = r.choice([("el color de ojos", "cualitativa"), ("el número de hermanos", "cuantitativa discreta"), ("la estatura", "cuantitativa continua"),
                        ("la comuna donde vive", "cualitativa"), ("el tiempo de traslado", "cuantitativa continua"), ("la cantidad de mascotas", "cuantitativa discreta"),
                        ("el deporte favorito", "cualitativa"), ("la masa corporal", "cuantitativa continua")])
        otras = [x for x in ("cualitativa", "cuantitativa discreta", "cuantitativa continua") if x != var[1]]
        return SM("01", f"La variable «{var[0]}» es:", var[1], [(otras[0], "confunde el tipo de variable"), (otras[1], "confunde discreta y continua"), ("una muestra", "confunde variable con muestra")])
    if t == 1:
        n, p = r.choice([200, 400, 500, 800, 1200]), r.choice([20, 25, 30, 40, 60, 15])
        k = r.choice([20, 40, 50])
        x = Q(p * k, 100)
        if x.denominator != 1:
            return None
        return SM("02", f"En una muestra de ${k}$ estudiantes de un colegio de ${N(n)}$, ${N(x)}$ prefieren el básquetbol. ¿Cuántos estudiantes del colegio se estima que lo prefieren?",
                  m(N(Q(p * n, 100))), [(m(N(x)), "da el dato de la muestra"), (m(N(n - Q(p * n, 100))), "calcula los que no lo prefieren"), (m(f"{p}\\%"), "da el porcentaje")])
    if t == 2:
        fs = [r.randint(2, 12) for _ in range(4)]
        n = sum(fs)
        i = r.randrange(4)
        return SM("03", f"En una tabla, las frecuencias absolutas son {dl(fs)}. La frecuencia relativa del {['primer', 'segundo', 'tercer', 'cuarto'][i]} dato es:",
                  fr(Q(fs[i], n)), [(fr(Q(1, fs[i])), "invierte la fracción"), (fr(Q(fs[i], 100)), "divide por $100$"), (m(fs[i]), "da la frecuencia absoluta")])
    if t == 3:
        fs = [r.randint(2, 10) for _ in range(5)]
        i = r.randint(1, 3)
        F = sum(fs[:i + 1])
        return SM("04", f"Las frecuencias absolutas de una tabla son {dl(fs)}. La frecuencia acumulada del {['primer', 'segundo', 'tercer', 'cuarto'][i]} valor es:",
                  m(F), [(m(fs[i]), "da la absoluta"), (m(sum(fs[i:])), "acumula desde abajo"), (m(sum(fs)), "da el total")])
    if t == 4:
        n = r.choice([20, 24, 30, 36, 40, 60, 72, 90, 120])
        f = r.randint(1, n // 2)
        g = Q(360 * f, n)
        if g.denominator != 1:
            return None
        return SM("06", f"En un gráfico circular de ${n}$ datos, una categoría tiene frecuencia ${f}$. Su sector mide:",
                  m(f"{N(g)}^\\circ"), [(m(f"{f}^\\circ"), "usa la frecuencia como ángulo"), (m(f"{N(Q(100 * f, n), 1)}^\\circ"), "usa el porcentaje como ángulo"),
                                       (m(f"{N(360 - g)}^\\circ"), "calcula el resto del círculo")])
    if t == 5:
        a, b = r.choice([(10, 20), (20, 30), (140, 150), (50, 60), (0, 5)])
        return SM("07", f"La marca de clase del intervalo $[{a},{b})$ de un histograma es:", nn(Q(a + b, 2)),
                  [(m(b - a), "da la amplitud"), (m(a + b), "suma sin dividir"), (m(a), "da el límite inferior")], hab="Representar")
    vf = r.choice([("Un gráfico de líneas es adecuado para mostrar cómo cambia una variable en el tiempo.", True, "Une valores ordenados en el tiempo."),
                   ("Un gráfico circular es adecuado para mostrar la evolución de la temperatura durante una semana.", False, "Para el tiempo se usa un gráfico de líneas."),
                   ("Un histograma representa datos agrupados en intervalos.", True, "Las barras van juntas, una por intervalo."),
                   ("En un gráfico de barras, cortar el eje vertical puede exagerar las diferencias.", True, "Las barras ya no son proporcionales a los valores."),
                   ("La suma de las frecuencias relativas de una tabla es $100$.", False, "Suma $1$; las porcentuales suman $100\\%$."),
                   ("Una muestra es una parte de la población.", True, "Se estudia para estimar la población."),
                   ("La frecuencia acumulada del último valor es igual al total de datos.", True, "Acumula todas las frecuencias.")])
    return VF(r.choice(["05", "08", "09"]) if "barras" in vf[0] or "líneas" in vf[0] or "circular" in vf[0] else r.choice(["01", "03", "04", "07"]), *vf)


def g_mtc(d, r):
    t = r.choice({'B': [0,2,3,6], 'M': [0,1,4,6], 'A': [1,4,5]}[d])
    n = {"B": 5, "M": 6, "A": 7}[d]
    xs = [r.randint(1, 20) for _ in range(n)]
    if t == 0:
        if sum(xs) % n:
            return None
        mu = media(xs)
        return SM("01", f"La media de {dl(xs)} es:", nn(mu), [(nn(mediana(xs)), "calcula la mediana"), (m(sum(xs)), "no divide por $n$"), (nn(Q(sum(xs), n - 1)), "divide por $n-1$")])
    if t == 1:
        return SM("02", f"La mediana de {dl(xs)} es:", nn(mediana(xs)), [(nn(xs[n // 2] if n % 2 else Q(xs[n // 2 - 1] + xs[n // 2], 2)), "no ordena los datos"),
                                                                      (nn(media(xs), 1), "calcula la media"), (m(max(xs) - min(xs)), "calcula el rango")])
    if t == 2:
        xs = xs[:-2] + [xs[0], xs[0]]
        mo, f = modas(xs)
        if len(mo) > 1:
            return None
        return SM("03", f"La moda de {dl(xs)} es:", m(mo[0]), [(m(f), "da la frecuencia de la moda"), (nn(mediana(xs)), "calcula la mediana"), (m(max(xs)), "da el mayor dato")])
    if t == 3:
        return SM("04", f"El rango de {dl(xs)} es:", m(max(xs) - min(xs)), [(m(xs[-1] - xs[0]), "resta el último y el primero sin ordenar"), (m(max(xs)), "da el mayor"), (nn(mediana(xs)), "calcula la mediana")])
    if t == 4:
        vals = sorted(r.sample(range(0, 6), 3))
        fs = [r.randint(1, 6) for _ in vals]
        mu = media(vals, fs)
        return SM("05", f"En una tabla, los valores ${vals[0]}$, ${vals[1]}$ y ${vals[2]}$ tienen frecuencias ${fs[0]}$, ${fs[1]}$ y ${fs[2]}$. La media es:", nn(mu),
                  [(nn(media(vals)), "promedia los valores sin frecuencias"), (nn(media(fs)), "promedia las frecuencias"), (m(sum(v * f for v, f in zip(vals, fs))), "no divide por $n$")])
    if t == 5:
        k = r.choice([60, 80, 100])
        ys = xs[:-1] + [k]
        return SM("06", f"En los datos {dl(ys)}, el ${k}$ es atípico. La medida de tendencia central más representativa es:", "la mediana",
                  [("la media", "no ve que el atípico la desplaza"), ("el rango", "no es de tendencia central"), ("el mayor dato", "elige el atípico")], hab="Argumentar")
    vf = r.choice([("La media siempre es uno de los datos.", False, "Puede no coincidir con ningún dato."),
                   ("Un dato atípico afecta más a la media que a la mediana.", True, "La media usa el valor de todos los datos."),
                   ("Un conjunto de datos puede tener más de una moda.", True, "Si varios valores tienen la frecuencia máxima."),
                   ("Para calcular la mediana hay que ordenar los datos.", True, "Es el valor central de los datos ordenados."),
                   ("Si todos los datos aumentan en $2$, la media aumenta en $2$.", True, "Se suma $2n$ y se divide por $n$."),
                   ("El rango indica el dato más frecuente.", False, "Eso es la moda; el rango es mayor menos menor.")])
    return VF(r.choice(["01", "02", "03", "06"]), *vf)


def g_prob7(d, r):
    t = r.choice({'B': [1,3,5], 'M': [0,2,4,5], 'A': [0,2,4]}[d])
    if t == 0:
        a, b, c = r.randint(1, 8), r.randint(1, 8), r.randint(1, 8)
        tot = a + b + c
        return SM("03", f"Una bolsa tiene ${a}$ fichas rojas, ${b}$ azules y ${c}$ verdes. La probabilidad de sacar una azul es:", fr(Q(b, tot)),
                  [(fr(Q(b, a + c)), "divide por las que no son azules"), (fr(Q(1, 3)), "supone colores equiprobables"), (m(b), "da los casos favorables")])
    if t == 1:
        ev = r.choice([("un número par", 3), ("un número mayor que $4$", 2), ("un múltiplo de $3$", 2), ("un número primo", 3), ("un número menor que $3$", 2)])
        return SM("03", f"Al lanzar un dado, la probabilidad de obtener {ev[0]} es:", fr(Q(ev[1], 6)), [(fr(Q(1, 6)), "cuenta un solo caso favorable"), (fr(Q(6 - ev[1], 6)), "calcula el complemento"), (m(ev[1]), "da los casos favorables")])
    if t == 2:
        n, k = r.choice([20, 40, 50, 80, 100, 200]), r.randint(3, 15)
        return SM("02", f"Se lanzó una chinche ${n}$ veces y cayó de punta ${k}$ veces. La probabilidad experimental de que caiga de punta es:", fr(Q(k, n)),
                  [(fr(Q(n - k, n)), "usa los otros resultados"), (fr(Q(1, 2)), "supone dos resultados equiprobables"), (fr(Q(k, n - k)), "divide por los fracasos")])
    if t == 3:
        p = r.choice([Q(1, 4), Q(2, 5), Q(3, 10), Q(3, 4), Q(1, 5), Q(7, 20)])
        return SM("04", f"La probabilidad ${FR(p)}$ expresada como porcentaje es:", m(PC(100 * p)), [(m(PC(Q(p.numerator))), "escribe el numerador como porcentaje"), (m(PC(100 * (1 - p))), "da el complemento"), (m(N(p, 3)), "escribe el decimal")])
    if t == 4:
        n = r.choice([60, 120, 300, 600])
        return SM("06", f"Se lanza un dado ${n}$ veces. ¿Cuántas veces se espera obtener un $6$?", m(n // 6), [(m(6), "da el número de caras"), (m(n // 2), "supone probabilidad $\\frac12$"), (m(n - n // 6), "calcula los que no son $6$")])
    vf = r.choice([("Si se lanza una moneda muchas veces, la frecuencia relativa de cara se acerca a $\\frac12$.", True, "Es la ley de los grandes números."),
                   ("Una probabilidad puede ser $1{,}5$.", False, "Toda probabilidad está entre $0$ y $1$."),
                   ("Al lanzar dos monedas, el espacio muestral tiene $3$ resultados.", False, "Son $4$: CC, CS, SC, SS."),
                   ("Si un evento es imposible, su probabilidad es $0$.", True, "No tiene casos favorables."),
                   ("Después de tres caras seguidas, es más probable que salga sello.", False, "Cada lanzamiento es independiente."),
                   ("Al lanzar dos dados, la suma $7$ es la más probable.", True, "Tiene $6$ de los $36$ casos.")])
    return VF(r.choice(["01", "02", "05", "07"]), *vf)


# ============================================================ 8° básico
def g_pos(d, r):
    t = r.choice({'B': [2,4,5], 'M': [0,1,3,5], 'A': [0,1,3]}[d])
    n = r.choice([7, 11, 15]) if d == "B" else r.choice([8, 9, 10, 12])
    xs = sorted(r.randint(1, 40) for _ in range(n))
    q1, q2, q3 = cuartiles(xs)
    if t == 0:
        return SM("01", f"En los datos ordenados {dl(xs)}, el primer cuartil $Q_1$ es:", nn(q1), [(nn(q2), "calcula la mediana"), (nn(q3), "calcula $Q_3$"), (nn(Q(xs[0] + xs[-1], 4)), "divide la suma de extremos por $4$")])
    if t == 1:
        return SM("01", f"En los datos ordenados {dl(xs)}, el rango intercuartílico es:", nn(q3 - q1), [(m(xs[-1] - xs[0]), "calcula el rango"), (nn(q3), "da $Q_3$"), (nn(q3 + q1), "suma los cuartiles")])
    if t == 2:
        p = r.choice([10, 20, 30, 40, 60, 70, 80, 90])
        return SM("02", f"Si un puntaje está en el percentil ${p}$, el porcentaje de estudiantes con un puntaje menor o igual es aproximadamente:", m(f"{p}\\%"),
                  [(m(f"{100 - p}\\%"), "da el porcentaje que está sobre"), (m(f"{p / 10:g}\\%".replace(".", "{,}")), "divide por $10$"), (m(p), "da los puntos")], hab="Argumentar")
    if t == 3:
        n2 = r.choice([19, 39, 59, 79, 99])
        k = r.choice([25, 50, 75])
        return SM("03", f"Con ${n2}$ datos ordenados, la posición del percentil ${k}$ según $\\frac{{k(n+1)}}{{100}}$ es:", m(N(Q(k * (n2 + 1), 100))),
                  [(m(N(Q(k * n2, 100), 2)), "usa $n$ en vez de $n+1$"), (m(k), "da el número del percentil"), (m(N(Q(n2 + 1, 2))), "calcula la posición de la mediana")])
    if t == 4:
        return SM("04", f"Un diagrama de cajón tiene mínimo ${N(xs[0])}$, $Q_1={N(q1)}$, $Q_2={N(q2)}$, $Q_3={N(q3)}$ y máximo ${N(xs[-1])}$. ¿Qué porcentaje de los datos está entre ${N(q1)}$ y ${N(q3)}$?",
                  m("50\\%"), [(m("25\\%"), "toma un solo cuarto"), (m("75\\%"), "cuenta desde el mínimo"), (m("100\\%"), "cuenta todos")], hab="Representar")
    vf = r.choice([("La caja de un diagrama de cajón contiene el $50\\%$ central de los datos.", True, "Va de $Q_1$ a $Q_3$."),
                   ("El percentil $50$ es la mediana.", True, "Deja la mitad de los datos bajo él."),
                   ("$Q_3$ siempre es mayor o igual que $Q_1$.", True, "Los cuartiles están ordenados."),
                   ("Si los bigotes de un cajón son largos, los datos están poco dispersos.", False, "Bigotes largos indican datos alejados."),
                   ("Un gráfico con el eje vertical cortado siempre es incorrecto.", False, "Puede usarse, pero debe advertirse porque exagera diferencias."),
                   ("El percentil $90$ deja el $90\\%$ de los datos sobre él.", False, "Deja el $90\\%$ bajo él.")])
    return VF(r.choice(["01", "02", "04", "05", "06"]), *vf)


def g_comb8(d, r):
    t = r.choice({'B': [1,4,5], 'M': [0,2,3,5], 'A': [0,2,3]}[d])
    if t == 0:
        a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
        return SM("03", f"Un menú tiene ${a}$ entradas, ${b}$ platos de fondo y ${c}$ postres. ¿Cuántos menús distintos de tres tiempos se pueden formar?", m(a * b * c),
                  [(m(a + b + c), "suma en vez de multiplicar"), (m(a * b), "olvida los postres"), (m(a * b + c), "mezcla suma y producto")])
    if t == 1:
        a, b = r.randint(3, 9), r.randint(3, 9)
        return SM("04", f"Una biblioteca tiene ${a}$ novelas y ${b}$ cómics distintos. ¿De cuántas formas se puede elegir un solo libro?", m(a + b),
                  [(m(a * b), "multiplica en vez de sumar"), (m(2), "cuenta los tipos"), (m(max(a, b)), "elige el tipo mayor")])
    if t == 2:
        k = r.choice([2, 3, 4])
        return SM("03", f"¿Cuántos códigos de ${k}$ dígitos se pueden formar con los dígitos del $0$ al $9$, si se pueden repetir?", m(N(10 ** k)),
                  [(m(10 * k), "multiplica $10\\cdot{}$" + str(k)), (m(N(math.perm(10, k))), "no permite repetir"), (m(9 ** k), "excluye el $0$")])
    if t == 3:
        n = r.choice([2, 3, 4])
        return SM("05", f"Se lanzan ${n}$ monedas. La probabilidad de obtener solo caras es:", fr(Q(1, 2 ** n)),
                  [(fr(Q(1, 2 * n)), "cuenta $2n$ resultados"), (fr(Q(1, 2)), "considera una moneda"), (fr(Q(n, 2 ** n)), "cuenta $n$ casos favorables")])
    if t == 4:
        a, b = r.choice([(6, 2), (6, 6), (2, 6), (4, 6), (6, 4)])
        return SM("02", f"Un diagrama de árbol para lanzar un objeto de ${a}$ resultados y luego otro de ${b}$ tiene, al final, cuántas ramas:", m(a * b),
                  [(m(a + b), "suma los resultados"), (m(a), "cuenta solo el primer nivel"), (m(2), "cuenta los niveles")], hab="Representar")
    vf = r.choice([("Si una tarea se hace en dos etapas con $m$ y $n$ formas, hay $m\\cdot n$ formas en total.", True, "Es el principio multiplicativo."),
                   ("Si se elige una opción de un grupo o de otro, sin opciones comunes, se suman las cantidades.", True, "Es el principio aditivo."),
                   ("Al lanzar un dado y una moneda hay $8$ resultados posibles.", False, "Son $6\\cdot2=12$."),
                   ("En un diagrama de árbol, cada camino completo es un resultado posible.", True, "Cada camino combina una opción por etapa.")])
    return VF(r.choice(["01", "02", "03", "04"]), *vf)


# ============================================================ 1° medio
def g_prob1(d, r):
    t = r.choice({'B': [0,4,5], 'M': [0,1,2,5], 'A': [1,2,3]}[d])
    if t == 0:
        pa, pb = Q(r.randint(2, 7), 10), Q(r.randint(2, 7), 10)
        pab = Q(r.randint(1, int(min(pa, pb) * 10)), 10)
        if pa + pb - pab > 1:
            return None
        return SM("02", f"Si $P(A)={N(pa)}$, $P(B)={N(pb)}$ y $P(A\\cap B)={N(pab)}$, entonces $P(A\\cup B)$ es:", nn(pa + pb - pab),
                  [(nn(pa + pb), "no resta la intersección"), (nn(pa * pb), "multiplica"), (nn(pa + pb - 2 * pab), "resta dos veces la intersección")])
    if t == 1:
        p = Q(r.choice([1, 1, 2, 3]), r.choice([4, 5, 6, 10]))
        k = r.choice([2, 3])
        return SM("03", f"Un evento tiene probabilidad ${FR(p)}$ en cada intento, de forma independiente. La probabilidad de que ocurra en ${k}$ intentos seguidos es:", fr(p ** k),
                  [(fr(k * p), "suma las probabilidades"), (fr(p), "no repite el factor"), (fr(1 - (1 - p) ** k), "calcula al menos una vez")])
    if t == 2:
        a, b = r.randint(3, 7), r.randint(3, 7)
        tt = a + b
        return SM("04", f"Una caja tiene ${a}$ fichas rojas y ${b}$ azules. Se sacan dos sin reposición. La probabilidad de que ambas sean azules es:", fr(Q(b * (b - 1), tt * (tt - 1))),
                  [(fr(Q(b * b, tt * tt)), "calcula con reposición"), (fr(Q(b, tt)), "considera una sola extracción"), (fr(Q(b * (b - 1), tt * tt)), "no descuenta el total")])
    if t == 3:
        n = r.choice([3, 4, 5])
        k = r.randint(1, n - 1)
        return SM("06", f"En una tabla de Galton de ${n}$ filas, la probabilidad de que la bolita caiga en el casillero ${k}$ es:", fr(Q(math.comb(n, k), 2 ** n)),
                  [(fr(Q(1, n + 1)), "supone casilleros equiprobables"), (fr(Q(1, 2 ** n)), "cuenta un solo camino"), (fr(Q(k, 2 ** n)), "cuenta $k$ caminos")], hab="Modelar")
    if t == 4:
        p = Q(r.choice([1, 2, 3, 4, 6, 7, 8, 9]), 10)
        return SM("01", f"Si $P(A)={N(p)}$, entonces $P(A^c)$ es:", nn(1 - p), [(nn(p), "repite $P(A)$"), (nn(1 + p), "suma $1$"), (m("0"), "piensa que el complemento es imposible")])
    vf = r.choice([("Si $A$ y $B$ son mutuamente excluyentes, $P(A\\cup B)=P(A)+P(B)$.", True, "Su intersección es vacía."),
                   ("Dos eventos independientes son siempre mutuamente excluyentes.", False, "Si son excluyentes y tienen probabilidad positiva, no son independientes."),
                   ("Al extraer con reposición, las extracciones son independientes.", True, "La urna vuelve a ser la misma."),
                   ("En un paseo aleatorio de $4$ pasos, es imposible terminar en la posición $1$.", True, "Con un número par de pasos la posición es par."),
                   ("$P(A\\cup B)$ siempre es mayor o igual que $P(A)$.", True, "$A$ está contenido en $A\\cup B$.")])
    return VF(r.choice(["01", "02", "03", "06"]), *vf)


def g_dos(d, r):
    t = r.choice({'B': [0,3,4], 'M': [1,2,4], 'A': [1,2,3]}[d])
    a, b, c, e = (r.randint(5, 30) for _ in range(4))
    T = a + b + c + e
    if t == 0:
        return SM("01", f"En una tabla de doble entrada, la fila «Hombres» tiene ${a}$ y ${b}$, y la fila «Mujeres» tiene ${c}$ y ${e}$. El total de la primera columna es:", m(a + c),
                  [(m(a + b), "suma la fila"), (m(T), "da el total general"), (m(a), "da una celda")], hab="Representar")
    if t == 1:
        return SM("02", f"En una tabla de doble entrada, de los ${a + b}$ hombres, ${a}$ prefieren el fútbol, y en total hay ${T}$ personas. El porcentaje de hombres que prefiere el fútbol, respecto de los hombres, es aproximadamente:",
                  m(PC(Q(100 * a, a + b), 1)), [(m(PC(Q(100 * a, T), 1)), "divide por el total general"), (m(PC(Q(100 * b, a + b), 1)), "usa la otra celda"), (m(f"{a}\\%"), "no divide")])
    if t == 2:
        mm, bb, x = r.choice([2, 3, 4, -2, -3]), r.randint(10, 40), r.randint(2, 10)
        if mm < 0:
            bb += 40
        return SM("04", f"La recta de tendencia de una nube de puntos es $y={mm}x+{bb}$. Para $x={x}$ se estima:", m(mm * x + bb),
                  [(m(mm + x + bb), "suma en vez de multiplicar"), (m(mm * (x + bb)), "multiplica todo"), (m(mm * x), "omite el coeficiente de posición")])
    if t == 3:
        rel = r.choice([("la temperatura y la venta de helados", "positiva"), ("los años de un auto y su precio", "negativa"), ("la estatura y la masa", "positiva"),
                        ("las horas de pantalla y las horas de sueño", "negativa"), ("el número de calzado y la nota en Lenguaje", "sin relación")])
        otras = [x for x in ("positiva", "negativa", "sin relación") if x != rel[1]]
        return SM("04", f"La relación esperada en una nube de puntos entre {rel[0]} es:", rel[1], [(otras[0], "interpreta mal la tendencia"), (otras[1], "interpreta mal la tendencia"), ("causal", "confunde relación con causa")], hab="Argumentar")
    vf = r.choice([("Una nube de puntos representa dos variables cuantitativas de cada individuo.", True, "Cada punto es un par $(x,y)$."),
                   ("Si dos variables tienen relación positiva, una causa la otra.", False, "Asociación no implica causalidad."),
                   ("En una tabla de doble entrada, la suma de las celdas interiores es el total general.", True, "Cada individuo está en una sola celda."),
                   ("Para comparar grupos de distinto tamaño conviene usar porcentajes por fila.", True, "Las cantidades dependen del tamaño de cada grupo."),
                   ("Una recta de tendencia permite predecir con seguridad valores muy lejanos a los datos.", False, "Fuera del rango de los datos es poco confiable.")])
    return VF(r.choice(["01", "02", "03", "04", "05"]), *vf)


def g_agru(d, r):
    t = r.choice({'B': [4,5], 'M': [0,1,2,3], 'A': [0,1,3]}[d])
    l0, A = r.choice([(10, 10), (140, 5), (20, 5), (0, 4), (50, 10), (4, 4)])
    k = 5
    lims = [l0 + A * i for i in range(k + 1)]
    fs = [r.randint(2, 6), r.randint(5, 10), r.randint(8, 15), r.randint(4, 9), r.randint(1, 5)]
    n = sum(fs)
    F = [sum(fs[:i + 1]) for i in range(k)]
    tab = "Intervalos " + ", ".join(f"$[{lims[i]},{lims[i + 1]})$" for i in range(k)) + " con frecuencias " + dl(fs)
    if t == 0:
        mc = [Q(lims[i] + lims[i + 1], 2) for i in range(k)]
        mu = sum(x * f for x, f in zip(mc, fs)) / n
        return SM("03", f"{tab}. La media es aproximadamente:", nn(mu, 1), [(nn(sum(mc) / k, 1), "promedia las marcas sin frecuencias"), (nn(Q(n, k), 1), "promedia las frecuencias"),
                                                                           (nn(sum(lims[i] * fs[i] for i in range(k)) / n, 1), "usa los límites inferiores")])
    if t == 1:
        h = Q(n, 2)
        i = next(j for j in range(k) if F[j] >= h)
        return SM("04", f"{tab}. El intervalo mediano es:", m(f"[{lims[i]},{lims[i + 1]})"),
                  [(m(f"[{lims[2]},{lims[3]})") if i != 2 else m(f"[{lims[1]},{lims[2]})"), "elige el central de la lista" if i != 2 else "busca $F_i$ menor que $\\frac n2$"),
                   (m(f"[{lims[0]},{lims[1]})"), "elige el primero"), (m(f"[{lims[4]},{lims[5]})"), "elige el último")])
    if t == 2:
        i = fs.index(max(fs))
        if fs.count(max(fs)) > 1:
            return None
        return SM("04", f"{tab}. El intervalo modal es:", m(f"[{lims[i]},{lims[i + 1]})"),
                  [(m(f"[{lims[(i + 1) % k]},{lims[(i + 1) % k + 1]})"), "toma el siguiente"), (m(f"[{lims[(i + 2) % k]},{lims[(i + 2) % k + 1]})"), "no compara frecuencias"), (m(max(fs)), "da la frecuencia")])
    if t == 3:
        K_, kk = r.choice([(4, 1), (4, 3), (10, 9), (100, 90), (100, 20)])
        return SM("05", f"Con $n={n}$ datos agrupados, la posición de ${'Q' if K_ == 4 else 'D' if K_ == 10 else 'P'}_{{{kk}}}$ según $k\\cdot\\frac{{n}}{{K}}$ es:", nn(Q(kk * n, K_)),
                  [(nn(Q(kk * (n + 1), K_)), "usa $n+1$ como con datos sueltos"), (m(kk), "da el número de la medida"), (nn(Q(n, K_)), "olvida multiplicar por $k$")])
    if t == 4:
        i = r.randint(1, 4)
        return SM("06", f"{tab}. En la ojiva, el valor en ${lims[i]}$ es:", m(F[i - 1]), [(m(fs[i - 1]), "da la frecuencia absoluta"), (m(F[i]), "toma la acumulada siguiente"), (m(n - F[i - 1]), "cuenta los mayores")], hab="Representar")
    vf = r.choice([("La amplitud de $[20,25)$ es $5$.", True, "$25-20=5$."),
                   ("El dato $25$ pertenece al intervalo $[20,25)$.", False, "El paréntesis lo excluye."),
                   ("Si un histograma tiene cola a la derecha, la media es mayor que la mediana.", True, "Los valores altos arrastran la media."),
                   ("La media de datos agrupados es exactamente la de los datos originales.", False, "Es una aproximación con las marcas de clase."),
                   ("La ojiva nunca baja.", True, "Representa frecuencias acumuladas.")])
    return VF(r.choice(["01", "03", "06"]), *vf)


# ============================================================ 2° medio
def g_comb2(d, r):
    t = r.choice({'B': [0,1,6], 'M': [2,3,4,6], 'A': [2,4,5]}[d])
    n = r.randint(5, 10)
    k = r.randint(2, 4)
    f = math.factorial
    if t == 0:
        return SM("01", f"El valor de $\\dfrac{{{n}!}}{{{n - 2}!}}$ es:", m(n * (n - 1)), [(m(N(Q(n, n - 2), 2)), "divide los números"), (m(2), "resta los números"), (m(n), "cancela mal")])
    if t == 1:
        return SM("02", f"¿De cuántas formas se pueden ordenar ${n}$ personas en una fila?", m(N(f(n))), [(m(n * n), "calcula $n^2$"), (m(sum(range(1, n + 1))), "suma de $1$ a $n$"), (m(N(f(n - 1))), "ordena en círculo")])
    if t == 2:
        w = r.choice([("CASA", 12, 24), ("PAPA", 6, 24), ("OSO", 3, 6), ("ANA", 3, 6), ("COCO", 6, 24), ("RARO", 12, 24), ("SALSA", 30, 120), ("PERRO", 60, 120)])
        return SM("03", f"¿Cuántas palabras distintas se forman con todas las letras de {w[0]}?", m(w[1]), [(m(w[2]), "no considera letras repetidas"), (m(len(w[0])), "cuenta las letras"), (m(w[1] * 2), "divide por un solo factorial")])
    if t == 3:
        return SM("04", f"En un concurso de ${n}$ participantes se premia al 1.° y al 2.° lugar. ¿De cuántas formas?", m(n * (n - 1)),
                  [(m(math.comb(n, 2)), "no considera el orden"), (m(n * n), "permite repetir"), (m(2 * n), "suma los lugares")])
    if t == 4:
        return SM("05", f"¿De cuántas formas se pueden elegir ${k}$ personas de un grupo de ${n}$ para una comisión?", m(math.comb(n, k)),
                  [(m(N(math.perm(n, k))), "considera el orden"), (m(n * k), "multiplica"), (m(n ** k), "permite repetir")])
    if t == 5:
        h, mu, kk = r.randint(3, 6), r.randint(3, 6), 2
        return SM("07", f"De ${h}$ hombres y ${mu}$ mujeres se eligen $2$ al azar. La probabilidad de que ambos sean hombres es:", fr(Q(math.comb(h, 2), math.comb(h + mu, 2))),
                  [(fr(Q(h * h, (h + mu) ** 2)), "calcula con reposición"), (fr(Q(h, h + mu)), "considera una sola elección"), (fr(Q(math.comb(h, 2), (h + mu) ** 2)), "usa un total con orden y repetición")], hab="Modelar")
    vf = r.choice([("$0!=1$.", True, "Es la definición."), ("$\\dbinom{n}{k}=\\dbinom{n}{n-k}$.", True, "Elegir los que entran equivale a elegir los que quedan."),
                   ("En una combinación importa el orden.", False, "En la combinación no importa; en la variación sí."),
                   ("$V^n_k$ es siempre mayor o igual que $C^n_k$.", True, "$V^n_k=k!\\cdot C^n_k$."),
                   ("$(n+1)!=(n+1)\\cdot n!$.", True, "Por la definición de factorial.")])
    return VF(r.choice(["01", "04", "05", "06"]), *vf)


def dist(r, k):
    D = r.choice([8, 10, 12, 20])
    c = sorted(r.sample(range(1, D), k - 1))
    return [Q(b - a, D) for a, b in zip([0] + c, c + [D])]


def g_vad(d, r):
    t = r.choice({'B': [1,4,5], 'M': [0,2,5], 'A': [0,2,3]}[d])
    x0 = r.choice([0, 1])
    xs = list(range(x0, x0 + r.choice([3, 4])))
    ps = dist(r, len(xs))
    tab = "$X$ toma " + dl(xs) + " con probabilidades " + ", ".join(fr(p) for p in ps)
    E = sum(x * p for x, p in zip(xs, ps))
    if t == 0:
        return SM("04", f"Si {tab}, entonces $E(X)$ es:", fr(E), [(fr(Q(sum(xs), len(xs))), "promedia los valores sin probabilidades"), (fr(sum(ps)), "suma las probabilidades"), (fr(E + 1), "suma mal")])
    if t == 1:
        i = r.randrange(len(xs))
        return SM("02", f"Una función de probabilidad tiene $P(X=x)$: " + ", ".join(("$p$" if j == i else fr(p)) for j, p in enumerate(ps)) + ". El valor de $p$ es:", fr(ps[i]),
                  [(fr(1 - ps[i]), "suma las conocidas"), (fr(Q(1, len(xs))), "supone valores equiprobables"), (m(1), "piensa que cualquier valor sirve")])
    if t == 2:
        j = r.randrange(len(xs) - 1)
        return SM("03", f"Si {tab}, entonces $F({xs[j]})=P(X\\le{xs[j]})$ es:", fr(sum(ps[:j + 1])),
                  [(fr(ps[j]), "da $P(X={})$".format(xs[j])), (fr(1 - sum(ps[:j + 1])), "calcula $P(X>{})$".format(xs[j])), (fr(sum(ps[:j + 2])), "acumula un valor de más")])
    if t == 3:
        E2 = sum(x * x * p for x, p in zip(xs, ps))
        return SM("05", f"Si $E(X)={N(E, 3)}$ y $E(X^2)={N(E2, 3)}$, entonces $V(X)$ es:", nn(E2 - E * E, 3),
                  [(nn(E2 - E, 3), "resta $E(X)$ sin elevar"), (nn(E2 + E * E, 3), "suma"), (nn(E * E, 3), "da $E(X)^2$")])
    if t == 4:
        n = r.choice([2, 3, 4, 5])
        return SM("01", f"Se lanzan ${n}$ monedas y $X$ es el número de sellos. La cantidad de valores del recorrido de $X$ es:", m(n + 1),
                  [(m(n), "olvida el $0$"), (m(2 ** n), "cuenta el espacio muestral"), (m(2), "cuenta cara y sello")])
    vf = r.choice([("En una función de probabilidad, la suma de las probabilidades es $1$.", True, "Cubre todo el recorrido."),
                   ("El valor esperado siempre es un valor del recorrido.", False, "Al lanzar un dado es $3{,}5$."),
                   ("La función de distribución es decreciente.", False, "Es creciente: acumula probabilidades."),
                   ("Un juego es justo si la ganancia esperada es $0$.", True, "A la larga no se gana ni se pierde."),
                   ("La varianza de una variable aleatoria puede ser negativa.", False, "Es un promedio de cuadrados.")])
    return VF(r.choice(["02", "03", "04", "05", "06"]), *vf)


# ============================================================ 3° medio
def g_disp(d, r):
    t = r.choice({'B': [2,5,6], 'M': [0,1,3,6], 'A': [1,3,4]}[d])
    n = 5
    for _ in range(50):
        xs = [r.randint(2, 15) for _ in range(n)]
        if sum(xs) % n == 0 and len(set(xs)) > 2:
            break
    else:
        return None
    mu, V = media(xs), varianza(xs)
    if t == 0:
        DM = sum(abs(x - mu) for x in xs) / n
        return SM("02", f"La desviación media de {dl(xs)} (media ${N(mu)}$) es:", nn(DM), [(m(0), "no usa valor absoluto"), (nn(V), "calcula la varianza"), (m(N(sum(abs(x - mu) for x in xs))), "no divide por $n$")])
    if t == 1:
        return SM("03", f"La varianza de {dl(xs)} (media ${N(mu)}$) es:", nn(V), [(nn(math.sqrt(V)), "calcula la desviación estándar"), (nn(V * n), "no divide por $n$"),
                                                                                 (nn(sum(abs(x - mu) for x in xs) / n), "calcula la desviación media")])
    if t == 2:
        v = r.choice([4, 9, 16, 25, Q(49, 4), Q(9, 4), 36, Q(1, 4)])
        return SM("04", f"Si la varianza es ${N(v)}$, la desviación estándar es:", nn(math.sqrt(v)), [(nn(v * v), "eleva al cuadrado"), (nn(Q(v) / 2), "divide por $2$"), (nn(v), "repite la varianza")])
    if t == 3:
        mu2, s = r.choice([(50, 5), (40, 8), (80, 4), (25, 5), (60, 12), (200, 30)])
        return SM("06", f"Un conjunto tiene media ${mu2}$ y desviación estándar ${s}$. Su coeficiente de variación es:", m(PC(Q(100 * s, mu2), 1)),
                  [(m(PC(Q(100 * mu2, s), 1)), "divide la media por la desviación"), (m(PC(Q(s, mu2), 3)), "no multiplica por $100$"), (m(PC(mu2 - s)), "resta")])
    if t == 4:
        k = r.choice([2, 3, 5])
        return SM("03", f"La varianza de un conjunto es ${N(V)}$. Si cada dato se multiplica por ${k}$, la nueva varianza es:", nn(V * k * k),
                  [(nn(V * k), "multiplica por $k$"), (nn(V), "cree que no cambia"), (nn(V + k), "suma $k$")])
    if t == 5:
        a, b = sorted(r.sample([1, 2, 3, 5, 8, 10], 2))
        return SM("07", f"Dos máquinas tienen la misma media; la A con $\\sigma={a}$ y la B con $\\sigma={b}$. La más regular es:", "la máquina A",
                  [("la máquina B", "elige la de mayor dispersión"), ("ambas por igual", "ignora la dispersión"), ("no se puede saber", "cree que falta la media")], hab="Argumentar")
    vf = r.choice([("Si todos los datos son iguales, la varianza es $0$.", True, "No hay desviaciones."),
                   ("Sumar $5$ a cada dato aumenta la desviación estándar en $5$.", False, "No cambia: las distancias a la media se mantienen."),
                   ("El rango intercuartílico es resistente a datos atípicos.", True, "Solo usa $Q_1$ y $Q_3$."),
                   ("La desviación estándar tiene la misma unidad que los datos.", True, "Es la raíz de la varianza."),
                   ("El coeficiente de variación permite comparar variables con distinta unidad.", True, "No tiene unidad.")])
    return VF(r.choice(["01", "03", "04", "06"]), *vf)


def g_cond(d, r):
    t = r.choice({'B': [1,4,5], 'M': [0,2,5], 'A': [0,2,3]}[d])
    if t == 0:
        a, b, c, e = (r.randint(5, 30) for _ in range(4))
        return SM("01", f"En una tabla, de ${a + b}$ fumadores ${a}$ están enfermos, y de ${c + e}$ no fumadores ${c}$ están enfermos. La probabilidad de estar enfermo dado que fuma es:",
                  fr(Q(a, a + b)), [(fr(Q(a, a + c)), "calcula $P(\\text{fuma}\\mid\\text{enfermo})$"), (fr(Q(a, a + b + c + e)), "divide por el total"), (fr(Q(c, c + e)), "usa los no fumadores")])
    if t == 1:
        pb = Q(r.randint(4, 8), 10)
        pab = Q(r.randint(1, int(pb * 10) - 1), 10)
        return SM("02", f"Si $P(B)={N(pb)}$ y $P(A\\cap B)={N(pab)}$, entonces $P(A\\mid B)$ es:", fr(pab / pb),
                  [(nn(pab * pb), "multiplica"), (fr(pb / pab), "divide al revés"), (nn(pb - pab), "resta")])
    if t == 2:
        a, b = r.randint(3, 7), r.randint(3, 7)
        tt = a + b
        return SM("03", f"Una urna tiene ${a}$ blancas y ${b}$ negras. Se sacan dos sin reposición. $P(N_2\\mid B_1)$ es:", fr(Q(b, tt - 1)),
                  [(fr(Q(b, tt)), "no descuenta la primera"), (fr(Q(a * b, tt * (tt - 1))), "calcula la intersección"), (fr(Q(b - 1, tt - 1)), "descuenta una negra")], hab="Representar")
    if t == 3:
        c1 = r.choice([(60, 40), (70, 30), (50, 50), (80, 20)])
        d1 = (r.randint(1, 5), r.randint(3, 9))
        pt = Q(c1[0] * d1[0] + c1[1] * d1[1], 10000)
        return SM("05", f"La máquina A produce el ${c1[0]}\\%$ con ${d1[0]}\\%$ de defectuosos y la B el ${c1[1]}\\%$ con ${d1[1]}\\%$. La probabilidad de que un artículo sea defectuoso es:",
                  nn(pt, 4), [(nn(Q(d1[0] + d1[1], 100), 4), "suma los porcentajes de defectuosos"), (nn(Q(d1[0] + d1[1], 200), 4), "promedia sin ponderar"), (nn(Q(c1[0] * d1[0], 10000), 4), "considera un solo camino")], hab="Modelar")
    if t == 4:
        pa, pb = Q(r.randint(2, 8), 10), Q(r.randint(2, 8), 10)
        return SM("04", f"Si $A$ y $B$ son independientes, con $P(A)={N(pa)}$ y $P(B)={N(pb)}$, entonces $P(A\\cap B)$ es:", nn(pa * pb),
                  [(nn(pa + pb), "suma"), (m(0), "confunde independientes con excluyentes"), (nn(pa), "da $P(A\\mid B)$")])
    vf = r.choice([("En general, $P(A\\mid B)=P(B\\mid A)$.", False, "Se divide por totales distintos."),
                   ("Si $A$ y $B$ son independientes, $P(A\\mid B)=P(A)$.", True, "Saber $B$ no cambia la probabilidad de $A$."),
                   ("Un test con alta precisión garantiza que un positivo esté enfermo.", False, "Si la enfermedad es rara, muchos positivos son falsos."),
                   ("$P(A\\cap B)=P(A)\\cdot P(B\\mid A)$.", True, "Es la regla multiplicativa."),
                   ("El teorema de Bayes permite calcular la probabilidad de una causa dado su efecto.", True, "Invierte la condición.")])
    return VF(r.choice(["01", "02", "04", "06", "07"]), *vf)


# ============================================================ 4° medio
def g_bin(d, r):
    t = r.choice({'B': [1,4,5], 'M': [0,2,5], 'A': [0,3]}[d])
    n = r.randint(3, 6)
    p = r.choice([Q(1, 2), Q(1, 4), Q(1, 5), Q(3, 4), Q(2, 5), Q(1, 10)])
    k = r.randint(1, n - 1)
    if t == 0:
        v = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
        return SM("03", f"Si $X\\sim B({n};\\,{N(p)})$, entonces $P(X={k})$ es aproximadamente:", nn(v, 4),
                  [(nn(p ** k * (1 - p) ** (n - k), 4), "olvida el coeficiente binomial"), (nn(p ** k, 4), "olvida los fracasos"), (nn(Q(k, n), 4), "divide $k$ por $n$")], hab="Modelar")
    if t == 1:
        return SM("02", f"El valor de $\\dbinom{{{n + 2}}}{{{k}}}$ es:", m(math.comb(n + 2, k)), [(m(math.perm(n + 2, k)), "calcula la variación"), (m((n + 2) * k), "multiplica"), (m(n + 2 - k), "resta")])
    if t == 2:
        nn_ = r.choice([20, 50, 100, 200, 400])
        return SM("05", f"Si $X\\sim B({nn_};\\,{N(p)})$, entonces $E(X)$ es:", nn(nn_ * p), [(nn(nn_ * p * (1 - p)), "calcula la varianza"), (nn(p), "olvida $n$"), (nn(nn_ * (1 - p)), "usa $q$")])
    if t == 3:
        v = 1 - (1 - p) ** n
        return SM("04", f"Si $X\\sim B({n};\\,{N(p)})$, entonces $P(X\\ge1)$ es aproximadamente:", nn(v, 4),
                  [(nn((1 - p) ** n, 4), "calcula $P(X=0)$"), (nn(min(Q(1), n * p), 4), "suma $p$ $n$ veces"), (nn(p ** n, 4), "calcula $P(X=n)$")])
    if t == 4:
        return SM("01", f"Para una variable de Bernoulli con $p={N(p)}$, $V(X)$ es:", nn(p * (1 - p), 4), [(nn(p, 4), "da $E(X)$"), (nn(1 - p, 4), "da $q$"), (nn(p * p, 4), "calcula $p^2$")])
    vf = r.choice([("El gráfico de $B(n;\\,0{,}5)$ es simétrico.", True, "Éxito y fracaso tienen igual probabilidad."),
                   ("Contar bolitas rojas al extraer sin reposición es una binomial.", False, "Sin reposición $p$ cambia en cada extracción."),
                   ("En una binomial, $V(X)=np(1-p)$.", True, "Es $npq$."),
                   ("Si $p<0{,}5$, el gráfico de la binomial tiene cola a la izquierda.", False, "Tiene cola a la derecha."),
                   ("La suma de la fila $n$ del triángulo de Pascal es $2^n$.", True, "Cuenta todos los subconjuntos de $n$ elementos.")])
    return VF(r.choice(["01", "02", "05", "06"]), *vf)


def g_norm(d, r):
    t = r.choice({'B': [0,1,6], 'M': [1,2,3,6], 'A': [3,4,5]}[d])
    mu, s = r.choice([(165, 8), (500, 100), (40, 4), (1000, 10), (45, 10), (70, 5), (28, 3)])
    if t == 0:
        k = r.choice([1, 2, 3])
        pct = {1: "68\\%", 2: "95\\%", 3: "99{,}7\\%"}[k]
        return SM("03", f"Si $X\\sim N({N(mu)};\\,{N(s)})$, aproximadamente el ${pct}$ de los datos está entre:", m(f"{N(mu - k * s)}\\text{{ y }}{N(mu + k * s)}"),
                  [(m(f"{N(mu - s)}\\text{{ y }}{N(mu + s)}") if k != 1 else m(f"{N(mu - 2 * s)}\\text{{ y }}{N(mu + 2 * s)}"), "usa otra cantidad de desviaciones"),
                   (m(f"{N(mu)}\\text{{ y }}{N(mu + k * s)}"), "toma solo un lado"), (m(f"{N(mu - k)}\\text{{ y }}{N(mu + k)}"), "suma $k$ sin multiplicar por $\\sigma$")])
    if t == 1:
        z = r.choice([Q(5, 10), Q(1), Q(15, 10), Q(2), Q(-1), Q(-15, 10), Q(12, 10)])
        x = mu + z * s
        return SM("05", f"Si $X\\sim N({N(mu)};\\,{N(s)})$, el puntaje $z$ de $x={N(x)}$ es:", nn(z), [(nn(-z), "resta al revés"), (nn(x / s), "divide $x$ por $\\sigma$"), (nn(x - mu), "no divide por $\\sigma$")])
    if t == 2:
        z = r.choice([0.5, 1.0, 1.5, 2.0, 1.2, 0.8])
        pz = round(phi(z), 4)
        return SM("04", f"Si $P(Z\\le{N(z)})={N(pz, 4)}$, entonces $P(Z>{N(z)})$ es:", nn(1 - pz, 4),
                  [(nn(pz, 4), "no usa el complemento"), (nn(2 * pz - 1, 4), "calcula el intervalo central"), (nn(-pz, 4), "cambia el signo")])
    if t == 3:
        z = r.choice([0.5, 1.0, 1.5, 2.0, 1.2])
        pz = round(phi(z), 4)
        return SM("04", f"Si $P(Z\\le{N(z)})={N(pz, 4)}$, entonces $P(-{N(z)}\\le Z\\le{N(z)})$ es:", nn(2 * pz - 1, 4),
                  [(nn(pz, 4), "toma solo un lado"), (nn(1 - pz, 4), "calcula una cola"), (nn(2 * pz, 4), "no resta $1$")])
    if t == 4:
        n = r.choice([100, 400, 900, 2500])
        p = r.choice([Q(1, 2), Q(1, 5), Q(1, 10)])
        return SM("06", f"La normal que aproxima a $B({n};\\,{N(p)})$ tiene media y desviación:", m(f"{N(n * p)}\\text{{ y }}{N(math.sqrt(n * p * (1 - p)))}"),
                  [(m(f"{N(n * p)}\\text{{ y }}{N(n * p * (1 - p))}"), "usa la varianza como desviación"), (m(f"{N(p)}\\text{{ y }}{N(1 - p)}"), "copia $p$ y $q$"), (m("0\\text{ y }1"), "usa la normal estándar")])
    if t == 5:
        nn_ = r.choice([25, 36, 64, 100, 144])
        zc = r.choice([Q(164, 100), Q(196, 100), Q(258, 100)])
        e = zc * s / math.isqrt(nn_)
        return SM("07", f"Con $\\sigma={N(s)}$, $n={nn_}$ y $z={N(zc)}$, el error del intervalo de confianza $z\\cdot\\frac{{\\sigma}}{{\\sqrt n}}$ es:", nn(e),
                  [(nn(zc * s), "no divide por $\\sqrt n$"), (nn(zc * s / nn_, 3), "divide por $n$"), (nn(Q(s) / math.isqrt(nn_)), "olvida $z$")], hab="Modelar")
    vf = r.choice([("En una variable continua, $P(X=a)=0$.", True, "Un punto no tiene área."),
                   ("La curva normal es simétrica respecto de la media.", True, "Por eso media, mediana y moda coinciden."),
                   ("Al aumentar el nivel de confianza, el intervalo se hace más angosto.", False, "Aumenta $z$ y el intervalo se ensancha."),
                   ("Si se cuadruplica el tamaño de la muestra, el error del intervalo se reduce a la mitad.", True, "El error es proporcional a $\\frac{1}{\\sqrt n}$."),
                   ("Una normal con mayor $\\sigma$ es más alta y angosta.", False, "Es más baja y ancha."),
                   ("$B(10;\\,0{,}1)$ se aproxima bien con una normal.", False, "$np=1<5$.")])
    return VF(r.choice(["01", "02", "06", "07"]), *vf)


GEN = {"7B-EST-TABL": g_tabl, "7B-EST-MTC": g_mtc, "7B-EST-PROB": g_prob7, "8B-EST-POS": g_pos, "8B-EST-COMB": g_comb8,
       "1M-EST-PROB": g_prob1, "1M-EST-DOS": g_dos, "1M-EST-AGRU": g_agru, "2M-EST-COMB": g_comb2, "2M-EST-VAD": g_vad,
       "3M-EST-DISP": g_disp, "3M-EST-COND": g_cond, "4M-EST-BIN": g_bin, "4M-EST-NORM": g_norm}


def ruta(cod):
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "datos.json"), encoding="utf-8"))
    c = next(x for x in cat["contenidos"] if x["id"] == cod)
    return os.path.join(RAIZ, c["carpeta"], "items.json")


def ampliar(cod):
    p = ruta(cod)
    data = json.load(open(p, encoding="utf-8"))
    post = [i for i in data["items"] if i.get("origen") == "graficos"]  # de datos_graficos_7b.py: vuelven al final
    base = [i for i in data["items"] if i.get("origen") not in (ORIGEN, "graficos")]
    nsm = sum(1 for i in base if i["tipo"] == "seleccion_multiple")
    nvf = sum(1 for i in base if i["tipo"] == "verdadero_falso")
    vistos = {i["enunciado"] for i in base}
    r = random.Random(f"items-{cod}")
    nuevos, intentos, k = [], 0, 0
    nvf_max = META // 4
    cuenta_vf = 0
    while len(nuevos) < META and intentos < 4000:
        intentos += 1
        dif = PLAN[k % len(PLAN)]
        g = GEN[cod](dif, r)
        if not g or g["enun"] in vistos:
            continue
        if g["tipo"] == "vf" and cuenta_vf >= nvf_max:
            continue
        vistos.add(g["enun"])
        k += 1
        sub = f"{cod}-{g['sub']}"
        if g["tipo"] == "sm":
            nsm += 1
            pos = (nsm - 1) % 4
            alts = [a for a, _ in g["d"]]
            errs = [e for _, e in g["d"]]
            alts.insert(pos, g["c"])
            errs.insert(pos, None)
            it = {"id": f"{cod}-SM{nsm:02d}", "subtema": sub, "tipo": "seleccion_multiple", "dificultad": dif, "enunciado": g["enun"],
                  "alternativas": alts, "clave": "ABCD"[pos], "errores": {"ABCD"[i]: e for i, e in enumerate(errs) if e}}
        else:
            nvf += 1
            cuenta_vf += 1
            it = {"id": f"{cod}-VF{nvf:02d}", "subtema": sub, "tipo": "verdadero_falso", "dificultad": dif, "enunciado": g["enun"],
                  "valor": g["v"], "justificacion": g["j"]}
        it.update({"habilidad": g["hab"], "habilidad_verificada": False, "origen": ORIGEN})
        nuevos.append(it)
    data["items"] = base + nuevos + post
    with open(p, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    c = {x: sum(1 for i in nuevos if i["dificultad"] == x) for x in "BMA"}
    print(f"{cod}: +{len(nuevos)} ítems -> {len(data['items'])}  {c}")
    return len(nuevos)


if __name__ == "__main__":
    cods = sys.argv[1:] or list(GEN)
    print("Total agregado:", sum(ampliar(c) for c in cods))
