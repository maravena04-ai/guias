"""amp120_dat.py · Plantillas para ampliar a 120 alternativas los bancos de Datos y Azar (encargo del 30-11-2026).

Lo usa ampliacion_120.py junto con las plantillas con gráfico de graficos_complemento_datos.py. El gráfico es el
dato (docs/DATOS.md); las respuestas se calculan con fracciones exactas."""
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
import graficos_complemento_datos as D  # noqa: E402
from graficos_complemento_datos import SM, m, tres  # noqa: E402
from amp120_num import fm, opc  # noqa: E402

N, FR = E.N, E.FR
RP, MO, AR, RE = "Resolver problemas", "Modelar", "Argumentar", "Representar"


# ================================================================== 7B-EST-TABL · Tablas y gráficos
def ta_tabla_frec(r, F):
    vals = [1, 2, 3, 4, 5]
    fs = [r.randint(2, 12) for _ in vals]
    n = sum(fs)
    i = r.randrange(5)
    pide = r.choice(["acum", "rel"])
    fig = F(E.tabla(["N.° de hijos", "$f$"], [[str(v), str(f)] for v, f in zip(vals, fs)]))
    if pide == "acum":
        c = sum(fs[:i + 1])
        return SM("04", f"La tabla muestra la cantidad de hijos de un grupo de familias. ¿Cuál es la frecuencia acumulada del valor ${vals[i]}$?\\\\{fig}", m(c),
                  opc(m(c), (m(fs[i]), "da la frecuencia absoluta"), (m(n - c + fs[i]), "acumula desde el final"), (m(sum(fs[:i])), "no incluye el valor pedido"), (m(c + 1), "se equivoca al sumar")), "B", RE)
    c = Q(fs[i], n)
    return SM("03", f"La tabla muestra la cantidad de hijos de un grupo de familias. ¿Cuál es la frecuencia relativa del valor ${vals[i]}$?\\\\{fig}", fm(c),
              opc(fm(c), (m(fs[i]), "da la frecuencia absoluta"), (fm(Q(sum(fs[:i + 1]), n)), "usa la frecuencia acumulada"), (fm(Q(fs[i], n - fs[i])), "divide por los demás datos"), (fm(Q(1, 5)), "divide por la cantidad de valores")), "M", RE)


def ta_variable(r, F):
    casos = [("la cantidad de hermanos", "Cuantitativa discreta"), ("la estatura en centímetros", "Cuantitativa continua"), ("el color de ojos", "Cualitativa"),
             ("el tiempo que demora en llegar al liceo", "Cuantitativa continua"), ("el deporte favorito", "Cualitativa"), ("la cantidad de mascotas", "Cuantitativa discreta"),
             ("la comuna donde vive", "Cualitativa"), ("la masa en kilogramos", "Cuantitativa continua")]
    v, c = r.choice(casos)
    otros = [x for x in ["Cualitativa", "Cuantitativa discreta", "Cuantitativa continua", "No es una variable estadística"] if x != c]
    return SM("01", f"En una encuesta a estudiantes se registra {v}. ¿Qué tipo de variable es?", c, [(o, "confunde los tipos de variable") for o in otros], "B", RE)


def ta_muestra(r, F):
    pob, mu = r.choice([(1200, 120), (800, 80), (2500, 250), (600, 60), (3000, 150)])
    si = r.randint(1, mu - 1)
    est = Q(si * pob, mu)
    if est.denominator != 1:
        return None
    return SM("02", f"En un liceo de ${N(pob)}$ estudiantes se encuestó a una muestra al azar de ${mu}$. De ellos, ${si}$ practican deporte. ¿Cuántos estudiantes del liceo se estima que practican deporte?",
              m(N(est)), opc(m(N(est)), (m(si), "no extiende el resultado a la población"), (m(N(pob - est)), "estima los que no practican"), (m(N(Q(si * mu, pob), 1)), "invierte la proporción")), "M", MO)


