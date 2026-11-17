"""Datos y Azar 3.º medio (Formación General): medidas de dispersión (3M-EST-DISP) y probabilidad condicional
(3M-EST-COND), ambos del OA 2: tomar decisiones en situaciones de incerteza con medidas de dispersión y probabilidades condicionales.

Fuentes: no hubo ficha del docente de dispersión; la guía se redactó siguiendo el formato de las demás
(«Tipos de gráficos», medidas de tendencia central y de posición). Se usa la varianza poblacional (se divide por n), como en la PAES.
La probabilidad condicional sigue las fichas de probabilidad de 1.º medio y se extiende a probabilidad total y Bayes.
Uso (desde la raíz):  python3 herramientas/fabricas/est_3m.py  y luego  python3 herramientas/figuras_svg.py"""
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_ampliacion import S  # noqa: E402
from amp_geo_util import reg  # noqa: E402
from est import (FR, N, PC, R, arbol, cajon, cuartiles, datos_txt, figm, media, nuevo, puntos, serie, tabla, tabla_frec, varianza)  # noqa: E402
from est_7b import sec  # noqa: E402

CTX_D = [("las notas de", "un estudiante", 3, 7, ""), ("los minutos de atraso de", "un bus", 0, 20, " min"), ("las temperaturas máximas (°C) de", "una semana", 12, 30, " °C"),
         ("los goles por partido de", "un equipo", 0, 6, ""), ("las horas de sueño de", "un grupo de amigos", 5, 10, " h"), ("los puntajes de", "un jugador de básquetbol", 8, 30, " puntos"),
         ("las ventas diarias (miles de \\$) de", "un almacén", 20, 60, ""), ("los tiempos (s) en $100$ m de", "un atleta", 11, 16, " s")]


def datos_enteros(r, n, lo, hi):
    """n datos enteros en [lo, hi] con media entera."""
    for _ in range(200):
        xs = [r.randint(lo, hi) for _ in range(n)]
        if sum(xs) % n == 0 and len(set(xs)) > 2:
            return xs
    return None


def lr(v, k=2):
    return N(v, k)


