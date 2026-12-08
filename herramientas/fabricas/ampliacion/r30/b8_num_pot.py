"""Regla 30 · 8B-NUM-POT (potencias de base natural, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def e1_contexto(r):
    b, e = r.choice([(2, 5), (3, 4), (2, 6), (5, 3)])
    return E("Escribe la situación como potencia y calcula su valor.", f"Una bacteria se divide en ${b}$ cada hora. ¿Cuántas hay después de ${e}$ horas si parte una?" if b in (2, 3) else f"Un mensaje se reenvía a ${b}$ personas, y cada una lo reenvía a otras ${b}$, durante ${e}$ rondas.",
             f"$\\ro{{{b}^{e}={num(b ** e)}}}$", "M", "Modelar", "problema_rutinario")


def e1_error(r):
    b, e = r.randint(2, 6), r.randint(3, 4)
    return E("Revisa el cálculo y corrígelo.", f"Diego escribió ${b}^{e}={b * e}$.", f"Multiplicó base por exponente: ${b}^{e}=\\ro{{{num(b ** e)}}}$.", "M", "Argumentar", "detecta_el_error")


def e2_area(r):
    l = r.randint(11, 25)
    return E("Calcula el área del cuadrado como potencia.", f"Un patio cuadrado de ${l}$ m de lado", f"$A={l}^2=\\ro{{{l * l}}}$ m$^2$", "B", "Modelar", "problema_rutinario")


def e2_lado(r):
    l = r.randint(4, 20)
    return E("Encuentra el lado del cuadrado conociendo su área.", f"Área ${l * l}$ cm$^2$", f"$\\ro{{{l}}}$ cm, porque ${l}^2={l * l}$", "B", "Resolver problemas")


def e2_entre(r):
    a = r.randint(10, 150)
    c = [k * k for k in range(1, 15) if a <= k * k <= a + 50]
    return E("Escribe los cuadrados perfectos que hay en el intervalo.", f"Entre ${a}$ y ${a + 50}$", f"$\\ro{{{',\\ '.join(map(str, c)) if c else 'ninguno'}}}$", "M")


def e2_doble(r):
    l = r.randint(2, 9)
    return E("Calcula cuántas veces aumenta el área si el lado se duplica, y verifícalo.", f"Cuadrado de lado ${l}$ cm", f"${l}^2={l * l}$ y ${2 * l}^2={4 * l * l}$: \\ro{{4 veces}}.", "M", "Argumentar")


def e2_suma(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return E("Calcula y compara las dos expresiones.", f"$({a}+{b})^2$ y ${a}^2+{b}^2$", f"${(a + b) ** 2}$ y ${a * a + b * b}$: \\ro{{no son iguales}}.", "A", "Argumentar")


def e2_ultima(r):
    n = r.randint(11, 99)
    return E("Sin calcular todo, indica en qué cifra termina el cuadrado y explica.", f"${n}^2$", f"Termina en $\\ro{{{(n % 10) ** 2 % 10}}}$, la última cifra de ${n % 10}^2$.", "M", "Argumentar")


def e2_baldosas(r):
    l = r.randint(5, 15)
    return E("Calcula cuántas baldosas cuadradas de $1$ m de lado cubren el piso cuadrado.", f"Piso de ${l}$ m de lado", f"${l}^2=\\ro{{{l * l}}}$ baldosas", "B", "Modelar", "problema_rutinario")


def e2_cuadrado_par(r):
    return E("Explica por qué el cuadrado de un número par es siempre múltiplo de $4$.", "$(2k)^2$", "$(2k)^2=4k^2$: \\ro{es múltiplo de $4$}.", "A", "Argumentar") if r.random() < 2 else None


def s2_doble(r):
    l = r.randint(2, 9)
    return S(f"Si el lado de un cuadrado de ${l}$ cm se duplica, ¿cuál es su nueva área?", f"${4 * l * l}$ cm$^2$", [(f"${2 * l * l}$ cm$^2$", "duplica el área"), (f"${2 * l + 2}$ cm$^2$", "suma"), (f"${l * l}$ cm$^2$", "no cambia")],
             f"$({2 * l})^2$.", "M")


def s3_vol(r):
    a = r.randint(2, 9)
    return S(f"Un cubo de ${a}$ cm de arista, ¿cuál es su volumen?", f"${a ** 3}$ cm$^3$", [(f"${3 * a}$ cm$^3$", "multiplica por 3"), (f"${a * a}$ cm$^3$", "eleva al cuadrado"), (f"${6 * a * a}$ cm$^3$", "calcula el área total")],
             f"${a}^3$.", "B")


def s3_arista(r):
    a = r.randint(2, 10)
    return S(f"Un cubo tiene ${a ** 3}$ cm$^3$ de volumen. ¿Cuánto mide su arista?", f"${a}$ cm", [(f"${a ** 3 // 3}$ cm", "divide por 3"), (f"${a * a}$ cm", "da el área de una cara"), (f"${a + 1}$ cm", "se equivoca al buscar el cubo")],
             f"${a}^3={a ** 3}$.", "M")


def s3_cubos(r):
    return S("¿Cuál de los siguientes números es un cubo perfecto?", "$216$", [("$36$", "confunde con cuadrado perfecto"), ("$100$", "confunde con potencia de 10"), ("$18$", "multiplica por 3")],
             "$216=6^3$.", "M") if r.random() < 2 else None


def s3_cajas(r):
    a = r.randint(2, 5)
    return S(f"¿Cuántos cubitos de $1$ cm de arista caben en un cubo de ${a}$ cm de arista?", f"${a ** 3}$", [(f"${a * a}$", "cuenta solo una capa"), (f"${3 * a}$", "multiplica por 3"), (f"${6 * a}$", "cuenta caras")],
             f"${a}^3$.", "B")


def e4_ordena(r):
    xs = r.sample([(2, 5), (5, 2), (3, 3), (4, 2), (2, 4), (3, 2), (6, 2)], 3)
    vals = {f"{b}^{e}": b ** e for b, e in xs}
    if len(set(vals.values())) < 3:
        return None
    return E("Calcula las potencias y ordénalas de menor a mayor.", ",\\ ".join(f"${k}$" for k in vals), "$\\ro{" + "<".join(sorted(vals, key=vals.get)) + "}$", "M")


def e4_sin(r):
    b, e = r.randint(2, 9), r.randint(2, 5)
    return E("Sin calcular, decide qué potencia es mayor y justifica.", f"${b}^{{{e}}}$ y ${b}^{{{e + 1}}}$", f"\\ro{{${b}^{{{e + 1}}}$}}: tiene un factor ${b}$ más.", "B", "Argumentar")


def e4_misma(r):
    e = r.randint(2, 5)
    a, b = r.sample(range(2, 9), 2)
    return E("Sin calcular, decide qué potencia es mayor y justifica.", f"${a}^{e}$ y ${b}^{e}$", f"\\ro{{${max(a, b)}^{e}$}}: mismo exponente y mayor base.", "B", "Argumentar")


def e4_igual(r):
    return E("Muestra que las dos potencias tienen el mismo valor escribiendo la base como potencia.", "$4^3$ y $2^6$", "$4^3=(2^2)^3=2^6=\\ro{64}$", "A", "Argumentar") if r.random() < 2 else None


def e4_falta(r):
    b, e = r.randint(2, 5), r.randint(2, 6)
    return E("Encuentra el exponente que falta.", f"${b}^{{\\square}}={num(b ** e)}$", f"$\\square=\\ro{{{e}}}$", "M", "Resolver problemas", "numero_que_falta")


def e4_cerca(r):
    n = r.randint(100, 900)
    k = round(n ** 0.5)
    return E("Encuentra el cuadrado perfecto más cercano al número.", f"${n}$", f"$\\ro{{{k * k}}}={k}^2$", "M")


def e4_base(r):
    b, e = r.randint(2, 6), r.randint(3, 5)
    return E("Encuentra la base que falta.", f"$\\square^{e}={num(b ** e)}$", f"$\\square=\\ro{{{b}}}$", "M", "Resolver problemas", "numero_que_falta")


def s4_mismo_exp(r):
    e = r.randint(3, 6)
    a, b = r.sample(range(2, 9), 2)
    return S(f"¿Cuál es mayor, ${a}^{e}$ o ${b}^{e}$?", f"${max(a, b)}^{e}$", [(f"${min(a, b)}^{e}$", "compara al revés"), ("Son iguales", "mira solo el exponente"), ("No se puede saber sin calcular", "no usa la base")],
             "Con igual exponente, es mayor la de mayor base.", "B", "Argumentar")


def s4_falta(r):
    b, e = r.randint(2, 5), r.randint(3, 6)
    return S(f"¿Qué exponente falta en ${b}^{{\\square}}={num(b ** e)}$?", f"${e}$", [(f"${e + 1}$", "cuenta un factor de más"), (f"${b ** e // b}$", "divide por la base"), (f"${e - 1}$", "cuenta uno de menos")],
             f"${b}^{e}={num(b ** e)}$.", "M")


def s4_igual(r):
    return S("¿Cuál de las siguientes potencias es igual a $2^6$?", "$8^2$", [("$6^2$", "intercambia base y exponente"), ("$2^3\\cdot2^3\\cdot2$", "suma mal los exponentes"), ("$12$", "multiplica")],
             "$8^2=64=2^6$.", "A", "Argumentar") if r.random() < 2 else None


def s4_orden(r):
    return S("¿Cuál es el orden de menor a mayor de $2^5$, $5^2$ y $3^3$?", "$5^2<3^3<2^5$", [("$2^5<3^3<5^2$", "ordena por la base"), ("$3^3<5^2<2^5$", "compara mal $25$ y $27$"), ("$5^2<2^5<3^3$", "compara mal $27$ y $32$")],
             "$25<27<32$.", "M") if r.random() < 2 else None


def s4_base(r):
    b, e = r.randint(2, 6), r.randint(3, 5)
    return S(f"¿Qué base falta en $\\square^{e}={num(b ** e)}$?", f"${b}$", [(f"${b ** e // e}$", "divide por el exponente"), (f"${b + 1}$", "se equivoca al probar"), (f"${b * e}$", "multiplica")],
             f"${b}^{e}={num(b ** e)}$.", "M")


def s6_reduce(r):
    a, b, e = r.randint(2, 6), r.randint(2, 6), r.randint(2, 5)
    return S(f"¿Cuál es la forma reducida de ${a}^{e}\\cdot{b}^{e}$?", f"${a * b}^{e}$", [(f"${a * b}^{{{2 * e}}}$", "suma los exponentes"), (f"${a + b}^{e}$", "suma las bases"), (f"${a}^{{{2 * e}}}$", "junta en una sola base")],
             "Igual exponente: se multiplican las bases.", "M")


def s6_valor(r):
    e = r.randint(2, 5)
    return S(f"¿Cuál es el valor de $2^{e}\\cdot5^{e}$?", f"${num(10 ** e)}$", [(f"${num(10 ** (2 * e))}$", "suma los exponentes"), (f"${7 ** e}$", "suma las bases"), (f"${2 ** e + 5 ** e}$", "suma los resultados")],
             f"$(2\\cdot5)^{e}=10^{e}$.", "B")


def s6_falta(r):
    a, b, e = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
    return S(f"¿Qué número falta en ${a}^{e}\\cdot\\square^{e}={a * b}^{e}$?", f"${b}$", [(f"${a * b}$", "repite el producto"), (f"${b ** e}$", "da la potencia"), (f"${a + b}$", "suma")],
             f"${a}\\cdot{b}={a * b}$.", "M")


def s6_conveniente(r):
    e = r.randint(3, 6)
    return S(f"¿Cuál es la forma más rápida de calcular $25^{e}\\cdot4^{e}$?", f"$100^{e}$", [(f"$29^{e}$", "suma las bases"), (f"$100^{{{2 * e}}}$", "suma los exponentes"), (f"$25^{{{2 * e}}}$", "junta en una base")],
             "$25\\cdot4=100$.", "A")


def s6_error(r):
    return S("¿Cuál igualdad es correcta?", "$3^4\\cdot2^4=6^4$", [("$3^4\\cdot2^4=6^8$", "suma exponentes"), ("$3^4\\cdot2^4=5^4$", "suma bases"), ("$3^4\\cdot2^4=6^{16}$", "multiplica exponentes")],
             "Igual exponente: se multiplican las bases.", "M", "Argumentar") if r.random() < 2 else None


def s6_area(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return S(f"Un rectángulo mide ${a}^2$ cm por ${b}^2$ cm. ¿Cuál es su área como potencia?", f"${a * b}^2$ cm$^2$", [(f"${a * b}^4$ cm$^2$", "suma los exponentes"), (f"${a + b}^2$ cm$^2$", "suma las bases"), (f"$2\\cdot({a}^2+{b}^2)$ cm$^2$", "calcula el perímetro")],
             "Igual exponente.", "A", "Modelar")


def e7_contexto(r):
    a, b = r.randint(5, 9), r.randint(2, 4)
    return E("Escribe la división como una sola potencia y responde.", f"Se reparten $2^{{{a}}}$ caramelos en $2^{{{b}}}$ bolsas iguales. ¿Cuántos van en cada bolsa?", f"$2^{{{a - b}}}=\\ro{{{2 ** (a - b)}}}$", "M", "Modelar", "problema_rutinario")


def e7_cero(r):
    b, e = r.randint(2, 9), r.randint(2, 6)
    return E("Calcula usando la división de potencias y explica el resultado.", f"${b}^{e}:{b}^{e}$", f"${b}^0=\\ro{{1}}$: todo número dividido por sí mismo es $1$.", "B", "Argumentar")


def s7_cero(r):
    b, e = r.randint(2, 9), r.randint(2, 6)
    return S(f"¿Cuál es el valor de ${b}^{e}:{b}^{e}$?", "$1$", [("$0$", "resta los valores"), (f"${b}$", "deja la base"), (f"${b}^{{{2 * e}}}$", "suma los exponentes")], f"${b}^0=1$.", "B")


def s7_falta(r):
    b, a, c = r.randint(2, 7), r.randint(6, 10), r.randint(2, 5)
    return S(f"¿Qué exponente falta en ${b}^{{{a}}}:{b}^{{\\square}}={b}^{{{c}}}$?", f"${a - c}$", [(f"${a + c}$", "suma"), (f"${a // c if a % c == 0 else a * c}$", "divide o multiplica los exponentes"), (f"${c}$", "repite el resultado")],
             f"${a}-\\square={c}$.", "M")


def s7_contexto(r):
    a, b = r.randint(6, 9), r.randint(2, 4)
    return S(f"Se reparten $3^{{{a}}}$ semillas en $3^{{{b}}}$ maceteros iguales. ¿Cuántas van en cada uno?", f"$3^{{{a - b}}}$", [(f"$3^{{{a + b}}}$", "suma los exponentes"), (f"$1^{{{a - b}}}$", "divide las bases"), (f"$3^{{{a // b if a % b == 0 else a * b}}}$", "divide o multiplica exponentes")],
             "Igual base: se restan los exponentes.", "M", "Modelar")


def e8_contexto(r):
    a, b, e = r.choice([(12, 4, 3), (10, 5, 4), (15, 3, 2)])
    return E("Reduce a una sola potencia dividiendo las bases.", f"${a}^{e}:{b}^{e}$", f"$\\ro{{{a // b}^{e}={num((a // b) ** e)}}}$", "B")


def e8_falta(r):
    a, b, e = r.choice([(12, 4, 3), (20, 5, 2), (18, 6, 3)])
    return E("Encuentra la base que falta.", f"${a}^{e}:\\square^{e}={a // b}^{e}$", f"$\\square=\\ro{{{b}}}$", "M", "Resolver problemas", "numero_que_falta")


def e8_fraccion(r):
    a, b, e = r.choice([(2, 3, 2), (1, 2, 4), (3, 4, 2)])
    return E("Escribe como una sola potencia de una fracción y calcula.", f"${a}^{e}:{b}^{e}$", f"$\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{e}=\\ro{{\\dfrac{{{a ** e}}}{{{b ** e}}}}}$", "A")


def s8_reduce(r):
    a, b, e = r.choice([(12, 4, 3), (10, 5, 4), (15, 3, 2), (18, 6, 2)])
    return S(f"¿Cuál es la forma reducida de ${a}^{e}:{b}^{e}$?", f"${a // b}^{e}$", [(f"${a // b}^0$", "resta los exponentes"), (f"${a - b}^{e}$", "resta las bases"), (f"${a // b}^{{{2 * e}}}$", "suma exponentes")],
             "Igual exponente: se dividen las bases.", "M")


def s8_valor(r):
    a, b, e = r.choice([(12, 4, 3), (10, 5, 4), (15, 3, 2)])
    return S(f"¿Cuál es el valor de ${a}^{e}:{b}^{e}$?", f"${(a // b) ** e}$", [(f"${a // b}$", "olvida el exponente"), (f"${(a - b) ** e}$", "resta las bases"), ("$1$", "resta los exponentes")],
             f"$({a}:{b})^{e}$.", "B")


def s8_fraccion(r):
    e = r.randint(2, 4)
    return S(f"¿Cuál es el valor de $2^{e}:3^{e}$?", f"$\\dfrac{{{2 ** e}}}{{{3 ** e}}}$", [(f"$\\dfrac{{2}}{{3}}$", "olvida el exponente"), (f"$\\dfrac{{{2 * e}}}{{{3 * e}}}$", "multiplica por el exponente"), ("$1$", "resta los exponentes")],
             f"$\\left(\\dfrac{{2}}{{3}}\\right)^{e}$.", "A")


def s8_falta(r):
    a, b, e = r.choice([(12, 4, 3), (20, 5, 2), (18, 6, 3)])
    return S(f"¿Qué base falta en ${a}^{e}:\\square^{e}={a // b}^{e}$?", f"${b}$", [(f"${a // b}$", "repite el cociente"), (f"${a - a // b}$", "resta"), (f"${a * (a // b)}$", "multiplica")],
             f"${a}:{b}={a // b}$.", "M")


def s8_error(r):
    return S("¿Cuál igualdad es correcta?", "$20^3:5^3=4^3$", [("$20^3:5^3=4^0$", "resta los exponentes"), ("$20^3:5^3=15^3$", "resta las bases"), ("$20^3:5^3=4^6$", "suma los exponentes")],
             "Igual exponente: se dividen las bases.", "M", "Argumentar") if r.random() < 2 else None


def s8_cual(r):
    e = r.randint(3, 5)
    return S(f"¿Cuál es la forma más rápida de calcular $30^{e}:10^{e}$?", f"$3^{e}$", [(f"$20^{e}$", "resta las bases"), (f"$3^0$", "resta los exponentes"), (f"$300^{e}$", "multiplica las bases")],
             "$30:10=3$.", "A")


PLANTILLAS = {
    1: {"ej": [e1_contexto, e1_error]},
    2: {"ej": [e2_area, e2_lado, e2_baldosas, e2_entre, e2_doble, e2_ultima, e2_suma, e2_cuadrado_par], "sm": [s2_doble]},
    3: {"sm": [s3_vol, s3_arista, s3_cajas, s3_cubos]},
    4: {"ej": [e4_sin, e4_misma, e4_falta, e4_base, e4_ordena, e4_cerca, e4_igual], "sm": [s4_mismo_exp, s4_falta, s4_base, s4_orden, s4_igual]},
    6: {"sm": [s6_valor, s6_reduce, s6_falta, s6_error, s6_conveniente, s6_area]},
    7: {"ej": [e7_cero, e7_contexto], "sm": [s7_cero, s7_falta, s7_contexto]},
    8: {"ej": [e8_contexto, e8_falta, e8_fraccion], "sm": [s8_valor, s8_reduce, s8_falta, s8_error, s8_fraccion, s8_cual]},
}
