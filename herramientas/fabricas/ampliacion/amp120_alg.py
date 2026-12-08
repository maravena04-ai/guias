"""amp120_alg.py · Plantillas para ampliar a 120 alternativas los bancos de Álgebra (encargo del 30-11-2026).

Lo usa ampliacion_120.py (que además reutiliza las plantillas con gráficas de algebra_graficos.py en los nueve
contenidos de funciones). Respuestas calculadas aquí con fracciones exactas; cada distractor nombra su error."""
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
from amp120_num import aviso, fm, nm, opc, plata  # noqa: E402

N, FR = E.N, E.FR
RP, MO, AR, RE = "Resolver problemas", "Modelar", "Argumentar", "Representar"


def pol(*terms):
    """Polinomio en LaTeX: pol((3, 'x^2'), (-5, 'x'), (2, '')) -> 3x^2-5x+2. Coeficientes enteros o Fraction."""
    out = ""
    for c, v in terms:
        c = Q(c)
        if c == 0:
            continue
        sg = "-" if c < 0 else ("+" if out else "")
        a = abs(c)
        if v and a == 1:
            num = ""
        else:
            num = FR(a) if a.denominator != 1 else str(a.numerator)
        out += sg + num + v
    return out or "0"


def M(*terms):
    return m(pol(*terms))


def nz(r, lo, hi):
    while True:
        v = r.randint(lo, hi)
        if v:
            return v


# ================================================================== 7B-ALG-EXPR · Expresiones algebraicas
def ex_valorizar(r, F):
    a, b, c = nz(r, -5, 5), nz(r, -6, 6), r.randint(-9, 9)
    x = nz(r, -4, 4)
    v = a * x * x + b * x + c
    return SM("04", f"¿Cuál es el valor de ${pol((a, 'x^2'), (b, 'x'), (c, ''))}$ si $x={x}$?", m(v),
              opc(m(v), (m(a * (-x) ** 2 + b * (-x) + c) if x else None, "reemplaza $x$ con el signo cambiado"), (m(a * 2 * x + b * x + c), "calcula $x^2$ como $2x$"),
                  (m(-a * x * x + b * x + c), "eleva al cuadrado sin respetar el signo"), (m(v + 2), "se equivoca al sumar")), "B", RP)


def ex_reducir(r, F):
    a, b, c, d = nz(r, -7, 7), nz(r, -7, 7), nz(r, -7, 7), nz(r, -7, 7)
    k = nz(r, -4, 4)
    tx = f"{pol((a, 'x'), (b, 'y'))}{'+' if k > 0 else '-'}{abs(k) if abs(k) != 1 else ''}({pol((c, 'x'), (d, 'y'))})"
    res = M((a + k * c, "x"), (b + k * d, "y"))
    return SM("06", f"¿Cuál es la forma reducida de ${tx}$?", res,
              opc(res, (M((a + c, "x"), (b + d, "y")), "no multiplica el paréntesis por el factor"), (M((a + k * c, "x"), (b + d, "y")), "multiplica solo el primer término del paréntesis"),
                  (M((a - k * c, "x"), (b - k * d, "y")), "se equivoca en el signo del factor"), (m(pol((a + b + k * (c + d), "xy"))), "suma términos no semejantes")), "M", RP)


def ex_perimetro(r, F):
    a, b = r.randint(2, 6), r.randint(1, 9)
    c = r.randint(1, 5)
    fig = F("\\begin{tikzpicture}[geo, scale=0.6]\\draw (0,0) rectangle (4,2); \\node[below] at (2,0) {$" + pol((a, "x"), (b, "")) + "$}; \\node[right] at (4,1) {$" +
            pol((1, "x"), (c, "")) + "$};\\end{tikzpicture}")
    p = M((2 * a + 2, "x"), (2 * b + 2 * c, ""))
    return SM("07", f"¿Qué expresión representa el perímetro del rectángulo?\\\\{fig}", p,
              opc(p, (M((a + 1, "x"), (b + c, "")), "suma solo dos lados"), (m(f"({pol((a, 'x'), (b, ''))})({pol((1, 'x'), (c, ''))})"), "calcula el área"),
                  (M((2 * a + 2, "x"), (b + c, "")), "duplica solo la parte literal"), (M((4 * a, "x"), (4 * b, "")), "multiplica un solo lado por $4$")), "M", MO)


def ex_lenguaje(r, F):
    n = r.choice([2, 3, 4, 5])
    k = r.randint(1, 9)
    casos = [(f"el {['', '', 'doble', 'triple', 'cuádruple', 'quíntuple'][n]} de un número aumentado en ${k}$", f"{n}x+{k}", [(f"{n}(x+{k})", "aplica el aumento antes de multiplicar"), (f"x+{n * k}", "multiplica el aumento"), (f"{n}+x+{k}", "suma en vez de multiplicar")]),
             (f"el {['', '', 'doble', 'triple', 'cuádruple', 'quíntuple'][n]} de la suma de un número y ${k}$", f"{n}(x+{k})", [(f"{n}x+{k}", "multiplica solo el número"), (f"x+{n * k}", "multiplica solo el sumando"), (f"{n}+x+{k}", "suma en vez de multiplicar")]),
             (f"la diferencia entre el cuadrado de un número y ${k}$", f"x^2-{k}", [(f"(x-{k})^2", "eleva la diferencia"), (f"2x-{k}", "confunde cuadrado con doble"), (f"{k}-x^2", "invierte el orden de la resta")])]
    t, c, d = r.choice(casos)
    return SM("02", f"¿Qué expresión representa «{t}»?", m(c), [(m(a), e) for a, e in d], "B", RE)


def ex_tarifa(r, F):
    fijo, var = r.randint(2, 9) * 500, r.randint(2, 9) * 100
    n = r.randint(5, 30)
    fig = F(aviso("TAXI", [f"Bajada de bandera: \\${N(fijo)}", f"\\${N(var)} por kilómetro"]))
    c = fijo + var * n
    return SM("07", f"Observa la tarifa. Con la expresión $C={N(fijo)}+{N(var)}k$ ($k$: kilómetros), ¿cuánto cuesta un viaje de ${n}$ km?\\\\{fig}", plata(c),
              opc(plata(c), (plata((fijo + var) * n), "multiplica también la bajada de bandera"), (plata(var * n), "olvida la bajada de bandera"), (plata(fijo + var + n), "suma en vez de multiplicar"),
                  (plata(fijo * n + var), "intercambia los valores")), "M", MO)