# ================================================================== 2M-EST-COMB · Técnicas de conteo
def cm_factorial(r, F):
    n = r.randint(4, 8)
    ctx = r.choice([f"¿De cuántas formas distintas se pueden ordenar ${n}$ libros en un estante?", f"¿De cuántas maneras pueden ubicarse ${n}$ personas en una fila?"])
    c = math.factorial(n)
    return SM("02", ctx, m(N(c)), opc(m(N(c)), (m(n * n), "eleva al cuadrado"), (m(N(2 ** n)), "usa $2^n$"), (m(N(math.factorial(n - 1))), "calcula $(n-1)!$"), (m(n * (n - 1)), "multiplica solo dos factores")), "B", MO)


def cm_variacion(r, F):
    n, k = r.randint(6, 12), r.choice([2, 3])
    c = math.perm(n, k)
    cargo = "presidente y secretario" if k == 2 else "presidente, secretario y tesorero"
    return SM("04", f"En un curso de ${n}$ candidatos se elige {cargo}. ¿De cuántas formas puede hacerse?", m(N(c)),
              opc(m(N(c)), (m(N(math.comb(n, k))), "no considera el orden de los cargos"), (m(N(n ** k)), "permite que una persona tenga dos cargos"), (m(N(math.factorial(n))), "ordena a todos los candidatos"), (m(n * k), "multiplica $n$ por $k$")), "M", MO)


def cm_combinacion(r, F):
    n, k = r.randint(5, 12), r.randint(2, 4)
    c = math.comb(n, k)
    ctx = r.choice([f"¿Cuántos grupos de ${k}$ estudiantes se pueden formar con ${n}$ estudiantes?", f"¿De cuántas maneras se pueden elegir ${k}$ sabores de helado entre ${n}$ disponibles?"])
    return SM("05", ctx, m(N(c)), opc(m(N(c)), (m(N(math.perm(n, k))), "considera el orden"), (m(N(n ** k)), "permite repeticiones y orden"), (m(n * k), "multiplica $n$ por $k$"), (m(N(math.comb(n, k - 1))), "usa $k-1$")), "M", MO)


def cm_anagrama(r, F):
    p = r.choice(["CASA", "PAPEL", "MANZANA", "BANANA", "ROSA", "LLAMA", "TOMATE", "ARENA"])
    from collections import Counter
    c = math.factorial(len(p))
    for v in Counter(p).values():
        c //= math.factorial(v)
    return SM("03", f"¿Cuántas palabras distintas (con o sin sentido) se pueden formar con todas las letras de «{p}»?", m(N(c)),
              opc(m(N(c)), (m(N(math.factorial(len(p)))), "no considera las letras repetidas"), (m(N(len(p) ** 2)), "eleva al cuadrado"), (m(N(math.factorial(len(set(p))))), "usa solo las letras distintas")), "A", MO)


def cm_probabilidad(r, F):
    a, b, k = r.randint(3, 7), r.randint(3, 7), 2
    tot = math.comb(a + b, 2)
    fav = math.comb(a, 2)
    p = Q(fav, tot)
    return SM("07", f"Un grupo tiene ${a}$ mujeres y ${b}$ hombres. Se eligen $2$ personas al azar. ¿Cuál es la probabilidad de que ambas sean mujeres?", fm(p),
              opc(fm(p), (fm(Q(a, a + b) ** 2), "supone que hay reposición"), (fm(Q(a, a + b)), "considera una sola elección"), (fm(Q(math.perm(a, 2), tot)), "mezcla orden y no orden"), (fm(Q(fav, a + b)), "divide por el total de personas")), "A", RP)


def cm_tecnica(r, F):
    casos = [("Elegir el orden de llegada de 5 corredores", "Permutación"), ("Elegir 3 integrantes de una comisión sin cargos", "Combinación"),
             ("Elegir presidente y vicepresidente entre 10 personas", "Variación"), ("Formar claves de 4 dígitos que pueden repetirse", "Principio multiplicativo con repetición")]
    t, c = r.choice(casos)
    otros = [x for _, x in casos if x != c]
    return SM("06", f"¿Qué técnica de conteo corresponde a la situación: «{t}»?", c, [(o, "no analiza si importa el orden o si hay repetición") for o in otros], "M", AR)


