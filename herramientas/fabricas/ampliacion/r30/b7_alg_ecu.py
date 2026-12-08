"""Regla 30 · 7B-ALG-ECU (ecuaciones e inecuaciones lineales, 7° básico): ejercicios y alternativas con formas nuevas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, fr, num, plata

SIM = {"<": "<", ">": ">", "<=": "\\leq", ">=": "\\geq"}
INV = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}


# ================================================================== 01 · igualdad, ecuación y solución
def e1_balanza_dos(r):
    n, p, m = r.randint(2, 4), r.randint(3, 9), r.randint(1, 5)
    k = r.randint(1, n - 1)
    # n cajas + m = k cajas + (n-k)p + m  -> se pide el valor
    der = (n - k) * p + m
    return E("Escribe la ecuación de la balanza en equilibrio y encuentra la masa de cada caja quitando lo mismo en ambos platillos.",
             f"Platillo izquierdo: ${n}$ cajas iguales y ${m}$ kg. Platillo derecho: ${k}$ caja{'s' if k > 1 else ''} igual{'es' if k > 1 else ''} y ${der}$ kg.",
             f"${n}x+{m}={k}x+{der}$; se quitan ${k}$ cajas y ${m}$ kg: ${n - k}x={der - m}$, $x=\\ro{{{p}}}$ kg.", "A", "Modelar", "representacion")


def e1_completa(r):
    a, x0, b = r.randint(2, 9), r.randint(2, 9), r.randint(1, 20)
    return E("Completa con el número que hace verdadera la igualdad y escribe la ecuación con $x$ en lugar del recuadro.",
             f"${a}\\cdot\\square+{b}={a * x0 + b}$", f"$\\square=\\ro{{{x0}}}$; ecuación ${a}x+{b}={a * x0 + b}$.", "B", "Representar", "numero_que_falta")


def e1_dos_lados(r):
    a, x0, b, c = r.randint(2, 6), r.randint(1, 8), r.randint(1, 9), r.randint(1, 9)
    d = a * x0 + b - c
    prueba = x0 + r.choice([0, 1])
    izq, der = a * prueba + b, prueba + d
    ok = izq == der + (c - 1) * 0 and izq == prueba + d
    izq = a * prueba + b
    der = prueba + (a - 1) * x0 + b  # lado derecho x + (a-1)x0 + b
    return E("Reemplaza el valor en ambos lados de la ecuación y decide si es solución; muestra los dos cálculos.",
             f"${a}x+{b}=x+{(a - 1) * x0 + b}$, con $x={prueba}$",
             f"Izquierda: ${a}\\cdot{prueba}+{b}={izq}$. Derecha: ${prueba}+{(a - 1) * x0 + b}={der}$. "
             + ("\\ro{Sí es solución}." if izq == der else "\\ro{No es solución}."), "M")


def e1_inventa(r):
    x0 = r.randint(3, 12)
    return E("Escribe dos ecuaciones distintas que tengan la solución indicada y comprueba cada una.",
             f"Solución $x={x0}$", f"Por ejemplo $\\ro{{2x={2 * x0}}}$ y $\\ro{{x+5={x0 + 5}}}$: al reemplazar $x={x0}$ ambas se cumplen.",
             "M", "Argumentar", "problema_no_rutinario")


def e1_tabla(r):
    a, b = r.randint(2, 5), r.randint(1, 9)
    x0 = r.randint(2, 6)
    c = a * x0 + b
    vals = [x0 - 1, x0, x0 + 1]
    return E("Completa la tabla calculando el lado izquierdo para cada valor y encierra el que es solución.",
             f"${a}x+{b}={c}$ para $x={vals[0]},\\ {vals[1]},\\ {vals[2]}$",
             "Valores: $" + ";\\ ".join(str(a * v + b) for v in vals) + f"$. Solución $x=\\ro{{{x0}}}$.", "B", "Representar", "representacion")


def e1_ninguna(r):
    a = r.randint(2, 5)
    return E("Decide si la ecuación tiene solución entre los números naturales y justifica.",
             f"$x+{a}=x+{a + r.randint(1, 4)}$",
             "Al restar $x$ en ambos lados queda una igualdad falsa entre números: \\ro{no tiene solución}.", "A", "Argumentar", "problema_no_rutinario")


def s1_balanza(r):
    n, p, m = r.randint(2, 5), r.randint(2, 9), r.randint(1, 8)
    t = n * p + m
    return S(f"Una balanza en equilibrio tiene ${n}$ bolsas iguales y ${m}$ kg en un platillo, y ${t}$ kg en el otro. ¿Cuánto pesa cada bolsa?",
             f"${p}$ kg", [(f"${fr(F(t + m, n))}$ kg", f"suma ${m}$ en vez de restarlo"), (f"${t - m}$ kg", f"resta ${m}$ pero no divide por ${n}$"),
                           (f"${t - n - m}$ kg", f"resta ${n}$ en vez de dividir")],
             f"${n}x+{m}={t}$; ${n}x={t - m}$; $x={p}$.", "M", "Modelar")


def s1_cual_cumple(r):
    a, x0, b = r.randint(2, 6), r.randint(2, 9), r.randint(1, 12)
    c = a * x0 + b
    return S(f"¿Qué valor de $x$ hace verdadera la igualdad ${a}x+{b}={c}$?", f"${x0}$",
             [(f"${x0 + 1}$", "comprueba mal la multiplicación"), (f"${c - b}$", f"resta ${b}$ pero no divide"),
              (f"${fr(F(c, a))}$", f"divide ${c}$ por ${a}$ sin restar antes")], f"${a}\\cdot{x0}+{b}={c}$.", "B")


def s1_no_es(r):
    return S("¿Cuál de las siguientes afirmaciones sobre la ecuación $2x+3=11$ es correcta?", "Su solución es $x=4$",
             [("Su solución es $x=7$", "resta $3$ y divide mal"), ("Tiene dos soluciones, $4$ y $-4$", "confunde con una ecuación cuadrática"),
              ("No es una ecuación porque tiene números", "no reconoce la incógnita")], "$2\\cdot4+3=11$.", "M", "Argumentar") if r.random() < 2 else None


def s1_misma(r):
    x0 = r.randint(2, 9)
    a = r.randint(2, 5)
    return S(f"¿Cuál de las siguientes ecuaciones tiene la misma solución que $x={x0}$?", f"${a}x={a * x0}$",
             [(f"$x+{a}={x0}$", "olvida sumar a ambos lados"), (f"${a}x={x0}$", "multiplica solo un lado"),
              (f"$\\dfrac{{x}}{{{a}}}={x0}$", "divide solo un lado")],
             f"Multiplicar ambos lados por ${a}$ mantiene la igualdad: ${a}x={a * x0}$.", "A", "Argumentar")


# ================================================================== 02 · ax = b
def e2_reparto(r):
    n, c = r.randint(3, 9), r.randint(5, 25) * 100
    ctx = r.choice([("cuadernos iguales", "cada cuaderno"), ("entradas iguales", "cada entrada"), ("poleras iguales", "cada polera")])
    return E("Plantea una ecuación de la forma $ax=b$, resuélvela y responde con una oración.",
             f"${n}$ {ctx[0]} cuestan en total ${plata(n * c)}$. ¿Cuánto cuesta {ctx[1]}?",
             f"${n}x={num(n * c)}$; $x=\\ro{{{num(c)}}}$. {ctx[1].capitalize()} cuesta ${plata(c)}$.", "B", "Modelar", "problema_rutinario")


def e2_negativo(r):
    a, x0 = r.randint(2, 9), r.randint(2, 9)
    return E("Resuelve la ecuación dividiendo ambos lados por el coeficiente; considera los signos.",
             f"${a}x=-{a * x0}$", f"$x=-{a * x0}:{a}=\\ro{{-{x0}}}$", "M")


def e2_decimal(r):
    a = r.choice([2, 4, 5])
    b = r.randint(3, 19)
    if b % a == 0:
        return None
    return E("Resuelve la ecuación y escribe la solución como número decimal.", f"${a}x={b}$", f"$x={b}:{a}=\\ro{{{num(b / a)}}}$", "M")


def e2_area(r):
    a, x0 = r.randint(3, 9), r.randint(4, 15)
    return E("Plantea una ecuación con el área del rectángulo y encuentra el largo desconocido.",
             f"Un rectángulo tiene ${a}$ cm de ancho y ${a * x0}$ cm$^2$ de área.",
             f"${a}x={a * x0}$; $x=\\ro{{{x0}}}$ cm.", "M", "Modelar", "problema_rutinario")


def e2_compara(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    if a == b:
        return None
    x1 = r.randint(2, 8)
    return E("Resuelve ambas ecuaciones y di cuál tiene la mayor solución.",
             f"${a}x={a * x1}$ \\quad y \\quad ${b}x={b * (x1 + 1)}$",
             f"Soluciones ${x1}$ y ${x1 + 1}$: \\ro{{la segunda}}.", "B")


def e2_verbal(r):
    a, x0 = r.randint(3, 9), r.randint(3, 12)
    return E("Traduce la frase a una ecuación de la forma $ax=b$ y resuélvela.",
             f"«{['El triple', 'El cuádruple', 'El quíntuple', 'Seis veces', 'Siete veces', 'Ocho veces', 'Nueve veces'][a - 3]} de un número es ${a * x0}$».",
             f"${a}x={a * x0}$; $x=\\ro{{{x0}}}$.", "B", "Modelar", "representacion")


def s2_reparto(r):
    n, c = r.randint(3, 8), r.randint(4, 20) * 500
    return S(f"Se reparten ${plata(n * c)}$ en partes iguales entre ${n}$ personas. ¿Qué ecuación permite calcular lo que recibe cada una?",
             f"${n}x={num(n * c)}$", [(f"$x+{n}={num(n * c)}$", "suma las personas en vez de multiplicar"),
                                      (f"$\\dfrac{{x}}{{{n}}}={num(n * c)}$", "divide en vez de multiplicar"), (f"$x-{n}={num(n * c)}$", "resta las personas en vez de multiplicar")],
             f"Si cada una recibe $x$, entre las ${n}$ reciben ${n}x$.", "B", "Modelar")


def s2_negativo(r):
    a, x0 = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuál es la solución de ${a}x=-{a * x0}$?", f"$x=-{x0}$",
             [(f"$x={x0}$", "olvida el signo"), (f"$x=-{a * x0 - a}$", f"resta ${a}$ en vez de dividir"), (f"$x=-{a * a * x0}$", "multiplica en vez de dividir")],
             f"$x=-{a * x0}:{a}=-{x0}$.", "M")


def s2_cual_mayor(r):
    a, b = r.sample(range(2, 9), 2)
    x1, x2 = r.sample(range(2, 10), 2)
    e1, e2 = f"${a}x={a * x1}$", f"${b}x={b * x2}$"
    e3, e4 = f"$x={min(x1, x2) - 1}$" if min(x1, x2) > 2 else "$x=1$", f"$2x={2 * (min(x1, x2) - 1) if min(x1, x2) > 2 else 2}$"
    mejor = e1 if x1 > x2 else e2
    otro = e2 if x1 > x2 else e1
    return S("¿Cuál de las siguientes ecuaciones tiene la mayor solución?", mejor,
             [(otro, "compara los coeficientes en vez de las soluciones"), (e3, "elige la ecuación más simple"), (e4, "elige la de menor coeficiente")],
             f"Soluciones: ${x1}$ y ${x2}$.", "A", "Argumentar")


def s2_area(r):
    a, x0 = r.randint(3, 9), r.randint(4, 15)
    return S(f"Un rectángulo de ${a}$ cm de ancho tiene ${a * x0}$ cm$^2$ de área. ¿Cuánto mide su largo?", f"${x0}$ cm",
             [(f"${a * x0 - a}$ cm", "resta el ancho en vez de dividir"), (f"${fr(F(a * x0, 2) - a)}$ cm", "usa la fórmula del perímetro"),
              (f"${a * a * x0}$ cm", "multiplica en vez de dividir")], f"${a}x={a * x0}$, $x={x0}$.", "M", "Modelar")


# ================================================================== 03 · x/a = b
def e3_mitad(r):
    a, b = r.choice([(2, "La mitad"), (3, "La tercera parte"), (4, "La cuarta parte"), (5, "La quinta parte")]), r.randint(3, 20)
    return E("Traduce la frase a una ecuación de la forma $\\dfrac{x}{a}=b$ y resuélvela.", f"«{a[1]} de un número es ${b}$».",
             f"$\\dfrac{{x}}{{{a[0]}}}={b}$; $x=\\ro{{{a[0] * b}}}$.", "B", "Modelar", "representacion")


def e3_negativo(r):
    a, b = r.randint(2, 8), r.randint(2, 9)
    return E("Resuelve la ecuación multiplicando por el divisor; considera los signos.", f"$\\dfrac{{x}}{{{a}}}=-{b}$",
             f"$x=-{b}\\cdot{a}=\\ro{{-{a * b}}}$", "M")


def e3_tiempo(r):
    v, t = r.randint(3, 9), r.randint(2, 8)
    return E("Plantea una ecuación de la forma $\\dfrac{x}{a}=b$, resuélvela y responde con una oración.",
             f"Una llave llena un estanque de $x$ litros en ${v}$ horas, a ${t * 10}$ litros por hora. ¿Cuántos litros tiene el estanque?",
             f"$\\dfrac{{x}}{{{v}}}={t * 10}$; $x=\\ro{{{v * t * 10}}}$ litros.", "M", "Modelar", "problema_rutinario")


def e3_compara(r):
    a, b = r.randint(2, 6), r.randint(2, 9)
    return E("Resuelve las dos ecuaciones y explica por qué tienen soluciones distintas.",
             f"$\\dfrac{{x}}{{{a}}}={b}$ \\quad y \\quad ${a}x={b}$",
             f"$x={a * b}$ y $x={fr(F(b, a))}$: en la primera \\ro{{se multiplica}} por ${a}$; en la segunda \\ro{{se divide}}.", "A", "Argumentar")


def e3_decimal(r):
    a, b = r.choice([2, 4, 5, 10]), r.choice([1.5, 2.5, 3.5, 0.5, 4.5])
    return E("Resuelve la ecuación; la solución puede ser decimal.", f"$\\dfrac{{x}}{{{a}}}={num(b)}$", f"$x={num(b)}\\cdot{a}=\\ro{{{num(a * b)}}}$", "M")


def e3_comprueba(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return E("Comprueba si el valor indicado es solución de la ecuación y corrige si no lo es.",
             f"$\\dfrac{{x}}{{{a}}}={b}$; ¿es $x={a + b}$?",
             f"$\\dfrac{{{a + b}}}{{{a}}}\\neq{b}$: no es solución. La solución es $x=\\ro{{{a * b}}}$.", "M", "Argumentar", "detecta_el_error")


def s3_frase(r):
    a, b = r.randint(2, 6), r.randint(3, 12)
    nom = {2: "La mitad", 3: "La tercera parte", 4: "La cuarta parte", 5: "La quinta parte", 6: "La sexta parte"}[a]
    return S(f"«{nom} de un número es ${b}$». ¿Cuál es el número?", f"${a * b}$",
             [(f"${fr(F(b, a))}$", "divide en vez de multiplicar"), (f"${a + b}$", "suma en vez de multiplicar"), (f"${b - a}$", "resta en vez de multiplicar")],
             f"$\\dfrac{{x}}{{{a}}}={b}$, $x={a * b}$.", "B", "Modelar")


def s3_negativo(r):
    a, b = r.randint(2, 8), r.randint(2, 9)
    return S(f"¿Cuál es la solución de $\\dfrac{{x}}{{{a}}}=-{b}$?", f"$x=-{a * b}$",
             [(f"$x={a * b}$", "olvida el signo"), (f"$x=-{fr(F(b, a))}$", "divide en vez de multiplicar"), (f"$x=-{a + b}$", "suma en vez de multiplicar")],
             f"$x=-{b}\\cdot{a}=-{a * b}$.", "M")


def s3_ecuacion(r):
    a, b = r.randint(3, 8), r.randint(2, 6) * 100
    return S(f"Un rollo de cinta se corta en ${a}$ trozos iguales de ${b}$ cm. Si $x$ es el largo del rollo, ¿qué ecuación lo representa?",
             f"$\\dfrac{{x}}{{{a}}}={b}$", [(f"${a}x={b}$", "multiplica el largo por los trozos"), (f"$x-{a}={b}$", "resta los trozos"),
                                            (f"$\\dfrac{{{a}}}{{x}}={b}$", "invierte el cociente")],
             f"Repartir en ${a}$ partes iguales es dividir por ${a}$.", "M", "Modelar")


def s3_mas1(r):
    a, b = r.randint(2, 6), r.randint(2, 9)
    return S(f"Si $\\dfrac{{x}}{{{a}}}={b}$, ¿cuál es el valor de $2x$?", f"${2 * a * b}$",
             [(f"${a * b}$", "da $x$ y olvida duplicar"), (f"${fr(F(2 * b, a))}$", "divide en vez de multiplicar"), (f"${2 * b}$", "duplica $b$ sin despejar")],
             f"$x={a * b}$, así $2x={2 * a * b}$.", "A")


# ================================================================== 04 · ax + b = c
def e4_resta(r):
    a, x0, b = r.randint(2, 9), r.randint(1, 10), r.randint(1, 15)
    return E("Resuelve la ecuación sumando primero el número que se resta y dividiendo después.",
             f"${a}x-{b}={a * x0 - b}$", f"${a}x={a * x0}$, $x=\\ro{{{x0}}}$", "B")


def e4_constante_izq(r):
    a, x0, b = r.randint(2, 9), r.randint(1, 10), r.randint(1, 15)
    return E("Resuelve la ecuación; el término independiente está escrito primero.",
             f"${b}+{a}x={a * x0 + b}$", f"${a}x={a * x0}$, $x=\\ro{{{x0}}}$", "B")


def e4_derecha(r):
    a, x0, b = r.randint(2, 9), r.randint(1, 10), r.randint(1, 15)
    return E("Resuelve la ecuación; la incógnita está en el lado derecho.",
             f"${a * x0 + b}={a}x+{b}$", f"${a}x={a * x0}$, $x=\\ro{{{x0}}}$", "M")


def e4_negativa(r):
    a, x0, b = r.randint(2, 6), r.randint(2, 8), r.randint(10, 40)
    c = b - a * x0
    return E("Resuelve la ecuación; observa que el resultado puede ser negativo.", f"${a}x+{b}={c}$" if c >= 0 else f"${a}x+{b}={c}$",
             f"${a}x={c}-{b}={c - b}$, $x=\\ro{{{fr(F(c - b, a))}}}$", "A") if c < 0 else None


def e4_plan(r):
    fijo, var, x0 = r.randint(3, 9) * 1000, r.randint(5, 15) * 100, r.randint(3, 12)
    return E("Plantea una ecuación de la forma $ax+b=c$, resuélvela y responde con una oración.",
             f"Un gimnasio cobra ${plata(fijo)}$ de matrícula y ${plata(var)}$ por clase. Pagaste ${plata(fijo + var * x0)}$. ¿Cuántas clases tomaste?",
             f"${num(var)}x+{num(fijo)}={num(fijo + var * x0)}$; $x=\\ro{{{x0}}}$ clases.", "M", "Modelar", "problema_rutinario")


def e4_fraccion(r):
    a, b, x0 = r.randint(2, 5), r.randint(1, 9), r.randint(2, 8)
    c = x0 + b
    return E("Resuelve la ecuación: resta primero y luego multiplica por el divisor.", f"$\\dfrac{{x}}{{{a}}}+{b}={c}$",
             f"$\\dfrac{{x}}{{{a}}}={x0}$, $x=\\ro{{{a * x0}}}$", "M")


def s4_resta(r):
    a, x0, b = r.randint(2, 9), r.randint(2, 10), r.randint(2, 15)
    c = a * x0 - b
    return S(f"¿Cuál es la solución de ${a}x-{b}={c}$?", f"$x={x0}$",
             [(f"$x={fr(F(c - b, a))}$", f"resta ${b}$ en vez de sumarlo"), (f"$x={c + b}$", "suma pero no divide"), (f"$x={fr(F(c, a) + b)}$", "divide primero solo un término")],
             f"${a}x={c}+{b}={a * x0}$, $x={x0}$.", "M")


def s4_gimnasio(r):
    fijo, var, x0 = r.randint(3, 9) * 1000, r.randint(5, 15) * 100, r.randint(3, 12)
    t = fijo + var * x0
    return S(f"Un taller cobra ${plata(fijo)}$ de inscripción y ${plata(var)}$ por sesión. Si en total se pagó ${plata(t)}$, ¿cuántas sesiones fueron?",
             f"${x0}$", [(f"${fr(F(t + fijo, var))}$", "suma la inscripción en vez de restarla"), (f"${fr(F(t, var))}$", "no resta la inscripción"),
                         (f"${num(t - fijo)}$", "resta la inscripción pero no divide")],
             f"${num(var)}x+{num(fijo)}={num(t)}$, $x={x0}$.", "M", "Modelar")


def s4_derecha(r):
    a, x0, b = r.randint(2, 9), r.randint(2, 10), r.randint(2, 15)
    c = a * x0 + b
    return S(f"¿Cuál es la solución de ${c}={a}x+{b}$?", f"$x={x0}$",
             [(f"$x={-x0}$", "cambia el signo al pasar al otro lado"), (f"$x={c - b}$", "no divide"), (f"$x={fr(F(c + b, a))}$", "suma en vez de restar")],
             f"${a}x={c - b}$, $x={x0}$.", "B")


def s4_paso(r):
    a, x0, b = r.randint(2, 9), r.randint(2, 10), r.randint(2, 15)
    c = a * x0 + b
    return S(f"Para resolver ${a}x+{b}={c}$, ¿cuál es un primer paso correcto?", f"Restar ${b}$ en ambos lados",
             [(f"Restar ${b}$ solo en el lado izquierdo", "olvida mantener la igualdad"), (f"Dividir solo $x$ por ${a}$", "divide un solo término"),
              (f"Sumar ${a}$ en ambos lados", "confunde el coeficiente con un sumando")],
             "Lo que se hace en un lado se hace en el otro.", "A", "Argumentar")


# ================================================================== 05 · desigualdades e inecuaciones
def e5_traduce(r):
    v, ctx = r.choice([(18, ("la edad $e$", "es mayor que", ">")), (60, ("la velocidad $v$", "no debe superar", "<=")),
                       (4, ("la nota $n$", "debe ser al menos", ">=")), (12, ("el número de pasajeros $p$", "es menor que", "<")),
                       (50, ("la temperatura $t$", "es a lo más", "<="))])
    return E("Traduce la condición a una desigualdad usando $<$, $>$, $\\leq$ o $\\geq$.", f"{ctx[0].capitalize()} {ctx[1]} ${v}$.",
             f"$\\ro{{{ctx[0].split('$')[1]}{SIM[ctx[2]]}{v}}}$", "B", "Representar", "representacion")


def e5_lista(r):
    a, b = r.randint(2, 5), r.randint(8, 25)
    op = r.choice(["<=", ">="])
    cum = [x for x in range(0, 11) if (a * x <= b if op == "<=" else a * x >= b)]
    return E("Escribe qué números naturales del $0$ al $10$ cumplen la inecuación.", f"${a}x{SIM[op]}{b}$",
             "Cumplen $\\ro{" + ",\\ ".join(map(str, cum)) + "}$." if cum else "\\ro{Ninguno}.", "M")


def e5_verdadero(r):
    a, b = r.randint(-9, 9), r.randint(-9, 9)
    op = r.choice(["<", ">", "<=", ">="])
    v = {"<": a < b, ">": a > b, "<=": a <= b, ">=": a >= b}[op]
    return E("Decide si la desigualdad es verdadera o falsa y justifica con la recta numérica.", f"${a}{SIM[op]}{b}$",
             f"\\ro{{{'Verdadera' if v else 'Falsa'}}}: ${a}$ está a la {'izquierda' if a < b else 'derecha' if a > b else 'misma posición'} de ${b}$.", "B", "Argumentar")


def e5_contraejemplo(r):
    a = r.randint(2, 6)
    return E("Da un número que no cumpla la inecuación y explica por qué.", f"${a}x>{a * 3}$",
             f"Por ejemplo $x=\\ro{{3}}$: ${a}\\cdot3={a * 3}$, que no es mayor que ${a * 3}$.", "A", "Argumentar", "problema_no_rutinario")


def e5_situacion(r):
    p, b = r.randint(4, 9) * 100, r.randint(3, 8) * 1000
    return E("Escribe una inecuación para la situación y da tres valores que la cumplan.",
             f"Con ${plata(b)}$ quieres comprar $x$ dulces de ${plata(p)}$ cada uno sin pasarte del dinero.",
             f"$\\ro{{{num(p)}x\\leq{num(b)}}}$; por ejemplo $x=1,\\ 2,\\ 3$.", "M", "Modelar", "representacion")


def s5_traduce(r):
    v = r.randint(10, 90)
    return S(f"«La cantidad $c$ de invitados debe ser como mínimo ${v}$». ¿Qué desigualdad lo representa?", f"$c\\geq{v}$",
             [(f"$c>{v}$", f"excluye el caso de exactamente ${v}$"), (f"$c\\leq{v}$", "invierte el sentido"), (f"$c<{v}$", "invierte el sentido y excluye el borde")],
             "«Como mínimo» incluye el valor y todos los mayores.", "B", "Representar")


def s5_cuantos(r):
    a, b = r.randint(2, 5), r.randint(10, 30)
    cum = [x for x in range(1, 11) if a * x < b]
    n = len(cum)
    return S(f"¿Cuántos números naturales del $1$ al $10$ cumplen ${a}x<{b}$?", f"${n}$",
             [(f"${n + 1}$", "incluye un número que da igual o mayor"), (f"${max(n - 1, 0)}$" if n > 1 else "$10$", "olvida contar el último que cumple"),
              (f"${10 - n}$", "cuenta los que no cumplen")], f"Cumplen ${', '.join(map(str, cum))}$.", "M") if 0 < n < 10 else None


def s5_falsa(r):
    a = r.randint(2, 9)
    return S("¿Cuál de las siguientes desigualdades es falsa?", f"${a}<{a}$",
             [(f"${a}\\leq{a}$", "cree que $\\leq$ excluye la igualdad"), (f"$-{a}<{a}$", "compara solo los valores absolutos"),
              (f"${a}\\geq-{a}$", "olvida que los negativos son menores")], f"Un número no es menor que sí mismo: ${a}<{a}$ es falsa.", "M", "Argumentar")


# ================================================================== 06 · ax < b
def e6_naturales(r):
    a, b = r.randint(3, 9), r.randint(10, 30)
    op = r.choice(["<", "<="])
    q = F(b, a)
    sol = [x for x in range(0, 30) if (a * x < b if op == "<" else a * x <= b)]
    return E("Resuelve la inecuación y escribe todos los números naturales que la cumplen, incluido el $0$.", f"${a}x{SIM[op]}{b}$",
             f"$x{SIM[op]}{fr(q)}$: $\\ro{{" + ",\\ ".join(map(str, sol)) + "}$.", "M")


def e6_dinero(r):
    p, b = r.randint(3, 9) * 500, r.randint(10, 30) * 1000
    return E("Plantea una inecuación, resuélvela y responde con el número natural adecuado.",
             f"Cada pasaje cuesta ${plata(p)}$ y tienes ${plata(b)}$. ¿Cuántos pasajes puedes comprar como máximo?",
             f"${num(p)}x\\leq{num(b)}$; $x\\leq{num(b / p, 2)}$: como máximo \\ro{{{b // p}}} pasajes.", "M", "Modelar", "problema_rutinario")


def e6_derecha(r):
    a, b = r.randint(2, 9), r.randint(3, 9)
    return E("Resuelve la inecuación; la incógnita está a la derecha.", f"${a * b}>{a}x$", f"${b}>x$, es decir, $\\ro{{x<{b}}}$", "M")


def e6_minimo(r):
    a, b = r.randint(3, 9), r.randint(20, 80)
    m = b // a + 1
    return E("Encuentra el menor número natural que cumple la inecuación y comprueba.", f"${a}x>{b}$",
             f"$x>{fr(F(b, a))}$: el menor es $\\ro{{{m}}}$ (${a}\\cdot{m}={a * m}>{b}$).", "M")


def e6_compara(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    return E("Explica por qué las inecuaciones tienen la misma solución.", f"${a}x<{a * b}$ \\quad y \\quad $x<{b}$",
             f"Al dividir ${a}x<{a * b}$ por ${a}$ (positivo) se obtiene $x<{b}$: \\ro{{son equivalentes}}.", "A", "Argumentar")


def s6_max(r):
    p, b = r.randint(3, 9) * 500, r.randint(10, 30) * 1000
    if b % p == 0:
        return None
    k = b // p
    return S(f"Cada entrada cuesta ${plata(p)}$ y tienes ${plata(b)}$. ¿Cuántas entradas puedes comprar como máximo?", f"${k}$",
             [(f"${k + 1}$", "redondea hacia arriba"), (f"${num(b - p)}$", "resta en vez de dividir"), (f"${k - 1}$", "deja dinero sin necesidad")],
             f"${num(p)}x\\leq{num(b)}$, $x\\leq{num(b / p, 2)}$: como máximo ${k}$.", "M", "Modelar")


def s6_sol(r):
    a, b = r.randint(2, 9), r.randint(10, 60)
    q = F(b, a)
    return S(f"¿Cuál es la solución de ${b}\\geq{a}x$?", f"$x\\leq{fr(q)}$",
             [(f"$x\\geq{fr(q)}$", "invierte el sentido al leer de derecha a izquierda"), (f"$x\\leq{b - a}$", "resta en vez de dividir"),
              (f"$x\\leq{b * a}$", "multiplica en vez de dividir")], f"Se divide por ${a}$: ${fr(q)}\\geq x$, es decir, $x\\leq{fr(q)}$.", "A")


def s6_menor(r):
    a, b = r.randint(3, 9), r.randint(20, 80)
    m = b // a + 1
    return S(f"¿Cuál es el menor número natural que cumple ${a}x>{b}$?", f"${m}$",
             [(f"${m - 1}$", "toma la parte entera sin verificar"), (f"${b - a}$", "resta en vez de dividir"), (f"${m + 1}$", "salta un número")],
             f"$x>{fr(F(b, a))}$; ${a}\\cdot{m}={a * m}>{b}$.", "M")


# ================================================================== 07 · x/a < b y recta numérica
def e7_recta_lee(r):
    v = r.randint(2, 15)
    op = r.choice(["<", ">", "<=", ">="])
    c = "abierto" if op in "<>" else "cerrado"
    lado = "izquierda" if op in ("<", "<=") else "derecha"
    return E("Escribe la inecuación cuya solución se describe en la recta numérica.", f"Círculo {c} en ${v}$ y flecha hacia la {lado}.",
             f"$\\ro{{x{SIM[op]}{v}}}$", "B", "Representar", "representacion")


def e7_negativo(r):
    a, b = r.randint(2, 6), r.randint(2, 8)
    return E("Resuelve la inecuación multiplicando por el divisor y describe su representación.", f"$\\dfrac{{x}}{{{a}}}>-{b}$",
             f"$\\ro{{x>-{a * b}}}$: círculo abierto en $-{a * b}$, flecha a la derecha.", "M", "Representar")


def e7_intervalo(r):
    a, b = r.randint(2, 5), r.randint(2, 6)
    v = a * b
    return E("Resuelve la inecuación y escribe los números naturales que la cumplen.", f"$\\dfrac{{x}}{{{a}}}\\leq{b}$",
             f"$x\\leq{v}$: $\\ro{{0,\\ 1,\\ \\dots,\\ {v}}}$ (son ${v + 1}$ números).", "M")


def e7_bolsa(r):
    a, b = r.randint(3, 6), r.randint(4, 10)
    return E("Plantea una inecuación de la forma $\\dfrac{x}{a}\\geq b$ y responde.",
             f"Al repartir $x$ láminas entre ${a}$ amigos, cada uno debe recibir al menos ${b}$. ¿Cuántas láminas se necesitan como mínimo?",
             f"$\\dfrac{{x}}{{{a}}}\\geq{b}$; $x\\geq{a * b}$: como mínimo \\ro{{{a * b}}} láminas.", "M", "Modelar", "problema_rutinario")


def e7_error(r):
    a, b = r.randint(2, 6), r.randint(2, 8)
    return E("Revisa la solución del estudiante y corrígela.", f"Para $\\dfrac{{x}}{{{a}}}<{b}$ Ana escribió $x<{fr(F(b, a))}$.",
             f"Dividió en vez de multiplicar: $\\ro{{x<{a * b}}}$.", "A", "Argumentar", "detecta_el_error")


def e7_dibuja(r):
    v = r.randint(1, 12)
    op = r.choice(["<=", ">"])
    return E("Describe cómo se dibuja en la recta numérica la solución de la inecuación.", f"$x{SIM[op]}{v}$",
             f"Círculo \\ro{{{'cerrado' if op == '<=' else 'abierto'}}} en ${v}$ y flecha hacia la \\ro{{{'izquierda' if op == '<=' else 'derecha'}}}.",
             "B", "Representar", "representacion")


def s7_lee(r):
    v = r.randint(2, 15)
    return S(f"En la recta numérica hay un círculo cerrado en ${v}$ y una flecha hacia la derecha. ¿Qué inecuación representa?", f"$x\\geq{v}$",
             [(f"$x>{v}$", "el círculo cerrado incluye el borde"), (f"$x\\leq{v}$", "invierte el sentido de la flecha"), (f"$x<{v}$", "invierte el sentido y excluye el borde")],
             "Cerrado: incluye el borde. Flecha a la derecha: mayores.", "B", "Representar")


def s7_neg(r):
    a, b = r.randint(2, 6), r.randint(2, 8)
    return S(f"¿Cuál es la solución de $\\dfrac{{x}}{{{a}}}\\leq-{b}$?", f"$x\\leq-{a * b}$",
             [(f"$x\\leq{a * b}$", "olvida el signo"), (f"$x\\leq-{fr(F(b, a))}$", "divide en vez de multiplicar"), (f"$x\\geq-{a * b}$", "invierte el sentido sin razón")],
             f"Se multiplica por ${a}$ (positivo): $x\\leq-{a * b}$.", "M")


def s7_cuantos(r):
    a, b = r.randint(2, 4), r.randint(2, 5)
    v = a * b
    return S(f"¿Cuántos números naturales (incluido el $0$) cumplen $\\dfrac{{x}}{{{a}}}<{b}$?", f"${v}$",
             [(f"${v + 1}$", "incluye el borde"), (f"${b}$", "no multiplica por el divisor"), (f"${v - 1}$", "no cuenta el $0$")],
             f"$x<{v}$: son $0,1,\\dots,{v - 1}$, es decir, ${v}$ números.", "A")


# ================================================================== 08 · modelar
FRASES = [("El doble de un número disminuido en {b} es {c}.", lambda x, b: 2 * x - b, "2x-{b}={c}", "M"),
          ("Un número aumentado en {b} es igual a {c}.", lambda x, b: x + b, "x+{b}={c}", "B"),
          ("La mitad de un número más {b} es {c}.", lambda x, b: x // 2 + b, "\\dfrac{{x}}{{2}}+{b}={c}", "M"),
          ("El triple de un número más {b} es {c}.", lambda x, b: 3 * x + b, "3x+{b}={c}", "B"),
          ("Si a un número le resto {b}, obtengo {c}.", lambda x, b: x - b, "x-{b}={c}", "B"),
          ("El cuádruple de un número, menos {b}, es {c}.", lambda x, b: 4 * x - b, "4x-{b}={c}", "M")]


def _frase(k):
    texto, f, ec, d = FRASES[k]

    def t(r):
        x = r.randint(2, 12) * 2
        b = r.randint(1, 9)
        c = f(x, b)
        if c <= 0:
            return None
        return E("Escribe la ecuación que representa la frase y resuélvela.", "«" + texto.format(b=f"${b}$", c=f"${c}$") + "»",
                 f"$\\ro{{{ec.format(b=b, c=c)}}}$; $x=\\ro{{{x}}}$.", d, "Modelar", "representacion")
    t.__name__ = f"e8_frase{k}"
    return t


def e8_inventa(r):
    a, b = r.randint(2, 5), r.randint(2, 9) * 100
    return E("Inventa una situación que se represente con la inecuación y explica qué significa la solución.", f"${a}x+{num(b)}\\leq{num(b + a * 1000)}$",
             f"Ejemplo: comprar ${a}$ artículos iguales y uno de ${plata(b)}$ sin pasar de ${plata(b + a * 1000)}$. $x\\leq\\ro{{1000}}$: cada artículo cuesta a lo más ${plata(1000)}$.",
             "A", "Modelar", "problema_no_rutinario")


def s8_frase(r):
    b, x = r.randint(2, 9), r.randint(2, 12)
    c = 2 * x - b
    return S(f"«El doble de un número disminuido en ${b}$ es ${c}$». ¿Qué ecuación representa la frase?", f"$2x-{b}={c}$",
             [(f"$2(x-{b})={c}$", "resta antes de duplicar"), (f"$2x+{b}={c}$", "suma en vez de restar"), (f"$x-2\\cdot{b}={c}$", "duplica el número que se resta")],
             f"Primero el doble ($2x$) y luego se resta ${b}$.", "M", "Modelar")


def s8_inec(r):
    a, b = r.randint(2, 6), r.randint(10, 50)
    return S(f"«Un número multiplicado por ${a}$ no supera ${b}$». ¿Qué inecuación lo representa?", f"${a}x\\leq{b}$",
             [(f"${a}x<{b}$", f"excluye el caso igual a ${b}$"), (f"${a}x\\geq{b}$", "invierte el sentido"), (f"$x+{a}\\leq{b}$", "suma en vez de multiplicar")],
             "«No supera» significa menor o igual.", "M", "Modelar")


def s8_sit(r):
    p, f = r.randint(3, 9) * 100, r.randint(2, 6) * 1000
    t = f + p * r.randint(3, 9)
    return S(f"Un plan cobra ${plata(f)}$ fijos más ${plata(p)}$ por minuto. Con $x$ minutos se pagó ${plata(t)}$. ¿Qué ecuación lo representa?",
             f"${num(p)}x+{num(f)}={num(t)}$", [(f"${num(f)}x+{num(p)}={num(t)}$", "intercambia el cobro fijo y el variable"),
                                                (f"${num(p + f)}x={num(t)}$", "multiplica también el cobro fijo"), (f"${num(p)}x={num(t)}$", "olvida el cobro fijo")],
             "Lo fijo se suma una vez; lo variable se multiplica por los minutos.", "A", "Modelar")


def s8_frase_fr(r):
    b, x = r.randint(2, 9), r.randint(2, 10) * 3
    c = x // 3 + b
    return S(f"«La tercera parte de un número, aumentada en ${b}$, es ${c}$». ¿Cuál es el número?", f"${x}$",
             [(f"${3 * c + b}$", "suma el número en vez de restarlo"), (f"${fr(F(c - b, 3))}$", "divide en vez de multiplicar"), (f"${3 * c}$", "no resta el número")],
             f"$\\dfrac{{x}}{{3}}+{b}={c}$, $\\dfrac{{x}}{{3}}={c - b}$, $x={x}$.", "M", "Modelar")


# ================================================================== 09 · problemas
def e9_consecutivos(r):
    n = r.randint(5, 30)
    return E("Plantea una ecuación, resuélvela y comprueba.", f"La suma de dos números naturales consecutivos es ${2 * n + 1}$. ¿Cuáles son?",
             f"$x+(x+1)={2 * n + 1}$; $x={n}$: \\ro{{{n} y {n + 1}}}.", "M", "Modelar", "problema_rutinario")


def e9_edad(r):
    h, d = r.randint(6, 14), r.randint(20, 32)
    return E("Plantea una ecuación, resuélvela y responde con una oración.",
             f"Una madre tiene ${d}$ años más que su hija y entre las dos suman ${2 * h + d}$ años. ¿Cuántos años tiene la hija?",
             f"$x+(x+{d})={2 * h + d}$; $2x={2 * h}$; $x=\\ro{{{h}}}$ años.", "A", "Modelar", "problema_no_rutinario")


def e9_ahorro(r):
    a, s, m = r.randint(2, 8) * 1000, r.randint(2, 6) * 1000, r.randint(3, 10)
    return E("Plantea una ecuación, resuélvela y responde con una oración.",
             f"Pedro tiene ${plata(a)}$ y ahorra ${plata(s)}$ cada semana. ¿En cuántas semanas tendrá ${plata(a + s * m)}$?",
             f"${num(s)}x+{num(a)}={num(a + s * m)}$; $x=\\ro{{{m}}}$ semanas.", "M", "Modelar", "problema_rutinario")


def e9_perim(r):
    an, ex = r.randint(3, 12), r.randint(2, 8)
    p = 2 * an + 2 * (an + ex)
    return E("Plantea una ecuación con el perímetro y encuentra las medidas del rectángulo.",
             f"El largo de un rectángulo mide ${ex}$ cm más que el ancho y su perímetro es ${p}$ cm.",
             f"$2x+2(x+{ex})={p}$; $4x={p - 2 * ex}$; ancho $\\ro{{{an}}}$ cm y largo $\\ro{{{an + ex}}}$ cm.", "A", "Modelar", "problema_no_rutinario")


def e9_nota(r):
    s, n = r.randint(4, 7), 3
    m = r.randint(48, 60)
    tot = 4 * 50 if False else None
    falta = 4 * 5 - 15
    return E("Plantea una inecuación y responde.", "Con notas $4{,}5$, $5{,}0$ y $5{,}5$, ¿qué nota necesita Sofía en la cuarta prueba para que su promedio sea al menos $5{,}0$?",
             "$\\dfrac{15+x}{4}\\geq5$; $15+x\\geq20$; $\\ro{x\\geq5{,}0}$.", "A", "Modelar", "problema_no_rutinario") if r.random() < 2 else None


def e9_lapices(r):
    a, b, x = r.randint(3, 6), r.randint(2, 5), r.randint(300, 900) // 100 * 100
    t = a * x + b * 500
    return E("Plantea una ecuación, resuélvela y responde con una oración.",
             f"Se compraron ${a}$ lápices iguales y ${b}$ gomas de ${plata(500)}$; se pagó ${plata(t)}$. ¿Cuánto costó cada lápiz?",
             f"${a}x+{num(b * 500)}={num(t)}$; $x=\\ro{{{num(x)}}}$ pesos.", "M", "Modelar", "problema_rutinario")


def s9_consec(r):
    n = r.randint(5, 30)
    return S(f"La suma de tres números naturales consecutivos es ${3 * n + 3}$. ¿Cuál es el mayor?", f"${n + 2}$",
             [(f"${n}$", "da el menor"), (f"${n + 1}$", "da el del medio"), (f"${n + 3}$", "suma uno de más")],
             f"$x+(x+1)+(x+2)={3 * n + 3}$, $x={n}$; el mayor es ${n + 2}$.", "M", "Modelar")


def s9_ahorro(r):
    a, s, m = r.randint(2, 8) * 1000, r.randint(2, 6) * 1000, r.randint(3, 10)
    t = a + s * m
    return S(f"Tienes ${plata(a)}$ y ahorras ${plata(s)}$ por semana. ¿En cuántas semanas tendrás ${plata(t)}$?", f"${m}$",
             [(f"${fr(F(t, s))}$", "no descuenta lo que ya tienes"), (f"${fr(F(t + a, s))}$", "suma lo que tienes"), (f"${m + 1}$", "cuenta la semana inicial")],
             f"${num(s)}x+{num(a)}={num(t)}$, $x={m}$.", "M", "Modelar")


def s9_perim(r):
    an, ex = r.randint(3, 12), r.randint(2, 8)
    p = 4 * an + 2 * ex
    return S(f"El largo de un rectángulo mide ${ex}$ cm más que el ancho y su perímetro es ${p}$ cm. ¿Cuánto mide el ancho?", f"${an}$ cm",
             [(f"${an + ex}$ cm", "da el largo"), (f"${fr(F(p - ex, 4))}$ cm", f"resta ${ex}$ una sola vez"), (f"${fr(F(p, 4))}$ cm", "olvida la diferencia entre largo y ancho")],
             f"$2x+2(x+{ex})={p}$, $4x={p - 2 * ex}$, $x={an}$.", "A", "Modelar")


def s9_edad(r):
    h, d = r.randint(6, 14), r.randint(20, 32)
    return S(f"Un padre tiene ${d}$ años más que su hijo y juntos suman ${2 * h + d}$ años. ¿Cuántos años tiene el hijo?", f"${h}$",
             [(f"${h + d}$", "da la edad del padre"), (f"${fr(F(2 * h + d, 2))}$", "reparte la suma en partes iguales"), (f"${2 * h}$", "no divide por dos")],
             f"$x+(x+{d})={2 * h + d}$, $x={h}$.", "A", "Modelar")


# ------------------------------------------------------------------ plantillas adicionales
def e2_doble(r):
    a, x0 = r.randint(2, 9), r.randint(2, 12)
    return E("Encuentra el valor de $x$ y luego calcula el valor pedido.", f"Si ${a}x={a * x0}$, ¿cuánto vale $x+10$?",
             f"$x={x0}$, así $x+10=\\ro{{{x0 + 10}}}$.", "M")


def s2_falta(r):
    a, x0 = r.randint(3, 12), r.randint(2, 9)
    return S(f"¿Qué número debe ir en el recuadro para que $\\square\\cdot x={a * x0}$ tenga solución $x={x0}$?", f"${a}$",
             [(f"${a * x0 - x0}$", "resta en vez de dividir"), (f"${a * x0 * x0}$", "multiplica en vez de dividir"), (f"${a + 1}$", "se equivoca al dividir")],
             f"$\\square={a * x0}:{x0}={a}$.", "M")


def e3_reparto(r):
    a, b = r.randint(3, 8), r.randint(4, 15) * 100
    return E("Plantea una ecuación de la forma $\\dfrac{x}{a}=b$, resuélvela y responde.",
             f"Un premio se repartió en partes iguales entre ${a}$ ganadores y cada uno recibió ${plata(b)}$. ¿De cuánto era el premio?",
             f"$\\dfrac{{x}}{{{a}}}={num(b)}$; $x=\\ro{{{num(a * b)}}}$ pesos.", "B", "Modelar", "problema_rutinario")


def e4_dos_pasos_texto(r):
    a, x0, b = r.randint(2, 6), r.randint(2, 9), r.randint(3, 15)
    return E("Encuentra el número pensado planteando una ecuación.", f"Pienso un número, le resto ${b}$ al multiplicarlo por ${a}$ y obtengo ${a * x0 - b}$.",
             f"${a}x-{b}={a * x0 - b}$; $x=\\ro{{{x0}}}$.", "M", "Modelar", "problema_rutinario")


def e5_ordena(r):
    xs = r.sample(range(-9, 10), 4)
    return E("Ordena los números de menor a mayor usando el signo $<$.", ",\\ ".join(f"${x}$" for x in xs),
             "$\\ro{" + "<".join(map(str, sorted(xs))) + "}$", "B", "Representar", "representacion")


def s5_sat(r):
    a, b = r.randint(2, 6), r.randint(10, 30)
    ok = b // a + 1
    return S(f"¿Cuál de los siguientes valores cumple ${a}x>{b}$?", f"${ok}$",
             [(f"${b // a}$" if a * (b // a) != b else f"${b // a - 1}$", "su producto no supera el número"), (f"${fr(F(b, a))}$" if b % a else "$0$", "da el borde, que no cumple"),
              ("$1$", "elige el menor natural sin comprobar")], f"${a}\\cdot{ok}={a * ok}>{b}$.", "M")


def e6_tabla(r):
    a, b = r.randint(2, 6), r.randint(8, 30)
    vals = list(range(1, 6))
    return E("Completa la tabla con el valor de $" + f"{a}x$ y marca los valores de $x$ que cumplen ${a}x\\leq{b}$.",
             "$x=1,\\ 2,\\ 3,\\ 4,\\ 5$", "Valores $" + ";\\ ".join(str(a * v) for v in vals) + "$; cumplen $\\ro{"
             + ",\\ ".join(str(v) for v in vals if a * v <= b) + "}$.", "B", "Representar", "representacion") if a <= b else None


def e2_cuadrado(r):
    x0 = r.randint(3, 25)
    return E("Plantea una ecuación de la forma $ax=b$ con el perímetro y encuentra el lado del cuadrado.",
             f"Un cuadrado tiene ${4 * x0}$ cm de perímetro.", f"$4x={4 * x0}$; $x=\\ro{{{x0}}}$ cm.", "B", "Modelar", "problema_rutinario")


def e3_curso(r):
    a, b = r.choice([(2, "La mitad"), (3, "Un tercio"), (4, "Un cuarto"), (5, "Un quinto")]), r.randint(3, 9)
    return E("Plantea una ecuación de la forma $\\dfrac{x}{a}=b$ y encuentra cuántos estudiantes tiene el curso.",
             f"{a[1]} de los estudiantes de un curso, que son ${b}$, participa en el coro.",
             f"$\\dfrac{{x}}{{{a[0]}}}={b}$; $x=\\ro{{{a[0] * b}}}$ estudiantes.", "M", "Modelar", "problema_rutinario")


def e6_ascensor(r):
    c, p = r.randint(30, 60) * 10, r.randint(6, 9) * 10
    return E("Plantea una inecuación, resuélvela y responde con el número natural adecuado.",
             f"Un ascensor soporta a lo más ${c}$ kg. ¿Cuántas personas de ${p}$ kg pueden subir como máximo?",
             f"${p}x\\leq{c}$; $x\\leq{num(c / p, 2)}$: como máximo \\ro{{{c // p}}} personas.", "M", "Modelar", "problema_rutinario")


PLANTILLAS = {
    1: {"ej": [e1_completa, e1_tabla, e1_dos_lados, e1_inventa, e1_balanza_dos, e1_ninguna], "sm": [s1_cual_cumple, s1_balanza, s1_misma, s1_no_es]},
    2: {"ej": [e2_doble, e2_verbal, e2_reparto, e2_compara, e2_negativo, e2_cuadrado, e2_area], "sm": [s2_falta, s2_reparto, s2_negativo, s2_area, s2_cual_mayor]},
    3: {"ej": [e3_reparto, e3_mitad, e3_negativo, e3_curso, e3_tiempo, e3_comprueba, e3_compara], "sm": [s3_frase, s3_negativo, s3_ecuacion, s3_mas1]},
    4: {"ej": [e4_dos_pasos_texto, e4_resta, e4_constante_izq, e4_derecha, e4_fraccion, e4_plan, e4_negativa], "sm": [s4_derecha, s4_resta, s4_gimnasio, s4_paso]},
    5: {"ej": [e5_ordena, e5_traduce, e5_verdadero, e5_lista, e5_situacion, e5_contraejemplo], "sm": [s5_sat, s5_traduce, s5_cuantos, s5_falsa]},
    6: {"ej": [e6_tabla, e6_naturales, e6_derecha, e6_ascensor, e6_dinero, e6_compara], "sm": [s6_menor, s6_max, s6_sol]},
    7: {"ej": [e7_recta_lee, e7_dibuja, e7_negativo, e7_intervalo, e7_bolsa, e7_error], "sm": [s7_lee, s7_neg, s7_cuantos]},
    8: {"ej": [_frase(k) for k in range(len(FRASES))] + [e8_inventa], "sm": [s8_frase, s8_inec, s8_frase_fr, s8_sit]},
    9: {"ej": [e9_consecutivos, e9_ahorro, e9_lapices, e9_perim, e9_edad, e9_nota], "sm": [s9_consec, s9_ahorro, s9_perim, s9_edad]},
}
