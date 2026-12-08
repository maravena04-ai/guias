"""Regla 30 · 8B-NUM-PORC (variaciones porcentuales, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num, plata


def pc(x):
    return f"{num(x)}\\%"


def fac(p, sube=True):
    return num(round(1 + p / 100 if sube else 1 - p / 100, 4))


# 01 · porcentaje como factor
def s1_factor(r):
    p = r.choice([5, 12, 18, 35, 40])
    return S(f"Disminuir una cantidad en un ${pc(p)}$ equivale a multiplicarla por:", f"${fac(p, False)}$", [(f"${fac(p)}$", "aplica un aumento"), (f"${num(p / 100)}$", "multiplica por el porcentaje"), (f"${num(p / 10)}$", "divide por 10")],
             f"Se paga el ${pc(100 - p)}$.", "B")


def s1_lee(r):
    p = r.choice([7, 15, 22, 30])
    return S(f"Multiplicar una cantidad por ${fac(p, False)}$ equivale a:", f"Disminuirla en un ${pc(p)}$", [(f"Aumentarla en un ${pc(p)}$", "confunde aumento y disminución"), (f"Disminuirla en un ${pc(100 - p)}$", "da lo que queda"), (f"Aumentarla en un ${pc(100 - p)}$", "lee el factor como porcentaje")],
             f"${fac(p, False)}=1-{num(p / 100)}$.", "M")


def s1_doble(r):
    return S("¿Por qué número se multiplica una cantidad para aumentarla en un $100\\%$?", "$2$", [("$1$", "olvida el aumento"), ("$100$", "usa el porcentaje"), ("$1{,}1$", "aumenta solo un 10%")],
             "$1+1=2$: se duplica.", "B") if r.random() < 2 else None


def s1_iva(r):
    return S("¿Por qué número se multiplica un precio sin IVA para obtener el precio con IVA ($19\\%$)?", "$1{,}19$", [("$0{,}19$", "calcula solo el IVA"), ("$0{,}81$", "aplica una disminución"), ("$19$", "usa el porcentaje")],
             "$1+0{,}19$.", "B") if r.random() < 2 else None


def s1_compara(r):
    return S("¿Qué factor produce la mayor disminución?", "$0{,}75$", [("$0{,}9$", "elige el más cercano a 1"), ("$1{,}25$", "es un aumento"), ("$0{,}8$", "compara mal")],
             "$0{,}75$ es una baja del $25\\%$.", "M", "Argumentar") if r.random() < 2 else None


# 02 · aumentos
def e2_sueldo(r):
    n, p = r.choice([(480000, 5), (620000, 4), (550000, 6)])
    return E("Calcula el nuevo valor usando el factor de aumento.", f"Un sueldo de ${plata(n)}$ sube un ${pc(p)}$.", f"${fac(p)}\\cdot{num(n)}=\\ro{{{plata(n * (100 + p) // 100)}}}$", "B", "Modelar", "problema_rutinario")


def e2_poblacion(r):
    n, p = r.choice([(12000, 8), (35000, 10), (8000, 15)])
    return E("Calcula la nueva población.", f"Una comuna de ${num(n)}$ habitantes crece un ${pc(p)}$.", f"$\\ro{{{num(n * (100 + p) // 100)}}}$ habitantes", "B", "Modelar", "problema_rutinario")


def e2_dos(r):
    n = r.choice([10000, 20000, 50000])
    return E("Calcula el valor final después de dos aumentos sucesivos del $10\\%$ y compáralo con un aumento único del $20\\%$.", f"Valor inicial ${plata(n)}$",
             f"$1{{,}}1\\cdot1{{,}}1=1{{,}}21$: ${plata(int(n * 1.21))}$, \\ro{{más que con $20\\%$}} (${plata(int(n * 1.2))}$).", "A", "Argumentar", "problema_no_rutinario")


def s2_poblacion(r):
    n, p = r.choice([(12000, 8), (35000, 10), (8000, 15)])
    return S(f"Una comuna de ${num(n)}$ habitantes crece un ${pc(p)}$. ¿Cuántos habitantes tiene ahora?", f"${num(n * (100 + p) // 100)}$",
             [(f"${num(n * p // 100)}$", "da solo el aumento"), (f"${num(n + p)}$", "suma el porcentaje"), (f"${num(n * (100 - p) // 100)}$", "aplica una disminución")], "Se aplica el factor correspondiente.", "B", "Modelar")


def s2_factor(r):
    n, p = r.choice([(25000, 8), (40000, 12), (15000, 6)])
    return S(f"¿Qué cálculo da el valor de ${plata(n)}$ aumentado en un ${pc(p)}$?", f"${fac(p)}\\cdot{num(n)}$", [(f"${num(p / 100)}\\cdot{num(n)}$", "calcula solo el aumento"), (f"${fac(p, False)}\\cdot{num(n)}$", "aplica una disminución"), (f"{num(n)}+{p}" if False else f"${num(n)}+{p}$", "suma el porcentaje")],
             "Factor de aumento $1+\\dfrac{p}{100}$.", "M")


def s2_dos(r):
    return S("Un precio sube un $10\\%$ y luego otro $10\\%$. ¿En qué porcentaje subió en total?", "$21\\%$", [("$20\\%$", "suma los porcentajes"), ("$11\\%$", "suma 10 y 1"), ("$100\\%$", "multiplica 10 por 10")],
             "$1{,}1\\cdot1{,}1=1{,}21$.", "A", "Argumentar") if r.random() < 2 else None


def s2_cuenta(r):
    n, p = r.choice([(32000, 12), (45000, 10), (28000, 15)])
    return S(f"La cuenta del agua de ${plata(n)}$ sube un ${pc(p)}$. ¿Cuánto más se paga?", f"${plata(n * p // 100)}$", [(f"${plata(n * (100 + p) // 100)}$", "da la cuenta total"), (f"${plata(p * 100)}$", "usa el porcentaje como pesos"), (f"${plata(n // p)}$", "divide")],
             "Se aplica el factor correspondiente.", "B", "Modelar")


def s2_pasaje(r):
    n, p = r.choice([(800, 25), (1200, 15), (700, 20)])
    return S(f"Un pasaje de ${plata(n)}$ sube un ${pc(p)}$. ¿Cuál es el nuevo precio?", f"${plata(n * (100 + p) // 100)}$", [(f"${plata(n * p // 100)}$", "da solo el aumento"), (f"${plata(n + p)}$", "suma el porcentaje"), (f"${plata(n * (100 - p) // 100)}$", "aplica un descuento")],
             "Se aplica el factor correspondiente.", "B", "Modelar")


# 03 · disminuciones
def e3_auto(r):
    n, p = r.choice([(8000000, 15), (6500000, 12), (10000000, 20)])
    return E("Calcula el valor del auto después de la depreciación.", f"Un auto de ${plata(n)}$ pierde el ${pc(p)}$ de su valor en un año.", f"${fac(p, False)}\\cdot{num(n)}=\\ro{{{plata(n * (100 - p) // 100)}}}$", "M", "Modelar", "problema_rutinario")


def e3_agua(r):
    n, p = r.choice([(250, 20), (180, 15), (400, 30)])
    return E("Calcula el nuevo consumo después de la disminución.", f"Una familia consume ${n}$ litros diarios y los reduce un ${pc(p)}$.", f"$\\ro{{{num(n * (100 - p) / 100)}}}$ litros", "B", "Modelar", "problema_rutinario")


def e3_dos(r):
    return E("Calcula el precio final después de dos descuentos del $20\\%$ y compáralo con uno del $40\\%$.", "Precio inicial $\\$50{.}000$",
             "$0{,}8\\cdot0{,}8=0{,}64$: $\\$32{.}000$, \\ro{más caro que con $40\\%$} ($\\$30{.}000$).", "A", "Argumentar", "problema_no_rutinario") if r.random() < 2 else None


def e3_factor(r):
    n, p = r.choice([(45000, 35), (19990, 30), (12500, 20)])
    return E("Calcula el precio con descuento usando el factor y redondea al peso.", f"${plata(n)}$ con ${pc(p)}$ de descuento", f"${fac(p, False)}\\cdot{num(n)}=\\ro{{{plata(round(n * (100 - p) / 100))}}}$", "M")


def e3_ahorro(r):
    n, p = r.choice([(60000, 25), (32000, 15), (80000, 10)])
    return E("Calcula cuánto se ahorra y cuánto se paga.", f"Un producto de ${plata(n)}$ con ${pc(p)}$ de descuento", f"Ahorro ${plata(n * p // 100)}$; se paga $\\ro{{{plata(n * (100 - p) // 100)}}}$", "B", "Modelar", "problema_rutinario")


def s3_auto(r):
    n, p = r.choice([(8000000, 15), (10000000, 20)])
    return S(f"Un auto de ${plata(n)}$ pierde el ${pc(p)}$ de su valor. ¿Cuánto vale ahora?", f"${plata(n * (100 - p) // 100)}$", [(f"${plata(n * p // 100)}$", "da la pérdida"), (f"${plata(n * (100 + p) // 100)}$", "aplica un aumento"), (f"${plata(n - p * 1000)}$", "resta el porcentaje en miles")],
             "Se aplica el factor correspondiente.", "M", "Modelar")


def s3_dos(r):
    return S("Un precio baja un $20\\%$ y luego otro $20\\%$. ¿En qué porcentaje bajó en total?", "$36\\%$", [("$40\\%$", "suma los porcentajes"), ("$4\\%$", "multiplica 0,2 por 0,2"), ("$64\\%$", "da lo que queda")],
             "$0{,}8\\cdot0{,}8=0{,}64$: baja el $36\\%$.", "A", "Argumentar") if r.random() < 2 else None


# 04 · del factor al porcentaje
def e4_lee(r):
    f = r.choice([1.12, 0.85, 1.4, 0.6, 1.05, 0.97, 2, 0.5])
    return E("Indica si el factor representa un aumento o una disminución y de qué porcentaje.", f"Factor ${num(f)}$", f"\\ro{{{'Aumento' if f > 1 else 'Disminución'} de {num(round(abs(f - 1) * 100, 2))}\\%}}", "B", "Representar")


def e4_escribe(r):
    p = r.choice([3, 7, 18, 45, 60])
    sube = r.random() < 0.5
    return E("Escribe el factor que corresponde a la variación.", f"{'Aumento' if sube else 'Disminución'} de ${pc(p)}$", f"$\\ro{{{fac(p, sube)}}}$", "B", "Representar")


def e4_contexto(r):
    f, n = r.choice([(1.08, 50000), (0.9, 30000), (1.15, 20000)])
    return E("Interpreta el factor en el contexto y calcula el nuevo valor.", f"El precio de ${plata(n)}$ se multiplica por ${num(f)}$.",
             f"{'Sube' if f > 1 else 'Baja'} un ${pc(round(abs(f - 1) * 100))}$: $\\ro{{{plata(int(n * f))}}}$", "M", "Modelar")


def e4_compara(r):
    return E("Ordena los factores desde la mayor disminución hasta el mayor aumento.", "$1{,}2$, $0{,}85$, $1{,}05$, $0{,}7$", "$\\ro{0{,}7<0{,}85<1{,}05<1{,}2}$", "M", "Argumentar") if r.random() < 2 else None


def e4_dos(r):
    f1, f2 = r.choice([(1.1, 0.9), (1.2, 0.8), (1.5, 0.5)])
    return E("Calcula el factor total de aplicar ambos factores seguidos e interpreta el resultado.", f"${num(f1)}$ y luego ${num(f2)}$",
             f"${num(round(f1 * f2, 2))}$: \\ro{{baja un {num(round((1 - f1 * f2) * 100))}\\%}} en total.", "A", "Argumentar", "problema_no_rutinario")


def e4_desde(r):
    a, b = r.choice([(500, 600), (800, 600), (1200, 1500), (250, 200)])
    return E("Calcula el factor que transforma el primer valor en el segundo e interprétalo.", f"De ${num(a)}$ a ${num(b)}$", f"$\\dfrac{{{num(b)}}}{{{num(a)}}}=\\ro{{{num(b / a)}}}$: {'aumento' if b > a else 'disminución'} de ${pc(round(abs(b / a - 1) * 100))}$", "M")


def e4_uno(r):
    return E("Explica qué significa multiplicar por el factor $1$.", "Factor $1$", "No hay variación: \\ro{el valor queda igual} ($0\\%$).", "B", "Argumentar") if r.random() < 2 else None


def e4_cien(r):
    return E("Explica por qué no existe un factor de disminución menor que $0$.", "Factores negativos", "Una disminución mayor que el $100\\%$ dejaría un valor negativo, \\ro{lo que no tiene sentido} para precios o cantidades.", "A", "Argumentar") if r.random() < 2 else None


def s4_lee(r):
    f = r.choice([1.12, 0.85, 1.4, 0.6])
    p = round(abs(f - 1) * 100)
    return S(f"¿Qué variación representa el factor ${num(f)}$?", f"{'Aumento' if f > 1 else 'Disminución'} de ${pc(p)}$", [(f"{'Disminución' if f > 1 else 'Aumento'} de ${pc(p)}$", "confunde el sentido"), (f"{'Aumento' if f > 1 else 'Disminución'} de ${pc(round(f * 100))}$", "lee el factor como porcentaje"),
                                                                                                                          (f"{'Aumento' if f > 1 else 'Disminución'} de ${pc(round(f * 10))}$", "multiplica por 10")], f"${num(f)}={'1+' if f > 1 else '1-'}{num(abs(f - 1))}$.", "B")


def s4_escribe(r):
    p = r.choice([3, 7, 18, 45])
    return S(f"¿Qué factor corresponde a una disminución del ${pc(p)}$?", f"${fac(p, False)}$", [(f"${fac(p)}$", "aplica un aumento"), (f"${num(p / 100)}$", "usa el porcentaje"), (f"${num(1 - p / 1000)}$", "divide por 1.000")],
             "Se escribe $1-\\dfrac{p}{100}$.", "B")


def s4_dos(r):
    return S("Un precio se multiplica por $1{,}2$ y luego por $0{,}8$. ¿Qué ocurre con el precio?", "Baja un $4\\%$", [("Queda igual", "cree que se compensan"), ("Sube un $40\\%$", "suma los factores"), ("Baja un $20\\%$", "considera solo el segundo")],
             "$1{,}2\\cdot0{,}8=0{,}96$.", "A", "Argumentar") if r.random() < 2 else None


def s4_desde(r):
    a, b = r.choice([(500, 600), (800, 600), (1200, 1500)])
    return S(f"¿Por qué factor se multiplica ${num(a)}$ para obtener ${num(b)}$?", f"${num(b / a)}$", [(f"${num(a / b)}$", "invierte el cociente"), (f"${num(b - a)}$", "resta"), (f"${num(round(abs(b - a) / a, 2))}$", "da solo la variación")],
             f"$\\dfrac{{{num(b)}}}{{{num(a)}}}$.", "M")


def s4_contexto(r):
    return S("El precio de un producto se multiplicó por $0{,}75$. ¿Qué ocurrió?", "Tuvo un descuento del $25\\%$", [("Tuvo un descuento del $75\\%$", "lee el factor como descuento"), ("Subió un $25\\%$", "confunde el sentido"), ("Subió un $75\\%$", "lee el factor como aumento")],
             "$0{,}75=1-0{,}25$.", "B", "Modelar") if r.random() < 2 else None


def s4_compara(r):
    return S("¿Cuál de los siguientes factores representa el mayor aumento?", "$1{,}3$", [("$1{,}03$", "compara por cantidad de cifras"), ("$0{,}3$", "es una disminución"), ("$1{,}25$", "compara mal")],
             "$1{,}3$ es un aumento del $30\\%$.", "M", "Argumentar") if r.random() < 2 else None


def s4_uno(r):
    return S("¿Qué factor deja una cantidad sin cambios?", "$1$", [("$0$", "anula la cantidad"), ("$1{,}0\\%$", "confunde factor con porcentaje"), ("$100$", "usa el 100%")], "Multiplicar por $1$ no cambia.", "B") if r.random() < 2 else None


# 05 · variación porcentual
def e5_contexto(r):
    a, b, ctx = r.choice([(1600, 1800, "El kilo de pan"), (800, 720, "El pasaje"), (2500, 3000, "La entrada al cine")])
    return E("Calcula la variación porcentual e indica si fue aumento o disminución.", f"{ctx} pasó de ${plata(a)}$ a ${plata(b)}$.", f"$\\dfrac{{{num(b - a)}}}{{{num(a)}}}=\\ro{{{pc(round((b - a) * 100 / a, 1))}}}$", "M", "Modelar", "problema_rutinario")


def e5_error(r):
    return E("Revisa el cálculo y corrígelo.", "Para la variación de $500$ a $400$, Javiera dividió $100$ por $400$ y obtuvo $25\\%$.", "Se divide por el valor inicial: $\\dfrac{-100}{500}=\\ro{-20\\%}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e5_compara(r):
    return E("Calcula ambas variaciones y explica por qué no son iguales.", "De $100$ a $150$ y de $150$ a $100$", "$+50\\%$ y $-33{,}\\overline{3}\\%$: \\ro{cambia el valor inicial}.", "A", "Argumentar") if r.random() < 2 else None


def e5_tabla(r):
    vals = r.choice([(200, 250, 300), (400, 360, 324), (100, 120, 150)])
    v1 = round((vals[1] - vals[0]) * 100 / vals[0], 1)
    v2 = round((vals[2] - vals[1]) * 100 / vals[1], 1)
    return E("Calcula la variación porcentual de cada mes respecto del anterior.", f"Enero ${vals[0]}$, febrero ${vals[1]}$, marzo ${vals[2]}$", f"Febrero $\\ro{{{pc(v1)}}}$; marzo $\\ro{{{pc(v2)}}}$", "M")


def e5_nota(r):
    a, b = r.choice([(40, 50), (50, 60), (55, 66)])
    return E("Calcula la variación porcentual de la nota.", f"Una nota sube de ${num(a / 10)}$ a ${num(b / 10)}$.", f"$\\ro{{{pc(round((b - a) * 100 / a, 1))}}}$", "B")


def e5_precio_doble(r):
    return E("Explica qué variación porcentual tiene un precio que se duplica y uno que se reduce a la mitad.", "Duplicar y reducir a la mitad", "Duplicar es $\\ro{+100\\%}$; reducir a la mitad es $\\ro{-50\\%}$.", "M", "Argumentar") if r.random() < 2 else None


def e5_mat(r):
    a, b = r.choice([(120, 150), (300, 270), (80, 100)])
    return E("Calcula la variación porcentual de la matrícula del colegio.", f"De ${a}$ a ${b}$ estudiantes", f"$\\ro{{{pc(round((b - a) * 100 / a, 1))}}}$", "B", "Modelar", "problema_rutinario")


def e5_desde_p(r):
    a, p = r.choice([(400, 25), (800, 15), (2000, 8)])
    return E("Calcula el valor final conociendo la variación porcentual.", f"Valor inicial ${num(a)}$ y variación $+{pc(p)}$", f"$\\ro{{{num(a * (100 + p) // 100)}}}$", "B")


# 06 · valor inicial
def e6_rebaja(r):
    p, v = r.choice([(40, 18000), (25, 30000), (20, 16000)])
    return E("Calcula el precio antes de la rebaja dividiendo por el factor.", f"Tras una rebaja del ${pc(p)}$ un juego cuesta ${plata(v)}$.", f"${num(v)}:{fac(p, False)}=\\ro{{{plata(round(v * 100 / (100 - p)))}}}$", "M", "Modelar", "problema_rutinario")


def e6_iva(r):
    v = r.choice([11900, 23800, 5950])
    return E("Calcula el precio sin IVA dividiendo por $1{,}19$.", f"Precio con IVA ${plata(v)}$", f"$\\ro{{{plata(round(v / 1.19))}}}$", "M", "Modelar", "problema_rutinario")


def e6_poblacion(r):
    p, v = r.choice([(10, 22000), (20, 36000), (5, 21000)])
    return E("Calcula la población antes del crecimiento.", f"Después de crecer un ${pc(p)}$, una ciudad tiene ${num(v)}$ habitantes.", f"${num(v)}:{fac(p)}=\\ro{{{num(round(v * 100 / (100 + p)))}}}$", "M", "Modelar", "problema_rutinario")


def e6_error(r):
    return E("Revisa el razonamiento y corrígelo.", "Un precio subió un $20\\%$ y quedó en $\\$12{.}000$. Lucas calculó el precio inicial restando el $20\\%$ de $\\$12{.}000$.",
             "El $20\\%$ es del precio inicial, no del final: $12{.}000:1{,}2=\\ro{\\$10{.}000}$.", "A", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e6_sueldo(r):
    p, v = r.choice([(5, 525000), (4, 520000), (10, 660000)])
    return E("Calcula el sueldo antes del reajuste.", f"Después de un reajuste del ${pc(p)}$ el sueldo es ${plata(v)}$.", f"$\\ro{{{plata(round(v * 100 / (100 + p)))}}}$", "M", "Modelar", "problema_rutinario")


def e6_verifica(r):
    a, p = r.choice([(40000, 25), (12000, 50)])
    return E("Comprueba el valor inicial aplicando la variación.", f"¿Es ${plata(a)}$ el precio antes de un alza del ${pc(p)}$ si ahora cuesta ${plata(a * (100 + p) // 100)}$?", f"${plata(a)}\\cdot{fac(p)}={plata(a * (100 + p) // 100)}$: \\ro{{sí}}.", "B", "Argumentar")


def s6_rebaja(r):
    p, v = r.choice([(40, 18000), (25, 30000), (20, 16000)])
    return S(f"Tras una rebaja del ${pc(p)}$, un producto cuesta ${plata(v)}$. ¿Cuánto costaba antes?", f"${plata(round(v * 100 / (100 - p)))}$",
             [(f"${plata(v * (100 + p) // 100)}$", "aumenta el precio final en el mismo porcentaje"), (f"${plata(v * (100 - p) // 100)}$", "aplica otra rebaja"), (f"${plata(v + p * 100)}$", "suma el porcentaje")], "Se divide por el factor.", "A", "Modelar")


def s6_iva(r):
    return S("Un producto cuesta $\\$11{.}900$ con IVA ($19\\%$). ¿Cuál es su precio sin IVA?", "$\\$10{.}000$", [("$\\$9{.}639$", "resta el 19% del precio final"), ("$\\$14{.}161$", "suma el IVA otra vez"), ("$\\$1{.}900$", "da el IVA")],
             "$11{.}900:1{,}19$.", "M", "Modelar") if r.random() < 2 else None


def s6_poblacion(r):
    p, v = r.choice([(10, 22000), (20, 36000)])
    return S(f"Después de crecer un ${pc(p)}$, un pueblo tiene ${num(v)}$ habitantes. ¿Cuántos tenía antes?", f"${num(round(v * 100 / (100 + p)))}$",
             [(f"${num(v * (100 - p) // 100)}$", "resta el porcentaje del valor final"), (f"${num(v - p)}$", "resta el porcentaje"), (f"${num(v * (100 + p) // 100)}$", "aplica otro aumento")], "Se aplica el factor correspondiente.", "M", "Modelar")


def s6_sueldo(r):
    return S("Después de un reajuste del $10\\%$, un sueldo es $\\$660{.}000$. ¿Cuál era antes?", "$\\$600{.}000$", [("$\\$594{.}000$", "resta el 10% del valor final"), ("$\\$726{.}000$", "aplica otro aumento"), ("$\\$650{.}000$", "resta 10 mil")],
             "$660{.}000:1{,}1$.", "M", "Modelar") if r.random() < 2 else None


def s6_verifica(r):
    return S("¿Qué cálculo da el precio antes de una rebaja del $30\\%$ si ahora cuesta $\\$14{.}000$?", "$14{.}000:0{,}7$", [("$14{.}000\\cdot1{,}3$", "aplica un aumento del 30%"), ("$14{.}000\\cdot0{,}7$", "aplica otra rebaja"), ("$14{.}000:1{,}3$", "divide por el factor equivocado")],
             "Precio inicial por $0{,}7$ da $14{.}000$.", "A", "Argumentar") if r.random() < 2 else None


# 10 · interés anual
def e10_simple(r):
    c, p = r.choice([(100000, 5), (200000, 4), (500000, 3)])
    return E("Calcula el monto al cabo de un año.", f"Se depositan ${plata(c)}$ al ${pc(p)}$ anual.", f"$\\ro{{{plata(c * (100 + p) // 100)}}}$", "B", "Modelar", "problema_rutinario")


def e10_dos(r):
    c, p = r.choice([(100000, 10), (200000, 5), (400000, 5)])
    return E("Calcula el monto al cabo de dos años si los intereses se dejan en la cuenta.", f"${plata(c)}$ al ${pc(p)}$ anual", f"$\\ro{{{plata(round(c * (1 + p / 100) ** 2))}}}$", "M", "Modelar", "problema_rutinario")


def e10_tres(r):
    c = r.choice([100000, 1000000])
    return E("Calcula el monto al cabo de tres años con interés compuesto del $10\\%$ anual.", f"${plata(c)}$", f"${num(c)}\\cdot1{{,}}1^3=\\ro{{{plata(round(c * 1.331))}}}$", "A", "Modelar", "problema_no_rutinario")


def e10_interes(r):
    c, p = r.choice([(300000, 6), (150000, 8)])
    return E("Calcula solo el interés ganado en un año.", f"${plata(c)}$ al ${pc(p)}$ anual", f"$\\ro{{{plata(c * p // 100)}}}$", "B", "Modelar", "problema_rutinario")


def e10_tasa(r):
    c, m = r.choice([(200000, 210000), (500000, 520000), (100000, 106000)])
    return E("Calcula la tasa de interés anual.", f"Se depositaron ${plata(c)}$ y al año hay ${plata(m)}$.", f"$\\ro{{{pc(round((m - c) * 100 / c, 1))}}}$", "M", "Modelar", "problema_rutinario")


def e10_compara(r):
    return E("Compara las dos opciones de ahorro a dos años y decide cuál conviene.", "$\\$100{.}000$: $6\\%$ anual compuesto o $\\$12{.}000$ fijos al final",
             "Compuesto: $\\$112{.}360$; fijo: $\\$112{.}000$: \\ro{conviene el compuesto}.", "A", "Argumentar", "problema_no_rutinario") if r.random() < 2 else None


def s10_simple(r):
    c, p = r.choice([(100000, 5), (200000, 4), (500000, 3)])
    return S(f"Se depositan ${plata(c)}$ al ${pc(p)}$ anual. ¿Cuánto hay al cabo de un año?", f"${plata(c * (100 + p) // 100)}$", [(f"${plata(c * p // 100)}$", "da solo el interés"), (f"${plata(c + p)}$", "suma el porcentaje"), (f"${plata(c * (100 - p) // 100)}$", "resta el interés")],
             "Se aplica el factor correspondiente.", "B", "Modelar")


def s10_dos(r):
    return S("Se depositan $\\$100{.}000$ al $10\\%$ anual y los intereses se dejan en la cuenta. ¿Cuánto hay al cabo de dos años?", "$\\$121{.}000$", [("$\\$120{.}000$", "calcula interés simple"), ("$\\$110{.}000$", "considera un año"), ("$\\$200{.}000$", "duplica")],
             "$100{.}000\\cdot1{,}1^2$.", "M", "Modelar") if r.random() < 2 else None


def s10_interes(r):
    c, p = r.choice([(300000, 6), (150000, 8)])
    return S(f"¿Cuánto interés gana en un año un depósito de ${plata(c)}$ al ${pc(p)}$ anual?", f"${plata(c * p // 100)}$", [(f"${plata(c * (100 + p) // 100)}$", "da el monto total"), (f"${plata(p * 1000)}$", "usa el porcentaje en miles"), (f"${plata(c // p)}$", "divide")],
             "Se aplica el factor correspondiente.", "B", "Modelar")


def s10_tasa(r):
    c, m = r.choice([(200000, 210000), (500000, 520000)])
    return S(f"Se depositaron ${plata(c)}$ y al año hay ${plata(m)}$. ¿Cuál fue la tasa anual?", f"${pc(round((m - c) * 100 / c, 1))}$", [(f"${pc(round((m - c) / 1000))}$", "usa la ganancia en miles"), (f"${pc(round(m * 100 / c))}$", "da el porcentaje del total"), (f"${pc(round((m - c) * 100 / m, 1))}$", "divide por el monto final")],
             "Se aplica el factor correspondiente.", "M", "Modelar")


def s10_tres(r):
    return S("¿Por qué número se multiplica un capital para obtener el monto después de $3$ años al $10\\%$ anual compuesto?", "$1{,}1^3$", [("$1{,}3$", "suma los intereses"), ("$0{,}1^3$", "eleva solo la tasa"), ("$3{,}1$", "suma 3")],
             "Cada año se multiplica por $1{,}1$.", "A") if r.random() < 2 else None


def s10_compara(r):
    return S("¿Qué genera más dinero en dos años con $\\$100{.}000$?", "$10\\%$ anual compuesto", [("$10\\%$ anual simple", "no considera los intereses sobre intereses"), ("$\\$20{.}000$ fijos", "iguala al simple"), ("Todas dan lo mismo", "no calcula")],
             "Compuesto $\\$121{.}000$ frente a $\\$120{.}000$.", "A", "Argumentar") if r.random() < 2 else None


def s10_cual(r):
    return S("¿Qué expresión da el monto de $C$ pesos al $5\\%$ anual compuesto por $n$ años?", "$C\\cdot1{,}05^n$", [("$C\\cdot0{,}05^n$", "eleva solo la tasa"), ("$C+0{,}05n$", "suma la tasa"), ("$C\\cdot1{,}05\\cdot n$", "multiplica por los años")],
             "Se multiplica por $1{,}05$ cada año.", "A") if r.random() < 2 else None


# 11 · tablas y gráficos
def e11_tabla(r):
    vals = r.choice([(200, 240, 288), (500, 450, 405), (1000, 1100, 1210)])
    return E("Calcula la variación porcentual de cada período y comenta si es constante.", f"Valores: ${vals[0]}$, ${vals[1]}$, ${vals[2]}$",
             f"${pc(round((vals[1] - vals[0]) * 100 / vals[0]))}$ y ${pc(round((vals[2] - vals[1]) * 100 / vals[1]))}$: \\ro{{variación constante}}.", "M", "Argumentar")


def e11_total(r):
    return E("Calcula la variación porcentual entre el primer y el último valor de la tabla.", "Precio: $\\$2{.}000$ (2024), $\\$2{.}400$ (2025), $\\$3{.}000$ (2026)", "$\\dfrac{1000}{2000}=\\ro{50\\%}$", "M") if r.random() < 2 else None


def e11_lee(r):
    return E("Interpreta la variación del gráfico en una oración.", "Las ventas del gráfico bajan de $80$ a $60$ unidades entre dos meses.", "Las ventas \\ro{bajaron un $25\\%$}.", "B", "Argumentar") if r.random() < 2 else None


def s11_tabla(r):
    vals = r.choice([(200, 250), (400, 300), (150, 180)])
    return S(f"Las ventas fueron ${vals[0]}$ en marzo y ${vals[1]}$ en abril. ¿Cuál fue la variación porcentual?", f"${pc(round((vals[1] - vals[0]) * 100 / vals[0], 1))}$",
             [(f"${pc(abs(vals[1] - vals[0]))}$", "usa la diferencia como porcentaje"), (f"${pc(round((vals[1] - vals[0]) * 100 / vals[1], 1))}$", "divide por el valor final"), (f"${pc(round(vals[1] * 100 / vals[0]))}$", "da el porcentaje del final respecto del inicial")],
             "Diferencia dividida por el valor inicial.", "M")


def s11_constante(r):
    return S("Las ventas de una tienda fueron $100$, $110$ y $121$ en tres meses. ¿Qué se puede afirmar?", "Crecieron un $10\\%$ cada mes", [("Crecieron $10$ unidades cada mes", "mira solo el primer aumento"),
                                                                                                                                       ("Crecieron un $21\\%$ cada mes", "usa la variación total"), ("No variaron", "no calcula")],
             "$110:100=1{,}1$ y $121:110=1{,}1$.", "M", "Argumentar") if r.random() < 2 else None


def s11_total(r):
    return S("Un precio pasó de $\\$2{.}000$ a $\\$2{.}400$ y luego a $\\$3{.}000$. ¿Cuál fue la variación total?", "$50\\%$", [("$45\\%$", "suma $20\\%$ y $25\\%$"), ("$1{.}000\\%$", "usa la diferencia"), ("$25\\%$", "considera solo el último período")],
             "$\\dfrac{1000}{2000}$.", "A") if r.random() < 2 else None


def s11_lee(r):
    return S("En un gráfico, un valor pasa de $80$ a $60$. ¿Qué variación porcentual tiene?", "$-25\\%$", [("$-20\\%$", "usa la diferencia como porcentaje"), ("$-33\\%$", "divide por el valor final"), ("$+25\\%$", "olvida el signo")],
             "$\\dfrac{-20}{80}$.", "B") if r.random() < 2 else None


def s11_mayor(r):
    return S("¿En qué período fue mayor la variación porcentual? $A$: de $50$ a $60$; $B$: de $200$ a $220$.", "En $A$", [("En $B$", "compara diferencias absolutas"), ("Son iguales", "compara mal"), ("No se puede saber", "no calcula")],
             "$A$: $20\\%$; $B$: $10\\%$.", "M", "Argumentar") if r.random() < 2 else None


def s11_ultimo(r):
    return S("Si una cantidad baja un $50\\%$ y luego sube un $50\\%$, ¿qué ocurre?", "Queda un $25\\%$ más baja", [("Vuelve al valor inicial", "cree que se compensan"), ("Queda un $50\\%$ más baja", "considera solo la baja"), ("Sube un $25\\%$", "confunde el sentido")],
             "$0{,}5\\cdot1{,}5=0{,}75$.", "A", "Argumentar") if r.random() < 2 else None


# 12 · problemas
def s12_bencina(r):
    return S("La bencina bajó de $\\$1{.}300$ a $\\$1{.}235$ el litro. ¿Cuál fue la variación porcentual?", "$-5\\%$", [("$-65\\%$", "usa la diferencia como porcentaje"), ("$-5{,}3\\%$", "divide por el valor final"), ("$+5\\%$", "olvida el signo")],
             "$\\dfrac{-65}{1300}$.", "M") if r.random() < 2 else None


def s12_sube_baja(r):
    return S("Un producto sube un $25\\%$ y luego tiene un $20\\%$ de descuento. ¿Qué ocurre con su precio?", "Vuelve al precio inicial", [("Sube un $5\\%$", "resta los porcentajes"), ("Baja un $5\\%$", "resta al revés"), ("Sube un $45\\%$", "suma los porcentajes")],
             "$1{,}25\\cdot0{,}8=1$.", "A", "Argumentar") if r.random() < 2 else None


def s12_cuotas(r):
    return S("Un televisor cuesta $\\$300{.}000$ al contado o $12$ cuotas de $\\$28{.}000$. ¿En qué porcentaje es más caro en cuotas?", "$12\\%$", [("$36\\%$", "usa la diferencia en miles"), ("$28\\%$", "usa el valor de la cuota"), ("$10{,}7\\%$", "divide por el total en cuotas")],
             "$336{.}000$ es $1{,}12$ veces $300{.}000$.", "A", "Modelar") if r.random() < 2 else None


def s12_nota(r):
    return S("Un curso tenía un $60\\%$ de aprobación y subió a un $75\\%$. ¿En cuántos puntos porcentuales subió?", "$15$", [("$25$", "calcula la variación porcentual"), ("$75$", "da el valor final"), ("$135$", "suma")],
             "$75-60=15$ puntos.", "M", "Argumentar") if r.random() < 2 else None


def s12_oferta(r):
    return S("¿Qué oferta es mejor para un producto de $\\$40{.}000$: $3\\times2$ comprando $3$, o $30\\%$ de descuento en cada uno?", "El $3\\times2$", [("El $30\\%$", "no calcula el $3\\times2$ como $33\\%$"), ("Son iguales", "no compara"), ("Ninguna", "no calcula")],
             "$3\\times2$ equivale a un $33{,}\\overline{3}\\%$ de descuento.", "A", "Argumentar") if r.random() < 2 else None


PLANTILLAS = {
    1: {"sm": [s1_factor, s1_lee, s1_doble, s1_iva, s1_compara]},
    2: {"ej": [e2_sueldo, e2_poblacion, e2_dos], "sm": [s2_pasaje, s2_cuenta, s2_poblacion, s2_factor, s2_dos]},
    3: {"ej": [e3_agua, e3_ahorro, e3_auto, e3_factor, e3_dos], "sm": [s3_auto, s3_dos]},
    4: {"ej": [e4_escribe, e4_lee, e4_contexto, e4_desde, e4_uno, e4_compara, e4_dos, e4_cien], "sm": [s4_escribe, s4_lee, s4_contexto, s4_uno, s4_desde, s4_compara, s4_dos]},
    5: {"ej": [e5_nota, e5_mat, e5_desde_p, e5_contexto, e5_tabla, e5_precio_doble, e5_compara, e5_error]},
    6: {"ej": [e6_verifica, e6_rebaja, e6_iva, e6_poblacion, e6_sueldo, e6_error], "sm": [s6_rebaja, s6_poblacion, s6_iva, s6_sueldo, s6_verifica]},
    10: {"ej": [e10_simple, e10_interes, e10_dos, e10_tasa, e10_tres, e10_compara], "sm": [s10_simple, s10_interes, s10_tasa, s10_dos, s10_tres, s10_compara, s10_cual]},
    11: {"ej": [e11_tabla, e11_total, e11_lee], "sm": [s11_tabla, s11_lee, s11_constante, s11_mayor, s11_total, s11_ultimo]},
    12: {"sm": [s12_nota, s12_bencina, s12_sube_baja, s12_cuotas, s12_oferta]},
}
