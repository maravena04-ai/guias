"""Regla 30 · 4M-NUM-FIN (matemática financiera, 4° medio). Montos en pesos redondeados al entero."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, S, num, NOMBRES


def p(x):
    return f"\\$\\,{num(round(x))}"


def pc(x):
    return f"{num(x)}\\%"


def cap(r):
    return r.choice([100000, 200000, 250000, 300000, 400000, 500000, 800000, 1000000, 1500000, 2000000])


def tasa(r):
    return r.choice([2, 3, 4, 5, 6, 8, 10, 12])


def cuota(C, i, n):
    return C * i / (1 - (1 + i) ** -n)


def ahorro(D, i, n):
    return D * ((1 + i) ** n - 1) / i


# ================================================================== 01 factores de variación
def s1_factor(r):
    a = r.choice([5, 10, 12, 15, 19, 20, 25, 30])
    sube = r.random() < 0.5
    f = 1 + a / 100 if sube else 1 - a / 100
    return S(f"¿Cuál es el factor de variación de {'un aumento' if sube else 'una disminución'} del ${pc(a)}$?", f"${num(round(f, 2))}$",
             [(f"${num(round(2 - f, 2))}$", "cambia aumento por disminución"), (f"${num(a / 100)}$", "da solo el porcentaje"), (f"${num(a)}$", "no divide por 100")], "Factor $=1\\pm$ tasa.", "B")


def s1_sucesivos(r):
    a, b = r.sample([10, 20, 25, 30, 40], 2)
    f = (1 - a / 100) * (1 - b / 100)
    return S(f"Un producto tiene dos descuentos sucesivos del ${pc(a)}$ y del ${pc(b)}$. ¿Cuál es el descuento total?", f"${pc(round(100 * (1 - f), 1))}$",
             [(f"${pc(a + b)}$", "suma los descuentos"), (f"${pc(round(100 * f, 1))}$", "da lo que se paga"), (f"${pc(abs(a - b))}$", "resta los descuentos")], f"Factor $={num(round(f, 2))}$: se paga el ${pc(round(100 * f, 1))}$.", "M") if a + b != round(100 * (1 - f), 1) else None


def s1_alza_baja(r):
    a = r.choice([10, 20, 25, 50])
    f = (1 + a / 100) * (1 - a / 100)
    return S(f"Un precio sube un ${pc(a)}$ y luego baja un ${pc(a)}$. ¿Qué pasa con el precio?", f"Baja un ${pc(round(100 * (1 - f), 1))}$",
             [("Queda igual", "cree que se compensan"), (f"Sube un ${pc(round(100 * (1 - f), 1))}$", "invierte el sentido"), (f"Baja un ${pc(a)}$", "considera solo la baja")], f"Factor $={num(round(f, 4))}<1$.", "M", "Argumentar")


def s1_original(r):
    a = r.choice([10, 19, 20, 25]); P = r.choice([100, 200, 400, 1000]) * 1000
    f = 1 + a / 100
    return S(f"Después de un aumento del ${pc(a)}$, un producto cuesta ${p(P * f)}$. ¿Cuánto costaba antes?", f"${p(P)}$",
             [(f"${p(P * f * (1 - a / 100))}$", "resta el porcentaje del precio nuevo"), (f"${p(P * f * f)}$", "multiplica de nuevo"), (f"${p(P * f - a * 1000)}$", "resta un monto fijo")], f"${p(P * f)}\\div{num(f)}={p(P)}$.", "A")


# ================================================================== 02 interés simple
def s2_interes(r):
    C, t, n = cap(r), tasa(r), r.randint(2, 6)
    I = C * t / 100 * n
    return S(f"¿Cuánto interés simple genera un capital de ${p(C)}$ al ${pc(t)}$ anual durante ${n}$ años?", f"${p(I)}$",
             [(f"${p(C * t / 100)}$", "calcula un solo año"), (f"${p(C + I)}$", "da el monto final"), (f"${p(C * (1 + t / 100) ** n - C)}$", "usa interés compuesto")], f"$I={p(C)}\\cdot{num(t / 100)}\\cdot{n}$.", "B")


def s2_tiempo(r):
    C, t = cap(r), tasa(r); n = r.randint(2, 6)
    I = C * t / 100 * n
    return S(f"¿Cuántos años debe estar un capital de ${p(C)}$ al ${pc(t)}$ anual simple para ganar ${p(I)}$ de interés?", f"${n}$ años",
             [(f"${n + 1}$ años", "suma el capital"), (f"${num(round(I / C, 2))}$ años", "olvida la tasa"), (f"${n * 12}$ años", "confunde meses con años")], f"$n=\\dfrac{{I}}{{C\\cdot i}}={n}$.", "M")


def s2_tasa(r):
    C = cap(r); t = tasa(r); n = r.randint(2, 5)
    M = C * (1 + t / 100 * n)
    return S(f"Un capital de ${p(C)}$ se transforma en ${p(M)}$ en ${n}$ años con interés simple. ¿Cuál es la tasa anual?", f"${pc(t)}$",
             [(f"${pc(t * n)}$", "no divide por los años"), (f"${pc(round(100 * M / C, 1))}$", "divide el monto por el capital"), (f"${pc(t + n)}$", "suma años y tasa")], f"$I={p(M - C)}$; $i=\\dfrac{{I}}{{C\\cdot n}}$.", "M") if t * n != t + n else None


def s2_meses(r):
    C = cap(r); t = r.choice([12, 18, 24]); m = r.choice([3, 4, 6, 9])
    I = C * t / 100 * m / 12
    return S(f"¿Cuánto interés simple genera ${p(C)}$ al ${pc(t)}$ anual durante ${m}$ meses?", f"${p(I)}$",
             [(f"${p(C * t / 100 * m)}$", "usa los meses como años"), (f"${p(C * t / 100)}$", "calcula un año completo"), (f"${p(C * t / 100 / 12)}$", "calcula un solo mes")], f"$I={p(C)}\\cdot{num(t / 100)}\\cdot\\dfrac{{{m}}}{{12}}$.", "M")


# ================================================================== 03 interés compuesto
def s3_monto(r):
    C, t, n = cap(r), tasa(r), r.randint(2, 4)
    M = C * (1 + t / 100) ** n
    return S(f"¿Qué monto se obtiene con ${p(C)}$ al ${pc(t)}$ anual compuesto durante ${n}$ años?", f"${p(M)}$",
             [(f"${p(C * (1 + t / 100 * n))}$", "usa interés simple"), (f"${p(M - C)}$", "da solo el interés"), (f"${p(C * (1 + t / 100) ** (n - 1))}$", "cuenta un año menos")], f"$M={p(C)}\\cdot{num(1 + t / 100)}^{{{n}}}$.", "M")


# ================================================================== 04 simple vs compuesto
def e4_tabla(r):
    C, t = cap(r), tasa(r)
    filas = "; ".join(f"año {k}: simple {p(C * (1 + t / 100 * k))}, compuesto {p(C * (1 + t / 100) ** k)}" for k in (1, 2, 3))
    return E("Completa una tabla con el monto año a año con interés simple y con interés compuesto, y compara.",
             f"Capital ${p(C)}$ al ${pc(t)}$ anual, durante $3$ años.", filas + ". Desde el segundo año el compuesto es mayor, porque los intereses también ganan intereses.", "M", "Representar")


def e4_diferencia(r):
    C, t, n = cap(r), tasa(r), r.randint(4, 8)
    s, c = C * (1 + t / 100 * n), C * (1 + t / 100) ** n
    return E("Calcula cuánto más se gana con interés compuesto que con interés simple.", f"${p(C)}$ al ${pc(t)}$ anual durante ${n}$ años.",
             f"Simple: ${p(s)}$. Compuesto: ${p(c)}$. Diferencia: \\ro{{${p(c - s)}$}}.", "M")


def e4_decide(r):
    C = cap(r); n = r.randint(3, 6); ts = r.choice([6, 7, 8]); tc = ts - 1
    s, c = C * (1 + ts / 100 * n), C * (1 + tc / 100) ** n
    mejor = "el banco A (simple)" if s > c else "el banco B (compuesto)"
    return E("Decide cuál opción conviene más y justifica con cálculos.",
             f"Para ahorrar ${p(C)}$ durante ${n}$ años, el banco A ofrece ${pc(ts)}$ anual simple y el banco B ${pc(tc)}$ anual compuesto.",
             f"A: ${p(s)}$. B: ${p(c)}$. Conviene \\ro{{{mejor}}}.", "A", "Argumentar")


def e4_intereses(r):
    C, t = cap(r), tasa(r)
    return E("Calcula el interés que se gana solo en el tercer año, con interés simple y con interés compuesto.", f"${p(C)}$ al ${pc(t)}$ anual.",
             f"Simple: ${p(C * t / 100)}$ (igual todos los años). Compuesto: ${p(C * (1 + t / 100) ** 2 * t / 100)}$, porque se calcula sobre el monto del segundo año.", "A", "Argumentar")


def e4_grafico(r):
    t = tasa(r)
    return E("Explica con tus palabras cómo se ven los gráficos del monto en el tiempo.", f"Un capital al ${pc(t)}$ anual, con interés simple y con interés compuesto.",
             "Con interés simple el gráfico es una recta (crece lo mismo cada año); con interés compuesto es una curva exponencial que crece cada vez más rápido. Parten del mismo capital.", "M", "Representar")


def s4_mas(r):
    C, t, n = cap(r), tasa(r), r.randint(3, 6)
    d = C * (1 + t / 100) ** n - C * (1 + t / 100 * n)
    return S(f"Con ${p(C)}$ al ${pc(t)}$ anual durante ${n}$ años, ¿cuánto más se obtiene con interés compuesto que con simple?", f"${p(d)}$",
             [(f"${p(C * (1 + t / 100) ** n - C)}$", "da el interés compuesto"), (f"${p(C * t / 100 * n)}$", "da el interés simple"), ("$\\$\\,0$", "cree que son iguales")], "Se restan ambos montos.", "M")


def s4_un_ano(r):
    C, t = cap(r), tasa(r)
    return S(f"Con ${p(C)}$ al ${pc(t)}$ anual durante $1$ año, ¿qué se puede decir del interés simple y del compuesto?", "Son iguales",
             [("El compuesto es mayor", "no ve que en un período no hay interés sobre interés"), ("El simple es mayor", "se confunde"), ("El compuesto es el doble", "multiplica")],
             f"En un solo período ambos dan ${p(C * t / 100)}$.", "M", "Argumentar")


def s4_grafico(r):
    t = tasa(r)
    return S(f"Al graficar el monto de un capital al ${pc(t)}$ anual en el tiempo, el interés compuesto se representa con:", "una curva exponencial",
             [("una recta", "lo confunde con el simple"), ("una parábola que baja", "confunde la forma"), ("una recta horizontal", "cree que el monto no cambia")], "El monto se multiplica por un factor fijo cada período.", "M", "Representar")


def s4_tercer(r):
    C, t = cap(r), tasa(r)
    ic = C * (1 + t / 100) ** 2 * t / 100
    return S(f"Un capital de ${p(C)}$ está al ${pc(t)}$ anual compuesto. ¿Cuánto interés gana solo durante el tercer año?", f"${p(ic)}$",
             [(f"${p(C * t / 100)}$", "lo calcula sobre el capital inicial"), (f"${p(C * (1 + t / 100) ** 3 - C)}$", "da el interés de los tres años"), (f"${p(3 * C * t / 100)}$", "usa interés simple acumulado")], "Se calcula sobre el monto al final del segundo año.", "A")


# ================================================================== 05 capitalización
def s5_mensual(r):
    C = cap(r); t = r.choice([12, 24]); n = r.choice([1, 2])
    M = C * (1 + t / 1200) ** (12 * n)
    return S(f"Se invierten ${p(C)}$ al ${pc(t)}$ anual capitalizable mensualmente durante ${n}$ año{'s' if n > 1 else ''}. ¿Cuál es el monto?", f"${p(M)}$",
             [(f"${p(C * (1 + t / 100) ** n)}$", "capitaliza anualmente"), (f"${p(C * (1 + t / 100) ** (12 * n))}$", "no divide la tasa por 12"), (f"${p(C * (1 + t / 100 * n))}$", "usa interés simple")], f"$M={p(C)}\\left(1+\\dfrac{{{num(t / 100)}}}{{12}}\\right)^{{{12 * n}}}$.", "A")


def s5_periodos(r):
    n = r.randint(2, 6); k = r.choice([("mensual", 12), ("trimestral", 4), ("semestral", 2)])
    return S(f"Un capital se invierte durante ${n}$ años con capitalización {k[0]}. ¿Cuántos períodos de capitalización hay?", f"${n * k[1]}$",
             [(f"${n}$", "cuenta años"), (f"${k[1]}$", "cuenta un solo año"), (f"${n + k[1]}$", "suma")], f"${n}\\cdot{k[1]}={n * k[1]}$.", "B")


def s5_tasa_periodo(r):
    t = r.choice([6, 8, 12, 24]); k = r.choice([("mensual", 12), ("trimestral", 4), ("semestral", 2)])
    return S(f"Una tasa del ${pc(t)}$ anual con capitalización {k[0]} equivale a una tasa por período de:", f"${pc(round(t / k[1], 2))}$",
             [(f"${pc(t)}$", "no divide la tasa"), (f"${pc(t * k[1])}$", "multiplica"), (f"${pc(round(t / 12, 2)) if k[1] != 12 else pc(t / 4)}$", "divide por otro número de períodos")], f"${t}\\div{k[1]}$.", "M") if round(t / k[1], 2) != (round(t / 12, 2) if k[1] != 12 else t / 4) else None


def s5_conviene(r):
    t = tasa(r)
    return S(f"A una misma tasa anual del ${pc(t)}$, ¿qué capitalización da el mayor monto al cabo de un año?", "Mensual",
             [("Anual", "cree que capitalizar menos veces da más"), ("Semestral", "elige una intermedia"), ("Todas dan lo mismo", "no ve el efecto del interés sobre interés")], "Mientras más períodos, más se capitaliza el interés.", "M", "Argumentar")


# ================================================================== 06 tasas equivalentes
def e6_mensual(r):
    m = r.choice([0.8, 1, 1.5, 2, 2.5, 3])
    a = ((1 + m / 100) ** 12 - 1) * 100
    return E("Calcula la tasa efectiva anual equivalente a la tasa mensual compuesta (redondea a la décima).", f"${pc(m)}$ mensual",
             f"$(1+{num(m / 100)})^{{12}}-1\\approx\\ro{{{pc(round(a, 1))}}}$ anual.", "M")


def e6_anual_mensual(r):
    a = r.choice([6, 8, 10, 12, 15, 20])
    m = ((1 + a / 100) ** (1 / 12) - 1) * 100
    return E("Calcula la tasa mensual compuesta equivalente a la tasa anual (redondea a la centésima).", f"${pc(a)}$ anual",
             f"$(1+{num(a / 100)})^{{1/12}}-1\\approx\\ro{{{pc(round(m, 2))}}}$ mensual.", "A")


def e6_compara(r):
    m = r.choice([1, 1.5, 2]); a = round(((1 + m / 100) ** 12 - 1) * 100 + r.choice([-2, 2]), 0)
    tae = ((1 + m / 100) ** 12 - 1) * 100
    mejor = "la mensual" if tae > a else "la anual"
    return E("Decide qué tasa conviene más para ahorrar, comparando sus tasas efectivas anuales.", f"${pc(m)}$ mensual compuesto o ${pc(int(a))}$ anual.",
             f"La mensual equivale a ${pc(round(tae, 1))}$ anual: conviene \\ro{{{mejor}}}.", "A", "Argumentar")


def e6_trimestral(r):
    q = r.choice([2, 3, 4, 5])
    a = ((1 + q / 100) ** 4 - 1) * 100
    return E("Calcula la tasa efectiva anual equivalente a la tasa trimestral compuesta (redondea a la décima).", f"${pc(q)}$ trimestral",
             f"$(1+{num(q / 100)})^{{4}}-1\\approx\\ro{{{pc(round(a, 1))}}}$ anual.", "M")


def e6_semestral(r):
    s = r.choice([3, 4, 5, 6])
    a = ((1 + s / 100) ** 2 - 1) * 100
    return E("Calcula la tasa efectiva anual equivalente a la tasa semestral compuesta.", f"${pc(s)}$ semestral",
             f"$(1+{num(s / 100)})^2-1=\\ro{{{pc(round(a, 2))}}}$ anual.", "M")


def e6_porque(r):
    m = r.choice([1, 2, 3])
    return E("Explica por qué la tasa anual equivalente no es simplemente $12$ veces la tasa mensual.", f"Tasa de ${pc(m)}$ mensual compuesto.",
             f"Porque cada mes el interés se suma al capital y el mes siguiente también gana intereses: $(1+{num(m / 100)})^{{12}}-1\\approx{pc(round(((1 + m / 100) ** 12 - 1) * 100, 1))}$, más que ${pc(12 * m)}$.", "A", "Argumentar")


def e6_bimestral(r):
    a = r.choice([10, 12, 15])
    b = ((1 + a / 100) ** (1 / 6) - 1) * 100
    return E("Calcula la tasa bimestral compuesta equivalente a la tasa anual (redondea a la centésima).", f"${pc(a)}$ anual",
             f"Hay 6 bimestres: $(1+{num(a / 100)})^{{1/6}}-1\\approx\\ro{{{pc(round(b, 2))}}}$.", "A")


def s6_tae(r):
    m = r.choice([1, 1.5, 2, 2.5])
    a = ((1 + m / 100) ** 12 - 1) * 100
    return S(f"¿Cuál es la tasa efectiva anual aproximada de un ${pc(m)}$ mensual compuesto?", f"${pc(round(a, 1))}$",
             [(f"${pc(12 * m)}$", "multiplica por 12"), (f"${pc(m)}$", "no convierte"), (f"${pc(round(a / 12, 1))}$", "divide en vez de elevar")], f"$(1+{num(m / 100)})^{{12}}-1$.", "M")


def s6_trim(r):
    q = r.choice([2, 3, 4])
    a = ((1 + q / 100) ** 4 - 1) * 100
    return S(f"Una tasa del ${pc(q)}$ trimestral compuesto equivale a una tasa anual de aproximadamente:", f"${pc(round(a, 1))}$",
             [(f"${pc(4 * q)}$", "multiplica por 4"), (f"${pc(12 * q)}$", "multiplica por 12"), (f"${pc(round(((1 + q / 100) ** 3 - 1) * 100, 1))}$", "eleva a 3")], f"$(1+{num(q / 100)})^4-1$.", "M")


def s6_formula(r):
    m = r.choice([1, 2, 3])
    return S(f"¿Qué expresión da la tasa efectiva anual equivalente a ${pc(m)}$ mensual compuesto?", f"$(1+{num(m / 100)})^{{12}}-1$",
             [(f"$12\\cdot{num(m / 100)}$", "usa interés simple"), (f"$(1+{num(m / 100)})^{{12}}$", "olvida restar 1"), (f"$(1+12\\cdot{num(m / 100)})-1$", "multiplica dentro del paréntesis")], "Se capitaliza 12 veces.", "M", "Representar")


def s6_mayor(r):
    m = r.choice([1, 2])
    return S(f"La tasa efectiva anual de un ${pc(m)}$ mensual compuesto es:", f"mayor que ${pc(12 * m)}$",
             [(f"igual a ${pc(12 * m)}$", "usa interés simple"), (f"menor que ${pc(12 * m)}$", "invierte la comparación"), (f"igual a ${pc(m)}$", "no convierte")], "El interés sobre interés la hace mayor.", "M", "Argumentar")


def s6_anual_men(r):
    a = r.choice([12.68, 26.82])
    m = 1 if a == 12.68 else 2
    return S(f"¿Qué tasa mensual compuesta equivale a ${pc(a)}$ anual?", f"${pc(m)}$",
             [(f"${pc(round(a / 12, 2))}$", "divide por 12"), (f"${pc(round(a, 1))}$", "no convierte"), (f"${pc(m + 1)}$", "estima mal")], f"$(1+{num(m / 100)})^{{12}}-1\\approx{pc(a)}$.", "A")


# ================================================================== 07 tiempo y tasa con logaritmos
def e7_duplica(r):
    t = r.choice([3, 4, 5, 6, 8, 9, 10, 12])
    n = math.log(2) / math.log(1 + t / 100)
    return E("Calcula con logaritmos en cuántos años se duplica el capital (redondea a la décima).", f"Tasa ${pc(t)}$ anual compuesto.",
             f"$(1+{num(t / 100)})^n=2\\Rightarrow n=\\dfrac{{\\log 2}}{{\\log {num(1 + t / 100)}}}\\approx\\ro{{{num(round(n, 1))}}}$ años.", "M")


def e7_triplica(r):
    t = r.choice([5, 6, 8, 10])
    n = math.log(3) / math.log(1 + t / 100)
    return E("Calcula con logaritmos en cuántos años se triplica el capital (redondea a la décima).", f"Tasa ${pc(t)}$ anual compuesto.",
             f"$n=\\dfrac{{\\log 3}}{{\\log {num(1 + t / 100)}}}\\approx\\ro{{{num(round(n, 1))}}}$ años.", "A")


def e7_meta(r):
    C = cap(r); f = r.choice([1.5, 2.5]); t = r.choice([5, 6, 8])
    n = math.log(f) / math.log(1 + t / 100)
    return E("Calcula con logaritmos cuántos años tarda el capital en llegar a la meta (redondea al año superior).",
             f"${p(C)}$ al ${pc(t)}$ anual compuesto; meta ${p(C * f)}$.", f"$(1{{,}}{t:02d})^n={num(f)}\\Rightarrow n\\approx{num(round(n, 2))}$: \\ro{{{math.ceil(n)}}} años.", "A", "Modelar")


def e7_tasa(r):
    C = cap(r); n = r.choice([5, 8, 10]); t = r.choice([4, 5, 6, 7])
    M = C * (1 + t / 100) ** n
    return E("Calcula la tasa anual compuesta (redondea a la décima de porcentaje).", f"${p(C)}$ se transforman en ${p(M)}$ en ${n}$ años.",
             f"$(1+i)^{{{n}}}=\\dfrac{{{p(M)}}}{{{p(C)}}}$, $i=\\left(\\dfrac{{M}}{{C}}\\right)^{{1/{n}}}-1\\approx\\ro{{{pc(t)}}}$.", "A")


def e7_regla72(r):
    t = r.choice([3, 4, 6, 8, 9, 12])
    n = math.log(2) / math.log(1 + t / 100)
    return E("Compara la estimación de la regla del $72$ con el cálculo exacto usando logaritmos.", f"Tiempo de duplicación al ${pc(t)}$ anual compuesto.",
             f"Regla del 72: $72\\div{t}={num(round(72 / t, 1))}$ años. Con logaritmos: ${num(round(n, 2))}$ años. La regla da una buena aproximación.", "M", "Argumentar")


def e7_meses(r):
    m = r.choice([1, 1.5, 2])
    n = math.log(2) / math.log(1 + m / 100)
    return E("Calcula con logaritmos cuántos meses tarda en duplicarse un capital (redondea al mes superior).", f"Tasa ${pc(m)}$ mensual compuesto.",
             f"$n=\\dfrac{{\\log 2}}{{\\log {num(1 + m / 100)}}}\\approx{num(round(n, 1))}$: \\ro{{{math.ceil(n)}}} meses.", "A")


def e7_ecuacion(r):
    f = r.choice([2, 3, 4]); t = r.choice([5, 6, 8])
    return E("Escribe la ecuación que permite calcular el tiempo y despeja $n$ usando logaritmos (no es necesario calcular).",
             f"¿En cuántos años un capital al ${pc(t)}$ anual compuesto se multiplica por ${f}$?",
             f"$(1+{num(t / 100)})^n={f}\\Rightarrow n=\\dfrac{{\\log {f}}}{{\\log {num(1 + t / 100)}}}$.", "M", "Representar")


def s7_regla(r):
    t = r.choice([3, 4, 6, 8, 9, 12])
    return S(f"Según la regla del $72$, ¿en cuántos años aproximadamente se duplica un capital al ${pc(t)}$ anual?", f"${num(round(72 / t, 1))}$ años",
             [(f"${num(round(100 / t, 1))}$ años", "usa 100 en vez de 72"), (f"${72 * t}$ años", "multiplica"), (f"${num(round(72 / t / 2, 1))}$ años", "divide de nuevo por 2")], f"$72\\div{t}$.", "B")


def s7_ecuacion(r):
    t = r.choice([5, 6, 8]); f = r.choice([2, 3])
    return S(f"¿Qué expresión da el número de años $n$ para que un capital al ${pc(t)}$ anual compuesto se multiplique por ${f}$?", f"$n=\\dfrac{{\\log {f}}}{{\\log {num(1 + t / 100)}}}$",
             [(f"$n=\\dfrac{{{f}}}{{{num(1 + t / 100)}}}$", "olvida los logaritmos"), (f"$n=\\log\\dfrac{{{f}}}{{{num(1 + t / 100)}}}$", "aplica mal la propiedad"), (f"$n=\\dfrac{{\\log {f}}}{{\\log {num(t / 100)}}}$", "olvida el 1 del factor")], f"$(1+{num(t / 100)})^n={f}$.", "M", "Representar")


def s7_duplica(r):
    t = r.choice([4, 6, 8, 10])
    n = math.log(2) / math.log(1 + t / 100)
    return S(f"Con logaritmos, ¿en cuántos años aproximadamente se duplica un capital al ${pc(t)}$ anual compuesto?", f"${num(round(n, 1))}$ años",
             [(f"${num(round(100 / t, 1))}$ años", "usa interés simple"), (f"${num(round(n / 2, 1))}$ años", "divide por 2"), (f"${num(round(2 * n, 1))}$ años", "lo calcula para cuadruplicar")], f"$\\dfrac{{\\log 2}}{{\\log {num(1 + t / 100)}}}$.", "M")


def s7_tasa(r):
    t = r.choice([5, 6, 7, 8]); n = r.choice([6, 9, 10])
    f = (1 + t / 100) ** n
    return S(f"Un capital se multiplica por ${num(round(f, 3))}$ en ${n}$ años con interés compuesto. ¿Cuál es la tasa anual?", f"${pc(t)}$",
             [(f"${pc(round((f - 1) / n * 100, 1))}$", "usa interés simple"), (f"${pc(round(100 * (f - 1), 1))}$", "da la variación total"), (f"${pc(t + 1)}$", "estima mal")], f"$i={num(round(f, 3))}^{{1/{n}}}-1$.", "A")


def s7_triplica(r):
    t = r.choice([6, 8, 10])
    n = math.log(3) / math.log(1 + t / 100)
    return S(f"¿En cuántos años aproximadamente se triplica un capital al ${pc(t)}$ anual compuesto?", f"${num(round(n, 1))}$ años",
             [(f"${num(round(200 / t, 1))}$ años", "usa interés simple"), (f"${num(round(3 * 72 / t / 2, 1))}$ años", "adapta mal la regla del 72"), (f"${num(round(math.log(2) / math.log(1 + t / 100), 1))}$ años", "calcula la duplicación")], f"$\\dfrac{{\\log 3}}{{\\log {num(1 + t / 100)}}}$.", "A")


# ================================================================== 08 valor presente
def s8_vp(r):
    M = r.choice([1, 2, 5, 10]) * 1000000; t = tasa(r); n = r.randint(2, 5)
    V = M / (1 + t / 100) ** n
    return S(f"¿Cuánto hay que depositar hoy al ${pc(t)}$ anual compuesto para tener ${p(M)}$ en ${n}$ años?", f"${p(V)}$",
             [(f"${p(M * (1 - t / 100 * n))}$", "resta el interés simple"), (f"${p(M * (1 + t / 100) ** n)}$", "multiplica en vez de dividir"), (f"${p(M / (1 + t / 100 * n))}$", "usa interés simple")], f"$VP=\\dfrac{{{p(M)}}}{{{num(1 + t / 100)}^{{{n}}}}}$.", "M")


def s8_formula(r):
    t = tasa(r); n = r.randint(2, 6)
    return S(f"¿Qué expresión da el valor presente de un monto $M$ a recibir en ${n}$ años al ${pc(t)}$ anual compuesto?", f"$\\dfrac{{M}}{{{num(1 + t / 100)}^{{{n}}}}}$",
             [(f"$M\\cdot{num(1 + t / 100)}^{{{n}}}$", "calcula el valor futuro"), (f"$\\dfrac{{M}}{{1+{num(t / 100)}\\cdot{n}}}$", "usa interés simple"), (f"$M-{num(t / 100)}\\cdot{n}$", "resta la tasa")], "Se descuenta el monto.", "M", "Representar")


def s8_compara(r):
    A = r.choice([1000000, 2000000]); t = tasa(r); n = r.randint(2, 4)
    B = round(A * (1 + t / 100) ** n * r.choice([0.95, 1.05]), -3)
    vp = B / (1 + t / 100) ** n
    mejor = f"${p(A)}$ hoy" if A > vp else f"${p(B)}$ en ${n}$ años"
    peor = f"${p(B)}$ en ${n}$ años" if A > vp else f"${p(A)}$ hoy"
    return S(f"Con una tasa del ${pc(t)}$ anual compuesto, ¿qué conviene más: ${p(A)}$ hoy o ${p(B)}$ en ${n}$ años?", mejor,
             [(peor, "compara montos sin descontar"), ("Da lo mismo", "no calcula el valor presente"), ("No se puede saber", "cree que falta información")], f"El valor presente de ${p(B)}$ es ${p(vp)}$.", "A", "Argumentar")


# ================================================================== 09 ahorro periódico
def e9_monto(r):
    D = r.choice([20000, 30000, 50000, 100000]); i = r.choice([0.5, 1]); n = r.choice([6, 12, 18, 24])
    M = ahorro(D, i / 100, n)
    return E("Calcula el monto acumulado con depósitos iguales al final de cada mes (usa la fórmula del ahorro periódico).",
             f"${p(D)}$ mensuales al ${pc(i)}$ mensual durante ${n}$ meses.", f"$M={p(D)}\\cdot\\dfrac{{(1+{num(i / 100)})^{{{n}}}-1}}{{{num(i / 100)}}}\\approx\\ro{{{p(M)}}}$.", "A")


def e9_deposito(r):
    M = r.choice([1, 2, 3]) * 1000000; i = r.choice([0.5, 1]); n = r.choice([12, 24, 36])
    D = M * (i / 100) / ((1 + i / 100) ** n - 1)
    return E("Calcula cuánto hay que depositar al final de cada mes para reunir la meta.", f"Meta ${p(M)}$ en ${n}$ meses al ${pc(i)}$ mensual.",
             f"$D=\\dfrac{{{p(M)}\\cdot{num(i / 100)}}}{{(1+{num(i / 100)})^{{{n}}}-1}}\\approx\\ro{{{p(D)}}}$.", "A")


def e9_tabla(r):
    D = r.choice([100000, 200000]); t = r.choice([5, 10])
    m1 = D; m2 = m1 * (1 + t / 100) + D; m3 = m2 * (1 + t / 100) + D
    return E("Completa año a año el saldo de una cuenta de ahorro con depósitos al final de cada año.", f"Depósitos de ${p(D)}$ anuales al ${pc(t)}$ anual, durante 3 años.",
             f"Año 1: ${p(m1)}$; año 2: ${p(m2)}$; año 3: \\ro{{${p(m3)}$}}.", "M", "Representar")


def e9_intereses(r):
    D = r.choice([50000, 100000]); i = r.choice([1]); n = r.choice([12, 24])
    M = ahorro(D, i / 100, n)
    return E("Calcula el monto acumulado y cuánto de él corresponde a intereses.", f"${p(D)}$ al final de cada mes al ${pc(i)}$ mensual durante ${n}$ meses.",
             f"Monto $\\approx{p(M)}$; depositado ${p(D * n)}$; intereses \\ro{{${p(M - D * n)}$}}.", "A")


def s9_monto(r):
    D = r.choice([100000, 200000]); t = r.choice([5, 10]); n = r.choice([2, 3])
    M = ahorro(D, t / 100, n)
    return S(f"Se depositan ${p(D)}$ al final de cada año durante ${n}$ años al ${pc(t)}$ anual compuesto. ¿Cuánto hay al final?", f"${p(M)}$",
             [(f"${p(D * n)}$", "olvida los intereses"), (f"${p(D * n * (1 + t / 100) ** n)}$", "capitaliza todo por igual"), (f"${p(D * (1 + t / 100) ** n)}$", "considera un solo depósito")], "Cada depósito gana intereses según los años que queda.", "A")


def s9_depositado(r):
    D = r.choice([20000, 50000]); n = r.choice([12, 24, 36])
    return S(f"Si se depositan ${p(D)}$ al mes durante ${n}$ meses, ¿cuánto dinero se depositó en total (sin intereses)?", f"${p(D * n)}$",
             [(f"${p(D * 12)}$", "cuenta un año"), (f"${p(D * n / 12)}$", "divide por 12"), (f"${p(D + n)}$", "suma")], f"${p(D)}\\cdot{n}$.", "B")


def s9_formula(r):
    i = r.choice([0.5, 1, 2]); n = r.choice([12, 24])
    return S(f"¿Qué expresión da el monto acumulado con depósitos $D$ al final de cada mes, al ${pc(i)}$ mensual, durante ${n}$ meses?", f"$D\\cdot\\dfrac{{(1+{num(i / 100)})^{{{n}}}-1}}{{{num(i / 100)}}}$",
             [(f"$D\\cdot{n}$", "olvida los intereses"), (f"$D\\cdot(1+{num(i / 100)})^{{{n}}}$", "trata los depósitos como uno solo"), (f"$D\\cdot\\dfrac{{(1+{num(i / 100)})^{{{n}}}}}{{{num(i / 100)}}}$", "olvida restar 1")], "Es la fórmula del ahorro periódico.", "M", "Representar")


def s9_intereses(r):
    D = 100000; t = 10; n = 3
    M = ahorro(D, t / 100, n)
    k = r.choice([1, 2])
    D *= k
    M *= k
    return S(f"Se depositan ${p(D)}$ al final de cada año durante $3$ años al $10\\%$ anual compuesto. ¿Cuánto se gana en intereses?", f"${p(M - 3 * D)}$",
             [(f"${p(M)}$", "da el monto total"), (f"${p(3 * D * 0.1)}$", "calcula un interés simple de un año"), (f"${p(D * 1.1 ** 3 - D)}$", "considera un solo depósito")], f"Monto ${p(M)}$ menos lo depositado ${p(3 * D)}$.", "A")


def s9_deposito(r):
    M = r.choice([1, 2]) * 1000000; i = 1; n = r.choice([10, 20])
    D = M * 0.01 / (1.01 ** n - 1)
    return S(f"¿Cuánto hay que depositar al final de cada mes para reunir ${p(M)}$ en ${n}$ meses al $1\\%$ mensual?", f"${p(D)}$",
             [(f"${p(M / n)}$", "olvida los intereses"), (f"${p(M / n * 1.01)}$", "suma un interés"), (f"${p(M / 1.01 ** n / n)}$", "descuenta todo y divide")], "Se despeja el depósito de la fórmula del ahorro.", "A") if i else None


# ================================================================== 10 créditos en cuotas fijas
def e10_cuota(r):
    C = r.choice([500000, 1000000, 2000000, 3000000]); i = r.choice([1, 1.5, 2]); n = r.choice([6, 12, 18, 24])
    c = cuota(C, i / 100, n)
    return E("Calcula la cuota fija mensual del crédito y el total de intereses pagados.", f"Crédito de ${p(C)}$ al ${pc(i)}$ mensual en ${n}$ cuotas.",
             f"$c={p(C)}\\cdot\\dfrac{{{num(i / 100)}}}{{1-(1+{num(i / 100)})^{{-{n}}}}}\\approx{p(c)}$. Intereses: ${p(c * n)}-{p(C)}=\\ro{{{p(c * n - C)}}}$.", "A")


def e10_total(r):
    c = r.choice([45000, 52000, 87000, 120000]); n = r.choice([12, 24, 36]); C = round(c * n * r.choice([0.75, 0.8, 0.85]), -4)
    return E("Calcula el total pagado y los intereses del crédito.", f"Un crédito de ${p(C)}$ se paga en ${n}$ cuotas de ${p(c)}$.",
             f"Total: ${p(c * n)}$. Intereses: \\ro{{${p(c * n - C)}$}}.", "B")


def e10_amortiza(r):
    C = r.choice([300000, 600000, 900000]); i = r.choice([1, 2]); n = 3
    c = cuota(C, i / 100, n)
    I1 = C * i / 100; A1 = c - I1; S1 = C - A1
    return E("Completa la primera fila de la tabla de amortización: interés del mes, amortización y saldo.",
             f"Crédito de ${p(C)}$ al ${pc(i)}$ mensual en $3$ cuotas de ${p(c)}$.",
             f"Interés: ${p(I1)}$. Amortización: ${p(c)}-{p(I1)}={p(A1)}$. Saldo: \\ro{{${p(S1)}$}}.", "A", "Representar")


def e10_compara_plazo(r):
    C = r.choice([1000000, 2000000]); i = r.choice([1.5, 2]); n1, n2 = 12, 24
    c1, c2 = cuota(C, i / 100, n1), cuota(C, i / 100, n2)
    return E("Compara el mismo crédito en dos plazos: valor de la cuota y total de intereses. ¿Qué ventaja y desventaja tiene el plazo largo?",
             f"${p(C)}$ al ${pc(i)}$ mensual en ${n1}$ o en ${n2}$ cuotas.",
             f"{n1} cuotas: ${p(c1)}$, intereses ${p(c1 * n1 - C)}$. {n2} cuotas: ${p(c2)}$, intereses ${p(c2 * n2 - C)}$. El plazo largo tiene cuota menor pero se pagan más intereses.", "A", "Argumentar")


def e10_cuanto(r):
    c = r.choice([50000, 80000, 100000]); i = 1; n = r.choice([12, 24])
    C = c * (1 - 1.01 ** -n) / 0.01
    return E("Calcula el monto máximo del crédito que se puede pedir si se puede pagar la cuota indicada.", f"Cuota de ${p(c)}$ al $1\\%$ mensual en ${n}$ cuotas.",
             f"$C={p(c)}\\cdot\\dfrac{{1-1{{,}}01^{{-{n}}}}}{{0{{,}}01}}\\approx\\ro{{{p(C)}}}$.", "A", "Modelar") if i else None


def e10_cae(r):
    C = r.choice([500000, 1000000]); n = 12; c = round(cuota(C, r.choice([1.5, 2, 2.5]) / 100, n), -2)
    return E("Calcula el costo total del crédito y qué porcentaje del monto pedido se pagó en intereses.", f"Crédito de ${p(C)}$ en ${n}$ cuotas de ${p(c)}$.",
             f"Costo total ${p(c * n)}$; intereses ${p(c * n - C)}$, o sea el \\ro{{${pc(round(100 * (c * n - C) / C, 1))}$}} del monto.", "M")


def s10_total(r):
    c = r.choice([35000, 48000, 62000]); n = r.choice([12, 18, 24])
    return S(f"Un crédito se paga en ${n}$ cuotas de ${p(c)}$. ¿Cuál es el total pagado?", f"${p(c * n)}$",
             [(f"${p(c * 12)}$", "cuenta solo un año"), (f"${p(c * (n + 1))}$", "cuenta una cuota de más"), (f"${p(c * (n - 1))}$", "cuenta una cuota menos")], f"${p(c)}\\cdot{n}$.", "B") if n != 12 else None


def s10_intereses(r):
    C = r.choice([600000, 1000000]); c = r.choice([57000, 60000, 98000]); n = 12
    if c * n <= C:
        return None
    return S(f"Un crédito de ${p(C)}$ se paga en ${n}$ cuotas de ${p(c)}$. ¿Cuánto se paga de intereses?", f"${p(c * n - C)}$",
             [(f"${p(c * n)}$", "da el total"), (f"${p(C - c)}$", "resta una cuota"), (f"${p(c * n - C - c)}$", "resta una cuota de más")], "Total pagado menos el monto pedido.", "M")


def s10_cuota(r):
    C = r.choice([1000000, 2000000]); i = r.choice([1, 2]); n = r.choice([12, 24])
    c = cuota(C, i / 100, n)
    return S(f"¿Cuál es la cuota fija aproximada de un crédito de ${p(C)}$ al ${pc(i)}$ mensual en ${n}$ cuotas?", f"${p(c)}$",
             [(f"${p(C / n)}$", "olvida los intereses"), (f"${p(C / n * (1 + i / 100))}$", "suma un interés una vez"), (f"${p(C * (1 + i / 100) ** n / n)}$", "capitaliza todo y divide")], "Se usa la fórmula de la cuota fija.", "A")


def s10_plazo(r):
    return S("Si se pide el mismo crédito a la misma tasa pero en más cuotas, entonces:", "la cuota baja y el total de intereses sube",
             [("la cuota baja y los intereses también", "cree que una cuota menor significa pagar menos"), ("la cuota sube y los intereses bajan", "invierte ambos efectos"), ("no cambia nada", "no considera el tiempo")], "Se paga durante más tiempo.", "M", "Argumentar") if r else None


def s10_amort(r):
    C = r.choice([500000, 1000000]); i = r.choice([1, 2])
    return S(f"En un crédito de ${p(C)}$ al ${pc(i)}$ mensual, ¿cuánto interés se paga en la primera cuota?", f"${p(C * i / 100)}$",
             [(f"${p(C * i / 100 * 12)}$", "calcula un año"), (f"${p(C * i)}$", "no divide por 100"), (f"${p(C * (1 + i / 100))}$", "da el monto con interés")], "Interés del primer mes = saldo por tasa.", "M")


# ================================================================== 11 costo total
def e11_compara(r):
    C = 1000000; o1 = (12, r.choice([95000, 98000])); o2 = (18, r.choice([66000, 68000]))
    t1, t2 = o1[0] * o1[1], o2[0] * o2[1]
    mejor = "la primera" if t1 < t2 else "la segunda"
    return E("Compara las dos ofertas de crédito por el costo total y decide cuál conviene si se puede pagar cualquiera de las cuotas.",
             f"Crédito de ${p(C)}$: oferta 1, ${o1[0]}$ cuotas de ${p(o1[1])}$; oferta 2, ${o2[0]}$ cuotas de ${p(o2[1])}$.",
             f"Oferta 1: ${p(t1)}$. Oferta 2: ${p(t2)}$. Conviene \\ro{{{mejor}}} (menor costo total).", "M", "Argumentar")


def e11_gastos(r):
    C = r.choice([500000, 800000]); c = r.choice([50000, 75000]); n = 12; g = r.choice([15000, 25000])
    return E("Calcula el costo total del crédito incluyendo los gastos y la diferencia con lo pedido.", f"Crédito de ${p(C)}$, ${n}$ cuotas de ${p(c)}$ y gastos de ${p(g)}$.",
             f"Costo total ${p(c * n + g)}$; se paga \\ro{{${p(c * n + g - C)}$}} más de lo pedido.", "M") if c * n > C else None


def e11_tienda(r):
    P = r.choice([300000, 450000, 600000]); n = r.choice([6, 12]); c = round(P / n * r.choice([1.15, 1.2, 1.25]), -3)
    return E("Calcula cuánto más se paga comprando en cuotas que al contado, en pesos y en porcentaje.", f"Un televisor cuesta ${p(P)}$ al contado o ${n}$ cuotas de ${p(c)}$.",
             f"En cuotas: ${p(c * n)}$. Diferencia: ${p(c * n - P)}$, un \\ro{{${pc(round(100 * (c * n - P) / P, 1))}$}} más.", "M")


def e11_cuota_max(r):
    s = r.choice([600000, 800000, 1000000])
    return E("Calcula la cuota máxima recomendada si no se quiere destinar más del $25\\%$ del sueldo a la deuda.", f"Sueldo líquido ${p(s)}$.",
             f"$0{{,}}25\\cdot{p(s)}=\\ro{{{p(0.25 * s)}}}$.", "B", "Modelar")


def s11_mejor(r):
    o = [(12, 92000), (18, 64000), (24, 50000)]
    tot = [n * c for n, c in o]
    k = tot.index(min(tot))
    txt = [f"{n} cuotas de ${p(c)}$" for n, c in o]
    otros = [t for j, t in enumerate(txt) if j != k]
    return S("¿Qué oferta para un crédito de $\\$\\,900{.}000$ tiene el menor costo total?", txt[k],
             [(otros[0], "elige por la cuota y no por el total"), (otros[1], "elige el plazo más corto o más largo sin calcular"), ("Todas cuestan lo mismo", "no multiplica")], "Se compara cuota por número de cuotas.", "M", "Argumentar") if r else None


def s11_porc(r):
    P = r.choice([200000, 400000]); n = 10; c = int(P * r.choice([0.11, 0.12]) )
    return S(f"Un producto cuesta ${p(P)}$ al contado o ${n}$ cuotas de ${p(c)}$. ¿Qué porcentaje más se paga en cuotas?", f"${pc(round(100 * (c * n - P) / P))}$",
             [(f"${pc(round(100 * c / P))}$", "compara una cuota con el precio"), (f"${pc(round(100 * (c * n - P) / (c * n), 1))}$", "divide por el total en cuotas"), (f"${pc(n)}$", "usa el número de cuotas")], "Diferencia dividida por el precio contado.", "M")


# ================================================================== 13 índices económicos
def e13_uf(r):
    uf = r.choice([38500, 39000, 39200]); k = r.choice([12, 15, 18, 20])
    return E("Convierte el monto en UF a pesos.", f"Un arriendo de ${k}$ UF, con $1$ UF $={p(uf)}$.", f"${k}\\cdot{p(uf)}=\\ro{{{p(k * uf)}}}$.", "B")


def e13_real(r):
    n, inf = r.choice([5, 6, 7, 8]), r.choice([2, 3, 4])
    real = ((1 + n / 100) / (1 + inf / 100) - 1) * 100
    return E("Calcula la rentabilidad real (descontando la inflación) con la fórmula exacta.", f"Un depósito rinde ${pc(n)}$ anual y la inflación fue ${pc(inf)}$.",
             f"$\\dfrac{{1+{num(n / 100)}}}{{1+{num(inf / 100)}}}-1\\approx\\ro{{{pc(round(real, 2))}}}$.", "A")


def e13_ipc(r):
    P = r.choice([1000, 1500, 2000, 3500]); ipc = r.choice([0.4, 0.5, 0.8, 1.2])
    return E("Calcula el nuevo precio si sube de acuerdo con el IPC del mes.", f"Un producto cuesta ${p(P)}$ y el IPC del mes fue ${pc(ipc)}$.",
             f"${p(P)}\\cdot{num(1 + ipc / 100)}=\\ro{{{p(P * (1 + ipc / 100))}}}$.", "B")


def e13_reajuste(r):
    s = r.choice([500000, 650000, 800000]); ipc = r.choice([3.5, 4, 4.5])
    return E("Calcula el sueldo reajustado según la inflación anual y la diferencia mensual.", f"Sueldo ${p(s)}$ e inflación anual ${pc(ipc)}$.",
             f"Nuevo sueldo ${p(s * (1 + ipc / 100))}$; aumento \\ro{{${p(s * ipc / 100)}$}} al mes.", "M")


def e13_variacion(r):
    a = r.choice([38000, 38500]); b = a + r.choice([200, 300, 400, 500])
    return E("Calcula la variación porcentual de la UF entre las dos fechas (redondea a la centésima).", f"La UF pasó de ${p(a)}$ a ${p(b)}$.",
             f"$\\dfrac{{{p(b)}-{p(a)}}}{{{p(a)}}}\\cdot100\\approx\\ro{{{pc(round(100 * (b - a) / a, 2))}}}$.", "M")


def s13_uf(r):
    uf = r.choice([38500, 39000]); k = r.choice([10, 14, 16])
    return S(f"Si $1$ UF $={p(uf)}$, ¿cuánto es un dividendo de ${k}$ UF?", f"${p(k * uf)}$",
             [(f"${p(uf / k)}$", "divide"), (f"${p(uf + k)}$", "suma"), (f"${p(k * uf / 10)}$", "corre la coma")], f"${k}\\cdot{p(uf)}$.", "B")


def s13_real(r):
    n, inf = r.choice([(6, 4), (8, 3), (7, 5)]), None
    n, inf = n
    real = ((1 + n / 100) / (1 + inf / 100) - 1) * 100
    return S(f"Un ahorro rinde ${pc(n)}$ anual y la inflación es ${pc(inf)}$. La rentabilidad real aproximada es:", f"${pc(round(real, 2))}$",
             [(f"${pc(n + inf)}$", "suma la inflación"), (f"${pc(n)}$", "ignora la inflación"), (f"${pc(round(n * inf / 10, 1))}$", "multiplica")], f"$\\dfrac{{{num(1 + n / 100)}}}{{{num(1 + inf / 100)}}}-1$.", "A")


def s13_pierde(r):
    n, inf = r.choice([(2, 4), (3, 5), (1, 3)])
    return S(f"Un depósito rinde ${pc(n)}$ anual, pero la inflación del año fue ${pc(inf)}$. ¿Qué pasó con el poder de compra del dinero?", "Disminuyó",
             [("Aumentó", "mira solo la tasa nominal"), ("Se mantuvo", "cree que se compensan"), ("Aumentó un $" + pc(n + inf) + "$", "suma tasa e inflación")], "La inflación fue mayor que el rendimiento.", "M", "Argumentar")


def s13_ipc(r):
    P = r.choice([2000, 5000]); ipc = r.choice([0.5, 1])
    return S(f"Un servicio de ${p(P)}$ se reajusta según un IPC mensual de ${pc(ipc)}$. ¿Cuál es el nuevo valor?", f"${p(P * (1 + ipc / 100))}$",
             [(f"${p(P + ipc)}$", "suma el porcentaje como pesos"), (f"${p(P * (1 + ipc))}$", "no divide por 100"), (f"${p(P * ipc / 100)}$", "da solo el aumento")], f"${p(P)}\\cdot{num(1 + ipc / 100)}$.", "B")


def s13_var(r):
    a = 38000; b = a + r.choice([380, 760])
    return S(f"La UF pasó de ${p(a)}$ a ${p(b)}$. ¿Cuál fue su variación porcentual?", f"${pc(round(100 * (b - a) / a, 1))}$",
             [(f"${pc(b - a)}$", "da la diferencia en pesos como porcentaje"), (f"${pc(round(100 * b / a, 1))}$", "divide sin restar"), (f"${pc(round(100 * (b - a) / b, 2))}$", "divide por el valor final")], "Diferencia dividida por el valor inicial.", "M")


def s13_dividendo(r):
    k = r.choice([10, 12, 15]); a, b = 38000, 39000
    return S(f"Un dividendo es de ${k}$ UF. Si la UF sube de ${p(a)}$ a ${p(b)}$, ¿cuánto aumenta el dividendo en pesos?", f"${p(k * (b - a))}$",
             [(f"${p(b - a)}$", "olvida multiplicar por las UF"), (f"${p(k * b)}$", "da el dividendo nuevo"), (f"${pc(round(100 * (b - a) / a, 1))}$", "da la variación porcentual")], f"${k}\\cdot{p(b - a)}$.", "M")


# ================================================================== 14 problemas
def s14_mixto(r):
    C = cap(r); t = tasa(r)
    return S(f"Se invierten ${p(C)}$ al ${pc(t)}$ anual compuesto. ¿Cuánto hay después de $2$ años?", f"${p(C * (1 + t / 100) ** 2)}$",
             [(f"${p(C * (1 + 2 * t / 100))}$", "usa interés simple"), (f"${p(C * 2 * t / 100)}$", "da solo el interés simple"), (f"${p(C * (1 + t / 100))}$", "cuenta un año")], "Se aplica el factor dos veces.", "M") if C else None


def s14_meta(r):
    C = r.choice([500000, 1000000]); t = r.choice([5, 10])
    M = C * (1 + t / 100) ** 3
    return S(f"{r.choice(NOMBRES)} quiere tener ${p(M)}$ en $3$ años con un depósito al ${pc(t)}$ anual compuesto. ¿Cuánto debe depositar hoy?", f"${p(C)}$",
             [(f"${p(M * (1 - 3 * t / 100))}$", "resta un interés simple"), (f"${p(M / 3)}$", "divide por los años"), (f"${p(M / (1 + 3 * t / 100))}$", "usa interés simple")], f"$VP=\\dfrac{{{p(M)}}}{{{num(1 + t / 100)}^3}}$.", "A", "Modelar")


def s14_descuento(r):
    P = r.choice([50000, 80000, 120000]); d = r.choice([10, 15, 20]); iva = 19
    f = (1 - d / 100) * 1.19
    return S(f"Un producto de ${p(P)}$ neto tiene un descuento del ${pc(d)}$ y luego se le agrega el IVA ($19\\%$). ¿Cuál es el precio final?", f"${p(P * f)}$",
             [(f"${p(P * (1 + (iva - d) / 100))}$", "suma y resta los porcentajes"), (f"${p(P * (1 - d / 100))}$", "olvida el IVA"), (f"${p(P * 1.19)}$", "olvida el descuento")], f"${p(P)}\\cdot{num(1 - d / 100)}\\cdot1{{,}}19$.", "M")


def s14_decision(r):
    P = r.choice([200000, 300000])
    return S(f"Un producto cuesta ${p(P)}$ al contado o $6$ cuotas de ${p(P / 6)}$ «sin interés». Si el dinero ahorrado gana intereses, ¿qué conviene?", "Pagar en cuotas sin interés",
             [("Pagar al contado", "no considera los intereses del dinero que queda"), ("Da exactamente lo mismo", "no considera el valor del dinero en el tiempo"), ("Pedir un crédito", "agrega un costo innecesario")],
             "Se paga lo mismo, pero el dinero que queda puede ganar intereses mientras tanto.", "A", "Argumentar")


PLANTILLAS = {
    1: {"sm": [s1_factor, s1_sucesivos, s1_alza_baja, s1_original]},
    2: {"sm": [s2_interes, s2_tiempo, s2_tasa, s2_meses]},
    3: {"sm": [s3_monto]},
    4: {"ej": [e4_tabla, e4_diferencia, e4_decide, e4_intereses, e4_grafico], "sm": [s4_mas, s4_un_ano, s4_grafico, s4_tercer]},
    5: {"sm": [s5_mensual, s5_periodos, s5_tasa_periodo, s5_conviene]},
    6: {"ej": [e6_mensual, e6_anual_mensual, e6_compara, e6_trimestral, e6_semestral, e6_porque, e6_bimestral], "sm": [s6_tae, s6_trim, s6_formula, s6_mayor, s6_anual_men]},
    7: {"ej": [e7_duplica, e7_triplica, e7_meta, e7_tasa, e7_regla72, e7_meses, e7_ecuacion], "sm": [s7_regla, s7_ecuacion, s7_duplica, s7_tasa, s7_triplica]},
    8: {"sm": [s8_vp, s8_formula, s8_compara]},
    9: {"ej": [e9_monto, e9_deposito, e9_tabla, e9_intereses], "sm": [s9_monto, s9_depositado, s9_formula, s9_intereses, s9_deposito]},
    10: {"ej": [e10_cuota, e10_total, e10_amortiza, e10_compara_plazo, e10_cuanto, e10_cae], "sm": [s10_total, s10_intereses, s10_cuota, s10_plazo, s10_amort]},
    11: {"ej": [e11_compara, e11_gastos, e11_tienda, e11_cuota_max], "sm": [s11_mejor, s11_porc]},
    13: {"ej": [e13_uf, e13_real, e13_ipc, e13_reajuste, e13_variacion], "sm": [s13_uf, s13_real, s13_pierde, s13_ipc, s13_var, s13_dividendo]},
    14: {"sm": [s14_mixto, s14_meta, s14_descuento, s14_decision]},
}
