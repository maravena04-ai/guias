"""Regla 30 · 7B-NUM-PORC (porcentajes, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as F

from util import E, S, num, plata


def t(q):
    q = F(q)
    return str(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def pc(x):
    return f"{num(x)}\\%"


# 01 · representación
def e1_tabla(r):
    tot, k = r.choice([20, 25, 50]), None
    k = r.randint(3, tot - 3)
    return E("Escribe qué porcentaje del total representa la parte indicada.", f"${k}$ de ${tot}$ cuadrados pintados", f"$\\dfrac{{{k}}}{{{tot}}}=\\dfrac{{{k * 100 // tot}}}{{100}}=\\ro{{{pc(k * 100 // tot)}}}$", "B", "Representar")


def e1_falta(r):
    p = r.randint(5, 95)
    return E("Calcula qué porcentaje falta para completar el total.", f"Ya se pintó el ${pc(p)}$ de una pared.", f"$100\\%-{pc(p)}=\\ro{{{pc(100 - p)}}}$", "B")


def e1_dibuja(r):
    p = r.choice([10, 20, 25, 40, 50, 75])
    return E("Indica cuántos cuadrados hay que pintar en una cuadrícula de $20$ para representar el porcentaje.", f"${pc(p)}$", f"$\\ro{{{p * 20 // 100}}}$ cuadrados.", "M", "Representar", "representacion")


def e1_curso(r):
    tot = r.choice([20, 25, 40, 50])
    k = r.randint(2, tot - 2)
    if (k * 100) % tot:
        return None
    return E("Escribe el porcentaje de estudiantes que cumple la condición.", f"En un curso de ${tot}$ estudiantes, ${k}$ viven cerca del colegio.",
             f"$\\ro{{{pc(k * 100 // tot)}}}$", "M", "Modelar", "problema_rutinario")


def e1_dos(r):
    a, b = r.randint(10, 40), r.randint(10, 40)
    return E("Calcula qué porcentaje de la cuadrícula de $100$ queda sin color.", f"${a}$ cuadrados azules y ${b}$ verdes", f"$\\ro{{{pc(100 - a - b)}}}$", "B")


def e1_compara(r):
    a, b = r.randint(30, 70), r.randint(30, 70)
    if a == b:
        return None
    return E("Decide qué cuadrícula de $100$ tiene más superficie pintada y en cuántos puntos porcentuales.", f"Cuadrícula A: ${a}$ pintados; cuadrícula B: ${b}$ pintados.",
             f"\\ro{{{'A' if a > b else 'B'}}}, por ${abs(a - b)}$ puntos.", "B", "Argumentar")


def e1_recta(r):
    p = r.choice([20, 25, 40, 60, 75, 80])
    return E("Indica en qué lugar de una cinta de $1$ m queda la marca del porcentaje.", f"${pc(p)}$ de la cinta", f"A $\\ro{{{p}}}$ cm del inicio.", "B", "Representar")


def s1_falta(r):
    p = r.randint(5, 95)
    return S(f"Se ha leído el ${pc(p)}$ de un libro. ¿Qué porcentaje falta?", f"${pc(100 - p)}$", [(f"${pc(p)}$", "da lo leído"), (f"${pc(abs(50 - p))}$", "compara con la mitad"), (f"${pc(100 + p if p < 50 else 200 - p)}$", "suma al total")],
             f"$100\\%-{pc(p)}$.", "B")


def s1_veinte(r):
    tot = r.choice([20, 25, 50])
    k = r.randint(2, tot - 2)
    return S(f"En una cuadrícula de ${tot}$ cuadrados se pintan ${k}$. ¿Qué porcentaje queda sin pintar?", f"${pc((tot - k) * 100 // tot)}$",
             [(f"${pc(k * 100 // tot)}$", "da lo pintado"), (f"${pc(tot - k)}$", "no lleva a base 100"), (f"${pc(k)}$", "usa los cuadrados pintados como porcentaje")], f"Sin pintar: ${tot - k}$ de ${tot}$.", "M", "Representar")


def s1_cinta(r):
    p = r.choice([20, 25, 40, 60, 75])
    return S(f"¿A cuántos centímetros del inicio de una cinta de $2$ m queda la marca del ${pc(p)}$?", f"${p * 2}$ cm",
             [(f"${p}$ cm", "usa una cinta de $1$ m"), (f"${200 - 2 * p}$ cm", "mide desde el final"), (f"${p // 2}$ cm", "divide en vez de multiplicar")], f"${pc(p)}$ de $200$ cm.", "M", "Representar")


def s1_cuadros(r):
    p = r.choice([10, 20, 25, 40, 50, 75])
    return S(f"¿Cuántos cuadrados de una cuadrícula de $20$ hay que pintar para representar el ${pc(p)}$?", f"${p * 20 // 100}$",
             [(f"${p}$", "pinta tantos cuadrados como el porcentaje"), (f"${20 - p * 20 // 100}$", "da los que no se pintan"), (f"${p // 2}$" if p // 2 != p * 20 // 100 else f"${p // 4}$", "divide el porcentaje por 2")],
             f"${pc(p)}$ de $20$.", "M", "Representar")


def s1_curso(r):
    tot = r.choice([20, 25, 50])
    k = r.randint(2, tot - 2)
    return S(f"En un curso de ${tot}$ estudiantes, ${k}$ tienen mascota. ¿Qué porcentaje tiene mascota?", f"${pc(k * 100 // tot)}$",
             [(f"${pc(k)}$", "usa la cantidad como porcentaje"), (f"${pc(100 - k * 100 // tot)}$", "da el porcentaje sin mascota"), (f"${pc(k * tot // 10)}$" if k * tot // 10 != k * 100 // tot else f"${pc(k + 10)}$", "multiplica mal")],
             f"$\\dfrac{{{k}}}{{{tot}}}=\\dfrac{{{k * 100 // tot}}}{{100}}$.", "B", "Modelar") if (k * 100) % tot == 0 else None


def s1_dos(r):
    a, b = r.randint(10, 40), r.randint(10, 40)
    return S(f"En una cuadrícula de $100$ cuadrados, ${a}$ son rojos y ${b}$ verdes. ¿Qué porcentaje no tiene color?", f"${pc(100 - a - b)}$",
             [(f"${pc(a + b)}$", "da el porcentaje con color"), (f"${pc(100 - a)}$", "resta solo los rojos"), (f"${pc(100 - b)}$", "resta solo los verdes")], "Se resta del total.", "B")


# 02 · fracción y decimal
def e2_desde_dec(r):
    d = r.choice([0.3, 0.45, 0.08, 0.125, 0.6, 0.02])
    return E("Escribe el decimal como porcentaje y como fracción irreductible.", f"${num(d)}$", f"$\\ro{{{pc(round(d * 100, 1))}}}$ y $\\ro{{{t(F(d).limit_denominator(1000))}}}$", "B")


def e2_desde_frac(r):
    q = r.choice([F(1, 4), F(3, 5), F(7, 20), F(1, 8), F(9, 25), F(3, 2)])
    return E("Escribe la fracción como decimal y como porcentaje.", f"${t(q)}$", f"$\\ro{{{num(float(q))}}}$ y $\\ro{{{pc(float(q) * 100)}}}$", "B")


def e2_tabla(r):
    qs = r.sample([F(1, 2), F(1, 4), F(3, 4), F(1, 5), F(1, 10), F(2, 5)], 3)
    return E("Completa la tabla con la fracción, el decimal y el porcentaje de cada valor.", ",\\ ".join(f"${t(q)}$" for q in qs),
             "; ".join(f"${t(q)}={num(float(q))}=\\ro{{{pc(float(q) * 100)}}}$" for q in qs), "M", "Representar", "representacion")


def e2_ordena(r):
    vals = r.sample([("\\dfrac{1}{4}", 25), ("0{,}3", 30), ("28\\%", 28), ("\\dfrac{2}{5}", 40), ("0{,}35", 35), ("33\\%", 33)], 3)
    return E("Ordena de menor a mayor, convirtiendo todo a porcentaje.", ",\\ ".join(f"${v}$" for v, _ in vals),
             "$\\ro{" + "<".join(v for v, _ in sorted(vals, key=lambda x: x[1])) + "}$", "M")


def e2_mayor100(r):
    q = r.choice([F(5, 4), F(3, 2), F(7, 5), F(9, 4)])
    return E("Escribe la fracción como porcentaje; observa que es mayor que $100\\%$.", f"${t(q)}$", f"$\\ro{{{pc(float(q) * 100)}}}$", "M")


def e2_error(r):
    return E("Revisa la conversión y corrígela.", "Isidora escribió $0{,}5=5\\%$.", "$0{,}5=\\dfrac{50}{100}=\\ro{50\\%}$: multiplicó por $10$ en vez de por $100$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e2_mitad(r):
    p = r.choice([12.5, 2.5, 37.5, 0.5])
    return E("Escribe el porcentaje con decimales como fracción irreductible.", f"${pc(p)}$", f"$\\ro{{{t(F(p).limit_denominator(1000) / 100)}}}$", "A")


def s2_dec(r):
    d = r.choice([0.3, 0.45, 0.08, 0.6, 0.02])
    return S(f"¿Qué porcentaje es ${num(d)}$?", f"${pc(round(d * 100))}$", [(f"${pc(d)}$", "no multiplica por $100$"), (f"${pc(round(d * 10, 1))}$", "multiplica por $10$"), (f"${pc(round(d * 1000))}$", "multiplica por $1.000$")],
             f"${num(d)}\\cdot100$.", "B")


def s2_orden(r):
    vals = r.sample([("\\dfrac{1}{4}", 25), ("0{,}3", 30), ("28\\%", 28), ("\\dfrac{2}{5}", 40), ("0{,}35", 35)], 3)
    s = sorted(vals, key=lambda x: x[1])
    ok = "<".join(v for v, _ in s)
    return S("¿Cuál es el orden de menor a mayor?", f"${ok}$",
             [(f"${'<'.join(v for v, _ in reversed(s))}$", "ordena de mayor a menor"), (f"${s[1][0]}<{s[0][0]}<{s[2][0]}$", "compara mal los dos menores"), (f"${s[0][0]}<{s[2][0]}<{s[1][0]}$", "compara mal los dos mayores")],
             "Se convierte todo a porcentaje.", "M")


def s2_mayor(r):
    q = r.choice([F(5, 4), F(3, 2), F(7, 5)])
    return S(f"¿Qué porcentaje es ${t(q)}$?", f"${pc(float(q) * 100)}$", [(f"${pc(float(q))}$", "no multiplica por $100$"), (f"${pc(100 - (float(q) * 100 - 100))}$", "resta lo que excede"), (f"${pc(q.numerator * 10)}$", "multiplica solo el numerador")],
             f"${t(q)}={num(float(q))}$.", "M")


def s2_mitad(r):
    return S("¿Qué fracción irreductible es $12{,}5\\%$?", "$\\dfrac{1}{8}$", [("$\\dfrac{125}{100}$", "omite la coma"), ("$\\dfrac{1}{4}$", "duplica"), ("$\\dfrac{12}{5}$", "lee la coma como fracción")],
             "$12{,}5\\%=\\dfrac{12{,}5}{100}=\\dfrac{1}{8}$.", "A") if r.random() < 2 else None


def s2_error(r):
    return S("¿Cuál de las siguientes igualdades es correcta?", "$0{,}05=5\\%$", [("$0{,}5=5\\%$", "multiplica por 10"), ("$\\dfrac{1}{5}=5\\%$", "usa el denominador como porcentaje"), ("$5=5\\%$", "olvida dividir por 100")],
             "$0{,}05=\\dfrac{5}{100}$.", "M", "Argumentar") if r.random() < 2 else None


# 03 · porcentajes de referencia
def e3_explica(r):
    p, n = r.choice([(25, 80), (50, 64), (10, 450), (75, 40)]), None
    p, n = p
    como = {25: "dividir por $4$", 50: "dividir por $2$", 10: "dividir por $10$", 75: "dividir por $4$ y multiplicar por $3$"}[p]
    return E("Explica cómo se calcula mentalmente y da el resultado.", f"${pc(p)}$ de ${n}$", f"Se puede {como}: $\\ro{{{num(p * n / 100)}}}$.", "B", "Argumentar")


def e3_fraccion(r):
    p = r.choice([50, 25, 10, 20, 75])
    return E("Escribe a qué fracción simple corresponde el porcentaje de referencia.", f"${pc(p)}$", f"$\\ro{{{t(F(p, 100))}}}$", "B", "Representar")


def e3_cadena(r):
    n = r.choice([200, 360, 480, 840])
    return E("Calcula el $50\\%$, el $25\\%$ y el $12{,}5\\%$, cada uno como la mitad del anterior.", f"De ${n}$", f"$\\ro{{{num(n / 2)};\\ {num(n / 4)};\\ {num(n / 8)}}}$", "M")


def e3_suma(r):
    n = r.choice([80, 120, 240, 400])
    return E("Calcula el porcentaje como suma de porcentajes de referencia.", f"$60\\%$ de ${n}$ ($50\\%+10\\%$)", f"${num(n / 2)}+{num(n / 10)}=\\ro{{{num(n * 0.6)}}}$", "M")


def e3_resta(r):
    n = r.choice([80, 120, 300, 600])
    return E("Calcula el porcentaje restando porcentajes de referencia.", f"$90\\%$ de ${n}$ ($100\\%-10\\%$)", f"${n}-{num(n / 10)}=\\ro{{{num(n * 0.9)}}}$", "M")


def e3_uno(r):
    n = r.choice([500, 1200, 3400, 800])
    return E("Calcula el $1\\%$ y úsalo para obtener el porcentaje pedido.", f"$7\\%$ de ${num(n)}$", f"$1\\%={num(n / 100)}$; $7\\%=\\ro{{{num(7 * n / 100)}}}$", "M")


def e3_contexto(r):
    p, n = r.choice([(50, 18000), (25, 12000), (10, 35000), (75, 8000)])
    return E("Calcula mentalmente y responde.", f"Un producto de ${plata(n)}$ tiene ${pc(p)}$ de descuento. ¿Cuánto se descuenta?", f"$\\ro{{{plata(int(p * n / 100))}}}$", "B", "Modelar", "problema_rutinario")


def e3_doble(r):
    n = r.choice([40, 60, 90, 150])
    return E("Calcula el $20\\%$ como el doble del $10\\%$.", f"De ${n}$", f"$10\\%={num(n / 10)}$; $20\\%=\\ro{{{num(n / 5)}}}$", "B")


def e3_verifica(r):
    n = r.choice([80, 120, 200])
    return E("Comprueba que el $25\\%$ más el $75\\%$ es el total.", f"Con ${n}$", f"${num(n / 4)}+{num(3 * n / 4)}=\\ro{{{n}}}$", "B", "Argumentar")


def e3_cual(r):
    return E("Explica por qué el $10\\%$ de una cantidad es más fácil de calcular que el $7\\%$.", "$10\\%$ y $7\\%$",
             "Para el $10\\%$ basta \\ro{dividir por $10$}; el $7\\%$ requiere calcular el $1\\%$ y multiplicar por $7$.", "A", "Argumentar") if r.random() < 2 else None


def s3_fraccion(r):
    p = r.choice([25, 20, 75])
    return S(f"Calcular el ${pc(p)}$ de una cantidad es lo mismo que multiplicarla por:", f"${t(F(p, 100))}$",
             [(f"${p}$", "olvida dividir por $100$"), (f"$\\dfrac{{1}}{{{p}}}$", "invierte"), (f"${num(p / 10)}$", "divide por $10$")], f"${pc(p)}={t(F(p, 100))}$.", "B")


def s3_cadena(r):
    n = r.choice([200, 360, 480])
    return S(f"Si el $50\\%$ de una cantidad es ${num(n / 2)}$, ¿cuánto es el $25\\%$?", f"${num(n / 4)}$", [(f"${n}$", "da el total"), (f"${num(n / 2 * 25 / 100)}$" if n / 8 != n / 4 else "$1$", "calcula el 25% del 50%"), (f"${num(n / 2 + n / 4)}$", "suma")],
             "El $25\\%$ es la mitad del $50\\%$.", "M")


def s3_suma(r):
    n = r.choice([80, 120, 240])
    return S(f"¿Cuánto es el $60\\%$ de ${n}$?", f"${num(n * 0.6)}$", [(f"${num(n / 2)}$", "calcula solo el 50%"), (f"${num(n / 10 * 6 + 6)}$", "suma 6"), (f"${num(n * 0.4)}$", "calcula el 40%")],
             f"$50\\%+10\\%={num(n / 2)}+{num(n / 10)}$.", "M")


def s3_uno(r):
    n = r.choice([500, 1200, 800])
    return S(f"Si el $1\\%$ de una cantidad es ${num(n / 100)}$, ¿cuánto es el $7\\%$?", f"${num(7 * n / 100)}$", [(f"${num(n / 100 + 7)}$", "suma 7"), (f"${num(n / 7)}$" if n % 7 == 0 else f"${num(7 * n / 10)}$", "divide o multiplica mal"), (f"${n}$", "da el total")],
             "Se multiplica por $7$.", "M")


def s3_contexto(r):
    p, n = r.choice([(50, 18000), (25, 12000), (10, 35000)])
    return S(f"Un producto de ${plata(n)}$ tiene ${pc(p)}$ de descuento. ¿Cuánto se descuenta?", f"${plata(int(p * n / 100))}$",
             [(f"${plata(n - int(p * n / 100))}$", "da el precio final"), (f"${plata(p * 100)}$", "usa el porcentaje como pesos"), (f"${plata(n // p)}$", "divide por el porcentaje")], "Se calcula el porcentaje del precio.", "B", "Modelar")


def s3_verifica(r):
    return S("El $25\\%$ de una cantidad es $30$. ¿Cuánto es el $75\\%$?", "$90$", [("$60$", "duplica"), ("$120$", "da el total"), ("$105$", "suma 75")], "Es el triple del $25\\%$.", "A") if r.random() < 2 else None


def s3_doble(r):
    n = r.choice([40, 60, 90])
    return S(f"Si el $10\\%$ de una cantidad es ${num(n / 10)}$, ¿cuánto es el $20\\%$?", f"${num(n / 5)}$", [(f"${num(n / 10 + 20)}$", "suma 20"), (f"${num(n / 10 / 2)}$", "divide por 2"), (f"${n}$", "da el total")],
             "El $20\\%$ es el doble del $10\\%$.", "B")


# 04 · cálculo mental
def e4_estrategia(r):
    p, n = r.choice([(15, 400), (35, 200), (45, 600), (5, 820)])
    return E("Escribe una estrategia de cálculo mental con porcentajes de referencia y calcula.", f"${pc(p)}$ de ${n}$",
             f"Por ejemplo, con el $10\\%$ y el $5\\%$: $\\ro{{{num(p * n / 100)}}}$.", "M", "Argumentar")


def e4_propina(r):
    n = r.choice([12000, 18000, 24000, 35000])
    return E("Calcula mentalmente la propina del $10\\%$ y el total a pagar.", f"Consumo de ${plata(n)}$", f"Propina ${plata(n // 10)}$; total $\\ro{{{plata(n + n // 10)}}}$.", "B", "Modelar", "problema_rutinario")


def e4_cinco(r):
    n = r.choice([300, 460, 1200, 880])
    return E("Calcula el $5\\%$ como la mitad del $10\\%$.", f"De ${num(n)}$", f"$10\\%={num(n / 10)}$; $5\\%=\\ro{{{num(n / 20)}}}$", "B")


def e4_aprox(r):
    n = r.randint(190, 210) * 10
    return E("Estima el porcentaje redondeando la cantidad y explica tu estimación.", f"$20\\%$ de ${num(n)}$", f"Con $2{{.}}000$: aproximadamente $\\ro{{400}}$ (exacto ${num(n / 5)}$).", "M", "Argumentar")


def e4_iva(r):
    n = r.choice([10000, 20000, 5000])
    return E("Calcula mentalmente el $19\\%$ como $20\\%$ menos $1\\%$.", f"De ${plata(n)}$", f"${plata(n // 5)}-{plata(n // 100)}=\\ro{{{plata(n * 19 // 100)}}}$", "A")


def s4_propina(r):
    n = r.choice([12000, 18000, 24000])
    return S(f"La cuenta fue ${plata(n)}$ y se deja $10\\%$ de propina. ¿Cuánto se paga en total?", f"${plata(n + n // 10)}$",
             [(f"${plata(n // 10)}$", "da solo la propina"), (f"${plata(n - n // 10)}$", "resta la propina"), (f"${plata(n + 1000)}$", "suma mil pesos")], "Se calcula el porcentaje del precio.", "B", "Modelar")


def s4_cinco(r):
    n = r.choice([300, 460, 1200])
    return S(f"¿Cuánto es el $5\\%$ de ${num(n)}$?", f"${num(n / 20)}$", [(f"${num(n / 10)}$", "calcula el 10%"), (f"${num(n / 5)}$", "divide por 5"), (f"${num(n - 5)}$", "resta 5")], "La mitad del $10\\%$.", "B")


def s4_estrategia(r):
    return S("¿Cuál es una forma correcta de calcular mentalmente el $35\\%$ de una cantidad?", "Sumar el $25\\%$ y el $10\\%$", [("Sumar el $30\\%$ y el $50\\%$", "suma porcentajes que no dan 35"),
                                                                                                                               ("Dividir la cantidad por $35$", "confunde porcentaje con divisor"), ("Restar $35$ a la cantidad", "resta el número")],
             "$25\\%+10\\%=35\\%$.", "M", "Argumentar") if r.random() < 2 else None


def s4_iva(r):
    n = r.choice([10000, 20000])
    return S(f"¿Cuánto es el $19\\%$ de ${plata(n)}$?", f"${plata(n * 19 // 100)}$", [(f"${plata(n // 5)}$", "calcula el 20%"), (f"${plata(n * 19 // 1000)}$", "divide por 1.000"), (f"${plata(n + n * 19 // 100)}$", "suma al total")],
             "$20\\%-1\\%$.", "A")


def s4_aprox(r):
    return S("¿Cuál es la mejor estimación del $10\\%$ de $3{.}980$?", "$400$", [("$40$", "divide por 100"), ("$4{.}000$", "redondea sin calcular el porcentaje"), ("$300$", "redondea mal")],
             "$3{.}980\\approx4{.}000$.", "B") if r.random() < 2 else None


def s4_quince(r):
    n = r.choice([400, 600, 800])
    return S(f"¿Cuánto es el $15\\%$ de ${n}$?", f"${num(0.15 * n)}$", [(f"${num(0.1 * n)}$", "calcula solo el 10%"), (f"${num(0.05 * n)}$", "calcula solo el 5%"), (f"${num(n / 15)}$" if n % 15 == 0 else f"${num(0.25 * n)}$", "divide por 15 o usa 25%")],
             "$10\\%+5\\%$.", "M")


# 05 · porcentaje de una cantidad
def e5_contexto(r):
    p, n = r.choice([(35, 40), (12, 250), (8, 650), (45, 120)])
    return E("Calcula el porcentaje de la cantidad y responde.", f"En un colegio de ${n}$ estudiantes, el ${pc(p)}$ va en bicicleta. ¿Cuántos son?", f"$\\ro{{{num(p * n / 100)}}}$", "M", "Modelar", "problema_rutinario")


def e5_decimal(r):
    p, n = r.choice([(30, 45), (15, 82), (60, 35)])
    return E("Calcula usando la forma decimal del porcentaje.", f"${pc(p)}$ de ${n}$", f"${num(p / 100)}\\cdot{n}=\\ro{{{num(p * n / 100)}}}$", "M")


def e5_dos(r):
    n = r.choice([200, 400, 800])
    a, b = r.choice([(30, 45), (25, 40), (15, 60)])
    return E("Calcula ambos porcentajes y lo que queda.", f"De ${n}$ personas, el ${pc(a)}$ prefiere fútbol y el ${pc(b)}$ básquetbol. ¿Cuántas prefieren otro deporte?",
             f"$\\ro{{{num(n * (100 - a - b) / 100)}}}$", "A", "Modelar", "problema_no_rutinario")


def e5_tiempo(r):
    p = r.choice([25, 75, 10, 40])
    return E("Calcula el porcentaje de una hora en minutos.", f"${pc(p)}$ de una hora", f"$\\ro{{{num(p * 60 / 100)}}}$ minutos", "B", "Modelar")


def e5_grande(r):
    p, n = r.choice([(12, 3500), (18, 45000), (7, 12000)])
    return E("Calcula el porcentaje de la cantidad.", f"${pc(p)}$ de ${num(n)}$ habitantes", f"$\\ro{{{num(p * n // 100)}}}$ habitantes", "M")


def e5_fraccion(r):
    p, n = r.choice([(20, 75), (75, 48), (40, 65)])
    return E("Calcula usando la fracción irreductible del porcentaje.", f"${pc(p)}$ de ${n}$", f"${t(F(p, 100))}\\cdot{n}=\\ro{{{num(p * n / 100)}}}$", "M")


def s5_contexto(r):
    p, n = r.choice([(35, 40), (12, 250), (45, 120)])
    return S(f"En un colegio de ${n}$ estudiantes, el ${pc(p)}$ almuerza en el casino. ¿Cuántos almuerzan en el casino?", f"${num(p * n / 100)}$",
             [(f"${num(n - p * n / 100)}$", "da los que no almuerzan"), (f"${num(p * n / 10)}$", "divide por 10"), (f"${num(n / p, 1)}$", "divide por el porcentaje")], "Se plantea la proporción con $100$.", "M", "Modelar")


def s5_dos(r):
    n = r.choice([200, 400])
    return S(f"De ${n}$ personas, el $30\\%$ prefiere té y el $45\\%$ café. ¿Cuántas prefieren otra bebida?", f"${num(n * 0.25)}$",
             [(f"${num(n * 0.75)}$", "da las que prefieren té o café"), (f"${num(n * 0.55)}$", "resta solo un porcentaje"), ("$25$", "da el porcentaje")], "Queda el $25\\%$.", "A", "Modelar")


def s5_tiempo(r):
    p = r.choice([25, 75, 40])
    return S(f"¿Cuántos minutos son el ${pc(p)}$ de una hora?", f"${num(p * 60 / 100)}$", [(f"${p}$", "usa el porcentaje como minutos"), (f"${num(p * 100 / 60, 1)}$", "invierte"), (f"${60 - int(p * 60 / 100)}$", "da lo que falta")],
             f"${pc(p)}$ de $60$.", "B")


# 06 · proporciones
def e6_razon(r):
    a, b = r.choice([(3, 5), (7, 20), (9, 25), (1, 8)])
    return E("Escribe la razón como porcentaje usando una proporción con $100$.", f"${a}$ de cada ${b}$", f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{100}}$, $x=\\ro{{{num(a * 100 / b)}}}$: ${pc(a * 100 / b)}$", "M", "Representar")


def e6_regla(r):
    tot, p = r.choice([(80, 35), (120, 15), (60, 45)])
    return E("Usa una proporción para calcular el valor del porcentaje.", f"Si $100\\%\\to{tot}$, ¿cuánto corresponde al ${pc(p)}$?", f"$x=\\dfrac{{{tot}\\cdot{p}}}{{100}}=\\ro{{{num(tot * p / 100)}}}$", "M")


def e6_mapa(r):
    a, tot = r.choice([(12, 48), (18, 72), (21, 84)])
    return E("Plantea una proporción para encontrar el porcentaje.", f"${a}$ de ${tot}$ días llovió.", f"$\\dfrac{{{a}}}{{{tot}}}=\\dfrac{{x}}{{100}}$; $x=\\ro{{{num(a * 100 / tot)}}}$\\%", "M", "Modelar")


def e6_receta(r):
    p = r.choice([20, 25, 40])
    tot = r.choice([500, 800, 1200])
    return E("Calcula con una proporción cuántos gramos de azúcar tiene la mezcla.", f"Una mezcla de ${tot}$ g tiene ${pc(p)}$ de azúcar.", f"$\\ro{{{num(tot * p / 100)}}}$ g", "B", "Modelar")


def e6_tabla_inv(r):
    v, p = r.choice([(30, 20), (45, 15), (12, 40)])
    return E("Completa la tabla de proporcionalidad encontrando el $100\\%$.", f"${pc(p)}\\to{v}$, \\ $100\\%\\to\\square$", f"$\\square=\\ro{{{num(v * 100 / p)}}}$", "M")


def s6_razon(r):
    a, b = r.choice([(3, 5), (7, 20), (9, 25), (1, 8)])
    return S(f"Si ${a}$ de cada ${b}$ personas usa lentes, ¿qué porcentaje usa lentes?", f"${pc(a * 100 / b)}$",
             [(f"${pc(a)}$", "usa el número como porcentaje"), (f"${pc(round(b * 100 / a, 1))}$", "invierte la razón"), (f"${pc(b - a)}$", "resta")], "Se plantea la proporción con $100$.", "M")


def s6_tabla(r):
    v, p = r.choice([(30, 20), (45, 15), (12, 40)])
    return S(f"Si el ${pc(p)}$ de una cantidad es ${v}$, ¿cuál es el $100\\%$?", f"${num(v * 100 / p)}$",
             [(f"${num(v * p / 100)}$", "multiplica por el porcentaje"), (f"${v + 100 - p}$", "suma lo que falta al 100"), (f"${v * p}$", "multiplica sin dividir")], "Se plantea la proporción con $100$.", "M")


def s6_receta(r):
    p, tot = r.choice([(20, 500), (25, 800), (40, 1200)])
    return S(f"Una mezcla de ${tot}$ g tiene ${pc(p)}$ de harina. ¿Cuántos gramos de harina tiene?", f"${num(tot * p / 100)}$ g",
             [(f"${num(tot - tot * p / 100)}$ g", "da lo que no es harina"), (f"${p}$ g", "usa el porcentaje como gramos"), (f"${num(tot / p)}$ g", "divide por el porcentaje")], "Se calcula el porcentaje del precio.", "B", "Modelar")


def s6_lluvia(r):
    a, tot = r.choice([(12, 48), (18, 72)])
    return S(f"Llovió ${a}$ de ${tot}$ días. ¿Qué porcentaje de los días llovió?", f"${pc(a * 100 / tot)}$",
             [(f"${pc(a)}$", "usa los días como porcentaje"), (f"${pc(100 - a * 100 / tot)}$", "da los días sin lluvia"), (f"${pc(tot - a)}$", "resta")], "Se plantea la proporción con $100$.", "M", "Modelar")


# 07 · qué porcentaje es
def e7_contexto(r):
    a, b = r.choice([(18, 24), (27, 36), (45, 60), (12, 80)])
    return E("Calcula qué porcentaje es la parte del total y responde.", f"Un equipo ganó ${a}$ de ${b}$ partidos.", f"$\\ro{{{pc(a * 100 / b)}}}$", "M", "Modelar", "problema_rutinario")


def e7_mayor(r):
    a, b = r.choice([(30, 20), (45, 30), (60, 40)])
    return E("Calcula qué porcentaje es el primer número del segundo; observa que es mayor que $100\\%$.", f"${a}$ de ${b}$", f"$\\ro{{{pc(a * 100 / b)}}}$", "A")


# 08 · total
def e8_contexto(r):
    p, v = r.choice([(20, 90), (15, 45), (40, 120)])
    return E("Calcula el total y responde.", f"El ${pc(p)}$ de los socios de un club son ${v}$ personas. ¿Cuántos socios tiene el club?", f"$\\ro{{{num(v * 100 / p)}}}$", "M", "Modelar", "problema_rutinario")


def e8_ahorro(r):
    p, v = r.choice([(10, 5000), (25, 12000), (20, 8000)])
    return E("Calcula el precio original y responde.", f"Con un ${pc(p)}$ de descuento se ahorran ${plata(v)}$. ¿Cuál era el precio original?", f"$\\ro{{{plata(int(v * 100 / p))}}}$", "M", "Modelar", "problema_rutinario")


def e8_queda(r):
    p, v = r.choice([(75, 600), (80, 400), (60, 300)])
    return E("Calcula el total sabiendo qué porcentaje queda.", f"Después de gastar, queda el ${pc(p)}$ del dinero, que son ${plata(v)}$. ¿Cuánto había al principio?", f"$\\ro{{{plata(int(v * 100 / p))}}}$", "A", "Modelar", "problema_no_rutinario")


# 09 · >100% y <1%
def e9_mayor(r):
    p, n = r.choice([(150, 60), (200, 35), (125, 80), (110, 300)])
    return E("Calcula el porcentaje mayor que $100\\%$ e interpreta el resultado.", f"${pc(p)}$ de ${n}$", f"$\\ro{{{num(p * n / 100)}}}$, que es mayor que ${n}$.", "B")


def e9_menor(r):
    p, n = r.choice([(0.5, 4000), (0.2, 15000), (0.1, 6000), (0.8, 2500)])
    return E("Calcula el porcentaje menor que $1\\%$.", f"${pc(p)}$ de ${num(n)}$", f"$\\ro{{{num(p * n / 100)}}}$", "M")


def e9_crecio(r):
    a, b = r.choice([(40, 60), (25, 75), (50, 120)])
    return E("Calcula qué porcentaje del valor inicial es el valor final.", f"Una planta medía ${a}$ cm y ahora mide ${b}$ cm.", f"$\\ro{{{pc(b * 100 / a)}}}$", "M", "Modelar", "problema_rutinario")


def e9_doble(r):
    n = r.randint(10, 90)
    return E("Explica por qué el $200\\%$ de un número es su doble y verifícalo.", f"Con ${n}$", f"$2\\cdot{n}=\\ro{{{2 * n}}}$: $200\\%=\\dfrac{{200}}{{100}}=2$.", "M", "Argumentar")


def e9_comision(r):
    p, v = r.choice([(0.5, 2000000), (0.3, 1000000), (0.2, 5000000)])
    return E("Calcula la comisión del corredor.", f"Una comisión del ${pc(p)}$ sobre una venta de ${plata(v)}$", f"$\\ro{{{plata(int(p * v / 100))}}}$", "M", "Modelar", "problema_rutinario")


def e9_decimal(r):
    p = r.choice([150, 250, 0.5, 0.25])
    return E("Escribe el porcentaje como número decimal.", f"${pc(p)}$", f"$\\ro{{{num(p / 100)}}}$", "B")


def e9_error(r):
    return E("Revisa el razonamiento y corrígelo.", "Matías dice que el $0{,}5\\%$ de $1{.}000$ es $500$.", "Confundió $0{,}5\\%$ con $50\\%$: $\\dfrac{0{,}5}{100}\\cdot1000=\\ro{5}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def s9_crecio(r):
    a, b = r.choice([(40, 60), (25, 75), (50, 120)])
    return S(f"Una planta creció de ${a}$ cm a ${b}$ cm. ¿Qué porcentaje de la altura inicial es la altura actual?", f"${pc(b * 100 / a)}$",
             [(f"${pc((b - a) * 100 / a)}$", "da el aumento"), (f"${pc(round(a * 100 / b, 1))}$", "invierte"), (f"${pc(b - a)}$", "resta")], "Se plantea la proporción con $100$.", "M", "Modelar")


def s9_decimal(r):
    p = r.choice([150, 250, 0.5])
    return S(f"¿Qué número decimal es ${pc(p)}$?", f"${num(p / 100)}$", [(f"${num(p / 10)}$", "divide por 10"), (f"${num(p)}$", "no divide"), (f"${num(p / 1000)}$", "divide por 1.000")], "Se divide por $100$.", "B")


def s9_comision(r):
    return S("¿Cuánto es el $0{,}5\\%$ de $\\$2{.}000{.}000$?", "$\\$10{.}000$", [("$\\$100{.}000$", "calcula el 5%"), ("$\\$1{.}000$", "calcula el 0,05%"), ("$\\$1{.}000{.}000$", "calcula el 50%")],
             "$\\dfrac{0{,}5}{100}\\cdot2.000.000$.", "M") if r.random() < 2 else None


def s9_error(r):
    return S("¿Cuál afirmación es correcta?", "El $200\\%$ de un número es su doble", [("El $200\\%$ de un número es $200$ veces el número", "no divide por 100"),
                                                                                      ("Un porcentaje nunca puede superar el $100\\%$", "cree que el porcentaje es siempre una parte"), ("El $0{,}5\\%$ es la mitad del número", "confunde con 50%")],
             "$200\\%=2$.", "A", "Argumentar") if r.random() < 2 else None


# 10 · comparación
def s10_cual(r):
    a, b = r.choice([((30, 50), (50, 30)), ((20, 80), (40, 50)), ((25, 60), (30, 40))])
    va, vb = a[0] * a[1] / 100, b[0] * b[1] / 100
    if va == vb:
        return S(f"¿Qué es mayor: el ${pc(a[0])}$ de ${a[1]}$ o el ${pc(b[0])}$ de ${b[1]}$?", "Son iguales",
                 [(f"El ${pc(a[0])}$ de ${a[1]}$", "compara solo los porcentajes"), (f"El ${pc(b[0])}$ de ${b[1]}$", "compara solo las cantidades"), ("No se pueden comparar", "cree que se necesita la misma base")],
                 f"Ambos valen ${num(va)}$.", "M", "Argumentar")
    return S(f"¿Qué es mayor: el ${pc(a[0])}$ de ${a[1]}$ o el ${pc(b[0])}$ de ${b[1]}$?", f"El ${pc(a[0])}$ de ${a[1]}$" if va > vb else f"El ${pc(b[0])}$ de ${b[1]}$",
             [(f"El ${pc(b[0])}$ de ${b[1]}$" if va > vb else f"El ${pc(a[0])}$ de ${a[1]}$", "compara solo un número"), ("Son iguales", "no calcula"), ("No se pueden comparar", "cree que se necesita la misma base")],
             f"${num(va)}$ y ${num(vb)}$.", "M", "Argumentar")


def s10_ofertas(r):
    n = r.choice([20000, 40000])
    return S(f"Un producto cuesta ${plata(n)}$. ¿Qué oferta deja el menor precio?", "$25\\%$ de descuento", [(f"Descuento de ${plata(n // 5)}$", "no compara con el 25%"), ("$\\dfrac{1}{5}$ de descuento", "no convierte la fracción"), ("$15\\%$ de descuento", "elige el menor porcentaje")],
             f"$25\\%$ de ${plata(n)}$ es ${plata(n // 4)}$, el mayor descuento.", "A", "Argumentar")


def s10_cursos(r):
    return S("En el curso A aprobaron $18$ de $24$ estudiantes y en el B, $24$ de $30$. ¿Qué curso tuvo mayor porcentaje de aprobación?", "El B, con $80\\%$",
             [("El A, con $75\\%$", "compara mal los porcentajes"), ("El B, porque aprobaron más estudiantes", "compara cantidades y no porcentajes"), ("Ambos igual", "no calcula")],
             "A: $75\\%$; B: $80\\%$.", "M", "Argumentar") if r.random() < 2 else None


def s10_frac(r):
    return S("¿Qué es mayor: $\\dfrac{3}{8}$ o el $40\\%$?", "El $40\\%$", [("$\\dfrac{3}{8}$", "compara $8$ con $40$"), ("Son iguales", "no convierte"), ("No se pueden comparar", "cree que son distintos tipos de número")],
             "$\\dfrac{3}{8}=37{,}5\\%$.", "M", "Argumentar") if r.random() < 2 else None


def s10_dif(r):
    a, b = r.choice([(35, 28), (60, 45), (18, 12)])
    return S(f"En una encuesta, el ${pc(a)}$ prefiere la opción A y el ${pc(b)}$ la B. ¿Cuántos puntos porcentuales más tiene A?", f"${a - b}$",
             [(f"${a + b}$", "suma"), (f"${num(round(a * 100 / b - 100, 1))}$", "calcula el porcentaje de aumento"), (f"${100 - a}$", "resta de 100")], "Se restan los porcentajes.", "B", "Argumentar")


def s10_mismo(r):
    return S("El $30\\%$ de $50$ comparado con el $50\\%$ de $30$:", "son iguales", [("el primero es mayor", "compara solo los porcentajes"), ("el segundo es mayor", "compara solo las cantidades"), ("no se pueden comparar", "cree que se necesita la misma base")],
             "Ambos son $15$.", "B", "Argumentar") if r.random() < 2 else None


# 11 · gráficos circulares
def e11_porc(r):
    g = r.choice([36, 54, 72, 108, 144, 180])
    return E("Calcula qué porcentaje representa el sector del gráfico circular.", f"Sector de ${g}^\\circ$", f"$\\dfrac{{{g}}}{{360}}=\\ro{{{pc(g * 100 / 360)}}}$", "B")


def e11_cant(r):
    p, n = r.choice([(25, 80), (40, 150), (15, 200)])
    return E("Calcula cuántas personas representa el sector y cuántos grados mide.", f"Encuesta a ${n}$ personas; sector del ${pc(p)}$",
             f"$\\ro{{{num(p * n / 100)}}}$ personas y $\\ro{{{num(p * 360 / 100)}}}^\\circ$.", "M", "Representar")


def e11_falta(r):
    a, b = r.choice([(25, 40), (30, 45), (15, 35)])
    return E("Calcula el porcentaje y los grados del sector que falta en el gráfico circular.", f"Sectores de ${pc(a)}$ y ${pc(b)}$; un tercer sector completa el círculo.",
             f"$\\ro{{{pc(100 - a - b)}}}$ y $\\ro{{{num((100 - a - b) * 3.6)}}}^\\circ$", "M", "Representar")


def e11_tabla(r):
    datos = r.choice([[("fútbol", 12), ("tenis", 6), ("natación", 2)], [("perro", 10), ("gato", 6), ("ave", 4)]])
    tot = sum(v for _, v in datos)
    return E("Completa los porcentajes y los ángulos del gráfico circular para los datos.", ", ".join(f"{n}: ${v}$" for n, v in datos),
             "; ".join(f"{n}: $\\ro{{{pc(v * 100 / tot)}}}$ y ${num(v * 360 / tot)}^\\circ$" for n, v in datos), "A", "Representar", "representacion")


def e11_mitad(r):
    return E("Explica por qué un sector de $180^\\circ$ representa el $50\\%$.", "$180^\\circ$ de $360^\\circ$", "$\\dfrac{180}{360}=\\dfrac{1}{2}=\\ro{50\\%}$: es medio círculo.", "B", "Argumentar") if r.random() < 2 else None


def e11_desde_cant(r):
    k, n = r.choice([(9, 36), (15, 60), (12, 48)])
    return E("Calcula el ángulo del sector que representa la cantidad indicada.", f"${k}$ de ${n}$ personas", f"$\\dfrac{{{k}}}{{{n}}}\\cdot360=\\ro{{{num(k * 360 / n)}}}^\\circ$", "M")


# 12 · aumentos y descuentos
def e12_aumento(r):
    n, p = r.choice([(450000, 5), (12000, 10), (8000, 25)])
    return E("Calcula el nuevo valor después del aumento.", f"${plata(n)}$ con un aumento de ${pc(p)}$", f"${plata(n)}+{plata(n * p // 100)}=\\ro{{{plata(n + n * p // 100)}}}$", "B")


def e12_factor(r):
    n, p = r.choice([(20000, 15), (35000, 20), (60000, 30)])
    return E("Calcula el precio con descuento multiplicando por el porcentaje que se paga.", f"${plata(n)}$ con ${pc(p)}$ de descuento", f"${num((100 - p) / 100)}\\cdot{num(n)}=\\ro{{{plata(n * (100 - p) // 100)}}}$", "M")


def e12_cual(r):
    return E("Decide qué conviene más y justifica con cálculos.", "Un producto de $\\$30{.}000$: $20\\%$ de descuento o $\\$5{.}000$ de descuento.",
             "$20\\%$ de $30{.}000$ es $6{.}000$: \\ro{conviene el 20\\%}.", "M", "Argumentar") if r.random() < 2 else None


def e12_sucesivo(r):
    return E("Calcula el precio final con dos descuentos sucesivos y compáralo con un descuento único del $20\\%$.", "$\\$10{.}000$ con $10\\%$ y luego otro $10\\%$",
             "$9{.}000$ y luego $8{.}100$: \\ro{$\\$8{.}100$}, más caro que con $20\\%$ ($\\$8{.}000$).", "A", "Argumentar", "problema_no_rutinario") if r.random() < 2 else None


def s12_factor(r):
    n, p = r.choice([(20000, 15), (35000, 20)])
    return S(f"¿Por qué número se multiplica ${plata(n)}$ para obtener el precio con ${pc(p)}$ de descuento?", f"${num((100 - p) / 100)}$",
             [(f"${num(p / 100)}$", "multiplica por el descuento"), (f"${100 - p}$", "no divide por 100"), (f"${num(1 + p / 100)}$", "aplica un aumento")], "Se paga el $100\\%-$descuento.", "A")


def s13_iva(r):
    return S("Un artículo cuesta $\\$10{.}000$ sin IVA ($19\\%$). ¿Cuál es su precio con IVA?", "$\\$11{.}900$", [("$\\$1{.}900$", "da solo el IVA"), ("$\\$8{.}100$", "resta el IVA"), ("$\\$10{.}190$", "suma el $1{,}9\\%$")],
             "$10{.}000+1{.}900$.", "B", "Modelar") if r.random() < 2 else None


def s13_nota(r):
    return S("En una prueba de $40$ preguntas se aprueba con el $60\\%$ de respuestas correctas. ¿Cuántas correctas se necesitan como mínimo?", "$24$",
             [("$16$", "calcula el 40%"), ("$60$", "usa el porcentaje"), ("$20$", "usa la mitad")], "$60\\%$ de $40$.", "B", "Modelar") if r.random() < 2 else None


def s13_reparto(r):
    return S("De $\\$600{.}000$, una familia gasta el $35\\%$ en arriendo y el $20\\%$ en comida. ¿Cuánto le queda?", "$\\$270{.}000$",
             [("$\\$330{.}000$", "da lo gastado"), ("$\\$390{.}000$", "resta solo el arriendo"), ("$\\$45{.}000$", "trabaja con porcentajes como pesos")], "Queda el $45\\%$.", "M", "Modelar") if r.random() < 2 else None


def s13_sube(r):
    return S("Un pasaje de $\\$800$ sube a $\\$1{.}000$. ¿En qué porcentaje subió?", "$25\\%$", [("$20\\%$", "divide por el precio final"), ("$200\\%$", "usa el aumento en pesos"), ("$80\\%$", "compara inicial con final")],
             "$\\dfrac{200}{800}=25\\%$.", "A", "Modelar") if r.random() < 2 else None


def s13_descuento(r):
    return S("Una mochila de $\\$25{.}000$ se vende en $\\$20{.}000$. ¿Qué porcentaje de descuento tiene?", "$20\\%$", [("$25\\%$", "divide por el precio rebajado"), ("$5\\%$", "usa los miles"), ("$80\\%$", "da el porcentaje que se paga")],
             "$\\dfrac{5000}{25000}=20\\%$.", "M", "Modelar") if r.random() < 2 else None


def e10_cursos(r):
    a, b, c, d = r.choice([(18, 24, 24, 30), (14, 20, 21, 28), (27, 36, 32, 40)])
    pa, pb = a * 100 / b, c * 100 / d
    return E("Compara usando porcentajes y responde con una oración.", f"En el curso A aprobaron ${a}$ de ${b}$ y en el B, ${c}$ de ${d}$. ¿Qué curso tuvo mejor resultado?",
             f"A: ${pc(pa)}$; B: ${pc(pb)}$: \\ro{{{'el A' if pa > pb else 'el B' if pb > pa else 'iguales'}}}.", "M", "Argumentar", "problema_rutinario")


def e10_ofertas(r):
    n, p, v = r.choice([(30000, 20, 5000), (50000, 15, 8000), (24000, 25, 5000)])
    return E("Decide qué oferta conviene más y justifica con cálculos.", f"Producto de ${plata(n)}$: ${pc(p)}$ de descuento o ${plata(v)}$ de descuento.",
             f"${pc(p)}$ de ${plata(n)}$ es ${plata(n * p // 100)}$: conviene \\ro{{{'el porcentaje' if n * p // 100 > v else 'el monto fijo'}}}.", "M", "Argumentar", "problema_rutinario")


def e10_frac_porc(r):
    q, p = r.choice([(F(3, 8), 40), (F(2, 3), 65), (F(4, 5), 75), (F(1, 6), 15)])
    return E("Decide qué es mayor convirtiendo la fracción a porcentaje.", f"${t(q)}$ o el ${pc(p)}$",
             f"${t(q)}={pc(round(float(q) * 100, 1))}$: es mayor \\ro{{{'la fracción' if float(q) * 100 > p else 'el porcentaje'}}}.", "M", "Argumentar")


PLANTILLAS = {
    1: {"ej": [e1_tabla, e1_falta, e1_dos, e1_recta, e1_dibuja, e1_curso, e1_compara], "sm": [s1_falta, s1_dos, s1_veinte, s1_cuadros, s1_cinta, s1_curso]},
    2: {"ej": [e2_desde_dec, e2_desde_frac, e2_tabla, e2_ordena, e2_mayor100, e2_mitad, e2_error], "sm": [s2_dec, s2_mayor, s2_orden, s2_mitad, s2_error]},
    3: {"ej": [e3_fraccion, e3_doble, e3_contexto, e3_explica, e3_suma, e3_resta, e3_uno, e3_cadena, e3_verifica, e3_cual], "sm": [s3_fraccion, s3_doble, s3_contexto, s3_suma, s3_uno, s3_cadena, s3_verifica]},
    4: {"ej": [e4_cinco, e4_propina, e4_estrategia, e4_aprox, e4_iva], "sm": [s4_cinco, s4_propina, s4_aprox, s4_quince, s4_estrategia, s4_iva]},
    5: {"ej": [e5_tiempo, e5_decimal, e5_fraccion, e5_contexto, e5_grande, e5_dos], "sm": [s5_tiempo, s5_contexto, s5_dos]},
    6: {"ej": [e6_receta, e6_regla, e6_razon, e6_mapa, e6_tabla_inv], "sm": [s6_receta, s6_razon, s6_tabla, s6_lluvia]},
    7: {"ej": [e7_contexto, e7_mayor]},
    8: {"ej": [e8_contexto, e8_ahorro, e8_queda]},
    9: {"ej": [e9_decimal, e9_mayor, e9_menor, e9_crecio, e9_doble, e9_comision, e9_error], "sm": [s9_decimal, s9_crecio, s9_comision, s9_error]},
    10: {"ej": [e10_cursos, e10_ofertas, e10_frac_porc], "sm": [s10_mismo, s10_dif, s10_cual, s10_frac, s10_cursos, s10_ofertas]},
    11: {"ej": [e11_porc, e11_mitad, e11_desde_cant, e11_cant, e11_falta, e11_tabla]},
    12: {"ej": [e12_aumento, e12_factor, e12_cual, e12_sucesivo], "sm": [s12_factor]},
    13: {"sm": [s13_nota, s13_iva, s13_descuento, s13_reparto, s13_sube]},
}
