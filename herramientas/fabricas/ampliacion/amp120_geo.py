"""amp120_geo.py · Plantillas para ampliar a 120 alternativas los bancos de Geometría (encargo del 30-11-2026).

Lo usa ampliacion_120.py (junto con las plantillas de graficos_complemento_geo.py). Estándar de docs/GEOMETRIA.md:
trazo negro (geo), en la figura solo nombres y marcas, las medidas en el enunciado; ángulo recto con \\recto y
rótulos fuera del trazo. Respuestas exactas (con π o raíces cuando corresponde)."""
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
from geo import _f  # noqa: E402
from graficos_complemento_datos import SM, m, tres  # noqa: E402
from graficos_complemento_geo import pis, tri_angulos, triangulo  # noqa: E402
from amp120_num import opc  # noqa: E402

RP, MO, AR, RE = "Resolver problemas", "Modelar", "Argumentar", "Representar"


def N(v):
    v = Q(v)
    return str(v.numerator) if v.denominator == 1 else f"{float(v):g}".replace(".", "{,}")


def g(v):
    return m(f"{v}^\\circ")


def tz(lineas, scale=0.8):
    return "\\begin{tikzpicture}[geo, scale=" + _f(scale) + "]\n  " + "\n  ".join(lineas) + "\n\\end{tikzpicture}"


def raiz(n):
    """√n simplificada en LaTeX."""
    a, b = 1, n
    for k in range(int(math.isqrt(n)), 1, -1):
        if n % (k * k) == 0:
            a, b = k, n // (k * k)
            break
    if b == 1:
        return str(a)
    return f"{'' if a == 1 else a}\\sqrt{{{b}}}"


# ================================================================== 7B-GEO-ANG · Ángulos
def an_adyacentes(r, F):
    a = r.randint(25, 155)
    tipo = r.choice(["sup", "comp"])
    if tipo == "comp":
        a = r.randint(15, 75)
        fig = F(tz(["\\coordinate (O) at (0,0); \\coordinate (A) at (3,0); \\coordinate (B) at (0,3);", f"\\coordinate (C) at ({_f(3 * math.cos(math.radians(a)))},{_f(3 * math.sin(math.radians(a)))});",
                    "\\draw (A) -- (O) -- (B) (O) -- (C);", "\\recto{A}{O}{B}", "\\pic[angx] {angle=A--O--C};", f"\\node at ({_f(a / 2)}:1.0) {{$\\alpha$}};",
                    "\\pic[angx=8mm] {angle=C--O--B};", f"\\node at ({_f((a + 90) / 2)}:1.25) {{$\\beta$}};"], 0.7))
        c = 90 - a
        return SM("06", f"En la figura, $\\alpha={a}^\\circ$. ¿Cuánto mide $\\beta$?\\\\{fig}", g(c),
                  opc(g(c), (g(180 - a), "calcula el suplemento"), (g(a), "cree que los ángulos son iguales"), (g(360 - a), "resta de $360^\\circ$"), (g(c + 10), "se equivoca al restar")), "B", RP)
    fig = F(tz(["\\coordinate (O) at (0,0); \\coordinate (A) at (3,0); \\coordinate (B) at (-3,0);", f"\\coordinate (C) at ({_f(2.6 * math.cos(math.radians(a)))},{_f(2.6 * math.sin(math.radians(a)))});",
                "\\draw (A) -- (B) (O) -- (C);", "\\pic[angx] {angle=A--O--C};", f"\\node at ({_f(a / 2)}:1.0) {{$\\alpha$}};", "\\pic[angx=8mm] {angle=C--O--B};",
                f"\\node at ({_f((a + 180) / 2)}:1.25) {{$\\beta$}};"], 0.7))
    c = 180 - a
    return SM("06", f"En la figura, $\\alpha={a}^\\circ$ y los puntos están sobre una recta. ¿Cuánto mide $\\beta$?\\\\{fig}", g(c),
              opc(g(c), (g(90 - a) if a < 90 else g(a - 90), "calcula el complemento"), (g(a), "cree que los ángulos son iguales"), (g(360 - a), "resta de $360^\\circ$"), (g(c + 10), "se equivoca al restar")), "B", RP)


def an_opuestos(r, F):
    a = r.randint(30, 150)
    t = math.radians(a)
    fig = F(tz([f"\\coordinate (O) at (0,0); \\coordinate (A) at (2.5,0); \\coordinate (A2) at (-2.5,0); \\coordinate (B) at ({_f(2.5 * math.cos(t))},{_f(2.5 * math.sin(t))});",
                f"\\coordinate (B2) at ({_f(-2.5 * math.cos(t))},{_f(-2.5 * math.sin(t))});", "\\draw (A) -- (A2) (B) -- (B2);",
                "\\pic[angx] {angle=A--O--B};", f"\\node at ({_f(a / 2)}:1.0) {{$\\alpha$}};", "\\pic[angx] {angle=A2--O--B2};", f"\\node at ({_f(180 + a / 2)}:1.0) {{$\\gamma$}};",
                "\\pic[angx=8mm] {angle=B--O--A2};", f"\\node at ({_f(90 + a / 2)}:1.25) {{$\\beta$}};"], 0.7))
    pide = r.choice(["gamma", "beta"])
    c = a if pide == "gamma" else 180 - a
    return SM("05", f"Dos rectas se cortan en $O$ y $\\alpha={a}^\\circ$. ¿Cuánto mide ${'\\gamma' if pide == 'gamma' else '\\beta'}$?\\\\{fig}", g(c),
              opc(g(c), (g(180 - c), "confunde ángulos opuestos con adyacentes"), (g(360 - a), "resta de $360^\\circ$"), (g(90 - a) if a < 90 else g(a - 90), "calcula el complemento"),
                  (g(c + 10), "lee mal la figura")), "B", AR)