# ====================================================================================== 3M-EST-DISP
def gens_disp(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def rangos(d, r):
        var, quien, lo, hi, u = r.choice(CTX_D)
        if d == "B":
            xs = [r.randint(lo, hi) for _ in range(r.randint(6, 9))]
            return f"Calcula el rango de {var} {quien}: {datos_txt(xs)}.", f"${max(xs)}-{min(xs)}={R(max(xs) - min(xs))}$"
        n = r.choice([7, 11, 15]) if d == "M" else r.choice([8, 10, 12])
        xs = [r.randint(lo, hi) for _ in range(n)]
        q1, _, q3 = cuartiles(xs)
        if d == "M":
            return (f"Calcula el rango intercuartílico de {var} {quien}: {datos_txt(xs)}.",
                    f"Ordenados: {datos_txt(sorted(xs))}. $Q_1={lr(q1)}$, $Q_3={lr(q3)}$: $RIC={R(lr(q3 - q1))}$")
        ys = xs[:-1] + [hi * 3]
        q1b, _, q3b = cuartiles(ys)
        return (f"En {var} {quien}: {datos_txt(xs)}, el último dato se cambia por ${hi * 3}$ (un error de digitación). ¿Cómo cambian el rango y el rango intercuartílico?",
                f"Rango: de ${max(xs) - min(xs)}$ a ${R(max(ys) - min(ys))}$; RIC: de ${lr(q3 - q1)}$ a ${R(lr(q3b - q1b))}$. El RIC es " + R("resistente a los datos atípicos") + ".")

    def dm(d, r):
        var, quien, lo, hi, u = r.choice(CTX_D)
        n = {"B": 4, "M": 5, "A": 6}[d]
        xs = datos_enteros(r, n, lo, hi)
        if not xs:
            return None
        m = media(xs)
        devs = [abs(x - m) for x in xs]
        DM = sum(devs) / n
        if d == "B":
            return (f"Los datos {datos_txt(xs)} tienen media ${N(m)}$. Calcula la desviación media.",
                    f"$DM=\\dfrac{{{'+'.join(N(v) for v in devs)}}}{{{n}}}={R(N(DM))}$")
        if d == "M":
            return (f"Calcula la media y la desviación media de {var} {quien}: {datos_txt(xs)}.",
                    f"$\\bar x={N(m)}$; $DM=\\dfrac{{{N(sum(devs))}}}{{{n}}}={R(N(DM))}$")
        ys = datos_enteros(r, n, lo, hi)
        if not ys:
            return None
        DM2 = sum(abs(y - media(ys)) for y in ys) / n
        if DM == DM2:
            return None
        return (f"Compara la desviación media de dos grupos. Grupo A: {datos_txt(xs)}. Grupo B: {datos_txt(ys)}. ¿Cuál es más homogéneo?",
                f"$DM_A={N(DM)}$, $DM_B={N(DM2)}$: más homogéneo el {R('grupo A' if DM < DM2 else 'grupo B')}.")

    def var_(d, r):
        var, quien, lo, hi, u = r.choice(CTX_D)
        n = {"B": 4, "M": 5, "A": 6}[d]
        xs = datos_enteros(r, n, lo, hi)
        if not xs:
            return None
        m = media(xs)
        V = varianza(xs)
        sq = [(x - m) ** 2 for x in xs]
        if d == "B":
            return (f"Los datos {datos_txt(xs)} tienen media ${N(m)}$. Calcula la varianza.",
                    f"$\\sigma^2=\\dfrac{{{'+'.join(N(v) for v in sq)}}}{{{n}}}={R(N(V))}$")
        if d == "M":
            t = tabla(["$x_i$", "$x_i-\\bar x$", "$(x_i-\\bar x)^2$"], [[x, N(x - m), N((x - m) ** 2)] for x in xs])
            return (f"Calcula la varianza de {var} {quien}: {datos_txt(xs)}. Organiza el cálculo en una tabla.",
                    f"$\\bar x={N(m)}$\\\\{t}\\\\ $\\sigma^2=\\dfrac{{{N(sum(sq))}}}{{{n}}}={R(N(V))}$")
        k = r.choice([2, 3, 5, 10])
        return (f"La varianza de {datos_txt(xs)} es ${N(V)}$. Sin recalcular, ¿cuál es la varianza si a cada dato se le suma ${k}$? ¿Y si cada dato se multiplica por ${k}$?",
                f"Sumando: ${R(N(V))}$ (no cambia); multiplicando: ${k}^2\\cdot{N(V)}={R(N(V * k * k))}$")

    def desv_(d, r):
        var, quien, lo, hi, u = r.choice(CTX_D)
        if d == "B":
            V = r.choice([4, 9, 16, 25, 36, 49, Q(225, 100), Q(625, 100)])
            return f"La varianza de un conjunto de datos es ${N(V)}$. ¿Cuál es su desviación estándar?", f"$\\sigma=\\sqrt{{{N(V)}}}={R(N(math.sqrt(V)))}$"
        n = 5 if d == "M" else 6
        xs = datos_enteros(r, n, lo, hi)
        if not xs:
            return None
        m, V = media(xs), varianza(xs)
        s = math.sqrt(V)
        if d == "M":
            return (f"Calcula la desviación estándar de {var} {quien}: {datos_txt(xs)}. Aproxima a la centésima.",
                    f"$\\bar x={N(m)}$, $\\sigma^2={N(V)}$, $\\sigma\\approx{R(N(s))}$")
        a, b = m - s, m + s
        k = sum(1 for x in xs if a <= x <= b)
        return (f"Para {var} {quien}: {datos_txt(xs)}, ¿cuántos datos están a menos de una desviación estándar de la media, es decir, en $[\\bar x-\\sigma,\\bar x+\\sigma]$?",
                f"$\\bar x={N(m)}$, $\\sigma\\approx{N(s)}$: intervalo $[{N(a)};{N(b)}]$, ${R(k)}$ datos")

    def tablas_(d, r):
        xs = sorted(r.sample(range(r.choice([0, 1, 2]), 9), r.choice([4, 5])))
        fs = [r.randint(1, 8) for _ in xs]
        n = sum(fs)
        m = media(xs, fs)
        V = varianza(xs, fs)
        t = tabla_frec(xs, fs)
        ctx = r.choice(["el número de hermanos", "la cantidad de mascotas", "el número de libros leídos en el año", "la cantidad de goles por partido"])
        if d == "B":
            return (f"La tabla muestra {ctx} de un grupo. Calcula el rango y la media.\\\\{t}",
                    f"Rango ${R(max(xs) - min(xs))}$; $\\bar x=\\dfrac{{{N(sum(x * f for x, f in zip(xs, fs)))}}}{{{n}}}\\approx{R(N(m))}$")
        if d == "M":
            return (f"La tabla muestra {ctx} de un grupo. Calcula la varianza con $\\sigma^2=\\dfrac{{\\sum f_i(x_i-\\bar x)^2}}{{n}}$.\\\\{t}",
                    f"$\\bar x\\approx{N(m)}$; $\\sigma^2\\approx{R(N(V))}$")
        E2 = media([x * x for x in xs], fs)
        return (f"La tabla muestra {ctx} de un grupo. Calcula la desviación estándar usando $\\sigma^2=\\dfrac{{\\sum f_ix_i^2}}{{n}}-\\bar x^2$.\\\\{t}",
                f"$\\dfrac{{{N(sum(x * x * f for x, f in zip(xs, fs)))}}}{{{n}}}-{N(m, 3)}^2\\approx{N(E2 - m * m)}$: $\\sigma\\approx{R(N(math.sqrt(V)))}$")

    def cv(d, r):
        if d == "B":
            m, s = r.choice([(50, 5), (40, 8), (120, 6), (25, 5), (80, 12), (60, 3)])
            return f"Un conjunto de datos tiene media ${m}$ y desviación estándar ${s}$. Calcula el coeficiente de variación.", f"$CV=\\dfrac{{{s}}}{{{m}}}\\cdot100={R(PC(Q(100 * s, m)))}$"
        if d == "M":
            a = r.choice([("la estatura (cm)", 160, 8), ("la masa (kg)", 60, 9), ("el sueldo (miles de \\$)", 800, 200)])
            b = r.choice([("la nota", 5, Q(8, 10)), ("la edad (años)", 16, 1), ("el tiempo (min)", 30, 9)])
            cva, cvb = Q(a[2], a[1]), Q(b[2], b[1])
            return (f"En un grupo, {a[0]} tiene media ${N(a[1])}$ y desviación ${N(a[2])}$, y {b[0]} tiene media ${N(b[1])}$ y desviación ${N(b[2])}$. ¿Qué variable es relativamente más dispersa?",
                    f"$CV_1={PC(100 * cva, 1)}$, $CV_2={PC(100 * cvb, 1)}$: más dispersa " + R(a[0] if cva > cvb else b[0]) + ".")
        xs = datos_enteros(r, 5, 10, 30)
        ys = [x * 10 for x in datos_enteros(r, 5, 5, 15) or []]
        if not xs or not ys:
            return None
        c1 = math.sqrt(varianza(xs)) / float(media(xs))
        c2 = math.sqrt(varianza(ys)) / float(media(ys))
        return (f"El grupo A tiene los datos {datos_txt(xs)} y el grupo B {datos_txt(ys)}. Compara su dispersión relativa con el coeficiente de variación.",
                f"$CV_A\\approx{PC(100 * c1, 1)}$, $CV_B\\approx{PC(100 * c2, 1)}$: más disperso en términos relativos el {R('grupo A' if c1 > c2 else 'grupo B')}.")

    def decisiones(d, r):
        if d == "B":
            m = r.randint(40, 60)
            s1, s2 = sorted(r.sample([2, 3, 5, 8, 10, 12], 2))
            return (f"Dos máquinas llenan bolsas de ${m}$ g en promedio; la máquina A tiene desviación estándar ${s1}$ g y la B, ${s2}$ g. ¿Cuál es más confiable?",
                    f"La {R('máquina A')}: su llenado varía menos.")
        if d == "M":
            xs = datos_enteros(r, 5, 3, 7)
            ys = datos_enteros(r, 5, 1, 7)
            if not xs or not ys or media(xs) != media(ys) or varianza(xs) == varianza(ys):
                m = r.randint(4, 6)
                xs = [m - 1, m, m, m, m + 1]
                ys = [m - 3, m - 1, m, m + 1, m + 3]
            sa, sb = math.sqrt(varianza(xs)), math.sqrt(varianza(ys))
            return (f"Dos postulantes rindieron $5$ pruebas. A: {datos_txt(xs)}. B: {datos_txt(ys)}. Ambos tienen la misma media. ¿A quién elegirías si buscas un rendimiento estable? Justifica con la desviación estándar.",
                    f"$\\sigma_A\\approx{N(sa)}$, $\\sigma_B\\approx{N(sb)}$: elegiría a {R('A' if sa < sb else 'B')}, que es más regular.")
        lo, hi = r.choice([(20, 30), (15, 25)])
        a = [r.randint(lo, hi) for _ in range(11)]
        b = [r.randint(lo - 8, hi + 8) for _ in range(11)]
        qa, qb = cuartiles(a), cuartiles(b)
        g = cajon([(min(a), *qa, max(a)), (min(b), *qb, max(b))], lo - 10, hi + 10, 5, nombres=["Ruta A", "Ruta B"], titulo="Tiempo (min)")
        return (f"Los diagramas de cajón muestran el tiempo de viaje por dos rutas. Compara su mediana y su RIC. ¿Qué ruta elegirías si necesitas llegar a una hora exacta?\\\\{fig(g)}",
                f"Medianas ${N(qa[1])}$ y ${N(qb[1])}$; RIC ${N(qa[2] - qa[0])}$ y ${N(qb[2] - qb[0])}$: elegiría la ruta " + R("A" if qa[2] - qa[0] <= qb[2] - qb[0] else "B") + ", la de menor dispersión.")

    return dict(rangos=rangos, dm=dm, varianza=var_, desv=desv_, tablas=tablas_, cv=cv, decisiones=decisiones)


def disp():
    COD = "3M-EST-DISP"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Medidas de dispersión", "Medidas de dispersión (OA 2)",
                 "Rango y rango intercuartílico; desviación media; varianza y desviación estándar; coeficiente de variación; decisiones con media y dispersión", "OA 2")
    G = gens_disp(F)
    v = set()
    sec(K, "Rango y rango intercuartílico", s(1), "practica", "El rango es el mayor menos el menor; el RIC es $Q_3-Q_1$.", serie(G["rangos"], "BBBBBMMMMMAAA", 41, v))
    sec(K, "Desviación media", s(2), "practica", "Promedia las distancias de cada dato a la media.", serie(G["dm"], "BBBBBMMMMMAAA", 42, v))
    sec(K, "Varianza", s(3), "practica", "Promedia los cuadrados de las desviaciones respecto de la media.", serie(G["varianza"], "BBBBBMMMMMAAA", 43, v))
    sec(K, "Desviación estándar", s(4), "practica", "Es la raíz cuadrada de la varianza.", serie(G["desv"], "BBBBBMMMMMAAA", 44, v))
    sec(K, "Dispersión en tablas de frecuencia", s(5), "practica", "Multiplica cada desviación al cuadrado por su frecuencia.", serie(G["tablas"], "BBBBMMMMMAAAA", 45, v), hab="Representar")
    L = serie(G["cv"], "BBBBBMMMMAAA", 46, v)
    L += [("A", "¿Por qué no conviene comparar directamente la desviación estándar de la estatura (en cm) con la de la masa (en kg)?", "Porque " + R("tienen unidades y medias distintas") + "; se compara el coeficiente de variación, que no tiene unidad.")]
    sec(K, "Coeficiente de variación y comparación", s(6), "practica", "Divide la desviación estándar por la media y expresa en porcentaje.", L)
    L = serie(G["decisiones"], "BBBBMMMMMAAA", 47, v)
    L += [("A", "Un inversionista compara dos fondos con igual rentabilidad media, pero uno con desviación estándar mucho mayor. ¿Qué representa esa mayor dispersión para él?",
           "Mayor " + R("riesgo") + ": la rentabilidad de un año puede alejarse mucho del promedio.")]
    sec(K, "Decisiones con media y dispersión", s(7), "problema_rutinario", "La media dice dónde se centran los datos; la dispersión, cuánto se puede confiar en ella.", L, hab="Argumentar")

    xs = [4, 6, 7, 9, 9]
    K.bloque(s(1), "Rango y rango intercuartílico",
             "Las \\textbf{medidas de dispersión} indican cuán separados están los datos. El \\textbf{rango} es la diferencia entre el mayor y el menor dato; depende solo de los extremos. El \\textbf{rango intercuartílico} mide la amplitud del $50\\%$ central de los datos y no se ve afectado por datos atípicos.",
             definicion="\\text{Rango}=x_{\\max}-x_{\\min}\\qquad RIC=Q_3-Q_1",
             ejemplos=[("Datos $4$, $6$, $7$, $9$, $9$.", "Rango $9-4=\\ro{5}$."),
                       ("Con $Q_1=5$ y $Q_3=9$.", "$RIC=\\ro{4}$.")],
             ilustracion=F.fila([cajon([(4, 5, 7, 9, 9)], 2, 11, 1, titulo="Datos")]), n_ej=6, cols=1)
    K.bloque(s(2), "Desviación media",
             "La \\textbf{desviación} de un dato es su distancia a la media. La \\textbf{desviación media} es el promedio de los valores absolutos de las desviaciones.",
             definicion="DM=\\dfrac{\\sum|x_i-\\bar x|}{n}",
             ejemplos=[("$4$, $6$, $7$, $9$, $9$ con $\\bar x=7$.", "$DM=\\dfrac{3+1+0+2+2}{5}=\\ro{1{,}6}$."),
                       ("Datos iguales $5$, $5$, $5$.", "$DM=\\ro{0}$: no hay dispersión.")],
             importante=["Sin el valor absoluto, las desviaciones siempre suman $0$."], n_ej=6, cols=1)
    K.bloque(s(3), "Varianza",
             "La \\textbf{varianza} es el promedio de los cuadrados de las desviaciones. Elevar al cuadrado evita que se cancelen y da más peso a los datos lejanos. Su unidad es el cuadrado de la unidad de los datos.",
             definicion="\\sigma^2=\\dfrac{\\sum(x_i-\\bar x)^2}{n}=\\dfrac{\\sum x_i^2}{n}-\\bar x^2",
             ejemplos=[("$4$, $6$, $7$, $9$, $9$.", "$\\sigma^2=\\dfrac{9+1+0+4+4}{5}=\\ro{3{,}6}$."),
                       ("Si se suma $10$ a cada dato.", "La varianza \\ro{no cambia}.")],
             observacion=["Si cada dato se multiplica por $k$, la varianza se multiplica por $k^2$."], n_ej=6, cols=1)
    K.bloque(s(4), "Desviación estándar",
             "La \\textbf{desviación estándar} es la raíz cuadrada de la varianza; tiene la misma unidad que los datos y se interpreta como una distancia típica a la media. En muchas distribuciones, la mayoría de los datos está entre $\\bar x-\\sigma$ y $\\bar x+\\sigma$.",
             definicion="\\sigma=\\sqrt{\\sigma^2}",
             ejemplos=[("$\\sigma^2=3{,}6$.", "$\\sigma\\approx\\ro{1{,}90}$."), ("$\\bar x=7$, $\\sigma\\approx1{,}9$.", "Intervalo $\\ro{[5{,}1;\\ 8{,}9]}$.")],
             ilustracion=F.fila([puntos([4, 6, 7, 9], [1, 1, 1, 2], titulo="Datos")]), n_ej=6, cols=1)
    K.bloque(s(5), "Dispersión en tablas de frecuencia",
             "Si los datos están en una tabla de frecuencias, cada desviación se cuenta tantas veces como su frecuencia.",
             definicion="\\sigma^2=\\dfrac{\\sum f_i(x_i-\\bar x)^2}{n}=\\dfrac{\\sum f_ix_i^2}{n}-\\bar x^2",
             ejemplos=[(f"Hermanos:{tabla_frec([0, 1, 2], [2, 5, 3])}", "$\\bar x=\\dfrac{11}{10}=1{,}1$; $\\sigma^2=\\dfrac{17}{10}-1{,}21=\\ro{0{,}49}$."),
                       ("Desviación estándar.", "$\\sigma=\\ro{0{,}7}$.")], n_ej=6, cols=1)
    K.bloque(s(6), "Coeficiente de variación y comparación",
             "Para comparar la dispersión de variables con distinta unidad o con medias muy diferentes, se usa el \\textbf{coeficiente de variación}: la desviación estándar como porcentaje de la media. A menor $CV$, más homogéneos son los datos.",
             definicion="CV=\\dfrac{\\sigma}{\\bar x}\\cdot100\\%",
             ejemplos=[("Media $50$ y $\\sigma=5$.", "$CV=\\ro{10\\%}$."),
                       ("Estatura: $CV=5\\%$; masa: $CV=15\\%$.", "La masa es \\ro{relativamente más dispersa}.")], n_ej=6, cols=1)
    K.bloque(s(7), "Decisiones con media y dispersión",
             "Para decidir entre opciones con la misma media, se prefiere la de \\textbf{menor dispersión} cuando se busca regularidad o poco riesgo. Los diagramas de cajón permiten comparar a la vez la mediana y la dispersión de dos grupos.",
             definicion="\\text{misma media: menor }\\sigma\\Rightarrow\\text{más regularidad}",
             ejemplos=[("Dos máquinas con media $500$ g y $\\sigma$ de $2$ g y $9$ g.", "Es más confiable la de \\ro{$2$ g}."),
                       ("Dos fondos con igual rentabilidad media.", "El más disperso tiene \\ro{más riesgo}.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "El rango de los datos $3$, $8$, $5$, $12$, $7$ es:", "$9$", [("$4$", "resta los dos primeros datos"), ("$7$", "da la mediana"), ("$12$", "da el mayor dato")])
    K.vf(s(1), "M", "El rango intercuartílico no cambia si el dato mayor se reemplaza por uno mucho más grande.", True, "Solo depende de $Q_1$ y $Q_3$.")
    K.sm(s(2), "M", "Los datos $2$, $4$, $6$, $8$ tienen media $5$. Su desviación media es:", "$2$", [("$0$", "no usa valor absoluto"), ("$5$", "da la media"), ("$8$", "no divide por $n$")])
    K.sm(s(3), "M", "La varianza de $4$, $6$, $7$, $9$, $9$ (media $7$) es:", "$3{,}6$", [("$1{,}6$", "calcula la desviación media"), ("$18$", "no divide por $n$"), ("$1{,}9$", "calcula la desviación estándar")])
    K.sm(s(3), "A", "Si la varianza de un conjunto es $4$ y se multiplica cada dato por $3$, la nueva varianza es:", "$36$", [("$12$", "multiplica por $3$"), ("$4$", "cree que no cambia"), ("$7$", "suma $3$")])
    K.vf(s(3), "M", "Si se suma la misma cantidad a todos los datos, la varianza no cambia.", True, "Las desviaciones respecto de la media se mantienen.")
    K.sm(s(4), "B", "Si la varianza es $2{,}25$, la desviación estándar es:", "$1{,}5$", [("$5{,}0625$", "eleva al cuadrado"), ("$1{,}125$", "divide por $2$"), ("$2{,}25$", "repite la varianza")])
    K.vf(s(4), "B", "La desviación estándar tiene la misma unidad que los datos.", True, "Es la raíz de la varianza, que tiene la unidad al cuadrado.")
    K.sm(s(5), "A", "En una tabla, $\\dfrac{\\sum f_ix_i^2}{n}=17$ y $\\bar x=4$. La varianza es:", "$1$", [("$13$", "resta $\\bar x$ sin elevar"), ("$33$", "suma $\\bar x^2$"), ("$\\sqrt{17}$", "saca raíz a la suma")])
    K.sm(s(6), "M", "Un conjunto tiene media $40$ y desviación estándar $8$. Su coeficiente de variación es:", "$20\\%$", [("$5\\%$", "divide la media por la desviación"), ("$32\\%$", "resta"), ("$320\\%$", "multiplica")])
    K.vf(s(6), "A", "Para comparar la dispersión de la estatura (cm) y de la masa (kg) de un grupo conviene usar el coeficiente de variación.", True, "No tiene unidad y considera la media.")
    K.sm(s(7), "M", "Dos postulantes tienen la misma nota media; A con $\\sigma=0{,}3$ y B con $\\sigma=1{,}2$. Si se busca regularidad, conviene:", "A, por tener menor desviación",
         [("B, por tener mayor desviación", "invierte el criterio"), ("cualquiera, porque la media es igual", "ignora la dispersión"), ("ninguno", "no decide")], hab="Argumentar")
    K.sm(s(7), "A", "En dos diagramas de cajón, la ruta A tiene RIC $3$ min y la B, $12$ min, con medianas parecidas. Para llegar a la hora exacta conviene:", "la ruta A",
         [("la ruta B", "elige la más dispersa"), ("la de mayor rango", "confunde dispersión con ventaja"), ("da lo mismo", "ignora el RIC")], hab="Argumentar")
    K.tp(s(3), "M", "Relaciona cada medida con su fórmula.", [("desviación media", "$\\frac{\\sum|x_i-\\bar x|}{n}$"), ("varianza", "$\\frac{\\sum(x_i-\\bar x)^2}{n}$"), ("coeficiente de variación", "$\\frac{\\sigma}{\\bar x}\\cdot100\\%$")], ["$\\frac{\\sum x_i}{n}$"])
    K.tp(s(1), "B", "Relaciona cada medida con lo que describe.", [("rango", "distancia entre el mayor y el menor dato"), ("rango intercuartílico", "amplitud del $50\\%$ central"), ("desviación estándar", "distancia típica a la media")], ["dato más frecuente"])
    ficha = {"numero": 1, "titulo": "Medidas de dispersión",
             "oa": {"numero": "2", "texto": "Tomar decisiones en situaciones de incerteza que involucren el análisis de datos estadísticos con medidas de dispersión y probabilidades condicionales."},
             "objetivo": "Calcular e interpretar el rango, el rango intercuartílico, la desviación media, la varianza, la desviación estándar y el coeficiente de variación para comparar grupos y tomar decisiones.",
             "indicadores": ["Calculan el rango y el rango intercuartílico.", "Calculan la desviación media.", "Calculan la varianza de datos no agrupados.",
                             "Calculan e interpretan la desviación estándar.", "Calculan la dispersión desde tablas de frecuencia.", "Comparan dispersiones con el coeficiente de variación.",
                             "Toman decisiones considerando la media y la dispersión."],
             "definicion": "$\\sigma^2=\\dfrac{\\sum(x_i-\\bar x)^2}{n}$, $\\sigma=\\sqrt{\\sigma^2}$ y $CV=\\dfrac{\\sigma}{\\bar x}\\cdot100\\%$.",
             "ejemplo": "Los datos $4$, $6$, $7$, $9$, $9$ tienen $\\bar x=7$, $\\sigma^2=3{,}6$ y $\\sigma\\approx1{,}9$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_disp():
    F = reg("3M-EST-DISP")
    G = gens_disp(F)
    return [
        S("01", "Calcular rangos", "practica", "Usa los extremos o los cuartiles.", G["rangos"]),
        S("02", "Calcular la desviación media", "practica", "Promedia las distancias a la media.", G["dm"]),
        S("03", "Calcular la varianza", "practica", "Promedia las desviaciones al cuadrado.", G["varianza"]),
        S("04", "Calcular la desviación estándar", "practica", "Saca la raíz de la varianza.", G["desv"]),
        S("05", "Dispersión desde tablas", "practica", "Pondera por la frecuencia.", G["tablas"]),
        S("06", "Comparar con el coeficiente de variación", "practica", "Calcula $\\frac{\\sigma}{\\bar x}\\cdot100\\%$.", G["cv"]),
        S("07", "Decidir con la dispersión", "problema_rutinario", "Prefiere la opción más regular cuando corresponda.", G["decisiones"]),
    ]


# ====================================================================================== 3M-EST-COND
TABLAS_C = [(("Hombre", "Mujer"), ("Usa lentes", "No usa lentes"), "una persona"),
            (("Fuma", "No fuma"), ("Enfermo", "Sano"), "un paciente"),
            (("Estudió", "No estudió"), ("Aprobó", "Reprobó"), "un estudiante"),
            (("Vacunado", "No vacunado"), ("Se enfermó", "No se enfermó"), "un trabajador"),
            (("Jornada mañana", "Jornada tarde"), ("Usa transporte público", "No lo usa"), "un estudiante")]


def gens_cond(F):
    fig = lambda t: figm(F, t)  # noqa: E731

    def doble(r):
        f, c, quien = r.choice(TABLAS_C)
        M = [[r.randint(5, 40) for _ in c] for _ in f]
        tf = [sum(x) for x in M]
        tc = [M[0][j] + M[1][j] for j in range(2)]
        T = sum(tf)
        t = tabla(["", c[0], c[1], "Total"], [[f[0], *M[0], tf[0]], [f[1], *M[1], tf[1]], ["Total", *tc, T]], linea_total=True)
        return f, c, quien, M, tf, tc, T, t

    def en_tablas(d, r):
        f, c, quien, M, tf, tc, T, t = doble(r)
        i, j = r.randrange(2), r.randrange(2)
        if d == "B":
            return (f"Se elige al azar {quien}. Si se sabe que es del grupo «{f[i]}», ¿cuál es la probabilidad de que sea «{c[j]}»?\\\\{t}",
                    f"$P=\\dfrac{{{M[i][j]}}}{{{tf[i]}}}={R(FR(Q(M[i][j], tf[i])))}$")
        if d == "M":
            return (f"Se elige al azar {quien}. Si se sabe que es «{c[j]}», ¿cuál es la probabilidad de que sea del grupo «{f[i]}»?\\\\{t}",
                    f"$P=\\dfrac{{{M[i][j]}}}{{{tc[j]}}}={R(FR(Q(M[i][j], tc[j])))}$")
        return (f"Con la tabla, compara $P(\\text{{{c[j]}}}\\mid\\text{{{f[0]}}})$ con $P(\\text{{{c[j]}}}\\mid\\text{{{f[1]}}})$. ¿Qué concluyes?\\\\{t}",
                f"${FR(Q(M[0][j], tf[0]))}\\approx{N(Q(M[0][j], tf[0]), 3)}$ y ${FR(Q(M[1][j], tf[1]))}\\approx{N(Q(M[1][j], tf[1]), 3)}$: " +
                R("es más probable en el primer grupo" if Q(M[0][j], tf[0]) > Q(M[1][j], tf[1]) else "es más probable en el segundo grupo") + ".")

    def formula(d, r):
        pb = Q(r.randint(3, 8), 10)
        pab = Q(r.randint(1, int(pb * 10) - 1), 10)
        if d == "B":
            return f"Si $P(B)={N(pb)}$ y $P(A\\cap B)={N(pab)}$, calcula $P(A\\mid B)$.", f"$\\dfrac{{{N(pab)}}}{{{N(pb)}}}={R(FR(pab / pb))}$"
        if d == "M":
            pa_b = pab / pb
            return f"Si $P(B)={N(pb)}$ y $P(A\\mid B)={FR(pa_b)}$, calcula $P(A\\cap B)$.", f"${N(pb)}\\cdot{FR(pa_b)}={R(N(pab))}$"
        ev = r.choice([("la suma es $8$", "al menos un dado es par", Q(3, 36), Q(27, 36)), ("la suma es mayor que $9$", "el primer dado es $6$", Q(3, 36), Q(6, 36)),
                       ("salen dos números iguales", "la suma es par", Q(6, 36), Q(18, 36)), ("la suma es $7$", "el primer dado es $3$", Q(1, 36), Q(6, 36)),
                       ("hay un $5$", "la suma es $8$", Q(2, 36), Q(5, 36))])
        return (f"Se lanzan dos dados. ¿Cuál es la probabilidad de que {ev[0]}, sabiendo que {ev[1]}?",
                f"$\\dfrac{{P(A\\cap B)}}{{P(B)}}=\\dfrac{{{ev[2].numerator * (36 // ev[2].denominator)}/36}}{{{ev[3].numerator * (36 // ev[3].denominator)}/36}}={R(FR(ev[2] / ev[3]))}$")

    def arboles(d, r):
        a, b = r.randint(3, 7), r.randint(3, 7)
        t = a + b
        if d == "B":
            return (f"Una urna tiene ${a}$ bolitas blancas y ${b}$ negras. Se sacan dos sin reposición. ¿Cuál es la probabilidad de que la segunda sea negra, si la primera fue blanca?",
                    f"$P(N_2\\mid B_1)={R(FR(Q(b, t - 1)))}$")
        niv = [[("$B$", f"$\\frac{{{a}}}{{{t}}}$"), ("$N$", f"$\\frac{{{b}}}{{{t}}}$")],
               [[("$B$", f"$\\frac{{{a - 1}}}{{{t - 1}}}$"), ("$N$", f"$\\frac{{{b}}}{{{t - 1}}}$")], [("$B$", f"$\\frac{{{a}}}{{{t - 1}}}$"), ("$N$", f"$\\frac{{{b - 1}}}{{{t - 1}}}$")]]]
        g = arbol(niv, finales=["$BB$", "$BN$", "$NB$", "$NN$"])
        if d == "M":
            return (f"Una urna tiene ${a}$ bolitas blancas ($B$) y ${b}$ negras ($N$). Se sacan dos sin reposición. Con el árbol, calcula $P(B\\cap N)$: primera blanca y segunda negra.\\\\{fig(g)}",
                    f"$\\dfrac{{{a}}}{{{t}}}\\cdot\\dfrac{{{b}}}{{{t - 1}}}={R(FR(Q(a * b, t * (t - 1))))}$")
        pn2 = Q(a * b + b * (b - 1), t * (t - 1))
        return (f"Una urna tiene ${a}$ bolitas blancas y ${b}$ negras. Se sacan dos sin reposición. Si la segunda fue negra, ¿cuál es la probabilidad de que la primera haya sido blanca?\\\\{fig(g)}",
                f"$P(N_2)={FR(pn2)}$; $P(B_1\\mid N_2)=\\dfrac{{{FR(Q(a * b, t * (t - 1)))}}}{{{FR(pn2)}}}={R(FR(Q(a * b, t * (t - 1)) / pn2))}$")

    def independientes(d, r):
        if d == "B":
            pa, pb = Q(r.randint(1, 9), 10), Q(r.randint(1, 9), 10)
            return f"Si $A$ y $B$ son independientes, con $P(A)={N(pa)}$ y $P(B)={N(pb)}$, calcula $P(A\\cap B)$ y $P(A\\mid B)$.", f"$P(A\\cap B)={R(N(pa * pb))}$; $P(A\\mid B)=P(A)={R(N(pa))}$"
        if d == "M":
            pa, pb = Q(r.randint(2, 8), 10), Q(r.randint(2, 8), 10)
            ind = r.random() < 0.5
            pab = pa * pb if ind else pa * pb + Q(r.choice([-1, 1]) * r.randint(1, 4), 100)
            if pab <= 0 or pab > min(pa, pb):
                return None
            return (f"Si $P(A)={N(pa)}$, $P(B)={N(pb)}$ y $P(A\\cap B)={N(pab)}$, ¿son $A$ y $B$ independientes?",
                    f"$P(A)\\cdot P(B)={N(pa * pb)}$" + (f"$=P(A\\cap B)$: {R('sí son independientes')}." if ind else f"$\\ne{N(pab)}$: {R('no son independientes')}."))
        f, c, quien, M, tf, tc, T, t = doble(r)
        if r.random() < 0.5:
            k = r.randint(2, 4)
            a1, b1 = r.randint(3, 12), r.randint(3, 12)
            M = [[a1, b1], [a1 * k, b1 * k]]
            tf = [a1 + b1, k * (a1 + b1)]
            tc = [a1 * (k + 1), b1 * (k + 1)]
            T = sum(tf)
            t = tabla(["", c[0], c[1], "Total"], [[f[0], *M[0], tf[0]], [f[1], *M[1], tf[1]], ["Total", *tc, T]], linea_total=True)
        ind = Q(M[0][0], tf[0]) == Q(tc[0], T)
        return (f"Con la tabla, determina si «{f[0]}» y «{c[0]}» son eventos independientes.\\\\{t}",
                f"$P(\\text{{{c[0]}}}\\mid\\text{{{f[0]}}})={FR(Q(M[0][0], tf[0]))}$ y $P(\\text{{{c[0]}}})={FR(Q(tc[0], T))}$: " + R("son independientes" if ind else "no son independientes") + ".")

    def total(d, r):
        k = 2 if d != "A" else 3
        nombres = ["A", "B", "C"][:k]
        cuota = {2: r.choice([(60, 40), (70, 30), (55, 45), (35, 65)]), 3: r.choice([(50, 30, 20), (40, 35, 25), (45, 35, 20)])}[k]
        defe = [r.choice([1, 2, 3, 4, 5, 6]) for _ in range(k)]
        pt = sum(Q(c, 100) * Q(x, 100) for c, x in zip(cuota, defe))
        txt = ", ".join(f"la máquina {n} produce el ${c}\\%$ con un ${x}\\%$ de defectuosos" for n, c, x in zip(nombres, cuota, defe))
        niv = [[(f"${n}$", f"${N(Q(c, 100))}$") for n, c in zip(nombres, cuota)], [[("$D$", f"${N(Q(x, 100))}$"), ("$\\bar D$", f"${N(Q(100 - x, 100))}$")] for x in defe]]
        g = arbol(niv)
        enun = f"En una fábrica, {txt}. ¿Cuál es la probabilidad de que un artículo elegido al azar sea defectuoso?"
        sol = f"$P(D)={'+'.join(f'{N(Q(c, 100))}\\cdot{N(Q(x, 100))}' for c, x in zip(cuota, defe))}={R(N(pt, 4))}$"
        if d == "M":
            return enun + f"\\\\{fig(g)}", sol
        return enun, sol

    def bayes(d, r):
        cuota = r.choice([(60, 40), (70, 30), (50, 50), (80, 20)])
        defe = (r.randint(1, 5), r.randint(3, 9))
        pt = Q(cuota[0] * defe[0] + cuota[1] * defe[1], 10000)
        pa = Q(cuota[0] * defe[0], 10000) / pt
        if d == "B":
            return (f"Si $P(D)={N(pt, 4)}$ y $P(A\\cap D)={N(Q(cuota[0] * defe[0], 10000), 4)}$, calcula $P(A\\mid D)$.",
                    f"$\\dfrac{{{N(Q(cuota[0] * defe[0], 10000), 4)}}}{{{N(pt, 4)}}}\\approx{R(N(pa, 3))}$")
        if d == "M":
            return (f"La máquina A produce el ${cuota[0]}\\%$ de los artículos con ${defe[0]}\\%$ de defectuosos y la B el ${cuota[1]}\\%$ con ${defe[1]}\\%$. Si un artículo resultó defectuoso, ¿cuál es la probabilidad de que venga de la máquina A?",
                    f"$P(A\\mid D)=\\dfrac{{{N(Q(cuota[0], 100))}\\cdot{N(Q(defe[0], 100))}}}{{{N(pt, 4)}}}\\approx{R(N(pa, 3))}$")
        prev = r.choice([1, 2, 5])
        sens, esp = r.choice([95, 98, 99]), r.choice([90, 95, 97])
        p = Q(prev, 100)
        pp = p * Q(sens, 100) + (1 - p) * Q(100 - esp, 100)
        post = p * Q(sens, 100) / pp
        return (f"Una enfermedad afecta al ${prev}\\%$ de la población. Un test da positivo en el ${sens}\\%$ de los enfermos y en el ${100 - esp}\\%$ de los sanos. Si una persona da positivo, ¿cuál es la probabilidad de que esté enferma?",
                f"$P(E\\mid +)=\\dfrac{{{N(p)}\\cdot{N(Q(sens, 100))}}}{{{N(p)}\\cdot{N(Q(sens, 100))}+{N(1 - p)}\\cdot{N(Q(100 - esp, 100))}}}\\approx{R(PC(100 * post, 1))}$")

    def decisiones(d, r):
        if d == "B":
            a, b = r.randint(60, 90), r.randint(30, 59)
            return (f"El ${a}\\%$ de quienes estudian aprueba y el ${b}\\%$ de quienes no estudian aprueba. Escribe ambas probabilidades condicionales. ¿Conviene estudiar?",
                    f"$P(Ap\\mid E)={N(Q(a, 100))}$, $P(Ap\\mid \\bar E)={N(Q(b, 100))}$: " + R("sí conviene") + ".")
        if d == "M":
            p1, p2 = r.randint(70, 95), r.randint(70, 95)
            if p1 == p2:
                return None
            return (f"El tratamiento A cura al ${p1}\\%$ de los pacientes y el B al ${p2}\\%$, en pacientes con la misma condición. ¿Cuál elegirías y qué información adicional pedirías?",
                    f"El {R('A' if p1 > p2 else 'B')}, con mayor $P(\\text{{cura}}\\mid\\text{{tratamiento}})$; pediría efectos adversos, costo y tamaño de las muestras.")
        return ("Un test detecta el $99\\%$ de los casos de una enfermedad rara (afecta al $1\\%$) y da falso positivo en el $5\\%$ de los sanos. ¿Conviene aplicarlo a toda la población y tratar a todos los positivos?",
                "$P(E\\mid +)\\approx" + R("16{,}7\\%") + "$: la mayoría de los positivos están sanos; conviene " + R("confirmar con un segundo examen") + " antes de tratar.")

    return dict(en_tablas=en_tablas, formula=formula, arboles=arboles, independientes=independientes, total=total, bayes=bayes, decisiones=decisiones)


def cond():
    COD = "3M-EST-COND"
    s = lambda k: f"{COD}-{k:02d}"  # noqa: E731
    K, F = nuevo(COD, "Probabilidad condicional", "Probabilidad condicional (OA 2)",
                 "Probabilidad condicional en tablas y con la fórmula; árboles; independencia; probabilidad total; teorema de Bayes y decisiones", "OA 2")
    G = gens_cond(F)
    v = set()
    sec(K, "Probabilidad condicional en tablas", s(1), "representacion", "Restringe el total a la fila o columna de la condición.", serie(G["en_tablas"], "BBBBBMMMMMAAA", 51, v), hab="Representar")
    sec(K, "Fórmula de la probabilidad condicional", s(2), "practica", "Usa $P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}$.", serie(G["formula"], "BBBBBMMMMMAAA", 52, v))
    sec(K, "Árboles y regla multiplicativa", s(3), "representacion", "En cada rama la probabilidad es condicional a la rama anterior.", serie(G["arboles"], "BBBBMMMMMAAAA", 53, v), hab="Representar")
    sec(K, "Eventos independientes", s(4), "practica", "Son independientes si $P(A\\cap B)=P(A)\\cdot P(B)$.", serie(G["independientes"], "BBBBBMMMMMAAA", 54, v))
    sec(K, "Probabilidad total", s(5), "practica", "Suma las probabilidades de todos los caminos que llevan al evento.", serie(G["total"], "BBBBBMMMMMAAA", 55, v), hab="Modelar")
    sec(K, "Teorema de Bayes", s(6), "problema_rutinario", "Divide el camino favorable por la probabilidad total.", serie(G["bayes"], "BBBBMMMMMAAAA", 56, v), hab="Modelar")
    L = serie(G["decisiones"], "BBBBMMMMMA", 57, v)
    L += [("A", "Una noticia dice: «El $80\\%$ de los accidentados no usaba casco». ¿Es lo mismo que «el $80\\%$ de quienes no usan casco se accidenta»? Explica.",
           R("No") + ": la primera es $P(\\text{sin casco}\\mid\\text{accidente})$ y la segunda, $P(\\text{accidente}\\mid\\text{sin casco})$; son condicionales distintas."),
          ("A", "Explica por qué un test con $99\\%$ de acierto puede producir más falsos positivos que verdaderos positivos.",
           "Si la enfermedad es " + R("muy poco frecuente") + ", los sanos son tantos que su pequeño porcentaje de falsos positivos supera a los enfermos detectados.")]
    sec(K, "Decisiones en situaciones de incerteza", s(7), "problema_rutinario", "Identifica qué condicional se informa y cuál se necesita para decidir.", L, hab="Argumentar")

    t = tabla(["", "Usa lentes", "No usa", "Total"], [["Hombre", 8, 12, 20], ["Mujer", 6, 14, 20], ["Total", 14, 26, 40]], linea_total=True)
    K.bloque(s(1), "Probabilidad condicional en tablas",
             "La \\textbf{probabilidad condicional} $P(A\\mid B)$ es la probabilidad de $A$ sabiendo que ocurrió $B$. En una tabla de doble entrada, la condición reduce el espacio muestral: se divide por el total de la fila o columna de $B$.",
             definicion="P(A\\mid B)=\\dfrac{\\text{casos de }A\\text{ y }B}{\\text{casos de }B}",
             ejemplos=[(f"Lentes según sexo:{t}", "$P(\\text{lentes}\\mid\\text{mujer})=\\dfrac{6}{20}=\\ro{0{,}3}$."),
                       ("$P(\\text{mujer}\\mid\\text{lentes})$.", "$\\dfrac{6}{14}=\\ro{\\dfrac37}$.")],
             importante=["$P(A\\mid B)$ y $P(B\\mid A)$ en general son distintas."], n_ej=6, cols=1)
    K.bloque(s(2), "Fórmula de la probabilidad condicional",
             "Si $P(B)>0$, la probabilidad de $A$ dado $B$ es la razón entre la probabilidad de que ocurran ambos y la probabilidad de $B$.",
             definicion="P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}",
             ejemplos=[("$P(B)=0{,}5$, $P(A\\cap B)=0{,}2$.", "$P(A\\mid B)=\\ro{0{,}4}$."),
                       ("Dos dados: suma $7$ si el primero es $3$.", "$\\dfrac{1/36}{6/36}=\\ro{\\dfrac16}$.")], n_ej=6, cols=1)
    K.bloque(s(3), "Árboles y regla multiplicativa",
             "Despejando la fórmula se obtiene la \\textbf{regla multiplicativa}. En un diagrama de árbol, las probabilidades del segundo nivel son condicionales a la rama anterior y se multiplican a lo largo del camino.",
             definicion="P(A\\cap B)=P(A)\\cdot P(B\\mid A)",
             ejemplos=[("$4$ blancas y $6$ negras sin reposición: blanca y luego negra.", "$\\dfrac{4}{10}\\cdot\\dfrac69=\\ro{\\dfrac{4}{15}}$."),
                       ("Segunda negra si la primera fue blanca.", "$P(N_2\\mid B_1)=\\ro{\\dfrac69}$.")],
             ilustracion=F.fila([arbol([[("$B$", "$\\frac{4}{10}$"), ("$N$", "$\\frac{6}{10}$")], [[("$B$", "$\\frac39$"), ("$N$", "$\\frac69$")], [("$B$", "$\\frac49$"), ("$N$", "$\\frac59$")]]],
                                       finales=["$BB$", "$BN$", "$NB$", "$NN$"])]), n_ej=6, cols=1)
    K.bloque(s(4), "Eventos independientes",
             "$A$ y $B$ son \\textbf{independientes} si saber que ocurrió $B$ no cambia la probabilidad de $A$. Se comprueba con cualquiera de las dos condiciones equivalentes.",
             definicion="P(A\\mid B)=P(A)\\quad\\text{o bien}\\quad P(A\\cap B)=P(A)\\cdot P(B)",
             ejemplos=[("$P(A)=0{,}5$, $P(B)=0{,}4$, $P(A\\cap B)=0{,}2$.", "$0{,}5\\cdot0{,}4=0{,}2$: \\ro{independientes}."),
                       ("En la tabla de lentes: $P(\\text{lentes}\\mid\\text{hombre})=0{,}4$ y $P(\\text{lentes})=0{,}35$.", "\\ro{No son independientes}.")], n_ej=6, cols=1)
    K.bloque(s(5), "Probabilidad total",
             "Si los eventos $A_1, A_2,\\ldots$ no se superponen y cubren todo el espacio muestral, la probabilidad de $B$ es la suma de las probabilidades de todos los caminos que llegan a $B$.",
             definicion="P(B)=P(A_1)\\,P(B\\mid A_1)+P(A_2)\\,P(B\\mid A_2)+\\cdots",
             ejemplos=[("Máquina A: $60\\%$ con $2\\%$ defectuosos; B: $40\\%$ con $5\\%$.", "$P(D)=0{,}012+0{,}02=\\ro{0{,}032}$."),
                       ("¿Qué representa cada sumando?", "Un \\ro{camino del árbol}.")],
             ilustracion=F.fila([arbol([[("$A$", "$0{,}6$"), ("$B$", "$0{,}4$")], [[("$D$", "$0{,}02$"), ("$\\bar D$", "$0{,}98$")], [("$D$", "$0{,}05$"), ("$\\bar D$", "$0{,}95$")]]])]), n_ej=6, cols=1)
    K.bloque(s(6), "Teorema de Bayes",
             "El \\textbf{teorema de Bayes} permite «invertir» la condición: conociendo $P(B\\mid A_i)$, calcula $P(A_i\\mid B)$, la probabilidad de la causa dado el efecto observado.",
             definicion="P(A_i\\mid B)=\\dfrac{P(A_i)\\,P(B\\mid A_i)}{P(B)}",
             ejemplos=[("Defectuoso: ¿de la máquina A?", "$\\dfrac{0{,}012}{0{,}032}=\\ro{0{,}375}$."),
                       ("Test positivo, prevalencia $1\\%$.", "Puede ser \\ro{baja} aunque el test sea bueno.")], n_ej=6, cols=1)
    K.bloque(s(7), "Decisiones en situaciones de incerteza",
             "Para decidir con información probabilística hay que identificar qué condicional se informa y cuál se necesita. Confundir $P(A\\mid B)$ con $P(B\\mid A)$ es un error frecuente en noticias y diagnósticos.",
             definicion="P(A\\mid B)\\ne P(B\\mid A)\\ \\text{en general}",
             ejemplos=[("«El $80\\%$ de los accidentados no usaba casco».", "Es $\\ro{P(\\text{sin casco}\\mid\\text{accidente})}$."),
                       ("Test con $99\\%$ de acierto y enfermedad rara.", "Conviene \\ro{confirmar} los positivos.")], n_ej=6, cols=1)

    K.sm(s(1), "B", "En un curso de $40$ estudiantes hay $20$ mujeres, de las cuales $6$ usan lentes. Si se elige una mujer al azar, la probabilidad de que use lentes es:", "$0{,}3$",
         [("$0{,}15$", "divide por el total del curso"), ("$\\dfrac37$", "calcula $P(\\text{mujer}\\mid\\text{lentes})$"), ("$0{,}5$", "da la proporción de mujeres")], hab="Representar")
    K.vf(s(1), "M", "En general, $P(A\\mid B)=P(B\\mid A)$.", False, "Se divide por totales distintos.")
    K.sm(s(2), "M", "Si $P(B)=0{,}5$ y $P(A\\cap B)=0{,}2$, entonces $P(A\\mid B)$ es:", "$0{,}4$", [("$0{,}1$", "multiplica"), ("$0{,}7$", "suma"), ("$2{,}5$", "divide al revés")])
    K.sm(s(2), "A", "Se lanzan dos dados. La probabilidad de que la suma sea $7$, sabiendo que el primer dado es $3$, es:", "$\\dfrac16$",
         [("$\\dfrac{1}{36}$", "calcula $P(A\\cap B)$"), ("$\\dfrac{1}{3}$", "usa el primer dado como resultado"), ("$\\dfrac{1}{11}$", "divide por los $11$ valores posibles de la suma")])
    K.sm(s(3), "M", "Una urna tiene $4$ blancas y $6$ negras. Se sacan dos sin reposición. La probabilidad de blanca y luego negra es:", "$\\dfrac{4}{15}$",
         [("$\\dfrac{6}{25}$", "calcula con reposición"), ("$\\dfrac{2}{3}$", "da $P(N_2\\mid B_1)$"), ("$\\dfrac{1}{2}$", "suma las probabilidades")], hab="Representar")
    K.vf(s(4), "M", "Si $P(A)=0{,}5$, $P(B)=0{,}4$ y $P(A\\cap B)=0{,}2$, $A$ y $B$ son independientes.", True, "$0{,}5\\cdot0{,}4=0{,}2$.")
    K.sm(s(4), "A", "Si $A$ y $B$ son independientes con $P(A)=0{,}3$, entonces $P(A\\mid B)$ es:", "$0{,}3$",
         [("$0$", "confunde independientes con excluyentes"), ("$0{,}7$", "da el complemento"), ("faltan datos", "no usa la independencia")])
    K.sm(s(5), "M", "La máquina A hace el $60\\%$ con $2\\%$ de defectuosos y la B el $40\\%$ con $5\\%$. La probabilidad de que un artículo sea defectuoso es:", "$0{,}032$",
         [("$0{,}07$", "suma los porcentajes de defectuosos"), ("$0{,}035$", "promedia sin ponderar"), ("$0{,}02$", "considera solo un camino")], hab="Modelar")
    K.sm(s(6), "A", "Con los datos anteriores, si un artículo es defectuoso, la probabilidad de que venga de la máquina A es:", "$0{,}375$",
         [("$0{,}6$", "da $P(A)$"), ("$0{,}02$", "da $P(D\\mid A)$"), ("$0{,}012$", "no divide por $P(D)$")], hab="Modelar")
    K.vf(s(6), "A", "Un test muy preciso siempre implica que un positivo tiene alta probabilidad de estar enfermo.", False, "Si la enfermedad es rara, muchos positivos son falsos.")
    K.sm(s(7), "M", "«El $80\\%$ de los accidentados no usaba casco» corresponde a:", "$P(\\text{sin casco}\\mid\\text{accidente})$",
         [("$P(\\text{accidente}\\mid\\text{sin casco})$", "invierte la condición"), ("$P(\\text{accidente})$", "omite la condición"), ("$P(\\text{sin casco})$", "omite la condición")], hab="Argumentar")
    K.tp(s(5), "M", "Relaciona cada fórmula con su nombre.", [("$\\frac{P(A\\cap B)}{P(B)}$", "probabilidad condicional"), ("$\\sum P(A_i)P(B\\mid A_i)$", "probabilidad total"), ("$\\frac{P(A_i)P(B\\mid A_i)}{P(B)}$", "teorema de Bayes")], ["regla aditiva"])
    K.tp(s(1), "B", "Relaciona cada frase con su probabilidad.", [("de las mujeres, las que usan lentes", "$P(L\\mid M)$"), ("de quienes usan lentes, las mujeres", "$P(M\\mid L)$"), ("mujeres con lentes, del total", "$P(M\\cap L)$")], ["$P(M\\cup L)$"])
    ficha = {"numero": 2, "titulo": "Probabilidad condicional",
             "oa": {"numero": "2", "texto": "Tomar decisiones en situaciones de incerteza que involucren el análisis de datos estadísticos con medidas de dispersión y probabilidades condicionales."},
             "objetivo": "Calcular probabilidades condicionales con tablas, fórmulas y árboles, aplicar la probabilidad total y el teorema de Bayes, y usarlas para tomar decisiones.",
             "indicadores": ["Calculan probabilidades condicionales en tablas de doble entrada.", "Aplican la fórmula de la probabilidad condicional.", "Usan árboles y la regla multiplicativa.",
                             "Determinan si dos eventos son independientes.", "Aplican la probabilidad total.", "Aplican el teorema de Bayes.", "Toman decisiones distinguiendo $P(A\\mid B)$ de $P(B\\mid A)$."],
             "definicion": "$P(A\\mid B)=\\dfrac{P(A\\cap B)}{P(B)}$ y $P(A_i\\mid B)=\\dfrac{P(A_i)P(B\\mid A_i)}{P(B)}$.",
             "ejemplo": "Si de $20$ mujeres $6$ usan lentes, $P(\\text{lentes}\\mid\\text{mujer})=0{,}3$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()


def amp_cond():
    F = reg("3M-EST-COND")
    G = gens_cond(F)
    return [
        S("01", "Condicionales en tablas", "representacion", "Divide por el total de la condición.", G["en_tablas"]),
        S("02", "Usar la fórmula condicional", "practica", "Usa $P(A\\cap B)/P(B)$.", G["formula"]),
        S("03", "Árboles con condicionales", "representacion", "Multiplica a lo largo del camino.", G["arboles"]),
        S("04", "Verificar independencia", "practica", "Compara $P(A\\cap B)$ con $P(A)P(B)$.", G["independientes"]),
        S("05", "Aplicar la probabilidad total", "practica", "Suma los caminos.", G["total"]),
        S("06", "Aplicar Bayes", "problema_rutinario", "Divide el camino por el total.", G["bayes"]),
        S("07", "Decidir con condicionales", "problema_rutinario", "Identifica la condicional relevante.", G["decisiones"]),
    ]


SPECS = {"3M-EST-DISP": amp_disp, "3M-EST-COND": amp_cond}

if __name__ == "__main__":
    disp()
    cond()
