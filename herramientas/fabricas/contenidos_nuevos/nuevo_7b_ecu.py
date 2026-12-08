"""nuevo_7b_ecu.py · Contenido nuevo 7B-ALG-ECU: ecuaciones e inecuaciones lineales (OA 9 de 7° básico).

Etapa 6 de la auditoría (07-12-2026): la progresión tenía la casilla «Ecuaciones e inecuaciones lineales simples
con coeficientes naturales» de 7° básico sin contenido. OA 9 (Bases Curriculares 2013, Programa de Estudio):
modelar y resolver problemas que involucran ecuaciones e inecuaciones lineales de la forma ax = b, x/a = b,
ax < b, ax > b, x/a < b, x/a > b. Se agrega ax + b = c, que trabajan los textos escolares del nivel.

Las respuestas se calculan aquí; todo queda pendiente de la revisión del docente.
Uso: python3 herramientas/fabricas/contenidos_nuevos/nuevo_7b_ecu.py   (regenera el contenido completo; es idempotente)
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nuevos_base import Contenido, frac, marcar_progresion, num  # noqa: E402

COD = "7B-ALG-ECU"
C = Contenido(COD, "contenido/algebra/7B/ecuaciones", "algebra", semilla=79)
R = C.rnd

SUB = ["Igualdad, ecuación y solución", "Ecuaciones de la forma $ax=b$", "Ecuaciones de la forma $\\dfrac{x}{a}=b$",
       "Ecuaciones de la forma $ax+b=c$", "Desigualdades e inecuaciones", "Inecuaciones de la forma $ax<b$ y $ax>b$",
       "Inecuaciones de la forma $\\dfrac{x}{a}<b$ y su representación", "Modelar con ecuaciones e inecuaciones",
       "Resolución de problemas"]


def fr(q):
    return frac(q.numerator, q.denominator) if isinstance(q, F) else str(q)


def sim(op):
    return {"<": "<", ">": ">", "<=": "\\leq", ">=": "\\geq"}[op]


def recta_txt(v, op):
    """Descripción de la solución de x op v en la recta numérica."""
    abierto = op in ("<", ">")
    lado = "izquierda" if op in ("<", "<=") else "derecha"
    return (f"círculo {'abierto' if abierto else 'cerrado'} en ${fr(v)}$ y flecha hacia la {lado}")


# =================================================================== ejercicios
def s1():
    """Igualdad, ecuación y solución."""
    usados = set()
    for k in range(7):  # verificar si un número es solución
        a, x0, b = R.randint(2, 9), R.randint(2, 9), R.randint(1, 15)
        c = a * x0 + b
        prueba = x0 if k % 2 == 0 else x0 + R.choice([-1, 1])
        if (a, b, prueba) in usados:
            continue
        usados.add((a, b, prueba))
        val = a * prueba + b
        si = val == c
        C.ej(1, "practica", "B" if k < 4 else "M", "Reemplaza el valor indicado en la ecuación y decide si es solución; muestra el cálculo.",
             f"${a}x+{b}={c}$, con $x={prueba}$",
             f"${a}\\cdot{prueba}+{b}={val}$" + (f" $={c}$: \\ro{{sí es solución}}." if si else f" $\\neq {c}$: \\ro{{no es solución}}."),
             "Resolver problemas")
    for k in range(4):  # elegir la solución de una lista
        a, x0, b = R.randint(2, 6), R.randint(3, 9), R.randint(2, 12)
        c = a * x0 + b
        lista = sorted({x0, x0 + 1, x0 - 1, x0 + 2})
        C.ej(1, "practica", "M", "Prueba cada número de la lista en la ecuación y escribe cuál es la solución.",
             f"${a}x+{b}={c}$; números: " + ", ".join(f"${v}$" for v in lista),
             f"Solo con $x={x0}$ se cumple: ${a}\\cdot{x0}+{b}={c}$. La solución es $\\ro{{x={x0}}}$.", "Resolver problemas")
    for k in range(3):  # balanza
        n, p, m = R.randint(2, 5), R.randint(2, 8), R.randint(1, 6)
        total = n * p + m
        C.ej(1, "representacion", "M", "Escribe la ecuación que representa la balanza en equilibrio y encuentra la masa de cada caja.",
             f"En un platillo hay ${n}$ cajas iguales de masa $x$ kg y una pesa de ${m}$ kg; en el otro, ${total}$ kg.",
             f"${n}x+{m}={total}$; $\\ {n}x={total - m}$; $\\ x=\\ro{{{p}}}$ kg.", "Modelar")
    for k in range(2):  # detecta el error
        a, x0, b = R.randint(3, 7), R.randint(2, 6), R.randint(2, 9)
        c = a * x0 + b
        falso = x0 + 1
        C.ej(1, "detecta_el_error", "A", "Revisa la afirmación del estudiante, explica si es correcta y corrígela si no lo es.",
             f"Tomás dice que $x={falso}$ es solución de ${a}x+{b}={c}$ porque ${falso}$ está cerca del resultado.",
             f"Es incorrecta: ${a}\\cdot{falso}+{b}={a * falso + b}\\neq{c}$. Hay que comprobar la igualdad exacta: con "
             f"$x={x0}$ se obtiene ${a}\\cdot{x0}+{b}={c}$, así que la solución es $\\ro{{x={x0}}}$.", "Argumentar")


def s2():
    """ax = b."""
    vistos = set()
    while len([e for e in C.ejercicios if e["subtema"] == f"{COD}-02"]) < 10:
        a, x0 = R.randint(2, 12), R.randint(2, 15)
        if (a, x0) in vistos:
            continue
        vistos.add((a, x0))
        b = a * x0
        d = "B" if a <= 9 and x0 <= 10 else "M"
        C.ej(2, "practica", d, "Resuelve la ecuación dividiendo ambos lados por el coeficiente de $x$ y escribe el valor de $x$.",
             f"${a}x={b}$", f"${a}x={b}\\ \\Rightarrow\\ x={b}:{a}=\\ro{{{x0}}}$", "Resolver problemas")
    for a, b in ((4, 10), (6, 9), (8, 12), (5, 8)):  # solución fraccionaria
        q = F(b, a)
        C.ej(2, "practica", "M", "Resuelve la ecuación y escribe el valor de $x$ como fracción irreductible o número mixto.",
             f"${a}x={b}$", f"$x=\\dfrac{{{b}}}{{{a}}}=\\ro{{{fr(q)}}}$", "Resolver problemas")
    for a, x0 in ((3, 14), (7, 8)):  # número que falta
        C.ej(2, "numero_que_falta", "M", "Escribe el número que falta para que la ecuación tenga la solución indicada.",
             f"$\\square\\cdot x={a * x0}$ tiene solución $x={x0}$.",
             f"$\\square={a * x0}:{x0}=\\ro{{{a}}}$.", "Resolver problemas")
    for a, b in ((5, 35), (9, 54)):
        C.ej(2, "detecta_el_error", "A", "Revisa el procedimiento, indica el error y resuelve correctamente.",
             f"Para resolver ${a}x={b}$, Camila restó ${a}$ a ambos lados y obtuvo $x={b - a}$.",
             f"Error: ${a}x$ significa ${a}$ \\emph{{por}} $x$; la operación inversa de multiplicar es dividir, no restar. "
             f"$x={b}:{a}=\\ro{{{b // a}}}$. Comprobación: ${a}\\cdot{b // a}={b}$ \\checkmark", "Argumentar")
    C.ej(2, "problema_no_rutinario", "A", "Encuentra todos los valores naturales pedidos y explica cómo los obtuviste.",
         "¿Para qué valores naturales de $a$ la ecuación $ax=24$ tiene como solución un número natural?",
         "La solución es $x=\\dfrac{24}{a}$; es natural cuando $a$ divide a $24$: $a\\in\\{\\ro{1,2,3,4,6,8,12,24}\\}$.",
         "Argumentar")


def s3():
    """x / a = b."""
    vistos = set()
    while len([e for e in C.ejercicios if e["subtema"] == f"{COD}-03"]) < 9:
        a, b = R.randint(2, 9), R.randint(2, 15)
        if (a, b) in vistos:
            continue
        vistos.add((a, b))
        d = "B" if a * b <= 70 else "M"
        C.ej(3, "practica", d, "Resuelve la ecuación multiplicando ambos lados por el divisor y escribe el valor de $x$.",
             f"$\\dfrac{{x}}{{{a}}}={b}$", f"$x={b}\\cdot{a}=\\ro{{{a * b}}}$", "Resolver problemas")
    for a, b in ((4, 3), (6, 5)):  # x/a = b con b/c... fracción en el lado derecho
        C.ej(3, "practica", "M", "Resuelve la ecuación y escribe el valor de $x$ como fracción irreductible o número natural.",
             f"$\\dfrac{{x}}{{{a}}}=\\dfrac{{{b}}}{{2}}$", f"$x=\\dfrac{{{b}}}{{2}}\\cdot{a}=\\ro{{{fr(F(a * b, 2))}}}$", "Resolver problemas")
    for a, b in ((3, 7), (5, 12)):
        C.ej(3, "detecta_el_error", "A", "Revisa el procedimiento, indica el error y resuelve correctamente.",
             f"Para resolver $\\dfrac{{x}}{{{a}}}={b}$, Diego dividió ${b}$ por ${a}$.",
             f"Error: $x$ está dividido por ${a}$; para despejarlo se multiplica por ${a}$: $x={b}\\cdot{a}=\\ro{{{a * b}}}$. "
             f"Comprobación: $\\dfrac{{{a * b}}}{{{a}}}={b}$ \\checkmark", "Argumentar")
    for a, b in ((4, 9), (8, 6)):
        C.ej(3, "calculo_mental", "B", "Calcula mentalmente el valor de $x$ y escríbelo.",
             f"$\\dfrac{{x}}{{{a}}}={b}$", f"$x=\\ro{{{a * b}}}$", "Resolver problemas")
    C.ej(3, "problema_rutinario", "M", "Plantea una ecuación de la forma $\\dfrac{x}{a}=b$, resuélvela y responde con una oración.",
         "Una cinta se corta en $6$ trozos iguales de $15$ cm. ¿Cuánto medía la cinta?",
         "$\\dfrac{x}{6}=15\\ \\Rightarrow\\ x=15\\cdot6=90$. La cinta medía \\ro{$90$ cm}.", "Modelar")


def s4():
    """ax + b = c."""
    vistos = set()
    while len([e for e in C.ejercicios if e["subtema"] == f"{COD}-04"]) < 10:
        a, x0, b = R.randint(2, 9), R.randint(1, 12), R.randint(1, 20)
        if (a, x0, b) in vistos:
            continue
        vistos.add((a, x0, b))
        c = a * x0 + b
        d = "B" if c <= 60 else "M"
        C.ej(4, "practica", d, "Resuelve la ecuación: primero resta el término independiente y luego divide; escribe el valor de $x$.",
             f"${a}x+{b}={c}$", f"${a}x={c}-{b}={c - b}\\ \\Rightarrow\\ x={c - b}:{a}=\\ro{{{x0}}}$", "Resolver problemas")
    for a, x0, b in ((3, 5, 4), (6, 7, 9)):  # ax - b = c
        c = a * x0 - b
        C.ej(4, "practica", "M", "Resuelve la ecuación: primero suma el número que se resta y luego divide; escribe el valor de $x$.",
             f"${a}x-{b}={c}$", f"${a}x={c}+{b}={c + b}\\ \\Rightarrow\\ x=\\ro{{{x0}}}$", "Resolver problemas")
    for a, x0, b in ((2, 9, 5), (4, 6, 3)):  # x/a + b = c
        c = x0 // a + b if x0 % a == 0 else None
        if c is None:
            x0 = a * 3
            c = 3 + b
        C.ej(4, "practica", "M", "Resuelve la ecuación: resta el término independiente, luego multiplica por el divisor; escribe el valor de $x$.",
             f"$\\dfrac{{x}}{{{a}}}+{b}={c}$", f"$\\dfrac{{x}}{{{a}}}={c - b}\\ \\Rightarrow\\ x={c - b}\\cdot{a}=\\ro{{{(c - b) * a}}}$",
             "Resolver problemas")
    for a, x0, b in ((5, 4, 7), (3, 8, 6)):
        c = a * x0 + b
        C.ej(4, "detecta_el_error", "A", "Revisa el procedimiento, indica el error y resuelve correctamente.",
             f"Para resolver ${a}x+{b}={c}$, Josefa dividió primero por ${a}$ y escribió $x+{b}={fr(F(c, a))}$.",
             f"Error: al dividir hay que dividir \\emph{{todos}} los términos, también el ${b}$. Conviene restar primero: "
             f"${a}x={c - b}$, luego $x=\\ro{{{x0}}}$. Comprobación: ${a}\\cdot{x0}+{b}={c}$ \\checkmark", "Argumentar")
    C.ej(4, "problema_no_rutinario", "A", "Encuentra el número pensado planteando una ecuación y explica cada paso.",
         "Pienso un número, lo multiplico por $4$, le sumo $9$ y obtengo $53$. ¿Qué número pensé?",
         "$4x+9=53\\ \\Rightarrow\\ 4x=44\\ \\Rightarrow\\ x=11$. Pensé el \\ro{$11$}. Comprobación: $4\\cdot11+9=53$ \\checkmark",
         "Modelar")


def s5():
    """Desigualdades e inecuaciones."""
    for k in range(5):
        a, x0, b = R.randint(2, 7), R.randint(2, 8), R.randint(5, 40)
        op = R.choice(["<", ">"])
        val = a * x0
        ok = val < b if op == "<" else val > b
        C.ej(5, "practica", "B", "Reemplaza el valor indicado y decide si cumple la inecuación; muestra el cálculo.",
             f"${a}x{sim(op)}{b}$, con $x={x0}$",
             f"${a}\\cdot{x0}={val}$ y ${val}{sim(op)}{b}$ es " + ("\\ro{verdadero}: sí la cumple." if ok else "\\ro{falso}: no la cumple."),
             "Resolver problemas")
    for k in range(4):
        a, b = R.randint(2, 6), R.randint(7, 30)
        op = R.choice(["<", ">"])
        cands = list(range(1, 9))
        cumple = [x for x in cands if (a * x < b if op == "<" else a * x > b)]
        C.ej(5, "practica", "M", "Escribe qué números naturales del $1$ al $8$ cumplen la inecuación.",
             f"${a}x{sim(op)}{b}$",
             ("Cumplen: $\\ro{" + ",\\ ".join(map(str, cumple)) + "}$." if cumple else "\\ro{Ninguno} de esos números la cumple."),
             "Resolver problemas")
    C.ej(5, "representacion", "B", "Traduce la frase a una desigualdad usando $<$, $>$, $\\leq$ o $\\geq$.",
         "La edad $e$ para entrar es de al menos $14$ años.", "$\\ro{e\\geq14}$", "Representar")
    C.ej(5, "representacion", "B", "Traduce la frase a una desigualdad usando $<$, $>$, $\\leq$ o $\\geq$.",
         "El peso $p$ de la maleta no puede superar los $23$ kg.", "$\\ro{p\\leq23}$", "Representar")
    C.ej(5, "representacion", "M", "Traduce la frase a una desigualdad usando $<$, $>$, $\\leq$ o $\\geq$.",
         "El triple de un número $n$ es menor que $20$.", "$\\ro{3n<20}$", "Representar")
    C.ej(5, "detecta_el_error", "A", "Revisa la afirmación del estudiante y explica si es correcta.",
         "Martín dice: «$x=5$ cumple $2x>10$, porque $2\\cdot5=10$».",
         "Es incorrecta: $10>10$ es falso; $10$ no es mayor que sí mismo. $x=5$ cumpliría $2x\\geq10$, pero \\ro{no cumple $2x>10$}.",
         "Argumentar")


def s6():
    """ax < b, ax > b."""
    vistos = set()
    while len([e for e in C.ejercicios if e["subtema"] == f"{COD}-06"]) < 10:
        a, b = R.randint(2, 9), R.randint(6, 60)
        if len(vistos) < 4:
            b = a * R.randint(2, 9)  # los primeros, con borde natural
        op = R.choice(["<", ">", "<=", ">="])
        if (a, b, op) in vistos:
            continue
        vistos.add((a, b, op))
        q = F(b, a)
        d = "B" if q.denominator == 1 else "M"
        C.ej(6, "practica", d, "Resuelve la inecuación dividiendo ambos lados por el coeficiente de $x$ y escribe la solución.",
             f"${a}x{sim(op)}{b}$", f"$x{sim(op)}\\dfrac{{{b}}}{{{a}}}$, es decir, $\\ro{{x{sim(op)}{fr(q)}}}$", "Resolver problemas")
    for a, b, op in ((3, 20, "<"), (4, 26, ">")):
        q = F(b, a)
        mayor = max(x for x in range(1, 30) if a * x < b) if op == "<" else None
        menor = min(x for x in range(1, 30) if a * x > b) if op == ">" else None
        C.ej(6, "problema_no_rutinario", "A", "Resuelve la inecuación y escribe el número natural pedido; justifica.",
             f"¿Cuál es el {'mayor' if op == '<' else 'menor'} número natural que cumple ${a}x{sim(op)}{b}$?",
             f"$x{sim(op)}{fr(q)}$, y ${fr(q)}$ está entre ${int(q)}$ y ${int(q) + 1}$. " +
             (f"El mayor natural es $\\ro{{{mayor}}}$ (${a}\\cdot{mayor}={a * mayor}<{b}$)." if op == "<" else
              f"El menor natural es $\\ro{{{menor}}}$ (${a}\\cdot{menor}={a * menor}>{b}$)."), "Argumentar")
    for a, b in ((5, 30), (6, 42)):
        C.ej(6, "detecta_el_error", "A", "Revisa el procedimiento, indica el error y resuelve correctamente.",
             f"Para resolver ${a}x<{b}$, Vicente escribió $x<{b - a}$.",
             f"Error: ${a}x$ es ${a}$ por $x$; se divide por ${a}$, no se resta. $x<{b}:{a}$, es decir, $\\ro{{x<{b // a}}}$.",
             "Argumentar")


def s7():
    """x/a < b y recta numérica."""
    vistos = set()
    while len([e for e in C.ejercicios if e["subtema"] == f"{COD}-07"]) < 8:
        a, b = R.randint(2, 6), R.randint(2, 10)
        op = R.choice(["<", ">", "<=", ">="])
        if (a, b, op) in vistos:
            continue
        vistos.add((a, b, op))
        v = a * b
        C.ej(7, "practica", "B" if len(vistos) <= 4 else "M",
             "Resuelve la inecuación multiplicando ambos lados por el divisor y describe su representación en la recta numérica.",
             f"$\\dfrac{{x}}{{{a}}}{sim(op)}{b}$", f"$\\ro{{x{sim(op)}{v}}}$: {recta_txt(v, op)}.", "Representar")
    for v, op in ((4, "<"), (7, ">="), (12, "<=")):
        frase = {"<": "menores que", ">=": "mayores o iguales que", "<=": "menores o iguales que", ">": "mayores que"}[op]
        C.ej(7, "representacion", "M", "Escribe la inecuación cuya solución se describe y dibújala en la recta numérica.",
             f"Todos los números {frase} ${v}$.", f"$\\ro{{x{sim(op)}{v}}}$: {recta_txt(v, op)}.", "Representar")
    C.ej(7, "detecta_el_error", "A", "Revisa la representación del estudiante y corrígela si es necesario.",
         "Para $x>6$, Sofía dibujó un círculo cerrado en $6$ y una flecha hacia la derecha.",
         "El signo $>$ no incluye al $6$: el círculo debe ser \\ro{abierto}. La flecha hacia la derecha está bien.", "Argumentar")
    C.ej(7, "problema_no_rutinario", "A", "Resuelve la inecuación y responde con una oración que justifique.",
         "Al repartir una bolsa de $x$ dulces entre $4$ amigos, cada uno recibe menos de $9$. ¿Cuántos dulces puede tener la bolsa como máximo, si el reparto es exacto?",
         "$\\dfrac{x}{4}<9\\ \\Rightarrow\\ x<36$. Como el reparto es exacto, $x$ es múltiplo de $4$ menor que $36$: como máximo \\ro{$32$ dulces}.",
         "Modelar")


TRAD = [("El doble de un número es $18$.", "2x=18", "9"), ("Un número dividido por $5$ es $7$.", "\\dfrac{x}{5}=7", "35"),
        ("El triple de un número aumentado en $4$ es $25$.", "3x+4=25", "7"), ("La mitad de un número es $13$.", "\\dfrac{x}{2}=13", "26"),
        ("El cuádruple de un número disminuido en $6$ es $30$.", "4x-6=30", "9"), ("Seis veces un número es $54$.", "6x=54", "9")]
TRADI = [("El doble de un número es menor que $14$.", "2x<14", "x<7"), ("Un número dividido por $3$ es mayor que $5$.", "\\dfrac{x}{3}>5", "x>15"),
         ("El quíntuple de un número es a lo más $40$.", "5x\\leq40", "x\\leq8")]


def s8():
    """Modelar."""
    for k, (f, e, s) in enumerate(TRAD):
        C.ej(8, "representacion", "B" if k < 3 else "M", "Escribe la ecuación que representa la frase, usando $x$ para el número, y resuélvela.",
             f, f"$\\ro{{{e}}}$; la solución es $x=\\ro{{{s}}}$.", "Modelar")
    for f, e, s in TRADI:
        C.ej(8, "representacion", "M", "Escribe la inecuación que representa la frase, usando $x$ para el número, y resuélvela.",
             f, f"$\\ro{{{e}}}$; la solución es $\\ro{{{s}}}$.", "Modelar")
    C.ej(8, "representacion", "A", "Inventa una situación de la vida diaria que se represente con la ecuación y resuélvela.",
         "$3x+500=2\\,000$", "Ejemplo: «Compro $3$ cuadernos iguales y un lápiz de $\\$500$; pago $\\$2{.}000$. ¿Cuánto cuesta cada cuaderno?». "
         "$3x=1\\,500$, $x=\\ro{500}$: cada cuaderno cuesta $\\$500$.", "Modelar")
    C.ej(8, "detecta_el_error", "A", "Revisa la ecuación que escribió el estudiante y corrígela si no representa la frase.",
         "Frase: «Un número aumentado en $8$ es el triple de $5$». Ecuación de Benjamín: $8x=15$.",
         "La frase dice «aumentado en $8$»: se suma $8$, no se multiplica. La ecuación correcta es $\\ro{x+8=15}$, con $x=7$.",
         "Argumentar")


PROB = [
    ("Un cine cobra $\\$4{.}500$ por entrada. Un curso pagó $\\$135{.}000$. ¿Cuántas entradas compraron?", "4\\,500x=135\\,000", 30, "entradas", "B"),
    ("Un taxi cobra $\\$400$ fijos más $\\$300$ por cada $200$ m. Un viaje costó $\\$3{.}700$. ¿Cuántos tramos de $200$ m se recorrieron?", "300x+400=3\\,700", 11, "tramos", "M"),
    ("Una cuerda se divide en $8$ trozos iguales de $12$ cm. ¿Cuánto medía la cuerda?", "\\dfrac{x}{8}=12", 96, "cm", "B"),
    ("En una tienda, $5$ poleras iguales cuestan $\\$37{.}500$. ¿Cuánto cuesta cada polera?", "5x=37\\,500", 7500, "pesos", "B"),
    ("Una piscina tiene $1{.}200$ L y se llena con $250$ L por minuto. ¿Cuántos minutos faltan para que tenga $6{.}200$ L?", "250x+1\\,200=6\\,200", 20, "minutos", "M"),
    ("Paula tiene $\\$2{.}000$ y ahorra $\\$1{.}500$ por semana. ¿En cuántas semanas tendrá $\\$14{.}000$?", "1\\,500x+2\\,000=14\\,000", 8, "semanas", "M"),
]
PROBI = [
    ("Un ascensor soporta a lo más $480$ kg. Si cada caja pesa $25$ kg, ¿cuántas cajas puede llevar como máximo?", "25x\\leq480", "x\\leq19{,}2", "19 cajas", "M"),
    ("Una entrada cuesta $\\$3{.}000$ y Andrés tiene $\\$20{.}000$. ¿Cuántas entradas puede comprar como máximo?", "3\\,000x\\leq20\\,000", "x\\leq6{,}\\overline{6}", "6 entradas", "M"),
    ("Para aprobar se necesita más de $40$ puntos y cada pregunta correcta vale $3$ puntos. ¿Cuántas preguntas correctas se necesitan como mínimo?", "3x>40", "x>13{,}\\overline{3}", "14 preguntas", "A"),
]


def s9():
    """Problemas."""
    for t, e, x, u, d in PROB:
        C.ej(9, "problema_rutinario", d, "Plantea una ecuación, resuélvela, comprueba el resultado y responde con una oración.",
             t, f"$\\ {e}$; $x=\\ro{{{num(x)}}}$. Respuesta: {num(x)} {u}.", "Modelar")
    for t, e, s, r, d in PROBI:
        C.ej(9, "problema_rutinario" if d == "M" else "problema_no_rutinario", d,
             "Plantea una inecuación, resuélvela y responde con una oración; considera que la respuesta es un número natural.",
             t, f"$\\ {e}$, es decir, ${s}$. Respuesta: \\ro{{{r}}}.", "Modelar")
    C.ej(9, "desafio", "A", "Resuelve el problema planteando una ecuación y explica tu razonamiento.",
         "La suma de tres números naturales consecutivos es $51$. ¿Cuáles son?",
         "Si el menor es $x$: $x+(x+1)+(x+2)=51$, $3x+3=51$, $3x=48$, $x=16$. Son \\ro{$16$, $17$ y $18$}.", "Modelar")
    C.ej(9, "desafio", "A", "Resuelve el problema planteando una ecuación y explica tu razonamiento.",
         "El perímetro de un rectángulo es $46$ cm y el largo mide $7$ cm más que el ancho. ¿Cuánto mide el ancho?",
         "Ancho $x$, largo $x+7$: $2x+2(x+7)=46$, $4x+14=46$, $4x=32$, $x=8$. El ancho mide \\ro{$8$ cm}.", "Modelar")


for f in (s1, s2, s3, s4, s5, s6, s7, s8, s9):
    f()

# =================================================================== ítems
def items():
    # 1 · igualdad y solución
    C.sm(1, "B", "¿Cuál es la solución de la ecuación $3x+4=19$?", "$x=5$",
         [("$x=7$", "suma $4$ en vez de restarlo: $3x=23$"), ("$x=15$", "resta $4$ pero no divide por $3$"),
          ("$x=6$", "divide $19$ por $3$ y redondea")], "Resolver problemas",
         "Se prueba o se despeja: $3x=19-4=15$ y $x=15:3=5$. Comprobación: $3\\cdot5+4=19$.")
    C.sm(1, "B", "¿Qué número es solución de $5x-2=18$?", "$x=4$",
         [("$x=\\dfrac{16}{5}$", "resta $2$ en vez de sumarlo: $5x=16$"), ("$x=20$", "suma $2$ pero no divide por $5$"),
          ("$x=3$", "comprueba con $5\\cdot3+2$ en vez de $5\\cdot3-2$")], "Resolver problemas",
         "$5x=18+2=20$, así $x=4$. Comprobación: $5\\cdot4-2=18$.")
    C.sm(1, "M", "Una balanza está en equilibrio: en un platillo hay $4$ cajas iguales y una pesa de $3$ kg; en el otro, $23$ kg. ¿Qué ecuación la representa?",
         "$4x+3=23$", [("$4x=23+3$", "pone la pesa en el platillo equivocado"), ("$4+3x=23$", "intercambia el número de cajas y la pesa"),
                       ("$x+3=23$", "considera una sola caja")], "Modelar",
         "Cada caja pesa $x$: $4$ cajas pesan $4x$; con la pesa, $4x+3$. Debe igualar a $23$: $4x+3=23$.")
    C.sm(1, "M", "¿Cuál de estas ecuaciones tiene solución $x=6$?", "$\\dfrac{x}{3}=2$",
         [("$3x=2$", "confunde multiplicar por $3$ con dividir"), ("$x+6=0$", "cree que se resta $6$ al despejar"),
          ("$2x=8$", "su solución es $4$")], "Resolver problemas",
         "Se reemplaza $x=6$: $\\dfrac{6}{3}=2$ es verdadero. En las otras: $3\\cdot6=18\\ne2$; $6+6=12\\ne0$; $2\\cdot6=12\\ne8$.")
    # 2 · ax = b
    for a, x0, d in ((7, 8, "B"), (9, 6, "B"), (12, 5, "M")):
        b = a * x0
        C.sm(2, d, f"¿Cuál es la solución de ${a}x={b}$?", f"$x={x0}$",
             [(f"$x={b - a}$", f"resta ${a}$ en vez de dividir"), (f"$x={b * a}$", f"multiplica por ${a}$ en vez de dividir"),
              (f"$x={frac(a, b)}$", "invierte la división")], "Resolver problemas",
             f"$x={b}:{a}={x0}$. Comprobación: ${a}\\cdot{x0}={b}$.")
    C.sm(2, "M", "¿Cuál es la solución de $8x=12$?", "$x=\\dfrac{3}{2}$",
         [("$x=4$", "resta $8$ en vez de dividir"), ("$x=\\dfrac{2}{3}$", "invierte la división"),
          ("$x=96$", "multiplica en vez de dividir")], "Resolver problemas", "$x=\\dfrac{12}{8}=\\dfrac{3}{2}$.")
    # 3 · x/a = b
    for a, b, d in ((4, 9, "B"), (6, 7, "B"), (8, 12, "M")):
        C.sm(3, d, f"¿Cuál es la solución de $\\dfrac{{x}}{{{a}}}={b}$?", f"$x={a * b}$",
             [(f"$x={frac(b, a)}$", f"divide por ${a}$ en vez de multiplicar"), (f"$x={b + a}$", f"suma ${a}$ en vez de multiplicar"),
              (f"$x={a * b - a}$", "multiplica y resta el divisor")], "Resolver problemas",
             f"$x={b}\\cdot{a}={a * b}$. Comprobación: $\\dfrac{{{a * b}}}{{{a}}}={b}$.")
    C.sm(3, "M", "Un premio se repartió en partes iguales entre $5$ personas y cada una recibió $\\$12{.}000$. ¿Qué ecuación permite calcular el premio $x$?",
         "$\\dfrac{x}{5}=12\\,000$", [("$5x=12\\,000$", "multiplica el premio por las personas en vez de dividir"),
                                     ("$x-5=12\\,000$", "resta las personas en vez de dividir"), ("$\\dfrac{5}{x}=12\\,000$", "invierte el cociente")],
         "Modelar", "Repartir en partes iguales es dividir: $\\dfrac{x}{5}=12\\,000$, así $x=60\\,000$.")
    # 4 · ax + b = c
    for a, x0, b, d in ((3, 7, 5, "B"), (6, 4, 11, "M"), (4, 9, 13, "M")):
        c = a * x0 + b
        C.sm(4, d, f"¿Cuál es la solución de ${a}x+{b}={c}$?", f"$x={x0}$",
             [(f"$x={fr(F(c + b, a))}$", f"suma ${b}$ en vez de restarlo"), (f"$x={c - b}$", f"resta ${b}$ pero no divide por ${a}$"),
              (f"$x={fr(F(c, a) - b)}$", f"divide solo ${c}$ por ${a}$ y luego resta ${b}$")], "Resolver problemas",
             f"${a}x={c}-{b}={c - b}$ y $x={c - b}:{a}={x0}$. Comprobación: ${a}\\cdot{x0}+{b}={c}$.")
    C.sm(4, "A", "Pienso un número, lo multiplico por $5$ y le resto $8$; obtengo $27$. ¿Qué número pensé?", "$7$",
         [("$\\dfrac{19}{5}$", "resta $8$ en vez de sumarlo"), ("$35$", "suma $8$ pero no divide por $5$"),
          ("$3$", "divide $27$ por $5$ y redondea hacia abajo")], "Modelar",
         "$5x-8=27$, $5x=35$, $x=7$. Comprobación: $5\\cdot7-8=27$.")
    # 5 · desigualdades
    C.sm(5, "B", "¿Cuál de estos números cumple $3x<12$?", "$3$",
         [("$4$", "cree que $12<12$ es verdadero"), ("$5$", "usa $>$ en vez de $<$"), ("$6$", "compara $x$ con $12$ sin multiplicar")],
         "Resolver problemas", "$3\\cdot3=9<12$ es verdadero; con $4$ se obtiene $12$, que no es menor que $12$.")
    C.sm(5, "B", "«La temperatura $t$ no supera los $30\\,^\\circ$C». ¿Qué desigualdad la representa?", "$t\\leq30$",
         [("$t<30$", "excluye el $30$, que sí está permitido"), ("$t\\geq30$", "invierte el sentido"), ("$t>30$", "invierte el sentido y excluye el $30$")],
         "Representar", "«No supera» significa «menor o igual»: $t\\leq30$.")
    C.sm(5, "M", "¿Qué números naturales del $1$ al $6$ cumplen $2x+1>9$?", "$5$ y $6$",
         [("$4$, $5$ y $6$", "incluye el $4$, que da $9$ (no es mayor que $9$)"), ("$1$, $2$, $3$ y $4$", "usa $<$ en vez de $>$"),
          ("Solo el $6$", "olvida el $5$, que da $11>9$")], "Resolver problemas",
         "$2\\cdot4+1=9$ (no cumple), $2\\cdot5+1=11$ y $2\\cdot6+1=13$ (cumplen).")
    C.sm(5, "M", "«Para subir al juego hay que medir al menos $120$ cm». Si $h$ es la estatura, ¿qué desigualdad corresponde?", "$h\\geq120$",
         [("$h>120$", "excluye a quien mide justo $120$ cm"), ("$h\\leq120$", "invierte el sentido"), ("$h<120$", "invierte el sentido y excluye el $120$")],
         "Representar", "«Al menos $120$» incluye el $120$ y todo lo que es mayor: $h\\geq120$.")
    # 6 · ax < b
    for a, b, op, d in ((4, 28, "<", "B"), (5, 40, ">", "B"), (3, 14, "<=", "M"), (6, 27, ">=", "M")):
        q = F(b, a)
        inv = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}[op]
        C.sm(6, d, f"¿Cuál es la solución de ${a}x{sim(op)}{b}$?", f"$x{sim(op)}{fr(q)}$",
             [(f"$x{sim(inv)}{fr(q)}$", "invierte el sentido de la desigualdad"), (f"$x{sim(op)}{b - a}$", f"resta ${a}$ en vez de dividir"),
              (f"$x{sim(op)}{b * a}$", f"multiplica por ${a}$ en vez de dividir")], "Resolver problemas",
             f"Se divide por ${a}$, que es positivo, y el sentido se mantiene: $x{sim(op)}{fr(q)}$.")
    C.sm(6, "A", "¿Cuál es el mayor número natural que cumple $7x<50$?", "$7$",
         [("$8$", "redondea $\\dfrac{50}{7}$ hacia arriba"), ("$43$", "resta $7$ en vez de dividir"), ("$6$", "cree que $7\\cdot7=49$ no es menor que $50$")],
         "Argumentar", "$x<\\dfrac{50}{7}\\approx7{,}1$; el mayor natural es $7$, porque $7\\cdot7=49<50$ y $7\\cdot8=56>50$.")
    # 7 · x/a < b y recta
    for a, b, op, d in ((3, 5, "<", "B"), (2, 9, ">=", "M"), (4, 6, ">", "M")):
        v = a * b
        inv = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}[op]
        C.sm(7, d, f"¿Cuál es la solución de $\\dfrac{{x}}{{{a}}}{sim(op)}{b}$?", f"$x{sim(op)}{v}$",
             [(f"$x{sim(op)}{frac(b, a)}$", f"divide por ${a}$ en vez de multiplicar"), (f"$x{sim(inv)}{v}$", "invierte el sentido"),
              (f"$x{sim(op)}{a + b}$", f"suma ${a}$ en vez de multiplicar")], "Resolver problemas",
             f"Se multiplica por ${a}$: $x{sim(op)}{b}\\cdot{a}={v}$.")
    C.sm(7, "M", "¿Cómo se representa $x\\leq5$ en la recta numérica?", "Círculo cerrado en $5$ y flecha hacia la izquierda",
         [("Círculo abierto en $5$ y flecha hacia la izquierda", "confunde el círculo abierto con el cerrado: el $5$ sí está incluido"),
          ("Círculo cerrado en $5$ y flecha hacia la derecha", "invierte el sentido de la flecha"),
          ("Círculo abierto en $5$ y flecha hacia la derecha", "invierte el sentido y excluye el $5$")], "Representar",
         "$\\leq$ incluye el $5$ (círculo cerrado) y los números menores, que están a la izquierda.")
    C.sm(7, "A", "En la recta se marcó un círculo abierto en $8$ y una flecha hacia la derecha. ¿Qué inecuación tiene esa solución?",
         "$\\dfrac{x}{2}>4$", [("$\\dfrac{x}{2}\\geq4$", "el círculo abierto excluye el $8$; con $\\geq$ estaría incluido"),
                               ("$\\dfrac{x}{2}<4$", "flecha a la derecha son los mayores, no los menores"),
                               ("$\\dfrac{x}{4}>8$", "multiplica mal el borde: su solución es $x>32$")],
         "Representar", "Círculo abierto en $8$ y flecha a la derecha es $x>8$; $\\dfrac{x}{2}>4$ da $x>8$.")
    # 8 · modelar
    C.sm(8, "B", "«El triple de un número, aumentado en $5$, es $26$». ¿Qué ecuación representa la frase?", "$3x+5=26$",
         [("$3(x+5)=26$", "aumenta el número antes de triplicarlo"), ("$x+3+5=26$", "suma $3$ en vez de triplicar"),
          ("$5x+3=26$", "intercambia los números")], "Modelar",
         "«El triple de un número» es $3x$; «aumentado en $5$» se suma $5$ al triple: $3x+5=26$.")
    C.sm(8, "M", "«Un número dividido por $4$ es menor que $6$». ¿Qué inecuación la representa?", "$\\dfrac{x}{4}<6$",
         [("$4x<6$", "multiplica en vez de dividir"), ("$\\dfrac{x}{4}>6$", "invierte el sentido"),
          ("$\\dfrac{4}{x}<6$", "invierte el cociente")], "Modelar", "«Dividido por $4$» es $\\dfrac{x}{4}$ y «menor que $6$» es $<6$.")
    C.sm(8, "M", "¿Qué situación se representa con $2x+1\\,500=5\\,500$?", "Dos cuadernos iguales y un estuche de $\\$1{.}500$ cuestan $\\$5{.}500$",
         [("Dos cuadernos de $\\$1{.}500$ cuestan $\\$5{.}500$", "pone el precio fijo como precio de cada cuaderno"),
          ("Un cuaderno y un estuche de $\\$1{.}500$ cuestan el doble de $\\$5{.}500$", "pone el $2$ en el lado equivocado"),
          ("Un cuaderno y dos estuches de $\\$1{.}500$ cuestan $\\$5{.}500$", "asigna el $2$ al costo fijo en vez de a los cuadernos")],
         "Modelar", "$2x$ son dos objetos iguales de precio $x$; se suma un costo fijo de $\\$1{.}500$ y el total es $\\$5{.}500$.")
    C.sm(8, "A", "Una persona dice que $\\dfrac{x}{3}=12$ representa «la tercera parte de un número es $12$» y también «un número es el triple de $12$». ¿Qué se puede afirmar?",
         "Ambas frases llevan a la misma solución, $x=36$", [("Solo la primera es correcta", "no ve que $x=3\\cdot12$ es lo mismo"),
                                                            ("Solo la segunda es correcta", "cree que dividir por $3$ no es «tercera parte»"),
                                                            ("Ninguna, porque falta un término independiente", "cree que toda ecuación necesita $+b$")],
         "Argumentar", "$\\dfrac{x}{3}=12$ equivale a $x=36=3\\cdot12$: ambas frases describen el mismo número.")
    # 9 · problemas
    C.sm(9, "B", "Un estudiante compró $6$ lápices iguales y pagó $\\$4{.}800$. ¿Cuánto costó cada lápiz?", "$\\$800$",
         [("$\\$4{.}794$", "resta $6$ en vez de dividir"), ("$\\$28{.}800$", "multiplica en vez de dividir"), ("$\\$8{.}000$", "se equivoca en un cero al dividir")],
         "Resolver problemas", "$6x=4\\,800$, así $x=4\\,800:6=800$.")
    C.sm(9, "M", "Un plan de celular cuesta $\\$5{.}000$ fijos más $\\$1{.}000$ por cada GB extra. Si Ignacio pagó $\\$12{.}000$, ¿cuántos GB extra usó?", "$7$",
         [("$17$", "suma el cargo fijo en vez de restarlo"), ("$12$", "divide el total por $1\\,000$ sin restar el cargo fijo"),
          ("$5$", "divide el cargo fijo por $1\\,000$")], "Modelar", "$1\\,000x+5\\,000=12\\,000$, $1\\,000x=7\\,000$, $x=7$.")
    C.sm(9, "M", "Un bus admite a lo más $45$ pasajeros. Si ya hay $17$, ¿cuántos pueden subir como máximo?", "$28$",
         [("$62$", "suma en vez de restar"), ("$27$", "cree que debe quedar al menos un asiento libre"), ("$29$", "se pasa en uno al restar")],
         "Modelar", "$x+17\\leq45$, $x\\leq28$: como máximo suben $28$.")
    C.sm(9, "A", "La suma de dos números naturales consecutivos es $67$. ¿Cuál es el mayor?", "$34$",
         [("$33$", "da el menor"), ("$66$", "olvida dividir por $2$"), ("$35$", "suma $1$ dos veces")], "Modelar",
         "$x+(x+1)=67$, $2x=66$, $x=33$; el mayor es $34$.")
    C.sm(9, "A", "Para un viaje se necesitan al menos $\\$180{.}000$. Un grupo tiene $\\$60{.}000$ y junta $\\$15{.}000$ por semana. ¿Cuántas semanas necesita como mínimo?", "$8$",
         [("$12$", "divide $180\\,000$ por $15\\,000$ sin descontar lo que ya tiene"), ("$7$", "redondea hacia abajo"),
          ("$16$", "suma lo que tiene en vez de restarlo")], "Modelar",
         "$15\\,000x+60\\,000\\geq180\\,000$, $15\\,000x\\geq120\\,000$, $x\\geq8$: como mínimo $8$ semanas.")
    # completar hasta 38 SM con práctica variada
    extra = [(2, "M", 15, 4), (3, "M", 9, 7), (4, "B", 2, 9), (6, "M", 8, 52), (1, "M", 0, 0)]
    for sub, d, a, b in extra:
        if C.nsm >= 38:
            break
        if sub == 2:
            C.sm(2, d, f"Si ${a}x=120$, ¿cuánto vale $x$?", "$8$", [("$105$", f"resta ${a}$"), ("$1\\,800$", "multiplica"), ("$\\dfrac{1}{8}$", "invierte la división")],
                 "Resolver problemas", f"$x=120:{a}=8$.")
        elif sub == 3:
            C.sm(3, d, f"Si $\\dfrac{{x}}{{{a}}}={b}$, ¿cuánto vale $x+1$?", f"${a * b + 1}$",
                 [(f"${a * b}$", "da $x$ y olvida sumar $1$"), (f"${a + b + 1}$", "suma en vez de multiplicar"), (f"${a * b - 1}$", "resta $1$ en vez de sumarlo")],
                 "Resolver problemas", f"$x={a}\\cdot{b}={a * b}$, así $x+1={a * b + 1}$.")
        elif sub == 4:
            C.sm(4, d, "¿Cuál es la solución de $2x+9=9$?", "$x=0$", [("$x=9$", "resta $9$ pero luego toma el $9$ como resultado"),
                                                                      ("$x=18$", "suma $9$ en vez de restarlo"), ("No tiene solución", "cree que $2x=0$ no tiene solución")],
                 "Resolver problemas", "$2x=9-9=0$, así $x=0$. Comprobación: $2\\cdot0+9=9$.")
        elif sub == 6:
            C.sm(6, d, "¿Cuántos números naturales cumplen $8x<52$?", "$6$", [("$7$", "cuenta el $7$, pero $8\\cdot7=56$"),
                                                                             ("$44$", "resta $8$ en vez de dividir"), ("$5$", "olvida contar el $6$: $8\\cdot6=48<52$")],
                 "Resolver problemas", "$x<6{,}5$: cumplen $1,2,3,4,5,6$, es decir, $6$ números.")
        else:
            C.sm(1, d, "¿Cuál de estas expresiones \\emph{no} es una ecuación?", "$3x+5$", [("$3x+5=8$", "toda igualdad con una incógnita es una ecuación"),
                                                                                           ("$x=4$", "también es una ecuación (ya resuelta)"), ("$2x=x+1$", "también es una ecuación")],
                 "Representar", "Una ecuación es una igualdad con al menos una incógnita; $3x+5$ no tiene signo $=$.")

    # V/F
    V = [(1, "B", "$x=3$ es solución de $4x-2=10$.", True, "$4\\cdot3-2=10$."),
         (1, "B", "$x=2$ es solución de $5x+1=10$.", False, "$5\\cdot2+1=11\\neq10$."),
         (2, "B", "La solución de $6x=42$ es $x=36$.", False, "Se divide: $x=42:6=7$; $36$ resulta de restar."),
         (2, "M", "La ecuación $5x=8$ tiene como solución un número natural.", False, "$x=\\dfrac{8}{5}$, que no es natural."),
         (3, "B", "Si $\\dfrac{x}{5}=6$, entonces $x=30$.", True, "$x=6\\cdot5=30$."),
         (3, "M", "Para despejar $x$ en $\\dfrac{x}{4}=3$ se divide $3$ por $4$.", False, "Se multiplica: $x=3\\cdot4=12$."),
         (4, "M", "Para resolver $3x+7=22$ se puede restar $7$ y luego dividir por $3$.", True, "$3x=15$, $x=5$."),
         (4, "M", "En $2x+6=20$, dividir primero solo $20$ por $2$ da $x+6=10$.", False, "Al dividir hay que dividir todos los términos: $x+3=10$."),
         (5, "B", "$x=4$ cumple $3x>12$.", False, "$3\\cdot4=12$ y $12>12$ es falso."),
         (5, "B", "$x=4$ cumple $3x\\geq12$.", True, "$12\\geq12$ es verdadero."),
         (6, "M", "La solución de $5x<35$ es $x<7$.", True, "Se divide por $5$: $x<7$."),
         (6, "M", "Si $4x>18$, el menor número natural que la cumple es $4$.", False, "$4\\cdot4=16<18$; el menor es $5$ ($4\\cdot5=20>18$)."),
         (7, "M", "La solución de $x<3$ se representa con círculo abierto en $3$ y flecha hacia la izquierda.", True, "$<$ excluye el $3$ y toma los menores."),
         (7, "M", "La solución de $\\dfrac{x}{2}\\geq5$ es $x\\geq10$.", True, "Se multiplica por $2$."),
         (8, "M", "«El doble de un número disminuido en $3$ es $11$» se escribe $2(x-3)=11$.", False, "Se dobla el número y luego se resta: $2x-3=11$."),
         (9, "A", "Si $3$ entradas cuestan menos de $\\$10{.}000$, cada entrada cuesta menos de $\\$3{.}334$.", True,
          "$3x<10\\,000\\Rightarrow x<3\\,333{,}\\overline{3}$, que es menor que $3\\,334$.")]
    for s, d, e, v, j in V:
        C.vf(s, d, e, v, j, "Resolver problemas" if s in (1, 2, 3, 4, 6) else "Argumentar")
    # términos pareados
    C.tp(2, "B", "Relaciona cada ecuación con su solución.",
         [("$4x=36$", "$9$"), ("$\\dfrac{x}{3}=4$", "$12$"), ("$5x=15$", "$3$"), ("$\\dfrac{x}{2}=10$", "$20$")], ["$40$"])
    C.tp(4, "M", "Relaciona cada ecuación con su solución.",
         [("$2x+3=17$", "$7$"), ("$3x-4=11$", "$5$"), ("$5x+2=42$", "$8$"), ("$4x+6=30$", "$6$")], ["$10$"])
    C.tp(7, "M", "Relaciona cada inecuación con su solución.",
         [("$3x<12$", "$x<4$"), ("$\\dfrac{x}{2}>3$", "$x>6$"), ("$2x\\geq10$", "$x\\geq5$"), ("$\\dfrac{x}{4}\\leq2$", "$x\\leq8$")], ["$x>4$"])
    C.tp(8, "M", "Relaciona cada frase con la ecuación o inecuación que la representa.",
         [("El doble de un número es $10$.", "$2x=10$"), ("Un número aumentado en $2$ es $10$.", "$x+2=10$"),
          ("La mitad de un número es mayor que $10$.", "$\\dfrac{x}{2}>10$"), ("El doble de un número es a lo más $10$.", "$2x\\leq10$")],
         ["$x-2=10$"], "Modelar")


items()

# =================================================================== teoría
def bloque(n, explicacion, definicion, d_concepto, d_lectura, recuadro, importante, observacion, ejemplos, instr, lista,
           tipo=None):
    b = {"subtema": f"{COD}-{n:02d}", "titulo": SUB[n - 1], "explicacion": explicacion, "definicion": definicion,
         "recordemos": "", "recuadro": recuadro, "importante": importante, "observacion": observacion, "ejemplos": ejemplos,
         "ilustracion": "", "ejercicios": {"instruccion": instr, "columnas": 2 if n < 8 else 1, "numeracion": "arabic", "lista": lista},
         "figuras": []}
    if definicion:
        b["_d_concepto"], b["_d_lectura"] = d_concepto, d_lectura
    if tipo:
        b["tipo"], b["explicacion_estandar"] = tipo, True
    return b


def lista_de(sub, n=8):
    """Ejercicios de la ficha: los primeros de práctica del banco para ese subtema."""
    L = [e for e in C.ejercicios if e["subtema"] == f"{COD}-{sub:02d}"][:n]
    return [{"enunciado": e["enunciado"], "solucion": e["solucion"]} for e in L]


PASOS_REC = {"titulo": "Pasos para resolver un problema:",
             "contenido": "\\text{1) Define la incógnita.}\\\\\\text{2) Plantea la ecuación o inecuación con los datos.}\\\\"
                          "\\text{3) Resuelve.}\\\\\\text{4) Comprueba y responde en el contexto.}",
             "_concepto": "Resolver un problema es pasar de una situación descrita en palabras a una respuesta comprobada, siguiendo estos pasos."}

BLOQUES = [
    bloque(1, "Una \\textbf{ecuación} es una igualdad con un valor desconocido, la \\textbf{incógnita}, que se escribe con una letra. "
              "\\textbf{Resolver} una ecuación es encontrar el valor de la incógnita que hace verdadera la igualdad: ese valor es la "
              "\\textbf{solución}. Una ecuación se parece a una balanza en equilibrio: si se hace lo mismo en ambos platillos, sigue en equilibrio.",
           "3x+4=19\\quad\\Rightarrow\\quad x=5\\ \\text{es solución, porque }3\\cdot5+4=19",
           "Una ecuación es una igualdad con una incógnita; su solución es el número que la hace verdadera.",
           ["$x$ es la incógnita, el número que se busca.", "Comprobar es reemplazar $x$ por el número y ver si la igualdad se cumple."],
           None, ["Para saber si un número es solución hay que reemplazarlo y verificar que ambos lados den lo mismo: estar «cerca» no basta."],
           ["En una balanza en equilibrio, lo que hay en un platillo pesa lo mismo que lo del otro: eso es una igualdad."],
           [{"enunciado": "¿Es $x=4$ solución de $2x+3=11$?", "resolucion": "$2\\cdot4+3=11$: \\ro{sí es solución}."},
            {"enunciado": "¿Es $x=6$ solución de $3x-5=12$?", "resolucion": "$3\\cdot6-5=13\\neq12$: \\ro{no es solución}."},
            {"enunciado": "Una balanza tiene $3$ cajas iguales y $2$ kg en un platillo, y $14$ kg en el otro. Escribe la ecuación.",
             "resolucion": "$\\ro{3x+2=14}$."}],
           "Reemplaza el valor indicado y decide si es solución de la ecuación.", lista_de(1)),
    bloque(2, "En $ax=b$ la incógnita está \\textbf{multiplicada} por $a$. Para despejarla se aplica la operación inversa: se "
              "\\textbf{dividen} ambos lados por $a$. La solución es $x=\\dfrac{b}{a}$, que puede ser un número natural o una fracción.",
           "ax=b\\quad\\Rightarrow\\quad x=\\dfrac{b}{a}\\quad(a\\neq0)",
           "Una ecuación de la forma $ax=b$ se resuelve dividiendo ambos lados por el número que multiplica a la incógnita.",
           ["$a$ es el número que multiplica a $x$.", "$b$ es el resultado de esa multiplicación.", "$\\dfrac{b}{a}$ es la solución."],
           None, ["$5x$ significa $5$ por $x$: se despeja dividiendo por $5$, no restando $5$."],
           ["Si $b$ no es múltiplo de $a$, la solución es una fracción: $4x=6$ da $x=\\dfrac{3}{2}$."],
           [{"enunciado": "$6x=42$", "resolucion": "$x=42:6=\\ro{7}$."},
            {"enunciado": "$9x=72$", "resolucion": "$x=72:9=\\ro{8}$."},
            {"enunciado": "$4x=10$", "resolucion": "$x=\\dfrac{10}{4}=\\ro{\\dfrac{5}{2}}$."}],
           "Resuelve cada ecuación y comprueba la solución.", lista_de(2)),
    bloque(3, "En $\\dfrac{x}{a}=b$ la incógnita está \\textbf{dividida} por $a$. La operación inversa de dividir es multiplicar: "
              "se \\textbf{multiplican} ambos lados por $a$ y se obtiene $x=b\\cdot a$.",
           "\\dfrac{x}{a}=b\\quad\\Rightarrow\\quad x=b\\cdot a\\quad(a\\neq0)",
           "Una ecuación de la forma $\\dfrac{x}{a}=b$ se resuelve multiplicando ambos lados por el divisor.",
           ["$a$ es el número que divide a $x$.", "$b$ es el resultado de la división.", "$b\\cdot a$ es la solución."],
           None, ["En $\\dfrac{x}{4}=3$ no se divide $3$ por $4$: se multiplica, $x=3\\cdot4=12$."], [],
           [{"enunciado": "$\\dfrac{x}{5}=8$", "resolucion": "$x=8\\cdot5=\\ro{40}$."},
            {"enunciado": "$\\dfrac{x}{3}=12$", "resolucion": "$x=12\\cdot3=\\ro{36}$."},
            {"enunciado": "Un pastel se cortó en $8$ trozos iguales de $150$ g. ¿Cuánto pesaba?", "resolucion": "$\\dfrac{x}{8}=150$, $x=\\ro{1\\,200}$ g."}],
           "Resuelve cada ecuación y comprueba la solución.", lista_de(3)),
    bloque(4, "En $ax+b=c$ hay dos operaciones sobre la incógnita: se multiplica por $a$ y se suma $b$. Se deshacen en orden inverso: "
              "primero se \\textbf{resta} $b$ en ambos lados y después se \\textbf{divide} por $a$.",
           "ax+b=c\\quad\\Rightarrow\\quad ax=c-b\\quad\\Rightarrow\\quad x=\\dfrac{c-b}{a}",
           "Una ecuación de la forma $ax+b=c$ se resuelve deshaciendo las operaciones en orden inverso: primero se resta y luego se divide.",
           ["$b$ es el número que se suma: se resta en ambos lados.", "$a$ es el número que multiplica: se divide al final.", "$c$ es el resultado total."],
           None, ["Si se divide primero, hay que dividir \\emph{todos} los términos: en $2x+6=20$ queda $x+3=10$, no $x+6=10$."],
           ["Con $ax-b=c$ se hace lo contrario: primero se suma $b$."],
           [{"enunciado": "$3x+5=26$", "resolucion": "$3x=21$, $x=\\ro{7}$."},
            {"enunciado": "$4x-7=21$", "resolucion": "$4x=28$, $x=\\ro{7}$."},
            {"enunciado": "$\\dfrac{x}{2}+3=11$", "resolucion": "$\\dfrac{x}{2}=8$, $x=\\ro{16}$."}],
           "Resuelve cada ecuación deshaciendo las operaciones en orden inverso.", lista_de(4)),
    bloque(5, "Una \\textbf{desigualdad} compara dos cantidades con los signos $<$ (menor que), $>$ (mayor que), $\\leq$ (menor o igual "
              "que) o $\\geq$ (mayor o igual que). Una \\textbf{inecuación} es una desigualdad con una incógnita; a diferencia de una "
              "ecuación, suele tener \\textbf{muchas} soluciones.",
           "x<4:\\ \\text{menor que }4\\qquad x\\leq4:\\ \\text{menor o igual que }4",
           "Una inecuación es una desigualdad con una incógnita; sus soluciones son todos los números que la hacen verdadera.",
           ["$<$ y $>$ no incluyen el número del borde.", "$\\leq$ y $\\geq$ sí lo incluyen."],
           None, ["$12>12$ es falso, pero $12\\geq12$ es verdadero."],
           ["«Al menos» se escribe $\\geq$; «a lo más» o «no supera» se escribe $\\leq$."],
           [{"enunciado": "¿Cumple $x=5$ la inecuación $2x>9$?", "resolucion": "$2\\cdot5=10>9$: \\ro{sí}."},
            {"enunciado": "¿Qué naturales del $1$ al $5$ cumplen $3x<10$?", "resolucion": "$\\ro{1,\\ 2\\ \\text{y}\\ 3}$."},
            {"enunciado": "Traduce: «la velocidad $v$ no supera los $50$ km/h».", "resolucion": "$\\ro{v\\leq50}$."}],
           "Decide si el valor indicado cumple la inecuación.", lista_de(5)),
    bloque(6, "Las inecuaciones $ax<b$ y $ax>b$, con $a$ positivo, se resuelven como las ecuaciones: se dividen ambos lados por $a$. "
              "Como $a$ es positivo, el sentido de la desigualdad \\textbf{se mantiene}.",
           "ax<b\\quad\\Rightarrow\\quad x<\\dfrac{b}{a}\\qquad(a>0)",
           "Una inecuación de la forma $ax<b$ con $a$ positivo se resuelve dividiendo por $a$ y manteniendo el sentido del signo.",
           ["$a$ es el número positivo que multiplica a $x$.", "$\\dfrac{b}{a}$ es el borde de la solución.", "Vale igual con $>$, $\\leq$ y $\\geq$."],
           None, ["Al dividir por un número positivo, el signo no cambia de sentido."],
           ["Si se pide un número natural, se mira entre qué naturales queda $\\dfrac{b}{a}$."],
           [{"enunciado": "$4x<28$", "resolucion": "$x<\\ro{7}$."}, {"enunciado": "$3x\\geq14$", "resolucion": "$x\\geq\\ro{\\dfrac{14}{3}}$."},
            {"enunciado": "Mayor natural que cumple $6x<40$", "resolucion": "$x<6{,}\\overline{6}$: el \\ro{$6$}."}],
           "Resuelve cada inecuación.", lista_de(6)),
    bloque(7, "En $\\dfrac{x}{a}<b$ se multiplican ambos lados por $a$ (positivo) y se obtiene $x<a\\cdot b$. La solución se dibuja en "
              "la recta numérica: un \\textbf{círculo} en el borde, \\textbf{abierto} si el borde no se incluye ($<$, $>$) y "
              "\\textbf{cerrado} si se incluye ($\\leq$, $\\geq$), y una \\textbf{flecha} hacia los números que cumplen.",
           "\\dfrac{x}{a}<b\\quad\\Rightarrow\\quad x<a\\cdot b\\qquad(a>0)",
           "Una inecuación de la forma $\\dfrac{x}{a}<b$ con $a$ positivo se resuelve multiplicando por $a$, sin cambiar el sentido.",
           ["$a$ es el divisor positivo.", "$a\\cdot b$ es el borde de la solución.", "En la recta: círculo abierto con $<$ o $>$, cerrado con $\\leq$ o $\\geq$."],
           None, ["El círculo abierto significa que el borde \\emph{no} es solución."],
           ["Flecha a la izquierda: números menores. Flecha a la derecha: números mayores."],
           [{"enunciado": "$\\dfrac{x}{3}<5$", "resolucion": "$\\ro{x<15}$: círculo abierto en $15$, flecha a la izquierda."},
            {"enunciado": "$\\dfrac{x}{2}\\geq4$", "resolucion": "$\\ro{x\\geq8}$: círculo cerrado en $8$, flecha a la derecha."}],
           "Resuelve cada inecuación y describe su representación en la recta numérica.", lista_de(7)),
    bloque(8, "\\textbf{Modelar} es escribir una ecuación o inecuación que represente una situación. Se elige una letra para lo "
              "desconocido y se traduce cada frase: «el doble» es $2x$, «la tercera parte» es $\\dfrac{x}{3}$, «aumentado en» es $+$, "
              "«al menos» es $\\geq$.", "", "", None,
           {"titulo": "Traducciones frecuentes:", "contenido": "\\text{el doble: }2x\\qquad\\text{la mitad: }\\dfrac{x}{2}\\qquad"
                                                              "\\text{aumentado en }b\\text{: }x+b\\\\\\text{al menos: }\\geq\\qquad\\text{a lo más: }\\leq",
            "_concepto": "Modelar es traducir una situación en palabras a una ecuación o inecuación.",
            "_lectura": ["$x$ es la cantidad desconocida.", "$b$ es un número dado en la situación."]},
           ["«El doble de un número aumentado en $3$» es $2x+3$; «el doble de un número aumentado en $3$» con paréntesis, $2(x+3)$, dobla también el $3$."],
           [], [{"enunciado": "«El triple de un número es $27$».", "resolucion": "$\\ro{3x=27}$, $x=9$."},
                {"enunciado": "«La cuarta parte de un número es menor que $5$».", "resolucion": "$\\ro{\\dfrac{x}{4}<5}$, $x<20$."}],
           "Escribe la ecuación o inecuación que representa cada frase y resuélvela.", lista_de(8)),
    bloque(9, "Para resolver un problema con ecuaciones o inecuaciones: se define la incógnita, se plantea con los datos, se resuelve, "
              "se comprueba y se responde con una oración, con sus unidades.", "", "", None, PASOS_REC, [], [],
           [{"enunciado": "Un taxi cobra $\\$400$ fijos más $\\$300$ por tramo. Un viaje costó $\\$2{.}800$. ¿Cuántos tramos fueron?",
             "resolucion": "$300x+400=2\\,800$, $300x=2\\,400$, $x=\\ro{8}$ tramos.",
             "pasos": ["$x$: número de tramos.", "$300x+400=2\\,800$.", "$300x=2\\,400$, $x=8$.", "$300\\cdot8+400=2\\,800$ \\checkmark. Fueron \\ro{$8$ tramos}."]},
            {"enunciado": "Un ascensor soporta a lo más $400$ kg. ¿Cuántas cajas de $30$ kg puede llevar?",
             "resolucion": "$30x\\leq400$, $x\\leq13{,}\\overline{3}$: como máximo \\ro{$13$ cajas}."}],
           "Plantea, resuelve y responde cada problema con una oración.", lista_de(9, 6), tipo="problemas"),
]

FICHA = {"numero": 1, "titulo": "Ecuaciones e inecuaciones lineales",
         "oa": {"numero": "9", "texto": "Modelar y resolver problemas diversos de la vida diaria y de otras asignaturas, que involucran "
                                        "ecuaciones e inecuaciones lineales de la forma: $ax=b$; $\\dfrac{x}{a}=b$ ($a,b\\in\\mathbb{Z}$; $a\\neq0$); "
                                        "$ax<b$; $ax>b$; $\\dfrac{x}{a}<b$; $\\dfrac{x}{a}>b$ ($a,b\\in\\mathbb{N}$; $a\\neq0$)."},
         "objetivo": "Resolver ecuaciones e inecuaciones lineales simples y usarlas para modelar y resolver problemas.",
         "indicadores": ["Comprueban si un número es solución de una ecuación o inecuación.", "Resuelven ecuaciones de la forma $ax=b$, $\\dfrac{x}{a}=b$ y $ax+b=c$.",
                         "Resuelven inecuaciones de la forma $ax<b$, $ax>b$, $\\dfrac{x}{a}<b$ y $\\dfrac{x}{a}>b$.",
                         "Representan la solución de una inecuación en la recta numérica.",
                         "Modelan situaciones con ecuaciones e inecuaciones y responden en el contexto."],
         "definicion": "Una \\textbf{ecuación} es una igualdad con una incógnita; una \\textbf{inecuación} es una desigualdad con una incógnita.",
         "ejemplo": "$3x+4=19$ tiene solución $x=5$; $2x<10$ tiene como soluciones todos los $x<5$.", "figuras": []}


def amp(n, objetivo, explicacion, defs, pasos, ejemplos, error, consejo):
    return {"subtema": f"{COD}-{n:02d}", "objetivo": objetivo, "explicacion": explicacion,
            "definiciones": [{"titulo": t, "contenido": c, "_concepto": k, "_lectura": l} for t, c, k, l in defs],
            "pasos": pasos, "ejemplos": ejemplos, "error_frecuente": error, "consejo": consejo}


AMPLIADA = [
    amp(1, "Reconocer una ecuación y comprobar si un número es su solución.",
        ["Una \\textbf{ecuación} es una igualdad en la que hay un número desconocido, la \\textbf{incógnita}, que se representa con una letra, por ejemplo $x$.",
         "Resolver una ecuación es encontrar el número que hace verdadera la igualdad. Ese número es la \\textbf{solución}. Para comprobarlo, se reemplaza la letra por el número y se verifica que ambos lados den lo mismo.",
         "La balanza ayuda a entenderlo: si está en equilibrio, ambos platillos pesan lo mismo, y si se quita o se agrega lo mismo en ambos lados, sigue en equilibrio."],
        [("Solución de una ecuación", "3x+4=19\\ \\text{y}\\ 3\\cdot5+4=19\\ \\Rightarrow\\ x=5\\ \\text{es solución}",
          "La solución de una ecuación es el número que, al reemplazar la incógnita, hace que ambos lados sean iguales.",
          ["$x$ es la incógnita.", "Se reemplaza $x$ por $5$ y se calcula cada lado."])],
        ["Reemplaza la incógnita por el número.", "Calcula el lado izquierdo y el derecho.", "Si son iguales, el número es solución."],
        [{"enunciado": "¿Es $x=4$ solución de $2x+3=11$?", "pasos": ["$2\\cdot4+3=8+3=11$.", "El lado derecho también es $11$."], "resultado": "\\ro{sí es solución}"},
         {"enunciado": "¿Cuál de los números $3$, $4$ o $5$ es solución de $4x-1=15$?", "pasos": ["$4\\cdot3-1=11$, $4\\cdot4-1=15$, $4\\cdot5-1=19$."], "resultado": "$\\ro{x=4}$"}],
        "Aceptar un número porque da un resultado «parecido».", "Comprueba siempre reemplazando: es la forma más segura de saber si acertaste."),
    amp(2, "Resolver ecuaciones de la forma $ax=b$.",
        ["En $ax=b$ la incógnita está multiplicada por $a$. Para despejarla se usa la operación inversa de multiplicar, que es dividir.",
         "Se dividen ambos lados por $a$ y queda $x=\\dfrac{b}{a}$. Si $b$ es múltiplo de $a$, la solución es un número natural; si no, es una fracción."],
        [("Ecuación $ax=b$", "ax=b\\ \\Rightarrow\\ x=\\dfrac{b}{a}",
          "La ecuación $ax=b$ se resuelve dividiendo ambos lados por el coeficiente de la incógnita.",
          ["$a$ es el coeficiente de $x$ (distinto de $0$).", "$b$ es el número del otro lado."])],
        ["Identifica el número que multiplica a $x$.", "Divide ambos lados por ese número.", "Comprueba multiplicando."],
        [{"enunciado": "Resuelve $7x=56$.", "pasos": ["Se divide por $7$: $x=56:7$."], "resultado": "$\\ro{x=8}$"},
         {"enunciado": "Resuelve $6x=15$.", "pasos": ["$x=\\dfrac{15}{6}$ y se simplifica por $3$."], "resultado": "$\\ro{x=\\dfrac{5}{2}}$"}],
        "Restar el coeficiente en vez de dividir: en $5x=35$ escribir $x=30$.", "«Por» se deshace con «dividido»."),
    amp(3, "Resolver ecuaciones de la forma $\\dfrac{x}{a}=b$.",
        ["En $\\dfrac{x}{a}=b$ la incógnita está dividida por $a$. Para despejarla se multiplica por $a$ en ambos lados.",
         "Así, $x=b\\cdot a$. Es útil en situaciones de reparto: si algo se repartió en $a$ partes iguales de $b$ cada una, el total era $a\\cdot b$."],
        [("Ecuación $\\dfrac{x}{a}=b$", "\\dfrac{x}{a}=b\\ \\Rightarrow\\ x=a\\cdot b",
          "La ecuación $\\dfrac{x}{a}=b$ se resuelve multiplicando ambos lados por el divisor.",
          ["$a$ es el divisor (distinto de $0$).", "$b$ es el resultado de la división."])],
        ["Identifica el número que divide a $x$.", "Multiplica ambos lados por ese número.", "Comprueba dividiendo."],
        [{"enunciado": "Resuelve $\\dfrac{x}{6}=9$.", "pasos": ["Se multiplica por $6$: $x=9\\cdot6$."], "resultado": "$\\ro{x=54}$"},
         {"enunciado": "Una cinta se cortó en $5$ trozos de $18$ cm. ¿Cuánto medía?", "pasos": ["$\\dfrac{x}{5}=18$.", "$x=18\\cdot5=90$."], "resultado": "\\ro{$90$ cm}"}],
        "Dividir $b$ por $a$ en vez de multiplicar.", "«Dividido» se deshace con «por»."),
    amp(4, "Resolver ecuaciones de la forma $ax+b=c$.",
        ["En $ax+b=c$ a la incógnita se le aplicaron dos operaciones: se multiplicó por $a$ y se le sumó $b$.",
         "Para despejarla se deshacen en orden inverso, como al desenvolver un regalo: primero se resta $b$ en ambos lados y después se divide por $a$."],
        [("Ecuación $ax+b=c$", "ax+b=c\\ \\Rightarrow\\ ax=c-b\\ \\Rightarrow\\ x=\\dfrac{c-b}{a}",
          "La ecuación $ax+b=c$ se resuelve restando primero el término independiente y dividiendo después por el coeficiente.",
          ["$a$ multiplica a $x$.", "$b$ se suma a $ax$.", "$c$ es el resultado."])],
        ["Resta $b$ en ambos lados.", "Divide por $a$.", "Comprueba reemplazando en la ecuación original."],
        [{"enunciado": "Resuelve $5x+3=38$.", "pasos": ["$5x=38-3=35$.", "$x=35:5$."], "resultado": "$\\ro{x=7}$"},
         {"enunciado": "Resuelve $3x-4=20$.", "pasos": ["Se suma $4$: $3x=24$.", "$x=24:3$."], "resultado": "$\\ro{x=8}$"}],
        "Dividir solo uno de los términos: en $2x+6=20$ escribir $x+6=10$.", "Primero lo que se suma o se resta; al final, lo que multiplica."),
    amp(5, "Comprender desigualdades e inecuaciones.",
        ["Una desigualdad compara dos cantidades: $3<5$ (tres es menor que cinco) o $7>2$. Los signos $\\leq$ y $\\geq$ agregan «o igual».",
         "Una \\textbf{inecuación} tiene una incógnita, como $2x<10$. A diferencia de una ecuación, tiene muchas soluciones: todos los números que la hacen verdadera."],
        [("Signos de desigualdad", "<\\ \\text{menor}\\qquad>\\ \\text{mayor}\\qquad\\leq\\ \\text{menor o igual}\\qquad\\geq\\ \\text{mayor o igual}",
          "Una desigualdad compara dos cantidades indicando cuál es menor o mayor.",
          ["$<$ y $>$ no incluyen el borde.", "$\\leq$ y $\\geq$ incluyen el borde."])],
        ["Reemplaza la incógnita por el número.", "Calcula y compara.", "Revisa si el signo incluye o no la igualdad."],
        [{"enunciado": "¿Cumple $x=6$ la inecuación $3x\\geq18$?", "pasos": ["$3\\cdot6=18$ y $18\\geq18$ es verdadero."], "resultado": "\\ro{sí}"},
         {"enunciado": "Traduce «al menos $16$ años».", "pasos": ["«Al menos» incluye el $16$ y los mayores."], "resultado": "$\\ro{e\\geq16}$"}],
        "Creer que $12>12$ es verdadero.", "Lee el signo en voz alta: «mayor que» o «mayor o igual que»."),
    amp(6, "Resolver inecuaciones de la forma $ax<b$ y $ax>b$.",
        ["Las inecuaciones $ax<b$ y $ax>b$ se resuelven como las ecuaciones: se divide por $a$.",
         "Cuando $a$ es positivo, el sentido de la desigualdad se mantiene. Si se piden soluciones naturales, se ubica $\\dfrac{b}{a}$ entre dos naturales."],
        [("Inecuación $ax<b$", "ax<b\\ \\Rightarrow\\ x<\\dfrac{b}{a}\\quad(a>0)",
          "La inecuación $ax<b$ con $a$ positivo se resuelve dividiendo por $a$ sin cambiar el sentido.",
          ["$a$ es un número positivo.", "$\\dfrac{b}{a}$ es el borde de las soluciones."])],
        ["Divide ambos lados por $a$.", "Mantén el sentido del signo.", "Si se piden naturales, elige los que cumplen."],
        [{"enunciado": "Resuelve $5x<45$.", "pasos": ["$x<45:5$."], "resultado": "$\\ro{x<9}$"},
         {"enunciado": "¿Cuál es el menor natural que cumple $3x>20$?", "pasos": ["$x>\\dfrac{20}{3}\\approx6{,}7$.", "El siguiente natural es $7$."], "resultado": "\\ro{$7$}"}],
        "Restar el coeficiente en vez de dividir.", "Comprueba con un número que cumpla y otro que no."),
    amp(7, "Resolver inecuaciones de la forma $\\dfrac{x}{a}<b$ y representarlas en la recta numérica.",
        ["En $\\dfrac{x}{a}<b$ se multiplica por $a$ y queda $x<a\\cdot b$.",
         "Para representar la solución en la recta numérica se marca el borde con un círculo, abierto si no se incluye y cerrado si se incluye, y se dibuja una flecha hacia los números que cumplen."],
        [("Inecuación $\\dfrac{x}{a}<b$", "\\dfrac{x}{a}<b\\ \\Rightarrow\\ x<a\\cdot b\\quad(a>0)",
          "La inecuación $\\dfrac{x}{a}<b$ con $a$ positivo se resuelve multiplicando por $a$.",
          ["$a$ es el divisor positivo.", "$a\\cdot b$ es el borde."])],
        ["Multiplica por $a$.", "Marca el borde: círculo abierto con $<$ o $>$, cerrado con $\\leq$ o $\\geq$.", "Dibuja la flecha hacia los números que cumplen."],
        [{"enunciado": "Resuelve $\\dfrac{x}{4}>3$ y represéntala.", "pasos": ["$x>12$.", "Círculo abierto en $12$, flecha a la derecha."], "resultado": "$\\ro{x>12}$"}],
        "Dibujar un círculo cerrado con $<$ o $>$.", "Abierto: el borde queda afuera. Cerrado: el borde está incluido."),
    amp(8, "Modelar situaciones con ecuaciones e inecuaciones.",
        ["Modelar es escribir una ecuación o inecuación que describa una situación. Primero se decide qué representa la letra.",
         "Después se traduce cada parte de la frase: los números que multiplican, los que se suman y la relación (igual, menor, mayor)."],
        [("Traducción", "\\text{el triple de un número, aumentado en }5\\text{, es }26:\\ 3x+5=26",
          "Modelar es traducir una situación en palabras a una ecuación o inecuación.",
          ["$x$ es el número desconocido.", "«El triple» es $3x$ y «aumentado en $5$» es $+5$."])],
        ["Define la letra.", "Traduce cada parte de la frase.", "Escribe la ecuación o inecuación y resuélvela."],
        [{"enunciado": "Escribe y resuelve: «la mitad de un número disminuida en $3$ es $5$».", "pasos": ["$\\dfrac{x}{2}-3=5$.", "$\\dfrac{x}{2}=8$, $x=16$."], "resultado": "$\\ro{x=16}$"}],
        "Confundir «el doble de un número aumentado en $3$» ($2x+3$) con «el doble de la suma» ($2(x+3)$).", "Lee la frase por partes."),
    amp(9, "Resolver problemas con ecuaciones e inecuaciones.",
        ["Muchas situaciones cotidianas se resuelven con una ecuación: cuánto cuesta cada cosa, cuántos tramos se recorrieron, cuántas semanas faltan.",
         "Cuando hay un límite («a lo más», «al menos»), se usa una inecuación y se responde con el número natural que corresponde."],
        [], ["Define la incógnita.", "Plantea la ecuación o inecuación.", "Resuélvela.", "Comprueba y responde con una oración y unidades."],
        [{"enunciado": "Paula tiene $\\$2{.}000$ y ahorra $\\$1{.}500$ por semana. ¿En cuántas semanas tendrá $\\$14{.}000$?",
          "pasos": ["$1\\,500x+2\\,000=14\\,000$.", "$1\\,500x=12\\,000$.", "$x=8$."], "resultado": "\\ro{$8$ semanas}"}],
        "Responder solo con el número, sin la unidad ni el contexto.", "Antes de responder, relee la pregunta."),
]

C.lecturas_de(BLOQUES, AMPLIADA)

CATALOGO = {"id": COD, "nivel": "7B", "eje": "ALG", "linea": "ecuaciones_e_inecuaciones_lineales", "fase": "I",
            "titulo": "Ecuaciones e inecuaciones lineales", "oa_numero": "OA 9",
            "oa_oficial": "OA 9: Modelar y resolver problemas diversos de la vida diaria y de otras asignaturas, que involucran ecuaciones e "
                          "inecuaciones lineales de la forma: ax = b; x/a = b, a y b ∈ ℤ, a ≠ 0; ax < b; ax > b; x/a < b; x/a > b, a y b ∈ ℕ, a ≠ 0.",
            "oa_resumen": "Ecuaciones e inecuaciones lineales simples y problemas.", "oa_verificado": True,
            "oa_nota": "OA 9 de 7° básico contrastado con el Programa de Estudio (curriculumnacional.cl). Se agrega ax + b = c, que trabajan los textos escolares.",
            "prerrequisitos": ["7B-ALG-EXPR"], "continua_en": ["8B-ALG-ECU", "8B-ALG-INEC"], "estado": "migrado",
            "carpeta": "contenido/algebra/7B/ecuaciones",
            "subtemas": [{"id": f"{COD}-{k:02d}", "nombre": SUB[k - 1].replace("$\\dfrac{x}{a}$", "x/a")} for k in range(1, 10)]}
BANCO = {"titulo": "Ecuaciones e inecuaciones lineales", "tema_corto": "Ecuaciones e inecuaciones (7° básico)",
         "subtitulo": "Ecuaciones $ax=b$, $\\dfrac{x}{a}=b$ y $ax+b=c$; inecuaciones y su representación; modelación y problemas",
         "oa": "OA 9", "secciones": [{"n": k, "titulo": SUB[k - 1], "instruccion": "", "columnas": 2 if k < 8 else 1,
                                      "columnas_solucion": 2 if k < 8 else 1, "nota": "", "subtema": f"{COD}-{k:02d}",
                                      "actividad": "practica"} for k in range(1, 10)]}

if __name__ == "__main__":
    C.guardar(CATALOGO, FICHA, BLOQUES, AMPLIADA, BANCO, "algebra", despues_de="7B-ALG-EXPR")
    marcar_progresion("ecuaciones_e_inecuaciones_lineales", "7B")
