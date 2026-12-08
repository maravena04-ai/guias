"""amp120_num.py · Plantillas para ampliar a 120 alternativas los bancos de Números (encargo del 30-11-2026).

Lo usa ampliacion_120.py. Cada plantilla recibe (r, F) y devuelve una pregunta con la respuesta calculada aquí
(fracciones exactas), tres distractores con el error que representa cada uno, dificultad y habilidad. Hay
problemas de aplicación, rectas numéricas, termómetros y avisos de ofertas cuando el tema lo pide."""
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
from graficos_complemento_datos import SM, m, tres  # noqa: E402

N, FR = E.N, E.FR
RP, MO, AR, RE = "Resolver problemas", "Modelar", "Argumentar", "Representar"


def fm(q):
    return m(FR(Q(q)))


def nm(v, k=2):
    return m(N(v, k))


def plata(v):
    return m(f"\\${{}}\\,{N(v)}")


def opc(c, *cands):
    return tres(c, [x for x in cands if x[0] is not None])


def recta(lo, hi, puntos, paso=1, ancho=6.0, solo_enteros=False):
    """Recta numérica de lo a hi con marcas cada paso y puntos [(valor, rótulo)] arriba. Con solo_enteros, solo las
    marcas enteras llevan número (hay que contar las partes; corrección del 03-12-2026)."""
    k = ancho / (hi - lo)
    s = [f"\\draw[{{Latex[length=1.8mm]}}-{{Latex[length=1.8mm]}}] (-0.3,0) -- ({_f(ancho + 0.3)},0);"]
    v = Q(lo)
    while v <= hi:
        x = float(v - lo) * k
        rot = "" if solo_enteros and v.denominator != 1 else f" node[below, inner sep=2pt] {{${N(v)}$}}"
        s.append(f"\\draw ({_f(x)},0.1) -- ({_f(x)},-0.1){rot};")
        v += Q(paso)
    for val, rot in puntos:
        x = float(Q(val) - lo) * k
        s.append(f"\\fill[azul] ({_f(x)},0) circle (2.2pt) node[above, inner sep=3pt] {{${rot}$}};")
    return E.tikz(s)


def aviso(titulo, lineas):
    """Aviso de oferta (afiche) con borde y líneas de texto."""
    cuerpo = "\\\\ ".join(lineas)
    return ("\\begin{tikzpicture}\\node[draw=naranjo, line width=1.2pt, rounded corners=3pt, fill=naranjo!8, inner sep=6pt, align=center, "
            "font=\\small\\sffamily] {\\textbf{\\large " + titulo + "}\\\\[2pt] " + cuerpo + "};\\end{tikzpicture}")


def termometro(t, lo=-15, hi=15):
    """Termómetro vertical de lo a hi grados (1 cm cada 10 grados), con marcas cada 5 grados."""
    y = lambda v: v / 10  # noqa: E731
    s = [f"\\draw[rounded corners=2pt] (-0.12,{_f(y(lo) - 0.15)}) rectangle (0.12,{_f(y(hi) + 0.15)});",
         f"\\fill[rojo] (-0.06,{_f(y(lo) - 0.1)}) rectangle (0.06,{_f(y(t))});", f"\\fill[rojo] (0,{_f(y(lo) - 0.3)}) circle (0.18);"]
    for v in range(lo, hi + 1, 5):
        s.append(f"\\draw (0.12,{_f(y(v))}) -- (0.25,{_f(y(v))}) node[right, inner sep=1pt, font=\\scriptsize] {{${v}^\\circ$}};")
    return E.tikz(s)


# ================================================================== 7B-NUM-ENT · Enteros: adición y sustracción
def en_temp(r, F):
    t1, d = r.randint(-8, 6), r.choice([-7, -5, -4, -3, 3, 4, 5, 6, 8])
    t2 = t1 + d
    if not -15 <= t2 <= 15:
        return None
    ciudad = r.choice(["Punta Arenas", "Coyhaique", "Puerto Natales", "Balmaceda", "Lonquimay"])
    sube = "subió" if d > 0 else "bajó"
    fig = F(termometro(t1))
    return SM("09", f"El termómetro muestra la temperatura de las 7:00 en {ciudad}. Hasta el mediodía la temperatura {sube} ${abs(d)}^\\circ$C. "
                    f"¿Qué temperatura había al mediodía?\\\\{fig}", m(f"{t2}^\\circ\\text{{C}}"),
              opc(m(f"{t2}^\\circ\\text{{C}}"), (m(f"{t1 - d}^\\circ\\text{{C}}"), "aplica la variación en sentido contrario"),
                  (m(f"{-t2}^\\circ\\text{{C}}"), "se equivoca en el signo del resultado"), (m(f"{abs(t1) + abs(d)}^\\circ\\text{{C}}"), "suma los valores absolutos"),
                  (m(f"{d}^\\circ\\text{{C}}"), "da solo la variación")), "B", MO)


def en_recta(r, F):
    a = r.randint(-6, 5)
    b = r.choice([x for x in range(-6, 7) if x != a])
    fig = F(recta(-7, 7, [(a, "A"), (b, "B")]))
    d = abs(a - b)
    return SM("04", f"¿Cuál es la distancia entre los puntos $A$ y $B$ de la recta numérica?\\\\{fig}", m(d),
              opc(m(d), (m(abs(a + b)), "suma las coordenadas"), (m(a - b if a - b != d else b - a), "resta sin tomar valor absoluto"),
                  (m(d + 1), "cuenta las marcas en vez de los espacios"), (m(abs(a) + abs(b) if abs(a) + abs(b) != d else d - 1), "suma los valores absolutos")),
              "B", RE)


def en_suma(r, F):
    xs = [r.choice([-1, 1]) * r.randint(2, 19) for _ in range(r.choice([3, 4]))]
    if all(x > 0 for x in xs) or all(x < 0 for x in xs):  # enteros: siempre hay positivos y negativos
        return None
    s = sum(xs)
    tx = "".join((f"{x}" if i == 0 else (f"+{x}" if x > 0 else f"+({x})")) for i, x in enumerate(xs))
    return SM("10", f"¿Cuál es el resultado de ${tx}$?", m(s),
              opc(m(s), (m(sum(abs(x) for x in xs)), "suma los valores absolutos"), (m(-s), "se equivoca en el signo final"),
                  (m(s + 2 * xs[-1]), "cambia el signo del último sumando"), (m(s - 2 * xs[0]), "cambia el signo del primer sumando")), "B", RP)


def en_resta(r, F):
    a, b = r.randint(-15, 15), r.randint(-15, 15)
    if b == 0:
        return None
    tx = f"{a}-({b})" if b < 0 else f"{a}-{b}"
    c = a - b
    return SM("08", f"¿Cuál es el resultado de ${tx}$?", m(c),
              opc(m(c), (m(a + b), "suma en vez de restar el opuesto"), (m(-c), "invierte el orden de la resta"), (m(abs(a) - abs(b)), "resta los valores absolutos"),
                  (m(c + 1), "se equivoca al contar")), "B", RP)


def en_cuenta(r, F):
    saldo = r.randint(5, 40) * 1000
    mov = [r.choice([-1, 1]) * r.randint(2, 30) * 1000 for _ in range(3)]
    fin = saldo + sum(mov)
    filas = [["Saldo inicial", f"${N(saldo)}$"]] + [["Depósito" if x > 0 else "Giro", f"${'+' if x > 0 else ''}{N(x)}$"] for x in mov]
    fig = F(E.tabla(["Movimiento", "Monto (\\$)"], filas))
    return SM("13", f"La tabla muestra los movimientos de una cuenta de ahorro durante una semana. ¿Cuál es el saldo final?\\\\{fig}", plata(fin),
              opc(plata(fin), (plata(saldo + sum(abs(x) for x in mov)), "suma también los giros"), (plata(saldo - sum(mov)), "invierte el signo de los movimientos"),
                  (plata(sum(mov)), "olvida el saldo inicial"), (plata(fin + 2000), "se equivoca en una suma")), "M", MO)


def en_incognita(r, F):
    a, x = r.randint(-12, 12), r.randint(-12, 12)
    b = a + x
    return SM("12", f"¿Qué número entero hace verdadera la igualdad ${a} + \\square = {b}$?", m(x),
              opc(m(x), (m(a + b), "suma los dos números"), (m(-x), "se equivoca en el signo"), (m(b), "da el resultado"), (m(a - b), "resta en el orden contrario")), "M", RP)


def en_altura(r, F):
    sub = r.randint(20, 80) * 10
    prof = r.randint(5, 40) * 10
    return SM("13", f"Un dron vuela a ${sub}$ m sobre el nivel del mar y un submarino está a ${prof}$ m bajo el nivel del mar, justo debajo. "
                    f"¿Cuántos metros los separan?", m(f"{sub + prof}\\text{{ m}}"),
              opc(m(f"{sub + prof}\\text{{ m}}"), (m(f"{sub - prof}\\text{{ m}}"), "resta las distancias sin considerar los signos"),
                  (m(f"{-(sub + prof)}\\text{{ m}}"), "da una distancia negativa"), (m(f"{sub}\\text{{ m}}"), "considera solo la altura del dron"),
                  (m(f"{prof - sub}\\text{{ m}}"), "resta en el orden contrario")), "M", MO)