# ================================================================== 2M-EST-VAD · Variable aleatoria discreta
def va_tabla(r):
    xs = [0, 1, 2, 3]
    for _ in range(100):
        ps = [Q(r.randint(1, 6), 20) for _ in range(3)]
        rest = 1 - sum(ps)
        if 0 < rest < 1:
            return xs, ps + [rest]
    return None


def va_esperanza(r, F):
    t = va_tabla(r)
    if not t:
        return None
    xs, ps = t
    e = sum(x * p for x, p in zip(xs, ps))
    fig = F(E.tabla(["$x$"] + [str(x) for x in xs], [["$P(X=x)$"] + [f"${N(p)}$" for p in ps]]))
    return SM("04", f"La tabla muestra la función de probabilidad de una variable aleatoria $X$. ¿Cuál es su valor esperado $E(X)$?\\\\{fig}", m(N(e)),
              opc(m(N(e)), (m(N(Q(sum(xs), 4))), "promedia los valores sin ponderar"), (m(N(sum(ps))), "suma las probabilidades"), (m(N(e + Q(1, 2))), "se equivoca al multiplicar"), (m(N(max(ps))), "da la probabilidad mayor")), "M", RP)


def va_falta(r, F):
    t = va_tabla(r)
    if not t:
        return None
    xs, ps = t
    i = r.randrange(4)
    fig = F(E.tabla(["$x$"] + [str(x) for x in xs], [["$P(X=x)$"] + [f"${N(p)}$" if j != i else "$p$" for j, p in enumerate(ps)]]))
    c = ps[i]
    return SM("02", f"La tabla muestra la función de probabilidad de $X$. ¿Cuál es el valor de $p$?\\\\{fig}", m(N(c)),
              opc(m(N(c)), (m(N(1 - c)), "da la suma de las otras probabilidades"), (m(N(Q(1, 4))), "supone que todas son iguales"), (m(N(c + Q(1, 10))), "suma mal"), (m(N(sum(ps) - c + Q(1, 20))), "suma las conocidas")), "B", RP)


def va_acumulada(r, F):
    t = va_tabla(r)
    if not t:
        return None
    xs, ps = t
    k = r.choice([1, 2])
    c = sum(ps[:k + 1])
    fig = F(E.bastones(xs, ps, ancho=4.4, alto=2.6))
    return SM("03", f"El gráfico muestra la función de probabilidad de $X$. ¿Cuál es el valor de $P(X\\leq {k})$?\\\\{fig}", m(N(c)),
              opc(m(N(c)), (m(N(ps[k])), "da solo $P(X={k})$".replace("{k}", str(k))), (m(N(1 - c)), "calcula $P(X>k)$"), (m(N(sum(ps[:k]))), "no incluye el valor $k$")), "M", RE)


def va_juego(r, F):
    premio, costo = r.choice([(1000, 300), (2000, 500), (5000, 1000), (3000, 800)])
    p = Q(1, r.choice([3, 4, 5, 6]))
    e = premio * p - costo
    return SM("06", f"En un juego se paga $\\${N(costo)}$ por participar y se gana un premio de $\\${N(premio)}$ con probabilidad ${FR(p)}$. ¿Cuál es la ganancia esperada por jugada?",
              m(f"\\${N(e)}"), opc(m(f"\\${N(e)}"), (m(f"\\${N(premio * p)}"), "no resta el costo"), (m(f"\\${N(premio - costo)}"), "no considera la probabilidad"), (m(f"\\${N(-e)}"), "se equivoca en el signo"),
                                   (m(f"\\${N(premio * p - costo * p)}"), "multiplica también el costo por la probabilidad")), "A", MO)