def an_paralelas(r, F):
    a = r.randint(40, 140)
    t = math.radians(a)
    dx = 1.6 / math.tan(t)
    fig = F(tz(["\\draw[paralela] (-2.5,0) -- (3,0); \\draw[paralela] (-2.5,1.6) -- (3,1.6);", f"\\draw ({_f(-0.6 - 0.5 * dx)},-0.8) -- ({_f(-0.6 + 1.5 * dx)},2.4);",
                f"\\coordinate (P) at ({_f(-0.6)},0); \\coordinate (Q) at ({_f(-0.6 + dx)},1.6); \\coordinate (R) at (3,0); \\coordinate (S) at (-2.5,1.6);",
                "\\pic[angx] {angle=R--P--Q};", f"\\node at ($(P)+({_f(a / 2)}:0.95)$) {{$\\alpha$}};", "\\pic[angx] {angle=S--Q--P};", f"\\node at ($(Q)+({_f(180 + a / 2)}:0.95)$) {{$\\beta$}};",
                "\\node[right] at (3,0) {$L_1$}; \\node[right] at (3,1.6) {$L_2$};"], 0.75))
    return SM("07", f"Las rectas $L_1$ y $L_2$ son paralelas y $\\alpha={a}^\\circ$. ¿Cuánto mide $\\beta$?\\\\{fig}", g(a),
              opc(g(a), (g(180 - a), "cree que son suplementarios"), (g(90 - a) if a < 90 else g(a - 90), "calcula el complemento"), (g(2 * a) if 2 * a < 180 else g(a // 2), "duplica el ángulo"),
                  (g(a + 10), "lee mal la figura")), "M", AR)


def an_poligono(r, F):
    n = r.randint(5, 12)
    pide = r.choice(["suma", "interior", "exterior"])
    if pide == "suma":
        c = 180 * (n - 2)
        cands = [(180 * n, "usa $180^\\circ\\cdot n$"), (360 * (n - 2), "usa $360^\\circ$ por cada triángulo"), (180 * (n - 1), "resta solo un lado")]
        q = f"la suma de los ángulos interiores de un polígono de ${n}$ lados"
    elif pide == "interior":
        if (180 * (n - 2)) % n:
            return None
        c = 180 * (n - 2) // n
        cands = [(180 * (n - 2), "da la suma total"), (360 // n if 360 % n == 0 else c + 5, "calcula el ángulo exterior"), (180 - c + 10, "resta mal")]
        q = f"cada ángulo interior de un polígono regular de ${n}$ lados"
    else:
        if 360 % n:
            return None
        c = 360 // n
        cands = [(180 * (n - 2) // n if (180 * (n - 2)) % n == 0 else c + 10, "calcula el ángulo interior"), (180 // n if 180 % n == 0 else c - 5, "divide $180^\\circ$"), (360 * n, "multiplica en vez de dividir")]
        q = f"cada ángulo exterior de un polígono regular de ${n}$ lados"
    return SM("08", f"¿Cuánto mide {q}?", g(c), opc(g(c), *[(g(x), e) for x, e in cands]), "M", RP)


def an_sexagesimal(r, F):
    a1, m1, a2, m2 = r.randint(10, 80), r.randint(10, 59), r.randint(10, 80), r.randint(10, 59)
    s = a1 * 60 + m1 + a2 * 60 + m2
    c = m(f"{s // 60}^\\circ\\,{s % 60}'")
    return SM("03", f"¿Cuál es el resultado de ${a1}^\\circ\\,{m1}'+{a2}^\\circ\\,{m2}'$?", c,
              opc(c, (m(f"{a1 + a2}^\\circ\\,{m1 + m2}'") if m1 + m2 >= 60 else m(f"{a1 + a2 + 1}^\\circ\\,{m1 + m2}'"), "no convierte los minutos" if m1 + m2 >= 60 else "agrega un grado de más"),
                  (m(f"{(s // 60) + 1}^\\circ\\,{s % 60}'"), "suma un grado de más"), (m(f"{s // 100}^\\circ\\,{s % 100}'"), "convierte con base $100$")), "M", RP)


# ================================================================== 7B-GEO-AREA · Áreas y perímetros
def ar_figura(r, F):
    tipo = r.choice(["tri", "trap", "rombo", "para"])
    if tipo == "tri":
        b, h = r.randint(4, 16), r.randint(3, 12)
        fig = F(tz(["\\coordinate (A) at (0,0); \\coordinate (B) at (4,0); \\coordinate (C) at (1.3,2.4); \\coordinate (H) at (1.3,0);", "\\draw (A) -- (B) -- (C) -- cycle; \\draw[aux] (C) -- (H);",
                    "\\recto{B}{H}{C}", "\\node[below] at (2,0) {$b$}; \\node[right] at (1.3,1.2) {$h$};"], 0.6))
        c, q = Q(b * h, 2), f"un triángulo de base $b={b}$ cm y altura $h={h}$ cm"
        cands = [(b * h, "no divide por $2$"), (b + h, "suma la base y la altura"), (Q(b * h, 4), "divide por $4$")]
    elif tipo == "trap":
        B, b, h = r.randint(8, 16), r.randint(3, 7), r.randint(3, 10)
        fig = F(tz(["\\draw (0,0) -- (4.4,0) -- (3.2,2.2) -- (1,2.2) -- cycle; \\draw[aux] (1,2.2) -- (1,0); \\draw[thin] (1,0.22) -- (1.22,0.22) -- (1.22,0);",
                    "\\node[below] at (2.2,0) {$B$}; \\node[above] at (2.1,2.2) {$b$}; \\node[left] at (1,1.1) {$h$};"], 0.6))
        c, q = Q((B + b) * h, 2), f"un trapecio de bases $B={B}$ cm y $b={b}$ cm, y altura $h={h}$ cm"
        cands = [((B + b) * h, "no divide por $2$"), (B * b * h, "multiplica todas las medidas"), (Q(B * h, 2) + b, "suma mal")]
    elif tipo == "rombo":
        D, d = r.randint(6, 18), r.randint(4, 12)
        fig = F(tz(["\\draw (0,0) -- (2,1.3) -- (4,0) -- (2,-1.3) -- cycle; \\draw[aux] (0,0) -- (4,0) (2,1.3) -- (2,-1.3);", "\\node[above] at (3,0) {$D$}; \\node[right] at (2,0.65) {$d$};"], 0.6))
        c, q = Q(D * d, 2), f"un rombo de diagonales $D={D}$ cm y $d={d}$ cm"
        cands = [(D * d, "no divide por $2$"), (2 * (D + d), "calcula un perímetro"), (Q(D * d, 4), "divide por $4$")]
    else:
        b, h = r.randint(4, 15), r.randint(3, 10)
        fig = F(tz(["\\draw (0,0) -- (4,0) -- (5,2.2) -- (1,2.2) -- cycle; \\draw[aux] (1,2.2) -- (1,0); \\draw[thin] (1,0.22) -- (1.22,0.22) -- (1.22,0);",
                    "\\node[below] at (2,0) {$b$}; \\node[left] at (1,1.1) {$h$};"], 0.6))
        c, q = Q(b * h), f"un paralelogramo de base $b={b}$ cm y altura $h={h}$ cm"
        cands = [(Q(b * h, 2), "divide por $2$ como en el triángulo"), (2 * (b + h), "calcula un perímetro"), (b + h, "suma las medidas")]
    un = lambda v: m(f"{N(v)}\\text{{ cm}}^2")  # noqa: E731
    sub = {"tri": "05", "trap": "06", "rombo": "06", "para": "04"}[tipo]
    return SM(sub, f"¿Cuál es el área de {q}?\\\\{fig}", un(c), opc(un(c), *[(un(x), e) for x, e in cands]), "B", RP)


def ar_compuesta(r, F):
    a, b = r.randint(6, 12), r.randint(5, 10)
    c_, d_ = r.randint(2, a - 3), r.randint(2, b - 2)
    fig = F(tz(["\\draw (0,0) -- (4,0) -- (4,1.6) -- (2.2,1.6) -- (2.2,3) -- (0,3) -- cycle;", "\\node[below] at (2,0) {$a$}; \\node[left] at (0,1.5) {$b$};",
                "\\node[above] at (3.1,1.6) {$c$}; \\node[right] at (2.2,2.3) {$d$};"], 0.6))
    area = a * b - c_ * d_
    return SM("08", f"La figura se obtiene quitando un rectángulo de lados $c={c_}$ m y $d={d_}$ m a un rectángulo de lados $a={a}$ m y $b={b}$ m. ¿Cuál es su área?\\\\{fig}",
              m(f"{area}\\text{{ m}}^2"), opc(m(f"{area}\\text{{ m}}^2"), (m(f"{a * b}\\text{{ m}}^2"), "no resta la parte que falta"), (m(f"{a * b + c_ * d_}\\text{{ m}}^2"), "suma la parte que falta"),
                                             (m(f"{2 * (a + b)}\\text{{ m}}^2"), "calcula el perímetro"), (m(f"{a * b - c_ - d_}\\text{{ m}}^2"), "resta los lados en vez del área")), "M", MO)


def ar_pintar(r, F):
    l, h = r.randint(3, 8), Q(r.randint(22, 30), 10)
    rend = r.choice([8, 10, 12])
    area = 4 * l * h
    tarros = math.ceil(area / rend)
    return SM("10", f"Se pintarán las cuatro paredes de una pieza cuadrada de ${l}$ m de lado y ${N(h)}$ m de alto. Un tarro de pintura alcanza para ${rend}$ m$^2$. ¿Cuántos tarros se necesitan como mínimo?",
              m(tarros), opc(m(tarros), (m(math.ceil(l * l / rend)), "calcula el área del piso"), (m(math.floor(area / rend)) if area % rend else m(tarros + 1), "redondea hacia abajo"),
                             (m(math.ceil(l * h / rend)), "considera una sola pared"), (m(tarros + 2), "se equivoca al dividir")), "A", MO)


def ar_regular(r, F):
    n, lado, ap = r.choice([(5, 6, Q(41, 10)), (6, 4, Q(35, 10)), (6, 8, Q(69, 10)), (8, 5, Q(6, 1)), (5, 10, Q(69, 10))])
    area = Q(n * lado) * ap / 2
    nom = {5: "pentágono", 6: "hexágono", 8: "octógono"}[n]
    return SM("07", f"Un {nom} regular tiene lados de ${lado}$ cm y apotema de ${N(ap)}$ cm. ¿Cuál es su área?", m(f"{N(area)}\\text{{ cm}}^2"),
              opc(m(f"{N(area)}\\text{{ cm}}^2"), (m(f"{N(area * 2)}\\text{{ cm}}^2"), "no divide por $2$"), (m(f"{N(lado * ap / 2)}\\text{{ cm}}^2"), "usa un solo lado y no el perímetro"),
                  (m(f"{n * lado}\\text{{ cm}}^2"), "calcula el perímetro")), "M", RP)


# ================================================================== 8B-GEO-PIT · Pitágoras
TR = [(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17), (9, 12, 15), (7, 24, 25), (12, 16, 20), (20, 21, 29)]


def tri_rect(a, b, nombres=("a", "b", "c")):
    k = 3.2 / max(a, b)
    A, B, C = (0, 0), (b * k, 0), (0, a * k)
    return tz([f"\\coordinate (A) at (0,0); \\coordinate (B) at ({_f(B[0])},0); \\coordinate (C) at (0,{_f(C[1])});", "\\draw (A) -- (B) -- (C) -- cycle; \\recto{B}{A}{C}",
               f"\\node[left] at (0,{_f(C[1] / 2)}) {{${nombres[0]}$}}; \\node[below] at ({_f(B[0] / 2)},0) {{${nombres[1]}$}};",
               f"\\node[above right] at ({_f(B[0] / 2)},{_f(C[1] / 2)}) {{${nombres[2]}$}};"], 0.75)


def pi_hip(r, F):
    a, b, c = r.choice(TR)
    if r.random() < 0.5:
        fig = F(tri_rect(a, b))
        return SM("02", f"En el triángulo rectángulo, $a={a}$ cm y $b={b}$ cm. ¿Cuánto mide la hipotenusa $c$?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
                  opc(m(f"{c}\\text{{ cm}}"), (m(f"{a + b}\\text{{ cm}}"), "suma los catetos"), (m(f"{c * c}\\text{{ cm}}"), "no extrae la raíz"), (m(f"{raiz(b * b - a * a)}\\text{{ cm}}"), "resta los cuadrados"),
                      (m(f"{c + 1}\\text{{ cm}}"), "se equivoca al calcular")), "B", RP)
    fig = F(tri_rect(a, b))
    return SM("03", f"En el triángulo rectángulo, $c={c}$ cm y $a={a}$ cm. ¿Cuánto mide el cateto $b$?\\\\{fig}", m(f"{b}\\text{{ cm}}"),
              opc(m(f"{b}\\text{{ cm}}"), (m(f"{raiz(c * c + a * a)}\\text{{ cm}}"), "suma los cuadrados"), (m(f"{c - a}\\text{{ cm}}"), "resta las medidas sin elevar"), (m(f"{b * b}\\text{{ cm}}"), "no extrae la raíz")), "M", RP)


def pi_escalera(r, F):
    a, b, c = r.choice(TR[:5])
    fig = F(tz(["\\draw[thick] (0,0) -- (0,3.4); \\draw (-0.3,0) -- (3,0);", "\\draw[very thick, naranjo] (2.2,0) -- (0,3);", "\\draw[thin] (0,0.22) -- (0.22,0.22) -- (0.22,0);", "\\node[below] at (1.1,0) {$d$}; \\node[left] at (0,1.5) {$h$};"], 0.7))
    return SM("07", f"Una escalera de ${c}$ m se apoya en un muro. Su pie está a ${a}$ m del muro. ¿A qué altura $h$ del suelo toca el muro?\\\\{fig}", m(f"{b}\\text{{ m}}"),
              opc(m(f"{b}\\text{{ m}}"), (m(f"{raiz(c * c + a * a)}\\text{{ m}}"), "suma los cuadrados"), (m(f"{c - a}\\text{{ m}}"), "resta sin elevar"), (m(f"{c}\\text{{ m}}"), "da el largo de la escalera")), "M", MO)


def pi_pantalla(r, F):
    a, b, c = r.choice([(30, 40, 50), (60, 80, 100), (36, 48, 60), (45, 60, 75), (27, 36, 45)])
    fig = F(tz(["\\draw (0,0) rectangle (4,2.4); \\draw[aux] (0,0) -- (4,2.4);", "\\node[below] at (2,0) {ancho}; \\node[left] at (0,1.2) {alto}; \\node[above left] at (2,1.2) {$d$};"], 0.6))
    return SM("06", f"Una pantalla mide ${b}$ cm de ancho y ${a}$ cm de alto. ¿Cuánto mide su diagonal $d$?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
              opc(m(f"{c}\\text{{ cm}}"), (m(f"{a + b}\\text{{ cm}}"), "suma las medidas"), (m(f"{2 * (a + b)}\\text{{ cm}}"), "calcula el perímetro"), (m(f"{raiz(b * b - a * a)}\\text{{ cm}}"), "resta los cuadrados")), "B", MO)


def pi_trio(r, F):
    a, b, c = r.choice(TR)
    malos = []
    while len(malos) < 3:
        x, y, z = sorted(r.sample(range(3, 30), 3))
        if x * x + y * y != z * z and (x, y, z) not in malos:
            malos.append((x, y, z))
    return SM("04", "¿Cuál de los siguientes tríos corresponde a las medidas de un triángulo rectángulo?", m(f"{a},\\ {b},\\ {c}"),
              [(m(f"{x},\\ {y},\\ {z}"), "no comprueba $a^2+b^2=c^2$") for x, y, z in malos], "M", AR)


# ================================================================== 8B-GEO-PRIS · Prismas y cilindros
def caja_tz():
    return tz(["\\draw (0,0) rectangle (3,1.6); \\draw (0,1.6) -- (0.9,2.3) -- (3.9,2.3) -- (3,1.6); \\draw (3,0) -- (3.9,0.7) -- (3.9,2.3);",
               "\\draw[oculta] (0,0) -- (0.9,0.7) -- (3.9,0.7) (0.9,0.7) -- (0.9,2.3);", "\\node[below] at (1.5,0) {$a$}; \\node[right] at (3.45,0.3) {$b$}; \\node[left] at (0,0.8) {$c$};"], 0.65)


def cil_tz():
    return tz(["\\draw (-1,0) -- (-1,2.4) (1,0) -- (1,2.4); \\draw (0,2.4) ellipse (1 and 0.3); \\draw (-1,0) arc[start angle=180, end angle=360, x radius=1, y radius=0.3];",
               "\\draw[oculta] (1,0) arc[start angle=0, end angle=180, x radius=1, y radius=0.3]; \\draw (0,2.4) -- node[above] {$r$} (1,2.4); \\node[right] at (1,1.2) {$h$};"], 0.7)


def pr_caja(r, F):
    a, b, c = r.randint(2, 12), r.randint(2, 10), r.randint(2, 9)
    pide = r.choice(["vol", "area"])
    fig = F(caja_tz())
    if pide == "vol":
        v = a * b * c
        return SM("04", f"Una caja tiene aristas $a={a}$ cm, $b={b}$ cm y $c={c}$ cm. ¿Cuál es su volumen?\\\\{fig}", m(f"{v}\\text{{ cm}}^3"),
                  opc(m(f"{v}\\text{{ cm}}^3"), (m(f"{2 * (a * b + a * c + b * c)}\\text{{ cm}}^3"), "calcula el área total"), (m(f"{a + b + c}\\text{{ cm}}^3"), "suma las aristas"),
                      (m(f"{a * b}\\text{{ cm}}^3"), "calcula solo el área de la base")), "B", RP)
    s = 2 * (a * b + a * c + b * c)
    return SM("02", f"Una caja tiene aristas $a={a}$ cm, $b={b}$ cm y $c={c}$ cm. ¿Cuánto cartón se necesita para fabricarla (área total, sin solapas)?\\\\{fig}", m(f"{s}\\text{{ cm}}^2"),
              opc(m(f"{s}\\text{{ cm}}^2"), (m(f"{a * b * c}\\text{{ cm}}^2"), "calcula el volumen"), (m(f"{a * b + a * c + b * c}\\text{{ cm}}^2"), "cuenta una sola cara de cada par"),
                  (m(f"{4 * (a + b + c)}\\text{{ cm}}^2"), "suma todas las aristas")), "M", MO)


def pr_cilindro(r, F):
    rr, h = r.randint(1, 8), r.randint(2, 15)
    fig = F(cil_tz())
    pide = r.choice(["vol", "lat"])
    if pide == "vol":
        v = rr * rr * h
        return SM("06", f"Un cilindro tiene radio $r={rr}$ cm y altura $h={h}$ cm. ¿Cuál es su volumen?\\\\{fig}", m(f"{pis(v)}\\text{{ cm}}^3"),
                  opc(m(f"{pis(v)}\\text{{ cm}}^3"), (m(f"{pis(2 * rr * h)}\\text{{ cm}}^3"), "usa el perímetro de la base"), (m(f"{pis(rr * h)}\\text{{ cm}}^3"), "no eleva el radio al cuadrado"),
                      (m(f"{pis(4 * rr * rr * h)}\\text{{ cm}}^3"), "usa el diámetro como radio")), "M", RP)
    s = 2 * rr * h
    return SM("06", f"Una lata cilíndrica tiene radio $r={rr}$ cm y altura $h={h}$ cm. ¿Cuál es el área de la etiqueta que cubre su superficie lateral?\\\\{fig}", m(f"{pis(s)}\\text{{ cm}}^2"),
              opc(m(f"{pis(s)}\\text{{ cm}}^2"), (m(f"{pis(rr * rr * h)}\\text{{ cm}}^2"), "calcula el volumen"), (m(f"{pis(rr * h)}\\text{{ cm}}^2"), "usa el radio en vez del perímetro"),
                  (m(f"{pis(s + 2 * rr * rr)}\\text{{ cm}}^2"), "agrega las dos tapas")), "M", MO)


def pr_litros(r, F):
    a, b, c = r.randint(5, 20) * 10, r.randint(4, 15) * 10, r.randint(3, 12) * 10
    L = a * b * c // 1000
    fig = F(caja_tz())
    return SM("03", f"Un acuario tiene forma de paralelepípedo de $a={a}$ cm, $b={b}$ cm y $c={c}$ cm. ¿Cuántos litros de agua caben? ($1$ L $=1.000$ cm$^3$)\\\\{fig}", m(f"{L}\\text{{ L}}"),
              opc(m(f"{L}\\text{{ L}}"), (m(f"{L * 10}\\text{{ L}}"), "transforma mal las unidades"), (m(f"{a * b * c}\\text{{ L}}"), "no transforma a litros"), (m(f"{L // 10 if L >= 10 else L + 1}\\text{{ L}}"), "transforma mal las unidades")), "M", MO)


# ================================================================== 1M-GEO-CONO · Pirámide y cono
def cono_tz():
    return tz(["\\draw (-1.2,0) -- (0,2.8) -- (1.2,0); \\draw (-1.2,0) arc[start angle=180, end angle=360, x radius=1.2, y radius=0.3];",
               "\\draw[oculta] (1.2,0) arc[start angle=0, end angle=180, x radius=1.2, y radius=0.3]; \\draw[aux] (0,0) -- (0,2.8); \\draw (0,0) -- node[below] {$r$} (1.2,0);",
               "\\node[left] at (0,1.4) {$h$}; \\node[right] at (0.6,1.5) {$g$};"], 0.75)


def co_volumen(r, F):
    rr, h = r.choice([(3, 4), (3, 5), (6, 8), (5, 12), (3, 9), (6, 4), (2, 6)])
    v = Q(rr * rr * h, 3)
    fig = F(cono_tz())
    return SM("05", f"Un cono tiene radio $r={rr}$ cm y altura $h={h}$ cm. ¿Cuál es su volumen?\\\\{fig}", m(f"{pis(v)}\\text{{ cm}}^3"),
              opc(m(f"{pis(v)}\\text{{ cm}}^3"), (m(f"{pis(rr * rr * h)}\\text{{ cm}}^3"), "olvida dividir por $3$"), (m(f"{pis(Q(rr * h, 3))}\\text{{ cm}}^3"), "no eleva el radio"),
                  (m(f"{pis(Q(2 * rr * h, 3))}\\text{{ cm}}^3"), "usa el perímetro de la base")), "M", RP)


def co_generatriz(r, F):
    rr, h, gg = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 6, 10), (9, 12, 15)])
    fig = F(cono_tz())
    return SM("03", f"Un cono tiene radio $r={rr}$ cm y altura $h={h}$ cm. ¿Cuánto mide su generatriz $g$?\\\\{fig}", m(f"{gg}\\text{{ cm}}"),
              opc(m(f"{gg}\\text{{ cm}}"), (m(f"{rr + h}\\text{{ cm}}"), "suma el radio y la altura"), (m(f"{raiz(abs(h * h - rr * rr))}\\text{{ cm}}"), "resta los cuadrados"), (m(f"{gg * gg}\\text{{ cm}}"), "no extrae la raíz")), "M", RP)


def co_piramide(r, F):
    a, h = r.randint(2, 12), r.randint(3, 15)
    v = Q(a * a * h, 3)
    fig = F(tz(["\\draw (0,0) -- (2.4,0) -- (3.2,0.8); \\draw[oculta] (0,0) -- (0.8,0.8) -- (3.2,0.8);", "\\draw (0,0) -- (1.6,2.8) -- (2.4,0) (1.6,2.8) -- (3.2,0.8); \\draw[oculta] (1.6,2.8) -- (0.8,0.8);",
                "\\draw[aux] (1.6,2.8) -- (1.6,0.4); \\node[right] at (1.6,1.5) {$h$}; \\node[below] at (1.2,0) {$a$};"], 0.75))
    return SM("02", f"Una pirámide de base cuadrada tiene arista basal $a={a}$ cm y altura $h={h}$ cm. ¿Cuál es su volumen?\\\\{fig}", m(f"{N(v)}\\text{{ cm}}^3"),
              opc(m(f"{N(v)}\\text{{ cm}}^3"), (m(f"{a * a * h}\\text{{ cm}}^3"), "olvida dividir por $3$"), (m(f"{N(Q(a * h, 3))}\\text{{ cm}}^3"), "no eleva la arista"), (m(f"{N(Q(a * a * h, 2))}\\text{{ cm}}^3"), "divide por $2$")), "M", RP)


def co_lateral(r, F):
    rr, gg = r.randint(2, 9), r.randint(5, 15)
    if gg <= rr:
        return None
    fig = F(cono_tz())
    return SM("04", f"Un cono tiene radio $r={rr}$ cm y generatriz $g={gg}$ cm. ¿Cuál es su área lateral?\\\\{fig}", m(f"{pis(rr * gg)}\\text{{ cm}}^2"),
              opc(m(f"{pis(rr * gg)}\\text{{ cm}}^2"), (m(f"{pis(rr * gg + rr * rr)}\\text{{ cm}}^2"), "suma también la base"), (m(f"{pis(2 * rr * gg)}\\text{{ cm}}^2"), "usa el perímetro de la base"),
                  (m(f"{pis(rr * rr * gg)}\\text{{ cm}}^2"), "eleva el radio")), "A", RP)


# ================================================================== 1M-GEO-SEM · Semejanza
def se_tales(r, F):
    a, b, k = r.randint(2, 9), r.randint(2, 9), Q(r.randint(3, 8), 2)
    c = a * k
    x = b * k
    if c.denominator > 2 or x.denominator > 2:
        return None
    fig = F(tz(["\\draw (0,0) -- (5,0.6); \\draw (0,0) -- (4.6,2.6);", "\\draw[paralela=0.6] (1.8,0.22) -- (1.66,0.94); \\draw[paralela=0.6] (4.2,0.5) -- (3.9,2.2);",
                "\\node[below] at (0.9,0.1) {$a$}; \\node[below] at (3,0.35) {$b$}; \\node[above] at (0.8,0.5) {$c$}; \\node[above] at (2.8,1.6) {$x$}; \\node[left] at (0,0) {$O$};"], 0.8))
    return SM("05", f"En la figura, las rectas que cortan a los dos rayos son paralelas. Si $a={a}$, $b={b}$ y $c={N(c)}$, ¿cuánto mide $x$?\\\\{fig}", m(N(x)),
              opc(m(N(x)), (m(N(Q(a * b, c))), "invierte la proporción"), (m(N(c + b - a)), "suma la diferencia"), (m(N(b * c)), "multiplica sin dividir"), (m(N(x + 1)), "se equivoca al despejar")), "M", RP)


def se_sombra(r, F):
    h, s = r.choice([(2, 3), (Q(3, 2), 2), (1, 2), (2, 5), (Q(12, 10), 2)])
    S = r.randint(6, 20)
    H = Q(h) * S / Q(s)
    if (H * 10).denominator != 1:
        return None
    fig = F(tz(["\\draw (0,0) -- (6,0); \\draw[very thick] (1,0) -- (1,2.6); \\draw[thick] (4.4,0) -- (4.4,1.0);", "\\draw[aux] (1,2.6) -- (5.8,0) (4.4,1.0) -- (5.8,0);",
                "\\node[left] at (1,1.3) {$H$}; \\node[left] at (4.4,0.5) {$h$};"], 0.7))
    return SM("07", f"Un poste de ${N(h)}$ m proyecta una sombra de ${N(s)}$ m. A la misma hora, un edificio proyecta una sombra de ${S}$ m. ¿Cuánto mide el edificio?\\\\{fig}",
              m(f"{N(H)}\\text{{ m}}"), opc(m(f"{N(H)}\\text{{ m}}"), (m(f"{N(Q(s) * S / Q(h))}\\text{{ m}}"), "invierte la razón"), (m(f"{N(S - Q(s) + Q(h))}\\text{{ m}}"), "suma la diferencia"),
                                            (m(f"{N(Q(h) * S)}\\text{{ m}}"), "no divide por la sombra del poste")), "M", MO)


def se_euclides(r, F):
    p, q = r.choice([(4, 9), (1, 4), (2, 8), (9, 16), (4, 16), (3, 12), (1, 9)])
    h = math.isqrt(p * q)
    fig = F(tz(["\\coordinate (A) at (0,0); \\coordinate (B) at (5,0); \\coordinate (C) at (1.8,2.4); \\coordinate (D) at (1.8,0);",
                "\\draw (A) -- (B) -- (C) -- cycle; \\draw (C) -- (D); \\recto{A}{C}{B} \\recto{B}{D}{C}", "\\node[below] at (0.9,0) {$p$}; \\node[below] at (3.4,0) {$q$}; \\node[right] at (1.8,1.1) {$h$};",
                "\\node[left] at (A) {$A$}; \\node[right] at (B) {$B$}; \\node[above] at (C) {$C$};"], 0.7))
    return SM("06", f"En el triángulo rectángulo en $C$, la altura $h$ divide la hipotenusa en $p={p}$ cm y $q={q}$ cm. ¿Cuánto mide $h$?\\\\{fig}", m(f"{h}\\text{{ cm}}"),
              opc(m(f"{h}\\text{{ cm}}"), (m(f"{p * q}\\text{{ cm}}"), "no extrae la raíz"), (m(f"{N(Q(p + q, 2))}\\text{{ cm}}"), "promedia las proyecciones"), (m(f"{raiz(p * p + q * q)}\\text{{ cm}}"), "usa Pitágoras con las proyecciones")), "A", RP)


def se_maqueta(r, F):
    esc = r.choice([20, 50, 100])
    largo = r.randint(5, 40)
    real = Q(largo * esc, 100)
    return SM("07", f"Una maqueta está hecha a escala $1:{esc}$. Si un muro mide ${largo}$ cm en la maqueta, ¿cuánto mide en la realidad?", m(f"{N(real)}\\text{{ m}}"),
              opc(m(f"{N(real)}\\text{{ m}}"), (m(f"{largo * esc}\\text{{ m}}"), "no transforma los centímetros a metros"), (m(f"{N(real / 10)}\\text{{ m}}"), "transforma mal las unidades"),
                  (m(f"{N(Q(largo, esc))}\\text{{ m}}"), "divide en vez de multiplicar")), "M", MO)


# ================================================================== 2M-GEO-TRIG · Trigonometría
NOT = {30: ("\\dfrac{1}{2}", "\\dfrac{\\sqrt{3}}{2}", "\\dfrac{\\sqrt{3}}{3}"), 45: ("\\dfrac{\\sqrt{2}}{2}", "\\dfrac{\\sqrt{2}}{2}", "1"), 60: ("\\dfrac{\\sqrt{3}}{2}", "\\dfrac{1}{2}", "\\sqrt{3}")}


def tg_razon(r, F):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25)])
    fig = F(tz(["\\coordinate (A) at (0,0); \\coordinate (B) at (4,0); \\coordinate (C) at (4,2.4);", "\\draw (A) -- (B) -- (C) -- cycle; \\recto{A}{B}{C}", "\\pic[angx] {angle=B--A--C};",
                "\\node at (0.95,0.25) {$\\alpha$}; \\node[below] at (2,0) {$" + str(b) + "$}; \\node[right] at (4,1.2) {$" + str(a) + "$}; \\node[above left] at (2,1.2) {$" + str(c) + "$};"], 0.75))
    raz = r.choice(["sen", "cos", "tan"])
    val = {"sen": Q(a, c), "cos": Q(b, c), "tan": Q(a, b)}[raz]
    fr_ = lambda q: m(f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}")  # noqa: E731
    otros = {"sen": [Q(b, c), Q(a, b), Q(c, a)], "cos": [Q(a, c), Q(b, a), Q(c, b)], "tan": [Q(b, a), Q(a, c), Q(b, c)]}[raz]
    return SM("02", f"En el triángulo rectángulo de la figura, ¿cuál es el valor de $\\{'sin' if raz == 'sen' else raz}\\alpha$?\\\\{fig}", fr_(val),
              [(fr_(o), "confunde cateto opuesto, adyacente e hipotenusa") for o in otros], "B", RE)


