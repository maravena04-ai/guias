"""nuevo_8b_oper.py · Contenido nuevo 8B-ALG-OPER: operatoria de expresiones algebraicas (OA 6 de 8° básico).

Etapa 6 de la auditoría (07-12-2026): la casilla «Operatoria de expresiones» de 8° básico no tenía contenido.
OA 6 (Bases Curriculares 2013): mostrar que comprenden la operatoria de expresiones algebraicas representándolas
de manera pictórica y simbólica, relacionándolas con el área de cuadrados, rectángulos y volúmenes de
paralelepípedos, y determinando formas factorizadas.

Las respuestas se calculan aquí con polis.py; todo queda pendiente de la revisión del docente.
Uso: python3 herramientas/fabricas/contenidos_nuevos/nuevo_8b_oper.py   (idempotente)
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nuevos_base import Contenido, marcar_progresion  # noqa: E402
from polis import esc, lin, mono, mul, par, suma, tex  # noqa: E402

COD = "8B-ALG-OPER"
C = Contenido(COD, "contenido/algebra/8B/operatoria", "algebra", semilla=86)
R = C.rnd

SUB = ["Multiplicación de monomios", "Monomio por polinomio", "Multiplicación de binomios",
       "Modelo de área de un producto", "Volumen de paralelepípedos", "Factor común",
       "Factorizar con el modelo de área", "Resolución de problemas"]
X = mono(1, 1)


def nz(a, b):
    v = 0
    while v == 0:
        v = R.randint(a, b)
    return v


def dif(k, nb=5, nm=7):
    return "B" if k < nb else ("M" if k < nb + nm else "A")


# =================================================================== ejercicios
def s1():
    vistos = set()
    k = 0
    while k < 12:
        a, b = nz(2, 9), nz(2, 9)
        if k >= 4:
            a = R.choice([a, -a])
        ex1, ex2 = R.randint(1, 4), R.randint(1, 3)
        ey1, ey2 = (0, 0) if k < 5 else (R.randint(0, 2), R.randint(1, 3))
        if (a, b, ex1, ex2, ey1, ey2) in vistos:
            continue
        vistos.add((a, b, ex1, ex2, ey1, ey2))
        m1, m2 = mono(a, ex1, ey1), mono(b, ex2, ey2)
        p = mul(m1, m2)
        C.ej(1, "practica", dif(k, 5, 7), "Multiplica los monomios: multiplica los coeficientes y suma los exponentes de cada letra.",
             f"${par(m1)}\\cdot {par(m2)}$", f"$\\ro{{{tex(p)}}}$", "Resolver problemas")
        k += 1
    C.ej(1, "numero_que_falta", "M", "Escribe el monomio que falta para que la igualdad sea correcta.",
         "$4x^2\\cdot\\square=20x^5$", "$\\square=\\ro{5x^3}$, porque $4\\cdot5=20$ y $2+3=5$.", "Resolver problemas")
    C.ej(1, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         "Ana escribió $3x^2\\cdot2x^4=6x^8$.", "Error: multiplicó los exponentes. Se suman: $3x^2\\cdot2x^4=\\ro{6x^6}$.", "Argumentar")
    C.ej(1, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         "Luis escribió $5x\\cdot4x=9x^2$.", "Error: sumó los coeficientes. Se multiplican: $5x\\cdot4x=\\ro{20x^2}$.", "Argumentar")
    C.ej(1, "representacion", "M", "Escribe el área del rectángulo como un monomio.",
         "Un rectángulo mide $3x$ cm de largo y $2x$ cm de ancho.", "$A=3x\\cdot2x=\\ro{6x^2}$ cm$^2$.", "Modelar")


def s2():
    k = 0
    vistos = set()
    while k < 12:
        a = nz(2, 6) * (R.choice([1, -1]) if k >= 5 else 1)
        ex = 1 if k < 8 else R.randint(1, 2)
        b, c = nz(1, 9), nz(-9, 9) if k >= 3 else nz(1, 9)
        tres = k >= 9
        d = nz(1, 7)
        poli = suma(mono(b, 1), mono(c)) if not tres else suma(mono(b, 2), mono(c, 1), mono(d))
        if (a, ex, b, c, tres) in vistos:
            continue
        vistos.add((a, ex, b, c, tres))
        m = mono(a, ex)
        p = mul(m, poli)
        C.ej(2, "practica", dif(k, 5, 6), "Aplica la propiedad distributiva: multiplica el monomio por cada término del paréntesis.",
             f"${tex(m)}{par(poli)}$" if not tex(m).startswith("-") else f"${tex(m)}{par(poli)}$",
             f"$\\ro{{{tex(p)}}}$", "Resolver problemas")
        k += 1
    C.ej(2, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         "Pedro escribió $3x(2x+5)=6x^2+5$.", "Error: multiplicó solo el primer término. $3x(2x+5)=\\ro{6x^2+15x}$.", "Argumentar")
    C.ej(2, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         "Sofía escribió $-2x(x-4)=-2x^2-8x$.", "Error de signo: $-2x\\cdot(-4)=+8x$. Lo correcto es $\\ro{-2x^2+8x}$.", "Argumentar")
    C.ej(2, "representacion", "M", "Escribe el área del rectángulo como producto y como polinomio.",
         "Un rectángulo tiene ancho $x$ y largo $x+6$.", "$x(x+6)=\\ro{x^2+6x}$.", "Representar")


def s3():
    k = 0
    vistos = set()
    while k < 13:
        a, b = nz(1, 9), nz(1, 9)
        if k >= 4:
            a, b = R.choice([a, -a]), R.choice([b, -b])
        p1 = 1 if k < 9 else R.randint(2, 3)
        if (a, b, p1) in vistos:
            continue
        vistos.add((a, b, p1))
        f1, f2 = lin(p1, a), lin(1, b)
        p = mul(f1, f2)
        C.ej(3, "practica", dif(k, 5, 6), "Multiplica los binomios: cada término del primero por cada término del segundo; luego reduce.",
             f"${par(f1)}{par(f2)}$", f"$\\ro{{{tex(p)}}}$", "Resolver problemas")
        k += 1
    C.ej(3, "detecta_el_error", "A", "Revisa el cálculo, indica el error y corrígelo.",
         "Javiera escribió $(x+4)(x+3)=x^2+12$.", "Faltan los productos cruzados $3x$ y $4x$: $(x+4)(x+3)=\\ro{x^2+7x+12}$.", "Argumentar")
    C.ej(3, "problema_no_rutinario", "A", "Encuentra los números que faltan y explica cómo los obtuviste.",
         "$(x+\\square)(x+3)=x^2+8x+15$", "El término $8x$ es $(\\square+3)x$, así $\\square=5$; y $5\\cdot3=15$ \\checkmark. Falta el $\\ro{5}$.",
         "Argumentar")


def s4():
    """Modelo de área: rectángulo partido en regiones."""
    for k in range(6):
        a, b = R.randint(1, 7), R.randint(1, 7)
        f1, f2 = lin(1, a), lin(1, b)
        C.ej(4, "representacion", "B" if k < 3 else "M",
             "El rectángulo de lados indicados se divide en un cuadrado y tres rectángulos. Escribe el área de cada parte y el área total.",
             f"Lados ${tex(f1)}$ y ${tex(f2)}$.",
             f"Partes: $x^2$, ${a}x$, ${b}x$ y ${a * b}$. Total: $\\ro{{{tex(mul(f1, f2))}}}$.", "Representar")
    for k in range(3):
        a, b = R.randint(2, 5), R.randint(1, 8)
        C.ej(4, "representacion", "M", "Escribe el área del rectángulo como producto de sus lados y como polinomio.",
             f"Un rectángulo tiene lados ${a}x$ y $x+{b}$.", f"${a}x(x+{b})=\\ro{{{tex(mul(mono(a, 1), lin(1, b)))}}}$.", "Representar")
    for a in (3, 5):
        C.ej(4, "representacion", "B", "Escribe el área del cuadrado como producto y como polinomio.",
             f"Un cuadrado de lado $x+{a}$.", f"$(x+{a})(x+{a})=\\ro{{x^2+{2 * a}x+{a * a}}}$.", "Representar")
    C.ej(4, "representacion", "A", "Un rectángulo se dividió en cuatro partes con áreas $x^2$, $5x$, $2x$ y $10$. Escribe las medidas de sus lados.",
         "Áreas: $x^2$, $5x$, $2x$, $10$.", "Los lados son $\\ro{x+5}$ y $\\ro{x+2}$, porque $(x+5)(x+2)=x^2+7x+10$.", "Representar")
    C.ej(4, "detecta_el_error", "A", "Revisa el razonamiento y corrígelo.",
         "Matías dice que el área de un cuadrado de lado $x+4$ es $x^2+16$.",
         "Olvida los dos rectángulos de área $4x$: $(x+4)^2=\\ro{x^2+8x+16}$.", "Argumentar")


def s5():
    for k in range(5):
        a, b, c = R.randint(2, 6), R.randint(1, 6), R.randint(2, 5)
        v = mul(mono(c), X, lin(1, b))
        C.ej(5, "practica", "B" if k < 3 else "M", "Escribe el volumen del paralelepípedo como producto de sus aristas y como polinomio.",
             f"Aristas: ${c}$, $x$ y $x+{b}$.", f"$V={c}\\cdot x(x+{b})=\\ro{{{tex(v)}}}$.", "Representar")
    for k in range(4):
        a, b = R.randint(1, 4), R.randint(1, 5)
        v = mul(X, lin(1, a), lin(1, b))
        C.ej(5, "practica", "M", "Escribe el volumen del paralelepípedo como polinomio.",
             f"Aristas: $x$, $x+{a}$ y $x+{b}$.", f"$V=x(x+{a})(x+{b})=\\ro{{{tex(v)}}}$.", "Representar")
    for a in (2, 3):
        C.ej(5, "practica", "B", "Escribe el volumen del cubo como monomio.", f"Un cubo de arista ${a}x$.",
             f"$V=({a}x)^3=\\ro{{{a ** 3}x^3}}$.", "Representar")
    C.ej(5, "problema_rutinario", "M", "Calcula el volumen para el valor indicado de $x$.",
         "Una caja tiene aristas $x$, $x+2$ y $3$ (en cm). Calcula su volumen si $x=4$.",
         "$V=3x(x+2)=3x^2+6x$; con $x=4$: $3\\cdot16+24=\\ro{72}$ cm$^3$.", "Resolver problemas")
    C.ej(5, "problema_no_rutinario", "A", "Responde y justifica.",
         "Si se duplica cada arista de un cubo de arista $x$, ¿cuántas veces aumenta su volumen?",
         "$(2x)^3=8x^3$: el volumen aumenta \\ro{$8$ veces}.", "Argumentar")
    C.ej(5, "detecta_el_error", "A", "Revisa el cálculo y corrígelo.",
         "Para una caja de aristas $2$, $x$ y $x+5$, Tomás escribió $V=2x^2+5$.",
         "Debe multiplicar $2x$ por ambos términos: $2x(x+5)=\\ro{2x^2+10x}$.", "Argumentar")


def s6():
    k = 0
    vistos = set()
    while k < 12:
        g = R.randint(2, 6)
        conx = k >= 3
        b, c = R.randint(1, 7), R.randint(1, 7)
        if b % 2 == 0 and c % 2 == 0 or b % 3 == 0 and c % 3 == 0:
            continue
        if (g, conx, b, c) in vistos:
            continue
        vistos.add((g, conx, b, c))
        inner = suma(mono(b, 1), mono(c)) if not conx else suma(mono(b, 1), mono(c))
        fac = mono(g, 1 if conx else 0)
        p = mul(fac, inner)
        C.ej(6, "practica", dif(k, 5, 6), "Factoriza extrayendo el mayor factor común y comprueba multiplicando.",
             f"${tex(p)}$", f"$\\ro{{{tex(fac)}{par(inner)}}}$", "Resolver problemas")
        k += 1
    C.ej(6, "detecta_el_error", "A", "Revisa la factorización y corrígela.",
         "Valentina factorizó $12x^2+8x=4(3x^2+2x)$.", "No está completa: aún hay factor común $x$. Lo correcto es $\\ro{4x(3x+2)}$.", "Argumentar")
    C.ej(6, "practica", "A", "Factoriza extrayendo el mayor factor común.", "$6x^3+9x^2-3x$", "$\\ro{3x(2x^2+3x-1)}$", "Resolver problemas")


def s7():
    pares = [(1, 2), (1, 3), (2, 3), (1, 4), (2, 4), (3, 4), (2, 5), (3, 5), (1, 6), (4, 5), (2, 6), (3, 6)]
    for k, (a, b) in enumerate(pares):
        p = mul(lin(1, a), lin(1, b))
        C.ej(7, "practica", dif(k, 5, 5), "Factoriza el trinomio: busca dos números que multiplicados den el término libre y sumados den el coeficiente de $x$.",
             f"${tex(p)}$", f"$\\ro{{(x+{a})(x+{b})}}$", "Resolver problemas")
    C.ej(7, "representacion", "A", "Escribe las medidas de los lados del rectángulo de área dada y explica cómo las encontraste.",
         "Un rectángulo tiene área $x^2+9x+20$.", "$4\\cdot5=20$ y $4+5=9$: los lados son $\\ro{x+4}$ y $\\ro{x+5}$.", "Representar")
    C.ej(7, "detecta_el_error", "A", "Revisa la factorización y corrígela.",
         "Gabriel factorizó $x^2+7x+12=(x+2)(x+6)$.", "$2\\cdot6=12$, pero $2+6=8\\neq7$. Lo correcto es $\\ro{(x+3)(x+4)}$.", "Argumentar")


PROB = [
    ("B", "El largo de un terreno mide $x+8$ m y el ancho $x$ m. Escribe su área como polinomio.", "$x(x+8)=\\ro{x^2+8x}$ m$^2$."),
    ("B", "Un cuadrado tiene lado $3x$. Escribe su perímetro y su área.", "Perímetro $\\ro{12x}$; área $\\ro{9x^2}$."),
    ("M", "Un rectángulo mide $x+5$ por $x+2$. Escribe su área y calcúlala si $x=3$.", "$x^2+7x+10$; con $x=3$: $9+21+10=\\ro{40}$."),
    ("M", "A un cuadrado de lado $x$ se le agrega una franja de $3$ unidades de ancho a lo largo de un lado. Escribe el área de la nueva figura.",
     "Lados $x$ y $x+3$: $\\ro{x^2+3x}$."),
    ("M", "Una caja sin tapa tiene base cuadrada de lado $x$ y altura $5$. Escribe el volumen.", "$V=5x^2$; \\ro{$5x^2$}."),
    ("M", "Un jardín rectangular de $x$ por $x+4$ metros tiene un camino de $1$ m de ancho alrededor. Escribe el área total del jardín más el camino.",
     "Lados $x+2$ y $x+6$: $\\ro{x^2+8x+12}$."),
    ("A", "El área de un rectángulo es $x^2+11x+28$ y uno de sus lados es $x+4$. ¿Cuánto mide el otro lado?", "$4\\cdot7=28$ y $4+7=11$: el otro lado mide $\\ro{x+7}$."),
    ("A", "¿Cuánto aumenta el área de un cuadrado de lado $x$ si su lado aumenta en $2$?", "$(x+2)^2-x^2=x^2+4x+4-x^2=\\ro{4x+4}$."),
    ("A", "Un patio cuadrado de lado $2x$ tiene una piscina rectangular de $x$ por $3$. Escribe el área del patio que queda sin piscina.",
     "$4x^2-3x$; la respuesta es $\\ro{4x^2-3x}$, que se puede escribir como $x(4x-3)$."),
    ("M", "Una baldosa cuadrada mide $x$ cm de lado. ¿Qué área cubren $12$ baldosas?", "$\\ro{12x^2}$ cm$^2$."),
]


def s8():
    for d, e, s in PROB:
        C.ej(8, "problema_rutinario" if d != "A" else "problema_no_rutinario", d,
             "Plantea la expresión algebraica, simplifícala y responde.", e, s, "Modelar")


for f in (s1, s2, s3, s4, s5, s6, s7, s8):
    f()


# =================================================================== ítems
def items():
    # 1 monomios
    for a, ex1, b, ex2, d in ((3, 2, 4, 3, "B"), (5, 2, 2, 4, "B"), (-2, 3, 6, 2, "M"), (4, 3, -3, 2, "M")):
        m1, m2 = mono(a, ex1), mono(b, ex2)
        C.sm(1, d, f"¿Cuál es el resultado de ${par(m1)}\\cdot {par(m2)}$?", f"${tex(mul(m1, m2))}$",
             [(f"${tex(mono(a * b, ex1 * ex2))}$", "multiplica los exponentes en vez de sumarlos"),
              (f"${tex(mono(a + b, ex1 + ex2))}$", "suma los coeficientes en vez de multiplicarlos"),
              (f"${tex(mono(a * b, max(ex1, ex2)))}$", "conserva solo el exponente mayor")], "Resolver problemas",
             f"Coeficientes: ${a}\\cdot{b}={a * b}$; exponentes: ${ex1}+{ex2}={ex1 + ex2}$.")
    C.sm(1, "M", "¿Cuál es el resultado de $2xy^2\\cdot5x^3y$?", "$10x^4y^3$",
         [("$10x^3y^2$", "multiplica los exponentes de $x$ y de $y$"), ("$7x^4y^3$", "suma los coeficientes"),
          ("$10x^4y^2$", "no suma el exponente de la $y$ del segundo factor")], "Resolver problemas",
         "$2\\cdot5=10$; $x^{1+3}=x^4$; $y^{2+1}=y^3$.")
    C.sm(1, "B", "¿Qué monomio falta en $3x^2\\cdot\\square=15x^6$?", "$5x^4$",
         [("$5x^3$", "divide los exponentes en vez de restarlos"), ("$12x^4$", "resta los coeficientes en vez de dividirlos"),
          ("$5x^8$", "suma los exponentes en vez de restarlos")], "Resolver problemas",
         "$15:3=5$ y $6-2=4$, porque al multiplicar se suman los exponentes: $2+4=6$.")
    # 2 distributiva
    for a, b, c, d in ((3, 2, 5, "B"), (4, 1, -3, "M"), (-2, 3, -5, "M"), (5, 2, 1, "B")):
        m, poli = mono(a, 1), suma(mono(b, 1), mono(c))
        ok = mul(m, poli)
        C.sm(2, d, f"¿Cuál es el resultado de ${tex(m)}{par(poli)}$?", f"${tex(ok)}$",
             [(f"${tex(suma(mono(a * b, 2), mono(c)))}$", "multiplica solo el primer término del paréntesis"),
              (f"${tex(suma(mono(a * b, 1), mono(a * c, 1)))}$", "no suma los exponentes de $x$"),
              (f"${tex(suma(mono(a * b, 2), mono(-a * c, 1)))}$", "se equivoca en el signo del segundo producto")],
             "Resolver problemas", f"${tex(m)}\\cdot {par(mono(b, 1))}={tex(mono(a * b, 2))}$ y ${tex(m)}\\cdot {par(mono(c))}={tex(mono(a * c, 1))}$.")
    C.sm(2, "A", "¿Qué expresión es equivalente a $2x(3x-1)-x(x+4)$?", "$5x^2-6x$",
         [("$5x^2-2x$", "suma $4x$ en vez de restarlo"), ("$7x^2+2x$", "suma los dos productos en vez de restarlos"),
          ("$5x^2-5x$", "no multiplica el $4$ por $x$ correctamente")], "Resolver problemas",
         "$6x^2-2x-(x^2+4x)=6x^2-2x-x^2-4x=5x^2-6x$.")
    # 3 binomios
    for a, b, d in ((3, 5, "B"), (2, 7, "B"), (4, -1, "M"), (-3, -6, "M")):
        f1, f2 = lin(1, a), lin(1, b)
        C.sm(3, d, f"¿Cuál es el resultado de ${par(f1)}{par(f2)}$?", f"${tex(mul(f1, f2))}$",
             [(f"${tex(suma(mono(1, 2), mono(a * b)))}$", "olvida los productos cruzados"),
              (f"${tex(suma(mono(1, 2), mono(a * b, 1), mono(a + b)))}$", "intercambia la suma y el producto de los números"),
              (f"${tex(suma(mono(2, 1), mono(a + b)))}$", "suma en vez de multiplicar")], "Resolver problemas",
             f"$x\\cdot x+{par(mono(b))}x+{par(mono(a))}x+{par(mono(a))}{par(mono(b))}$, que se reduce a ${tex(mul(f1, f2))}$.")
    C.sm(3, "A", "¿Cuál es el resultado de $(2x+3)(x-4)$?", "$2x^2-5x-12$",
         [("$2x^2-12$", "olvida los productos cruzados"), ("$2x^2+5x-12$", "se equivoca en el signo del término en $x$"),
          ("$2x^2-11x-12$", "multiplica $2x$ por $4$ y $3$ por $x$ con signos cambiados")], "Resolver problemas",
         "$2x^2-8x+3x-12=2x^2-5x-12$.")
    # 4 área
    C.sm(4, "B", "Un rectángulo tiene lados $x+4$ y $x+1$. ¿Cuál es su área?", "$x^2+5x+4$",
         [("$x^2+4$", "olvida los rectángulos interiores"), ("$2x+5$", "suma los lados en vez de multiplicarlos"),
          ("$x^2+4x+5$", "intercambia la suma y el producto")], "Representar", "$(x+4)(x+1)=x^2+x+4x+4=x^2+5x+4$.")
    C.sm(4, "M", "Un cuadrado de lado $x+6$ se divide en cuatro partes. ¿Cuál es el área total?", "$x^2+12x+36$",
         [("$x^2+36$", "olvida los dos rectángulos de área $6x$"), ("$x^2+6x+36$", "cuenta un solo rectángulo de área $6x$"),
          ("$4x+24$", "calcula el perímetro")], "Representar", "$x^2+6x+6x+36=x^2+12x+36$.")
    C.sm(4, "M", "Un rectángulo está formado por las partes $x^2$, $3x$, $2x$ y $6$. ¿Cuáles son sus lados?", "$x+3$ y $x+2$",
         [("$x+6$ y $x+1$", "usa $6=6\\cdot1$, pero $6+1\\neq5$"), ("$x+5$ y $x+6$", "toma la suma y el producto como lados"),
          ("$3x$ y $2x$", "toma las áreas de dos partes como lados")], "Representar", "$(x+3)(x+2)=x^2+5x+6$, que es la suma de las cuatro partes.")
    C.sm(4, "A", "El área de un rectángulo de lados $2x$ y $x+5$, ¿en cuánto supera al área de un cuadrado de lado $x$?", "$x^2+10x$",
         [("$x^2+5$", "olvida multiplicar $2x$ por $5$"), ("$2x^2+10x$", "no resta el área del cuadrado"),
          ("$x+5$", "resta los lados en vez de las áreas")], "Resolver problemas", "$2x^2+10x-x^2=x^2+10x$.")
    # 5 volumen
    C.sm(5, "B", "¿Cuál es el volumen de un paralelepípedo de aristas $x$, $x$ y $4$?", "$4x^2$",
         [("$2x+4$", "suma las aristas"), ("$4x$", "multiplica una sola vez por $x$"), ("$x^2+4$", "suma $4$ en vez de multiplicar")],
         "Representar", "$V=x\\cdot x\\cdot4=4x^2$.")
    C.sm(5, "M", "¿Cuál es el volumen de una caja de aristas $3$, $x$ y $x+2$?", "$3x^2+6x$",
         [("$3x^2+2$", "multiplica $3x$ solo por $x$"), ("$3x^2+6$", "multiplica el $2$ solo por $3$"), ("$2x+5$", "suma las aristas")],
         "Representar", "$3x(x+2)=3x^2+6x$.")
    C.sm(5, "M", "¿Cuál es el volumen de un cubo de arista $3x$?", "$27x^3$",
         [("$9x^3$", "eleva solo la $x$ al cubo y el $3$ al cuadrado"), ("$3x^3$", "no eleva el coeficiente"), ("$9x$", "multiplica por $3$ en vez de elevar")],
         "Resolver problemas", "$(3x)^3=3^3x^3=27x^3$.")
    C.sm(5, "A", "¿Cuál es el volumen de una caja de aristas $x$, $x+1$ y $x+3$?", "$x^3+4x^2+3x$",
         [("$x^3+3x$", "olvida los productos cruzados"), ("$x^3+4x^2+3$", "no multiplica el $3$ por $x$"), ("$3x+4$", "suma las aristas")],
         "Resolver problemas", "$(x+1)(x+3)=x^2+4x+3$ y por $x$: $x^3+4x^2+3x$.")
    # 6 factor común
    for g, b, c, d in ((3, 2, 5, "B"), (4, 3, 1, "B"), (5, 2, 3, "M"), (6, 1, 2, "M")):
        p = mul(mono(g, 1), suma(mono(b, 1), mono(c)))
        C.sm(6, d, f"¿Cuál es la factorización completa de ${tex(p)}$?", f"${g}x({tex(suma(mono(b, 1), mono(c)))})$",
             [(f"${g}({tex(suma(mono(b, 2), mono(c, 1)))})$", "no extrae la $x$ común"),
              (f"$x({tex(suma(mono(g * b, 1), mono(g * c)))})$", f"no extrae el factor ${g}$"),
              (f"${g}x({tex(suma(mono(b, 1), mono(g * c)))})$", "no divide el segundo término por el factor común")],
             "Resolver problemas", f"El mayor factor común es ${g}x$; al dividir cada término queda ${tex(suma(mono(b, 1), mono(c)))}$.")
    C.sm(6, "A", "¿Cuál es la factorización completa de $8x^3-12x^2$?", "$4x^2(2x-3)$",
         [("$4x(2x^2-3x)$", "no extrae toda la potencia común de $x$"), ("$2x^2(4x-6)$", "no extrae el mayor factor numérico"),
          ("$4x^2(2x+3)$", "cambia el signo del segundo término")], "Resolver problemas", "El mayor factor común es $4x^2$.")
    # 7 trinomio
    for a, b, d in ((2, 5, "B"), (3, 4, "M"), (1, 8, "M"), (2, 9, "A")):
        p = mul(lin(1, a), lin(1, b))
        s, q = a + b, a * b
        otros = [(u, q // u) for u in range(1, q + 1) if q % u == 0 and u < q // u and u != a and u != min(a, b)]
        mal = otros[0] if otros else (1, q)
        C.sm(7, d, f"¿Cuál es la factorización de ${tex(p)}$?", f"$(x+{a})(x+{b})$",
             [(f"$(x+{mal[0]})(x+{mal[1]})$", f"su producto es ${q}$, pero su suma no es ${s}$"),
              (f"$(x+{s})(x+{q})$", "usa como números el coeficiente de $x$ y el término libre"),
              (f"$(x+{a})(x+{b + 1})$", "se equivoca en uno de los números")], "Resolver problemas",
             f"Se buscan dos números de producto ${q}$ y suma ${s}$: ${a}$ y ${b}$.")
    # 8 problemas
    C.sm(8, "B", "Un terreno mide $x$ m de ancho y $x+10$ m de largo. ¿Qué expresión representa su área?", "$x^2+10x$",
         [("$2x+10$", "suma los lados"), ("$x^2+10$", "multiplica $10$ por $1$ en vez de por $x$"), ("$4x+20$", "calcula el perímetro")],
         "Modelar", "$x(x+10)=x^2+10x$.")
    C.sm(8, "M", "Si el área de un rectángulo es $x^2+8x+15$ y un lado mide $x+3$, ¿cuánto mide el otro?", "$x+5$",
         [("$x+12$", "resta $3$ al $15$"), ("$x+8$", "toma el coeficiente de $x$"), ("$x+15$", "toma el término libre")],
         "Resolver problemas", "$3\\cdot5=15$ y $3+5=8$: el otro lado es $x+5$.")
    C.sm(8, "M", "Un cuadrado de lado $x$ aumenta su lado en $3$. ¿En cuánto aumenta su área?", "$6x+9$",
         [("$9$", "olvida los dos rectángulos de área $3x$"), ("$3x+9$", "cuenta un solo rectángulo"), ("$x^2+6x+9$", "da el área nueva, no el aumento")],
         "Modelar", "$(x+3)^2-x^2=6x+9$.")
    C.sm(8, "A", "¿Cuál es el valor del área de un rectángulo de lados $x+2$ y $x+7$ cuando $x=3$?", "$50$",
         [("$23$", "calcula $x^2+14$ sin los productos cruzados"), ("$20$", "suma los lados en vez de multiplicarlos"), ("$45$", "calcula $x^2+9x+9$")],
         "Resolver problemas", "$(3+2)(3+7)=5\\cdot10=50$.")
    C.sm(8, "A", "Un patio de $3x$ por $2x$ tiene un cantero cuadrado de lado $x$. ¿Qué área queda libre?", "$5x^2$",
         [("$6x^2$", "no resta el cantero"), ("$4x$", "resta los lados en vez de las áreas"), ("$7x^2$", "suma el cantero en vez de restarlo")],
         "Modelar", "$6x^2-x^2=5x^2$.")

    V = [(1, "B", "$x^3\\cdot x^4=x^7$.", True, "Se suman los exponentes."),
         (1, "B", "$2x\\cdot3x=6x$.", False, "$x\\cdot x=x^2$; el resultado es $6x^2$."),
         (2, "B", "$4(x+3)=4x+3$.", False, "El $4$ multiplica también al $3$: $4x+12$."),
         (2, "M", "$-x(x-2)=-x^2+2x$.", True, "$-x\\cdot(-2)=+2x$."),
         (3, "M", "$(x+2)(x+5)=x^2+7x+10$.", True, "$5x+2x=7x$ y $2\\cdot5=10$."),
         (3, "M", "$(x+3)^2=x^2+9$.", False, "Faltan los productos cruzados: $x^2+6x+9$."),
         (4, "M", "El área de un rectángulo de lados $x$ y $x+1$ es mayor que $x^2$ para todo $x$ positivo.", True, "$x^2+x>x^2$ si $x>0$."),
         (4, "B", "Un cuadrado de lado $x+1$ tiene área $x^2+2x+1$.", True, "$(x+1)(x+1)=x^2+x+x+1$."),
         (5, "M", "Si se duplica una sola arista de una caja, su volumen se duplica.", True, "Se multiplica por $2$ uno de los factores."),
         (5, "A", "Un cubo de arista $2x$ tiene volumen $6x^3$.", False, "$(2x)^3=8x^3$."),
         (6, "B", "$6x+9=3(2x+3)$.", True, "$3\\cdot2x=6x$ y $3\\cdot3=9$."),
         (6, "M", "La factorización completa de $10x^2+5x$ es $5(2x^2+x)$.", False, "Falta extraer $x$: $5x(2x+1)$."),
         (7, "M", "$x^2+5x+6=(x+1)(x+6)$.", False, "$1+6=7\\neq5$; es $(x+2)(x+3)$."),
         (7, "M", "$x^2+10x+21=(x+3)(x+7)$.", True, "$3\\cdot7=21$ y $3+7=10$."),
         (8, "A", "Si el lado de un cuadrado aumenta en $1$, su área aumenta en $1$.", False, "Aumenta en $2x+1$."),
         (8, "M", "El perímetro de un rectángulo de lados $x$ y $x+4$ es $4x+8$.", True, "$2x+2(x+4)=4x+8$.")]
    for s, d, e, v, j in V:
        C.vf(s, d, e, v, j, "Argumentar")
    C.tp(1, "B", "Relaciona cada producto con su resultado.",
         [("$3x\\cdot4x$", "$12x^2$"), ("$2x^2\\cdot5x$", "$10x^3$"), ("$x^3\\cdot6x^2$", "$6x^5$"), ("$-x\\cdot7x$", "$-7x^2$")], ["$7x^2$"])
    C.tp(3, "M", "Relaciona cada producto con su desarrollo.",
         [("$(x+1)(x+4)$", "$x^2+5x+4$"), ("$(x+2)(x+2)$", "$x^2+4x+4$"), ("$(x-1)(x+4)$", "$x^2+3x-4$"), ("$(x+2)(x+3)$", "$x^2+5x+6$")],
         ["$x^2+4$"], "Resolver problemas")
    C.tp(6, "M", "Relaciona cada expresión con su factorización.",
         [("$4x+8$", "$4(x+2)$"), ("$x^2+3x$", "$x(x+3)$"), ("$6x^2+3x$", "$3x(2x+1)$"), ("$5x^2-10x$", "$5x(x-2)$")], ["$2(2x+4)$"],
         "Resolver problemas")
    C.tp(7, "A", "Relaciona cada trinomio con su factorización.",
         [("$x^2+7x+12$", "$(x+3)(x+4)$"), ("$x^2+8x+12$", "$(x+2)(x+6)$"), ("$x^2+13x+12$", "$(x+1)(x+12)$"), ("$x^2+7x+10$", "$(x+2)(x+5)$")],
         ["$(x+1)(x+6)$"], "Resolver problemas")


items()


# =================================================================== teoría
def lista_de(sub, n=8):
    L = [e for e in C.ejercicios if e["subtema"] == f"{COD}-{sub:02d}"][:n]
    return [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in L]


def bloque(n, explicacion, definicion, concepto, lectura, importante, observacion, ejemplos, instr, recuadro=None, tipo=None):
    b = {"subtema": f"{COD}-{n:02d}", "titulo": SUB[n - 1], "explicacion": explicacion, "definicion": definicion,
         "recordemos": "", "recuadro": recuadro, "importante": importante, "observacion": observacion, "ejemplos": ejemplos,
         "ilustracion": "", "ejercicios": {"instruccion": instr, "columnas": 2 if n < 8 else 1, "numeracion": "arabic",
                                           "lista": lista_de(n, 8 if n < 8 else 6)}, "figuras": []}
    if definicion:
        b["_d_concepto"], b["_d_lectura"] = concepto, lectura
    if tipo:
        b["tipo"], b["explicacion_estandar"] = tipo, True
    return b


BLOQUES = [
    bloque(1, "Para multiplicar monomios se multiplican los \\textbf{coeficientes} y se \\textbf{suman los exponentes} de las letras iguales, "
              "porque $x^m$ significa multiplicar $x$ por sí mismo $m$ veces.",
           "ax^m\\cdot bx^n=(a\\cdot b)\\,x^{m+n}", "El producto de dos monomios tiene como coeficiente el producto de los coeficientes y como exponente la suma de los exponentes.",
           ["$a$ y $b$ son los coeficientes.", "$m$ y $n$ son los exponentes de $x$."],
           ["Los exponentes se \\emph{suman}, no se multiplican: $x^2\\cdot x^3=x^5$."], ["Una letra sin exponente tiene exponente $1$: $x=x^1$."],
           [{"enunciado": "$3x^2\\cdot4x^3$", "resolucion": "$\\ro{12x^5}$"}, {"enunciado": "$-2x\\cdot5x^2$", "resolucion": "$\\ro{-10x^3}$"},
            {"enunciado": "$2xy\\cdot3x^2y$", "resolucion": "$\\ro{6x^3y^2}$"}], "Multiplica los monomios."),
    bloque(2, "Para multiplicar un monomio por un polinomio se usa la \\textbf{propiedad distributiva}: el monomio multiplica a "
              "\\emph{cada} término del polinomio, cuidando los signos.",
           "a(b+c)=ab+ac", "La propiedad distributiva dice que multiplicar por una suma es lo mismo que multiplicar por cada sumando y sumar los resultados.",
           ["$a$ es el monomio que multiplica.", "$b$ y $c$ son los términos del paréntesis."],
           ["Hay que multiplicar \\emph{todos} los términos del paréntesis."], ["Un signo menos delante cambia el signo de cada término: $-2(x-3)=-2x+6$."],
           [{"enunciado": "$3x(2x+5)$", "resolucion": "$\\ro{6x^2+15x}$"}, {"enunciado": "$-4x(x-2)$", "resolucion": "$\\ro{-4x^2+8x}$"}],
           "Aplica la propiedad distributiva."),
    bloque(3, "Para multiplicar dos binomios se multiplica \\textbf{cada término del primero por cada término del segundo} y luego se "
              "reducen los términos semejantes. Son cuatro productos.",
           "(x+a)(x+b)=x^2+(a+b)x+ab", "El producto de dos binomios con un término común $x$ da un trinomio: $x^2$, más la suma de los números por $x$, más su producto.",
           ["$a$ y $b$ son los números de cada binomio.", "$a+b$ acompaña a $x$; $ab$ es el término libre."],
           ["No olvides los productos cruzados: $(x+3)^2\\neq x^2+9$."], [],
           [{"enunciado": "$(x+2)(x+5)$", "resolucion": "$x^2+5x+2x+10=\\ro{x^2+7x+10}$"},
            {"enunciado": "$(x-3)(x+4)$", "resolucion": "$x^2+4x-3x-12=\\ro{x^2+x-12}$"}], "Multiplica los binomios y reduce."),
    bloque(4, "Un producto de binomios se puede dibujar como un \\textbf{rectángulo}: sus lados son los factores y su área, el producto. "
              "Si los lados son $x+a$ y $x+b$, el rectángulo se divide en un cuadrado $x^2$, dos rectángulos $ax$ y $bx$, y un rectángulo $ab$.",
           "\\text{Área}=(x+a)(x+b)=x^2+ax+bx+ab", "El área de un rectángulo es la suma de las áreas de las partes en que se divide.",
           ["$x+a$ y $x+b$ son los lados.", "$x^2$, $ax$, $bx$ y $ab$ son las áreas de las cuatro partes."],
           ["El modelo de área muestra por qué aparecen los productos cruzados."], ["Un cuadrado de lado $x+a$ tiene dos rectángulos iguales de área $ax$."],
           [{"enunciado": "Rectángulo de lados $x+3$ y $x+2$.", "resolucion": "$x^2+3x+2x+6=\\ro{x^2+5x+6}$"},
            {"enunciado": "Cuadrado de lado $x+4$.", "resolucion": "$\\ro{x^2+8x+16}$"}], "Escribe el área de cada parte y el área total."),
    bloque(5, "El volumen de un paralelepípedo (una caja) es el producto de sus tres aristas: largo, ancho y alto. Si las aristas son "
              "expresiones algebraicas, el volumen se obtiene multiplicándolas.",
           "V=\\text{largo}\\cdot\\text{ancho}\\cdot\\text{alto}", "El volumen de un paralelepípedo es el producto de sus tres aristas.",
           ["largo, ancho y alto son las tres aristas."], ["Un cubo de arista $a$ tiene volumen $a^3$: $(2x)^3=8x^3$."], [],
           [{"enunciado": "Aristas $2$, $x$ y $x+3$.", "resolucion": "$2x(x+3)=\\ro{2x^2+6x}$"},
            {"enunciado": "Aristas $x$, $x+1$ y $x+2$.", "resolucion": "$x(x^2+3x+2)=\\ro{x^3+3x^2+2x}$"}], "Escribe el volumen como polinomio."),
    bloque(6, "\\textbf{Factorizar} es escribir una expresión como un producto. Cuando todos los términos comparten un factor, se "
              "extrae el \\textbf{mayor factor común} y se divide cada término por él. Es la propiedad distributiva al revés.",
           "ab+ac=a(b+c)", "Factorizar por factor común es escribir una suma como el producto del factor común por lo que queda.",
           ["$a$ es el factor que se repite en ambos términos.", "$b+c$ es lo que queda al dividir por $a$."],
           ["Extrae el \\emph{mayor} factor común: $12x^2+8x=4x(3x+2)$, no $4(3x^2+2x)$."], ["Comprueba multiplicando: debe resultar la expresión original."],
           [{"enunciado": "$6x+15$", "resolucion": "$\\ro{3(2x+5)}$"}, {"enunciado": "$10x^2-4x$", "resolucion": "$\\ro{2x(5x-2)}$"}],
           "Factoriza extrayendo el mayor factor común."),
    bloque(7, "Un trinomio $x^2+sx+p$ se puede factorizar si se encuentran dos números cuyo \\textbf{producto} es $p$ y cuya "
              "\\textbf{suma} es $s$. En el modelo de área, esos números son las medidas que se agregan a $x$ en cada lado del rectángulo.",
           "x^2+(a+b)x+ab=(x+a)(x+b)", "Un trinomio de la forma $x^2+sx+p$ se factoriza buscando dos números de suma $s$ y producto $p$.",
           ["$a+b$ es el coeficiente de $x$.", "$ab$ es el término libre."],
           ["Primero busca los pares con el producto correcto y luego revisa la suma."], [],
           [{"enunciado": "$x^2+7x+12$", "resolucion": "$3\\cdot4=12$, $3+4=7$: $\\ro{(x+3)(x+4)}$"},
            {"enunciado": "$x^2+6x+5$", "resolucion": "$1\\cdot5=5$, $1+5=6$: $\\ro{(x+1)(x+5)}$"}], "Factoriza cada trinomio."),
    bloque(8, "Para resolver problemas con expresiones algebraicas se representa la situación (un rectángulo, una caja, una figura "
              "compuesta), se escribe la expresión y se simplifica.", "", "", None, [], [],
           [{"enunciado": "Un terreno mide $x$ por $x+6$ m. Escribe su área y calcúlala si $x=4$.", "resolucion": "$x^2+6x$; con $x=4$: \\ro{$40$ m$^2$}.",
             "pasos": ["Lados $x$ y $x+6$.", "$A=x(x+6)$.", "$A=x^2+6x$.", "Con $x=4$: $16+24=40$ m$^2$."]}],
           "Plantea la expresión y responde.", tipo="problemas",
           recuadro={"titulo": "Pasos para resolver un problema:",
                     "contenido": "\\text{1) Dibuja o representa la situación.}\\\\\\text{2) Escribe la expresión.}\\\\"
                                  "\\text{3) Simplifica.}\\\\\\text{4) Responde en el contexto.}",
                     "_concepto": "Resolver un problema con expresiones algebraicas es representar la situación, escribir la expresión y simplificarla."}),
]
BLOQUES[7]["ejemplos"].append({"enunciado": "El área de un rectángulo es $x^2+5x+6$ y un lado mide $x+2$. ¿Cuánto mide el otro?",
                               "resolucion": "$(x+2)(x+3)=x^2+5x+6$: mide \\ro{$x+3$}."})

FICHA = {"numero": 1, "titulo": "Operatoria de expresiones algebraicas",
         "oa": {"numero": "6", "texto": "Mostrar que comprenden la operatoria de expresiones algebraicas: representándolas de manera pictórica y simbólica; "
                                        "relacionándolas con el área de cuadrados, rectángulos y volúmenes de paralelepípedos; determinando formas factorizadas."},
         "objetivo": "Multiplicar expresiones algebraicas, relacionarlas con áreas y volúmenes, y factorizar expresiones simples.",
         "indicadores": ["Multiplican monomios y aplican la propiedad distributiva.", "Multiplican binomios y lo representan con el modelo de área.",
                         "Expresan el volumen de paralelepípedos con expresiones algebraicas.", "Factorizan por factor común y trinomios simples.",
                         "Resuelven problemas geométricos con expresiones algebraicas."],
         "definicion": "\\textbf{Multiplicar} expresiones es aplicar la propiedad distributiva; \\textbf{factorizar} es el proceso inverso: escribir una expresión como producto.",
         "ejemplo": "$x(x+3)=x^2+3x$ y, al revés, $x^2+3x=x(x+3)$.", "figuras": []}


def amp(n, objetivo, explicacion, titulo, formula, concepto, lectura, pasos, ejemplos, error, consejo):
    return {"subtema": f"{COD}-{n:02d}", "objetivo": objetivo, "explicacion": explicacion,
            "definiciones": [{"titulo": titulo, "contenido": formula, "_concepto": concepto, "_lectura": lectura}] if formula else [],
            "pasos": pasos, "ejemplos": ejemplos, "error_frecuente": error, "consejo": consejo}


AMPLIADA = [
    amp(1, "Multiplicar monomios.", ["Un monomio es un número por letras con exponentes naturales, como $3x^2$.",
                                     "Al multiplicar, los números se multiplican y, como $x^2\\cdot x^3=(x\\cdot x)(x\\cdot x\\cdot x)=x^5$, los exponentes se suman."],
        "Producto de monomios", "ax^m\\cdot bx^n=ab\\,x^{m+n}", "Multiplicar monomios es multiplicar coeficientes y sumar exponentes.",
        ["$a$, $b$: coeficientes.", "$m$, $n$: exponentes."], ["Multiplica los coeficientes.", "Suma los exponentes de cada letra."],
        [{"enunciado": "$5x^3\\cdot2x$", "pasos": ["$5\\cdot2=10$.", "$3+1=4$."], "resultado": "$\\ro{10x^4}$"}],
        "Multiplicar los exponentes.", "Escribe la potencia como multiplicación repetida si dudas."),
    amp(2, "Multiplicar un monomio por un polinomio.", ["La propiedad distributiva reparte la multiplicación sobre cada término de una suma.",
                                                         "Con signos negativos se usa la regla de los signos en cada producto."],
        "Propiedad distributiva", "a(b+c)=ab+ac", "La propiedad distributiva reparte el factor sobre cada término.",
        ["$a$: factor que multiplica.", "$b$, $c$: términos del paréntesis."], ["Multiplica el monomio por el primer término.", "Multiplícalo por el segundo.", "Escribe la suma."],
        [{"enunciado": "$2x(3x-4)$", "pasos": ["$2x\\cdot3x=6x^2$.", "$2x\\cdot(-4)=-8x$."], "resultado": "$\\ro{6x^2-8x}$"}],
        "Multiplicar solo el primer término.", "Dibuja flechas desde el monomio a cada término."),
    amp(3, "Multiplicar dos binomios.", ["Se multiplica cada término del primer binomio por cada término del segundo: cuatro productos.",
                                          "Después se reducen los términos semejantes, que suelen ser los dos términos con $x$."],
        "Producto de binomios", "(x+a)(x+b)=x^2+(a+b)x+ab", "Al multiplicar dos binomios resulta un trinomio.",
        ["$a$, $b$: números de cada binomio."], ["Haz los cuatro productos.", "Reduce los términos semejantes."],
        [{"enunciado": "$(x+4)(x-1)$", "pasos": ["$x^2-x+4x-4$.", "$-x+4x=3x$."], "resultado": "$\\ro{x^2+3x-4}$"}],
        "Olvidar los productos cruzados.", "Cuenta: deben ser cuatro productos antes de reducir."),
    amp(4, "Representar productos con el modelo de área.", ["El área de un rectángulo es largo por ancho. Si los lados son sumas, el rectángulo se divide en partes.",
                                                             "La suma de las áreas de las partes es el producto desarrollado."],
        "Modelo de área", "(x+a)(x+b)=x^2+ax+bx+ab", "El área total es la suma de las áreas de las partes del rectángulo.",
        ["$x^2$: cuadrado.", "$ax$, $bx$: rectángulos.", "$ab$: rectángulo pequeño."], ["Dibuja el rectángulo y divide cada lado.", "Calcula el área de cada parte.", "Suma."],
        [{"enunciado": "Lados $x+5$ y $x+1$.", "pasos": ["Partes: $x^2$, $5x$, $x$, $5$."], "resultado": "$\\ro{x^2+6x+5}$"}],
        "Olvidar alguna de las cuatro partes.", "Haz el dibujo: se ven las cuatro partes."),
    amp(5, "Expresar el volumen de paralelepípedos.", ["El volumen de una caja es el producto de sus tres aristas.",
                                                        "Se multiplica primero dos aristas y luego el resultado por la tercera."],
        "Volumen", "V=\\text{largo}\\cdot\\text{ancho}\\cdot\\text{alto}", "El volumen es el producto de las tres aristas.",
        ["largo, ancho, alto: aristas."], ["Multiplica dos aristas.", "Multiplica por la tercera."],
        [{"enunciado": "Aristas $3$, $x$, $x+4$.", "pasos": ["$3\\cdot x=3x$.", "$3x(x+4)=3x^2+12x$."], "resultado": "$\\ro{3x^2+12x}$"}],
        "Sumar las aristas.", "El volumen se mide en unidades cúbicas."),
    amp(6, "Factorizar por factor común.", ["Factorizar es lo contrario de multiplicar: se pasa de una suma a un producto.",
                                             "Se busca el mayor número que divide a todos los coeficientes y la menor potencia de cada letra común."],
        "Factor común", "ab+ac=a(b+c)", "Factorizar por factor común es extraer lo que se repite en cada término.",
        ["$a$: factor común.", "$b+c$: lo que queda."], ["Busca el mayor factor común.", "Divide cada término por él.", "Comprueba multiplicando."],
        [{"enunciado": "$15x^2+10x$", "pasos": ["Factor común: $5x$.", "$15x^2:5x=3x$; $10x:5x=2$."], "resultado": "$\\ro{5x(3x+2)}$"}],
        "Dejar la factorización incompleta.", "Revisa si dentro del paréntesis aún hay algo común."),
    amp(7, "Factorizar trinomios con el modelo de área.", ["Si $x^2+sx+p$ es el área de un rectángulo, sus lados son $x+a$ y $x+b$ con $a+b=s$ y $ab=p$.",
                                                            "Se buscan los pares de números cuyo producto es $p$ y se elige el que tiene suma $s$."],
        "Trinomio", "x^2+(a+b)x+ab=(x+a)(x+b)", "Factorizar un trinomio es encontrar los lados del rectángulo cuya área es el trinomio.",
        ["$a+b$: coeficiente de $x$.", "$ab$: término libre."], ["Lista los pares de producto $p$.", "Elige el de suma $s$.", "Escribe el producto."],
        [{"enunciado": "$x^2+9x+18$", "pasos": ["Pares de producto $18$: $1\\cdot18$, $2\\cdot9$, $3\\cdot6$.", "$3+6=9$."], "resultado": "$\\ro{(x+3)(x+6)}$"}],
        "Elegir un par con el producto correcto pero la suma equivocada.", "Revisa siempre las dos condiciones."),
    amp(8, "Resolver problemas con expresiones algebraicas.", ["Muchas situaciones geométricas se describen con expresiones: el área de un terreno, el volumen de una caja.",
                                                                "Una vez escrita la expresión, se puede calcular para un valor de $x$."],
        "", "", "", [], ["Representa la situación.", "Escribe la expresión.", "Simplifica.", "Responde."],
        [{"enunciado": "Un cuadrado de lado $x$ aumenta su lado en $2$. ¿Cuánto aumenta su área?", "pasos": ["$(x+2)^2=x^2+4x+4$.", "Se resta $x^2$."], "resultado": "$\\ro{4x+4}$"}],
        "Dar el área nueva cuando se pide el aumento.", "Relee la pregunta antes de responder."),
]

C.lecturas_de(BLOQUES, AMPLIADA)

CATALOGO = {"id": COD, "nivel": "8B", "eje": "ALG", "linea": "lenguaje_y_expresiones_algebraicas", "fase": "P",
            "titulo": "Operatoria de expresiones algebraicas", "oa_numero": "OA 6",
            "oa_oficial": "OA 6: Mostrar que comprenden la operatoria de expresiones algebraicas: representándolas de manera pictórica y simbólica; "
                          "relacionándolas con el área de cuadrados, rectángulos y volúmenes de paralelepípedos; determinando formas factorizadas.",
            "oa_resumen": "Multiplicación de expresiones, modelo de área y volumen, factorización simple.", "oa_verificado": True,
            "oa_nota": "OA 6 de 8° básico contrastado con el Programa de Estudio (curriculumnacional.cl).",
            "prerrequisitos": ["7B-ALG-EXPR"], "continua_en": ["1M-ALG-PNOT", "1M-ALG-FACT"], "estado": "migrado",
            "carpeta": "contenido/algebra/8B/operatoria",
            "subtemas": [{"id": f"{COD}-{k:02d}", "nombre": SUB[k - 1]} for k in range(1, 9)]}
BANCO = {"titulo": "Operatoria de expresiones algebraicas", "tema_corto": "Operatoria algebraica (8° básico)",
         "subtitulo": "Productos de monomios y binomios, modelo de área y volumen, factorización", "oa": "OA 6",
         "secciones": [{"n": k, "titulo": SUB[k - 1], "instruccion": "", "columnas": 2 if k < 8 else 1, "columnas_solucion": 2 if k < 8 else 1,
                        "nota": "", "subtema": f"{COD}-{k:02d}", "actividad": "practica"} for k in range(1, 9)]}

if __name__ == "__main__":
    C.guardar(CATALOGO, FICHA, BLOQUES, AMPLIADA, BANCO, "algebra", despues_de="8B-ALG-INEC")
    marcar_progresion("lenguaje_y_expresiones_algebraicas", "8B")