# ================================================================== 7B-ALG-PROP · Razones y proporciones
def pr_cuarta(r, F):
    a, b, k = r.randint(2, 9), r.randint(2, 9), r.randint(2, 6)
    c = a * k
    x = b * k
    return SM("02", f"¿Cuál es el valor de $x$ en la proporción $\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{c}}}{{x}}$?", m(x),
              opc(m(x), (m(N(Q(a * c, b))), "multiplica en cruz mal"), (m(c + b - a), "suma la diferencia"), (m(N(Q(b, a * c)) if Q(b, a * c).denominator == 1 else x + b), "invierte la proporción"),
                  (m(c * b), "multiplica sin dividir")), "B", RP)


def pr_directa(r, F):
    u, p = r.randint(2, 6), r.randint(2, 9) * 100
    n = r.choice([x for x in range(3, 15) if x != u])
    c = p * n // u if p * n % u == 0 else None
    if c is None:
        return None
    prod = r.choice([("kg de manzanas", "pagan"), ("litros de bencina", "pagan"), ("cuadernos", "pagan")])
    return SM("05", f"Por ${u}$ {prod[0]} se {prod[1]} $\\${N(p)}$. ¿Cuánto se paga por ${n}$ {prod[0]}, si el precio es proporcional?", plata(c),
              opc(plata(c), (plata(p * u // n) if p * u % n == 0 else plata(p + n), "usa proporcionalidad inversa"), (plata(p + (n - u) * 100), "suma la diferencia de cantidades"),
                  (plata(p * n), "no divide por la cantidad original"), (plata(c + 100), "se equivoca al dividir")), "B", MO)


def pr_inversa(r, F):
    a, d = r.randint(2, 8), r.randint(2, 12)
    t = a * d
    b = r.choice([x for x in range(2, 13) if t % x == 0 and x != a])
    c = t // b
    return SM("06", f"${a}$ pintores demoran ${d}$ días en pintar un edificio. Si todos trabajan al mismo ritmo, ¿cuántos días demorarían ${b}$ pintores?", m(c),
              opc(m(c), (m(N(Q(d * b, a))) if Q(d * b, a).denominator == 1 else m(c + 2), "usa proporcionalidad directa"), (m(d + a - b), "suma la diferencia"), (m(t), "multiplica sin dividir"),
                  (m(c + 1), "se equivoca al dividir")), "M", MO)


def pr_reparto(r, F):
    a, b = r.randint(1, 5), r.randint(2, 7)
    if math.gcd(a, b) != 1:
        return None
    k = r.randint(2, 9) * 1000
    total = (a + b) * k
    return SM("04", f"Dos amigos se reparten $\\${N(total)}$ en la razón ${a}:{b}$. ¿Cuánto recibe el que recibe más?", plata(b * k),
              opc(plata(b * k), (plata(a * k), "da la parte menor"), (plata(total // 2), "reparte en partes iguales"), (plata(total // b), "divide el total por la razón mayor"),
                  (plata(total * b // (a + b + 1)), "suma mal las partes")), "M", MO)


def pr_mapa(r, F):
    esc = r.choice([10000, 20000, 25000, 50000, 100000])
    cm = r.randint(2, 15)
    km = Q(cm * esc, 100000)
    return SM("07", f"En un mapa de escala $1:{N(esc)}$, dos ciudades están a ${cm}$ cm. ¿A qué distancia real están?", m(f"{N(km)}\\text{{ km}}"),
              opc(m(f"{N(km)}\\text{{ km}}"), (m(f"{N(km * 10)}\\text{{ km}}"), "transforma mal de centímetros a kilómetros"), (m(f"{N(km / 10)}\\text{{ km}}"), "transforma mal las unidades"),
                  (m(f"{N(cm * esc)}\\text{{ km}}"), "no transforma las unidades")), "A", MO)


def pr_razon_tabla(r, F):
    k = Q(r.randint(2, 9), r.choice([1, 2]))
    xs = sorted(r.sample(range(1, 10), 3))
    ys = [k * x for x in xs]
    falta = r.randint(10, 20)
    fig = F(E.tabla(["Cantidad"] + [str(x) for x in xs] + [str(falta)], [["Precio (\\$)"] + [f"${N(y * 100)}$" for y in ys] + ["?"]]))
    c = k * falta * 100
    return SM("05", f"La tabla muestra magnitudes directamente proporcionales. ¿Qué valor falta?\\\\{fig}", plata(c),
              opc(plata(c), (plata(ys[-1] * 100 + (falta - xs[-1]) * 100), "suma de a $100$"), (plata(c / 10), "corre mal la coma"), (plata(ys[-1] * 100 * falta), "multiplica sin dividir"),
                  (plata(c + k * 100), "cuenta una unidad de más")), "M", RE)


# ================================================================== 8B-ALG-ECU · Ecuaciones
def ec_lineal(r, F):
    a, x = nz(r, -9, 9), nz(r, -10, 10)
    b = r.randint(-15, 15)
    c = a * x + b
    return SM("01", f"¿Cuál es la solución de la ecuación ${pol((a, 'x'), (b, ''))}={c}$?", m(f"x={x}"),
              opc(m(f"x={x}"), (m(f"x={N(Q(c + b, a))}"), "traspone el término independiente sin cambiarle el signo"), (m(f"x={N(Q(a, c - b))}") if c - b else None, "divide al revés"),
                  (m(f"x={-x}"), "se equivoca en el signo"), (m(f"x={c - b - a}"), "resta el coeficiente en vez de dividir")), "B", RP)


def ec_ambos(r, F):
    a, c, x = nz(r, -8, 8), nz(r, -8, 8), nz(r, -9, 9)
    if a == c:
        return None
    b = r.randint(-12, 12)
    d = (a - c) * x + b
    return SM("01", f"¿Cuál es la solución de ${pol((a, 'x'), (b, ''))}={pol((c, 'x'), (d, ''))}$?", m(f"x={x}"),
              opc(m(f"x={x}"), (m(f"x={N(Q(d - b, a + c))}") if a + c else None, "suma los coeficientes de $x$ en vez de restarlos"), (m(f"x={N(Q(d + b, a - c))}"), "traspone mal un término"),
                  (m(f"x={-x}"), "se equivoca en el signo")), "M", RP)


def ec_parentesis(r, F):
    k, a, x = nz(r, 2, 6) * r.choice([1, -1]), nz(r, -6, 6), nz(r, -8, 8)
    b = r.randint(-9, 9)
    c = k * (x + a) + b
    return SM("02", f"¿Cuál es la solución de ${k}(x{'+' if a > 0 else '-'}{abs(a)}){'+' if b >= 0 else '-'}{abs(b)}={c}$?", m(f"x={x}"),
              opc(m(f"x={x}"), (m(f"x={N(Q(c - b - a, k))}"), "no multiplica el término del paréntesis"), (m(f"x={N(Q(c - b, k) + a)}"), "se equivoca en el signo al despejar"),
                  (m(f"x={N(Q(c + b, k) - a)}"), "traspone mal el término independiente")), "M", RP)


def ec_edades(r, F):
    hijo = r.randint(5, 15)
    k = r.choice([2, 3, 4])
    padre = k * hijo
    suma = hijo + padre
    return SM("05", f"La edad de un padre es el {['', '', 'doble', 'triple', 'cuádruple'][k]} de la edad de su hijo y juntas suman ${suma}$ años. ¿Qué edad tiene el hijo?", m(f"{hijo}\\text{{ años}}"),
              opc(m(f"{hijo}\\text{{ años}}"), (m(f"{padre}\\text{{ años}}"), "da la edad del padre"), (m(f"{N(Q(suma, k))}\\text{{ años}}"), "divide por $k$ en vez de $k+1$"),
                  (m(f"{suma // 2}\\text{{ años}}"), "divide la suma en partes iguales"), (m(f"{hijo + 1}\\text{{ años}}"), "se equivoca al dividir")), "M", MO)


def ec_balanza(r, F):
    x = r.randint(2, 9)
    a, c = r.randint(2, 4), r.randint(1, 3)
    if a <= c:
        a, c = c + 1, a
    b = r.randint(1, 9)
    d = (a - c) * x + b
    cajas = lambda n: " ".join(["\\fbox{$x$}"] * n)  # noqa: E731
    fig = F("\\begin{tikzpicture}[geo]\\draw[thick] (-3,0) -- (3,0); \\fill (0,0) -- (-0.25,-0.6) -- (0.25,-0.6) -- cycle;"
            f"\\node[above] at (-1.8,0.05) {{{cajas(a)} \\ \\textcircled{{\\scriptsize {b}}}}}; \\node[above] at (1.8,0.05) {{{cajas(c)} \\ \\textcircled{{\\scriptsize {d}}}}};\\end{{tikzpicture}}")
    return SM("05", f"La balanza está en equilibrio. Cada caja pesa $x$ kg y cada número en un círculo indica kilogramos. ¿Cuánto pesa cada caja?\\\\{fig}", m(f"{x}\\text{{ kg}}"),
              opc(m(f"{x}\\text{{ kg}}"), (m(f"{N(Q(d - b, a + c))}\\text{{ kg}}"), "suma las cajas de ambos lados"), (m(f"{N(Q(d + b, a - c))}\\text{{ kg}}"), "suma los números en vez de restarlos"),
                  (m(f"{d - b}\\text{{ kg}}"), "no divide por la cantidad de cajas")), "M", MO)


def ec_literal(r, F):
    casos = [("A=b\\cdot h", "h", "\\dfrac{A}{b}", ["A\\cdot b", "A-b", "\\dfrac{b}{A}"]), ("P=2a+2b", "a", "\\dfrac{P-2b}{2}", ["P-2b", "\\dfrac{P}{2}-2b", "2P-2b"]),
             ("v=\\dfrac{d}{t}", "t", "\\dfrac{d}{v}", ["d\\cdot v", "\\dfrac{v}{d}", "d-v"]), ("F=\\dfrac{9}{5}C+32", "C", "\\dfrac{5}{9}(F-32)", ["\\dfrac{5}{9}F-32", "\\dfrac{9}{5}(F-32)", "F-32"])]
    f, v, c, d = r.choice(casos)
    return SM("04", f"Al despejar ${v}$ en la fórmula ${f}$, se obtiene:", m(f"{v}={c}"), [(m(f"{v}={x}"), "despeja mal: aplica la operación inversa incorrecta") for x in d], "M", RP)


# ================================================================== 8B-ALG-INEC · Inecuaciones
def in_resolver(r, F):
    a, x0 = nz(r, -6, 6), r.randint(-8, 8)
    b = r.randint(-10, 10)
    c = a * x0 + b
    sig = r.choice(["<", ">", "\\leq", "\\geq"])
    inv = {"<": ">", ">": "<", "\\leq": "\\geq", "\\geq": "\\leq"}
    s2 = sig if a > 0 else inv[sig]
    return SM("04" if a < 0 else "03", f"¿Cuál es la solución de la inecuación ${pol((a, 'x'), (b, ''))}{sig}{c}$?", m(f"x{s2}{x0}"),
              opc(m(f"x{s2}{x0}"), (m(f"x{inv[s2]}{x0}"), "no invierte el signo al dividir por un negativo" if a < 0 else "invierte el signo sin razón"),
                  (m(f"x{s2}{-x0}"), "se equivoca en el signo del número"), (m(f"x{s2}{N(Q(c + b, a))}"), "traspone mal el término independiente")), "M", RP)


def in_intervalo(r, F):
    a = r.randint(-5, 4)
    tipo = r.choice(["mayor", "menor_ig"])
    k = 6.0 / 12
    X = lambda v: (v + 6) * k  # noqa: E731
    s = [f"\\draw[-{{Latex[length=1.8mm]}}] (0,0) -- (6.3,0);"] + [f"\\draw ({_f(X(v))},0.08) -- ({_f(X(v))},-0.08) node[below, inner sep=2pt] {{\\scriptsize ${v}$}};" for v in range(-6, 7, 2)]
    if tipo == "mayor":
        s += [f"\\draw[azul, line width=2pt] ({_f(X(a))},0) -- (6.1,0);", f"\\draw[azul, fill=white, thick] ({_f(X(a))},0) circle (3pt);", f"\\node[above] at ({_f(X(a))},0.1) {{${a}$}};"]
        c, d = f"x>{a}", [f"x\\geq{a}", f"x<{a}", f"x\\leq{a}"]
    else:
        s += [f"\\draw[azul, line width=2pt] (0,0) -- ({_f(X(a))},0);", f"\\fill[azul] ({_f(X(a))},0) circle (3pt);", f"\\node[above] at ({_f(X(a))},0.1) {{${a}$}};"]
        c, d = f"x\\leq{a}", [f"x<{a}", f"x\\geq{a}", f"x>{a}"]
    fig = F(E.tikz(s))
    return SM("02", f"¿Qué desigualdad representa el conjunto marcado en la recta numérica?\\\\{fig}", m(c), [(m(x), "confunde el círculo abierto con el cerrado o el sentido de la flecha") for x in d], "B", RE)


def in_problema(r, F):
    fijo, var = r.randint(3, 9) * 1000, r.randint(2, 6) * 100
    max_ = fijo + var * r.randint(5, 20) + r.randint(1, var - 1)
    n = (max_ - fijo) // var
    return SM("05", f"Un gimnasio cobra $\\${N(fijo)}$ de inscripción y $\\${N(var)}$ por clase. Con $\\${N(max_)}$ como máximo, ¿cuántas clases se pueden pagar como máximo?", m(n),
              opc(m(n), (m(n + 1), "redondea hacia arriba"), (m(max_ // var), "olvida la inscripción"), (m((max_ + fijo) // var), "suma la inscripción en vez de restarla"),
                  (m(n - 1), "resta una clase de más")), "M", MO)


# ================================================================== 1M-ALG-PNOT · Productos notables
def pn_cuadrado(r, F):
    a, b = r.randint(1, 5), nz(r, -9, 9)
    c = M((a * a, "x^2"), (2 * a * b, "x"), (b * b, ""))
    tx = f"({pol((a, 'x'), (b, ''))})^2"
    return SM("04", f"¿Cuál es el desarrollo de ${tx}$?", c,
              opc(c, (M((a * a, "x^2"), (b * b, "")), "olvida el doble producto"), (M((a * a, "x^2"), (a * b, "x"), (b * b, "")), "no duplica el producto"),
                  (M((a * a, "x^2"), (-2 * a * b, "x"), (b * b, "")), "se equivoca en el signo del doble producto"), (M((a, "x^2"), (2 * a * b, "x"), (b * b, "")) if a > 1 else M((2, "x"), (2 * b, "")), "no eleva el coeficiente")), "M", RP)


def pn_sumadif(r, F):
    a, b = r.randint(1, 6), r.randint(1, 9)
    c = M((a * a, "x^2"), (-b * b, ""))
    return SM("05", f"¿Cuál es el resultado de $({pol((a, 'x'), (b, ''))})({pol((a, 'x'), (-b, ''))})$?", c,
              opc(c, (M((a * a, "x^2"), (b * b, "")), "suma los cuadrados"), (M((a * a, "x^2"), (-2 * a * b, "x"), (-b * b, "")), "agrega un término central"),
                  (M((a * a, "x^2"), (-2 * b, "")), "duplica en vez de elevar"), (M((a, "x^2"), (-b, "")) if a > 1 or b > 1 else M((2, "x"),), "no eleva los términos")), "M", RP)


def pn_comun(r, F):
    a, b = nz(r, -9, 9), nz(r, -9, 9)
    c = M((1, "x^2"), (a + b, "x"), (a * b, ""))
    return SM("06", f"¿Cuál es el resultado de $({pol((1, 'x'), (a, ''))})({pol((1, 'x'), (b, ''))})$?", c,
              opc(c, (M((1, "x^2"), (a * b, "x"), (a + b, "")), "intercambia la suma y el producto"), (M((1, "x^2"), (a * b, "")), "olvida el término central"),
                  (M((1, "x^2"), (a + b, "x"), (-a * b, "")), "se equivoca en el signo del producto"), (M((2, "x"), (a + b, "")), "suma los binomios")), "M", RP)


def pn_area(r, F):
    a, b = r.randint(1, 4), r.randint(1, 6)
    fig = F("\\begin{tikzpicture}[geo, scale=0.55]\\draw (0,0) rectangle (4,4); \\draw[aux] (2.8,0) -- (2.8,4) (0,1.2) -- (4,1.2);"
            "\\node[below] at (1.4,0) {$x$}; \\node[below] at (3.4,0) {$" + str(b) + "$}; \\node[left] at (0,2.6) {$x$}; \\node[left] at (0,0.6) {$" + str(b) + "$};\\end{tikzpicture}")
    c = M((1, "x^2"), (2 * b, "x"), (b * b, ""))
    return SM("04", f"El cuadrado de la figura tiene lado $x+{b}$. ¿Qué expresión representa su área?\\\\{fig}", c,
              opc(c, (M((1, "x^2"), (b * b, "")), "olvida los dos rectángulos"), (M((1, "x^2"), (b, "x"), (b * b, "")), "cuenta un solo rectángulo"), (M((4, "x"), (4 * b, "")), "calcula el perímetro")), "M", MO)


def pn_cubo(r, F):
    b = nz(r, -4, 4)
    c = M((1, "x^3"), (3 * b, "x^2"), (3 * b * b, "x"), (b ** 3, ""))
    return SM("07", f"¿Cuál es el desarrollo de $({pol((1, 'x'), (b, ''))})^3$?", c,
              opc(c, (M((1, "x^3"), (b ** 3, "")), "eleva cada término al cubo"), (M((1, "x^3"), (b, "x^2"), (b * b, "x"), (b ** 3, "")), "olvida los coeficientes $3$"),
                  (M((1, "x^3"), (3 * b, "x^2"), (3 * b, "x"), (b ** 3, "")), "no eleva al cuadrado en el tercer término")), "A", RP)


# ================================================================== 1M-ALG-FACT · Factorización
def fa_comun(r, F):
    k, a, b = r.randint(2, 9), nz(r, -9, 9), nz(r, -9, 9)
    if math.gcd(math.gcd(abs(a), abs(b)), 1) != 1 or math.gcd(a, b) != 1:
        return None
    tx = pol((k * a, "x^2"), (k * b, "x"))
    c = m(f"{k}x({pol((a, 'x'), (b, ''))})")
    return SM("01", f"¿Cuál es la factorización de ${tx}$?", c,
              opc(c, (m(f"{k}({pol((a, 'x^2'), (b, 'x'))})"), "no extrae la $x$"), (m(f"x({pol((k * a, 'x'), (k * b, ''))})"), "no extrae el factor numérico"),
                  (m(f"{k}x({pol((a, 'x'), (-b, ''))})"), "se equivoca en el signo"), (m(f"{k}x^2({pol((a, ''), (b, 'x'))})"), "extrae una $x$ de más")), "B", RP)


def fa_trinomio(r, F):
    p, q = nz(r, -9, 9), nz(r, -9, 9)
    tx = pol((1, "x^2"), (p + q, "x"), (p * q, ""))
    c = m(f"({pol((1, 'x'), (p, ''))})({pol((1, 'x'), (q, ''))})")
    return SM("06", f"¿Cuál es la factorización de ${tx}$?", c,
              opc(c, (m(f"({pol((1, 'x'), (-p, ''))})({pol((1, 'x'), (-q, ''))})"), "se equivoca en los signos"), (m(f"({pol((1, 'x'), (p + q, ''))})({pol((1, 'x'), (1, ''))})"), "usa la suma como uno de los números"),
                  (m(f"(x{'+' if p * q > 0 else '-'}{abs(p * q)})(x+1)"), "usa el producto como uno de los números"), (m(f"({pol((1, 'x'), (p, ''))})({pol((1, 'x'), (-q, ''))})") if q else None, "cambia un signo")), "M", RP)


def fa_difcuad(r, F):
    a, b = r.randint(1, 7), r.randint(1, 12)
    tx = pol((a * a, "x^2"), (-b * b, ""))
    c = m(f"({pol((a, 'x'), (b, ''))})({pol((a, 'x'), (-b, ''))})")
    return SM("05", f"¿Cuál es la factorización de ${tx}$?", c,
              opc(c, (m(f"({pol((a, 'x'), (-b, ''))})^2"), "lo factoriza como cuadrado de binomio"), (m(f"({pol((a, 'x'), (b, ''))})^2"), "lo factoriza como cuadrado de binomio"),
                  (m(f"({pol((a * a, 'x'), (b, ''))})({pol((1, 'x'), (-b, ''))})"), "no extrae la raíz del coeficiente")), "M", RP)


def fa_tcp(r, F):
    a, b = r.randint(1, 5), nz(r, -8, 8)
    tx = pol((a * a, "x^2"), (2 * a * b, "x"), (b * b, ""))
    c = m(f"({pol((a, 'x'), (b, ''))})^2")
    return SM("04", f"¿Cuál es la factorización de ${tx}$?", c,
              opc(c, (m(f"({pol((a, 'x'), (-b, ''))})^2"), "se equivoca en el signo"), (m(f"({pol((a, 'x'), (b, ''))})({pol((a, 'x'), (-b, ''))})"), "lo factoriza como suma por diferencia"),
                  (m(f"({pol((a * a, 'x'), (b * b, ''))})^2") if a > 1 else m(f"(x+{b * b})^2"), "no extrae las raíces")), "M", RP)


def fa_area(r, F):
    p, q = r.randint(1, 8), r.randint(1, 8)
    if p == q:
        return None
    tx = pol((1, "x^2"), (p + q, "x"), (p * q, ""))
    fig = F("\\begin{tikzpicture}[geo, scale=0.6]\\fill[azul!15] (0,0) rectangle (5,2.6); \\draw (0,0) rectangle (5,2.6); \\node at (2.5,1.3) {$A=" + tx + "$};\\end{tikzpicture}")
    c = m(f"x+{max(p, q)}")
    return SM("09", f"El área de un rectángulo es ${tx}$ y su ancho es $x+{min(p, q)}$. ¿Cuál es su largo?\\\\{fig}", c,
              opc(c, (m(f"x+{p + q}"), "usa el coeficiente de $x$"), (m(f"x+{p * q}"), "usa el término independiente"), (m(f"x-{max(p, q)}"), "se equivoca en el signo")), "A", MO)


# ================================================================== 1M-ALG-SIST · Sistemas
def si_resolver(r, F):
    x, y = r.randint(-6, 6), r.randint(-6, 6)
    a, b, c, d = nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5), nz(r, -5, 5)
    if a * d - b * c == 0:
        return None
    e, f = a * x + b * y, c * x + d * y
    sol = m(f"x={x},\\ y={y}")
    sis = f"\\begin{{cases}}{pol((a, 'x'), (b, 'y'))}={e}\\\\{pol((c, 'x'), (d, 'y'))}={f}\\end{{cases}}"
    return SM("06", f"¿Cuál es la solución del sistema ${sis}$?", sol,
              opc(sol, (m(f"x={y},\\ y={x}"), "intercambia los valores"), (m(f"x={-x},\\ y={-y}"), "se equivoca en los signos"), (m(f"x={x},\\ y={-y}") if y else None, "se equivoca en el signo de $y$"),
                  (m(f"x={x + 1},\\ y={y}"), "se equivoca al despejar")), "M", RP)


def si_entradas(r, F):
    pa, pn = r.choice([(5000, 3000), (6000, 4000), (4500, 2500), (8000, 5000)])
    a, n = r.randint(10, 60), r.randint(10, 60)
    tot, rec = a + n, pa * a + pn * n
    return SM("07", f"Se vendieron ${tot}$ entradas para una obra: las de adulto a $\\${N(pa)}$ y las de niño a $\\${N(pn)}$. Se recaudaron $\\${N(rec)}$. ¿Cuántas entradas de adulto se vendieron?",
              m(a), opc(m(a), (m(n), "da las entradas de niño"), (m(tot // 2), "reparte en partes iguales"), (m(rec // pa), "divide todo por el precio de adulto"), (m(a + 5), "se equivoca al resolver")), "A", MO)


def si_clasificar(r, F):
    a, b = nz(r, -4, 4), nz(r, -4, 4)
    k = r.choice([2, 3, -2])
    tipo = r.choice(["unica", "ninguna", "infinitas"])
    e = r.randint(-9, 9)
    if tipo == "unica":
        c, d, f = k * a, k * b + 1, r.randint(-9, 9)
        res = "Tiene una única solución."
    elif tipo == "ninguna":
        c, d, f = k * a, k * b, k * e + 1
        res = "No tiene solución."
    else:
        c, d, f = k * a, k * b, k * e
        res = "Tiene infinitas soluciones."
    sis = f"\\begin{{cases}}{pol((a, 'x'), (b, 'y'))}={e}\\\\{pol((c, 'x'), (d, 'y'))}={f}\\end{{cases}}"
    otros = [x for x in ["Tiene una única solución.", "No tiene solución.", "Tiene infinitas soluciones."] if x != res]
    return SM("02", f"¿Qué se puede afirmar del sistema ${sis}$?", res, [(o, "no compara las razones entre los coeficientes") for o in otros] + [("Tiene exactamente dos soluciones.", "cree que un sistema lineal puede tener dos soluciones")], "A", AR)


# ================================================================== 2M-ALG-ECUAD · Ecuación cuadrática
def eq_raices(r, F):
    p, q = r.randint(-9, 9), r.randint(-9, 9)
    if p == q:
        return None
    tx = pol((1, "x^2"), (-(p + q), "x"), (p * q, ""))
    c = m(f"x_1={min(p, q)},\\ x_2={max(p, q)}")
    return SM("03", f"¿Cuáles son las soluciones de ${tx}=0$?", c,
              opc(c, (m(f"x_1={-max(p, q)},\\ x_2={-min(p, q)}"), "cambia el signo de las soluciones"), (m(f"x_1={p + q},\\ x_2={p * q}"), "usa la suma y el producto como soluciones"),
                  (m(f"x_1={min(p, q)},\\ x_2={-max(p, q)}") if max(p, q) else None, "cambia el signo de una solución")), "M", RP)


def eq_discriminante(r, F):
    a, b, c = nz(r, -4, 4), r.randint(-8, 8), r.randint(-8, 8)
    D = b * b - 4 * a * c
    res = "Dos soluciones reales distintas" if D > 0 else ("Una solución real (doble)" if D == 0 else "No tiene soluciones reales")
    otros = [x for x in ["Dos soluciones reales distintas", "Una solución real (doble)", "No tiene soluciones reales"] if x != res]
    return SM("06", f"Según su discriminante, ¿cuántas soluciones reales tiene ${pol((a, 'x^2'), (b, 'x'), (c, ''))}=0$?", res,
              [(o, "calcula mal el discriminante $b^2-4ac$") for o in otros] + [("Tres soluciones reales", "confunde el grado de la ecuación")], "M", AR)


def eq_suma_prod(r, F):
    a = r.choice([1, 2, 3])
    p, q = r.randint(-6, 6), r.randint(-6, 6)
    b, c = -a * (p + q), a * p * q
    pide = r.choice(["suma", "producto"])
    val = Q(-b, a) if pide == "suma" else Q(c, a)
    return SM("07", f"Sin resolver la ecuación ${pol((a, 'x^2'), (b, 'x'), (c, ''))}=0$, ¿cuál es la {pide} de sus soluciones?", fm(val),
              opc(fm(val), (fm(-val), "se equivoca en el signo"), (fm(Q(b, a)) if pide == "suma" else fm(Q(-c, a)), "olvida el signo de la fórmula"),
                  (fm(Q(c, a)) if pide == "suma" else fm(Q(-b, a)), "confunde la suma con el producto"), (fm(val * a), "no divide por $a$")), "A", RP)


def eq_area(r, F):
    a = r.randint(3, 12)
    k = r.randint(1, 6)
    area = a * (a + k)
    fig = F("\\begin{tikzpicture}[geo, scale=0.55]\\fill[azul!15] (0,0) rectangle (5,3); \\draw (0,0) rectangle (5,3); \\node[below] at (2.5,0) {$x+" + str(k) +
            "$}; \\node[left] at (0,1.5) {$x$}; \\node at (2.5,1.5) {$A=" + str(area) + "$ m$^2$};\\end{tikzpicture}")
    return SM("10", f"Un terreno rectangular tiene un área de ${area}$ m$^2$ y su largo mide ${k}$ m más que su ancho. ¿Cuánto mide el ancho?\\\\{fig}", m(f"{a}\\text{{ m}}"),
              opc(m(f"{a}\\text{{ m}}"), (m(f"{a + k}\\text{{ m}}"), "da el largo"), (m(f"{-(a + k)}\\text{{ m}}"), "toma la solución negativa"), (m(f"{N(Q(area, k))}\\text{{ m}}") if Q(area, k).denominator == 1 else m(f"{a + 1}\\text{{ m}}"), "divide el área por la diferencia")), "A", MO)


def eq_incompleta(r, F):
    a, k = r.randint(1, 5), r.randint(1, 9)
    tipo = r.choice(["pura", "mixta"])
    if tipo == "pura":
        tx = pol((a, "x^2"), (-a * k * k, ""))
        c = m(f"x=\\pm {k}")
        d = [(m(f"x={k}"), "olvida la solución negativa"), (m(f"x=\\pm {k * k}"), "no extrae la raíz"), (m(f"x=\\pm {a * k}"), "no divide por el coeficiente")]
    else:
        tx = pol((a, "x^2"), (-a * k, "x"))
        c = m(f"x_1=0,\\ x_2={k}")
        d = [(m(f"x={k}"), "olvida la solución $x=0$"), (m(f"x_1=0,\\ x_2={-k}"), "se equivoca en el signo"), (m(f"x=\\pm\\sqrt{{{k}}}"), "la resuelve como ecuación pura")]
    return SM("02", f"¿Cuáles son las soluciones de ${tx}=0$?", c, d, "B", RP)


# ================================================================== funciones: plantillas sin gráfica
def fu_evaluar(r, F):
    a, b, c = nz(r, -4, 4), r.randint(-6, 6), r.randint(-9, 9)
    x = nz(r, -3, 3)
    v = a * x * x + b * x + c
    return SM("05", f"Si $f(x)={pol((a, 'x^2'), (b, 'x'), (c, ''))}$, ¿cuál es el valor de $f({x})$?", m(v),
              opc(m(v), (m(a * (-x) ** 2 + b * (-x) + c), "evalúa en el opuesto"), (m(-a * x * x + b * x + c), "eleva sin el signo"), (m(a * 2 * x + b * x + c), "calcula $x^2$ como $2x$"), (m(v + 1), "se equivoca al sumar")), "B", RP)


def af_dos_puntos(r, F):
    m_, n = Q(nz(r, -4, 4), r.choice([1, 1, 2])), r.randint(-6, 6)
    x1, x2 = r.sample(range(-4, 5), 2)
    if (m_ * x1).denominator != 1 or (m_ * x2).denominator != 1:
        return None
    y1, y2 = m_ * x1 + n, m_ * x2 + n
    c = m(f"f(x)={pol((m_, 'x'), (n, ''))}")
    return SM("07", f"Una función afín cumple $f({x1})={N(y1)}$ y $f({x2})={N(y2)}$. ¿Cuál es su expresión?", c,
              opc(c, (m(f"f(x)={pol((1 / m_, 'x'), (n, ''))}"), "calcula la pendiente al revés"), (m(f"f(x)={pol((m_, 'x'), (-n, ''))}") if n else None, "se equivoca en el coeficiente de posición"),
                  (m(f"f(x)={pol((-m_, 'x'), (n, ''))}"), "se equivoca en el signo de la pendiente"), (m(f"f(x)={pol((m_, 'x'), (y1, ''))}"), "usa una ordenada como coeficiente de posición")), "M", RP)


def af_plan(r, F):
    fijo, var = r.randint(5, 20) * 1000, r.randint(5, 30) * 10
    gb = r.randint(2, 15)
    fig = F(aviso("PLAN MÓVIL", [f"Cargo fijo: \\${N(fijo)}", f"\\${N(var)} por cada MB extra"]))
    mb = gb * 100
    c = fijo + var * mb
    return SM("08", f"Observa el plan. Si se usan ${N(mb)}$ MB extra en el mes, ¿cuánto se paga en total?\\\\{fig}", plata(c),
              opc(plata(c), (plata(var * mb), "olvida el cargo fijo"), (plata((fijo + var) * mb), "multiplica también el cargo fijo"), (plata(fijo + var * gb), "usa una cantidad equivocada"), (plata(fijo + var + mb), "suma en vez de multiplicar")), "M", MO)


def re_pendiente_pts(r, F):
    x1, y1, x2, y2 = r.randint(-6, 6), r.randint(-6, 6), r.randint(-6, 6), r.randint(-6, 6)
    if x1 == x2:
        return None
    s = Q(y2 - y1, x2 - x1)
    return SM("03", f"¿Cuál es la pendiente de la recta que pasa por $A({x1},{y1})$ y $B({x2},{y2})$?", fm(s),
              opc(fm(s), (fm(Q(x2 - x1, y2 - y1)) if y2 != y1 else None, "divide las diferencias al revés"), (fm(-s) if s else None, "resta las coordenadas en distinto orden"),
                  (fm(Q(y2 + y1, x2 + x1)) if x1 + x2 else None, "suma en vez de restar"), (fm(s + 1), "se equivoca al restar")), "M", RP)


def cu_vertice(r, F):
    a, h, k = nz(r, -3, 3), r.randint(-5, 5), r.randint(-6, 6)
    b, c = -2 * a * h, a * h * h + k
    v = m(f"({h},{k})")
    return SM("05", f"¿Cuál es el vértice de la parábola $f(x)={pol((a, 'x^2'), (b, 'x'), (c, ''))}$?", v,
              opc(v, (m(f"({-h},{k})"), "usa $x=\\frac{b}{2a}$ sin el signo"), (m(f"({h},{c})"), "usa el coeficiente $c$ como ordenada"), (m(f"({k},{h})"), "intercambia las coordenadas"),
                  (m(f"({-h},{-k})"), "cambia los dos signos")), "M", RP)


def cu_lanzamiento(r, F):
    v0 = r.choice([10, 20, 30, 40])
    t = Q(v0, 10)
    hmax = Q(v0 * v0, 20)
    return SM("11", f"La altura (en m) de un objeto lanzado hacia arriba es $h(t)={v0}t-5t^2$, con $t$ en segundos. ¿Cuál es la altura máxima?", m(f"{N(hmax)}\\text{{ m}}"),
              opc(m(f"{N(hmax)}\\text{{ m}}"), (m(f"{N(t)}\\text{{ m}}"), "da el tiempo en que alcanza la altura máxima"), (m(f"{N(2 * hmax)}\\text{{ m}}"), "no resta el término cuadrático"),
                  (m(f"{N(Q(v0, 5))}\\text{{ m}}"), "da el tiempo en que vuelve al suelo")), "A", MO)


def in_formula(r, F):
    m_, n = nz(r, -6, 6), r.randint(-9, 9)
    c = m(f"f^{{-1}}(x)={FR(Q(1, m_)) if abs(m_) != 1 else ('-' if m_ < 0 else '')}{'(' if n else ''}x{'' if not n else ('-' if n > 0 else '+') + str(abs(n)) + ')'}")
    tx = pol((m_, "x"), (n, ""))
    return SM("04", f"¿Cuál es la función inversa de $f(x)={tx}$?", c,
              opc(c, (m(f"f^{{-1}}(x)=\\dfrac{{1}}{{{tx}}}"), "confunde la inversa con el recíproco"), (m(f"f^{{-1}}(x)={pol((-m_, 'x'), (-n, ''))}"), "cambia los signos de los coeficientes"),
                  (m(f"f^{{-1}}(x)={pol((Q(1, m_), 'x'), (n, ''))}"), "invierte solo la pendiente")), "M", RP)


def ex_factor(r, F):
    p = r.choice([5, 8, 10, 12, 15, 20, 25])
    sube = r.random() < 0.5
    f = Q(100 + p, 100) if sube else Q(100 - p, 100)
    return SM("01", f"Una cantidad {'aumenta' if sube else 'disminuye'} un ${p}\\%$ cada año. ¿Cuál es el factor de cambio anual?", nm(f),
              opc(nm(f), (nm(Q(100 - p, 100) if sube else Q(100 + p, 100)), "usa el sentido contrario del cambio"), (nm(Q(p, 100)), "usa solo el porcentaje"), (nm(1 + p) if sube else nm(1 - Q(p, 10)), "no divide el porcentaje por $100$")), "B", RE)


def fe_modelo(r, F):
    c0, b, t = r.choice([100, 200, 500, 1000]), r.choice([2, 3]), r.randint(2, 5)
    v = c0 * b ** t
    return SM("05", f"La cantidad de usuarios de una aplicación se modela con $U(t)={c0}\\cdot {b}^{{t}}$, con $t$ en meses. ¿Cuántos usuarios habrá a los ${t}$ meses?", m(N(v)),
              opc(m(N(v)), (m(N(c0 * b * t)), "multiplica en vez de elevar"), (m(N((c0 * b) ** t)) if (c0 * b) ** t < 10 ** 9 else None, "eleva también el valor inicial"), (m(N(c0 + b ** t)), "suma en vez de multiplicar"),
                  (m(N(c0 * b ** (t - 1))), "cuenta un mes menos")), "M", MO)


def lo_ecuacion(r, F):
    b = r.choice([2, 3, 5, 10])
    k = r.randint(1, 4)
    a = r.randint(1, 9)
    x = b ** k - a
    return SM("07", f"¿Cuál es la solución de $\\log_{{{b}}}(x+{a})={k}$?", m(f"x={x}"),
              opc(m(f"x={x}"), (m(f"x={b * k - a}"), "multiplica la base por el resultado"), (m(f"x={b ** k + a}"), "suma en vez de restar"), (m(f"x={k ** b - a}"), "intercambia base y exponente"),
                  (m(f"x={b ** k}"), "olvida restar")), "M", RP)


def po_evaluar(r, F):
    a, n = r.choice([1, 2, -1, Q(1, 2), 3]), r.choice([2, 3, -1, -2])
    x = r.choice([-3, -2, 2, 3, 4])
    v = Q(a) * Q(x) ** n
    return SM("01", f"Si $f(x)={'' if a == 1 else ('-' if a == -1 else FR(Q(a)))}x^{{{n}}}$, ¿cuál es el valor de $f({x})$?", fm(v),
              opc(fm(v), (fm(Q(a) * x * n), "multiplica la base por el exponente"), (fm(-v), "se equivoca en el signo"), (fm(Q(a) * Q(-x) ** n) if Q(a) * Q(-x) ** n != v else fm(v + 1), "evalúa en el opuesto")), "M", RP)


PLANTILLAS = {
    "7B-ALG-EXPR": [ex_valorizar, ex_reducir, ex_perimetro, ex_lenguaje, ex_tarifa],
    "7B-ALG-PROP": [pr_cuarta, pr_directa, pr_inversa, pr_reparto, pr_mapa, pr_razon_tabla],
    "8B-ALG-ECU": [ec_lineal, ec_ambos, ec_parentesis, ec_edades, ec_balanza, ec_literal],
    "8B-ALG-INEC": [in_resolver, in_intervalo, in_problema],
    "1M-ALG-PNOT": [pn_cuadrado, pn_sumadif, pn_comun, pn_area, pn_cubo],
    "1M-ALG-FACT": [fa_comun, fa_trinomio, fa_difcuad, fa_tcp, fa_area],
    "1M-ALG-SIST": [si_resolver, si_entradas, si_clasificar],
    "2M-ALG-ECUAD": [eq_raices, eq_discriminante, eq_suma_prod, eq_area, eq_incompleta],
    "8B-ALG-AFIN": [af_dos_puntos, af_plan],
    "8B-ALG-FUN": [fu_evaluar],
    "1M-ALG-RECTA": [re_pendiente_pts],
    "2M-ALG-FCUAD": [cu_vertice, cu_lanzamiento],
    "2M-ALG-INV": [in_formula],
    "2M-ALG-EXP": [ex_factor],
    "3M-ALG-FEXP": [fe_modelo],
    "3M-ALG-LOG": [lo_ecuacion],
    "4M-ALG-POT": [po_evaluar],
}


def fe_decae(r, F):
    c0, t = r.choice([800, 1600, 3200, 6400]), r.randint(1, 4)
    v = Q(c0, 2 ** t)
    return SM("06", f"La masa (en g) de una sustancia es $M(t)={c0}\\cdot\\left(\\frac{{1}}{{2}}\\right)^{{t}}$, con $t$ en horas. ¿Qué masa queda a las ${t}$ horas?", m(f"{N(v)}\\text{{ g}}"),
              opc(m(f"{N(v)}\\text{{ g}}"), (m(f"{N(Q(c0, 2 * t))}\\text{{ g}}"), "divide por $2t$"), (m(f"{N(c0 - 2 ** t)}\\text{{ g}}"), "resta en vez de dividir"), (m(f"{N(Q(c0, 2 ** (t + 1)))}\\text{{ g}}"), "cuenta una hora más")), "M", MO)


PLANTILLAS["3M-ALG-FEXP"] = PLANTILLAS["3M-ALG-FEXP"] + [fe_decae]


def si_grafico(r, F):
    """Solución gráfica: el punto de intersección de las dos rectas dibujadas (la figura es el dato)."""
    from graficos_complemento_geo import plano
    x0, y0 = r.randint(-3, 3), r.randint(-3, 3)
    m1, m2 = r.sample([Q(-2), Q(-1), Q(-1, 2), Q(1, 2), Q(1), Q(2), Q(3), Q(-3)], 2)
    n1, n2 = y0 - m1 * x0, y0 - m2 * x0

    def seg(mm, nn):
        pts = [(x, mm * x + nn) for x in (Q(-5), Q(5))]
        # recorta al cuadro [-5,5]^2
        xs = []
        for yb in (Q(-5), Q(5)):
            xs.append((yb - nn) / mm)
        lo, hi = max(Q(-5), min(xs)), min(Q(5), max(xs))
        return (lo, mm * lo + nn), (hi, mm * hi + nn)
    (a1, b1), (a2, b2) = seg(m1, n1)
    (c1, d1), (c2, d2) = seg(m2, n2)
    f = lambda v: _f(float(v))  # noqa: E731
    fig = F(plano([f"\\draw[azul, very thick] ({f(a1)},{f(b1)}) -- ({f(a2)},{f(b2)});", f"\\draw[naranjo, very thick] ({f(c1)},{f(d1)}) -- ({f(c2)},{f(d2)});"]))
    eq = lambda mm, nn: pol((-mm, "x"), (1, "y")) + "=" + N(nn)  # noqa: E731
    sis = f"\\begin{{cases}}{eq(m1, n1)}\\\\{eq(m2, n2)}\\end{{cases}}"
    c = m(f"x={x0},\\ y={y0}")
    return SM("01", f"La gráfica muestra las rectas del sistema ${sis}$. ¿Cuál es su solución?\\\\{fig}", c,
              opc(c, (m(f"x={y0},\\ y={x0}"), "intercambia las coordenadas del punto de intersección"), (m(f"x=0,\\ y={N(n1)}"), "lee el corte de una recta con el eje $Y$"),
                  (m(f"x={-x0},\\ y={y0}"), "lee mal el signo de la abscisa"), (m(f"x={x0},\\ y={-y0}") if y0 else m(f"x={x0},\\ y=1"), "lee mal el signo de la ordenada")), "M", RE)


PLANTILLAS["1M-ALG-SIST"] = PLANTILLAS["1M-ALG-SIST"] + [si_grafico]