# ================================================================== 4M-EST-BIN · Distribución binomial
def bi_prob(r, F):
    n = r.randint(3, 6)
    k = r.randint(0, n)
    p = r.choice([Q(1, 2), Q(1, 3), Q(1, 4), Q(1, 5), Q(2, 5)])
    pr = math.comb(n, k) * p ** k * (1 - p) ** (n - k)
    exp = f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}\\left({FR(1 - p)}\\right)^{{{n - k}}}"
    return SM("03", f"Se lanza ${n}$ veces un experimento con probabilidad de éxito ${FR(p)}$. ¿Cuál es la probabilidad de obtener exactamente ${k}$ éxitos?", m(exp),
              [(m(f"\\left({FR(p)}\\right)^{{{k}}}\\left({FR(1 - p)}\\right)^{{{n - k}}}"), "olvida el coeficiente binomial"),
               (m(f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{n - k}}}\\left({FR(1 - p)}\\right)^{{{k}}}"), "intercambia los exponentes"),
               (m(f"\\binom{{{n}}}{{{k}}}\\left({FR(p)}\\right)^{{{k}}}"), "olvida la probabilidad de fracaso")], "M", RP)


def bi_esperanza(r, F):
    n = r.choice([10, 20, 25, 40, 50, 100])
    p = r.choice([Q(1, 2), Q(1, 4), Q(1, 5), Q(1, 10), Q(3, 10), Q(2, 5)])
    e, v = n * p, n * p * (1 - p)
    pide = r.choice(["e", "v"])
    if pide == "e":
        return SM("05", f"Si $X\\sim B({n};\\,{N(p)})$, ¿cuál es su valor esperado?", m(N(e)),
                  opc(m(N(e)), (m(N(v)), "calcula la varianza"), (m(N(n * (1 - p))), "usa la probabilidad de fracaso"), (m(N(p)), "da solo la probabilidad"), (m(N(e + 1)), "se equivoca al multiplicar")), "B", RP)
    return SM("05", f"Si $X\\sim B({n};\\,{N(p)})$, ¿cuál es su varianza?", m(N(v)),
              opc(m(N(v)), (m(N(e)), "calcula el valor esperado"), (m(N(n * p * p)), "usa $np^2$"), (m(N(math.sqrt(v), 2)), "calcula la desviación estándar")), "M", RP)


def bi_coef(r, F):
    n, k = r.randint(4, 10), None
    k = r.randint(1, n - 1)
    c = math.comb(n, k)
    return SM("02", f"¿Cuál es el valor de $\\dbinom{{{n}}}{{{k}}}$?", m(c),
              opc(m(c), (m(math.perm(n, k)), "calcula una variación"), (m(N(Q(n, k))) if Q(n, k).denominator == 1 else m(c + n), "divide $n$ por $k$"), (m(n * k), "multiplica $n$ por $k$"), (m(math.comb(n, k - 1)), "usa $k-1$")), "B", RP)


def bi_grafico(r, F):
    n = r.choice([3, 4])
    p = Q(1, 2)
    ps = [math.comb(n, k) * p ** n for k in range(n + 1)]
    k = r.randint(0, n)
    fig = F(E.bastones(list(range(n + 1)), ps, ancho=4.4, alto=2.6))
    return SM("06", f"El gráfico muestra la distribución de $X$: número de caras al lanzar ${n}$ monedas. ¿Cuál es $P(X={k})$?\\\\{fig}", fm(ps[k]),
              opc(fm(ps[k]), (fm(Q(1, n + 1)), "supone que todos los valores son igualmente probables"), (fm(Q(math.comb(n, k), n)), "divide por $n$"), (fm(sum(ps[:k + 1])), "acumula las probabilidades"),
                  (fm(ps[(k + 1) % (n + 1)]), "lee el bastón de al lado")), "M", RE)


def bi_bernoulli(r, F):
    casos = [("lanzar un dado y observar si sale $6$", "Sí, con $p=\\frac{1}{6}$"), ("lanzar una moneda y observar si sale cara", "Sí, con $p=\\frac{1}{2}$"),
             ("medir la estatura de una persona", "No, porque tiene más de dos resultados")]
    t, c = r.choice(casos)
    otros = [x for _, x in casos if x != c] + ["Sí, con $p=1$"]
    return SM("01", f"¿El experimento «{t}» es un experimento de Bernoulli?", c, [(o, "no identifica los dos resultados posibles y su probabilidad") for o in otros][:3], "B", AR)


