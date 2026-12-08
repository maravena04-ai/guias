"""Regla 30 · 8B-NUM-RAIZ (raíz cuadrada, 8° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, S, num


def e1_entre(r):
    a = r.randint(50, 300)
    c = [k * k for k in range(1, 30) if a <= k * k <= a + 60]
    return E("Escribe los cuadrados perfectos del intervalo.", f"Entre ${a}$ y ${a + 60}$", f"$\\ro{{{',\\ '.join(map(str, c)) if c else 'ninguno'}}}$", "B")


def e1_factores(r):
    n = r.choice([36, 100, 144, 225, 324, 400, 576])
    return E("Usa la descomposición en factores primos para decidir si el número es cuadrado perfecto.", f"Número ${n}$ (descompón en primos)",
             f"Todos los exponentes de sus factores primos son pares: \\ro{{sí, ${n}={int(math.isqrt(n))}^2$}}.", "M", "Argumentar")


def e1_multiplica(r):
    n, k = r.choice([(12, 3), (18, 2), (20, 5), (50, 2), (27, 3), (8, 2)])
    return E("Encuentra el menor número natural por el que hay que multiplicar para obtener un cuadrado perfecto.", f"${n}$", f"$\\ro{{{k}}}$: ${n}\\cdot{k}={n * k}={int(math.isqrt(n * k))}^2$", "A", "Resolver problemas", "problema_no_rutinario")


def e1_ultima(r):
    return E("Explica por qué ningún cuadrado perfecto termina en $2$, $3$, $7$ u $8$.", "Últimas cifras de $0^2$ a $9^2$",
             "Los cuadrados de $0$ a $9$ terminan en $0,1,4,9,6,5,6,9,4,1$: \\ro{nunca en $2,3,7,8$}.", "A", "Argumentar") if r.random() < 2 else None


def e1_suma_impares(r):
    n = r.randint(4, 9)
    return E("Comprueba que la suma de los primeros impares es un cuadrado perfecto.", f"Los primeros ${n}$ impares", f"$1+3+\\dots+{2 * n - 1}=\\ro{{{n * n}}}={n}^2$", "M", "Argumentar")


def e1_siguiente(r):
    n = r.randint(30, 500)
    k = math.isqrt(n) + 1
    return E("Encuentra el menor cuadrado perfecto mayor que el número.", f"${n}$", f"$\\ro{{{k * k}}}={k}^2$", "B")


def s1_cual(r):
    k = r.randint(11, 25)
    return S("¿Cuál de los siguientes números es cuadrado perfecto?", f"${k * k}$", [(f"${k * k + 1}$", "elige el siguiente del cuadrado"), (f"${k * k - 2}$", "elige un número cercano sin comprobar"), (f"${k * 20}$", "multiplica por 20")],
             f"${k}^2={k * k}$.", "B")


def s1_multiplica(r):
    n, k = r.choice([(12, 3), (18, 2), (20, 5), (50, 2), (8, 2)])
    return S(f"¿Por qué número natural (el menor) hay que multiplicar ${n}$ para obtener un cuadrado perfecto?", f"${k}$", [(f"${n}$", "multiplica por sí mismo"), (f"${k * 2}$", "toma un múltiplo"), ("$4$" if k != 4 else "$9$", "usa un cuadrado")],
             f"${n}\\cdot{k}={n * k}$.", "A")


def s1_siguiente(r):
    n = r.randint(30, 500)
    k = math.isqrt(n) + 1
    return S(f"¿Cuál es el menor cuadrado perfecto mayor que ${n}$?", f"${k * k}$", [(f"${(k - 1) ** 2}$", "da el anterior"), (f"${(k + 1) ** 2}$", "salta uno"), (f"${n + 1}$", "suma 1")],
             f"${k}^2={k * k}$.", "B")


def s1_impares(r):
    n = r.randint(5, 9)
    return S(f"¿Cuánto es la suma de los primeros ${n}$ números impares?", f"${n * n}$", [(f"${2 * n}$", "multiplica por 2"), (f"${n * (n + 1)}$", "usa la suma de pares"), (f"${(n - 1) ** 2}$", "cuenta uno menos")],
             f"$1+3+\\dots+{2 * n - 1}={n}^2$.", "M")


def s1_ultima(r):
    return S("¿En cuál de las siguientes cifras NO puede terminar un cuadrado perfecto?", "$7$", [("$9$", "no recuerda $3^2=9$"), ("$6$", "no recuerda $4^2=16$"), ("$5$", "no recuerda $5^2=25$")],
             "Los cuadrados terminan en $0,1,4,5,6,9$.", "M", "Argumentar") if r.random() < 2 else None


def s1_entre(r):
    a = r.choice([100, 200, 300])
    c = [k * k for k in range(1, 30) if a <= k * k <= a + 100]
    return S(f"¿Cuántos cuadrados perfectos hay entre ${a}$ y ${a + 100}$, ambos incluidos?", f"${len(c)}$", [(f"${len(c) + 1}$", "cuenta uno de más"), (f"${len(c) - 1}$", "olvida uno"), ("$10$", "divide por 10")],
             f"Son ${', '.join(map(str, c))}$.", "A")


def s1_factores(r):
    return S("¿Cuál de las siguientes descomposiciones corresponde a un cuadrado perfecto?", "$2^4\\cdot3^2$", [("$2^3\\cdot3^2$", "no revisa el exponente de 2"), ("$2^2\\cdot3$", "no revisa el exponente de 3"), ("$2\\cdot3^4$", "solo mira el exponente de 3")],
             "Todos los exponentes deben ser pares.", "A", "Argumentar") if r.random() < 2 else None


# 02 · lado del cuadrado
def e2_perimetro(r):
    l = r.randint(4, 30)
    return E("Calcula el perímetro del cuadrado conociendo su área.", f"Área ${l * l}$ m$^2$", f"Lado ${l}$ m; perímetro $\\ro{{{4 * l}}}$ m", "M", "Modelar", "problema_rutinario")


def e2_rectangulo(r):
    a, b = r.choice([(4, 9), (2, 8), (3, 12), (5, 20), (8, 18)])
    l = math.isqrt(a * b)
    return E("Encuentra el lado de un cuadrado con la misma área que el rectángulo.", f"Rectángulo de ${a}$ cm por ${b}$ cm", f"Área ${a * b}$; lado $\\ro{{{l}}}$ cm", "M", "Modelar", "problema_rutinario")


def e2_baldosas(r):
    n = r.choice([64, 100, 144, 225, 400])
    return E("Calcula cuántas baldosas van en cada lado del cuadrado.", f"Se forma un cuadrado con ${n}$ baldosas cuadradas iguales.", f"$\\sqrt{{{n}}}=\\ro{{{math.isqrt(n)}}}$ baldosas por lado", "B", "Modelar", "problema_rutinario")


def e2_cuatro(r):
    l = r.randint(3, 15)
    return E("Calcula el lado del cuadrado formado por cuatro cuadrados iguales del área dada.", f"Cuatro cuadrados de ${l * l}$ cm$^2$ cada uno forman un cuadrado mayor.", f"Área ${4 * l * l}$; lado $\\ro{{{2 * l}}}$ cm", "A", "Modelar", "problema_no_rutinario")


def e2_mitad(r):
    l = r.randint(2, 10) * 2
    return E("Calcula el área de un cuadrado cuyo lado es la mitad del lado del cuadrado dado.", f"Cuadrado de área ${l * l}$ cm$^2$", f"Lado ${l}$; mitad ${l // 2}$; área $\\ro{{{l * l // 4}}}$ cm$^2$", "M", "Argumentar")


def e2_terreno(r):
    l = r.randint(10, 40)
    return E("Calcula cuántos metros de cerco se necesitan para rodear el terreno cuadrado.", f"Terreno de ${num(l * l)}$ m$^2$", f"Lado ${l}$ m; cerco $\\ro{{{4 * l}}}$ m", "M", "Modelar", "problema_rutinario")


def e2_compara(r):
    a, b = r.randint(3, 12), r.randint(3, 12)
    if a == b:
        return None
    return E("Compara los lados de los dos cuadrados.", f"Cuadrado A de ${a * a}$ cm$^2$ y cuadrado B de ${b * b}$ cm$^2$", f"Lados ${a}$ y ${b}$: \\ro{{{'A' if a > b else 'B'} es mayor}} por ${abs(a - b)}$ cm.", "B", "Argumentar")


def e2_decimal(r):
    l = r.choice([1.2, 1.5, 0.8, 2.5, 0.6])
    return E("Encuentra el lado del cuadrado; la medida es decimal.", f"Área ${num(round(l * l, 2))}$ m$^2$", f"$\\ro{{{num(l)}}}$ m", "M")


def e2_porque(r):
    return E("Explica por qué la raíz cuadrada de un área da el lado del cuadrado.", "$A=\\ell^2$", "Si $A=\\ell^2$, el lado es el número que al cuadrado da $A$: \\ro{$\\ell=\\sqrt{A}$}.", "A", "Argumentar") if r.random() < 2 else None


def e2_hoja(r):
    l = r.randint(5, 12)
    return E("Calcula el área de cada cuadradito si la hoja cuadrada se divide en la cuadrícula indicada.", f"Hoja de ${l * l * 4}$ cm$^2$ dividida en $2\\times2$", f"Cada cuadradito: $\\ro{{{l * l}}}$ cm$^2$ (lado ${l}$ cm)", "M")


def s2_rect(r):
    a, b = r.choice([(4, 9), (2, 8), (3, 12), (5, 20)])
    l = math.isqrt(a * b)
    return S(f"¿Cuánto mide el lado de un cuadrado con la misma área que un rectángulo de ${a}$ cm por ${b}$ cm?", f"${l}$ cm",
             [(f"${(a + b) // 2}$ cm" if (a + b) // 2 != l else f"${l + 1}$ cm", "promedia los lados"), (f"${a * b}$ cm", "da el área"), (f"${2 * (a + b) // 4}$ cm" if 2 * (a + b) // 4 not in (l, (a + b) // 2) else f"${l + 2}$ cm", "usa el perímetro")],
             f"Área ${a * b}$; $\\sqrt{{{a * b}}}={l}$.", "M", "Modelar")


def s2_perim(r):
    l = r.randint(4, 30)
    return S(f"Un cuadrado tiene ${l * l}$ m$^2$ de área. ¿Cuál es su perímetro?", f"${4 * l}$ m", [(f"${l}$ m", "da el lado"), (f"${4 * l * l}$ m", "multiplica el área por 4"), (f"${2 * l}$ m", "suma dos lados")],
             f"Lado ${l}$.", "M")


def s2_baldosas(r):
    n = r.choice([64, 100, 144, 225])
    return S(f"Con ${n}$ baldosas iguales se arma un cuadrado. ¿Cuántas van por lado?", f"${math.isqrt(n)}$", [(f"${n // 4}$", "divide por 4"), (f"${n // 2}$", "divide por 2"), (f"${math.isqrt(n) + 1}$", "cuenta una de más")],
             f"$\\sqrt{{{n}}}$.", "B")


def s2_cuatro(r):
    l = r.randint(3, 12)
    return S(f"Cuatro cuadrados de ${l * l}$ cm$^2$ forman un cuadrado mayor. ¿Cuánto mide su lado?", f"${2 * l}$ cm", [(f"${4 * l}$ cm", "multiplica por 4"), (f"${l}$ cm", "da el lado pequeño"), (f"${4 * l * l}$ cm", "da el área")],
             f"Área ${4 * l * l}$.", "A")


# 03 · operación inversa
def e3_verifica(r):
    n = r.randint(11, 30)
    return E("Comprueba el resultado de la raíz elevando al cuadrado.", f"$\\sqrt{{{n * n}}}={n}$", f"${n}^2={n * n}$: \\ro{{es correcto}}.", "B", "Argumentar")


def e3_cual(r):
    n = r.randint(4, 15)
    return E("Encuentra el número que falta.", f"$\\sqrt{{\\square}}={n}$", f"$\\square=\\ro{{{n * n}}}$", "B", "Resolver problemas", "numero_que_falta")


def e3_ecuacion(r):
    n = r.randint(4, 15)
    return E("Encuentra el número natural que cumple la condición.", f"$x^2={n * n}$, con $x$ natural", f"$x=\\sqrt{{{n * n}}}=\\ro{{{n}}}$", "M")


def e3_error(r):
    n = r.randint(4, 12)
    return E("Revisa el cálculo y corrígelo.", f"Agustín escribió $\\sqrt{{{n * n}}}={n * n // 2}$.", f"Dividió por $2$: $\\sqrt{{{n * n}}}=\\ro{{{n}}}$ porque ${n}^2={n * n}$.", "M", "Argumentar", "detecta_el_error")


def e3_cadena(r):
    n = r.randint(2, 6)
    return E("Calcula y explica por qué la raíz deshace el cuadrado.", f"$\\sqrt{{{n}^2}}$ y $(\\sqrt{{{n * n}}})^2$", f"Ambos dan $\\ro{{{n}}}$ y $\\ro{{{n * n}}}$: son operaciones inversas.", "A", "Argumentar")


def e3_tabla(r):
    ns = r.sample(range(11, 21), 3)
    return E("Completa la tabla de cuadrados y raíces.", ",\\ ".join(f"$\\sqrt{{{n * n}}}$" for n in ns), "$\\ro{" + ",\\ ".join(map(str, ns)) + "}$", "B", "Representar", "representacion")


def e3_negativo(r):
    return E("Explica por qué $\\sqrt{-16}$ no es un número real.", "$\\sqrt{-16}$", "Ningún número real elevado al cuadrado da negativo: \\ro{no existe en los reales}.", "A", "Argumentar") if r.random() < 2 else None


def s3_falta(r):
    n = r.randint(4, 15)
    return S(f"¿Qué número cumple $\\sqrt{{\\square}}={n}$?", f"${n * n}$", [(f"${2 * n}$", "multiplica por 2"), (f"${n}$", "repite el número"), (f"${n * n + n}$", "suma")], f"${n}^2={n * n}$.", "B")


def s3_inversa(r):
    n = r.randint(3, 9)
    return S(f"¿Cuál es el valor de $(\\sqrt{{{n * n}}})^2$?", f"${n * n}$", [(f"${n}$", "olvida el cuadrado"), (f"${n ** 4}$", "eleva dos veces"), (f"${2 * n}$", "multiplica por 2")], "Raíz y cuadrado se anulan.", "M")


def s3_ecuacion(r):
    n = r.randint(4, 15)
    return S(f"¿Qué número natural cumple $x^2={n * n}$?", f"${n}$", [(f"${n * n // 2}$", "divide por 2"), (f"${n * n}$", "repite el cuadrado"), (f"${n + 1}$", "se equivoca al probar")], f"$\\sqrt{{{n * n}}}$.", "B")


def s3_neg(r):
    return S("¿Cuál de las siguientes raíces NO es un número real?", "$\\sqrt{-9}$", [("$\\sqrt{9}$", "no lee la negación"), ("$-\\sqrt{9}$", "confunde el signo fuera de la raíz"), ("$\\sqrt{0}$", "cree que la raíz de cero no existe")],
             "No hay real cuyo cuadrado sea $-9$.", "A", "Argumentar") if r.random() < 2 else None


def s3_error(r):
    n = r.randint(4, 12)
    return S(f"Un estudiante dice que $\\sqrt{{{n * n}}}={n * n // 2}$. ¿Qué error comete?", "Divide por $2$ en vez de buscar el número que al cuadrado da el radicando",
             [("Ninguno", "no comprueba"), ("Debió multiplicar por $2$", "confunde con el doble"), ("Debió restar $2$", "confunde la operación")], f"$\\sqrt{{{n * n}}}={n}$.", "M", "Argumentar")


# 04 · números grandes
def e4_factores(r):
    n = r.choice([324, 441, 576, 784, 1296, 2025])
    return E("Calcula la raíz usando la descomposición en factores primos.", f"$\\sqrt{{{num(n)}}}$ con factores primos", f"$\\ro{{{math.isqrt(n)}}}$", "M")


def e4_ceros(r):
    a = r.randint(2, 9)
    e = r.choice([2, 4])
    n = a * a * 10 ** e
    return E("Calcula la raíz separando los ceros en pares.", f"$\\sqrt{{{num(n)}}}$", f"$\\ro{{{num(a * 10 ** (e // 2))}}}$", "B")


def e4_producto(r):
    a, b = r.choice([(4, 49), (9, 64), (16, 25), (25, 36)])
    return E("Calcula la raíz escribiendo el número como producto de dos cuadrados.", f"$\\sqrt{{{a * b}}}$ con ${a * b}={a}\\cdot{b}$", f"$\\sqrt{{{a}}}\\cdot\\sqrt{{{b}}}=\\ro{{{math.isqrt(a) * math.isqrt(b)}}}$", "M")


def e4_ultima(r):
    n = r.randint(21, 49)
    return E("Usa la última cifra y el tamaño para encontrar la raíz exacta.", f"$\\sqrt{{{num(n * n)}}}$", f"$\\ro{{{n}}}$: ${n}^2={num(n * n)}$", "A", "Argumentar")


def e4_estima(r):
    n = r.randint(21, 49)
    return E("Indica entre qué decenas está la raíz y luego encuéntrala.", f"$\\sqrt{{{num(n * n)}}}$", f"Entre ${(n // 10) * 10}$ y ${(n // 10 + 1) * 10}$: $\\ro{{{n}}}$", "M")


def e4_area(r):
    n = r.randint(25, 60)
    return E("Calcula el lado de la plaza cuadrada.", f"Plaza de ${num(n * n)}$ m$^2$", f"$\\ro{{{n}}}$ m", "B", "Modelar", "problema_rutinario")


def e4_mil(r):
    a = r.randint(11, 30)
    return E("Calcula la raíz usando que $\\sqrt{100}=10$.", f"$\\sqrt{{{num(a * a * 100)}}}$", f"$\\ro{{{a * 10}}}$", "M")


def e4_verifica(r):
    n = r.randint(21, 45)
    return E("Comprueba si el número es la raíz exacta y corrige si no lo es.", f"¿Es $\\sqrt{{{num(n * n)}}}={n + 1}$?", f"${n + 1}^2={num((n + 1) ** 2)}$: no; la raíz es $\\ro{{{n}}}$.", "M", "Argumentar")


def s4_ceros(r):
    a, e = r.randint(2, 9), r.choice([2, 4])
    n = a * a * 10 ** e
    return S(f"¿Cuál es el valor de $\\sqrt{{{num(n)}}}$?", f"${num(a * 10 ** (e // 2))}$", [(f"${num(a * 10 ** e)}$", "no divide los ceros en pares"), (f"${num(a * 10 ** (e // 2 - 1))}$" if e > 2 else f"${a}$", "quita ceros de más"), (f"${num(n // 2)}$", "divide por 2")],
             "Los ceros se separan en pares.", "B")


def s4_factores(r):
    n = r.choice([324, 441, 576, 784])
    return S(f"¿Cuál es el valor de $\\sqrt{{{n}}}$?", f"${math.isqrt(n)}$", [(f"${n // 2}$", "divide por 2"), (f"${math.isqrt(n) + 2}$", "estima por exceso"), (f"${math.isqrt(n) - 2}$", "estima por defecto")],
             f"${math.isqrt(n)}^2={n}$.", "M")


def s4_producto(r):
    a, b = r.choice([(4, 49), (9, 64), (16, 25)])
    return S(f"¿Cuál es el valor de $\\sqrt{{{a}\\cdot{b}}}$?", f"${math.isqrt(a) * math.isqrt(b)}$", [(f"${math.isqrt(a) + math.isqrt(b)}$", "suma las raíces"), (f"${a * b}$", "no saca raíz"), (f"${(a + b) // 2}$", "promedia")],
             "La raíz de un producto es el producto de las raíces.", "M")


def s4_ultima(r):
    n = r.randint(21, 49)
    return S(f"¿Cuál es el valor de $\\sqrt{{{num(n * n)}}}$?", f"${n}$", [(f"${n + 10}$", "se equivoca de decena"), (f"${n - 2}$" if (n - 2) % 10 != n % 10 else f"${n + 2}$", "se equivoca de unidad"), (f"${n * n // 100}$", "toma las primeras cifras")],
             f"${n}^2={num(n * n)}$.", "A")


def s4_area(r):
    n = r.randint(25, 60)
    return S(f"Una plaza cuadrada tiene ${num(n * n)}$ m$^2$. ¿Cuánto mide su lado?", f"${n}$ m", [(f"${num(n * n // 4)}$ m", "divide por 4"), (f"${num(n * n // 2)}$ m", "divide por 2"), (f"${n + 5}$ m", "estima mal")],
             f"$\\sqrt{{{num(n * n)}}}$.", "B")


def s4_mil(r):
    a = r.randint(11, 30)
    return S(f"¿Cuál es el valor de $\\sqrt{{{num(a * a * 100)}}}$?", f"${a * 10}$", [(f"${a}$", "olvida el $\\sqrt{100}$"), (f"${a * 100}$", "no saca raíz de 100"), (f"${num(a * a)}$", "no saca raíz")],
             "$\\sqrt{a^2\\cdot100}=10a$.", "M")


def s4_estima(r):
    n = r.randint(21, 49)
    return S(f"¿Entre qué decenas está $\\sqrt{{{num(n * n)}}}$?", f"Entre ${(n // 10) * 10}$ y ${(n // 10 + 1) * 10}$", [(f"Entre ${(n // 10 + 1) * 10}$ y ${(n // 10 + 2) * 10}$", "estima por exceso"), (f"Entre ${(n // 10 - 1) * 10}$ y ${(n // 10) * 10}$", "estima por defecto"), ("Entre $100$ y $200$", "divide el radicando")],
             "Se comparan con los cuadrados de las decenas.", "M")


# 05-07 · estimación, décima y recta
def e5_cerca(r):
    n = r.randint(20, 150)
    if math.isqrt(n) ** 2 == n:
        return None
    k = math.isqrt(n)
    c = k if n - k * k < (k + 1) ** 2 - n else k + 1
    return E("Encuentra el número entero más cercano a la raíz y justifica.", f"$\\sqrt{{{n}}}$", f"Entre ${k}$ y ${k + 1}$; más cerca de $\\ro{{{c}}}$.", "M", "Argumentar")


def e6_tabla(r):
    n = r.choice([7, 11, 13, 17, 19, 23])
    k = math.isqrt(n)
    d = int(math.sqrt(n) * 10) / 10
    return E("Aproxima la raíz a la décima probando cuadrados de decimales.", f"$\\sqrt{{{n}}}$ (prueba entre ${k}$ y ${k + 1}$)", f"${num(d)}^2={num(round(d * d, 2))}$ y ${num(d + 0.1)}^2={num(round((d + 0.1) ** 2, 2))}$: $\\ro{{{num(round(math.sqrt(n), 1))}}}$", "M")


def e6_verifica(r):
    n = r.choice([10, 15, 20, 30, 40])
    d = round(math.sqrt(n), 1)
    return E("Comprueba elevando al cuadrado si la aproximación es buena.", f"$\\sqrt{{{n}}}\\approx{num(d)}$", f"${num(d)}^2={num(round(d * d, 2))}$, cercano a ${n}$: \\ro{{es buena}}.", "B", "Argumentar")


def e6_calc(r):
    n = r.choice([2, 3, 5, 6, 8, 10])
    return E("Usa la calculadora y aproxima a la centésima.", f"$\\sqrt{{{n}}}$", f"$\\ro{{{num(round(math.sqrt(n), 2))}}}$", "B")


def e6_cuadrado(r):
    a = r.choice([10, 20, 50])
    return E("Aproxima a la décima el lado del cuadrado.", f"Cuadrado de ${a}$ cm$^2$", f"$\\sqrt{{{a}}}\\approx\\ro{{{num(round(math.sqrt(a), 1))}}}$ cm", "M", "Modelar", "problema_rutinario")


def e6_error(r):
    return E("Revisa la aproximación y corrígela.", "Emilia aproximó $\\sqrt{10}\\approx5$.", "$5^2=25$, muy lejos de $10$: $\\sqrt{10}\\approx\\ro{3{,}2}$.", "M", "Argumentar", "detecta_el_error") if r.random() < 2 else None


def e6_ordena(r):
    ns = r.sample([5, 8, 12, 15, 20, 27], 3)
    return E("Aproxima cada raíz a la décima y ordénalas.", ",\\ ".join(f"$\\sqrt{{{n}}}$" for n in ns), "$\\ro{" + "<".join(f"\\sqrt{{{n}}}" for n in sorted(ns)) + "}$", "B")


def s6_tabla(r):
    n = r.choice([7, 11, 13, 17, 19])
    d = round(math.sqrt(n), 1)
    return S(f"¿Cuál es la aproximación de $\\sqrt{{{n}}}$ a la décima?", f"${num(d)}$", [(f"${num(round(d + 0.2, 1))}$", "se pasa al probar"), (f"${num(round(d - 0.2, 1))}$", "se queda corto"), (f"${num(n / 2)}$", "divide por 2")],
             f"${num(d)}^2\\approx{n}$.", "M")


def s6_cuadrado(r):
    a = r.choice([10, 20, 50])
    return S(f"¿Cuánto mide aproximadamente el lado de un cuadrado de ${a}$ cm$^2$?", f"${num(round(math.sqrt(a), 1))}$ cm", [(f"${num(a / 4)}$ cm", "divide por 4"), (f"${num(a / 2)}$ cm", "divide por 2"), (f"${math.isqrt(a)}$ cm", "trunca sin aproximar")],
             f"$\\sqrt{{{a}}}$.", "M") if num(a / 4) != str(math.isqrt(a)) else None


def s6_verifica(r):
    n = r.choice([10, 15, 30])
    d = round(math.sqrt(n), 1)
    return S(f"¿Qué cálculo comprueba que $\\sqrt{{{n}}}\\approx{num(d)}$?", f"${num(d)}^2\\approx{n}$", [(f"${num(d)}\\cdot2\\approx{n}$", "duplica"), (f"${num(d)}+{num(d)}\\approx{n}$", "suma"), (f"${n}:2={num(d)}$", "divide por 2")],
             "Se eleva al cuadrado.", "B", "Argumentar")


def s6_orden(r):
    return S("¿Cuál es el orden correcto?", "$\\sqrt{5}<2{,}5<\\sqrt{8}$", [("$2{,}5<\\sqrt{5}<\\sqrt{8}$", "estima mal $\\sqrt{5}$"), ("$\\sqrt{5}<\\sqrt{8}<2{,}5$", "estima mal $\\sqrt{8}$"), ("$\\sqrt{8}<\\sqrt{5}<2{,}5$", "invierte las raíces")],
             "$\\sqrt5\\approx2{,}2$ y $\\sqrt8\\approx2{,}8$.", "A") if r.random() < 2 else None


def s6_error(r):
    return S("¿Cuál es la mejor aproximación de $\\sqrt{10}$?", "$3{,}2$", [("$5$", "divide por 2"), ("$3{,}0$", "trunca"), ("$3{,}5$", "promedia 3 y 4")], "$3{,}2^2=10{,}24$.", "B") if r.random() < 2 else None


def s6_calc(r):
    n = r.choice([2, 3, 5])
    return S(f"¿Cuál es el valor de $\\sqrt{{{n}}}$ aproximado a la centésima?", f"${num(round(math.sqrt(n), 2))}$", [(f"${num(round(math.sqrt(n), 1))}0$" if False else f"${num(round(math.sqrt(n) + 0.1, 2))}$", "suma una décima"), (f"${num(n / 2)}$", "divide por 2"), (f"${num(round(math.sqrt(n) - 0.05, 2))}$", "redondea mal")],
             "Con calculadora.", "B")


def e7_ubica(r):
    n = r.randint(20, 90)
    if math.isqrt(n) ** 2 == n:
        return None
    return E("Indica entre qué enteros consecutivos se ubica la raíz en la recta numérica.", f"$\\sqrt{{{n}}}$", f"Entre $\\ro{{{math.isqrt(n)}}}$ y $\\ro{{{math.isqrt(n) + 1}}}$", "B", "Representar")


def e7_entre(r):
    a = r.randint(3, 8)
    return E("Escribe tres raíces cuadradas no exactas que estén entre los enteros dados.", f"Entre ${a}$ y ${a + 1}$", f"Por ejemplo $\\ro{{\\sqrt{{{a * a + 1}}},\\ \\sqrt{{{a * a + 2}}},\\ \\sqrt{{{a * a + 3}}}}}$", "M", "Representar")


def e7_cuantas(r):
    a = r.randint(3, 8)
    return E("Cuenta cuántas raíces de números naturales están estrictamente entre los dos enteros.", f"Entre ${a}$ y ${a + 1}$", f"De $\\sqrt{{{a * a + 1}}}$ a $\\sqrt{{{(a + 1) ** 2 - 1}}}$: \\ro{{{2 * a}}}.", "A", "Argumentar")


def s7_ubica(r):
    n = r.randint(20, 90)
    if math.isqrt(n) ** 2 == n:
        return None
    k = math.isqrt(n)
    return S(f"¿Entre qué enteros se ubica $\\sqrt{{{n}}}$ en la recta numérica?", f"${k}$ y ${k + 1}$", [(f"${k + 1}$ y ${k + 2}$", "estima por exceso"), (f"${k - 1}$ y ${k}$", "estima por defecto"), (f"${n // 10}$ y ${n // 10 + 1}$", "usa las decenas del número")] if n // 10 not in (k, k - 1, k + 1) else
             [(f"${k + 1}$ y ${k + 2}$", "estima por exceso"), (f"${k - 1}$ y ${k}$", "estima por defecto"), (f"${n // 2}$ y ${n // 2 + 1}$", "divide por 2")], f"${k}^2<{n}<{k + 1}^2$.", "B", "Representar")


def s7_entre(r):
    a = r.randint(3, 8)
    return S(f"¿Qué número está entre ${a}$ y ${a + 1}$?", f"$\\sqrt{{{a * a + 2}}}$", [(f"$\\sqrt{{{a + 1}}}$", "confunde el entero con el radicando"), (f"$\\sqrt{{{(a + 1) ** 2 + 1}}}$", "se pasa"), (f"$\\sqrt{{{a * a}}}$", "da el borde")],
             f"${a}^2<{a * a + 2}<{a + 1}^2$.", "M", "Representar")


def s7_cuantas(r):
    a = r.randint(3, 8)
    return S(f"¿Cuántas raíces de números naturales están estrictamente entre ${a}$ y ${a + 1}$?", f"${2 * a}$", [(f"${2 * a + 1}$", "cuenta un borde"), (f"${a}$", "cuenta la mitad"), ("$1$", "cree que hay una sola")],
             f"De ${a * a + 1}$ a ${(a + 1) ** 2 - 1}$.", "A")


def s7_cerca(r):
    n = r.choice([24, 35, 48, 63, 80])
    return S(f"¿A qué entero está más cerca $\\sqrt{{{n}}}$?", f"${math.isqrt(n) + 1}$", [(f"${math.isqrt(n)}$", "trunca"), (f"${n // 10}$", "usa la decena"), (f"${math.isqrt(n) + 2}$", "estima de más")],
             f"${n}$ está justo bajo ${(math.isqrt(n) + 1) ** 2}$.", "M") if n // 10 not in (math.isqrt(n), math.isqrt(n) + 1, math.isqrt(n) + 2) else None


def s7_comp(r):
    a = r.randint(3, 9)
    return S(f"¿Qué es mayor, $\\sqrt{{{a * a + 3}}}$ o ${a}$?", f"$\\sqrt{{{a * a + 3}}}$", [(f"${a}$", "compara radicando con número"), ("Son iguales", "aproxima de más"), ("No se puede saber", "no compara cuadrados")],
             f"${a}=\\sqrt{{{a * a}}}<\\sqrt{{{a * a + 3}}}$.", "B", "Argumentar")


def s8_dec(r):
    a = r.choice([3, 4, 5, 6, 7, 8, 9])
    return S(f"¿Cuál es el valor de $\\sqrt{{0{{,}}{a * a:02d}}}$?", f"$0{{,}}{a}$", [(f"$0{{,}}0{a}$", "cuenta mal las cifras decimales"), (f"${a}$", "omite la coma"), (f"$0{{,}}{a * a // 2:02d}$", "divide por 2")],
             f"$0{{,}}{a}^2=0{{,}}{a * a:02d}$.", "M")


# 09-10 · propiedades y combinadas
def s9_suma(r):
    a, b = r.choice([(9, 16), (36, 64), (25, 144)])
    return S(f"¿Cuál de las siguientes igualdades es correcta?", f"$\\sqrt{{{a}}}+\\sqrt{{{b}}}={math.isqrt(a) + math.isqrt(b)}$", [(f"$\\sqrt{{{a}}}+\\sqrt{{{b}}}=\\sqrt{{{a + b}}}$", "suma los radicandos"), (f"$\\sqrt{{{a}}}+\\sqrt{{{b}}}={math.isqrt(a) * math.isqrt(b)}$", "multiplica las raíces"), (f"$\\sqrt{{{a}}}+\\sqrt{{{b}}}={a + b}$", "no saca raíz")],
             "La raíz no se distribuye en la suma.", "A", "Argumentar")


def s9_div(r):
    a, b = r.choice([(100, 4), (144, 9), (400, 16)])
    return S(f"¿Cuál es el valor de $\\sqrt{{{a}:{b}}}$?", f"${math.isqrt(a // b)}$", [(f"${a // b}$", "no saca raíz"), (f"${math.isqrt(a) - math.isqrt(b)}$", "resta las raíces"), (f"${math.isqrt(a)}$", "solo saca la raíz del dividendo")],
             "La raíz de un cociente es el cociente de las raíces.", "M")


def s9_producto(r):
    a, b = r.choice([(2, 8), (3, 12), (5, 20), (2, 18)])
    return S(f"¿Cuál es el valor de $\\sqrt{{{a}}}\\cdot\\sqrt{{{b}}}$?", f"${math.isqrt(a * b)}$", [(f"$\\sqrt{{{a + b}}}$", "suma los radicandos"), (f"${a * b}$", "no saca raíz"), (f"${a + b}$", "suma")],
             f"$\\sqrt{{{a * b}}}$.", "A")


def s9_cuadrado(r):
    n = r.randint(2, 9)
    return S(f"¿Cuál es el valor de $\\sqrt{{{n}^2}}$?", f"${n}$", [(f"${n * n}$", "olvida la raíz"), (f"${2 * n}$", "multiplica por 2"), (f"$\\sqrt{{{n}}}$", "quita solo el exponente")], "La raíz deshace el cuadrado.", "B")


def s10_comb(r):
    a, b, c = r.choice([(16, 9, 2), (25, 4, 3), (36, 49, 2)])
    v = c * math.isqrt(a) - math.isqrt(b)
    return S(f"¿Cuál es el valor de ${c}\\sqrt{{{a}}}-\\sqrt{{{b}}}$?", f"${v}$", [(f"$\\sqrt{{{c * a - b}}}$" if math.isqrt(c * a - b) ** 2 != c * a - b else f"${v + 1}$", "opera dentro de la raíz"), (f"${math.isqrt(c * a) - math.isqrt(b) if math.isqrt(c * a) ** 2 == c * a else c * a - b}$", "multiplica dentro de la raíz"), (f"${c * (math.isqrt(a) - math.isqrt(b))}$", "multiplica todo")],
             f"${c}\\cdot{math.isqrt(a)}-{math.isqrt(b)}$.", "M")


def s10_pit(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12), (8, 15)])
    return S(f"¿Cuál es el valor de $\\sqrt{{{a}^2+{b}^2}}$?", f"${math.isqrt(a * a + b * b)}$", [(f"${a + b}$", "saca raíz término a término"), (f"${a * a + b * b}$", "no saca raíz"), (f"${a * b}$", "multiplica")],
             f"$\\sqrt{{{a * a + b * b}}}$.", "A")


def s10_frac(r):
    a, b = r.choice([(4, 9), (16, 25), (1, 4)])
    return S(f"¿Cuál es el valor de $\\sqrt{{\\dfrac{{{a}}}{{{b}}}}}+1$?", f"$\\dfrac{{{math.isqrt(a) + math.isqrt(b)}}}{{{math.isqrt(b)}}}$", [(f"$\\dfrac{{{math.isqrt(a) + 1}}}{{{math.isqrt(b)}}}$", "suma 1 al numerador"), (f"$\\dfrac{{{a + b}}}{{{b}}}$", "no saca raíz"), (f"$\\dfrac{{{math.isqrt(a)}}}{{{math.isqrt(b)}}}$", "olvida sumar 1")],
             "Se saca la raíz y se suma $1$.", "M")


def s10_doble(r):
    a = r.choice([16, 81, 256])
    return S(f"¿Cuál es el valor de $\\sqrt{{\\sqrt{{{a}}}}}$?", f"${math.isqrt(math.isqrt(a))}$", [(f"${math.isqrt(a)}$", "saca una sola raíz"), (f"${a // 4}$", "divide por 4"), (f"${a // 2}$", "divide por 2")],
             "Se saca la raíz dos veces.", "A")


def s10_cuad(r):
    a, b = r.choice([(9, 16), (4, 25), (36, 64)])
    return S(f"¿Cuál es el valor de $(\\sqrt{{{a}}}+\\sqrt{{{b}}})^2$?", f"${(math.isqrt(a) + math.isqrt(b)) ** 2}$", [(f"${a + b}$", "eleva término a término"), (f"${math.isqrt(a) + math.isqrt(b)}$", "olvida el cuadrado"), (f"${2 * (math.isqrt(a) + math.isqrt(b))}$", "multiplica por 2")],
             "Primero la suma, luego el cuadrado.", "M")


def s12_cerco(r):
    a = r.choice([400, 625, 900])
    return S(f"Un terreno cuadrado de ${a}$ m$^2$ se cerca con $3$ vueltas de alambre. ¿Cuántos metros de alambre se necesitan?", f"${12 * math.isqrt(a)}$ m", [(f"${4 * math.isqrt(a)}$ m", "da una vuelta"), (f"${3 * math.isqrt(a)}$ m", "usa un lado por vuelta"), (f"${3 * a}$ m", "multiplica el área")],
             f"Lado ${math.isqrt(a)}$; perímetro ${4 * math.isqrt(a)}$.", "A", "Modelar")


def s12_sillas(r):
    n = r.choice([150, 200, 300])
    k = math.isqrt(n)
    return S(f"Con ${n}$ sillas se arma el cuadrado más grande posible. ¿Cuántas sillas sobran?", f"${n - k * k}$", [(f"${k}$", "da las sillas por lado"), (f"${(k + 1) ** 2 - n}$", "da las que faltan para el siguiente"), ("$0$", "cree que no sobran")],
             f"${k}^2={k * k}$.", "A", "Modelar")


def s12_rect(r):
    a, b = r.choice([(8, 18), (2, 32), (4, 25)])
    return S(f"Un cuadrado tiene la misma área que un rectángulo de ${a}$ m por ${b}$ m. ¿Cuál es el perímetro del cuadrado?", f"${4 * math.isqrt(a * b)}$ m", [(f"${2 * (a + b)}$ m", "da el perímetro del rectángulo"), (f"${math.isqrt(a * b)}$ m", "da el lado"), (f"${a * b}$ m", "da el área")],
             f"Lado ${math.isqrt(a * b)}$.", "M", "Modelar")


def s12_pasto(r):
    l = r.randint(5, 15)
    return S(f"Se compran ${l * l}$ m$^2$ de pasto en rollos para un jardín cuadrado. ¿Cuánto mide el lado del jardín?", f"${l}$ m", [(f"${l * l // 4}$ m", "divide por 4"), (f"${2 * l}$ m", "duplica"), (f"${l * l // 2}$ m", "divide por 2")],
             f"$\\sqrt{{{l * l}}}$.", "B", "Modelar")


def e12_extra(r):
    l = r.randint(10, 20)
    return E("Resuelve el problema y responde con una oración.", f"Un mantel cuadrado tiene ${l * l * 100}$ cm$^2$. ¿Cuánto mide su lado en metros?", f"$\\sqrt{{{l * l * 100}}}={l * 10}$ cm $=\\ro{{{num(l / 10)}}}$ m", "M", "Modelar", "problema_rutinario")


def e5_contexto(r):
    a = r.randint(20, 120)
    if math.isqrt(a) ** 2 == a:
        return None
    k = math.isqrt(a)
    return E("Estima entre qué enteros está el lado del cuadrado y explica.", f"Un cuadrado de ${a}$ m$^2$ de área", f"Entre $\\ro{{{k}}}$ y $\\ro{{{k + 1}}}$ m, porque ${k * k}<{a}<{(k + 1) ** 2}$.", "M", "Modelar", "problema_rutinario")


def e5_compara(r):
    a = r.randint(3, 9)
    n = a * a + r.randint(1, 2 * a)
    return E("Decide qué número es mayor sin calculadora y justifica.", f"$\\sqrt{{{n}}}$ y ${a}$", f"${a}=\\sqrt{{{a * a}}}<\\sqrt{{{n}}}$: es mayor \\ro{{$\\sqrt{{{n}}}$}}.", "B", "Argumentar")


def e5_cuadrados(r):
    n = r.randint(20, 150)
    if math.isqrt(n) ** 2 == n:
        return None
    k = math.isqrt(n)
    return E("Escribe los cuadrados perfectos más cercanos (anterior y siguiente) y úsalos para acotar la raíz.", f"Raíz de ${n}$", f"${k * k}<{n}<{(k + 1) ** 2}$: $\\ro{{{k}<\\sqrt{{{n}}}<{k + 1}}}$", "B", "Representar")


PLANTILLAS = {
    1: {"ej": [e1_siguiente, e1_entre, e1_suma_impares, e1_factores, e1_multiplica, e1_ultima], "sm": [s1_cual, s1_siguiente, s1_impares, s1_entre, s1_multiplica, s1_factores, s1_ultima]},
    2: {"ej": [e2_baldosas, e2_compara, e2_perimetro, e2_terreno, e2_decimal, e2_rectangulo, e2_hoja, e2_mitad, e2_cuatro, e2_porque], "sm": [s2_baldosas, s2_perim, s2_rect, s2_cuatro]},
    3: {"ej": [e3_cual, e3_verifica, e3_tabla, e3_ecuacion, e3_error, e3_cadena, e3_negativo], "sm": [s3_falta, s3_ecuacion, s3_inversa, s3_error, s3_neg]},
    4: {"ej": [e4_ceros, e4_area, e4_mil, e4_producto, e4_factores, e4_estima, e4_verifica, e4_ultima], "sm": [s4_ceros, s4_area, s4_mil, s4_producto, s4_factores, s4_estima, s4_ultima]},
    5: {"ej": [e5_cerca, e5_cuadrados, e5_compara, e5_contexto]},
    6: {"ej": [e6_calc, e6_verifica, e6_ordena, e6_cuadrado, e6_tabla, e6_error], "sm": [s6_calc, s6_error, s6_verifica, s6_tabla, s6_cuadrado, s6_orden]},
    7: {"ej": [e7_ubica, e7_entre, e7_cuantas], "sm": [s7_ubica, s7_comp, s7_entre, s7_cerca, s7_cuantas]},
    8: {"sm": [s8_dec]},
    9: {"sm": [s9_cuadrado, s9_div, s9_suma, s9_producto]},
    10: {"sm": [s10_comb, s10_frac, s10_cuad, s10_pit, s10_doble]},
    12: {"ej": [e12_extra], "sm": [s12_pasto, s12_rect, s12_sillas, s12_cerco]},
}