def tg_notable(r, F):
    ang = r.choice([30, 45, 60])
    raz = r.choice([0, 1, 2])
    nom = ["\\operatorname{sen}", "\\cos", "\\tan"][raz]
    c = NOT[ang][raz]
    todos = sorted({v for t in NOT.values() for v in t} - {c})
    return SM("03", f"¿Cuál es el valor de ${nom}{ang}^\\circ$?", m(c), [(m(v), "confunde los valores de los ángulos notables") for v in r.sample(todos, 3)], "B", RP)


def tg_elevacion(r, F):
    ang = r.choice([30, 45, 60])
    d = r.choice([10, 20, 30, 40, 50])
    h = {30: f"\\dfrac{{{d}\\sqrt{{3}}}}{{3}}", 45: f"{d}", 60: f"{d}\\sqrt{{3}}"}[ang]
    fig = F(tz(["\\draw (0,0) -- (4.4,0); \\draw[very thick] (4,0) -- (4,2.6);", "\\draw[aux] (0,0) -- (4,2.6); \\coordinate (O) at (0,0); \\coordinate (P) at (4,0); \\coordinate (T) at (4,2.6);",
                "\\pic[angx] {angle=P--O--T};", "\\node at (1.0,0.28) {$\\theta$}; \\node[below] at (2,0) {$d$}; \\node[right] at (4,1.3) {$h$}; \\draw[thin] (3.78,0) -- (3.78,0.22) -- (4,0.22);"], 0.75))
    otros = [x for x in [f"{d}\\sqrt{{3}}", f"\\dfrac{{{d}\\sqrt{{3}}}}{{3}}", f"{d}", f"{2 * d}", f"\\dfrac{{{d}}}{{2}}"] if x != h]
    return SM("07", f"Desde un punto a $d={d}$ m de la base de una torre, se ve su parte más alta con un ángulo de elevación $\\theta={ang}^\\circ$. ¿Cuál es la altura $h$ de la torre?\\\\{fig}",
              m(f"{h}\\text{{ m}}"), [(m(f"{o}\\text{{ m}}"), "usa una razón trigonométrica equivocada") for o in otros[:3]], "A", MO)


