"""datos_graficos_7b.py · Preguntas con gráficos para 7B-EST-TABL (tablas de frecuencia y gráficos).

Encargo del docente (19-11-2026): el banco de este contenido debe trabajar con gráficos de verdad, de varios tipos.
Agrega, con datos al azar (semilla fija) y respuestas calculadas:
- 40 ítems de selección múltiple con gráfico o tabla dibujada: barras (simples, horizontales y dobles), pictograma,
  circular, líneas (una y dos series), histograma, polígono de frecuencias y tablas de frecuencia; leer, comparar,
  calcular desde el gráfico, elegir el gráfico que corresponde a una tabla y detectar gráficos engañosos.
- Ejercicios de desarrollo con gráfico (varias preguntas sobre el mismo gráfico).
- Preguntas abiertas: construir el gráfico (la solución trae el gráfico correcto) e interpretar o elegir gráficos
  (la solución trae una respuesta modelo).
- Figuras para la guía teórico-práctica (contenido/datos/7B/tablas/teoria_ampliada.json, campo figuras).
El enunciado nunca repite los datos que el estudiante debe leer del gráfico, y los gráficos siguen las reglas de
est_graficos.py (ningún texto tapa la información).

Lo agregado lleva "origen": "graficos" y es idempotente: al volver a ejecutarlo, primero quita lo que agregó.
Va después de datos_items.py y datos_ampliacion.py.
Uso (desde la raíz):  python3 herramientas/fabricas/datos_graficos_7b.py"""
import json
import os
import random
import re
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from est import FR, N, R, tabla  # noqa: E402
import est_graficos as G  # noqa: E402

COD = "7B-EST-TABL"
CARPETA = os.path.join(G.RAIZ, "contenido", "datos", "7B", "tablas")
ORIGEN = "graficos"
TRAS_FIG = re.compile(r"\]\]\\\\ ?")
F = G.Reg(COD)


def m(x):
    return f"${x}$"


def nn(v):
    return m(N(v))


def pc(v):
    return m(N(v) + "\\%")


# ------------------------------------------------------------------ contextos
CTX_BARRAS = [
    ("el deporte favorito de un curso", "estudiantes", ["Fútbol", "Básquetbol", "Vóleibol", "Atletismo", "Natación"], "Deporte"),
    ("la fruta preferida en una encuesta del colegio", "estudiantes", ["Manzana", "Plátano", "Naranja", "Frutilla", "Uva"], "Fruta"),
    ("el medio de transporte para llegar al colegio", "estudiantes", ["Bus", "Auto", "A pie", "Bicicleta", "Metro"], "Transporte"),
    ("la mascota que tienen las familias de un curso", "familias", ["Perro", "Gato", "Pez", "Ave", "Conejo"], "Mascota"),
    ("las empanadas vendidas en un almacén durante las Fiestas Patrias", "empanadas", ["Pino", "Queso", "Mariscos", "Napolitana", "Pollo"], "Tipo"),
    ("los libros prestados por la biblioteca según su género", "libros", ["Novela", "Cómic", "Poesía", "Ciencia", "Historia"], "Género"),
    ("el instrumento que eligen los estudiantes del taller de música", "estudiantes", ["Guitarra", "Flauta", "Piano", "Batería", "Violín"], "Instrumento"),
]
CTX_DOBLE = [
    ("la actividad extraprogramática elegida por los 7° básicos", ["Ajedrez", "Teatro", "Robótica", "Coro"], ("7°A", "7°B"), "estudiantes"),
    ("el sabor de helado preferido por niños y adultos", ["Chocolate", "Vainilla", "Frutilla", "Lúcuma"], ("Niños", "Adultos"), "personas"),
    ("los libros leídos en marzo y abril por cuatro cursos", ["7°A", "7°B", "7°C", "7°D"], ("Marzo", "Abril"), "libros"),
    ("las personas que asistieron cada día al gimnasio de un club", ["Lunes", "Martes", "Jueves", "Viernes"], ("Mujeres", "Hombres"), "personas"),
]
CTX_LINEAS = [
    ("la lluvia caída en Temuco", "milímetros", "mm", ["Ene", "Feb", "Mar", "Abr", "May", "Jun"], 10),
    ("las visitas a la biblioteca del colegio", "visitas", "Visitas", ["Mar", "Abr", "May", "Jun", "Jul", "Ago"], 20),
    ("las bicicletas vendidas por una tienda", "bicicletas", "Ventas", ["Jul", "Ago", "Sep", "Oct", "Nov", "Dic"], 5),
    ("la cantidad de turistas en un camping (en cientos)", "cientos de turistas", "Cientos", ["Oct", "Nov", "Dic", "Ene", "Feb", "Mar"], 2),
]
MESES = {"Ene": "enero", "Feb": "febrero", "Mar": "marzo", "Abr": "abril", "May": "mayo", "Jun": "junio", "Jul": "julio",
         "Ago": "agosto", "Sep": "septiembre", "Oct": "octubre", "Nov": "noviembre", "Dic": "diciembre"}
