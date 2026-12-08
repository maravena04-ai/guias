"""Regla 30 · 7B-NUM-POT (potencias de base 10, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num

POS = {0: "unidades", 1: "decenas", 2: "centenas", 3: "unidades de mil", 4: "decenas de mil", 5: "centenas de mil", 6: "unidades de millón"}


def desc(n):
    s = str(n)
    L = len(s)
    return "+".join(f"{d}\\cdot10^{{{L - 1 - k}}}" for k, d in enumerate(s) if d != "0")


# 01 · términos
def e1_identifica(r):
    b, e = r.choice([2, 3, 5, 10]), r.randint(2, 6)
    return E("Identifica la base y el exponente y escribe la potencia como multiplicación.", f"${b}^{e}$", f"Base $\\ro{{{b}}}$, exponente $\\ro{{{e}}}$: $" + "\\cdot".join([str(b)] * e) + "$", "B", "Representar")


def e1_escribe(r):
    e = r.randint(3, 7)
    return E("Escribe la multiplicación como potencia.", "$" + "\\cdot".join(["10"] * e) + "$", f"$\\ro{{10^{{{e}}}}}$", "B", "Representar")


def e1_ceros(r):
    e = r.randint(2, 9)
    return E("Indica cuántos ceros tiene el valor de la potencia y escríbelo.", f"$10^{{{e}}}$", f"\\ro{{{e} ceros}}: ${num(10 ** e)}$", "B")


def e1_error(r):
    e = r.randint(3, 6)
    return E("Revisa la afirmación y corrígela.", f"Florencia dice que $10^{e}=10\\cdot{e}$.", f"Confunde potencia con multiplicación: $10^{e}=\\ro{{{num(10 ** e)}}}$, no ${10 * e}$.", "M", "Argumentar", "detecta_el_error")


def e1_compara(r):
    a = r.randint(2, 6)
    return E("Compara las dos expresiones y explica por qué son distintas.", f"$10^{a}$ y ${a}^{{10}}$" if a < 4 else f"$10\\cdot{a}$ y $10^{a}$",
             f"${num(10 ** a)}$ y ${num(a ** 10)}$: \\ro{{son distintas}}; se intercambian base y exponente." if a < 4 else f"${10 * a}$ y ${num(10 ** a)}$: \\ro{{son distintas}}.", "A", "Argumentar")


def e1_nombre(r):
    e = r.choice([3, 6, 9])
    return E("Escribe el nombre del número que corresponde a la potencia.", f"$10^{e}$", f"\\ro{{{ {3: 'mil', 6: 'un millón', 9: 'mil millones'}[e] }}}", "B", "Representar")


def s1_ceros(r):
    e = r.randint(4, 9)
    return S(f"¿Cuántos ceros tiene el valor de $10^{{{e}}}$?", f"${e}$", [(f"${e + 1}$", "cuenta el 1 como cero"), (f"${e - 1}$", "olvida un cero"), (f"${10 * e}$", "multiplica base por exponente")],
             f"$10^{{{e}}}$ es un $1$ seguido de ${e}$ ceros.", "B")


# 02 · base 10
def s2_millon(r):
    e = r.choice([6, 9, 12])
    return S(f"¿Qué potencia de $10$ corresponde a {'un millón' if e == 6 else 'mil millones' if e == 9 else 'un billón'}?", f"$10^{{{e}}}$",
             [(f"$10^{{{e - 3}}}$", "cuenta mal los ceros"), (f"$10^{{{e + 1}}}$", "cuenta el 1"), (f"${e}\\cdot10$", "multiplica")], "Se cuentan los ceros.", "M")


# 03 · exponente cero
def s3_expr(r):
    a, b = r.randint(2, 9), r.randint(1, 3)
    return S(f"¿Cuál es el valor de ${a}\\cdot10^0+10^{b}$?", f"${a + 10 ** b}$", [(f"${10 ** b}$", "cree que $10^0=0$"), (f"${a * 10 + 10 ** b}$", "cree que $10^0=10$"), (f"${a + 10 * b}$", "multiplica base por exponente")],
             "$10^0=1$.", "M")


def s3_porque(r):
    return S("¿Por qué $10^0=1$?", "Porque $\\dfrac{10^3}{10^3}=10^{3-3}=10^0$ y también vale $1$", [("Porque cualquier número por cero es cero", "confunde exponente con factor"),
                                                                                                       ("Porque $10\\cdot0=0$", "multiplica base por exponente"), ("Porque se borra el $10$", "no da una razón")],
             "Al dividir una potencia por sí misma se obtiene $1$.", "A", "Argumentar") if r.random() < 2 else None


def s3_cual(r):
    return S("¿Cuál de las siguientes expresiones vale $1$?", "$10^0$", [("$10^1$", "confunde con exponente uno"), ("$1^{10}\\cdot0$", "multiplica por cero"), ("$0^{10}$", "cree que el cero elevado da 1")],
             "Toda potencia de base distinta de cero y exponente $0$ vale $1$.", "B") if r.random() < 2 else None


# 04 · valor posicional
def e4_cifra(r):
    n = r.randint(10000, 9999999)
    s = str(n)
    k = r.randint(0, len(s) - 1)
    d = s[k]
    e = len(s) - 1 - k
    return E("Escribe el valor de la cifra destacada como producto de la cifra por una potencia de $10$.", f"La cifra ${d}$ en la posición de las {POS[e]} de ${num(n)}$",
             f"$\\ro{{{d}\\cdot10^{{{e}}}={num(int(d) * 10 ** e)}}}$", "B", "Representar")


def e4_posicion(r):
    e = r.randint(1, 6)
    return E("Indica qué posición del sistema decimal corresponde a la potencia.", f"$10^{{{e}}}$", f"\\ro{{{POS[e].capitalize()}}}", "B", "Representar")


def e4_mayor(r):
    n = r.randint(100000, 999999)
    return E("Indica cuál cifra tiene el mayor valor posicional y escríbelo con potencias de $10$.", f"${num(n)}$", f"La cifra ${str(n)[0]}$: $\\ro{{{str(n)[0]}\\cdot10^5}}$", "B")


def e4_cuantas(r):
    n = r.randint(1000, 99999)
    e = r.randint(1, 3)
    return E("Calcula cuántas veces cabe la potencia de $10$ en el número (solo la parte entera).", f"¿Cuántas veces cabe $10^{e}$ en ${num(n)}$?", f"$\\ro{{{n // 10 ** e}}}$ veces.", "M")


def e4_cambia(r):
    n = r.randint(10000, 99999)
    return E("Explica cuánto cambia el número si la cifra de las centenas aumenta en $1$, usando potencias de $10$.", f"${num(n)}$", f"Aumenta $10^2$: queda $\\ro{{{num(n + 100)}}}$.", "M", "Argumentar")


def e4_dos_cifras(r):
    n = r.randint(1000000, 9999999)
    s = str(n)
    return E("Compara el valor de la primera y la última cifra del número usando potencias de $10$.", f"${num(n)}$",
             f"${s[0]}\\cdot10^6$ y ${s[-1]}\\cdot10^0$: \\ro{{la primera vale {num(int(s[0]) * 10 ** 6)}}}.", "M", "Argumentar")


def e4_forma(r):
    a, e = r.randint(2, 9), r.randint(2, 6)
    return E("Escribe el número que tiene la cifra indicada en la posición indicada y ceros en las demás.", f"Cifra ${a}$ en la posición $10^{e}$", f"$\\ro{{{num(a * 10 ** e)}}}$", "B")


def e4_redondea(r):
    n = r.randint(10000, 999999)
    e = r.choice([3, 4])
    red = round(n / 10 ** e) * 10 ** e
    return E("Redondea el número a la posición de la potencia de $10$ indicada.", f"${num(n)}$ a la posición $10^{e}$", f"$\\ro{{{num(red)}}}$", "M")


def e4_suma(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return E("Calcula la suma de los valores posicionales.", f"${a}\\cdot10^4+{b}\\cdot10^2$", f"$\\ro{{{num(a * 10 ** 4 + b * 100)}}}$", "B")


def e4_cuantos_mil(r):
    n = r.randint(10, 999) * 1000
    return E("Escribe cuántos miles tiene el número y exprésalo con una potencia de $10$.", f"${num(n)}$", f"$\\ro{{{n // 1000}\\cdot10^3}}$", "M", "Representar")


def e4_lugar(r):
    n = r.randint(100000, 999999)
    s = str(n)
    d = s[2]
    return E("Indica en qué posición está la tercera cifra de izquierda a derecha y su valor.", f"${num(n)}$", f"Centenas de mil… no: la tercera es la de las \\ro{{unidades de mil}}, vale ${d}\\cdot10^3$." if False else f"La tercera cifra (${d}$) está en las \\ro{{unidades de mil}}: ${d}\\cdot10^3$.", "M")


# 05 · descomposición
def e5_desde_texto(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    return E("Escribe el número descrito y su descomposición con potencias de $10$.", f"${a}$ decenas de mil, ${b}$ centenas y ${c}$ unidades",
             f"$\\ro{{{num(a * 10000 + b * 100 + c)}={a}\\cdot10^4+{b}\\cdot10^2+{c}\\cdot10^0}}$", "M", "Representar")


def e5_decimal(r):
    n = r.randint(1000, 9999)
    return E("Descompón el número usando potencias de $10$ y escribe cada término como número.", f"${num(n)}$",
             f"${desc(n)}=" + "+".join(num(int(d) * 10 ** (3 - k)) for k, d in enumerate(str(n)) if d != "0") + "$", "B")


def e5_ceros(r):
    n = int(f"{r.randint(1, 9)}0{r.randint(1, 9)}0{r.randint(1, 9)}")
    return E("Descompón el número con potencias de $10$ (omite las cifras cero).", f"Número con ceros intermedios: ${num(n)}$", f"$\\ro{{{desc(n)}}}$", "M")


def e5_error(r):
    n = int(f"{r.randint(1, 9)}0{r.randint(1, 9)}{r.randint(1, 9)}")
    return E("Revisa la descomposición y corrígela.", f"Vicente descompuso ${num(n)}$ como ${str(n)[0]}\\cdot10^3+{str(n)[2]}\\cdot10^2+{str(n)[3]}\\cdot10^1$.",
             f"Corrió las posiciones por el cero: $\\ro{{{desc(n)}}}$.", "A", "Argumentar", "detecta_el_error")


def e5_grande(r):
    n = r.randint(1000000, 9999999)
    return E("Descompón el número de siete cifras con potencias de $10$.", f"${num(n)}$", f"$\\ro{{{desc(n)}}}$", "M")


def e5_dos_formas(r):
    n = r.randint(100, 999)
    return E("Escribe el número de dos formas: con potencias de $10$ y como suma de valores posicionales.", f"${n}$",
             f"$\\ro{{{desc(n)}}}$ y $" + "+".join(num(int(d) * 10 ** (2 - k)) for k, d in enumerate(str(n)) if d != "0") + "$", "B", "Representar")


def e5_cuenta(r):
    n = r.randint(10000, 99999)
    return E("Cuenta cuántos términos tiene la descomposición del número con potencias de $10$.", f"${num(n)}$", f"$\\ro{{{sum(1 for d in str(n) if d != '0')}}}$ términos: ${desc(n)}$", "M")


def e5_dinero(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    return E("Escribe el total de dinero con potencias de $10$.", f"${a}$ billetes de $\\$10{{.}}000$, ${b}$ de $\\$1{{.}}000$ y ${c}$ monedas de $\\$100$",
             f"$\\ro{{{a}\\cdot10^4+{b}\\cdot10^3+{c}\\cdot10^2={num(a * 10000 + b * 1000 + c * 100)}}}$", "M", "Modelar", "problema_rutinario")


def s5_dinero(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return S(f"Una persona tiene ${a}$ billetes de $\\$10{{.}}000$ y ${b}$ monedas de $\\$100$. ¿Qué expresión representa su dinero?", f"${a}\\cdot10^4+{b}\\cdot10^2$",
             [(f"${a}\\cdot10^3+{b}\\cdot10^2$", "cuenta mal los ceros de $10.000$"), (f"${a}\\cdot10^4+{b}\\cdot10^3$", "cuenta mal los ceros de $100$"), (f"${a + b}\\cdot10^6$", "suma las cantidades")],
             "$10.000=10^4$ y $100=10^2$.", "M", "Modelar")


# 06 · composición
def e6_desorden(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    return E("Compón el número; los términos están en desorden.", f"${a}\\cdot10^1+{b}\\cdot10^4+{c}\\cdot10^2$", f"$\\ro{{{num(b * 10000 + c * 100 + a * 10)}}}$", "M")


def e6_texto(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return E("Escribe el número que se obtiene.", f"${a}$ veces $10^5$ más ${b}$ veces $10^0$", f"$\\ro{{{num(a * 10 ** 5 + b)}}}$", "B")


def e6_falta(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    n = a * 10 ** 4 + b * 10 ** 2 + c
    return E("Encuentra la potencia de $10$ que falta.", f"${a}\\cdot10^4+{b}\\cdot\\square+{c}={num(n)}$", "$\\square=\\ro{10^2}$", "M", "Resolver problemas", "numero_que_falta")


def e6_suma_dos(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return E("Compón el número y explica por qué hay ceros en algunas posiciones.", f"${a}\\cdot10^5+{b}\\cdot10^1$", f"$\\ro{{{num(a * 10 ** 5 + b * 10)}}}$: las posiciones sin término valen cero.", "M", "Argumentar")


def e6_mayor(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    return E("Compón ambos números y di cuál es mayor.", f"${a}\\cdot10^4$ y ${b}\\cdot10^3$", f"${num(a * 10 ** 4)}$ y ${num(b * 10 ** 3)}$: \\ro{{el primero}}.", "B", "Argumentar")


def s6_desorden(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    n = b * 10000 + c * 100 + a * 10
    return S(f"¿Qué número es ${a}\\cdot10^1+{b}\\cdot10^4+{c}\\cdot10^2$?", f"${num(n)}$", [(f"${a}{b}{c}$", "escribe las cifras en el orden dado"), (f"${num(b * 1000 + c * 100 + a * 10)}$", "toma $10^4$ como mil"), (f"${num(b * 10000 + c * 1000 + a * 10)}$", "corre una posición")],
             "Se ubica cada cifra en su posición.", "M")


def s6_falta(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    n = a * 10 ** 4 + b * 10 ** 2
    return S(f"¿Qué potencia falta en ${a}\\cdot10^4+{b}\\cdot\\square={num(n)}$?", "$10^2$", [("$10^1$", "cuenta mal la posición"), ("$10^3$", "cuenta los ceros finales"), (f"$10^{b}$", "usa la cifra como exponente")],
             f"${b}$ está en las centenas.", "M")


def s6_mayor(r):
    a, b = r.randint(1, 9), r.randint(1, 9)
    if a == b:
        return None
    return S("¿Cuál de los siguientes números es el mayor?", f"${a}\\cdot10^5$", [(f"${9}\\cdot10^4$", "compara la cifra y no la potencia"), (f"${b}\\cdot10^3$", "elige la mayor cifra"), (f"$9\\cdot10^2$", "elige el mayor coeficiente")],
             "Manda el exponente más alto.", "B") if a < 9 else None


def s6_texto(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Qué número es ${a}$ veces $10^5$ más ${b}$ veces $10^0$?", f"${num(a * 10 ** 5 + b)}$", [(f"${num(a * 10 ** 5 + b * 10)}$", "toma $10^0$ como $10$"), (f"${num(a * 10 ** 4 + b)}$", "cuenta mal los ceros"), (f"${a}{b}$", "junta las cifras")],
             "$10^0=1$.", "B")


# 07 · multiplicación por potencias de 10
def e7_contexto(r):
    p, e = r.choice([(350, 3), (1250, 2), (45, 4)])
    return E("Resuelve multiplicando por una potencia de $10$.", f"Una caja tiene ${p}$ g. ¿Cuántos gramos tienen $10^{e}$ cajas?", f"${p}\\cdot10^{e}=\\ro{{{num(p * 10 ** e)}}}$ g", "B", "Modelar", "problema_rutinario")


def e7_mueve(r):
    a, e = r.choice([4.25, 0.37, 12.8, 0.006]), r.randint(1, 3)
    return E("Explica cuántos lugares se corre la coma y escribe el resultado.", f"${num(a)}\\cdot10^{e}$", f"Se corre ${e}$ lugar(es) a la derecha: $\\ro{{{num(round(a * 10 ** e, 6))}}}$", "M", "Argumentar")


def e7_falta(r):
    a, e = r.choice([3.6, 0.48, 2.05]), r.randint(2, 4)
    return E("Encuentra la potencia de $10$ que falta.", f"${num(a)}\\cdot\\square={num(round(a * 10 ** e, 6))}$", f"$\\square=\\ro{{10^{e}}}$", "M", "Resolver problemas", "numero_que_falta")


def s7_contexto(r):
    p, e = r.choice([(350, 3), (1250, 2), (45, 4)])
    return S(f"Un paquete tiene ${p}$ g. ¿Cuántos gramos tienen $10^{e}$ paquetes?", f"${num(p * 10 ** e)}$", [(f"${num(p * 10 * e)}$", "multiplica por $10\\cdot{e}$"), (f"${num(p + 10 ** e)}$", "suma"), (f"${num(p * 10 ** (e - 1))}$", "agrega un cero menos")],
             "Se agregan ceros.", "B", "Modelar")


def s7_falta(r):
    a, e = r.choice([3.6, 0.48, 2.05]), r.randint(2, 4)
    return S(f"¿Por qué potencia de $10$ se multiplicó ${num(a)}$ para obtener ${num(round(a * 10 ** e, 6))}$?", f"$10^{e}$", [(f"$10^{e + 1}$", "cuenta un lugar de más"), (f"$10^{e - 1}$", "cuenta un lugar de menos"), (f"${e}$", "da el exponente como factor")],
             "Se cuentan los lugares que se corrió la coma.", "M")


def s7_coma(r):
    a, e = r.choice([4.25, 0.37, 12.8]), r.randint(1, 3)
    return S(f"Al multiplicar ${num(a)}$ por $10^{e}$, ¿cuántos lugares y hacia dónde se corre la coma?", f"${e}$ a la derecha", [(f"${e}$ a la izquierda", "confunde con la división"), (f"${10 * e}$ a la derecha", "multiplica base por exponente"), (f"${e + 1}$ a la derecha", "cuenta uno de más")],
             "Multiplicar por $10^n$ corre la coma $n$ lugares a la derecha.", "B")


def s7_cual(r):
    return S("¿Cuál de las siguientes multiplicaciones da $4{.}500$?", "$45\\cdot10^2$", [("$45\\cdot10^3$", "agrega un cero de más"), ("$4{,}5\\cdot10^2$", "olvida un lugar"), ("$450\\cdot10^2$", "cuenta mal")],
             "$45\\cdot100=4{.}500$.", "M") if r.random() < 2 else None


def s7_error(r):
    return S("¿Por qué $0{,}3\\cdot10^2$ no es $0{,}300$?", "Porque multiplicar por $100$ corre la coma, no agrega ceros a la derecha del decimal", [("Sí es $0{,}300$", "agrega ceros"), ("Porque da $3$", "corre un lugar"), ("Porque da $0{,}003$", "divide")],
             "$0{,}3\\cdot100=30$.", "A", "Argumentar") if r.random() < 2 else None


# 08 · división por potencias de 10
def e8_contexto(r):
    n, e = r.choice([(250000, 3), (45000, 2), (1800, 3)])
    return E("Resuelve dividiendo por una potencia de $10$.", f"Se reparten ${plat(n)}$ en partes iguales entre $10^{e}$ personas. ¿Cuánto recibe cada una?", f"$\\ro{{\\${num(n // 10 ** e)}}}$", "B", "Modelar", "problema_rutinario")


def plat(n):
    return f"$\\${num(n)}$"[1:-1] if False else f"\\${num(n)}"


def e8_mueve(r):
    a, e = r.choice([4.5, 37, 1280, 6]), r.randint(1, 3)
    return E("Explica cuántos lugares se corre la coma y escribe el resultado.", f"${num(a)}:10^{e}$", f"Se corre ${e}$ lugar(es) a la izquierda: $\\ro{{{num(round(a / 10 ** e, 6))}}}$", "M", "Argumentar")


def e8_falta(r):
    a, e = r.choice([360, 48, 2050]), r.randint(1, 3)
    return E("Encuentra la potencia de $10$ que falta.", f"${num(a)}:\\square={num(round(a / 10 ** e, 6))}$", f"$\\square=\\ro{{10^{e}}}$", "M", "Resolver problemas", "numero_que_falta")


def e8_unidades(r):
    g = r.choice([2500, 750, 12000, 45])
    return E("Convierte los gramos a kilogramos dividiendo por $10^3$.", f"${num(g)}$ g", f"$\\ro{{{num(g / 1000)}}}$ kg", "B", "Modelar")


def e8_mm(r):
    mm = r.choice([350, 12, 1800, 75])
    return E("Convierte los milímetros a metros dividiendo por la potencia de $10$ adecuada.", f"${num(mm)}$ mm", f"$:10^3=\\ro{{{num(mm / 1000)}}}$ m", "M", "Modelar")


def e8_error(r):
    return E("Revisa el cálculo y corrígelo.", "Antonia calculó $45:10^2=4{.}500$.", "Multiplicó en vez de dividir: $45:100=\\ro{0{,}45}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def s8_unidades(r):
    g = r.choice([2500, 750, 12000])
    return S(f"¿Cuántos kilogramos son ${num(g)}$ g?", f"${num(g / 1000)}$", [(f"${num(g * 1000)}$", "multiplica"), (f"${num(g / 100)}$", "divide por 100"), (f"${num(g / 10)}$", "divide por 10")], "Se divide por $10^3$.", "B", "Modelar")


def s8_falta(r):
    a, e = r.choice([360, 48, 2050]), r.randint(1, 3)
    return S(f"¿Por qué potencia de $10$ se dividió ${num(a)}$ para obtener ${num(round(a / 10 ** e, 6))}$?", f"$10^{e}$", [(f"$10^{e + 1}$", "cuenta un lugar de más"), (f"$10^{e - 1}$" if e > 1 else "$10^4$", "cuenta un lugar de menos"), (f"${e}$", "da el exponente como divisor")],
             "Se cuentan los lugares.", "M")


def s8_coma(r):
    a, e = r.choice([4.5, 37, 1280]), r.randint(1, 3)
    return S(f"¿Cuál es el resultado de ${num(a)}:10^{e}$?", f"${num(round(a / 10 ** e, 6))}$", [(f"${num(round(a * 10 ** e, 6))}$", "multiplica"), (f"${num(round(a / 10 ** (e + 1), 6))}$", "corre un lugar de más"), (f"${num(round(a / 10 / e, 4))}$", "divide por $10\\cdot{e}$")],
             "Se corre la coma a la izquierda.", "M")


# 11 · notación científica
def e11_escribe(r):
    a, e = r.choice([3.2, 4.75, 1.08, 6.5]), r.randint(4, 8)
    return E("Escribe el número en notación científica.", f"${num(round(a * 10 ** e))}$", f"$\\ro{{{num(a)}\\cdot10^{e}}}$", "M", "Representar")


def e11_estandar(r):
    a, e = r.choice([2.5, 7.04, 1.9, 3.33]), r.randint(3, 7)
    return E("Escribe el número en forma estándar.", f"${num(a)}\\cdot10^{e}$", f"$\\ro{{{num(round(a * 10 ** e))}}}$", "B", "Representar")


def e11_contexto(r):
    d, nom = r.choice([(150000000, "la distancia de la Tierra al Sol (km)"), (8000000000, "la población mundial (personas)"), (300000, "la velocidad de la luz (km/s)")])
    s = str(d)
    return E("Escribe el dato en notación científica.", f"Aproximadamente ${num(d)}$, {nom}.", f"$\\ro{{{s[0]}{'{,}' + s[1:].rstrip('0') if s[1:].rstrip('0') else ''}\\cdot10^{{{len(s) - 1}}}}}$", "M", "Modelar")


def e11_compara(r):
    a, b = r.choice([(4.2, 5), (9.1, 4), (1.5, 7)]), r.choice([(3.8, 6), (2, 5), (8, 6)])
    va, vb = a[0] * 10 ** a[1], b[0] * 10 ** b[1]
    if va == vb:
        return None
    return E("Compara los números en notación científica y justifica.", f"${num(a[0])}\\cdot10^{a[1]}$ y ${num(b[0])}\\cdot10^{b[1]}$",
             f"Es mayor \\ro{{${num(a[0]) + chr(92) + 'cdot10^' + str(a[1]) if va > vb else num(b[0]) + chr(92) + 'cdot10^' + str(b[1])}$}}: " + ("tiene mayor exponente." if a[1] != b[1] else "mismo exponente y mayor coeficiente."), "M", "Argumentar")


def e11_error(r):
    return E("Revisa si el número está bien escrito en notación científica y corrígelo.", "Joaquín escribió $45\\cdot10^3$.", "El coeficiente debe estar entre $1$ y $10$: $\\ro{4{,}5\\cdot10^4}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e11_ordena(r):
    xs = r.sample([(3, 5), (2, 6), (9, 4), (5, 5), (1, 7)], 3)
    s = sorted(xs, key=lambda x: x[0] * 10 ** x[1])
    return E("Ordena de mayor a menor los números en notación científica.", ",\\ ".join(f"${a}\\cdot10^{e}$" for a, e in xs), "$\\ro{" + ">".join(f"{a}\\cdot10^{e}" for a, e in reversed(s)) + "}$", "M")


def e11_lee(r):
    a, e = r.choice([(2, 6), (3, 9), (5, 3)])
    return E("Escribe con palabras el número.", f"${a}\\cdot10^{e}$", f"\\ro{{{ {6: str(a) + ' millones', 9: str(a) + ' mil millones', 3: str(a) + ' mil'}[e] }}}", "B", "Representar")


def e11_veces(r):
    a, b = r.randint(3, 5), r.randint(6, 9)
    return E("Calcula cuántas veces mayor es el primer número que el segundo.", f"$10^{b}$ y $10^{a}$", f"$10^{b}:10^{a}=10^{{{b - a}}}$: \\ro{{{num(10 ** (b - a))}}} veces.", "A", "Argumentar")


def s11_escribe(r):
    a, e = r.choice([3.2, 4.75, 6.5]), r.randint(4, 8)
    return S(f"¿Cómo se escribe ${num(round(a * 10 ** e))}$ en notación científica?", f"${num(a)}\\cdot10^{e}$",
             [(f"${num(a)}\\cdot10^{e + 1}$", "cuenta mal los lugares"), (f"${num(a * 10)}\\cdot10^{e - 1}$", "deja el coeficiente mayor que 10"), (f"${num(a)}\\cdot10^{e - 1}$", "cuenta un lugar menos")],
             "Coeficiente entre $1$ y $10$.", "M")


def s11_veces(r):
    a, b = r.randint(3, 5), r.randint(6, 9)
    return S(f"¿Cuántas veces mayor es $10^{b}$ que $10^{a}$?", f"${num(10 ** (b - a))}$", [(f"${b - a}$", "resta exponentes sin elevar"), (f"${num(10 ** (b + a))}$", "suma exponentes"), (f"${b}:{a}$" if False else f"${num(10 ** b - 10 ** a)}$", "resta los números")],
             f"$10^{{{b - a}}}$.", "A")


PLANTILLAS = {
    1: {"ej": [e1_escribe, e1_ceros, e1_identifica, e1_nombre, e1_error, e1_compara], "sm": [s1_ceros]},
    2: {"sm": [s2_millon]},
    3: {"sm": [s3_cual, s3_expr, s3_porque]},
    4: {"ej": [e4_posicion, e4_forma, e4_cifra, e4_mayor, e4_suma, e4_cuantos_mil, e4_redondea, e4_cuantas, e4_cambia, e4_dos_cifras, e4_lugar]},
    5: {"ej": [e5_decimal, e5_dos_formas, e5_ceros, e5_desde_texto, e5_grande, e5_cuenta, e5_dinero, e5_error], "sm": [s5_dinero]},
    6: {"ej": [e6_texto, e6_mayor, e6_desorden, e6_falta, e6_suma_dos], "sm": [s6_texto, s6_mayor, s6_desorden, s6_falta]},
    7: {"ej": [e7_contexto, e7_mueve, e7_falta], "sm": [s7_coma, s7_contexto, s7_cual, s7_falta, s7_error]},
    8: {"ej": [e8_unidades, e8_contexto, e8_mueve, e8_mm, e8_falta, e8_error], "sm": [s8_unidades, s8_coma, s8_falta]},
    11: {"ej": [e11_estandar, e11_lee, e11_escribe, e11_contexto, e11_compara, e11_ordena, e11_veces, e11_error], "sm": [s11_escribe, s11_veces]},
}