def tg_identidad(r, F):
    a, b, c = r.choice([(3, 4, 5), (5, 12, 13), (8, 15, 17)])
    s = Q(a, c)
    cval = Q(b, c)
    fr_ = lambda q: m(f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}")  # noqa: E731
    return SM("06", f"Si $\\alpha$ es agudo y $\\operatorname{{sen}}\\alpha=\\dfrac{{{a}}}{{{c}}}$, ¿cuál es el valor de $\\cos\\alpha$?", fr_(cval),
              opc(fr_(cval), (fr_(1 - s), "calcula $1-\\operatorname{sen}\\alpha$"), (fr_(Q(c, a)), "invierte el seno"), (fr_(Q(a, b)), "calcula la tangente"), (fr_(Q(c - a, c)), "resta los numeradores")), "M", RP)


# ================================================================== 3M-GEO-CIRC · Ángulos en la circunferencia
def circ_tz(extra):
    return tz(["\\draw (0,0) circle (1.6); \\fill (0,0) circle (1.5pt) node[below left, inner sep=1.5pt] {$O$};"] + extra, 0.8)


def ci_inscrito(r, F):
    c = r.randint(40, 160)
    pa = 250
    pb = pa + c
    pc_ = pa + c / 2 + 180
    P = lambda ang: (1.6 * math.cos(math.radians(ang)), 1.6 * math.sin(math.radians(ang)))  # noqa: E731
    A, B, C = P(pa), P(pb), P(pc_)
    ex = [f"\\coordinate (A) at ({_f(A[0])},{_f(A[1])}); \\coordinate (B) at ({_f(B[0])},{_f(B[1])}); \\coordinate (C) at ({_f(C[0])},{_f(C[1])}); \\coordinate (O) at (0,0);",
          "\\draw (A) -- (O) -- (B) (A) -- (C) -- (B);", "\\pic[angx=5mm] {angle=A--O--B};", "\\pic[angx=7mm] {angle=A--C--B};",
          f"\\node at ($(O)+({_f(pa + c / 2)}:0.75)$) {{$\\alpha$}}; \\node at ($(C)+({_f(pa + c / 2)}:0.95)$) {{$\\beta$}};",
          f"\\node at ($(A)+({_f(pa)}:0.25)$) {{$A$}}; \\node at ($(B)+({_f(pb)}:0.25)$) {{$B$}}; \\node at ($(C)+({_f(pc_)}:0.25)$) {{$C$}};"]
    fig = F(circ_tz(ex))
    pide = r.choice(["ins", "cen"])
    if pide == "ins":
        if c % 2:
            c += 1
        return SM("02", f"En la circunferencia de centro $O$, el ángulo del centro mide $\\alpha={c}^\\circ$. ¿Cuánto mide el ángulo inscrito $\\beta$?\\\\{fig}", g(c // 2),
                  opc(g(c // 2), (g(c), "cree que son iguales"), (g(2 * c) if 2 * c < 360 else g(c + 20), "duplica en vez de dividir"), (g(180 - c), "calcula el suplemento"), (g(c // 2 + 10), "lee mal la figura")), "M", RP)
    b = c // 2
    return SM("02", f"En la circunferencia de centro $O$, el ángulo inscrito mide $\\beta={b}^\\circ$. ¿Cuánto mide el ángulo del centro $\\alpha$?\\\\{fig}", g(2 * b),
              opc(g(2 * b), (g(b), "cree que son iguales"), (g(b // 2) if b % 2 == 0 else g(b + 10), "divide en vez de multiplicar"), (g(180 - b), "calcula el suplemento")), "M", RP)


def ci_cuadrilatero(r, F):
    a = r.randint(55, 125)
    P = lambda ang: (1.6 * math.cos(math.radians(ang)), 1.6 * math.sin(math.radians(ang)))  # noqa: E731
    pts = [P(t) for t in (200, 300, 30, 120)]
    ex = [f"\\coordinate ({n}) at ({_f(p[0])},{_f(p[1])});" for n, p in zip("ABCD", pts)] + ["\\draw (A) -- (B) -- (C) -- (D) -- cycle;",
          "\\pic[angx] {angle=B--A--D}; \\pic[angx] {angle=D--C--B};", "\\node at ($(A)+(25:0.75)$) {$\\alpha$}; \\node at ($(C)+(205:0.75)$) {$\\gamma$};"] + \
         [f"\\node at ($({n})+({t}:0.28)$) {{${n}$}};" for n, t in zip("ABCD", (200, 300, 30, 120))]
    fig = F(circ_tz(ex))
    return SM("04", f"El cuadrilátero $ABCD$ está inscrito en la circunferencia y $\\alpha={a}^\\circ$. ¿Cuánto mide $\\gamma$?\\\\{fig}", g(180 - a),
              opc(g(180 - a), (g(a), "cree que los ángulos opuestos son iguales"), (g(360 - a), "resta de $360^\\circ$"), (g(90 - a) if a < 90 else g(a - 90), "resta de $90^\\circ$"), (g(190 - a), "se equivoca al restar")), "M", AR)


def ci_cuerdas(r, F):
    a, b, c = r.choice([(4, 6, 3), (2, 9, 3), (6, 4, 8), (3, 8, 4), (5, 6, 3), (4, 9, 6), (2, 12, 6)])
    d = Q(a * b, c)
    ex = ["\\draw (-1.5,0.5) -- (1.4,-0.62) (-1.0,-1.25) -- (1.1,1.15);", "\\node at (-0.8,0.45) {$a$}; \\node at (0.8,-0.15) {$b$}; \\node at (-0.25,-0.75) {$c$}; \\node at (0.35,0.7) {$x$};"]
    fig = F(circ_tz(ex))
    return SM("05", f"Dos cuerdas se cortan dentro de la circunferencia. Si $a={a}$, $b={b}$ y $c={c}$, ¿cuánto mide $x$?\\\\{fig}", m(N(d)),
              opc(m(N(d)), (m(N(a + b - c)), "suma y resta los segmentos"), (m(N(Q(a * c, b))), "multiplica los segmentos equivocados"), (m(N(a * b * c)), "multiplica los tres"), (m(N(d + 1)), "se equivoca al dividir")), "A", RP)


def ci_semicircunferencia(r, F):
    a = r.randint(20, 70)
    P = lambda ang: (1.6 * math.cos(math.radians(ang)), 1.6 * math.sin(math.radians(ang)))  # noqa: E731
    C = P(180 - 2 * a)
    ex = [f"\\coordinate (A) at (-1.6,0); \\coordinate (B) at (1.6,0); \\coordinate (C) at ({_f(C[0])},{_f(C[1])});", "\\draw (A) -- (B) -- (C) -- cycle;", "\\pic[angx] {angle=B--A--C}; \\pic[angx] {angle=C--B--A};",
          "\\node at ($(A)+(12:0.8)$) {$\\alpha$}; \\node at ($(B)+(165:0.8)$) {$\\beta$};", "\\node[left] at (A) {$A$}; \\node[right] at (B) {$B$}; \\node[above] at (C) {$C$};"]
    fig = F(circ_tz(ex))
    return SM("03", f"$\\overline{{AB}}$ es diámetro de la circunferencia de centro $O$ y $C$ está en la circunferencia. Si $\\alpha={a}^\\circ$, ¿cuánto mide $\\beta$?\\\\{fig}", g(90 - a),
              opc(g(90 - a), (g(180 - a), "olvida que el ángulo en $C$ es recto"), (g(a), "cree que el triángulo es isósceles"), (g(2 * a) if 2 * a < 180 else g(a + 10), "duplica el ángulo")), "M", AR)


# ================================================================== 7B-GEO-SEC y 7B-GEO-CIRC: más variedad
def se_baricentro(r, F):
    t = r.randint(3, 15) * 3
    pide = r.choice(["largo", "corto"])
    A, B, C = tri_angulos(r.randint(50, 70), r.randint(45, 65))
    M = ((B[0] + C[0]) / 2, (B[1] + C[1]) / 2)
    G = ((A[0] + B[0] + C[0]) / 3, (A[1] + B[1] + C[1]) / 3)
    fig = F(triangulo(A, B, C, extra=[f"\\coordinate (M) at ({_f(M[0])},{_f(M[1])}); \\coordinate (G) at ({_f(G[0])},{_f(G[1])});", "\\draw (A) -- (M); \\draw[l1] (B) -- (M); \\draw[l1] (M) -- (C);",
                                      "\\fill (G) circle (1.6pt) node[above left, inner sep=1.5pt] {$G$}; \\node[right] at (M) {$M$};"]))
    c = 2 * t // 3 if pide == "largo" else t // 3
    seg = "\\overline{AG}" if pide == "largo" else "\\overline{GM}"
    return SM("06", f"$G$ es el baricentro del triángulo y la transversal de gravedad $\\overline{{AM}}$ mide ${t}$ cm. ¿Cuánto mide ${seg}$?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
              opc(m(f"{c}\\text{{ cm}}"), (m(f"{N(Q(t, 2))}\\text{{ cm}}"), "cree que $G$ es el punto medio"), (m(f"{t - c}\\text{{ cm}}"), "confunde los dos segmentos"), (m(f"{t}\\text{{ cm}}"), "da la transversal completa")), "M", RP)


def se_puntos(r, F):
    pares = [("alturas", "ortocentro"), ("simetrales", "circuncentro"), ("bisectrices", "incentro"), ("transversales de gravedad", "baricentro")]
    lin, pto = r.choice(pares)
    otros = [p for _, p in pares if p != pto]
    return SM("08", f"¿Cómo se llama el punto donde se intersectan las tres {lin} de un triángulo?", pto.capitalize(), [(o.capitalize(), "confunde los puntos notables") for o in otros], "B", RE)


def se_circuncentro(r, F):
    d = r.randint(3, 12)
    return SM("04", f"El circuncentro $O$ de un triángulo $ABC$ está a ${d}$ cm del vértice $A$. ¿A qué distancia está del vértice $C$?", m(f"{d}\\text{{ cm}}"),
              opc(m(f"{d}\\text{{ cm}}"), (m(f"{2 * d}\\text{{ cm}}"), "duplica la distancia"), (m(f"{N(Q(d, 2))}\\text{{ cm}}"), "cree que está en el punto medio"), (m(f"{N(Q(2 * d, 3))}\\text{{ cm}}"), "usa la propiedad del baricentro")), "M", AR)


def ci_longitud(r, F):
    rr = r.randint(2, 20)
    pide = r.choice(["long", "area"])
    if pide == "long":
        return SM("03", f"Una rueda tiene ${rr}$ cm de radio. ¿Cuánto avanza al dar una vuelta completa?", m(f"{pis(2 * rr)}\\text{{ cm}}"),
                  opc(m(f"{pis(2 * rr)}\\text{{ cm}}"), (m(f"{pis(rr * rr)}\\text{{ cm}}"), "calcula el área"), (m(f"{pis(rr)}\\text{{ cm}}"), "olvida el factor $2$"), (m(f"{pis(4 * rr)}\\text{{ cm}}"), "usa el diámetro en vez del radio")), "B", MO)
    return SM("04", f"Una pizza circular tiene ${2 * rr}$ cm de diámetro. ¿Cuál es su área?", m(f"{pis(rr * rr)}\\text{{ cm}}^2"),
              opc(m(f"{pis(rr * rr)}\\text{{ cm}}^2"), (m(f"{pis(4 * rr * rr)}\\text{{ cm}}^2"), "usa el diámetro como radio"), (m(f"{pis(2 * rr)}\\text{{ cm}}^2"), "calcula el perímetro"), (m(f"{pis(rr)}\\text{{ cm}}^2"), "no eleva el radio")), "M", MO)


def es_semejantes(r, F):
    k = r.choice([2, 3, Q(1, 2)])
    v = r.randint(2, 20) * 10
    c = Q(v) * Q(k) ** 3
    return SM("04", f"Dos esferas son semejantes y el radio de la segunda es ${N(k)}$ veces el de la primera. Si la primera tiene un volumen de ${v}$ cm$^3$, ¿cuál es el volumen de la segunda?",
              m(f"{N(c)}\\text{{ cm}}^3"), opc(m(f"{N(c)}\\text{{ cm}}^3"), (m(f"{N(Q(v) * Q(k))}\\text{{ cm}}^3"), "usa la razón lineal"), (m(f"{N(Q(v) * Q(k) ** 2)}\\text{{ cm}}^3"), "usa la razón de áreas"),
                                              (m(f"{N(Q(v) + Q(k))}\\text{{ cm}}^3"), "suma la razón")), "A", RP)


PLANTILLAS = {
    "7B-GEO-ANG": [an_adyacentes, an_opuestos, an_paralelas, an_poligono, an_sexagesimal],
    "7B-GEO-AREA": [ar_figura, ar_compuesta, ar_pintar, ar_regular],
    "8B-GEO-PIT": [pi_hip, pi_escalera, pi_pantalla, pi_trio],
    "8B-GEO-PRIS": [pr_caja, pr_cilindro, pr_litros],
    "1M-GEO-CONO": [co_volumen, co_generatriz, co_piramide, co_lateral],
    "1M-GEO-SEM": [se_tales, se_sombra, se_euclides, se_maqueta],
    "2M-GEO-TRIG": [tg_razon, tg_notable, tg_elevacion, tg_identidad],
    "3M-GEO-CIRC": [ci_inscrito, ci_cuadrilatero, ci_cuerdas, ci_semicircunferencia],
    "7B-GEO-SEC": [se_baricentro, se_puntos, se_circuncentro],
    "7B-GEO-CIRC": [ci_longitud],
    "2M-GEO-ESF": [es_semejantes],
}


# ================================================================== más variedad: Pitágoras, trigonometría y círculo
def pi_cuadrado_diag(r, F):
    a = r.randint(2, 20)
    tipo = r.choice(["diag", "altura"])
    if tipo == "diag":
        fig = F(tz(["\\draw (0,0) rectangle (2.4,2.4); \\draw[aux] (0,0) -- (2.4,2.4); \\node[below] at (1.2,0) {$a$}; \\node[above left] at (1.2,1.2) {$d$};"], 0.7))
        return SM("06", f"¿Cuánto mide la diagonal $d$ de un cuadrado de lado $a={a}$ cm?\\\\{fig}", m(f"{a}\\sqrt{{2}}\\text{{ cm}}"),
                  opc(m(f"{a}\\sqrt{{2}}\\text{{ cm}}"), (m(f"{2 * a}\\text{{ cm}}"), "suma dos lados"), (m(f"{2 * a * a}\\text{{ cm}}"), "no extrae la raíz"), (m(f"\\sqrt{{{2 * a}}}\\text{{ cm}}"), "suma los lados dentro de la raíz")), "M", RP)
    fig = F(tz(["\\coordinate (A) at (0,0); \\coordinate (B) at (2.8,0); \\coordinate (C) at (1.4,2.42); \\coordinate (H) at (1.4,0);", "\\draw (A) -- (B) -- (C) -- cycle; \\draw[aux] (C) -- (H); \\recto{B}{H}{C}",
                "\\draw[l1] (A) -- (B); \\draw[l1] (B) -- (C); \\draw[l1] (C) -- (A); \\node[right] at (1.4,1.0) {$h$};"], 0.7))
    c = f"{a}\\sqrt{{3}}" if a % 2 == 0 and False else (f"{a // 2}\\sqrt{{3}}" if a % 2 == 0 else f"\\dfrac{{{a}\\sqrt{{3}}}}{{2}}")
    c = c.replace("1\\sqrt", "\\sqrt") if c.startswith("1\\sqrt") else c
    return SM("05", f"¿Cuánto mide la altura $h$ de un triángulo equilátero de lado ${a}$ cm?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
              opc(m(f"{c}\\text{{ cm}}"), (m(f"{a}\\sqrt{{3}}\\text{{ cm}}"), "no divide por $2$"), (m(f"{N(Q(a, 2))}\\text{{ cm}}"), "da la mitad del lado"), (m(f"{a}\\sqrt{{2}}\\text{{ cm}}"), "usa la diagonal del cuadrado")), "A", RP)


def pi_no_entero(r, F):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if (a * a + b * b) == math.isqrt(a * a + b * b) ** 2:
        return None
    fig = F(tri_rect(a, b))
    c = raiz(a * a + b * b)
    return SM("02", f"En el triángulo rectángulo, $a={a}$ cm y $b={b}$ cm. ¿Cuánto mide la hipotenusa $c$?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
              opc(m(f"{c}\\text{{ cm}}"), (m(f"{a + b}\\text{{ cm}}"), "suma los catetos"), (m(f"{a * a + b * b}\\text{{ cm}}"), "no extrae la raíz"), (m(f"\\sqrt{{{a + b}}}\\text{{ cm}}"), "no eleva los catetos"),
                  (m(f"{raiz(abs(a * a - b * b))}\\text{{ cm}}") if a != b else None, "resta los cuadrados")), "M", RP)


def pi_plano(r, F):
    dx, dy = r.randint(1, 6), r.randint(1, 6)
    x1, y1 = r.randint(-5, 5 - dx), r.randint(-5, 5 - dy)
    d2 = dx * dx + dy * dy
    fig = F("\\begin{tikzpicture}[geo, scale=0.42, font=\\small]\\plano{-6}{6}{-6}{6}" + f"\\draw[thick] ({x1},{y1}) -- ({x1 + dx},{y1 + dy}); \\fill ({x1},{y1}) circle (4pt) node[left, fill=white, inner sep=1pt] {{$A$}}; \\fill ({x1 + dx},{y1 + dy}) circle (4pt) node[right, fill=white, inner sep=1pt] {{$B$}};" + "\\end{tikzpicture}")
    c = raiz(d2)
    return SM("06", f"¿Cuál es la longitud del segmento $\\overline{{AB}}$ (la unidad es un cuadrito)?\\\\{fig}", m(c),
              opc(m(c), (m(dx + dy), "cuenta los cuadritos horizontales y verticales"), (m(d2), "no extrae la raíz"), (m(f"\\sqrt{{{dx + dy}}}"), "no eleva las diferencias")), "M", RP)


def pi_rombo(r, F):
    D, d, l = r.choice([(6, 8, 5), (12, 16, 10), (10, 24, 13), (16, 30, 17), (18, 24, 15)])
    fig = F(tz(["\\draw (0,0) -- (2,1.3) -- (4,0) -- (2,-1.3) -- cycle; \\draw[aux] (0,0) -- (4,0) (2,1.3) -- (2,-1.3);", "\\node[above right] at (3,0.65) {$\\ell$};"], 0.6))
    return SM("06", f"Las diagonales de un rombo miden ${D}$ cm y ${d}$ cm. ¿Cuánto mide su lado $\\ell$?\\\\{fig}", m(f"{l}\\text{{ cm}}"),
              opc(m(f"{l}\\text{{ cm}}"), (m(f"{raiz(D * D + d * d)}\\text{{ cm}}"), "no usa la mitad de las diagonales"), (m(f"{(D + d) // 2}\\text{{ cm}}"), "promedia las diagonales"), (m(f"{4 * l}\\text{{ cm}}"), "calcula el perímetro")), "A", RP)


def tg_lado(r, F):
    ang = r.choice([30, 60])
    hip = r.randint(2, 20) * 2
    op = Q(hip, 2) if ang == 30 else None
    lado = r.choice(["op", "ad"])
    if (ang == 30 and lado == "op") or (ang == 60 and lado == "ad"):
        c = N(Q(hip, 2))
    else:
        c = f"{hip // 2}\\sqrt{{3}}".replace("1\\sqrt", "\\sqrt") if hip // 2 == 1 else f"{hip // 2}\\sqrt{{3}}"
    fig = F(tz(["\\coordinate (A) at (0,0); \\coordinate (B) at (4,0); \\coordinate (C) at (4,2.3);", "\\draw (A) -- (B) -- (C) -- cycle; \\recto{A}{B}{C} \\pic[angx] {angle=B--A--C};",
                "\\node at (0.95,0.25) {$\\theta$}; \\node[above left] at (2,1.15) {$c$}; \\node[right] at (4,1.15) {$x$};" if lado == "op" else "\\node at (0.95,0.25) {$\\theta$}; \\node[above left] at (2,1.15) {$c$}; \\node[below] at (2,0) {$x$};"], 0.75))
    otro = N(Q(hip, 2)) if c != N(Q(hip, 2)) else f"{hip // 2}\\sqrt{{3}}"
    return SM("04", f"En el triángulo rectángulo, $\\theta={ang}^\\circ$ y la hipotenusa mide $c={hip}$ cm. ¿Cuánto mide $x$?\\\\{fig}", m(f"{c}\\text{{ cm}}"),
              opc(m(f"{c}\\text{{ cm}}"), (m(f"{otro}\\text{{ cm}}"), "usa el seno en vez del coseno o al revés"), (m(f"{hip}\\text{{ cm}}"), "da la hipotenusa"), (m(f"{hip * 2}\\text{{ cm}}"), "multiplica en vez de dividir"),
                  (m(f"{hip}\\sqrt{{3}}\\text{{ cm}}"), "no multiplica por $\\frac{1}{2}$")), "M", RP)


def tg_rampa(r, F):
    ang = r.choice([30, 45])
    largo = r.randint(2, 12) * 2
    c = N(Q(largo, 2)) if ang == 30 else f"{largo // 2}\\sqrt{{2}}"
    otros = [f"{largo // 2}\\sqrt{{3}}", f"{largo}", f"{largo // 2}\\sqrt{{2}}" if ang == 30 else N(Q(largo, 2))]
    return SM("07", f"Una rampa de ${largo}$ m de largo forma un ángulo de ${ang}^\\circ$ con el suelo. ¿A qué altura llega su extremo superior?", m(f"{c}\\text{{ m}}"),
              [(m(f"{o}\\text{{ m}}"), "usa una razón trigonométrica equivocada") for o in otros if o != c][:3] if len([o for o in otros if o != c]) >= 3 else
              [(m(f"{o}\\text{{ m}}"), "usa una razón trigonométrica equivocada") for o in otros if o != c] + [(m(f"{largo * 2}\\text{{ m}}"), "multiplica en vez de dividir")], "M", MO)


def tg_angulo(r, F):
    caso = r.choice([("1", 45), ("\\sqrt{3}", 60), ("\\dfrac{\\sqrt{3}}{3}", 30)])
    k = r.randint(2, 9)
    op, ad = {45: (f"{k}", f"{k}"), 60: (f"{k}\\sqrt{{3}}", f"{k}"), 30: (f"{k}", f"{k}\\sqrt{{3}}")}[caso[1]]
    otros = [x for x in (30, 45, 60, 90) if x != caso[1]]
    return SM("05", f"En un triángulo rectángulo, el cateto opuesto al ángulo agudo $\\theta$ mide ${op}$ y el adyacente mide ${ad}$. ¿Cuánto mide $\\theta$?", g(caso[1]),
              [(g(o), "confunde los valores de la tangente de los ángulos notables") for o in otros], "M", RP)


def ci_semicirculo(r, F):
    d = r.randint(2, 12) * 2
    rr = d // 2
    fig = F(tz([f"\\draw (0,0) -- (3,0) arc[start angle=0, end angle=180, radius=1.5] -- cycle; \\node[below] at (1.5,0) {{$d$}};"], 0.8))
    return SM("08", f"Una ventana tiene forma de semicírculo de diámetro $d={d}$ cm. ¿Cuál es su perímetro (arco más diámetro)?\\\\{fig}", m(f"{pis(rr)}+{d}\\text{{ cm}}"),
              opc(m(f"{pis(rr)}+{d}\\text{{ cm}}"), (m(f"{pis(rr)}\\text{{ cm}}"), "olvida el diámetro"), (m(f"{pis(d)}+{d}\\text{{ cm}}"), "usa la circunferencia completa"), (m(f"{pis(Q(rr * rr, 2))}\\text{{ cm}}"), "calcula el área")), "A", MO)


PLANTILLAS["8B-GEO-PIT"] += [pi_cuadrado_diag, pi_no_entero, pi_plano, pi_rombo]
PLANTILLAS["2M-GEO-TRIG"] += [tg_lado, tg_rampa, tg_angulo]
PLANTILLAS["7B-GEO-CIRC"] += [ci_semicirculo]