CTX_HIST = [
    ("las estaturas (en cm) de los estudiantes de 7° básico", "Estatura (cm)", "estudiantes", 135, 5, "una estatura"),
    ("los minutos diarios que usan el celular los estudiantes de un curso", "Minutos", "estudiantes", 0, 30, "un tiempo de uso"),
    ("las masas (en kg) de las mochilas de un curso", "Masa (kg)", "mochilas", 2, 1, "una masa"),
    ("los puntajes obtenidos en una prueba de 60 puntos", "Puntaje", "estudiantes", 30, 5, "un puntaje"),
]
CTX_CIRC = [
    ("el destino de las vacaciones de invierno de un grupo de familias", ["Playa", "Campo", "Sur", "Ciudad", "Norte"], "familias"),
    ("la forma en que los estudiantes del colegio estudian para las pruebas", ["Resúmenes", "Ejercicios", "Videos", "En grupo", "Otra"], "estudiantes"),
    ("el gasto mensual de una familia", ["Alimentación", "Vivienda", "Transporte", "Educación", "Otros"], "pesos"),
    ("la música preferida en una encuesta de la radio escolar", ["Pop", "Reguetón", "Rock", "Cumbia", "Clásica"], "auditores"),
]
CTX_PICTO = [
    ("los litros de leche que vendió un almacén cada día", ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"], "litros"),
    ("los árboles plantados por cada curso en el Día del Medio Ambiente", ["5° básico", "6° básico", "7° básico", "8° básico"], "árboles"),
    ("los kilos de papel reciclados por cada curso", ["7°A", "7°B", "7°C", "7°D"], "kilos"),
]


ROT = {}


def elegir(r, lista):
    """Contextos en rotación (barajados): no se repite uno hasta haber usado todos."""
    k = id(lista)
    if not ROT.get(k):
        ROT[k] = r.sample(lista, len(lista))
    return ROT[k].pop()


def dat_barras(r, n=None, paso=None):
    """Contexto, categorías, valores (múltiplos del paso, distintos) y paso."""
    ctx, uni, cats, tx = elegir(r, CTX_BARRAS)
    n = n or r.choice([4, 5])
    paso = paso or r.choice([1, 2, 5])
    cats = r.sample(cats, n)
    vals = [paso * v for v in r.sample(range(1, 10), n)]
    return ctx, uni, cats, tx, vals, paso


FEM = re.compile(r"([Cc])uántos (empanadas|familias|personas|bicicletas|visitas|mochilas|mascotas)\b")
FEM2 = re.compile(r"\blos (empanadas|familias|personas|bicicletas|visitas|mochilas|mascotas)\b")


def genero(t):
    return FEM2.sub(r"las \1", FEM.sub(r"\1uántas \2", t))


def SM(sub, enun, correcta, dist, dif, hab="Representar"):
    enun = genero(enun)
    alts = [correcta] + [a for a, _ in dist]
    if len(set(alts)) != 4:
        return None
    return {"sub": sub, "enun": enun, "c": correcta, "d": dist, "dif": dif, "hab": hab}


def tres(correcta, cands):
    """Los tres primeros distractores distintos de la correcta y entre sí (candidatos [(alt, error)])."""
    out, vistos = [], {correcta}
    for a, e in cands:
        if a not in vistos:
            out.append((a, e))
            vistos.add(a)
    return out[:3] if len(out) >= 3 else None


# ================================================================== ítems de selección múltiple
def sm_leer_barra(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, paso=r.choice([2, 5]))
    i = r.randrange(len(cats))
    j = (i + 1) % len(cats)
    v = vals[i]
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    d = tres(nn(v), [(nn(vals[j]), "lee la barra de al lado"), (nn(v // paso), "cuenta las líneas de la rejilla en vez de leer la escala"),
                     (nn(v + paso), "lee la línea de la rejilla que está sobre la barra"), (nn(v - paso), "lee la línea que está bajo la barra")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Cuántos {uni} corresponden a {cats[i]}?\\\\{fig}", nn(v), d, "B")


def sm_diferencia_barras(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r)
    i, j = sorted(r.sample(range(len(cats)), 2), key=lambda k: -vals[k])
    a, b = vals[i], vals[j]
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    d = tres(nn(a - b), [(nn(a + b), "suma las dos frecuencias en vez de restarlas"), (nn(a), "da solo la frecuencia mayor"),
                         (nn(b), "da solo la frecuencia menor"), (nn(a - b + paso), "lee mal una de las barras")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Cuántos {uni} más tiene {cats[i]} que {cats[j]}?\\\\{fig}", nn(a - b), d, "B")


def sm_total_barras(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r)
    t = sum(vals)
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    d = tres(nn(t), [(nn(t - min(vals)), "omite la barra más baja"), (nn(max(vals)), "da solo la frecuencia mayor"),
                     (nn(len(vals)), "cuenta las categorías en vez de sumar las frecuencias"), (nn(t + paso), "lee mal una barra")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Cuántos {uni} hay en total?\\\\{fig}", nn(t), d, "M")


def sm_porcentaje_barras(r):
    for _ in range(200):
        ctx, uni, cats, tx, vals, paso = dat_barras(r, paso=r.choice([1, 2, 5]))
        t = sum(vals)
        i = r.randrange(len(cats))
        p = Q(100 * vals[i], t)
        if p.denominator == 1 and t not in (100,) and vals[i] != p:
            break
    else:
        return None
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    d = tres(pc(p), [(pc(vals[i]), "confunde la frecuencia con el porcentaje"),
                     (pc(Q(100, len(cats))) if Q(100, len(cats)).denominator == 1 else pc(p + 5), "supone que todas las categorías tienen la misma parte"),
                     (pc(100 - p), "calcula el porcentaje del resto"), (pc(p * 2), "divide por la mitad del total")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Qué porcentaje del total corresponde a {cats[i]}?\\\\{fig}", pc(p), d, "M")


def sm_fraccion_barras(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, n=5)
    t = sum(vals)
    i, j = r.sample(range(5), 2)
    q = Q(vals[i] + vals[j], t)
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    d = tres(m(FR(q)), [(m(FR(Q(vals[i], t))), "considera solo una de las dos categorías"),
                        (m(FR(Q(vals[i] + vals[j], t - vals[i] - vals[j]))), "compara con el resto en vez del total"),
                        (m(FR(Q(vals[i] + vals[j], 100))), "divide por 100 en vez del total"),
                        (m(FR(Q(vals[j], t))), "considera solo una de las dos categorías")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Qué fracción del total corresponde a {cats[i]} y {cats[j]} juntos?\\\\{fig}", m(FR(q)), d, "A")


def sm_barras_h(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, n=5, paso=r.choice([2, 5]))
    orden = sorted(range(5), key=lambda k: vals[k])
    menor, mayor, seg = orden[0], orden[-1], orden[1]
    fig = F(G.barras_h(cats, vals, paso, titulo_x=f"N.° de {uni}"))
    pide = r.choice(["menor", "mayor"])
    if pide == "menor":
        c = cats[menor]
        d = [(cats[mayor], "confunde la barra más larga con la menor frecuencia"), (cats[seg], "compara mal las dos barras más cortas"),
             (cats[0] if 0 not in (menor, mayor, seg) else cats[orden[2]], "elige la primera categoría del gráfico")]
    else:
        c = cats[mayor]
        d = [(cats[menor], "confunde la barra más corta con la mayor frecuencia"), (cats[orden[-2]], "compara mal las dos barras más largas"),
             (cats[orden[2]] if orden[2] != orden[-2] else cats[orden[1]], "elige una barra del medio")]
    d = tres(c, d)
    return d and SM("05", f"El gráfico muestra {ctx}. ¿Qué categoría tiene la {pide} frecuencia?\\\\{fig}", c, d, "B")


def dat_doble(r):
    ctx, cats, ley, uni = elegir(r, CTX_DOBLE)
    paso = r.choice([2, 5])
    while True:
        v1 = [paso * x for x in r.sample(range(1, 9), 4)]
        v2 = [paso * x for x in r.sample(range(1, 9), 4)]
        dif = [abs(a - b) for a, b in zip(v1, v2)]
        if len(set(dif)) == 4 and min(dif) > 0:
            return ctx, cats, ley, uni, paso, v1, v2, dif


def sm_doble_mayor_dif(r):
    ctx, cats, ley, uni, paso, v1, v2, dif = dat_doble(r)
    k = max(range(4), key=lambda i: dif[i])
    alta = max(range(4), key=lambda i: max(v1[i], v2[i]))
    chica = min(range(4), key=lambda i: dif[i])
    fig = F(G.barras_dobles(cats, v1, v2, paso, ley, titulo_y=f"N.° de {uni}"))
    otros = [i for i in range(4) if i not in (k, alta, chica)]
    d = tres(cats[k], [(cats[alta], "elige la categoría con la barra más alta"), (cats[chica], "elige la menor diferencia"),
                       *[(cats[i], "compara mal la altura de las barras") for i in otros + [alta, chica]]])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿En qué categoría es mayor la diferencia entre {ley[0]} y {ley[1]}?\\\\{fig}",
                    cats[k], d, "M")


def sm_doble_total(r):
    ctx, cats, ley, uni, paso, v1, v2, dif = dat_doble(r)
    t1, t2 = sum(v1), sum(v2)
    if t1 == t2:
        return None
    g, o = (0, 1) if t1 > t2 else (1, 0)
    tt = (t1, t2)
    fig = F(G.barras_dobles(cats, v1, v2, paso, ley, titulo_y=f"N.° de {uni}"))
    d = tres(nn(abs(t1 - t2)), [(nn(tt[g]), "da el total del grupo mayor"), (nn(t1 + t2), "suma los dos grupos"),
                                (nn(max(dif)), "da solo la mayor diferencia de una categoría"), (nn(abs(t1 - t2) + paso), "lee mal una barra")])
    return d and SM("05", f"El gráfico muestra {ctx}. En total, ¿cuántos {uni} más hay en {ley[g]} que en {ley[o]}?\\\\{fig}",
                    nn(abs(t1 - t2)), d, "M")


def sm_doble_cuenta(r):
    ctx, cats, ley, uni, paso, v1, v2, dif = dat_doble(r)
    c = sum(1 for a, b in zip(v1, v2) if a > b)
    fig = F(G.barras_dobles(cats, v1, v2, paso, ley, titulo_y=f"N.° de {uni}"))
    d = tres(nn(c), [(nn(4 - c), f"cuenta las categorías donde {ley[1]} supera a {ley[0]}"), (nn(4), "cuenta todas las categorías"),
                     (nn(c + 1), "cuenta una categoría de más"), (nn(max(c - 1, 0)), "omite una categoría"), (nn(0), "no compara las barras")])
    return d and SM("05", f"El gráfico muestra {ctx}. ¿En cuántas categorías {ley[0]} supera a {ley[1]}?\\\\{fig}", nn(c), d, "A",
                    hab="Argumentar")


def dat_picto(r):
    ctx, cats, uni = elegir(r, CTX_PICTO)
    u = r.choice([2, 4, 10])
    vals = [u * x // 2 for x in r.sample(range(2, 13), len(cats))]
    return ctx, cats, uni, u, vals


def sm_picto(r):
    ctx, cats, uni, u, vals = dat_picto(r)
    cands = [i for i in range(len(cats)) if (2 * vals[i] // u) % 2 == 1]
    if not cands:
        return None
    i = r.choice(cands)
    v = vals[i]
    iconos = Q(2 * v, u) / 2
    fig = F(G.pictograma(cats, vals, u, uni))
    d = tres(nn(v), [(nn(int(iconos) + 1), "cuenta los íconos sin multiplicar por el valor de cada uno"),
                     (nn((int(iconos) + 1) * u), "cuenta el medio ícono como uno entero"), (nn(int(iconos) * u), "no cuenta el medio ícono"),
                     (nn(v + u), "cuenta un ícono de más")])
    return d and SM("05", f"El pictograma muestra {ctx}. ¿Cuántos {uni} corresponden a {cats[i]}?\\\\{fig}", nn(v), d, "B")


def sm_picto_dif(r):
    ctx, cats, uni, u, vals = dat_picto(r)
    i = max(range(len(cats)), key=lambda k: vals[k])
    j = min(range(len(cats)), key=lambda k: vals[k])
    a, b = vals[i], vals[j]
    ia, ib = Q(2 * a, u) / 2, Q(2 * b, u) / 2
    fig = F(G.pictograma(cats, vals, u, uni))
    d = tres(nn(a - b), [(m(N(ia - ib)), "resta íconos sin multiplicar por su valor"), (nn(a + b), "suma en vez de restar"),
                         (nn(a), "da solo el valor mayor"), (nn(a - b + u // 2), "lee mal un medio ícono")])
    return d and SM("05", f"El pictograma muestra {ctx}. ¿Cuál es la diferencia entre el valor más alto y el más bajo?\\\\{fig}",
                    nn(a - b), d, "M")


def dat_circ(r):
    ctx, cats, uni = elegir(r, CTX_CIRC)
    n = r.choice([4, 5])
    for _ in range(500):
        ps = [5 * x for x in r.sample(range(2, 12), n - 1)]
        u = 100 - sum(ps)
        if u >= 10 and u % 5 == 0 and u not in ps:
            ps.append(u)
            return ctx, r.sample(cats, n), uni, ps
    return None


def sm_circ_cantidad(r):
    x = dat_circ(r)
    if not x:
        return None
    ctx, cats, uni, ps = x
    T = r.choice([200, 400, 500, 600, 800]) if uni != "pesos" else r.choice([800000, 1200000, 1000000])
    i = r.randrange(len(cats))
    v = Q(ps[i] * T, 100)
    if v.denominator != 1:
        return None
    fig = F(G.circular(cats, ps))
    f = (lambda z: m("\\$" + N(z))) if uni == "pesos" else nn
    d = tres(f(v), [(f(ps[i]), "confunde el porcentaje con la cantidad"), (f(Q(T, len(cats))), "reparte el total en partes iguales"),
                    (f(T - v), "calcula la cantidad del resto"), (f(v * 2), "calcula mal el porcentaje")])
    pre = f"Si el total es {f(T)}" + ("" if uni == "pesos" else f" {uni}")
    return d and SM("06", f"El gráfico muestra {ctx}. {pre}, ¿cuánto corresponde a {cats[i]}?\\\\{fig}", f(v), d, "M",
                    hab="Resolver problemas")


def sm_circ_angulo(r):
    x = dat_circ(r)
    if not x:
        return None
    ctx, cats, uni, ps = x
    i = r.randrange(len(cats))
    a = Q(36 * ps[i], 10)
    fig = F(G.circular(cats, ps))
    g = lambda z: m(N(z) + "^\\circ")  # noqa: E731
    d = tres(g(a), [(g(ps[i]), "confunde el porcentaje con los grados"), (g(Q(360, len(cats))), "supone sectores iguales"),
                    (g(Q(18 * ps[i], 10)), "usa $180^\\circ$ como ángulo completo"), (g(360 - a), "calcula el ángulo del resto")])
    return d and SM("06", f"El gráfico circular muestra {ctx}. ¿Cuánto mide el ángulo central del sector {cats[i]}?\\\\{fig}", g(a), d, "M")


def sm_circ_total(r):
    x = dat_circ(r)
    if not x or x[2] == "pesos":
        return None
    ctx, cats, uni, ps = x
    i = r.randrange(len(cats))
    T = r.choice([40, 60, 80, 120, 200, 300])
    k = Q(ps[i] * T, 100)
    if k.denominator != 1 or k < 4:
        return None
    fig = F(G.circular(cats, ps))
    d = tres(nn(T), [(nn(Q(k * ps[i], 100)) if Q(k * ps[i], 100).denominator == 1 else nn(k + ps[i]), "calcula el porcentaje de la cantidad en vez del total"),
                     (nn(k * len(cats)), "supone que todos los sectores tienen la misma cantidad"),
                     (nn(k + 100 - ps[i]), "suma porcentajes con cantidades"), (nn(100), "cree que el total es siempre 100")])
    return d and SM("06", f"El gráfico muestra {ctx}. Si {cats[i]} corresponde a {nn(k)} {uni}, ¿cuántos {uni} hay en total?\\\\{fig}",
                    nn(T), d, "A", hab="Resolver problemas")


def dat_lineas(r, series=1):
    ctx, uni, ty, cats, paso = elegir(r, CTX_LINEAS)
    out = []
    for _ in range(series):
        while True:
            vs = [paso * r.randint(1, 9) for _ in cats]
            difs = [b - a for a, b in zip(vs, vs[1:])]
            choca = out and any(x == y for x, y in zip(vs, out[0]))  # dos series: nunca el mismo punto
            if len(set(vs)) >= 5 and len(set(difs)) == len(difs) and 0 not in difs and max(difs) > 0 > min(difs) and not choca:
                break
        out.append(vs)
    return ctx, uni, ty, cats, paso, out


def sm_lineas_mes(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    i = r.randrange(len(cats))
    if vs.count(vs[i]) > 1:
        return None
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    mes = MESES[cats[i]]
    v = vs[i]
    d = tres(nn(v), [(nn(vs[(i + 1) % len(vs)]), "lee el punto del mes siguiente"), (nn(v + paso), "lee la línea de la rejilla de arriba"),
                     (nn(v - paso), "lee la línea de la rejilla de abajo"), (nn(v // paso), "cuenta líneas de la rejilla")])
    return d and SM("08", f"El gráfico muestra {ctx} durante seis meses. ¿Cuál fue el valor de {mes}?\\\\{fig}", nn(v), d, "B")


def sm_lineas_max(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    if vs.count(max(vs)) > 1 or vs.count(min(vs)) > 1:
        return None
    i, j = vs.index(max(vs)), vs.index(min(vs))
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    otros = [k for k in range(len(vs)) if k not in (i, j)]
    d = tres(MESES[cats[i]].capitalize(), [(MESES[cats[j]].capitalize(), "confunde el punto más alto con el más bajo"),
                                           (MESES[cats[-1]].capitalize(), "elige el último mes del gráfico"),
                                           *[(MESES[cats[k]].capitalize(), "compara mal la altura de los puntos") for k in otros]])
    return d and SM("08", f"El gráfico muestra {ctx}. ¿En qué mes se registró el valor más alto?\\\\{fig}",
                    MESES[cats[i]].capitalize(), d, "B")


def sm_lineas_aumento(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    difs = [b - a for a, b in zip(vs, vs[1:])]
    k = max(range(5), key=lambda i: difs[i])
    kb = min(range(5), key=lambda i: difs[i])
    km = max(range(6), key=lambda i: vs[i])
    tramo = lambda i: f"Entre {MESES[cats[i]]} y {MESES[cats[i + 1]]}"  # noqa: E731
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    cands = [(tramo(kb), "confunde la mayor disminución con el mayor aumento")]
    if 0 < km:
        cands.append((tramo(km - 1), "elige el tramo que llega al punto más alto"))
    cands += [(tramo(i), "compara mal la inclinación de los tramos") for i in sorted(range(5), key=lambda i: -difs[i])[1:]]
    d = tres(tramo(k), cands)
    return d and SM("08", f"El gráfico muestra {ctx}. ¿Entre qué meses consecutivos se produjo el mayor aumento?\\\\{fig}",
                    tramo(k), d, "M", hab="Argumentar")


def sm_lineas_variacion(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    i, j = sorted(r.sample(range(6), 2))
    dv = vs[j] - vs[i]
    if dv == 0:
        return None
    verbo = lambda z: (f"Aumentó en {nn(abs(z))}" if z > 0 else f"Disminuyó en {nn(abs(z))}")  # noqa: E731
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    d = tres(verbo(dv), [(verbo(-dv), "resta en el orden contrario"), (verbo(dv + (paso if dv > 0 else -paso)), "lee mal uno de los puntos"),
                         (f"Aumentó en {nn(vs[j])}" if dv < 0 else f"Disminuyó en {nn(vs[j])}", "da el valor final en vez de la variación"),
                         (verbo(vs[i] + vs[j]), "suma los valores")])
    return d and SM("08", f"El gráfico muestra {ctx}. ¿Cómo cambió el valor entre {MESES[cats[i]]} y {MESES[cats[j]]}?\\\\{fig}",
                    verbo(dv), d, "M")


def sm_lineas_dos(r):
    ctx, uni, ty, cats, paso, (a, b) = dat_lineas(r, series=2)
    ley = r.choice([("Tienda A", "Tienda B"), ("2024", "2025"), ("Curso A", "Curso B")])
    if any(x == y for x, y in zip(a, b)):
        return None
    c = sum(1 for x, y in zip(a, b) if x > y)
    fig = F(G.lineas(cats, [a, b], paso, titulo_y=ty, ley=ley))
    d = tres(nn(c), [(nn(6 - c), f"cuenta los meses en que {ley[1]} supera a {ley[0]}"), (nn(6), "cuenta todos los meses"),
                     (nn(c + 1), "cuenta un mes de más"), (nn(max(c - 1, 0)), "omite un mes"), (nn(0), "no compara las líneas")])
    return d and SM("08", f"El gráfico compara {ctx} en {ley[0]} y {ley[1]}. ¿En cuántos meses {ley[0]} tuvo un valor mayor que {ley[1]}?\\\\{fig}",
                    nn(c), d, "A", hab="Argumentar")


def dat_hist(r):
    ctx, tx, uni, l0, a, v_sub = elegir(r, CTX_HIST)
    k = r.choice([4, 5])
    paso = r.choice([2, 5])
    fs = [paso * x for x in r.sample(range(1, 9), k)]
    lims = [l0 + a * i for i in range(k + 1)]
    return ctx, tx, uni, lims, fs, paso, v_sub


def iv(lims, i):
    return m(f"[{N(lims[i])},{N(lims[i + 1])})")


def sm_hist_leer(r):
    ctx, tx, uni, lims, fs, paso, _ = dat_hist(r)
    i = r.randrange(len(fs))
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}"))
    d = tres(nn(fs[i]), [(nn(fs[(i + 1) % len(fs)]), "lee el intervalo siguiente"), (nn(fs[i] + paso), "lee la línea de arriba"),
                         (nn(lims[i]), "da el límite del intervalo en vez de la frecuencia"), (nn(fs[i] - paso), "lee la línea de abajo")])
    return d and SM("07", f"El histograma muestra {ctx}. ¿Cuántos {uni} hay en el intervalo {iv(lims, i)}?\\\\{fig}", nn(fs[i]), d, "B")


def sm_hist_mayor_que(r):
    ctx, tx, uni, lims, fs, paso, sub = dat_hist(r)
    j = r.randrange(1, len(fs) - 1)
    c = sum(fs[j:])
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}"))
    d = tres(nn(c), [(nn(fs[j]), "cuenta solo el primer intervalo"), (nn(sum(fs[j + 1:])), "no incluye el intervalo que empieza en ese valor"),
                     (nn(sum(fs[:j])), "cuenta los que están bajo ese valor"), (nn(sum(fs)), "cuenta todos los datos")])
    return d and SM("07", f"El histograma muestra {ctx}. ¿Cuántos {uni} tienen {sub} mayor o igual que {nn(lims[j])}?\\\\{fig}",
                    nn(c), d, "M")


def sm_hist_porcentaje(r):
    for _ in range(300):
        ctx, tx, uni, lims, fs, paso, sub = dat_hist(r)
        t = sum(fs)
        j = r.randrange(1, len(fs))
        p = Q(100 * sum(fs[:j]), t)
        if p.denominator == 1 and 0 < p < 100:
            break
    else:
        return None
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}"))
    d = tres(pc(p), [(pc(sum(fs[:j])), "da la cantidad en vez del porcentaje"), (pc(100 - p), "calcula el porcentaje de los que no cumplen"),
                     (pc(Q(100 * fs[j - 1], t)) if Q(100 * fs[j - 1], t).denominator == 1 else pc(p + 10), "considera solo el último intervalo"),
                     (pc(p + 5), "calcula mal el total")])
    return d and SM("07", f"El histograma muestra {ctx}. ¿Qué porcentaje de los {uni} tiene {sub} menor que {nn(lims[j])}?\\\\{fig}",
                    pc(p), d, "A", hab="Resolver problemas")


def sm_poligono(r):
    ctx, tx, uni, lims, fs, paso, _ = dat_hist(r)
    if fs.count(max(fs)) > 1:
        return None
    i = fs.index(max(fs))
    mc = Q(lims[i] + lims[i + 1], 2)
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}", poligono=True, barras_=False))
    d = tres(nn(mc), [(nn(lims[i]), "da el límite inferior del intervalo"), (nn(lims[i + 1]), "da el límite superior del intervalo"),
                      (nn(max(fs)), "da la frecuencia en vez de la marca de clase")])
    return d and SM("07", f"El polígono de frecuencias muestra {ctx}. ¿Cuál es la marca de clase del intervalo con mayor frecuencia?\\\\{fig}",
                    nn(mc), d, "M")


def _pl(v, sg, pl):
    return f"{nn(v)} {sg if v == 1 else pl}"


TABLAS = [  # (columna, valores, frase(v, a_lo_mas, plural))
    ("N.° de hermanos", [0, 1, 2, 3, 4], lambda v, lm, p: ("tienen" if p else "tiene") + (" a lo más " if lm else " ") + _pl(v, "hermano", "hermanos")),
    ("N.° de mascotas", [0, 1, 2, 3, 4], lambda v, lm, p: ("tienen" if p else "tiene") + (" a lo más " if lm else " ") + _pl(v, "mascota", "mascotas")),
    ("Libros leídos en el mes", [1, 2, 3, 4, 5],
     lambda v, lm, p: ("leyeron" if p else "leyó") + (" a lo más " if lm else " ") + _pl(v, "libro", "libros") + " en el mes"),
    ("Días de deporte a la semana", [1, 2, 3, 4, 5],
     lambda v, lm, p: ("hacen" if p else "hace") + " deporte" + (" a lo más " if lm else " ") + _pl(v, "día", "días") + " a la semana"),
]


def dat_tabla(r):
    nombre, vals, frase = r.choice(TABLAS)
    for _ in range(300):
        fs = [r.randint(1, 12) for _ in vals]
        if sum(fs) in (20, 25, 40, 50):
            return nombre, vals, fs, frase
    return None


def sm_tabla_pct(r):
    x = dat_tabla(r)
    if not x:
        return None
    nombre, vals, fs, frase = x
    t = sum(fs)
    i = r.randrange(len(vals))
    p = Q(100 * fs[i], t)
    tb = tabla([nombre, "$f_i$"], [[v, f] for v, f in zip(vals, fs)] + [["Total", t]], linea_total=True)
    d = tres(pc(p), [(pc(fs[i]), "confunde la frecuencia con el porcentaje"), (pc(vals[i] * 10 if vals[i] else 5), "usa el valor de la variable"),
                     (pc(100 - p), "calcula el porcentaje del resto"), (pc(p + 4), "divide mal por el total")])
    return d and SM("03", f"La tabla resume una encuesta en un curso. ¿Qué porcentaje del curso {frase(vals[i], False, False)}?\\\\{tb}",
                    pc(p), d, "B")


def sm_tabla_acum(r):
    x = dat_tabla(r)
    if not x:
        return None
    nombre, vals, fs, frase = x
    j = r.randrange(1, len(vals) - 1)
    c = sum(fs[:j + 1])
    tb = tabla([nombre, "$f_i$"], [[v, f] for v, f in zip(vals, fs)] + [["Total", sum(fs)]], linea_total=True)
    d = tres(nn(c), [(nn(fs[j]), "da solo la frecuencia de ese valor"), (nn(sum(fs[:j])), "no incluye el valor pedido"),
                     (nn(sum(fs[j:])), "acumula desde el otro extremo"), (nn(sum(fs)), "da el total")])
    return d and SM("04", f"Según la tabla, ¿cuántos estudiantes {frase(vals[j], True, True)}?\\\\{tb}",
                    nn(c), d, "M")


def sm_tabla_falta(r):
    x = dat_tabla(r)
    if not x:
        return None
    nombre, vals, fs, _ = x
    t = sum(fs)
    i = r.randrange(len(vals))
    filas = [[v, f if k != i else "?"] for k, (v, f) in enumerate(zip(vals, fs))] + [["Total", t]]
    tb = tabla([nombre, "$f_i$"], filas, linea_total=True)
    otros = t - fs[i]
    d = tres(nn(fs[i]), [(nn(otros), "suma las frecuencias conocidas y no resta del total"), (nn(t - otros + 1), "suma mal las frecuencias"),
                         (nn(t // len(vals)), "reparte el total en partes iguales"), (nn(fs[i] + 2), "suma mal las frecuencias")])
    return d and SM("03", f"En la tabla falta una frecuencia. ¿Qué número va en el lugar del signo «?»?\\\\{tb}", nn(fs[i]), d, "A")


def sm_cual_grafico(r):
    """Tabla -> ¿cuál de los gráficos I a IV la representa?"""
    cats = ["A", "B", "C", "D"]
    paso = r.choice([1, 2])
    for _ in range(200):
        vals = [paso * x for x in r.sample(range(1, 7), 4)]
        i, j = r.sample(range(4), 2)
        sw = vals[:]
        sw[i], sw[j] = sw[j], sw[i]
        k = r.randrange(4)
        mal = vals[:]
        mal[k] += paso
        orden = sorted(vals)
        if len({tuple(vals), tuple(sw), tuple(mal), tuple(orden)}) == 4:
            break
    else:
        return None
    top = G.techo(max(mal + vals), paso)
    graf = [vals, sw, mal, orden]
    errs = [None, "intercambia dos categorías", f"lee mal la frecuencia de {cats[k]}", "ordena las barras de menor a mayor"]
    idx = r.sample(range(4), 4)
    figs = [G.mini_barras(cats, graf[t], paso, top) for t in idx]
    pos = idx.index(0)
    rom = ["I", "II", "III", "IV"]
    fig = F(G.cuatro(figs))
    tb = tabla(["Sección", *cats], [["Estudiantes", *vals]])
    d = [(rom[p], errs[idx[p]]) for p in range(4) if p != pos]
    return SM("09", f"La tabla muestra cuántos estudiantes de cada sección participaron en una feria científica.\\\\{tb}\\\\"
              f"¿Cuál de los gráficos representa correctamente la tabla?\\\\{fig}", rom[pos], d, r.choice("MA"))


def sm_engañoso_razon(r):
    ctx, uni, cats, tx, _, _ = dat_barras(r, n=3)
    vmin = r.choice([40, 50, 60])
    paso = 5
    for _ in range(200):
        a, b, c = [vmin + paso * x for x in r.sample(range(1, 9), 3)]
        if len({a, b, c}) == 3 and Q(a, b).denominator <= 5 and a > b and (a - vmin) >= 2 * (b - vmin):
            break
    else:
        return None
    vals = [a, b, c]
    vis = Q(a - vmin, b - vmin)
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", vmin=vmin))
    q = Q(a, b)
    d = tres(m(N(q, 2)), [(m(N(vis, 2)), "compara la altura de las barras sin mirar que el eje no parte en $0$"),
                          (m(N(a - b)), "da la diferencia en vez de cuántas veces"), (m(N(q + 1, 2)), "calcula mal la división")])
    return d and SM("09", f"Al mirar el gráfico, la barra de {cats[0]} parece mucho más alta que la de {cats[1]}. ¿Cuántas veces es, en realidad, "
                    f"la frecuencia de {cats[0]} respecto de la de {cats[1]}?\\\\{fig}", m(N(q, 2)), d, "A", hab="Argumentar")


def sm_engañoso_porque(r):
    ctx, uni, cats, tx, _, _ = dat_barras(r, n=4)
    vmin = r.choice([20, 30, 50])
    vals = [vmin + 2 * x for x in r.sample(range(1, 9), 4)]
    fig = F(G.barras(cats, vals, 2, titulo_y=f"N.° de {uni}", vmin=vmin))
    c = "El eje vertical no comienza en $0$, por eso las diferencias se ven más grandes."
    d = [("Las barras tienen distinto ancho, por eso unas se ven más grandes.", "no observa que todas las barras tienen el mismo ancho"),
         ("Faltan categorías, porque la suma no da $100$.", "cree que las frecuencias deben sumar $100$"),
         ("Las categorías deberían estar ordenadas de mayor a menor.", "confunde el orden de las barras con un error del gráfico")]
    return SM("09", f"Un afiche muestra este gráfico sobre {ctx}. ¿Por qué el gráfico puede llevar a una conclusión equivocada?\\\\{fig}",
              c, d, "A", hab="Argumentar")


def sm_elegir(r):
    casos = [
        ("la temperatura máxima de cada día de una semana, para ver cómo cambia", "Un gráfico de líneas",
         [("Un gráfico circular", "usa un gráfico de partes de un todo para un cambio en el tiempo"),
          ("Un pictograma", "elige un gráfico de conteo para una variable continua en el tiempo"),
          ("Un histograma", "confunde días con intervalos de una variable continua")]),
        ("qué parte del presupuesto del curso se gasta en cada ítem", "Un gráfico circular",
         [("Un gráfico de líneas", "usa un gráfico de cambio en el tiempo para partes de un todo"),
          ("Un histograma", "usa intervalos para una variable cualitativa"),
          ("Un polígono de frecuencias", "usa un gráfico de variable continua para partes de un todo")]),
        ("las estaturas de 60 estudiantes, agrupadas en intervalos de 5 cm", "Un histograma",
         [("Un gráfico circular", "usa un gráfico de partes de un todo para datos agrupados en intervalos"),
          ("Un gráfico de barras separadas", "separa las barras de una variable continua"),
          ("Un gráfico de líneas", "usa un gráfico de cambio en el tiempo")]),
        ("cuántos estudiantes de dos cursos eligen cada deporte, para compararlos", "Un gráfico de barras dobles",
         [("Un gráfico circular", "un gráfico circular muestra un solo grupo"), ("Un histograma", "usa intervalos para una variable cualitativa"),
          ("Un gráfico de líneas", "usa un gráfico de cambio en el tiempo")]),
    ]
    q, c, d = r.choice(casos)
    return SM("09", f"Se quiere representar {q}. ¿Cuál es el gráfico más adecuado?", c, d, "B", hab="Argumentar")


PLAN_SM = [  # (generador, cuántos)
    (sm_leer_barra, 3), (sm_diferencia_barras, 2), (sm_total_barras, 2), (sm_porcentaje_barras, 2), (sm_fraccion_barras, 1),
    (sm_barras_h, 2), (sm_doble_mayor_dif, 2), (sm_doble_total, 1), (sm_doble_cuenta, 1), (sm_picto, 2), (sm_picto_dif, 1),
    (sm_circ_cantidad, 2), (sm_circ_angulo, 1), (sm_circ_total, 1), (sm_lineas_mes, 1), (sm_lineas_max, 1), (sm_lineas_aumento, 2),
    (sm_lineas_variacion, 1), (sm_lineas_dos, 1), (sm_hist_leer, 1), (sm_hist_mayor_que, 2), (sm_hist_porcentaje, 1), (sm_poligono, 1),
    (sm_tabla_pct, 1), (sm_tabla_acum, 1), (sm_tabla_falta, 1), (sm_cual_grafico, 2), (sm_engañoso_razon, 1), (sm_engañoso_porque, 1),
    (sm_elegir, 1),
]


# ================================================================== ejercicios de desarrollo y preguntas abiertas
def lst(xs):
    return ", ".join(xs[:-1]) + " y " + xs[-1]


def de_barras(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, n=5, paso=r.choice([2, 5]))
    t = sum(vals)
    i = max(range(5), key=lambda k: vals[k])
    j = min(range(5), key=lambda k: vals[k])
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    p = Q(100 * vals[i], t)
    e = (f"El gráfico muestra {ctx}.\\\\{fig}\\\\ a) ¿Cuántos {uni} hay en total? \\\\ b) ¿Cuántos {uni} más tiene la categoría "
         f"más frecuente que la menos frecuente? \\\\ c) ¿Qué porcentaje del total representa la categoría más frecuente? Aproxima a la unidad.")
    s = (f"a) ${'+'.join(N(v) for v in vals)}={R(N(t))}$ {uni}. b) {cats[i]} ($" + N(vals[i]) + f"$) y {cats[j]} ($" + N(vals[j])
         + f"$): ${N(vals[i])}-{N(vals[j])}={R(N(vals[i] - vals[j]))}$. c) $\\dfrac{{{N(vals[i])}}}{{{N(t)}}}\\cdot 100"
         + ("=" if p.denominator == 1 else "\\approx") + f" {R(N(round(p)) + '\\%')}$.")
    return "05", "M", e, s, "Resuelve las preguntas leyendo los valores del gráfico."


def de_doble(r):
    ctx, cats, ley, uni, paso, v1, v2, dif = dat_doble(r)
    t1, t2 = sum(v1), sum(v2)
    k = max(range(4), key=lambda i: dif[i])
    fig = F(G.barras_dobles(cats, v1, v2, paso, ley, titulo_y=f"N.° de {uni}"))
    e = (f"El gráfico muestra {ctx}.\\\\{fig}\\\\ a) Completa una tabla con la frecuencia de cada categoría en {ley[0]} y en {ley[1]}. "
         f"\\\\ b) ¿Cuántos {uni} hay en total en cada grupo? \\\\ c) ¿En qué categoría la diferencia entre los grupos es mayor? ¿De cuánto es?")
    tb = tabla(["", *cats], [[ley[0], *v1], [ley[1], *v2]])
    s = (f"a) {tb} b) {ley[0]}: ${R(N(t1))}$; {ley[1]}: ${R(N(t2))}$. c) En {cats[k]}: $|{N(v1[k])}-{N(v2[k])}|={R(N(dif[k]))}$.")
    return "05", "M", e, s, "Lee cada barra del gráfico y compara los dos grupos."


def de_picto(r):
    ctx, cats, uni, u, vals = dat_picto(r)
    t = sum(vals)
    fig = F(G.pictograma(cats, vals, u, uni))
    i = max(range(len(cats)), key=lambda k: vals[k])
    e = (f"El pictograma muestra {ctx}.\\\\{fig}\\\\ a) Escribe la cantidad que corresponde a cada categoría. \\\\ b) ¿Cuál es el total? "
         f"\\\\ c) Si se quisiera dibujar un gráfico de barras con estos datos, ¿qué altura tendría la barra más alta?")
    s = ("a) " + "; ".join(f"{c}: ${R(N(v))}$" for c, v in zip(cats, vals)) + f". b) ${R(N(t))}$ {uni}. "
         f"c) La de {cats[i]}: ${R(N(vals[i]))}$, porque cada ícono vale ${N(u)}$ y medio ícono ${N(Q(u, 2))}$.")
    return "05", "B", e, s, "Multiplica la cantidad de íconos por el valor de cada uno; medio ícono vale la mitad."


def de_circular(r):
    x = dat_circ(r)
    while not x or x[2] == "pesos":
        x = dat_circ(r)
    ctx, cats, uni, ps = x
    T = r.choice([200, 400, 500, 800])
    fig = F(G.circular(cats, ps))
    i = max(range(len(ps)), key=lambda k: ps[k])
    j = min(range(len(ps)), key=lambda k: ps[k])
    e = (f"El gráfico muestra {ctx}. En total se consultó a {nn(T)} {uni}.\\\\{fig}\\\\ a) ¿Cuántos {uni} hay en cada categoría? "
         f"\\\\ b) ¿Cuánto mide el ángulo central del sector {cats[i]}? \\\\ c) ¿Cuántos {uni} más hay en {cats[i]} que en {cats[j]}?")
    s = ("a) " + "; ".join(f"{c}: ${N(p)}\\%\\cdot{N(T)}={R(N(Q(p * T, 100)))}$" for c, p in zip(cats, ps))
         + f". b) ${N(ps[i])}\\%\\cdot 360^\\circ={R(N(Q(36 * ps[i], 10)) + '^\\circ')}$. "
         f"c) ${N(Q(ps[i] * T, 100))}-{N(Q(ps[j] * T, 100))}={R(N(Q((ps[i] - ps[j]) * T, 100)))}$.")
    return "06", "M", e, s, "Calcula el porcentaje de cada sector sobre el total."


def de_lineas(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    difs = [b - a for a, b in zip(vs, vs[1:])]
    k = max(range(5), key=lambda i: difs[i])
    kb = min(range(5), key=lambda i: difs[i])
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    me = lambda i: MESES[cats[i]]  # noqa: E731
    e = (f"El gráfico muestra {ctx} durante seis meses.\\\\{fig}\\\\ a) Construye la tabla con el valor de cada mes. "
         f"\\\\ b) ¿Entre qué meses consecutivos hubo el mayor aumento y la mayor disminución? ¿De cuánto fueron? "
         f"\\\\ c) ¿Cuál fue la variación entre el primer y el último mes?")
    tb = tabla(["Mes", *cats], [[uni.capitalize() if len(uni) < 12 else "Valor", *vs]])
    dv = vs[-1] - vs[0]
    s = (f"a) {tb} b) Mayor aumento: de {me(k)} a {me(k + 1)}, ${R('+' + N(difs[k]))}$; mayor disminución: de {me(kb)} a {me(kb + 1)}, "
         f"${R(N(difs[kb]))}$. c) ${N(vs[-1])}-{N(vs[0])}={R(('+' if dv > 0 else '') + N(dv))}$ "
         f"({'aumentó' if dv > 0 else 'disminuyó' if dv < 0 else 'no cambió'}).")
    return "08", "M", e, s, "Lee el valor de cada punto y compara meses consecutivos."


def de_lineas_dos(r):
    ctx, uni, ty, cats, paso, (a, b) = dat_lineas(r, series=2)
    ley = ("2024", "2025")
    fig = F(G.lineas(cats, [a, b], paso, titulo_y=ty, ley=ley))
    meses = [MESES[c] for c, x, y in zip(cats, a, b) if y > x]
    difs = [abs(x - y) for x, y in zip(a, b)]
    k = max(range(6), key=lambda i: difs[i])
    if difs.count(difs[k]) > 1:
        return None
    e = (f"El gráfico compara {ctx} en 2024 y 2025.\\\\{fig}\\\\ a) ¿En qué meses el valor de 2025 fue mayor que el de 2024? "
         f"\\\\ b) ¿En qué mes fue mayor la diferencia entre los dos años? ¿De cuánto fue? \\\\ c) Calcula el total de cada año.")
    s = (f"a) {lst(meses) if len(meses) > 1 else (meses[0] if meses else 'ninguno')}. b) En {MESES[cats[k]]}: $|{N(a[k])}-{N(b[k])}|={R(N(difs[k]))}$. "
         f"c) 2024: ${R(N(sum(a)))}$; 2025: ${R(N(sum(b)))}$.")
    return "08", "A", e, s, "Compara, mes a mes, los puntos de las dos líneas."


def de_hist(r):
    ctx, tx, uni, lims, fs, paso, sub = dat_hist(r)
    t = sum(fs)
    i = fs.index(max(fs)) if fs.count(max(fs)) == 1 else None
    if i is None:
        return None
    j = r.randrange(1, len(fs) - 1)
    e = (f"El histograma muestra {ctx}.\\\\{F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f'N.° de {uni}'))}\\\\ "
         f"a) Construye la tabla de frecuencias con los intervalos, la marca de clase y la frecuencia absoluta. "
         f"\\\\ b) ¿Cuántos {uni} hay en total? \\\\ c) ¿Cuántos {uni} tienen {sub} menor que {nn(lims[j])}? ¿Qué porcentaje del total es? Aproxima a la unidad.")
    filas = [[iv(lims, k), m(N(Q(lims[k] + lims[k + 1], 2))), f] for k, f in enumerate(fs)]
    tb = tabla(["Intervalo", "Marca", "$f_i$"], filas)
    c = sum(fs[:j])
    s = (f"a) {tb} b) ${R(N(t))}$. c) ${'+'.join(N(f) for f in fs[:j]) + '=' if j > 1 else ''}{R(N(c))}$; "
         f"$\\dfrac{{{N(c)}}}{{{N(t)}}}\\cdot 100\\approx {R(N(round(Q(100 * c, t))) + '\\%')}$.")
    return "07", "M", e, s, "Lee la frecuencia de cada intervalo en el eje vertical."


def de_poligono(r):
    ctx, tx, uni, lims, fs, paso, _ = dat_hist(r)
    if fs.count(max(fs)) > 1:
        return None
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}", poligono=True, barras_=False))
    i = fs.index(max(fs))
    e = (f"El polígono de frecuencias muestra {ctx}.\\\\{fig}\\\\ a) Escribe la marca de clase y la frecuencia de cada intervalo. "
         f"\\\\ b) ¿Qué intervalo tiene la mayor frecuencia? \\\\ c) ¿Por qué el polígono comienza y termina sobre el eje horizontal?")
    s = ("a) " + "; ".join(f"${N(Q(lims[k] + lims[k + 1], 2))}$: ${R(N(f))}$" for k, f in enumerate(fs))
         + ". b) $\\ro{" + f"[{N(lims[i])},{N(lims[i + 1])})" + "}$. c) Porque se agrega un intervalo vacío (frecuencia $0$) antes del primero y "
         f"después del último, y el polígono se cierra en sus marcas de clase.")
    return "07", "M", e, s, "Cada punto del polígono está sobre la marca de clase de un intervalo."


def de_engañoso(r):
    ctx, uni, cats, tx, _, _ = dat_barras(r, n=3)
    vmin = r.choice([40, 50])
    for _ in range(200):
        vals = [vmin + 5 * x for x in r.sample(range(1, 9), 3)]
        if max(vals) - vmin >= 3 * (min(vals) - vmin):
            break
    else:
        return None
    i, j = vals.index(max(vals)), vals.index(min(vals))
    fig = F(G.barras(cats, vals, 5, titulo_y=f"N.° de {uni}", vmin=vmin))
    bien = F(G.barras(cats, vals, 10 if max(vals) > 60 else 5, titulo_y=f"N.° de {uni}"))
    e = (f"Una revista publicó este gráfico sobre {ctx}.\\\\{fig}\\\\ a) ¿Cuántas veces más alta se ve la barra de {cats[i]} que la de {cats[j]}? "
         f"\\\\ b) ¿Cuántas veces es, en realidad, la frecuencia de {cats[i]} respecto de la de {cats[j]}? Aproxima a la décima. "
         f"\\\\ c) Explica por qué el gráfico exagera la diferencia y dibuja el gráfico correcto.")
    s = (f"a) Alturas sobre el eje: ${N(vals[i] - vmin)}$ y ${N(vals[j] - vmin)}$; se ve ${R(N(Q(vals[i] - vmin, vals[j] - vmin), 1))}$ veces más alta. "
         f"b) $\\dfrac{{{N(vals[i])}}}{{{N(vals[j])}}}\\approx{R(N(Q(vals[i], vals[j]), 1))}$. c) El eje vertical comienza en ${N(vmin)}$ y no en $0$, "
         f"así que las barras pierden la parte de abajo y las diferencias se agrandan. Gráfico correcto:\\\\{bien}")
    return "09", "A", e, s, "Fíjate en dónde comienza el eje vertical antes de comparar las barras."


DESARROLLO = [(de_barras, 3), (de_doble, 2), (de_picto, 2), (de_circular, 3), (de_hist, 2), (de_poligono, 2), (de_lineas, 3),
              (de_lineas_dos, 2), (de_engañoso, 2)]


def ab_construir_barras(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, paso=r.choice([2, 5]))
    tb = tabla([tx, f"N.° de {uni}"], [[c, v] for c, v in zip(cats, vals)])
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    e = (f"La tabla muestra {ctx}. Construye un gráfico de barras: elige la escala del eje vertical, rotula los dos ejes "
         f"y ponle un título. Luego escribe una conclusión que se pueda leer en tu gráfico.\\\\{tb}")
    i = max(range(len(vals)), key=lambda k: vals[k])
    s = (f"Respuesta abierta. Escala sugerida: de ${N(paso)}$ en ${N(paso)}$. Gráfico esperado:\\\\{fig}\\\\ Conclusión posible: "
         f"{cats[i]} es la categoría más frecuente, con ${N(vals[i])}$ {uni}. Se revisa: escala uniforme que parte en $0$, barras del mismo "
         f"ancho y separadas, ejes rotulados y título.")
    return "05", "M", e, s, "Construye el gráfico con una escala uniforme que parta en $0$."


def ab_construir_doble(r):
    ctx, cats, ley, uni, paso, v1, v2, dif = dat_doble(r)
    tb = tabla(["", *cats], [[ley[0], *v1], [ley[1], *v2]])
    fig = F(G.barras_dobles(cats, v1, v2, paso, ley, titulo_y=f"N.° de {uni}"))
    e = (f"La tabla muestra {ctx}. Construye un gráfico de barras dobles con una leyenda que indique qué color "
         f"corresponde a cada grupo. Escribe dos comparaciones entre los grupos.\\\\{tb}")
    k = max(range(4), key=lambda i: dif[i])
    s = (f"Respuesta abierta. Gráfico esperado:\\\\{fig}\\\\ Comparaciones posibles: en {cats[k]} se da la mayor diferencia "
         f"(${N(dif[k])}$); en total, {ley[0]} suma ${N(sum(v1))}$ y {ley[1]} suma ${N(sum(v2))}$.")
    return "05", "A", e, s, "Usa dos colores y una leyenda fuera del gráfico."


def ab_construir_circular(r):
    x = dat_circ(r)
    while not x or x[2] == "pesos":
        x = dat_circ(r)
    ctx, cats, uni, ps = x
    T = r.choice([20, 40, 60, 80, 200])
    fs = [Q(p * T, 100) for p in ps]
    if any(f.denominator != 1 for f in fs):
        return None
    tb = tabla(["Categoría", f"N.° de {uni}"], [[c, f] for c, f in zip(cats, fs)])
    fig = F(G.circular(cats, ps))
    e = (f"La tabla muestra {ctx}. Calcula el porcentaje y el ángulo central de cada categoría y construye el gráfico circular "
         f"con transportador.\\\\{tb}")
    s = ("Porcentajes y ángulos: " + "; ".join(f"{c}: ${R(N(p) + '\\%')}$, ${R(N(Q(36 * p, 10)) + '^\\circ')}$" for c, p in zip(cats, ps))
         + f". Gráfico esperado:\\\\{fig}")
    return "06", "M", e, s, "El ángulo de cada sector es su porcentaje multiplicado por $360^\\circ$."


def ab_construir_hist(r):
    ctx, tx, uni, lims, fs, paso, _ = dat_hist(r)
    filas = [[iv(lims, k), f] for k, f in enumerate(fs)]
    tb = tabla(["Intervalo", "$f_i$"], filas)
    fig = F(G.histograma(lims, fs, paso, titulo_x=tx, titulo_y=f"N.° de {uni}", poligono=True))
    e = (f"La tabla agrupa {ctx}. Construye el histograma y, sobre él, el polígono de frecuencias. "
         f"Explica por qué en el histograma las barras van juntas.\\\\{tb}")
    s = (f"Respuesta abierta. Gráfico esperado:\\\\{fig}\\\\ Las barras van juntas porque la variable es continua: "
         f"cada intervalo empieza donde termina el anterior. El polígono une las marcas de clase.")
    return "07", "M", e, s, "Las barras del histograma van juntas, una por intervalo."


def ab_construir_lineas(r):
    ctx, uni, ty, cats, paso, (vs,) = dat_lineas(r)
    tb = tabla(["Mes", *cats], [["Valor", *vs]])
    fig = F(G.lineas(cats, [vs], paso, titulo_y=ty))
    difs = [b - a for a, b in zip(vs, vs[1:])]
    k = max(range(5), key=lambda i: difs[i])
    e = (f"La tabla muestra {ctx}. Construye un gráfico de líneas y describe con tus palabras cómo cambian los valores "
         f"a lo largo de los meses.\\\\{tb}")
    s = (f"Respuesta abierta. Gráfico esperado:\\\\{fig}\\\\ Descripción posible: el mayor aumento se produce de "
         f"{MESES[cats[k]]} a {MESES[cats[k + 1]]} (${'+' + N(difs[k])}$); el valor más alto es ${N(max(vs))}$ y el más bajo, ${N(min(vs))}$.")
    return "08", "M", e, s, "Marca un punto por mes y únelos en orden."


def ab_conclusiones(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, n=5, paso=r.choice([2, 5]))
    fig = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx))
    t = sum(vals)
    i = max(range(5), key=lambda k: vals[k])
    j = min(range(5), key=lambda k: vals[k])
    e = (f"Observa el gráfico sobre {ctx}.\\\\{fig}\\\\ Escribe dos conclusiones que se puedan obtener del gráfico y una afirmación "
         f"que NO se pueda concluir con él. Justifica cada una.")
    s = (f"Respuesta abierta. Conclusiones posibles: {cats[i]} es la categoría más frecuente (${N(vals[i])}$ {uni}); "
         f"{cats[j]} tiene ${N(vals[i] - vals[j])}$ {uni} menos que {cats[i]}; en total son ${N(t)}$. "
         f"No se puede concluir, por ejemplo, por qué eligieron esa opción, ni qué pasaría en otro colegio: el gráfico solo muestra cuántos hay en cada categoría.")
    return "09", "M", e, s, "Una conclusión válida se comprueba leyendo el gráfico."


def ab_elegir(r):
    ctx, uni, cats, tx, vals, paso = dat_barras(r, n=4, paso=2)
    t = sum(vals)
    fig_b = G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}", titulo_x=tx, ancho=4.6, alto=2.6)
    e = (f"Martina quiere mostrar en el diario mural {ctx} y dibujó este gráfico de barras.\\\\{F(fig_b)}\\\\ Su compañero dice que "
         f"sería mejor un gráfico circular. ¿Qué información muestra mejor cada gráfico? ¿Cuál elegirías para decir qué parte del total "
         f"representa cada categoría? Justifica.")
    s = (f"Respuesta abierta. El gráfico de barras muestra mejor la cantidad exacta de cada categoría y permite compararlas; el "
         f"circular muestra mejor qué parte del total (${N(t)}$) es cada categoría. Para hablar de partes del total conviene el circular.")
    return "09", "M", e, s, "Piensa qué pregunta responde mejor cada tipo de gráfico."


def ab_tabla_desde_grafico(r):
    ctx, cats, uni, u, vals = dat_picto(r)
    if any(10 % Q(100 * v, sum(vals)).denominator for v in vals):  # porcentajes exactos (a lo más un decimal)
        return None
    fig = F(G.pictograma(cats, vals, u, uni))
    t = sum(vals)
    e = (f"El pictograma muestra {ctx}.\\\\{fig}\\\\ Construye la tabla de frecuencias absolutas y porcentuales y luego representa "
         f"los mismos datos en un gráfico de barras. ¿Qué gráfico te parece más fácil de leer? ¿Por qué?")
    filas = [[c, v, m(N(Q(100 * v, t), 1) + "\\%")] for c, v in zip(cats, vals)] + [["Total", t, "$100\\%$"]]
    tb = tabla(["Categoría", "$f_i$", "$f_i\\%$"], filas, linea_total=True)
    paso = next(p for p in (10, 5, 4, 2, 1) if all(v % p == 0 for v in vals) and max(vals) / p <= 12)
    fig_b = F(G.barras(cats, vals, paso, titulo_y=f"N.° de {uni}"))
    s = f"Tabla:\\\\{tb}\\\\ Gráfico de barras:\\\\{fig_b}\\\\ Respuesta abierta sobre cuál es más fácil de leer."
    return "05", "A", e, s, "Cada ícono vale lo que indica la clave."


ABIERTAS = [(ab_construir_barras, 2), (ab_construir_doble, 1), (ab_construir_circular, 2), (ab_construir_hist, 2),
            (ab_construir_lineas, 2), (ab_conclusiones, 2), (ab_elegir, 1), (ab_tabla_desde_grafico, 2)]

SECCIONES = [  # (título, instrucción, subtema, actividad, generadores)
    ("Desarrollo: gráficos de barras y pictogramas", "Lee los valores del gráfico y responde cada pregunta.", "05", "problema_rutinario",
     ["de_barras", "de_doble", "de_picto"]),
    ("Desarrollo: gráfico circular", "Usa los porcentajes del gráfico y el total para responder.", "06", "problema_rutinario", ["de_circular"]),
    ("Desarrollo: histogramas y polígonos de frecuencias", "Lee los intervalos y sus frecuencias en el gráfico.", "07", "problema_rutinario",
     ["de_hist", "de_poligono"]),
    ("Desarrollo: gráficos de líneas", "Lee cada punto y compara los meses.", "08", "problema_rutinario", ["de_lineas", "de_lineas_dos"]),
    ("Desarrollo: gráficos engañosos", "Revisa dónde comienza el eje antes de comparar.", "09", "problema_no_rutinario", ["de_engañoso"]),
    ("Construir gráficos de barras", "Construye el gráfico con los datos de la tabla.", "05", "representacion",
     ["ab_construir_barras", "ab_construir_doble", "ab_tabla_desde_grafico"]),
    ("Construir gráficos circulares", "Calcula los ángulos y construye el gráfico.", "06", "representacion", ["ab_construir_circular"]),
    ("Construir histogramas y polígonos", "Construye el histograma y el polígono con la tabla.", "07", "representacion", ["ab_construir_hist"]),
    ("Construir gráficos de líneas", "Construye el gráfico de líneas con la tabla.", "08", "representacion", ["ab_construir_lineas"]),
    ("Interpretar y elegir gráficos", "Responde con tus palabras y justifica con el gráfico.", "09", "problema_no_rutinario",
     ["ab_conclusiones", "ab_elegir"]),
]


# ================================================================== teoría: figuras para la guía teórico-práctica
def teoria():
    """Bloques de teoria_ampliada.json con figuras (cada tipo de gráfico, con datos de ejemplo de la ficha)."""
    cats = ["Fútbol", "Básquetbol", "Vóleibol", "Atletismo"]
    vals = [12, 6, 8, 4]
    b = []
    b.append({"subtema": f"{COD}-04", "figuras": [F(G.barras(["$0$", "$1$", "$2$", "$3$", "$4$"], [4, 10, 8, 6, 2], 2,
                                                              titulo_y="$f_i$", titulo_x="N.° de hermanos"))]})
    b.append({"subtema": f"{COD}-05", "figuras": [
        F(G.barras_h(cats, vals, 2, titulo_x="N.° de estudiantes")),
        F(G.barras_dobles(["Ajedrez", "Teatro", "Robótica", "Coro"], [8, 6, 10, 4], [6, 10, 8, 4], 2, ("7°A", "7°B"),
                          titulo_y="N.° de estudiantes")),
        F(G.pictograma(["Lunes", "Martes", "Miércoles", "Jueves"], [8, 6, 10, 4], 4, "litros"))]})
    b.append({"subtema": f"{COD}-06", "figuras": [F(G.circular(["Playa", "Campo", "Sur", "Ciudad"], [40, 25, 20, 15]))]})
    b.append({"subtema": f"{COD}-07", "figuras": [
        F(G.histograma([135, 140, 145, 150, 155, 160], [4, 8, 12, 6, 2], 2, titulo_x="Estatura (cm)", titulo_y="N.° de estudiantes",
                       poligono=True))]})
    b.append({"subtema": f"{COD}-08", "figuras": [
        F(G.lineas(["Mar", "Abr", "May", "Jun", "Jul", "Ago"], [[40, 60, 80, 60, 100, 120], [60, 40, 100, 120, 80, 140]], 20,
                   titulo_y="Visitas", ley=("2024", "2025")))]})
    b.append({"subtema": f"{COD}-09", "figuras": [
        F(G.cuatro([G.barras(["A", "B", "C"], [62, 54, 58], 4, titulo_y=None, ancho=3.6, alto=2.6, vmin=50, top=66),
                    G.barras(["A", "B", "C"], [62, 54, 58], 20, titulo_y=None, ancho=3.6, alto=2.6, top=80)],
                   titulos=("Engaña", "Correcto")))]})
    return b


# ================================================================== armado
def cargar(n):
    return json.load(open(os.path.join(CARPETA, n), encoding="utf-8"))


def guardar(n, d):
    with open(os.path.join(CARPETA, n), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    r = random.Random("graficos-7B-EST-TABL")
    # ---- ítems
    di = cargar("items.json")
    base = [i for i in di["items"] if i.get("origen") != ORIGEN]
    nsm = max(int(i["id"][-2:]) for i in base if i["tipo"] == "seleccion_multiple")
    vistos = {i["enunciado"] for i in base}
    nuevos = []
    for gen, cuantos in PLAN_SM:
        hechos = 0
        for _ in range(400):
            if hechos == cuantos:
                break
            g = gen(r)
            if not g or g["enun"] in vistos:
                continue
            vistos.add(g["enun"])
            hechos += 1
            nuevos.append(g)
        assert hechos == cuantos, gen.__name__
    assert nsm + len(nuevos) <= 99, "los ids SM tienen dos dígitos"
    claves = list("ABCD") * (len(nuevos) // 4 + 1)
    r.shuffle(claves)
    out = []
    for k, g in enumerate(nuevos):
        pos = "ABCD".index(claves[k])
        alts = [a for a, _ in g["d"]]
        errs = [e for _, e in g["d"]]
        alts.insert(pos, g["c"])
        errs.insert(pos, None)
        out.append({"id": f"{COD}-SM{nsm + k + 1:02d}", "subtema": f"{COD}-{g['sub']}", "tipo": "seleccion_multiple", "dificultad": g["dif"],
                    "enunciado": g["enun"], "alternativas": alts, "clave": claves[k],
                    "errores": {"ABCD"[i]: e for i, e in enumerate(errs) if e}, "habilidad": g["hab"], "habilidad_verificada": False,
                    "verificado": True, "origen": ORIGEN})
    di["items"] = base + out
    guardar("items.json", di)

    # ---- ejercicios
    de = cargar("ejercicios.json")
    ej = [e for e in de["ejercicios"] if e.get("origen") != ORIGEN]
    secs = [s for s in de["banco"]["secciones"] if s.get("origen") != ORIGEN]
    n_id = max(int(e["id"][-3:]) for e in ej)
    n_id = max(n_id, 800)
    n_sec = max(s["n"] for s in secs)
    gens = {f.__name__: (f, c) for f, c in DESARROLLO + ABIERTAS}
    vistos = {e["enunciado"] for e in ej}
    agregados = []
    for t, ins, sub, act, nombres in SECCIONES:
        n_sec += 1
        secs.append({"n": n_sec, "titulo": t, "instruccion": ins, "columnas": 1, "columnas_solucion": 1, "nota": "",
                     "subtema": f"{COD}-{sub}", "actividad": act, "origen": ORIGEN})
        for nombre in nombres:
            f, cuantos = gens[nombre]
            hechos = 0
            for _ in range(400):
                if hechos == cuantos:
                    break
                x = f(r)
                if not x or x[2] in vistos:
                    continue
                s_, dif, enun, sol, instr = x
                enun, sol = genero(TRAS_FIG.sub("]]", enun)), genero(TRAS_FIG.sub("]]", sol))  # tras una figura (center) no va \\
                assert s_ == sub, (nombre, s_, sub)
                vistos.add(enun)
                hechos += 1
                n_id += 1
                agregados.append({"id": f"{COD}-E{n_id:03d}", "subtema": f"{COD}-{sub}", "actividad": act, "dificultad": dif,
                                  "instruccion": instr, "instruccion_original": instr, "enunciado": enun, "solucion": sol,
                                  "verificado": True, "seccion": n_sec, "habilidad": "Resolver problemas" if act == "problema_rutinario"
                                  else "Representar" if act == "representacion" else "Argumentar",
                                  "habilidad_verificada": False, "origen": ORIGEN})
            assert hechos == cuantos, nombre
    de["ejercicios"] = ej + agregados
    de["banco"]["secciones"] = secs
    guardar("ejercicios.json", de)

    # ---- teoría ampliada (solo figuras: el texto sigue siendo el de teoria.json)
    teo = {"contenido": COD, "nota": "Teoría ampliada para la guía teórico-práctica: agrega a teoria.json un gráfico de cada tipo "
                                     "(datos_graficos_7b.py). Se suma a teoria.json, no lo reemplaza.",
           "bloques": teoria()}
    guardar("teoria_ampliada.json", teo)

    nf = F.escribir()
    cd = {d: sum(1 for g in out if g["dificultad"] == d) for d in "BMA"}
    print(f"{COD}: +{len(out)} ítems con gráfico {cd} · +{len(agregados)} ejercicios en {len(SECCIONES)} secciones · {nf} figuras")


if __name__ == "__main__":
    main()