# ================================================================== variedad extra para contenidos con plantillas de gráfico
def pb_dado(r, F):
    cond, fav = r.choice([("un número par", 3), ("un número mayor que $4$", 2), ("un múltiplo de $3$", 2), ("un número primo", 3), ("un número menor que $3$", 2)])
    p = Q(fav, 6)
    return SM("03", f"Se lanza un dado común. ¿Cuál es la probabilidad de obtener {cond}?", fm(p),
              opc(fm(p), (fm(Q(6 - fav, 6)), "calcula la probabilidad del complemento"), (fm(Q(1, 6)), "considera un solo caso"), (m(f"\\dfrac{{{fav}}}{{{6 - fav}}}"), "divide favorables por desfavorables")), "B", RP)


def dos_dados(r, F):
    s = r.randint(3, 11)
    fav = 6 - abs(7 - s)
    p = Q(fav, 36)
    return SM("05", f"Se lanzan dos dados. ¿Cuál es la probabilidad de que la suma sea ${s}$?", fm(p),
              opc(fm(p), (fm(Q(1, 11)), "considera las sumas igualmente probables"), (fm(Q(fav, 12)), "divide por $12$"), (fm(Q(1, 36)), "considera un solo caso"), (fm(Q(fav + 1, 36)), "cuenta un caso de más")), "M", RP)


