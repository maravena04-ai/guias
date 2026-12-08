"""graficos_complemento_datos.py · Plantillas de preguntas con gráfico para Datos y Azar (auditoría de figuras).

Lo usa graficos_complemento.py. Cada plantilla recibe (r, F): r es el azar con semilla fija y F registra la figura
(devuelve la marca [[fig:<contenido>-Pnnn]]). Devuelve un dict con sub, enun, c (correcta), d (distractores con su
error), dif y hab, o None si los datos al azar no sirven.

Reglas (docs/DATOS.md): el gráfico es el dato, así que el enunciado no repite lo que se lee en él; los valores caen
en las marcas del eje; ninguna figura depende del color para leerse (las ruletas llevan números), para que la guía
se pueda fotocopiar en gris. Todas las respuestas se calculan con fracciones exactas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import est as E  # noqa: E402
from geo import _f  # noqa: E402

N, FR, PC = E.N, E.FR, E.PC


def m(x):
    return f"${x}$"


def SM(sub, enun, correcta, dist, dif, hab="Representar"):
    if not dist or len(dist) < 3:
        return None
    alts = [correcta] + [a for a, _ in dist[:3]]
    if len(set(alts)) != 4:
        return None
    return {"sub": sub, "enun": enun, "c": correcta, "d": dist[:3], "dif": dif, "hab": hab}


def tres(correcta, cands):
    out, vistos = [], {correcta}
    for a, e in cands:
        if a not in vistos and a is not None:
            out.append((a, e))
            vistos.add(a)
    return out[:3] if len(out) >= 3 else None


def fr(q):
    return m(FR(Q(q)))


def dec(q, k=2):
    return m(N(Q(q), k))


def pc(q):
    return m(PC(Q(q) * 100 if Q(q) <= 1 else Q(q)))


def finita(q, k=2):
    """True si la fracción tiene a lo más k decimales."""
    q = Q(q)
    return (q * 10 ** k).denominator == 1


def mediana(xs):
    s = sorted(xs)
    n = len(s)
    return Q(s[n // 2]) if n % 2 else Q(s[n // 2 - 1] + s[n // 2], 2)


def expandir(vals, fs):
    return [v for v, f in zip(vals, fs) for _ in range(f)]


# ================================================================== 7B-EST-MTC · Medidas de tendencia central
CTX_VAL = [("la cantidad de hermanos de los estudiantes de un curso", "N.° de hermanos", [0, 1, 2, 3, 4]),
           ("la cantidad de mascotas que tienen las familias de un pasaje", "N.° de mascotas", [0, 1, 2, 3, 4]),
           ("los goles que marcó un equipo en cada partido del campeonato", "Goles por partido", [0, 1, 2, 3, 4, 5]),
           ("la cantidad de libros que leyó cada estudiante en el semestre", "N.° de libros", [1, 2, 3, 4, 5]),
           ("las notas (enteras) de una prueba corta", "Nota", [2, 3, 4, 5, 6, 7]),
           ("la cantidad de veces que cada socio fue al gimnasio en una semana", "N.° de visitas", [1, 2, 3, 4, 5, 6])]


def dat_frec(r, total_par=None):
    ctx, tx, vals = r.choice(CTX_VAL)
    fs = [r.randint(1, 7) for _ in vals]
    return ctx, tx, vals, fs


def mtc_media_barras(r, F):
    for _ in range(200):
        ctx, tx, vals, fs = dat_frec(r)
        n = sum(fs)
        mu = Q(sum(v * f for v, f in zip(vals, fs)), n)
        if finita(mu, 1) and mu.denominator != 1 and n <= 30:
            break
    else:
        return None
    fig = F(E.barras([str(v) for v in vals], fs, titulo_y="Frecuencia", titulo_x=tx, ancho=4.8, alto=2.8, paso=1))
    sm = Q(sum(vals), len(vals))
    d = tres(dec(mu, 1), [(dec(sm, 2) if finita(sm, 2) else None, "promedia los valores del eje sin considerar sus frecuencias"),
                          (dec(Q(n, len(vals)), 2) if finita(Q(n, len(vals)), 2) else None, "promedia las frecuencias"),
                          (dec(mu + Q(1, 2), 1), "se equivoca al sumar los productos valor por frecuencia"),
                          (dec(mu - Q(1, 2), 1), "divide por un total equivocado")])
    return SM("05", f"El gráfico muestra {ctx}. ¿Cuál es la media aritmética de los datos?\\\\{fig}", dec(mu, 1), d, "M",
              "Resolver problemas")


def mtc_moda_barras(r, F):
    for _ in range(200):
        ctx, tx, vals, fs = dat_frec(r)
        mx = max(fs)
        if fs.count(mx) == 1 and fs.index(mx) != len(fs) - 1:
            break
    else:
        return None
    mo = vals[fs.index(mx)]
    fig = F(E.barras([str(v) for v in vals], fs, titulo_y="Frecuencia", titulo_x=tx, ancho=4.8, alto=2.8, paso=1))
    d = tres(m(mo), [(m(mx), "da la frecuencia más alta en vez del valor que más se repite"), (m(max(vals)), "da el valor más grande"),
                     (m(vals[fs.index(min(fs))]), "elige la barra más baja"), (m(vals[(fs.index(mx) + 1) % len(vals)]), "lee la barra de al lado")])
    return SM("03", f"El gráfico muestra {ctx}. ¿Cuál es la moda?\\\\{fig}", m(mo), d, "B")


def mtc_mediana_puntos(r, F):
    for _ in range(200):
        ctx, tx, vals, fs = dat_frec(r)
        fs = [r.randint(0, 5) for _ in vals]
        xs = expandir(vals, fs)
        if 7 <= len(xs) <= 15 and len(xs) % 2 == 1:
            break
    else:
        return None
    me = mediana(xs)
    mo_i = max(range(len(vals)), key=lambda i: fs[i])
    fig = F(E.puntos(vals, fs, ancho=4.6, titulo=tx))
    d = tres(m(N(me)), [(m(vals[len(vals) // 2]), "toma el valor del centro del eje en vez del dato central"),
                        (m(vals[mo_i]), "confunde la mediana con la moda"),
                        (m(N(me + 1)), "cuenta mal la posición del dato central"), (m(N(me - 1)), "cuenta mal la posición del dato central")])
    return SM("02", f"El diagrama de puntos muestra {ctx}: cada punto es un dato. ¿Cuál es la mediana?\\\\{fig}", m(N(me)), d, "M")


def mtc_rango_lineas(r, F):
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    for _ in range(200):
        base = r.randint(8, 16)
        ts = [base + r.randint(0, 9) for _ in dias]
        if len(set(ts)) >= 5:
            break
    rg = max(ts) - min(ts)
    lugar = r.choice(["Temuco", "Valdivia", "Puerto Montt", "Concepción", "Coyhaique", "Osorno"])
    fig = F(E.lineas(dias, ts, titulo_y="Temperatura (°C)", ancho=5.2, alto=2.8, paso=2 if max(ts) - min(ts) > 6 else 1,
                     vmin=2 * (min(ts) // 2) - 2))
    d = tres(m(rg), [(m(max(ts)), "da solo la temperatura máxima"), (m(max(ts) + min(ts)), "suma la máxima y la mínima"),
                     (m(ts[-1] - ts[0]), "resta la temperatura del último día menos la del primero"), (m(rg + 2), "lee mal una de las temperaturas")])
    return SM("04", f"El gráfico muestra la temperatura máxima de cada día de una semana en {lugar}. ¿Cuál es el rango de "
                    f"estas temperaturas, en °C?\\\\{fig}", m(rg), d, "B")


def mtc_media_lineas(r, F):
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie"]
    for _ in range(300):
        ts = [r.randint(2, 12) * 2 for _ in dias]
        if sum(ts) % len(ts) == 0 and len(set(ts)) >= 4:
            break
    else:
        return None
    mu = sum(ts) // len(ts)
    cosa = r.choice([("las ventas de jugos de un quiosco", "N.° de jugos"), ("los préstamos de libros de una biblioteca", "N.° de libros"),
                     ("las visitas a la página web del liceo (en cientos)", "Visitas (cientos)")])
    fig = F(E.lineas(dias, ts, titulo_y=cosa[1], ancho=5.0, alto=2.8, paso=2))
    me = mediana(ts)
    d = tres(m(mu), [(m(N(me)), "calcula la mediana en vez de la media"), (m(Q(max(ts) + min(ts), 2) if Q(max(ts) + min(ts), 2).denominator == 1 else mu + 1),
                                                                         "promedia solo el valor más alto y el más bajo"),
                     (m(sum(ts)), "suma los datos y no divide"), (m(mu + 2), "lee mal un punto del gráfico")])
    return SM("01", f"El gráfico muestra {cosa[0]} de lunes a viernes. ¿Cuál es el promedio diario?\\\\{fig}", m(mu), d, "M",
              "Resolver problemas")


def mtc_atipico(r, F):
    for _ in range(200):
        vals = list(range(r.randint(1, 3), 0, -1))[::-1]
        base = r.randint(2, 5)
        vals = [base + i for i in range(5)]
        fs = [r.randint(1, 4) for _ in vals]
        out = base + r.randint(14, 20)
        vals2, fs2 = vals + [out], fs + [1]
        xs = expandir(vals2, fs2)
        mu = Q(sum(xs), len(xs))
        if mu - mediana(xs) >= 1:
            break
    else:
        return None
    cosa = r.choice(["los minutos que demoran los estudiantes en llegar al liceo", "las horas semanales de deporte de un grupo de jóvenes",
                     "los años de antigüedad de los trabajadores de una tienda"])
    fig = F(E.puntos(vals2, fs2, ancho=5.0))
    c = "La mediana, porque el dato " + m(out) + " es atípico y desplaza la media"
    d = [("La media, porque considera todos los datos por igual", "no ve que el dato atípico desplaza la media"),
         ("La moda, porque siempre es la medida más representativa", "cree que la moda es siempre la mejor medida"),
         ("El rango, porque muestra la diferencia entre los datos", "confunde una medida de dispersión con una de tendencia central")]
    return SM("06", f"El diagrama muestra {cosa}. ¿Qué medida representa mejor a la mayoría de los datos?\\\\{fig}", c, d, "A", "Argumentar")


def mtc_comparar(r, F):
    for _ in range(300):
        vals = [3, 4, 5, 6, 7]
        a = [r.randint(1, 5) for _ in vals]
        b = [r.randint(1, 5) for _ in vals]
        ma = Q(sum(v * f for v, f in zip(vals, a)), sum(a))
        mb = Q(sum(v * f for v, f in zip(vals, b)), sum(b))
        if sum(a) == sum(b) and abs(ma - mb) >= Q(1, 2) and finita(ma, 1) and finita(mb, 1):
            break
    else:
        return None
    g1, g2 = r.choice([("1.° A", "1.° B"), ("Mañana", "Tarde"), ("Grupo 1", "Grupo 2")])
    fig = F(E.barras_dobles([str(v) for v in vals], a, b, ley=(g1, g2), titulo_y="N.° de estudiantes", ancho=5.0, alto=2.8, paso=1))
    mejor, peor = (g1, g2) if ma > mb else (g2, g1)
    c = f"{mejor}, porque su media es mayor"
    d = [(f"{peor}, porque su media es mayor", "calcula mal una de las medias"),
         ("Tienen el mismo rendimiento, porque tienen la misma cantidad de estudiantes", "compara la cantidad de datos en vez de las notas"),
         (f"{peor}, porque tiene la barra más alta", "compara una sola barra en vez de todos los datos")]
    return SM("07", f"El gráfico muestra las notas de dos grupos en una misma prueba (eje horizontal: nota). ¿Qué grupo tuvo "
                    f"mejor rendimiento, en promedio?\\\\{fig}", c, d, "A", "Argumentar")


# ================================================================== 7B-EST-PROB · Probabilidad
def ruleta_dat(r):
    k = r.choice([6, 8, 10, 12])
    nums = list(range(1, k + 1))
    return k, nums


def pb_ruleta_par(r, F):
    k, nums = ruleta_dat(r)
    cond, test = r.choice([("un número par", lambda x: x % 2 == 0), ("un número mayor que 3", lambda x: x > 3),
                           ("un múltiplo de 3", lambda x: x % 3 == 0), ("un número menor que 5", lambda x: x < 5),
                           ("un número primo", lambda x: x in (2, 3, 5, 7, 11))])
    fav = sum(1 for x in nums if test(x))
    p = Q(fav, k)
    cols = ["azul", "naranjo", "verde", "morado"]
    fig = F(E.ruleta([cols[i % 4] for i in range(k)], radio=1.3, nombres=[f"${x}$" for x in nums]))
    d = tres(fr(p), [(fr(Q(k - fav, k)), "calcula la probabilidad de no obtenerlo"), (fr(Q(1, k)), "considera un solo caso favorable"),
                     (m(f"\\dfrac{{{fav}}}{{{k - fav}}}") if k - fav else None, "divide los favorables por los desfavorables"),
                     (fr(Q(fav, k + 1)), "cuenta mal los sectores")])
    return SM("03", f"La ruleta tiene sectores iguales y se gira una vez. ¿Cuál es la probabilidad de obtener {cond}?\\\\{fig}",
              fr(p), d, "B" if k <= 8 else "M", "Resolver problemas")


def pb_ruleta_pct(r, F):
    k = r.choice([4, 5, 10])
    nums = list(range(1, k + 1))
    cond, test = r.choice([("un número impar", lambda x: x % 2 == 1), ("un número mayor que 2", lambda x: x > 2),
                           ("un número distinto de 1", lambda x: x != 1)])
    fav = sum(1 for x in nums if test(x))
    p = Q(fav, k)
    cols = ["azul", "naranjo", "verde", "morado", "rojo"]
    fig = F(E.ruleta([cols[i % 5] for i in range(k)], radio=1.2, nombres=[f"${x}$" for x in nums]))
    d = tres(pc(p), [(pc(1 - p), "calcula el porcentaje del evento contrario"), (m(PC(fav)), "usa los casos favorables como porcentaje"),
                     (m(PC(Q(100, k))), "considera un solo sector"), (m(PC(p * 100 + 10)), "convierte mal la fracción a porcentaje")])
    return SM("04", f"Se gira una vez la ruleta de sectores iguales. ¿Cuál es la probabilidad, en porcentaje, de obtener {cond}?\\\\{fig}",
              pc(p), d, "M")


def pb_experimental(r, F):
    caras = ["1", "2", "3", "4", "5", "6"]
    for _ in range(300):
        fs = [r.randint(4, 14) for _ in caras]
        n = sum(fs)
        if n in (50, 60, 40):
            break
    else:
        return None
    i = r.randrange(6)
    p = Q(fs[i], n)
    fig = F(E.barras(caras, fs, titulo_y="Frecuencia", titulo_x="Cara del dado", ancho=4.6, alto=2.8, paso=2))
    d = tres(fr(p), [(fr(Q(1, 6)), "da la probabilidad teórica en vez de la frecuencia relativa"), (m(fs[i]), "da la frecuencia absoluta"),
                     (fr(Q(fs[i], n - fs[i])), "divide por los lanzamientos en que no salió esa cara"),
                     (fr(Q(fs[(i + 1) % 6], n)), "lee la barra de al lado")])
    return SM("02", f"Se lanzó un dado {n} veces y el gráfico muestra cuántas veces salió cada cara. ¿Cuál es la frecuencia "
                    f"relativa de la cara {caras[i]}?\\\\{fig}", fr(p), d, "M")


def pb_arbol(r, F):
    a, b = r.choice([(("$C$", "$S$"), ("$C$", "$S$")), (("$C$", "$S$"), ("$1$", "$2$", "$3$")), (("$R$", "$A$"), ("$R$", "$A$", "$V$"))])
    niv = [[(x, "") for x in a], [(y, "") for y in b]]
    fig = F(E.arbol(niv, ancho=3.4))
    tot = len(a) * len(b)
    obj = f"{a[0]} y luego {b[-1]}"
    p = Q(1, tot)
    d = tres(fr(p), [(fr(Q(1, len(a) + len(b))), "suma las ramas en vez de multiplicarlas"), (fr(Q(1, len(b))), "considera solo la segunda etapa"),
                     (fr(Q(2, tot)), "cuenta dos caminos favorables"), (m(tot), "da la cantidad de resultados en vez de la probabilidad")])
    exp = "Se lanza una moneda ($C$: cara, $S$: sello)" if a[0] == "$C$" else "Se saca una ficha de una bolsa ($R$: roja, $A$: azul)"
    return SM("05", f"{exp} y luego se hace un segundo experimento; el diagrama de árbol muestra todos los resultados, que son "
                    f"igualmente probables. ¿Cuál es la probabilidad de obtener {obj}?\\\\{fig}", fr(p), d, "M")


def pb_bolitas(r, F):
    cats = ["Rojas", "Azules", "Verdes", "Amarillas"]
    for _ in range(200):
        fs = [r.randint(1, 8) for _ in cats]
        n = sum(fs)
        if 10 <= n <= 24:
            break
    i = r.randrange(4)
    p = Q(fs[i], n)
    fig = F(E.barras(cats, fs, titulo_y="N.° de bolitas", ancho=4.6, alto=2.6, paso=1))
    d = tres(fr(p), [(fr(Q(1, 4)), "supone que cada color tiene la misma probabilidad"), (fr(Q(n - fs[i], n)), "calcula la probabilidad de no sacar ese color"),
                     (fr(Q(fs[i], n - fs[i])), "divide por las bolitas de los otros colores"), (fr(Q(fs[i], n + 1)), "cuenta mal el total")])
    return SM("03", f"El gráfico muestra cuántas bolitas de cada color hay en una caja. Se saca una al azar. ¿Cuál es la "
                    f"probabilidad de que sea {cats[i].lower()[:-1]}?\\\\{fig}", fr(p), d, "B", "Resolver problemas")


# ================================================================== 8B-EST-POS · Medidas de posición
def cinco(r, paso):
    """Mínimo, Q1, Q2, Q3 y máximo en las marcas del eje (múltiplos del paso, entre 1 y 7 pasos sobre la base)."""
    for _ in range(200):
        v = sorted(r.sample(range(1, 8), 5))
        if v[2] - v[1] != v[3] - v[2]:
            return [x * paso for x in v]
    return None


CTX_CAJA = [("los puntajes de un curso en un ensayo", "Puntaje", 20, 300), ("las estaturas (en cm) de un equipo", "Estatura (cm)", 5, 140),
            ("los tiempos (en minutos) de una corrida", "Tiempo (min)", 2, 10), ("las edades de los socios de un club", "Edad (años)", 4, 12)]


def caja(cajas, base, paso, tx, nombres=None):
    """Eje de base a base + 8 pasos (9 marcas con número): los cinco valores caen en marcas rotuladas."""
    return E.cajon(cajas, base, base + 8 * paso, paso, ancho=5.6, nombres=nombres, titulo=tx)


def po_caja_dato(r, F):
    ctx, tx, paso, base = r.choice(CTX_CAJA)
    c = cinco(r, paso)
    if not c:
        return None
    c = [base + x for x in c]
    fig = F(caja([c], base, paso, tx))
    k = r.choice([1, 2, 3])
    nom = {1: "el primer cuartil ($Q_1$)", 2: "la mediana", 3: "el tercer cuartil ($Q_3$)"}[k]
    d = tres(m(c[k]), [(m(c[k - 1]), "lee el extremo anterior"), (m(c[k + 1]), "lee el extremo siguiente"),
                       (m(N(Q(c[0] + c[4], 2))), "calcula el punto medio entre el mínimo y el máximo"), (m(c[k] + paso), "lee mal la escala")])
    return SM("04", f"El diagrama de cajón resume {ctx}. ¿Cuál es {nom}?\\\\{fig}", m(c[k]), d, "B")


def po_caja_ric(r, F):
    ctx, tx, paso, base = r.choice(CTX_CAJA)
    c = cinco(r, paso)
    if not c:
        return None
    c = [base + x for x in c]
    fig = F(caja([c], base, paso, tx))
    ric = c[3] - c[1]
    d = tres(m(ric), [(m(c[4] - c[0]), "calcula el rango en vez del rango intercuartílico"), (m(c[3] - c[2]), "resta el tercer cuartil y la mediana"),
                      (m(c[2] - c[1]), "resta la mediana y el primer cuartil"), (m(c[3] + c[1]), "suma los cuartiles")])
    return SM("01", f"El diagrama de cajón resume {ctx}. ¿Cuál es el rango intercuartílico?\\\\{fig}", m(ric), d, "M")


def po_caja_porcentaje(r, F):
    ctx, tx, paso, base = r.choice(CTX_CAJA)
    c = cinco(r, paso)
    if not c:
        return None
    c = [base + x for x in c]
    fig = F(caja([c], base, paso, tx))
    caso = r.choice([("menores o iguales que", 1, 25), ("mayores o iguales que", 3, 25), ("mayores o iguales que", 2, 50),
                     ("menores o iguales que", 3, 75), ("mayores o iguales que", 1, 75)])
    txt, k, p = caso
    otros = {25: [50, 75, 100], 50: [25, 75, 100], 75: [25, 50, 100]}[p]
    d = [(m(f"{o}\\%"), e) for o, e in zip(otros, ["confunde el cuartil con otra posición", "cuenta los datos del lado contrario",
                                                    "cree que el diagrama muestra todos los datos a un lado"])]
    return SM("01", f"El diagrama de cajón resume {ctx}. Aproximadamente, ¿qué porcentaje de los datos son {txt} "
                    f"${c[k]}$?\\\\{fig}", m(f"{p}\\%"), d, "M", "Argumentar")


def po_caja_comparar(r, F):
    ctx, tx, paso, base = r.choice(CTX_CAJA[:2])
    a, b = cinco(r, paso), cinco(r, paso)
    if not a or not b or a[2] == b[2] or (a[3] - a[1]) == (b[3] - b[1]):
        return None
    a, b = [base + x for x in a], [base + x for x in b]
    fig = F(caja([a, b], base, paso, tx, nombres=["A", "B"]))
    mayor = "A" if a[2] > b[2] else "B"
    menor = "B" if mayor == "A" else "A"
    disp = "A" if (a[3] - a[1]) > (b[3] - b[1]) else "B"
    c = f"La mediana de {mayor} es mayor que la de {menor}."
    d = [(f"La mediana de {menor} es mayor que la de {mayor}.", "lee al revés la línea central de cada caja"),
         ("Las dos muestras tienen el mismo rango intercuartílico.", "no compara el ancho de las cajas"),
         (f"La muestra {'B' if disp == 'A' else 'A'} tiene la caja más ancha.", "confunde cuál caja es más ancha")]
    return SM("05", f"Los diagramas de cajón resumen {ctx} en dos muestras, A y B. ¿Cuál afirmación es verdadera?\\\\{fig}", c, d,
              "A", "Argumentar")


def po_puntos_cuartil(r, F):
    for _ in range(300):
        vals = list(range(r.randint(1, 4), 0, -1))
        base = r.randint(10, 15)
        vals = [base + i for i in range(6)]
        fs = [r.randint(0, 4) for _ in vals]
        xs = expandir(vals, fs)
        if 7 <= len(xs) <= 19 and (len(xs) + 1) % 4 == 0:
            break
    else:
        return None
    s = sorted(xs)
    n = len(s)
    k = r.choice([1, 3])
    pos = k * (n + 1) // 4
    q = s[pos - 1]
    me = s[(n + 1) // 2 - 1]
    fig = F(E.puntos(vals, fs, ancho=5.0, titulo=r.choice(["Edad (años)", "Calzado (número)", "Puntaje"])))
    d = tres(m(q), [(m(me), "da la mediana"), (m(s[pos]), "cuenta mal la posición del cuartil"), (m(s[pos - 2]), "cuenta mal la posición del cuartil"),
                    (m(vals[k]), "toma un valor del eje sin contar los datos")])
    return SM("01", f"Cada punto del diagrama es un dato. ¿Cuál es el {'primer' if k == 1 else 'tercer'} cuartil, si se "
                    f"calcula con la posición $\\frac{{{k}(n+1)}}{{4}}$?\\\\{fig}", m(q), d, "A", "Resolver problemas")


# ================================================================== 8B-EST-COMB · Conteo y probabilidad
MENUS = [("una entrada", ["Sopa", "Ensalada"], "un fondo", ["Pollo", "Pescado", "Tallarines"], "un postre", ["Fruta", "Helado"]),
         ("un pantalón", ["Jeans", "Buzo"], "una polera", ["Blanca", "Negra", "Gris"], "unas zapatillas", ["Rojas", "Azules"]),
         ("un medio", ["Bus", "Metro"], "una ruta", ["Norte", "Centro", "Sur"], "un horario", ["Mañana", "Tarde"])]


def co_arbol_contar(r, F):
    a, la, b, lb, c, lc = r.choice(MENUS)
    la, lb = la[:r.choice([2, len(la)])], lb[:r.choice([2, 3])]
    niv = [[(x, "") for x in la], [(y, "") for y in lb]]
    fig = F(E.arbol(niv, ancho=4.0))
    tot = len(la) * len(lb) * len(lc)
    d = tres(m(tot), [(m(len(la) + len(lb) + len(lc)), "suma las opciones en vez de multiplicarlas"), (m(len(la) * len(lb)), "no agrega las opciones de la última elección"),
                      (m(tot * 2), "cuenta dos veces cada combinación"), (m(len(la) * len(lb) + len(lc)), "suma en vez de multiplicar la última elección")])
    return SM("02", f"El diagrama muestra las formas de elegir {a} y {b}. Si además se elige {c} entre {len(lc)} opciones, "
                    f"¿cuántas combinaciones distintas hay en total?\\\\{fig}", m(tot), d, "M", "Resolver problemas")


def caminos_fig(a, b, directos=0):
    s = ["\\node[circle, draw, inner sep=1.5pt] (A) at (0,0) {$A$};", "\\node[circle, draw, inner sep=1.5pt] (B) at (2.4,0) {$B$};",
         "\\node[circle, draw, inner sep=1.5pt] (C) at (4.8,0) {$C$};"]
    for i in range(a):
        bend = (i - (a - 1) / 2) * 22
        s.append(f"\\draw (A) to[bend left={_f(bend)}] (B);")
    for i in range(b):
        bend = (i - (b - 1) / 2) * 22
        s.append(f"\\draw (B) to[bend left={_f(bend)}] (C);")
    for i in range(directos):
        s.append(f"\\draw[dashed] (A) to[bend left={_f(48 + 14 * i)}] (C);")
    return E.tikz(s)


def co_caminos(r, F):
    a, b = r.randint(2, 4), r.randint(2, 4)
    dire = r.choice([0, 1, 2])
    fig = F(caminos_fig(a, b, dire))
    tot = a * b + dire
    extra = f" Las líneas discontinuas son caminos directos de $A$ a $C$." if dire else ""
    d = tres(m(tot), [(m(a + b + dire), "suma todos los caminos en vez de multiplicar los que pasan por $B$"), (m(a * b * (dire or 1) if dire > 1 else a * b + dire + 1),
                                                                                                             "combina mal los caminos directos"),
                      (m(a * b) if dire else m(a * b + 1), "olvida los caminos directos" if dire else "agrega un camino que no existe"),
                      (m(a + b), "suma los caminos de cada tramo")])
    return SM("04" if dire else "03", f"El diagrama muestra los caminos entre tres pueblos.{extra} ¿De cuántas maneras distintas "
                                      f"se puede ir de $A$ a $C$ sin devolverse?\\\\{fig}", m(tot), d, "M" if not dire else "A", "Resolver problemas")


def co_dos_ruletas(r, F):
    k1, k2 = r.choice([3, 4]), r.choice([2, 3, 4])
    n1 = [f"${i}$" for i in range(1, k1 + 1)]
    l2 = ["$A$", "$B$", "$C$", "$D$"][:k2]
    cols = ["azul", "naranjo", "verde", "morado"]
    t1 = E.ruleta(cols[:k1], radio=0.95, nombres=n1)
    t2 = E.ruleta(cols[::-1][:k2], radio=0.95, nombres=l2)
    fig = F(t1 + "\\qquad " + t2)
    par = sum(1 for i in range(1, k1 + 1) if i % 2 == 0)
    p = Q(par, k1) * Q(1, k2)
    d = tres(fr(p), [(fr(Q(par, k1) + Q(1, k2)), "suma las probabilidades en vez de multiplicarlas"), (fr(Q(par, k1)), "considera solo la primera ruleta"),
                     (fr(Q(1, k1 * k2)), "considera un solo resultado favorable"), (fr(Q(par + 1, k1 * k2)), "cuenta mal los resultados favorables")])
    return SM("05", f"Se giran las dos ruletas de sectores iguales. ¿Cuál es la probabilidad de obtener un número par en la primera "
                    f"y la letra $A$ en la segunda?\\\\{fig}", fr(p), d, "M", "Resolver problemas")


def co_arbol_prob(r, F):
    a = r.choice([("$C$", "$S$"), ("$R$", "$A$")])
    niv = [[(x, "") for x in a]] * r.choice([2, 3])
    k = len(niv)
    fig = F(E.arbol(niv, ancho=3.6))
    tot = 2 ** k
    fav = k  # exactamente un resultado del segundo tipo
    p = Q(fav, tot)
    d = tres(fr(p), [(fr(Q(1, tot)), "cuenta un solo camino favorable"), (fr(Q(1, 2)), "no usa el diagrama y supone mitad y mitad"),
                     (fr(Q(fav, tot + 1)), "cuenta mal el total de caminos"), (fr(Q(fav + 1, tot)), "cuenta también un camino que no corresponde")])
    obj = "exactamente un sello" if a[0] == "$C$" else "exactamente una ficha azul (con reposición)"
    exp = "lanzar una moneda" if a[0] == "$C$" else "sacar una ficha roja ($R$) o azul ($A$), igual de probables,"
    return SM("05", f"El diagrama de árbol muestra los resultados de {exp} {k} veces. ¿Cuál es la probabilidad de obtener {obj}?\\\\{fig}",
              fr(p), d, "A", "Resolver problemas")


# ================================================================== 1M-EST-AGRU · Datos agrupados
CTX_HIST = [("los puntajes de un grupo de postulantes", "Puntaje", 10, 40), ("las estaturas (en cm) de estudiantes de 1.° medio", "Estatura (cm)", 5, 150),
            ("los tiempos (en minutos) de espera en un consultorio", "Tiempo (min)", 5, 0), ("las masas (en kg) de un grupo de mochilas", "Masa (kg)", 2, 2)]


def dat_hist(r, k=5):
    ctx, tx, amp, l0 = r.choice(CTX_HIST)
    lims = [l0 + amp * i for i in range(k + 1)]
    fs = [r.randint(2, 12) for _ in range(k)]
    return ctx, tx, lims, fs


def hist(lims, fs, tx):
    return E.histograma(lims, fs, titulo_x=tx, ancho=5.0, alto=2.8, paso=2 if max(fs) > 6 else 1)


def iv(lims, i):
    return f"$[{lims[i]},{lims[i + 1]})$"


def ag_leer(r, F):
    ctx, tx, lims, fs = dat_hist(r)
    i = r.randrange(len(fs))
    fig = F(hist(lims, fs, tx))
    d = tres(m(fs[i]), [(m(fs[(i + 1) % len(fs)]), "lee la barra del intervalo siguiente"), (m(sum(fs[:i + 1])), "da la frecuencia acumulada"),
                        (m(lims[i]), "da el límite del intervalo en vez de su frecuencia"), (m(fs[i] + 1), "lee mal la escala")])
    return SM("02", f"El histograma muestra {ctx}. ¿Cuántos datos hay en el intervalo {iv(lims, i)}?\\\\{fig}", m(fs[i]), d, "B")


def ag_total(r, F):
    ctx, tx, lims, fs = dat_hist(r)
    fig = F(hist(lims, fs, tx))
    t = sum(fs)
    d = tres(m(t), [(m(len(fs)), "cuenta los intervalos"), (m(max(fs)), "da la frecuencia mayor"), (m(t - fs[-1]), "omite el último intervalo"),
                    (m(lims[-1] - lims[0]), "calcula el rango de la variable")])
    return SM("02", f"El histograma muestra {ctx}. ¿Cuántos datos se registraron en total?\\\\{fig}", m(t), d, "B")


def ag_modal(r, F):
    for _ in range(100):
        ctx, tx, lims, fs = dat_hist(r)
        if fs.count(max(fs)) == 1:
            break
    else:
        return None
    i = fs.index(max(fs))
    fig = F(hist(lims, fs, tx))
    otros = [j for j in range(len(fs)) if j != i]
    d = [(iv(lims, j), e) for j, e in zip([otros[0], otros[-1], fs.index(min(fs)) if fs.index(min(fs)) != i else otros[1]],
                                          ["elige el primer intervalo", "elige el último intervalo", "elige la barra más baja"])]
    d = tres(iv(lims, i), d)
    return SM("04", f"El histograma muestra {ctx}. ¿Cuál es el intervalo modal?\\\\{fig}", iv(lims, i), d, "B")


def ag_marca(r, F):
    for _ in range(100):
        ctx, tx, lims, fs = dat_hist(r)
        if fs.count(max(fs)) == 1:
            break
    i = fs.index(max(fs))
    mc = Q(lims[i] + lims[i + 1], 2)
    fig = F(hist(lims, fs, tx))
    d = tres(m(N(mc)), [(m(fs[i]), "da la frecuencia del intervalo"), (m(lims[i]), "da el límite inferior"), (m(lims[i + 1]), "da el límite superior"),
                        (m(N(mc + lims[1] - lims[0])), "toma el intervalo siguiente")])
    return SM("01", f"El histograma muestra {ctx}. ¿Cuál es la marca de clase del intervalo con más datos?\\\\{fig}", m(N(mc)), d, "M")


def ag_media(r, F):
    for _ in range(300):
        ctx, tx, lims, fs = dat_hist(r, k=4)
        mcs = [Q(lims[i] + lims[i + 1], 2) for i in range(4)]
        mu = sum(mc * f for mc, f in zip(mcs, fs)) / sum(fs)
        if finita(mu, 1):
            break
    else:
        return None
    fig = F(hist(lims, fs, tx))
    sin = Q(sum(mcs), 4)
    d = tres(m(N(mu, 1)), [(m(N(sin, 1)), "promedia las marcas de clase sin ponderar por la frecuencia"),
                           (m(N(Q(sum(lims[i] * f for i, f in enumerate(fs)), sum(fs)), 1)), "usa el límite inferior de cada intervalo en vez de la marca de clase"),
                           (m(N(mu + Q(lims[1] - lims[0], 2), 1)), "usa el límite superior de cada intervalo"), (m(N(mu + 1, 1)), "se equivoca al sumar")])
    return SM("03", f"El histograma muestra {ctx}. Usando las marcas de clase, ¿cuál es la media aproximada?\\\\{fig}", m(N(mu, 1)), d, "A",
              "Resolver problemas")


def ag_porcentaje(r, F):
    for _ in range(300):
        ctx, tx, lims, fs = dat_hist(r)
        t = sum(fs)
        j = r.randint(1, len(fs) - 1)
        p = Q(100 * sum(fs[:j]), t)
        if p.denominator == 1 and t in (20, 25, 40, 50):
            break
    else:
        return None
    fig = F(hist(lims, fs, tx))
    d = tres(m(f"{p}\\%"), [(m(f"{100 - p}\\%"), "calcula el porcentaje de los datos mayores"), (m(f"{sum(fs[:j])}\\%"), "da la cantidad de datos como porcentaje"),
                            (m(f"{Q(100 * fs[j - 1], t)}\\%") if Q(100 * fs[j - 1], t).denominator == 1 else None, "considera solo el último intervalo"),
                            (m(f"{p + 10}\\%"), "suma mal las frecuencias")])
    return SM("06", f"El histograma muestra {ctx}. ¿Qué porcentaje de los datos es menor que ${lims[j]}$?\\\\{fig}", m(f"{p}\\%"), d, "M",
              "Resolver problemas")


def ag_mediana_iv(r, F):
    for _ in range(200):
        ctx, tx, lims, fs = dat_hist(r)
        t = sum(fs)
        if t % 2 == 0:
            continue
        acc = 0
        for i, f in enumerate(fs):
            acc += f
            if acc >= (t + 1) // 2:
                break
        if fs.index(max(fs)) != i:
            break
    else:
        return None
    fig = F(hist(lims, fs, tx))
    mo = fs.index(max(fs))
    otros = [j for j in range(len(fs)) if j not in (i, mo)]
    d = [(iv(lims, mo), "confunde el intervalo de la mediana con el intervalo modal"), (iv(lims, len(fs) // 2) if len(fs) // 2 not in (i, mo) else iv(lims, otros[0]),
                                                                                     "elige el intervalo del centro del eje"),
         (iv(lims, otros[-1]), "acumula mal las frecuencias")]
    d = tres(iv(lims, i), d)
    return SM("04", f"El histograma muestra {ctx}. ¿En qué intervalo está la mediana?\\\\{fig}", iv(lims, i), d, "A", "Resolver problemas")


# ================================================================== 1M-EST-DOS · Dos variables
FILAS = [("Hombres", "Mujeres"), ("Mañana", "Tarde"), ("1.° medio", "2.° medio")]
COLS = [("Fútbol", "Básquetbol", "Vóleibol"), ("Bus", "Metro", "A pie"), ("Sí", "No", "No sabe")]


def dat_doble(r):
    fi, co = r.choice(FILAS), r.choice(COLS)
    cel = [[r.randint(3, 18) for _ in co] for _ in fi]
    return fi, co, cel


def fig_doble(fi, co, cel):
    filas = [[f] + row + [sum(row)] for f, row in zip(fi, cel)]
    tot = [sum(cel[i][j] for i in range(len(fi))) for j in range(len(co))]
    filas.append(["Total"] + tot + [sum(tot)])
    return E.tabla([""] + list(co) + ["Total"], filas, linea_total=True)


def do_celda(r, F):
    fi, co, cel = dat_doble(r)
    i, j = r.randrange(2), r.randrange(3)
    fig = F(fig_doble(fi, co, cel))
    tot_col = sum(cel[k][j] for k in range(2))
    d = tres(m(cel[i][j]), [(m(cel[1 - i][j]), "lee la otra fila"), (m(tot_col), "da el total de la columna"), (m(sum(cel[i])), "da el total de la fila"),
                            (m(cel[i][(j + 1) % 3]), "lee la columna de al lado")])
    return SM("01", f"La tabla muestra los resultados de una encuesta. ¿Cuántas personas de «{fi[i]}» respondieron «{co[j]}»?\\\\{fig}",
              m(cel[i][j]), d, "B")


def do_pct_fila(r, F):
    for _ in range(300):
        fi, co, cel = dat_doble(r)
        i, j = r.randrange(2), r.randrange(3)
        p = Q(100 * cel[i][j], sum(cel[i]))
        if p.denominator == 1:
            break
    else:
        return None
    fig = F(fig_doble(fi, co, cel))
    T = sum(map(sum, cel))
    tc = sum(cel[k][j] for k in range(2))
    pt, pcol = Q(100 * cel[i][j], T), Q(100 * cel[i][j], tc)
    d = tres(m(f"{p}\\%"), [(m(f"{N(pt, 1)}\\%"), "divide por el total de la tabla"), (m(f"{N(pcol, 1)}\\%"), "divide por el total de la columna"),
                            (m(f"{cel[i][j]}\\%"), "usa la frecuencia como porcentaje"), (m(f"{100 - p}\\%"), "calcula el porcentaje complementario")])
    return SM("02", f"La tabla muestra los resultados de una encuesta. ¿Qué porcentaje de «{fi[i]}» respondió «{co[j]}»?\\\\{fig}",
              m(f"{p}\\%"), d, "M", "Resolver problemas")


def dat_nube(r, tipo):
    n = r.randint(8, 10)
    xs = r.sample(range(1, 11), n)
    pts = []
    for x in xs:
        if tipo == "positiva":
            y = x + r.choice([-1, 0, 0, 1])
        elif tipo == "negativa":
            y = 11 - x + r.choice([-1, 0, 0, 1])
        else:
            y = r.randint(1, 10)
        pts.append((x, max(1, min(10, y))))
    return pts


def do_tendencia(r, F):
    tipo = r.choice(["positiva", "negativa", "nula"])
    pts = dat_nube(r, tipo)
    ctx = r.choice([("Horas de estudio", "Nota"), ("Temperatura (°C)", "Ventas de helados"), ("Edad del auto (años)", "Precio (millones)"),
                    ("Estatura (dm)", "N.° de calzado")])
    fig = F(E.nube(pts, (0, 11), (0, 11), pasos=(1, 1), titulos=ctx, ancho=4.2, alto=3.2))
    txt = {"positiva": "Cuando una variable aumenta, la otra tiende a aumentar.",
           "negativa": "Cuando una variable aumenta, la otra tiende a disminuir.",
           "nula": "No se observa una relación clara entre las variables."}
    otras = [t for t in txt if t != tipo]
    d = [(txt[otras[0]], "lee mal la dirección de la nube"), (txt[otras[1]], "lee mal la dirección de la nube"),
         ("Una variable es siempre el doble de la otra.", "confunde una tendencia con una relación exacta")]
    return SM("04", f"¿Qué afirmación describe mejor la relación que muestra la nube de puntos?\\\\{fig}", txt[tipo], d, "M", "Argumentar")


def do_contar(r, F):
    pts = dat_nube(r, r.choice(["positiva", "nula"]))
    a = r.randint(4, 7)
    cnt = sum(1 for x, y in pts if y > a)
    ctx = r.choice([("Horas de práctica", "Puntaje"), ("Semana", "Kilos reciclados"), ("Minutos de lectura", "Palabras por minuto")])
    fig = F(E.nube(pts, (0, 11), (0, 11), pasos=(1, 1), titulos=ctx, ancho=4.2, alto=3.2))
    d = tres(m(cnt), [(m(sum(1 for x, y in pts if y >= a)), "incluye los puntos que están justo en la línea"),
                      (m(sum(1 for x, y in pts if x > a)), "cuenta según la variable del eje horizontal"),
                      (m(len(pts) - cnt), "cuenta los que no cumplen la condición"), (m(cnt + 1), "cuenta mal los puntos")])
    return SM("03", f"Cada punto representa a una persona. ¿Cuántas personas tienen un valor mayor que ${a}$ en la variable del eje "
                    f"vertical?\\\\{fig}", m(cnt), d, "B")


def do_dos_grupos(r, F):
    pa = [(x, min(10, y + 2)) for x, y in dat_nube(r, "positiva")][:7]
    pb = [(x, max(1, y - 2)) for x, y in dat_nube(r, "positiva")][:7]
    g = r.choice([("Curso A", "Curso B"), ("Grupo 1", "Grupo 2")])
    fig = F(E.nube(pa, (0, 11), (0, 11), titulos=("Horas de estudio", "Nota (×10)"), pts2=pb, ancho=4.2, alto=3.2, ley=g))
    c = f"Para las mismas horas de estudio, {g[0]} tiende a tener notas más altas."
    d = [(f"Para las mismas horas de estudio, {g[1]} tiende a tener notas más altas.", "confunde los grupos"),
         ("En ambos grupos, más horas de estudio se relacionan con notas más bajas.", "lee mal la tendencia"),
         ("Los dos grupos tienen exactamente las mismas notas.", "no compara las nubes")]
    return SM("05", f"La nube compara la relación entre horas de estudio y nota en dos grupos, {g[0]} y {g[1]} (ver la leyenda del "
                    f"gráfico). ¿Qué afirmación es correcta?\\\\{fig}", c, d, "A", "Argumentar")


# ================================================================== 1M-EST-PROB · Reglas de la probabilidad
def venn(na, nb, nab, nfuera, ta="A", tb="B"):
    s = ["\\draw (-2.2,-1.4) rectangle (2.2,1.4);", "\\draw[fill=azul!15, fill opacity=0.8] (-0.55,0) circle (1.05);",
         "\\draw[fill=naranjo!15, fill opacity=0.8] (0.55,0) circle (1.05);", "\\draw (-0.55,0) circle (1.05) (0.55,0) circle (1.05);",
         f"\\node at (-1.0,0) {{${na}$}};", f"\\node at (0,0) {{${nab}$}};", f"\\node at (1.0,0) {{${nb}$}};",
         f"\\node at (1.8,-1.1) {{${nfuera}$}};", f"\\node at (-1.25,1.2) {{{ta}}};", f"\\node at (1.25,1.2) {{{tb}}};"]
    return E.tikz(s)


def dat_venn(r):
    a, b, ab, fu = r.randint(3, 12), r.randint(3, 12), r.randint(2, 8), r.randint(1, 8)
    ta, tb = r.choice([("Fútbol", "Tenis"), ("Inglés", "Francés"), ("Perro", "Gato"), ("Música", "Teatro")])
    return a, b, ab, fu, ta, tb


def pr_union(r, F):
    a, b, ab, fu, ta, tb = dat_venn(r)
    T = a + b + ab + fu
    p = Q(a + b + ab, T)
    fig = F(venn(a, b, ab, fu, ta, tb))
    d = tres(fr(p), [(fr(Q(a + b + 2 * ab, T)) if a + b + 2 * ab <= T else fr(Q(a + b + 2 * ab, T + ab)), "suma dos veces la intersección"),
                     (fr(Q(ab, T)), "calcula la intersección en vez de la unión"), (fr(Q(fu, T)), "calcula los que no están en ningún grupo"),
                     (fr(Q(a + b, T)), "omite la intersección")])
    return SM("02", f"El diagrama muestra cuántos estudiantes de un curso practican {ta.lower()} y/o {tb.lower()}. Se elige uno al azar. "
                    f"¿Cuál es la probabilidad de que practique {ta.lower()} o {tb.lower()}?\\\\{fig}", fr(p), d, "M", "Resolver problemas")


def pr_interseccion(r, F):
    a, b, ab, fu, ta, tb = dat_venn(r)
    T = a + b + ab + fu
    fig = F(venn(a, b, ab, fu, ta, tb))
    p = Q(ab, T)
    d = tres(fr(p), [(fr(Q(a + b + ab, T)), "calcula la unión"), (fr(Q(ab, a + ab)), "divide solo por un grupo"), (fr(Q(a, T)), "toma solo la parte exclusiva de un grupo"),
                     (fr(Q(ab, T - fu)), "no cuenta a los que están fuera de los dos grupos")])
    return SM("01", f"El diagrama muestra las preferencias de un grupo de personas. Se elige una al azar. ¿Cuál es la probabilidad de "
                    f"que prefiera {ta.lower()} y {tb.lower()} a la vez?\\\\{fig}", fr(p), d, "B")


def pr_complemento(r, F):
    a, b, ab, fu, ta, tb = dat_venn(r)
    T = a + b + ab + fu
    fig = F(venn(a, b, ab, fu, ta, tb))
    p = Q(T - (a + ab), T)
    d = tres(fr(p), [(fr(Q(a + ab, T)), "calcula la probabilidad del evento y no la de su complemento"), (fr(Q(b, T)), "cuenta solo la parte exclusiva del otro grupo"),
                     (fr(Q(fu, T)), "cuenta solo a los que están fuera de los dos grupos"), (fr(Q(T - a, T)), "olvida restar la intersección")])
    return SM("01", f"El diagrama muestra las preferencias de un grupo de personas. Se elige una al azar. ¿Cuál es la probabilidad de "
                    f"que NO prefiera {ta.lower()}?\\\\{fig}", fr(p), d, "M")


def pr_arbol_indep(r, F):
    p1 = r.choice([Q(1, 2), Q(1, 3), Q(2, 3), Q(1, 4), Q(3, 4), Q(2, 5), Q(3, 5)])
    p2 = r.choice([Q(1, 2), Q(1, 3), Q(2, 3), Q(1, 4), Q(3, 4), Q(1, 5), Q(4, 5)])
    niv = [[("$E$", m(FR(p1))), ("$F$", m(FR(1 - p1)))], [("$E$", m(FR(p2))), ("$F$", m(FR(1 - p2)))]]
    fig = F(E.arbol(niv, ancho=4.6, finales=["$EE$", "$EF$", "$FE$", "$FF$"]))
    p = p1 * (1 - p2) + (1 - p1) * p2
    d = tres(fr(p), [(fr(p1 * (1 - p2)), "considera un solo camino"), (fr(p1 + (1 - p2)), "suma las probabilidades de un camino en vez de multiplicarlas"),
                     (fr(p1 * p2 + (1 - p1) * (1 - p2)), "calcula la probabilidad de obtener dos resultados iguales"), (fr(Q(1, 2)), "supone que los resultados son igual de probables")])
    return SM("05", f"El árbol muestra un experimento de dos etapas independientes ($E$: éxito, $F$: fracaso). ¿Cuál es la "
                    f"probabilidad de obtener exactamente un éxito?\\\\{fig}", fr(p), d, "A", "Resolver problemas")


def pr_arbol_dep(r, F):
    rj, az = r.randint(2, 5), r.randint(2, 5)
    n = rj + az
    niv = [[("$R$", m(FR(Q(rj, n)))), ("$A$", m(FR(Q(az, n))))],
           [[("$R$", m(FR(Q(rj - 1, n - 1)))), ("$A$", m(FR(Q(az, n - 1))))], [("$R$", m(FR(Q(rj, n - 1)))), ("$A$", m(FR(Q(az - 1, n - 1))))]]]
    fig = F(E.arbol(niv, ancho=5.0))
    p = Q(rj, n) * Q(rj - 1, n - 1)
    d = tres(fr(p), [(fr(Q(rj, n) ** 2), "multiplica como si se devolviera la bolita"), (fr(Q(rj, n) + Q(rj - 1, n - 1)), "suma las probabilidades del camino"),
                     (fr(Q(rj, n)), "considera solo la primera extracción"), (fr(Q(rj - 1, n - 1)), "considera solo la segunda extracción")])
    return SM("04", f"Se sacan dos bolitas de una caja, una tras otra y sin devolverlas ($R$: roja, $A$: azul); el árbol muestra las "
                    f"probabilidades. ¿Cuál es la probabilidad de sacar dos rojas?\\\\{fig}", fr(p), d, "M", "Resolver problemas")


def pr_galton(r, F):
    fil = r.choice([3, 4, 5])
    k = r.randint(1, fil - 1)
    fig = F(E.galton(fil))
    c = math.comb(fil, k)
    d = tres(m(c), [(m(2 ** fil), "cuenta todos los caminos de la tabla"), (m(fil), "cuenta las filas"), (m(k + 1), "cuenta solo los caminos de borde"),
                    (m(c + 1), "cuenta un camino de más")])
    return SM("06", f"En la tabla de Galton de {fil} filas, la bolita va a la izquierda o a la derecha en cada clavo. ¿Cuántos caminos "
                    f"distintos llegan a la casilla a la que se llega con exactamente {k} movimiento{'s' if k > 1 else ''} a la derecha?\\\\{fig}",
              m(c), d, "A", "Modelar")


# ================================================================== 3M-EST-COND · Probabilidad condicional
def cd_tabla(r, F):
    for _ in range(300):
        fi, co, cel = dat_doble(r)
        i, j = r.randrange(2), r.randrange(3)
        tc = sum(cel[k][j] for k in range(2))
        p = Q(cel[i][j], tc)
        if p.denominator > 1:
            break
    fig = F(fig_doble(fi, co, cel))
    T = sum(map(sum, cel))
    d = tres(fr(p), [(fr(Q(cel[i][j], sum(cel[i]))), "condiciona por la fila en vez de la columna"), (fr(Q(cel[i][j], T)), "calcula la probabilidad de la intersección"),
                     (fr(Q(sum(cel[i]), T)), "no condiciona"), (fr(Q(tc, T)), "calcula la probabilidad de la condición")])
    return SM("01", f"La tabla muestra los resultados de una encuesta. Se elige al azar una persona que respondió «{co[j]}». ¿Cuál es la "
                    f"probabilidad de que sea de «{fi[i]}»?\\\\{fig}", fr(p), d, "M", "Resolver problemas")


def dat_arbol_cond(r):
    pa = r.choice([Q(1, 4), Q(1, 5), Q(2, 5), Q(3, 10), Q(1, 2), Q(3, 5)])
    pba = r.choice([Q(1, 2), Q(3, 4), Q(4, 5), Q(9, 10), Q(2, 3)])
    pbn = r.choice([Q(1, 10), Q(1, 5), Q(1, 4), Q(3, 10), Q(2, 5)])
    ctx = r.choice([("$A$: la persona tiene la enfermedad", "$B$: el examen da positivo"), ("$A$: el producto viene de la máquina 1", "$B$: el producto es defectuoso"),
                    ("$A$: llueve", "$B$: el bus se atrasa")])
    niv = [[("$A$", m(FR(pa))), ("$\\bar{A}$", m(FR(1 - pa)))],
           [[("$B$", m(FR(pba))), ("$\\bar{B}$", m(FR(1 - pba)))], [("$B$", m(FR(pbn))), ("$\\bar{B}$", m(FR(1 - pbn)))]]]
    return pa, pba, pbn, ctx, E.arbol(niv, ancho=5.0)


def cd_total(r, F):
    pa, pba, pbn, ctx, tz = dat_arbol_cond(r)
    fig = F(tz)
    p = pa * pba + (1 - pa) * pbn
    d = tres(fr(p), [(fr(pa * pba), "considera solo el camino que pasa por $A$"), (fr(pba + pbn), "suma las probabilidades condicionales"),
                     (fr(pba * pbn), "multiplica las dos probabilidades de $B$"), (fr(Q(pba + pbn, 2)), "promedia las probabilidades de $B$")])
    return SM("05", f"En el árbol, {ctx[0]} y {ctx[1]}. ¿Cuál es la probabilidad de $B$?\\\\{fig}", fr(p), d, "M", "Resolver problemas")


def cd_bayes(r, F):
    pa, pba, pbn, ctx, tz = dat_arbol_cond(r)
    fig = F(tz)
    pb = pa * pba + (1 - pa) * pbn
    p = pa * pba / pb
    d = tres(fr(p), [(fr(pba), "confunde $P(A\\mid B)$ con $P(B\\mid A)$"), (fr(pa * pba), "no divide por $P(B)$"), (fr(pa), "no usa la información de $B$"),
                     (fr(pa * pba / (pba + pbn)), "divide por la suma de las condicionales")])
    return SM("06", f"En el árbol, {ctx[0]} y {ctx[1]}. Si ocurrió $B$, ¿cuál es la probabilidad de que haya ocurrido $A$?\\\\{fig}",
              fr(p), d, "A", "Resolver problemas")


def cd_mult(r, F):
    pa, pba, pbn, ctx, tz = dat_arbol_cond(r)
    fig = F(tz)
    p = (1 - pa) * pbn
    d = tres(fr(p), [(fr(pbn), "da la probabilidad condicional en vez de la conjunta"), (fr((1 - pa) + pbn), "suma las probabilidades del camino"),
                     (fr(pa * pba), "toma el camino de $A$ en vez del de $\\bar{A}$"), (fr(1 - pa), "considera solo la primera etapa")])
    return SM("03", f"En el árbol, {ctx[0]} y {ctx[1]}. ¿Cuál es la probabilidad de que no ocurra $A$ y sí ocurra $B$?\\\\{fig}",
              fr(p), d, "M", "Resolver problemas")


def cd_indep(r, F):
    fi, co = r.choice(FILAS), r.choice(COLS)[:2]
    indep = r.random() < 0.5
    a, b = r.randint(2, 5), r.randint(2, 5)
    k = r.choice([2, 3])
    cel = [[a * 2, b * 2], [a * k, b * k]] if indep else [[a * 2, b * 2], [a * k + 1, b * k]]
    filas = [[f] + row + [sum(row)] for f, row in zip(fi, cel)]
    tot = [cel[0][0] + cel[1][0], cel[0][1] + cel[1][1]]
    filas.append(["Total"] + tot + [sum(tot)])
    fig = F(E.tabla([""] + list(co) + ["Total"], filas, linea_total=True))
    si = f"Son independientes, porque $P(\\text{{{co[0]}}}\\mid \\text{{{fi[0]}}})=P(\\text{{{co[0]}}})$."
    no = f"No son independientes, porque $P(\\text{{{co[0]}}}\\mid \\text{{{fi[0]}}})\\neq P(\\text{{{co[0]}}})$."
    c = si if indep else no
    d = [(no if indep else si, "compara mal las probabilidades"), ("Son independientes, porque las filas tienen totales distintos.", "usa un criterio que no corresponde"),
         ("No se puede saber sin conocer la probabilidad de la intersección.", "no ve que la tabla entrega todas las probabilidades")]
    return SM("04", f"Según la tabla, ¿los eventos «{fi[0]}» y «{co[0]}» son independientes?\\\\{fig}", c, d, "A", "Argumentar")


# ================================================================== 3M-EST-DISP · Dispersión
def di_rango(r, F):
    ini = r.randint(2, 6)
    vals = [ini + i for i in range(6)]  # antes r.randint en cada valor: eje desordenado (corregido 03-12-2026)
    fs = [r.randint(0, 4) for _ in vals]
    fs[0] = fs[0] or 1
    fs[-1] = fs[-1] or 1
    xs = expandir(vals, fs)
    fig = F(E.puntos(vals, fs, ancho=5.0, titulo=r.choice(["Puntaje", "Edad (años)", "N.° de respuestas correctas"])))
    rg = max(xs) - min(xs)
    d = tres(m(rg), [(m(max(fs) - min(fs)), "resta las frecuencias"), (m(max(xs)), "da el valor máximo"), (m(len(xs)), "cuenta los datos"),
                     (m(rg + 1), "cuenta los valores del eje en vez de restar")])
    return SM("01", f"Cada punto del diagrama es un dato. ¿Cuál es el rango?\\\\{fig}", m(rg), d, "B")


def di_varianza(r, F):
    for _ in range(500):
        ini = r.randint(1, 4)
        vals = [ini + 2 * i for i in range(4)]  # antes r.randint en cada valor (corregido 03-12-2026)
        fs = [r.randint(1, 3) for _ in vals]
        xs = expandir(vals, fs)
        mu = Q(sum(xs), len(xs))
        var = sum((x - mu) ** 2 for x in xs) / len(xs)
        if mu.denominator == 1 and var.denominator == 1 and len(xs) <= 10:
            break
    else:
        return None
    var = int(var)
    fig = F(E.puntos(vals, fs, ancho=4.6))
    sd = math.isqrt(var) if math.isqrt(var) ** 2 == var else None
    d = tres(m(var), [(m(N(Q(sum(abs(x - mu) for x in xs), len(xs)), 2)), "calcula la desviación media"), (m(sd) if sd else m(N(math.sqrt(var), 2)), "calcula la desviación estándar"),
                      (m(N(Q(sum((x - mu) ** 2 for x in xs), len(xs) - 1), 2)), "divide por $n-1$"), (m(sum((x - mu) ** 2 for x in xs)), "no divide por la cantidad de datos")])
    return SM("03", f"Cada punto del diagrama es un dato. ¿Cuál es la varianza de los datos (dividiendo por $n$)?\\\\{fig}", m(var), d, "A",
              "Resolver problemas")


def di_desv_media(r, F):
    for _ in range(500):
        vals = [r.randint(2, 5) + i * r.choice([1, 2]) for i in range(5)]
        vals = sorted(set(vals))
        fs = [r.randint(1, 3) for _ in vals]
        xs = expandir(vals, fs)
        mu = Q(sum(xs), len(xs))
        dm = Q(sum(abs(x - mu) for x in xs), len(xs))
        if mu.denominator == 1 and finita(dm, 1) and dm.denominator > 1:
            break
    else:
        return None
    fig = F(E.barras([str(v) for v in vals], fs, titulo_y="Frecuencia", titulo_x="Valor", ancho=4.6, alto=2.6, paso=1))
    d = tres(m(N(dm, 1)), [(m(N(Q(sum(abs(v - mu) for v in vals), len(vals)), 2)), "no pondera por las frecuencias"), (m(mu), "da la media"),
                           (m(N(sum((x - mu) ** 2 for x in xs) / len(xs), 2)), "calcula la varianza"), (m(N(dm + 1, 1)), "se equivoca al sumar las distancias")])
    return SM("02", f"El gráfico muestra la frecuencia de cada valor. ¿Cuál es la desviación media respecto de la media?\\\\{fig}",
              m(N(dm, 1)), d, "A", "Resolver problemas")


def di_comparar(r, F):
    base = r.randint(3, 5)
    vals = [base + i for i in range(7)]
    conc = [0, 1, 3, 5, 3, 1, 0]
    disp = [2, 2, 2, 1, 2, 2, 2]
    if r.random() < 0.5:
        a, b, mas = conc, disp, "B"
    else:
        a, b, mas = disp, conc, "A"
    fa, fb = E.puntos(vals, a, ancho=3.6, titulo="Grupo A"), E.puntos(vals, b, ancho=3.6, titulo="Grupo B")
    fig = F(fa + "\\quad " + fb)
    otro = "A" if mas == "B" else "B"
    c = f"El grupo {mas}, porque sus datos están más alejados de la media."
    d = [(f"El grupo {otro}, porque sus datos están más alejados de la media.", "confunde cuál grupo está más concentrado"),
         ("Ninguno, porque los dos grupos tienen la misma media.", "cree que igual media implica igual dispersión"),
         (f"El grupo {otro}, porque tiene la columna de puntos más alta.", "confunde la moda con la dispersión")]
    return SM("06", f"Los diagramas muestran los datos de dos grupos con la misma media. ¿Qué grupo tiene mayor desviación estándar?\\\\{fig}",
              c, d, "M", "Argumentar")


def di_ric_caja(r, F):
    g = po_caja_ric(r, F)
    if g:
        g["sub"] = "01"
    return g


def di_desv_estandar(r, F):
    for _ in range(800):
        vals = sorted(r.sample(range(1, 13), 3))
        fs = [r.randint(1, 4) for _ in vals]
        xs = expandir(vals, fs)
        mu = Q(sum(xs), len(xs))
        var = sum((x - mu) ** 2 for x in xs) / len(xs)
        if mu.denominator == 1 and var.denominator == 1 and var > 0 and math.isqrt(int(var)) ** 2 == var:
            break
    else:
        return None
    var = int(var)
    sd = math.isqrt(var)
    fig = F(E.barras([str(v) for v in vals], fs, titulo_y="Frecuencia", titulo_x="Valor", ancho=3.8, alto=2.6, paso=1))
    d = tres(m(sd), [(m(var), "da la varianza"), (m(max(xs) - min(xs)), "da el rango"), (m(mu), "da la media"), (m(sd + 1), "se equivoca al calcular la varianza")])
    return SM("05", f"El gráfico muestra la frecuencia de cada valor. ¿Cuál es la desviación estándar de los datos (dividiendo por $n$)?\\\\{fig}",
              m(sd), d, "A", "Resolver problemas")


# ================================================================== 4M-EST-NORM · Distribución normal
CTX_NORM = [("la estatura (en cm) de los adultos de una ciudad", 170, 8), ("la masa (en g) de las manzanas de una cosecha", 150, 10),
            ("el puntaje de un ensayo nacional", 600, 50), ("la duración (en horas) de unas ampolletas", 900, 60),
            ("el tiempo (en minutos) de un viaje diario", 40, 5)]
REGLA = {1: Q(68, 100), 2: Q(95, 100), 3: Q(997, 1000)}


def nm_regla(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    k = r.choice([1, 2])
    fig = F(E.normal(mu, s, mu - k * s, mu + k * s, ancho=5.4, alto=2.0))
    p = REGLA[k]
    otros = [REGLA[j] for j in (1, 2, 3) if j != k]
    d = tres(m(f"{N(p * 100, 1)}\\%"), [(m(f"{N(o * 100, 1)}\\%"), "usa otro tramo de la regla 68-95-99,7") for o in otros] +
             [(m(f"{N(p * 50, 1)}\\%"), "considera solo un lado de la media")])
    return SM("03", f"La curva representa {ctx}, con media ${N(mu)}$ y desviación estándar ${N(s)}$. Según la regla 68-95-99,7, "
                    f"¿qué porcentaje aproximado de los datos está en la región sombreada?\\\\{fig}", m(f"{N(p * 100, 1)}\\%"), d, "M")


def nm_mitad(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    k = r.choice([1, 2])
    fig = F(E.normal(mu, s, mu, mu + k * s, ancho=5.4, alto=2.0))
    p = REGLA[k] / 2
    d = tres(m(f"{N(p * 100, 2)}\\%"), [(m(f"{N(REGLA[k] * 100, 1)}\\%"), "usa el tramo completo, a ambos lados de la media"),
                                        (m(f"{N(REGLA[3 - k] * 50, 2)}\\%"), "usa otro tramo de la regla"), (m("50\\%"), "considera toda la mitad derecha")])
    return SM("03", f"La curva representa {ctx}, con media ${N(mu)}$ y desviación estándar ${N(s)}$. ¿Qué porcentaje aproximado de "
                    f"los datos está en la región sombreada?\\\\{fig}", m(f"{N(p * 100, 2)}\\%"), d, "M", "Resolver problemas")


def nm_cola(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    k = r.choice([1, 2])
    lado = r.choice(["der", "izq"])
    fig = F(E.normal(mu, s, mu + k * s if lado == "der" else None, None if lado == "der" else mu - k * s, ancho=5.4, alto=2.0))
    p = (1 - REGLA[k]) / 2
    d = tres(m(f"{N(p * 100, 1)}\\%"), [(m(f"{N((1 - REGLA[k]) * 100, 1)}\\%"), "cuenta las dos colas"), (m(f"{N(REGLA[k] * 100, 1)}\\%"), "da el porcentaje central"),
                                        (m(f"{N((1 - REGLA[3 - k]) * 50, 2)}\\%"), "usa otro tramo de la regla")])
    return SM("08", f"La curva representa {ctx}, con media ${N(mu)}$ y desviación estándar ${N(s)}$. ¿Qué porcentaje aproximado de "
                    f"los datos está en la región sombreada?\\\\{fig}", m(f"{N(p * 100, 1)}\\%"), d, "A", "Resolver problemas")


def nm_parametros(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    fig = F(E.normal(mu, s, ancho=5.4, alto=2.0))
    d = tres(m(N(s)), [(m(N(2 * s)), "mide la distancia entre dos marcas no consecutivas"), (m(N(mu)), "da la media"), (m(N(3 * s)), "toma la distancia de la media al extremo del eje"),
                       (m(N(s / 2)), "divide la distancia entre marcas por dos")])
    return SM("02", f"La curva normal representa {ctx}; las marcas del eje están a una desviación estándar de distancia. ¿Cuál es la "
                    f"desviación estándar?\\\\{fig}", m(N(s)), d, "B")


def nm_z(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    z = r.choice([Q(-2), Q(-1), Q(1), Q(2), Q(-3, 2), Q(3, 2), Q(1, 2), Q(-1, 2)])
    x = mu + z * s
    fig = F(E.normal(mu, s, ancho=5.4, alto=2.0, rotulos=[(float(z), f"$x={N(x)}$")]))
    d = tres(m(N(z)), [(m(N(-z)), "resta la media menos el valor"), (m(N(x - mu)), "no divide por la desviación estándar"), (m(N(z * s / mu, 2)) if mu else None, "divide por la media"),
                       (m(N(z + 1)), "cuenta mal las desviaciones estándar")])
    return SM("05", f"La curva representa {ctx}; las marcas del eje están a una desviación estándar de distancia. ¿Cuál es el valor $z$ "
                    f"estandarizado del dato marcado?\\\\{fig}", m(N(z)), d, "M", "Resolver problemas")


def nm_simetria(r, F):
    ctx, mu, s = r.choice(CTX_NORM)
    fig = F(E.normal(mu, s, None, mu, ancho=5.4, alto=2.0))
    d = [(m("68\\%"), "confunde con el tramo de una desviación estándar"), (m("95\\%"), "confunde con el tramo de dos desviaciones estándar"),
         (m("34\\%"), "toma solo una desviación estándar bajo la media")]
    return SM("01", f"La curva representa {ctx}, con media ${N(mu)}$. ¿Qué parte de los datos está en la región sombreada?\\\\{fig}",
              m("50\\%"), d, "B", "Argumentar")


# ================================================================== tabla de plantillas
PLANTILLAS = {
    "7B-EST-MTC": [mtc_media_barras, mtc_moda_barras, mtc_mediana_puntos, mtc_rango_lineas, mtc_media_lineas, mtc_atipico, mtc_comparar],
    "7B-EST-PROB": [pb_ruleta_par, pb_ruleta_pct, pb_experimental, pb_arbol, pb_bolitas],
    "8B-EST-POS": [po_caja_dato, po_caja_ric, po_caja_porcentaje, po_caja_comparar, po_puntos_cuartil],
    "8B-EST-COMB": [co_arbol_contar, co_caminos, co_dos_ruletas, co_arbol_prob],
    "1M-EST-AGRU": [ag_leer, ag_total, ag_modal, ag_marca, ag_media, ag_porcentaje, ag_mediana_iv],
    "1M-EST-DOS": [do_celda, do_pct_fila, do_tendencia, do_contar, do_dos_grupos],
    "1M-EST-PROB": [pr_union, pr_interseccion, pr_complemento, pr_arbol_indep, pr_arbol_dep, pr_galton],
    "3M-EST-COND": [cd_tabla, cd_total, cd_bayes, cd_mult, cd_indep],
    "3M-EST-DISP": [di_rango, di_varianza, di_desv_media, di_comparar, di_ric_caja, di_desv_estandar],
    "4M-EST-NORM": [nm_regla, nm_mitad, nm_cola, nm_parametros, nm_z, nm_simetria],
}
PLANTILLAS = {k: (v, None) for k, v in PLANTILLAS.items()}
META = 0.40