# ================================================================== 7B-NUM-DIV · Divisibilidad
def dv_mcm(r, F):
    a, b = r.choice([(4, 6), (6, 8), (6, 9), (8, 12), (10, 15), (12, 18), (9, 12), (15, 20), (6, 10)])
    l = a * b // math.gcd(a, b)
    ctx = r.choice([f"Dos buses salen juntos del terminal a las 7:00. Uno sale cada ${a}$ minutos y el otro cada ${b}$ minutos. ¿Cuántos minutos después vuelven a salir juntos por primera vez?",
                    f"Dos luces se encienden juntas. Una parpadea cada ${a}$ segundos y la otra cada ${b}$ segundos. ¿Después de cuántos segundos vuelven a encenderse juntas?"])
    return SM("11", ctx, m(l), opc(m(l), (m(math.gcd(a, b)), "calcula el MCD en vez del m.c.m."), (m(a * b), "multiplica los números"), (m(a + b), "suma los números"),
                                   (m(2 * l), "da un múltiplo común que no es el menor")), "M", MO)


def dv_mcd(r, F):
    a, b = r.choice([(24, 36), (18, 30), (20, 32), (28, 42), (36, 48), (45, 60), (16, 40), (30, 45)])
    g = math.gcd(a, b)
    obj = r.choice(["bolsas", "cajas", "grupos"])
    return SM("11", f"Se tienen ${a}$ lápices rojos y ${b}$ azules. Se quieren repartir en {obj} iguales, sin que sobre ninguno y con la mayor cantidad posible "
                    f"de {obj}. ¿Cuántos {obj} se forman?", m(g),
              opc(m(g), (m(a * b // g), "calcula el m.c.m. en vez del MCD"), (m(a + b), "suma las cantidades"), (m(g // 2 if g % 2 == 0 else g + 1), "toma un divisor común que no es el mayor"),
                  (m(b - a), "resta las cantidades")), "M", MO)


def dv_criterio(r, F):
    k = r.choice([3, 4, 6, 9])
    for _ in range(200):
        base = r.randint(10, 99)
        ds = [d for d in range(10) if int(f"{base}{d}5") % k == 0] if k in (3, 9) else []
        cand = [d for d in range(10) if int(f"{base}{d}") % k == 0]
        if len(cand) == 1 or (k in (3, 9) and len(cand) >= 1):
            break
    cand = [d for d in range(10) if int(f"{base}{d}") % k == 0]
    if not cand:
        return None
    c = cand[0]
    otros = [d for d in range(10) if d not in cand]
    return SM("03", f"¿Qué dígito puede ir en el recuadro para que ${base}\\square$ sea divisible por ${k}$?", m(c),
              opc(m(c), *[(m(d), "no aplica bien el criterio de divisibilidad") for d in otros[:4]]), "M", AR)


def dv_primo(r, F):
    primos = [p for p in range(2, 100) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    p = r.choice([x for x in primos if x > 20])
    comp = r.sample([n for n in range(21, 100) if n not in primos and n % 2 and n % 5], 3)
    return SM("05", "¿Cuál de los siguientes números es primo?", m(p), [(m(c), "no busca todos los divisores del número") for c in comp], "M", AR)


def dv_factor(r, F):
    ps = sorted(r.choices([2, 3, 5, 7], k=r.choice([3, 4])))
    n = math.prod(ps)
    fac = {}
    for p in ps:
        fac[p] = fac.get(p, 0) + 1
    tx = lambda f: "\\cdot ".join(f"{p}^{{{e}}}" if e > 1 else str(p) for p, e in sorted(f.items()))  # noqa: E731
    c = m(tx(fac))
    alt1 = dict(fac)
    k0 = next(iter(alt1))
    alt1[k0] += 1
    return SM("05", f"¿Cuál es la descomposición en factores primos de ${n}$?", c,
              opc(c, (m(tx(alt1)), "agrega un factor de más"), (m(f"{ps[0]}\\cdot {n // ps[0]}"), "deja un factor compuesto"),
                  (m(f"2\\cdot {n // 2}") if n % 2 == 0 and n // 2 != ps[-1] else m(f"{n // ps[-1]}\\cdot {ps[-1]}"), "no sigue descomponiendo"),
                  (m(tx({p: 1 for p in fac})), "olvida repetir los factores")), "M", RP)


def dv_baldosas(r, F):
    a, b = r.choice([(120, 90), (240, 180), (150, 100), (84, 60), (72, 48), (96, 72)])
    g = math.gcd(a, b)
    return SM("12", f"Un piso rectangular mide ${a}$ cm por ${b}$ cm. Se quiere cubrir con baldosas cuadradas iguales, lo más grandes posible y sin cortarlas. "
                    f"¿Cuántos centímetros mide el lado de cada baldosa?", m(g),
              opc(m(g), (m(a * b // g), "calcula el m.c.m."), (m(g // 2), "elige un divisor común que no es el mayor"), (m(a - b), "resta las medidas"),
                  (m((a * b) // (g * g)), "da la cantidad de baldosas")), "A", MO)


# ================================================================== 7B-NUM-FRAC · Fracciones y decimales
def fr_recta(r, F):
    d = r.choice([3, 4, 5, 6, 8])
    n = r.randint(1, 2 * d - 1)
    if math.gcd(n, d) != 1:
        return None
    fig = F(recta(0, 2, [(Q(n, d), "P")], paso=Q(1, d), ancho=6.4, solo_enteros=True))
    return SM("06", f"¿Qué fracción representa el punto $P$ en la recta numérica?\\\\{fig}", fm(Q(n, d)),
              opc(fm(Q(n, d)), (fm(Q(n, d + 1)), "cuenta las marcas en vez de los espacios"), (fm(Q(d, n)) if n != d else None, "invierte la fracción"),
                  (fm(Q(n, 2 * d)), "toma como unidad el tramo de $0$ a $2$"), (fm(Q(n + 1, d)), "cuenta una parte de más")), "B", RE)


def fr_suma(r, F):
    a, b = Q(r.randint(1, 7), r.choice([2, 3, 4, 5, 6])), Q(r.randint(1, 7), r.choice([3, 4, 6, 8, 10]))
    op = r.choice(["+", "-"])
    if op == "-" and a < b:
        a, b = b, a
    c = a + b if op == "+" else a - b
    mal = Q(a.numerator + (b.numerator if op == "+" else -b.numerator), a.denominator + b.denominator)
    return SM("07", f"¿Cuál es el resultado de ${FR(a)} {op} {FR(b)}$?", fm(c),
              opc(fm(c), (fm(mal) if mal > 0 else None, "opera numeradores y denominadores por separado"), (fm(a - b if op == "+" else a + b), "aplica la operación contraria"),
                  (fm(c + Q(1, a.denominator * b.denominator)), "se equivoca al amplificar"), (fm(a * b), "multiplica las fracciones")), "B", RP)


def fr_division(r, F):
    a, b = Q(r.randint(1, 9), r.randint(2, 9)), Q(r.randint(1, 9), r.randint(2, 9))
    if a == b:
        return None
    c = a / b
    return SM("09", f"¿Cuál es el resultado de ${FR(a)} : {FR(b)}$?", fm(c),
              opc(fm(c), (fm(a * b), "multiplica sin invertir el divisor"), (fm(b / a), "invierte el dividendo en vez del divisor"),
                  (fm(Q(a.numerator, b.numerator) / Q(a.denominator, b.denominator)) if b.numerator and a.denominator else None, "divide numeradores y denominadores"),
                  (fm(c + 1), "se equivoca al simplificar")), "M", RP)


def fr_receta(r, F):
    porc = r.choice([4, 6, 8])
    nuevo = r.choice([x for x in (2, 3, 12, 10, 16) if x != porc])
    harina = Q(r.choice([1, 2, 3]), r.choice([2, 3, 4]))
    c = harina * nuevo / porc
    return SM("13", f"Una receta para ${porc}$ personas usa ${FR(harina)}$ kg de harina. ¿Cuántos kilogramos se necesitan para ${nuevo}$ personas?", m(f"{FR(c)}\\text{{ kg}}"),
              opc(m(f"{FR(c)}\\text{{ kg}}"), (m(f"{FR(harina * porc / nuevo)}\\text{{ kg}}"), "invierte la proporción"), (m(f"{FR(harina + nuevo - porc)}\\text{{ kg}}"), "suma la diferencia de personas"),
                  (m(f"{FR(harina * nuevo)}\\text{{ kg}}"), "multiplica sin dividir por la cantidad original"), (m(f"{FR(harina)}\\text{{ kg}}"), "deja la misma cantidad")), "M", MO)


def fr_decimal(r, F):
    a, b = Q(r.randint(11, 99), 10), Q(r.randint(101, 999), 100)
    op = r.choice(["+", "-", "\\cdot"])
    c = a + b if op == "+" else (a - b if op == "-" else a * b)
    return SM("11", f"¿Cuál es el resultado de ${N(a)} {op} {N(b)}$?", nm(c, 3),
              opc(nm(c, 3), (nm(c * 10, 3), "corre mal la coma"), (nm(c / 10, 3), "corre mal la coma"), (nm(a - b if op != "-" else a + b, 3), "aplica otra operación"),
                  (nm(c + Q(1, 10), 3), "se equivoca al sumar una cifra")), "B", RP)


def fr_comparar(r, F):
    fs = set()
    while len(fs) < 4:
        fs.add(Q(r.randint(1, 11), r.randint(2, 12)))
    fs = list(fs)
    mx = max(fs)
    return SM("04", "¿Cuál de las siguientes fracciones es la mayor?", fm(mx),
              [(fm(x), "compara solo numeradores o solo denominadores") for x in fs if x != mx], "M", AR)


# ================================================================== 7B-NUM-PORC · Porcentajes
def po_oferta(r, F):
    precio = r.randint(8, 60) * 1000
    p = r.choice([10, 15, 20, 25, 30, 40, 50])
    prod = r.choice(["Zapatillas", "Mochila", "Audífonos", "Chaqueta", "Polerón"])
    fig = F(aviso("¡OFERTA!", [f"{prod}", f"Antes: \\${N(precio)}", f"Ahora {p}\\,\\% de descuento"]))
    c = precio * (100 - p) // 100
    return SM("12", f"Observa el aviso. ¿Cuánto se paga ahora por el producto?\\\\{fig}", plata(c),
              opc(plata(c), (plata(precio * p // 100), "calcula el descuento y no el precio final"), (plata(precio - p * 100), "resta el porcentaje como si fueran pesos"),
                  (plata(precio * (100 + p) // 100), "aumenta en vez de descontar"), (plata(precio - p), "resta el número del porcentaje")), "M", MO)


def po_de(r, F):
    p = r.choice([5, 10, 12, 15, 20, 25, 30, 35, 40, 60, 75])
    t = r.choice([40, 60, 80, 120, 200, 240, 300, 500])
    c = Q(p * t, 100)
    return SM("05", f"¿Cuánto es el ${p}\\%$ de ${t}$?", nm(c),
              opc(nm(c), (nm(Q(t * 100, p)), "divide el total por el porcentaje"), (nm(t - c), "calcula el resto"), (nm(Q(p * 100, t)), "calcula qué porcentaje es el número"),
                  (nm(c * 10), "corre mal la coma")), "B", RP)


def po_que(r, F):
    t = r.choice([20, 25, 40, 50, 80, 200])
    for _ in range(50):
        a = r.randint(1, t - 1)
        if (Q(a * 100, t)).denominator == 1:
            break
    p = Q(a * 100, t)
    ctx = r.choice([f"En un curso de ${t}$ estudiantes, ${a}$ usan lentes", f"De ${t}$ semillas plantadas, germinaron ${a}$", f"Un equipo ganó ${a}$ de sus ${t}$ partidos"])
    return SM("07", f"{ctx}. ¿Qué porcentaje representa?", m(f"{N(p)}\\%"),
              opc(m(f"{N(p)}\\%"), (m(f"{a}\\%"), "usa la cantidad como porcentaje"), (m(f"{N(100 - p)}\\%"), "calcula el porcentaje complementario"),
                  (m(f"{N(Q(t * 100, a), 1)}\\%") if a else None, "divide el total por la parte"), (m(f"{N(p / 10)}\\%"), "corre mal la coma")), "M", MO)


def po_total(r, F):
    p = r.choice([10, 20, 25, 40, 50, 75])
    total = r.choice([40, 60, 80, 120, 200, 360])
    parte = total * p // 100
    return SM("08", f"El ${p}\\%$ de los asistentes a un concierto, es decir, ${parte}$ personas, llegaron en metro. ¿Cuántas personas asistieron en total?", m(total),
              opc(m(total), (m(parte * p // 100 if parte * p % 100 == 0 else parte + p), "calcula el porcentaje de la parte"), (m(parte + p), "suma el porcentaje a la parte"),
                  (m(Q(parte * 100, 100 - p)) if Q(parte * 100, 100 - p).denominator == 1 else m(total + 10), "divide por el porcentaje complementario"),
                  (m(total - parte), "da la cantidad que no llegó en metro")), "A", MO)


def po_circular(r, F):
    cats = ["Fútbol", "Básquetbol", "Vóleibol", "Atletismo"]
    for _ in range(100):
        pcs = [r.choice([10, 15, 20, 25, 30, 35, 40]) for _ in range(3)]
        if sum(pcs) < 90:
            pcs.append(100 - sum(pcs))
            break
    else:
        return None
    total = r.choice([200, 400, 500, 600])
    i = r.randrange(4)
    c = total * pcs[i] // 100
    fig = F(E.circular(cats, pcs, radio=1.3))
    return SM("11", f"El gráfico muestra el deporte preferido de ${total}$ estudiantes. ¿Cuántos prefieren {cats[i].lower()}?\\\\{fig}", m(c),
              opc(m(c), (m(pcs[i]), "da el porcentaje como cantidad"), (m(total - c), "calcula los que no lo prefieren"), (m(total * pcs[(i + 1) % 4] // 100), "lee el sector equivocado"),
                  (m(c * 2), "duplica el porcentaje")), "M", RE)


# ================================================================== 7B-NUM-POT · Potencias de base 10 (banco ya grande)
def pt_cientifica(r, F):
    a, e = Q(r.randint(11, 99), 10), r.randint(3, 9)
    n = a * 10 ** e
    return SM("10", f"¿Cuál es la notación científica de ${N(n, 0)}$?", m(f"{N(a)}\\cdot 10^{{{e}}}"),
              opc(m(f"{N(a)}\\cdot 10^{{{e}}}"), (m(f"{N(a)}\\cdot 10^{{{e + 1}}}"), "cuenta mal las cifras"), (m(f"{N(a * 10)}\\cdot 10^{{{e - 1}}}"), "deja la parte entera mayor que $9$"),
                  (m(f"{N(a)}\\cdot 10^{{{-e}}}"), "usa exponente negativo")), "M", RE)


# ================================================================== 8B-NUM-ENT · Enteros: multiplicación y división
def me_producto(r, F):
    xs = [r.choice([-1, 1]) * r.randint(1, 6) for _ in range(r.choice([3, 4]))]
    p = math.prod(xs)
    tx = "\\cdot ".join(f"({x})" if x < 0 else str(x) for x in xs)
    return SM("04", f"¿Cuál es el resultado de ${tx}$?", m(p),
              opc(m(p), (m(-p), "se equivoca en la regla de los signos"), (m(sum(xs)), "suma en vez de multiplicar"), (m(abs(p) + 1), "se equivoca al multiplicar"),
                  (m(p // abs(xs[0]) if xs[0] else p), "omite un factor")), "B", RP)


def me_combinada(r, F):
    a, b, c, d = r.randint(-9, 9), r.randint(2, 6), r.randint(-6, -1), r.randint(-10, 10)
    res = a + b * c - d
    tx = f"{a}+{b}\\cdot({c})-({d})" if d < 0 else f"{a}+{b}\\cdot({c})-{d}"
    return SM("09", f"¿Cuál es el resultado de ${tx}$?", m(res),
              opc(m(res), (m((a + b) * c - d), "suma antes de multiplicar"), (m(a + b * c + d), "se equivoca con el signo de la resta"), (m(a - b * c - d), "se equivoca en el signo del producto"),
                  (m(res + 2), "se equivoca al sumar")), "M", RP)


def me_promedio(r, F):
    for _ in range(100):
        ts = [r.randint(-9, 6) for _ in range(5)]
        if sum(ts) % 5 == 0:
            break
    else:
        return None
    pr = sum(ts) // 5
    dias = ["Lun", "Mar", "Mié", "Jue", "Vie"]
    fig = F(E.tabla(["Día"] + dias, [["$T$ (°C)"] + [f"${t}$" for t in ts]]))
    return SM("11", f"La tabla muestra la temperatura mínima de cada día en una ciudad del sur. ¿Cuál fue la temperatura mínima promedio?\\\\{fig}", m(f"{pr}^\\circ\\text{{C}}"),
              opc(m(f"{pr}^\\circ\\text{{C}}"), (m(f"{N(Q(sum(abs(t) for t in ts), 5), 1)}^\\circ\\text{{C}}"), "promedia los valores absolutos"),
                  (m(f"{sum(ts)}^\\circ\\text{{C}}"), "suma y no divide"), (m(f"{-pr}^\\circ\\text{{C}}"), "se equivoca en el signo"),
                  (m(f"{pr + 1}^\\circ\\text{{C}}"), "se equivoca al sumar")), "M", MO)


def me_division(r, F):
    b = r.choice([-1, 1]) * r.randint(2, 9)
    q = r.choice([-1, 1]) * r.randint(2, 12)
    a = b * q
    return SM("05", f"¿Cuál es el resultado de $({a}):({b})$?", m(q),
              opc(m(q), (m(-q), "se equivoca en la regla de los signos"), (m(a * b), "multiplica"), (m(a - b), "resta"), (m(q + 1), "se equivoca al dividir")), "B", RP)


def me_buzo(r, F):
    v = r.randint(2, 6)
    t = r.randint(3, 9)
    c = -v * t
    return SM("13", f"Un buzo desciende ${v}$ metros por minuto desde la superficie. Si la superficie corresponde a $0$ m, ¿en qué posición está después de ${t}$ minutos?",
              m(f"{c}\\text{{ m}}"), opc(m(f"{c}\\text{{ m}}"), (m(f"{-c}\\text{{ m}}"), "no usa el signo negativo para la profundidad"), (m(f"{-(v + t)}\\text{{ m}}"), "suma en vez de multiplicar"),
                                       (m(f"{c + v}\\text{{ m}}"), "cuenta un minuto menos")), "M", MO)


# ================================================================== 8B-NUM-RAC · Racionales
def ra_operar(r, F):
    a = Q(r.choice([-1, 1]) * r.randint(1, 9), r.randint(2, 7))
    b = Q(r.choice([-1, 1]) * r.randint(1, 9), r.randint(2, 7))
    op = r.choice(["+", "-", "\\cdot", ":"])
    c = {"+": a + b, "-": a - b, "\\cdot": a * b, ":": a / b}[op]
    pb = f"\\left({FR(b)}\\right)" if b < 0 else FR(b)
    return SM({"+": "04", "-": "04", "\\cdot": "05", ":": "06"}[op], f"¿Cuál es el resultado de ${FR(a)} {op} {pb}$?", fm(c),
              opc(fm(c), (fm(-c), "se equivoca en el signo"), (fm({"+": a - b, "-": a + b, "\\cdot": a / b, ":": a * b}[op]), "aplica la operación inversa"),
                  (fm(c + Q(1, 2)), "se equivoca al operar"), (fm(abs(c)), "ignora los signos")), "M", RP)


def ra_orden(r, F):
    vals = set()
    while len(vals) < 4:
        vals.add(Q(r.choice([-1, 1]) * r.randint(1, 15), r.choice([1, 2, 4, 5, 10])))
    vals = list(vals)
    mn = min(vals)
    return SM("02", "¿Cuál de los siguientes números es el menor?", nm(mn) if (mn * 100).denominator == 1 else fm(mn),
              [(nm(x) if (x * 100).denominator == 1 else fm(x), "compara los valores absolutos") for x in vals if x != mn], "M", AR)


def ra_recta(r, F):
    d = r.choice([2, 4, 5])
    n = r.randint(-2 * d + 1, -1)
    fig = F(recta(-2, 1, [(Q(n, d), "P")], paso=Q(1, d), ancho=6.4, solo_enteros=True))
    return SM("02", f"¿Qué número representa el punto $P$?\\\\{fig}", nm(Q(n, d)),
              opc(nm(Q(n, d)), (nm(Q(-n, d)), "olvida el signo negativo"), (nm(Q(n + 1, d)), "cuenta una marca de menos"), (nm(Q(n, d + 1)), "cuenta las marcas en vez de los espacios"),
                  (nm(Q(n - 1, d)), "cuenta una marca de más")), "M", RE)


def ra_problema(r, F):
    total = r.randint(4, 12) * 6
    a, b = Q(1, r.choice([2, 3])), Q(1, r.choice([4, 6]))
    gast = total * (a + b)
    queda = total - gast
    return SM("08", f"Camila tenía $\\${N(total * 1000)}$. Gastó ${FR(a)}$ del dinero en un libro y ${FR(b)}$ en transporte. ¿Cuánto dinero le queda?", plata(queda * 1000),
              opc(plata(queda * 1000), (plata(gast * 1000), "calcula lo gastado"), (plata((total - total * a) * (1 - b) * 1000), "calcula la segunda fracción sobre lo que quedaba"),
                  (plata(total * (1 - a) * 1000), "olvida el gasto en transporte")), "A", MO)


# ================================================================== 8B-NUM-POT · Potencias de base y exponente natural
def p8_propiedad(r, F):
    a = r.choice([2, 3, 5, 7, 10])
    m1, n1 = r.randint(2, 9), r.randint(2, 9)
    op = r.choice(["mul", "div", "pot"])
    if op == "mul":
        tx, e, mal = f"{a}^{{{m1}}}\\cdot {a}^{{{n1}}}", m1 + n1, m1 * n1
    elif op == "div":
        m1 = max(m1, n1) + 1
        tx, e, mal = f"{a}^{{{m1}}}:{a}^{{{n1}}}", m1 - n1, Q(m1, n1)
    else:
        tx, e, mal = f"\\left({a}^{{{m1}}}\\right)^{{{n1}}}", m1 * n1, m1 + n1
    c = m(f"{a}^{{{e}}}")
    malt = m(f"{a}^{{{N(mal)}}}") if Q(mal).denominator == 1 else m(f"{a}^{{{m1 + n1 + 1}}}")
    return SM({"mul": "05", "div": "07", "pot": "09"}[op], f"¿Cuál es el resultado de ${tx}$ expresado como una potencia?", c,
              opc(c, (malt, "confunde la propiedad (multiplica o suma los exponentes al revés)"), (m(f"{a * a}^{{{e}}}") if op == "mul" else m(f"{a}^{{{e + 1}}}"), "multiplica también las bases"),
                  (m(f"{a}^{{{e - 1}}}"), "se equivoca al operar los exponentes")), "M", RP)


def p8_cubo(r, F):
    a = r.randint(2, 9)
    pide = r.choice(["volumen", "area"])
    c = a ** 3 if pide == "volumen" else 6 * a * a
    fig = F("\\begin{tikzpicture}[geo, scale=0.6]\\draw (0,0) rectangle (2,2); \\draw (0,2) -- (0.8,2.6) -- (2.8,2.6) -- (2,2); \\draw (2,0) -- (2.8,0.6) -- (2.8,2.6);"
            "\\draw[oculta] (0,0) -- (0.8,0.6) -- (2.8,0.6) (0.8,0.6) -- (0.8,2.6); \\node[below] at (1,0) {$a$};\\end{tikzpicture}")
    return SM("03" if pide == "volumen" else "02", f"Un cubo tiene arista $a={a}$ cm. ¿Cuál es su {'volumen' if pide == 'volumen' else 'área total'}?\\\\{fig}",
              m(f"{c}\\text{{ cm}}^{3 if pide == 'volumen' else 2}"),
              opc(m(f"{c}\\text{{ cm}}^{3 if pide == 'volumen' else 2}"), (m(f"{3 * a}\\text{{ cm}}^3") if pide == "volumen" else m(f"{a * a}\\text{{ cm}}^2"),
                                                                            "multiplica por $3$ en vez de elevar al cubo" if pide == "volumen" else "calcula el área de una sola cara"),
                  (m(f"{a * a}\\text{{ cm}}^3") if pide == "volumen" else m(f"{4 * a * a}\\text{{ cm}}^2"), "eleva al cuadrado" if pide == "volumen" else "cuenta solo cuatro caras"),
                  (m(f"{6 * a * a}\\text{{ cm}}^3") if pide == "volumen" else m(f"{a ** 3}\\text{{ cm}}^2"), "calcula el área" if pide == "volumen" else "calcula el volumen")), "M", MO)


def p8_bacterias(r, F):
    ini, h = r.choice([1, 2, 3, 5, 10]), r.randint(3, 8)
    c = ini * 2 ** h
    return SM("10", f"Una colonia de ${ini}$ bacteria{'s' if ini > 1 else ''} se duplica cada hora. ¿Cuántas bacterias hay después de ${h}$ horas?", m(N(c)),
              opc(m(N(c)), (m(N(ini * 2 * h)), "multiplica por $2h$ en vez de elevar"), (m(N(ini + 2 ** h)), "suma en vez de multiplicar"), (m(N(ini * h ** 2)), "eleva las horas al cuadrado"),
                  (m(N(ini * 2 ** (h - 1))), "cuenta una hora menos")), "M", MO)


def p8_valor(r, F):
    a, n = r.randint(2, 6), r.randint(2, 5)
    s = r.choice([1, -1])
    base = s * a
    c = base ** n
    tx = f"({base})^{{{n}}}" if base < 0 else f"{base}^{{{n}}}"
    return SM("01", f"¿Cuál es el valor de ${tx}$?", m(c),
              opc(m(c), (m(base * n), "multiplica la base por el exponente"), (m(-c), "se equivoca en el signo"), (m(a ** (n + 1) * s if n % 2 else a ** (n + 1)), "multiplica una vez de más"),
                  (m(abs(c) + 1), "se equivoca al multiplicar")), "B", RP)


# ================================================================== 8B-NUM-RAIZ · Raíz cuadrada
def rz_exacta(r, F):
    a = r.randint(4, 30)
    return SM("03", f"¿Cuál es el valor de $\\sqrt{{{a * a}}}$?", m(a),
              opc(m(a), (m(a * a // 2), "divide por $2$"), (m(a + 1), "se equivoca al buscar el cuadrado"), (m(a - 1), "se equivoca al buscar el cuadrado"), (m(2 * a), "multiplica por $2$")), "B", RP)


def rz_estimar(r, F):
    n = r.choice([x for x in range(5, 150) if math.isqrt(x) ** 2 != x])
    a = math.isqrt(n)
    return SM("05", f"¿Entre qué números enteros consecutivos está $\\sqrt{{{n}}}$?", m(f"{a}\\text{{ y }}{a + 1}"),
              opc(m(f"{a}\\text{{ y }}{a + 1}"), (m(f"{a - 1}\\text{{ y }}{a}"), "busca el cuadrado anterior"), (m(f"{a + 1}\\text{{ y }}{a + 2}"), "busca el cuadrado siguiente"),
                  (m(f"{n // 2}\\text{{ y }}{n // 2 + 1}"), "divide el número por $2$")), "M", AR)


def rz_terreno(r, F):
    a = r.randint(6, 30)
    area = a * a
    fig = F("\\begin{tikzpicture}[geo, scale=0.9]\\fill[azul!15] (0,0) rectangle (3,3); \\draw (0,0) rectangle (3,3); \\node at (1.5,1.5) {$A=" + str(area) +
            "$ m$^2$}; \\node[below] at (1.5,0) {$\\ell$};\\end{tikzpicture}")
    c = 4 * a
    return SM("11", f"Un terreno cuadrado tiene un área de ${area}$ m$^2$. ¿Cuántos metros de malla se necesitan para cercarlo?\\\\{fig}", m(f"{c}\\text{{ m}}"),
              opc(m(f"{c}\\text{{ m}}"), (m(f"{a}\\text{{ m}}"), "da solo el lado"), (m(f"{area // 4 if area % 4 == 0 else area}\\text{{ m}}"), "divide el área por $4$"),
                  (m(f"{2 * a}\\text{{ m}}"), "suma solo dos lados"), (m(f"{4 * area}\\text{{ m}}"), "multiplica el área por $4$")), "M", MO)


def rz_fraccion(r, F):
    a, b = r.randint(1, 9), r.randint(2, 12)
    if a == b:
        return None
    return SM("08", f"¿Cuál es el valor de $\\sqrt{{\\dfrac{{{a * a}}}{{{b * b}}}}}$?", fm(Q(a, b)),
              opc(fm(Q(a, b)), (fm(Q(a * a, b)), "extrae la raíz solo del denominador"), (fm(Q(a, b * b)), "extrae la raíz solo del numerador"), (fm(Q(a * a, 2 * b * b)), "divide por $2$"),
                  (fm(Q(b, a)), "invierte la fracción")), "M", RP)


# ================================================================== 8B-NUM-PORC · Variaciones porcentuales
def vp_iva(r, F):
    neto = r.randint(5, 80) * 1000
    c = neto * 119 // 100
    return SM("07", f"El precio neto de un servicio es $\\${N(neto)}$. ¿Cuánto se paga al agregarle el IVA de $19\\%$?", plata(c),
              opc(plata(c), (plata(neto * 19 // 100), "da solo el IVA"), (plata(neto + 19), "suma $19$ pesos"), (plata(neto * 81 // 100), "descuenta en vez de agregar"),
                  (plata(neto * 119 // 10), "corre mal la coma")), "M", MO)


def vp_sucesivo(r, F):
    p1, p2 = r.choice([10, 20, 25, 50]), r.choice([10, 20, 30, 40])
    precio = r.randint(2, 20) * 1000
    f = Q(100 + p1, 100) * Q(100 - p2, 100)
    c = precio * f
    if c.denominator != 1:
        return None
    return SM("08", f"Un producto de $\\${N(precio)}$ sube un ${p1}\\%$ y luego baja un ${p2}\\%$. ¿Cuál es su precio final?", plata(c),
              opc(plata(c), (plata(precio * Q(100 + p1 - p2, 100)) if (precio * Q(100 + p1 - p2, 100)).denominator == 1 else None, "suma y resta los porcentajes directamente"),
                  (plata(precio), "cree que los cambios se compensan"), (plata(precio * Q(100 + p1, 100)), "olvida la disminución"), (plata(precio * Q(100 - p2, 100)), "olvida el aumento")), "A", MO)


def vp_variacion(r, F):
    a = r.randint(10, 50) * 100
    p = r.choice([-40, -25, -20, -10, 5, 10, 20, 25, 50])
    b = a * (100 + p) // 100
    return SM("05", f"El valor de un artículo cambió de $\\${N(a)}$ a $\\${N(b)}$. ¿Cuál fue la variación porcentual?", m(f"{'+' if p > 0 else ''}{p}\\%"),
              opc(m(f"{'+' if p > 0 else ''}{p}\\%"), (m(f"{'+' if p < 0 else '-'}{abs(p)}\\%"), "se equivoca en el sentido del cambio"),
                  (m(f"{N(Q((b - a) * 100, b), 1)}\\%"), "divide por el valor final"), (m(f"{N(Q(b * 100, a))}\\%"), "da el porcentaje del valor final respecto del inicial")), "M", RP)


def vp_interes(r, F):
    c, i, t = r.randint(1, 20) * 100000, r.choice([2, 3, 4, 5, 6]), r.randint(2, 5)
    interes = c * i * t // 100
    return SM("09", f"Se depositan $\\${N(c)}$ a un interés simple de ${i}\\%$ anual. ¿Cuánto interés se gana en ${t}$ años?", plata(interes),
              opc(plata(interes), (plata(c * i // 100), "calcula el interés de un solo año"), (plata(c + interes), "da el monto total y no solo el interés"),
                  (plata(int(c * ((1 + Q(i, 100)) ** t - 1))) if (c * ((1 + Q(i, 100)) ** t - 1)).denominator == 1 else None, "calcula interés compuesto"),
                  (plata(c * i * t // 10), "corre mal la coma")), "M", MO)


def vp_aviso(r, F):
    precio = r.randint(5, 30) * 1000
    lleve, pague = r.choice([(3, 2), (4, 3), (2, 1)])
    fig = F(aviso(f"LLEVE {lleve} Y PAGUE {pague}", [f"Precio unitario: \\${N(precio)}"]))
    p = Q((lleve - pague) * 100, lleve)
    return SM("03", f"Observa la promoción. ¿Qué porcentaje de descuento se obtiene al llevar {lleve} unidades?\\\\{fig}", m(f"{N(p, 1)}\\%"),
              opc(m(f"{N(p, 1)}\\%"), (m(f"{N(Q(100 * (lleve - pague), pague), 1)}\\%"), "divide por las unidades pagadas"), (m(f"{lleve - pague}\\%"), "usa la unidad gratis como porcentaje"),
                  (m(f"{N(100 - p, 1)}\\%"), "da el porcentaje que se paga")), "A", MO)


# ================================================================== 1M-NUM-RAC · Racionales
def r1_periodico(r, F):
    a = r.randint(1, 9)
    tipo = r.choice(["puro", "mixto"])
    if tipo == "puro":
        q = Q(a, 9)
        tx = f"0{{,}}\\overline{{{a}}}"
    else:
        b = r.randint(1, 9)
        q = Q(10 * b + a - b, 90)
        tx = f"0{{,}}{b}\\overline{{{a}}}"
    return SM("05", f"¿Qué fracción corresponde a ${tx}$?", fm(q),
              opc(fm(q), (fm(Q(a, 10)), "trata el decimal como finito"), (fm(Q(a, 99)), "usa dos nueves"), (fm(Q(10 * (b if tipo == 'mixto' else 0) + a, 90)) if tipo == "mixto" else fm(Q(a, 90)),
                                                                                                          "no resta la parte no periódica"), (fm(Q(a + 1, 9)), "se equivoca al restar")), "M", RP)


def r1_compuesta(r, F):
    a, b, c, d = r.randint(1, 5), r.randint(2, 6), r.randint(1, 5), r.randint(2, 6)
    x = Q(a, b) + 1
    y = Q(c, d)
    res = x / y
    return SM("03", f"¿Cuál es el valor de $\\dfrac{{1+\\frac{{{a}}}{{{b}}}}}{{\\frac{{{c}}}{{{d}}}}}$?", fm(res),
              opc(fm(res), (fm(x * y), "multiplica en vez de dividir"), (fm(Q(a, b) / y + 1), "divide solo la fracción del numerador"), (fm(y / x), "invierte la fracción compuesta"),
                  (fm(res + 1), "se equivoca al sumar")), "A", RP)


def r1_densidad(r, F):
    a, b = Q(r.randint(1, 5), 7), Q(r.randint(1, 5), 6)
    if a == b:
        return None
    lo, hi = min(a, b), max(a, b)
    mid = (lo + hi) / 2
    fuera = [hi + Q(1, 4), lo - Q(1, 8), hi + Q(1, 2)]
    return SM("01", f"¿Qué número está entre ${FR(lo)}$ y ${FR(hi)}$?", fm(mid), [(fm(f), "no compara bien las fracciones") for f in fuera], "M", AR)


# ================================================================== 1M-NUM-POT · Potencias
def p1_negativo(r, F):
    a = Q(r.randint(2, 5), r.choice([1, 3, 5, 7]))
    n = r.randint(2, 3)
    c = a ** (-n)
    tx = f"\\left({FR(a)}\\right)^{{-{n}}}" if a.denominator != 1 else f"{a}^{{-{n}}}"
    return SM("05", f"¿Cuál es el valor de ${tx}$?", fm(c),
              opc(fm(c), (fm(-(a ** n)), "cree que el exponente negativo cambia el signo"), (fm(a ** n), "ignora el signo del exponente"), (fm(-a * n), "multiplica la base por el exponente"),
                  (fm(1 / (a * n)), "multiplica en vez de elevar")), "M", RP)


def p1_cientifica(r, F):
    a, e1 = r.randint(2, 9), r.randint(3, 8)
    b, e2 = r.randint(2, 9), r.randint(-6, 4)
    p = a * b
    if p >= 10:
        cm, ce = Q(p, 10), e1 + e2 + 1
    else:
        cm, ce = Q(p), e1 + e2
    return SM("11", f"¿Cuál es el resultado de $({a}\\cdot 10^{{{e1}}})\\cdot({b}\\cdot 10^{{{e2}}})$ en notación científica?", m(f"{N(cm)}\\cdot 10^{{{ce}}}"),
              opc(m(f"{N(cm)}\\cdot 10^{{{ce}}}"), (m(f"{p}\\cdot 10^{{{e1 + e2}}}") if p >= 10 else m(f"{p}\\cdot 10^{{{e1 * e2}}}"), "no ajusta la notación científica" if p >= 10 else "multiplica los exponentes"),
                  (m(f"{N(cm)}\\cdot 10^{{{e1 * e2}}}"), "multiplica los exponentes"), (m(f"{a + b}\\cdot 10^{{{e1 + e2}}}"), "suma los coeficientes")), "A", RP)


def p1_decrecimiento(r, F):
    v0, k = r.choice([1000, 2000, 4000, 8000, 1600]), r.randint(2, 4)
    c = v0 * Q(1, 2) ** k
    return SM("12", f"Una sustancia pierde la mitad de su masa cada día. Si hoy hay ${N(v0)}$ g, ¿cuántos gramos quedarán en ${k}$ días?", m(f"{N(c)}\\text{{ g}}"),
              opc(m(f"{N(c)}\\text{{ g}}"), (m(f"{N(v0 - v0 * k // 2)}\\text{{ g}}") if v0 - v0 * k // 2 > 0 else None, "resta la mitad cada día del valor inicial"),
                  (m(f"{N(Q(v0, 2 * k))}\\text{{ g}}"), "divide por $2k$"), (m(f"{N(v0 * Q(1, 2) ** (k - 1))}\\text{{ g}}"), "cuenta un día menos"),
                  (m(f"{N(v0 * Q(1, 2) ** (k + 1))}\\text{{ g}}"), "cuenta un día más")), "M", MO)


def p1_reducir(r, F):
    a = r.choice([2, 3, 5])
    x, y, z = r.randint(2, 7), r.randint(2, 7), r.randint(1, 6)
    e = x + y - z
    return SM("09", f"¿Cuál es el valor de $\\dfrac{{{a}^{{{x}}}\\cdot {a}^{{{y}}}}}{{{a}^{{{z}}}}}$ expresado como potencia de ${a}$?", m(f"{a}^{{{e}}}"),
              opc(m(f"{a}^{{{e}}}"), (m(f"{a}^{{{x * y - z}}}"), "multiplica los exponentes del numerador"), (m(f"{a}^{{{x + y + z}}}"), "suma también el exponente del denominador"),
                  (m(f"{a}^{{{N(Q(x * y, z))}}}") if Q(x * y, z).denominator == 1 else m(f"{a}^{{{e + 1}}}"), "multiplica y divide los exponentes")), "M", RP)


# ================================================================== 2M-NUM-REAL / RAIZ / POT / LOG
def re_irracional(r, F):
    irr = r.choice(["\\sqrt{2}", "\\sqrt{5}", "\\pi", "\\sqrt{10}", "2+\\sqrt{3}", "\\sqrt{7}"])
    rac = r.sample(["\\sqrt{9}", "0{,}\\overline{3}", "\\dfrac{22}{7}", "\\sqrt{\\dfrac{4}{25}}", "3{,}14", "-\\sqrt{16}", "\\sqrt{0{,}25}"], 3)
    return SM("03", "¿Cuál de los siguientes números es irracional?", m(irr), [(m(x), "no reconoce que el número es racional") for x in rac], "M", AR)


def re_aprox(r, F):
    n = r.choice([2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15])
    v = math.sqrt(n)
    lo = math.floor(v * 10) / 10
    c = m(f"{N(Q(lo).limit_denominator(10))}<\\sqrt{{{n}}}<{N(Q(lo + 0.1).limit_denominator(10))}")
    d = [(m(f"{N(Q(lo - 0.1).limit_denominator(10))}<\\sqrt{{{n}}}<{N(Q(lo).limit_denominator(10))}"), "aproxima por defecto una décima de menos"),
         (m(f"{N(Q(lo + 0.1).limit_denominator(10))}<\\sqrt{{{n}}}<{N(Q(lo + 0.2).limit_denominator(10))}"), "aproxima por exceso"),
         (m(f"{N(Q(n, 2))}<\\sqrt{{{n}}}<{N(Q(n, 2) + Q(1, 10))}"), "divide el número por $2$")]
    return SM("05", f"¿Entre qué décimas está $\\sqrt{{{n}}}$?", c, d, "A", AR)


def re_espiral(r, F):
    k = r.randint(3, 8)
    s = ["\\coordinate (O) at (0,0);"]
    ang = 0.0
    pts = [(1.0, 0.0)]
    for i in range(1, k):
        rr = math.sqrt(i)
        ang += math.atan(1 / rr)
        pts.append((math.sqrt(i + 1) * math.cos(ang), math.sqrt(i + 1) * math.sin(ang)))
    s.append("\\draw (O) -- (1,0);")
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        s.append(f"\\draw ({_f(x1)},{_f(y1)}) -- ({_f(x2)},{_f(y2)}); \\draw[aux] (O) -- ({_f(x2)},{_f(y2)});")
    s.append(f"\\draw[very thick, azul] (O) -- ({_f(pts[-1][0])},{_f(pts[-1][1])}) node[midway, left, inner sep=2pt] {{$h$}};")
    fig = F(E.tikz(s, scale=0.9))
    return SM("08", f"En la espiral, cada triángulo es rectángulo y tiene un cateto de longitud $1$ (el primer triángulo tiene ambos catetos iguales a $1$). "
                    f"¿Cuánto mide el segmento $h$, que es la hipotenusa del triángulo número ${k - 1}$?\\\\{fig}", m(f"\\sqrt{{{k}}}"),
              opc(m(f"\\sqrt{{{k}}}"), (m(f"\\sqrt{{{k - 1}}}"), "cuenta un triángulo menos"), (m(f"\\sqrt{{{k + 1}}}"), "cuenta un triángulo más"), (m(str(k)), "olvida la raíz"),
                  (m(f"{k}\\sqrt{{2}}"), "suma las hipotenusas")), "A", MO)


def rz2_simplificar(r, F):
    a, b = r.randint(2, 7), r.choice([2, 3, 5, 6, 7])
    n = a * a * b
    return SM("05", f"¿Cuál es la forma simplificada de $\\sqrt{{{n}}}$?", m(f"{a}\\sqrt{{{b}}}"),
              opc(m(f"{a}\\sqrt{{{b}}}"), (m(f"{b}\\sqrt{{{a}}}"), "intercambia el factor y la cantidad subradical"), (m(f"{a * a}\\sqrt{{{b}}}"), "no extrae la raíz del factor"),
                  (m(f"{a}\\sqrt{{{a * b}}}"), "extrae solo una vez el factor"), (m(f"\\sqrt{{{a}}}\\cdot {b}"), "separa mal los factores")), "M", RP)


def rz2_sumar(r, F):
    b = r.choice([2, 3, 5])
    a1, a2 = r.randint(2, 5), r.randint(2, 5)
    n1, n2 = a1 * a1 * b, a2 * a2 * b
    c = a1 + a2
    return SM("07", f"¿Cuál es el resultado de $\\sqrt{{{n1}}}+\\sqrt{{{n2}}}$?", m(f"{c}\\sqrt{{{b}}}"),
              opc(m(f"{c}\\sqrt{{{b}}}"), (m(f"\\sqrt{{{n1 + n2}}}"), "suma las cantidades subradicales"), (m(f"{a1 * a2}\\sqrt{{{b}}}"), "multiplica los coeficientes"),
                  (m(f"{c}\\sqrt{{{2 * b}}}"), "suma también las cantidades subradicales"), (m(f"{c * c}\\sqrt{{{b}}}"), "eleva el coeficiente")), "M", RP)


def rz2_racionalizar(r, F):
    a, b = r.randint(1, 9), r.choice([2, 3, 5, 6, 7])
    g = math.gcd(a, b)
    num, den = a // g, b // g
    c = m(f"{'' if num == 1 else num}\\sqrt{{{b}}}" if den == 1 else f"\\dfrac{{{'' if num == 1 else num}\\sqrt{{{b}}}}}{{{den}}}")
    return SM("10", f"¿Cuál es la expresión de $\\dfrac{{{a}}}{{\\sqrt{{{b}}}}}$ con denominador racional?", c,
              opc(c, (m(f"\\dfrac{{{a}\\sqrt{{{b}}}}}{{{b * b}}}"), "eleva mal el denominador"), (m(f"\\dfrac{{\\sqrt{{{a}}}}}{{{b}}}"), "racionaliza el numerador"),
                  (m(f"{a}\\sqrt{{{b}}}"), "olvida el denominador"), (m(f"\\dfrac{{{a}}}{{{b}}}"), "elimina la raíz sin multiplicar el numerador")), "A", RP)


def pr2_racional(r, F):
    n, k = r.choice([(8, 3), (27, 3), (16, 4), (32, 5), (81, 4), (25, 2), (64, 3), (64, 6), (125, 3)])
    e = r.choice([1, 2])
    base = round(n ** (1 / k))
    c = base ** e
    return SM("03", f"¿Cuál es el valor de ${n}^{{\\frac{{{e}}}{{{k}}}}}$?", m(c),
              opc(m(c), (m(N(Q(n * e, k))) if Q(n * e, k).denominator == 1 else m(c + 1), "multiplica la base por el exponente"), (m(base), "olvida el numerador del exponente") if e > 1 else (m(n ** e), "olvida la raíz"),
                  (m(base ** (e + 1)), "eleva una vez de más"), (m(c * k), "multiplica por el índice")), "M", RP)


def pr2_convertir(r, F):
    a, p, q = r.choice(["x", "a", "5", "7", "2"]), r.randint(1, 4), r.randint(2, 5)
    if p == q:
        return None
    c = m(f"\\sqrt[{q}]{{{a}^{{{p}}}}}" if q != 2 else f"\\sqrt{{{a}^{{{p}}}}}")
    return SM("06", f"¿Cuál es la expresión de ${a}^{{\\frac{{{p}}}{{{q}}}}}$ como raíz?", c,
              opc(c, (m(f"\\sqrt[{p}]{{{a}^{{{q}}}}}" if p != 2 else f"\\sqrt{{{a}^{{{q}}}}}") if p > 1 else m(f"{a}^{{{q}}}"), "intercambia índice y exponente"),
                  (m(f"\\dfrac{{{a}^{{{p}}}}}{{{q}}}"), "divide la potencia por el denominador"), (m(f"{q}\\sqrt{{{a}^{{{p}}}}}"), "pone el índice como coeficiente")), "M", RE)


def lg_calcular(r, F):
    b = r.choice([2, 3, 5, 10])
    k = r.randint(-3, 5) if b != 10 else r.randint(-3, 6)
    x = Q(b) ** k
    xt = FR(x) if x.denominator != 1 else N(x)
    return SM("02", f"¿Cuál es el valor de $\\log_{{{b}}}{xt}$?" if b != 10 else f"¿Cuál es el valor de $\\log {xt}$?", m(k),
              opc(m(k), (m(-k) if k else m(1), "se equivoca en el signo"), (m(N(x / b)) if (x / b).denominator == 1 and x / b != k else m(k + 1), "divide por la base"),
                  (m(k + 1), "cuenta una potencia de más"), (m(k - 1), "cuenta una potencia de menos")), "B" if k >= 0 else "M", RP)


def lg_propiedad(r, F):
    b = r.choice([2, 3, 10])
    a1, a2 = r.randint(1, 4), r.randint(1, 4)
    x1, x2 = b ** a1 * r.choice([1, 2]) if b == 10 else b ** a1, b ** a2
    x1 = b ** a1
    op = r.choice(["prod", "coc"])
    if op == "prod":
        tx, c = f"\\log_{{{b}}}{x1 * x2}", a1 + a2
        d = [(m(a1 * a2), "multiplica los logaritmos"), (m(N(Q(x1 * x2, b))), "divide el número por la base"), (m(c + 1), "se equivoca al sumar")]
        pre = f"Si $\\log_{{{b}}}{x1}={a1}$ y $\\log_{{{b}}}{x2}={a2}$, ¿cuál es el valor de ${tx}$?"
    else:
        if a1 == a2:
            return None
        tx, c = f"\\log_{{{b}}}\\dfrac{{{x1}}}{{{x2}}}", a1 - a2
        d = [(m(N(Q(a1, a2))), "divide los logaritmos"), (m(a2 - a1), "resta en el orden contrario"), (m(a1 + a2), "suma los logaritmos")]
        pre = f"Si $\\log_{{{b}}}{x1}={a1}$ y $\\log_{{{b}}}{x2}={a2}$, ¿cuál es el valor de ${tx}$?"
    return SM("06" if op == "prod" else "07", pre, m(c), opc(m(c), *d), "M", RP)


def lg_sismo(r, F):
    m1 = r.randint(4, 7)
    d = r.randint(1, 3)
    c = 10 ** d
    return SM("12", f"En la escala de Richter, cada punto de magnitud equivale a multiplicar por $10$ la amplitud de la onda. ¿Cuántas veces mayor es la amplitud de un sismo de magnitud "
                    f"${m1 + d}$ que la de uno de magnitud ${m1}$?", m(N(c)),
              opc(m(N(c)), (m(d), "cree que la escala es lineal"), (m(N(10 * d)), "multiplica la diferencia por $10$"), (m(N(Q(m1 + d, m1), 2)), "divide las magnitudes"),
                  (m(N(10 ** (d + 1))), "cuenta una potencia de más")), "A", MO)


# ================================================================== 3M-NUM-COMP · Complejos
def cx(a, b):
    if b == 0:
        return str(a)
    bi = ("" if abs(b) == 1 else str(abs(b))) + "i"
    if a == 0:
        return ("-" if b < 0 else "") + bi
    return f"{a}{'+' if b > 0 else '-'}{bi}"


def co_operar(r, F):
    a, b, c, d = [r.choice([-1, 1]) * r.randint(1, 7) for _ in range(4)]
    op = r.choice(["+", "-", "\\cdot"])
    if op == "+":
        res = (a + c, b + d)
    elif op == "-":
        res = (a - c, b - d)
    else:
        res = (a * c - b * d, a * d + b * c)
    mal = (a * c + b * d, a * d + b * c) if op == "\\cdot" else (a - c, b - d) if op == "+" else (a + c, b + d)
    return SM({"+": "05", "-": "05", "\\cdot": "07"}[op], f"¿Cuál es el resultado de $({cx(a, b)}){op}({cx(c, d)})$?", m(cx(*res)),
              opc(m(cx(*res)), (m(cx(*mal)), "usa $i^2=1$" if op == "\\cdot" else "aplica la operación contraria"), (m(cx(res[0], -res[1])), "da el conjugado del resultado"),
                  (m(cx(a * c, b * d)) if op == "\\cdot" else m(cx(res[1], res[0])), "multiplica parte real con real e imaginaria con imaginaria" if op == "\\cdot" else "intercambia las partes"),
                  (m(cx(res[0] + 1, res[1])), "se equivoca al sumar")), "M", RP)


def co_potencia(r, F):
    n = r.randint(5, 103)
    res = ["1", "i", "-1", "-i"][n % 4]
    return SM("02", f"¿Cuál es el valor de $i^{{{n}}}$?", m(res), [(m(x), "calcula mal el resto de la división por $4$") for x in ["1", "i", "-1", "-i"] if x != res], "M", RP)


def co_modulo(r, F):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (4, 3, 5)])
    a, b = r.choice([1, -1]) * a, r.choice([1, -1]) * b
    return SM("09", f"¿Cuál es el módulo del número complejo $z={cx(a, b)}$?", m(c),
              opc(m(c), (m(abs(a) + abs(b)), "suma las partes"), (m(c * c), "no extrae la raíz"), (m(f"\\sqrt{{{abs(a + b)}}}") if a + b else m(c + 1), "suma las partes dentro de la raíz"),
                  (m(c + 1), "se equivoca al calcular")), "M", RP)


def co_plano(r, F):
    a, b = r.randint(-4, 4), r.randint(-4, 4)
    if a == 0 or b == 0:
        return None
    fig = F("\\begin{tikzpicture}[geo, scale=0.45, font=\\small]\\plano{-5}{5}{-5}{5}\\fill (" + str(a) + "," + str(b) + ") circle (4pt) node[above right, fill=white, inner sep=1.5pt] {$z$};"
            "\\node[below left] at (5.6,-0.2) {\\scriptsize Re}; \\node[left] at (0,5.6) {\\scriptsize Im};\\end{tikzpicture}")
    return SM("04", f"¿Qué número complejo representa el punto $z$ en el plano complejo?\\\\{fig}", m(cx(a, b)),
              opc(m(cx(a, b)), (m(cx(b, a)), "intercambia la parte real y la imaginaria"), (m(cx(a, -b)), "da el conjugado"), (m(cx(-a, b)), "se equivoca en el signo de la parte real")), "B", RE)


def co_division(r, F):
    a, b = r.randint(1, 6), r.randint(1, 6)
    c, d = r.choice([(1, 1), (1, -1), (2, 1), (1, 2), (3, 4)])
    den = c * c + d * d
    re_, im = Q(a * c + b * d, den), Q(b * c - a * d, den)
    def cq(x, y):
        return cx(x, y) if x.denominator == 1 and y.denominator == 1 else f"{FR(x)}{'+' if y >= 0 else '-'}{FR(abs(y))}i"
    return SM("10", f"¿Cuál es el resultado de $\\dfrac{{{cx(a, b)}}}{{{cx(c, d)}}}$?", m(cq(re_, im)),
              opc(m(cq(re_, im)), (m(cq(Q(a, c), Q(b, d)) if d else cq(re_, -im)), "divide parte real por real e imaginaria por imaginaria"), (m(cq(re_, -im)), "multiplica por el conjugado mal"),
                  (m(cq(Q(a * c - b * d, den), Q(b * c + a * d, den))), "multiplica en vez de dividir")), "A", RP)


# ================================================================== 4M-NUM-FIN · Matemática financiera
def fi_compuesto(r, F):
    c, i, t = r.choice([100000, 200000, 500000, 1000000]), r.choice([2, 3, 4, 5, 10]), r.randint(2, 3)
    mf = c * Q(100 + i, 100) ** t
    return SM("03", f"Se invierten $\\${N(c)}$ al ${i}\\%$ de interés compuesto anual. ¿Cuál es el monto al cabo de ${t}$ años?", plata(round(mf)),
              opc(plata(round(mf)), (plata(c + c * i * t // 100), "calcula interés simple"), (plata(round(mf - c)), "da solo el interés"), (plata(round(c * Q(100 + i * t, 100) ** t)), "multiplica la tasa por el tiempo y además eleva"),
                  (plata(round(c * Q(100 + i, 100) ** (t - 1))), "cuenta un año menos")), "M", MO)


def fi_uf(r, F):
    uf = r.choice([38000, 38500, 39000, 39500, 40000])
    n = r.choice([2, 3, 5, 10, 12, 15])
    c = uf * n
    return SM("12", f"Un arriendo cuesta ${n}$ UF al mes. Si la UF vale $\\${N(uf)}$, ¿cuánto se paga en pesos al mes?", plata(c),
              opc(plata(c), (plata(uf // n), "divide en vez de multiplicar"), (plata(uf + n), "suma las cantidades"), (plata(c * 12), "calcula el costo anual"), (plata(c // 10), "corre mal la coma")), "B", MO)


def fi_cuotas(r, F):
    precio, n, cuota = r.choice([(300000, 12, 29000), (500000, 10, 56000), (240000, 6, 44000), (180000, 12, 17000), (900000, 24, 42000)])
    total = n * cuota
    extra = total - precio
    return SM("11", f"Un televisor cuesta $\\${N(precio)}$ al contado o ${n}$ cuotas de $\\${N(cuota)}$. ¿Cuánto más se paga al comprarlo en cuotas?", plata(extra),
              opc(plata(extra), (plata(total), "da el costo total en cuotas"), (plata(precio // n), "calcula el valor de una cuota sin intereses"), (plata(cuota - precio // n), "compara una sola cuota"),
                  (plata(extra * 2), "se equivoca al restar")), "M", MO)


def fi_ipc(r, F):
    p = r.choice([2, 3, 4, 5, 6])
    precio = r.randint(10, 90) * 100
    c = precio * (100 + p) / 100
    if Q(c).denominator != 1:
        return None
    return SM("12", f"Si el IPC del año fue ${p}\\%$ y un producto costaba $\\${N(precio)}$, ¿cuánto debería costar ahora para mantener su valor real?", plata(int(c)),
              opc(plata(int(c)), (plata(precio + p), "suma el porcentaje como pesos"), (plata(precio * p // 100), "da solo el aumento"), (plata(precio * (100 - p) // 100), "descuenta en vez de aumentar")), "M", MO)


def fi_tabla(r, F):
    c, i = r.choice([100000, 200000, 400000]), r.choice([5, 10, 20])
    filas = []
    v = c
    for a in range(0, 4):
        filas.append([str(a), f"${N(round(v))}$"])
        v = v * (100 + i) / 100
    k = r.randint(4, 5)
    target = round(c * ((100 + i) / 100) ** k)
    fig = F(E.tabla(["Año", "Monto (\\$)"], filas))
    return SM("03", f"La tabla muestra el monto de una inversión con interés compuesto constante. Si sigue igual, ¿cuál será el monto en el año ${k}$?\\\\{fig}", plata(target),
              opc(plata(target), (plata(c + c * i * k // 100), "continúa como si fuera interés simple"), (plata(round(c * ((100 + i) / 100) ** (k - 1))), "cuenta un año menos"),
                  (plata(round(c * ((100 + i) / 100) ** (k + 1))), "cuenta un año más")), "A", MO)


# ================================================================== tabla
PLANTILLAS = {
    "7B-NUM-ENT": [en_temp, en_recta, en_suma, en_resta, en_cuenta, en_incognita, en_altura],
    "7B-NUM-DIV": [dv_mcm, dv_mcd, dv_criterio, dv_primo, dv_factor, dv_baldosas],
    "7B-NUM-FRAC": [fr_recta, fr_suma, fr_division, fr_receta, fr_decimal, fr_comparar],
    "7B-NUM-PORC": [po_oferta, po_de, po_que, po_total, po_circular],
    "7B-NUM-POT": [pt_cientifica],
    "8B-NUM-ENT": [me_producto, me_combinada, me_promedio, me_division, me_buzo],
    "8B-NUM-RAC": [ra_operar, ra_orden, ra_recta, ra_problema],
    "8B-NUM-POT": [p8_propiedad, p8_cubo, p8_bacterias, p8_valor],
    "8B-NUM-RAIZ": [rz_exacta, rz_estimar, rz_terreno, rz_fraccion],
    "8B-NUM-PORC": [vp_iva, vp_sucesivo, vp_variacion, vp_interes, vp_aviso],
    "1M-NUM-RAC": [r1_periodico, r1_compuesta, r1_densidad, ra_operar, ra_problema],
    "1M-NUM-POT": [p1_negativo, p1_cientifica, p1_decrecimiento, p1_reducir],
    "2M-NUM-REAL": [re_irracional, re_aprox, re_espiral, rz2_simplificar],
    "2M-NUM-RAIZ": [rz2_simplificar, rz2_sumar, rz2_racionalizar, re_espiral],
    "2M-NUM-POT": [pr2_racional, pr2_convertir, p1_negativo],
    "2M-NUM-LOG": [lg_calcular, lg_propiedad, lg_sismo],
    "3M-NUM-COMP": [co_operar, co_potencia, co_modulo, co_plano, co_division],
    "4M-NUM-FIN": [fi_compuesto, fi_uf, fi_cuotas, fi_ipc, fi_tabla],
}


# ================================================================== 2M-NUM-REAL: más variedad
def re_orden(r, F):
    for _ in range(100):
        n = r.choice([2, 3, 5, 6, 7, 8, 10, 11, 12, 13, 15])
        vals = [("\\sqrt{" + str(n) + "}", math.sqrt(n)), (N(Q(r.randint(10, 40), 10)), None), (FR(Q(r.randint(5, 30), r.choice([3, 4, 7]))), None), ("\\pi", math.pi)]
        vals = [(t, v if v is not None else float(Q(t.replace("{,}", ".")) if "dfrac" not in t else 0)) for t, v in vals]
        vals[2] = (vals[2][0], float(eval(vals[2][0].replace("\\dfrac{", "(").replace("}{", ")/(").replace("}", ")"))))
        if len({round(v, 3) for _, v in vals}) == 4:
            break
    else:
        return None
    orden = sorted(vals, key=lambda x: x[1])
    c = m("<".join(t for t, _ in orden))
    malos = [orden[::-1], [orden[1], orden[0], orden[2], orden[3]], [orden[0], orden[2], orden[1], orden[3]]]
    return SM("09", "¿Cuál es el orden correcto de menor a mayor?", c, [(m("<".join(t for t, _ in o)), "aproxima mal alguno de los números") for o in malos], "A", AR)


def re_conjunto(r, F):
    casos = [("-\\sqrt{25}", "$\\mathbb{Z}$, $\\mathbb{Q}$ y $\\mathbb{R}$"), ("\\sqrt{3}", "$\\mathbb{I}$ y $\\mathbb{R}$"), ("0{,}\\overline{6}", "$\\mathbb{Q}$ y $\\mathbb{R}$"),
             ("\\dfrac{12}{4}", "$\\mathbb{N}$, $\\mathbb{Z}$, $\\mathbb{Q}$ y $\\mathbb{R}$"), ("\\pi", "$\\mathbb{I}$ y $\\mathbb{R}$"), ("-\\dfrac{3}{5}", "$\\mathbb{Q}$ y $\\mathbb{R}$")]
    x, c = r.choice(casos)
    otros = [v for _, v in casos if v != c]
    otros = list(dict.fromkeys(otros))[:3]
    return SM("01", f"¿A qué conjuntos numéricos pertenece ${x}$?", c, [(o, "no identifica si el número es racional o irracional") for o in otros], "M", RE)


def re_clausura(r, F):
    casos = [("La suma de dos números irracionales siempre es irracional.", False), ("El producto de un racional distinto de cero y un irracional es irracional.", True),
             ("La suma de un racional y un irracional es irracional.", True), ("El producto de dos irracionales siempre es irracional.", False)]
    verdad = [t for t, v in casos if v]
    falso = [t for t, v in casos if not v]
    c = r.choice(verdad)
    d = [(f, "no busca un contraejemplo como $\\sqrt{2}\\cdot\\sqrt{2}=2$") for f in falso] + [("Ninguna de las otras afirmaciones es verdadera.", "no reconoce la afirmación verdadera")]
    return SM("11", "¿Cuál de las siguientes afirmaciones es verdadera?", c, d, "A", AR)


PLANTILLAS["2M-NUM-REAL"] = PLANTILLAS["2M-NUM-REAL"] + [re_orden, re_conjunto, re_clausura]


def re_decimal(r, F):
    a, b = r.randint(1, 30), r.choice([3, 4, 6, 7, 8, 9, 11, 12, 15, 16, 20, 25, 40])
    q = Q(a, b)
    if q.denominator == 1:
        return None
    d = q.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    c = "Decimal finito" if d == 1 else "Decimal periódico"
    otro = "Decimal periódico" if d == 1 else "Decimal finito"
    return SM("02", f"¿Qué tipo de expresión decimal tiene ${FR(q)}$?", c,
              [(otro, "no analiza los factores primos del denominador"), ("Número irracional", "cree que una fracción puede ser irracional"), ("Número entero", "no divide correctamente")], "M", AR)


def re_redondeo(r, F):
    n = r.choice([x for x in range(2, 90) if math.isqrt(x) ** 2 != x])
    v = math.sqrt(n)
    k = r.choice([1, 2])
    red = round(v, k)
    tru = math.floor(v * 10 ** k) / 10 ** k
    fmt = lambda x: N(Q(str(round(x, k))), k)  # noqa: E731
    pide = r.choice(["redondeo", "truncamiento"])
    c = fmt(red if pide == "redondeo" else tru)
    otro = fmt(tru if pide == "redondeo" else red)
    cands = [(m(otro), "confunde redondeo con truncamiento") if otro != c else (m(fmt(red + 10 ** -k)), "redondea hacia arriba siempre"),
             (m(fmt(red + 10 ** -k * 2)), "aproxima mal la raíz"), (m(fmt(red - 10 ** -k * 2)), "aproxima mal la raíz"), (m(fmt(v * 10 ** -1)), "corre la coma")]
    return SM("05", f"¿Cuál es la aproximación por {pide} de $\\sqrt{{{n}}}$ a la {'décima' if k == 1 else 'centésima'}?", m(c), opc(m(c), *cands), "A", RP)


PLANTILLAS["2M-NUM-REAL"] = PLANTILLAS["2M-NUM-REAL"] + [re_decimal, re_redondeo]