def mtc_datos(r, F):
    xs = sorted(r.choice([r.sample(range(1, 30), 7), r.sample(range(10, 70), 9)]))
    r.shuffle(xs)
    med = sorted(xs)[len(xs) // 2]
    return SM("02", f"¿Cuál es la mediana de los datos ${';\\ '.join(map(str, xs))}$?", m(med),
              opc(m(med), (m(xs[len(xs) // 2]), "no ordena los datos"), (m(N(Q(sum(xs), len(xs)), 1)), "calcula la media"), (m(max(xs) - min(xs)), "calcula el rango")), "M", RP)


PLANTILLAS = {
    "7B-EST-TABL": [ta_tabla_frec, ta_variable, ta_muestra, D.mtc_moda_barras, D.pb_bolitas, D.ag_leer],
    "2M-EST-COMB": [cm_factorial, cm_variacion, cm_combinacion, cm_anagrama, cm_probabilidad, cm_tecnica],
    "2M-EST-VAD": [va_esperanza, va_falta, va_acumulada, va_juego],
    "4M-EST-BIN": [bi_prob, bi_esperanza, bi_coef, bi_grafico, bi_bernoulli],
    "7B-EST-PROB": [pb_dado, dos_dados],
    "7B-EST-MTC": [mtc_datos],
    "8B-EST-COMB": [dos_dados, cm_factorial],
    "1M-EST-PROB": [dos_dados],
}
# las plantillas tomadas de otros contenidos van con un subtema de este contenido
SUB = {("7B-EST-TABL", "mtc_moda_barras"): "05", ("7B-EST-TABL", "pb_bolitas"): "05", ("7B-EST-TABL", "ag_leer"): "07",
       ("8B-EST-COMB", "dos_dados"): "05", ("8B-EST-COMB", "cm_factorial"): "03", ("1M-EST-PROB", "dos_dados"): "07"}


def _con_sub(g, sub):
    def h(r, F):
        x = g(r, F)
        return dict(x, sub=sub) if x else x
    h.__name__ = g.__name__
    return h


PLANTILLAS = {cod: [_con_sub(g, SUB[(cod, g.__name__)]) if (cod, g.__name__) in SUB else g for g in gens] for cod, gens in PLANTILLAS.items()}


# ================================================================== 8B-EST-COMB: más variedad
def co_claves(r, F):
    dig, largo = r.choice([(10, 3), (10, 4), (5, 3), (4, 4), (6, 2), (26, 2)])
    rep = r.choice([True, False])
    c = dig ** largo if rep else math.perm(dig, largo)
    simb = "letras" if dig == 26 else ("dígitos" if dig == 10 else f"símbolos (hay ${dig}$ disponibles)")
    return SM("03", f"¿Cuántas claves de ${largo}$ {simb} se pueden formar{', pudiendo repetirse' if rep else ', sin repetir ninguno'}?", m(N(c)),
              opc(m(N(c)), (m(N(math.perm(dig, largo))) if rep else m(N(dig ** largo)), "no considera si hay repetición" if rep else "permite repeticiones"), (m(N(dig * largo)), "multiplica en vez de elevar"),
                  (m(N(math.comb(dig, largo))), "no considera el orden"), (m(N(dig + largo)), "suma las cantidades")), "M", MO)


def co_aditivo(r, F):
    a, b, c = r.randint(2, 8), r.randint(2, 8), r.randint(2, 6)
    tot = a + b + c
    return SM("04", f"Para ir de vacaciones se puede elegir entre ${a}$ destinos de playa, ${b}$ de montaña o ${c}$ de ciudad. Si se elige un solo destino, ¿cuántas opciones hay?", m(tot),
              opc(m(tot), (m(a * b * c), "multiplica en vez de sumar"), (m(a + b), "omite un grupo"), (m(a * b + c), "mezcla suma y producto"), (m(tot - 1), "se equivoca al sumar")), "B", MO)


def co_moneda_dado(r, F):
    fav_txt, fav = r.choice([("cara y un número par", 3), ("sello y un número mayor que $4$", 2), ("cara y un $6$", 1), ("sello y un número menor que $5$", 4)])
    filas = [["Cara"] + [f"$C{k}$" for k in range(1, 7)], ["Sello"] + [f"$S{k}$" for k in range(1, 7)]]
    fig = F(E.tabla(["", "1", "2", "3", "4", "5", "6"], filas))
    p = Q(fav, 12)
    return SM("01", f"La tabla muestra los resultados de lanzar una moneda y un dado. ¿Cuál es la probabilidad de obtener {fav_txt}?\\\\{fig}", fm(p),
              opc(fm(p), (fm(Q(fav, 6)), "considera solo el dado"), (fm(Q(1, 12)), "considera un solo resultado"), (fm(Q(1, 2) + Q(fav, 6)), "suma las probabilidades"), (fm(Q(fav, 8)), "cuenta mal los resultados")), "M", RE)


PLANTILLAS["8B-EST-COMB"] = PLANTILLAS["8B-EST-COMB"] + [co_claves, co_aditivo, co_moneda_dado]


def co_arbol_ropa(r, F):
    """Árbol de dos niveles con opciones al azar: se cuentan las combinaciones (la figura es el dato)."""
    A = r.choice([("Polera", ["Blanca", "Negra", "Gris", "Azul", "Roja"]), ("Jugo", ["Naranja", "Piña", "Frutilla", "Mango"]), ("Bus", ["Línea 1", "Línea 2", "Línea 3", "Línea 4"])])
    B = r.choice([("Pantalón", ["Jeans", "Buzo", "Short"]), ("Snack", ["Galletas", "Barra", "Fruta"]), ("Horario", ["7:00", "8:00", "9:00"])])
    la, lb = r.sample(A[1], r.randint(2, len(A[1]))), r.sample(B[1], r.randint(2, len(B[1])))
    fig = F(E.arbol([[(x, "") for x in la], [(y, "") for y in lb]], ancho=4.2))
    extra = r.choice([1, 2, 3])
    tot = len(la) * len(lb) * extra
    txt = "" if extra == 1 else f" Además, cada combinación se puede pedir en ${extra}$ tamaños."
    return SM("02", f"El diagrama muestra las opciones de {A[0].lower()} y {B[0].lower()}.{txt} ¿Cuántas combinaciones distintas hay en total?\\\\{fig}", m(tot),
              opc(m(tot), (m(len(la) + len(lb) + (extra if extra > 1 else 0)), "suma las opciones"), (m(len(la) * len(lb)) if extra > 1 else m(len(la) * len(lb) + 1), "olvida los tamaños" if extra > 1 else "cuenta una rama de más"),
                  (m(len(la) + len(lb)), "suma las ramas de cada nivel"), (m(tot * 2), "cuenta dos veces")), "M", MO)


PLANTILLAS["8B-EST-COMB"] = PLANTILLAS["8B-EST-COMB"] + [co_arbol_ropa]
