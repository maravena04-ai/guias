"""Regla 30 · 7B-NUM-DIV (divisibilidad, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from math import gcd

from util import E, S, num


def divisores(n):
    return [d for d in range(1, n + 1) if n % d == 0]


def primo(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def fact(n):
    out, d = {}, 2
    while n > 1:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    return out


def tex_fact(n):
    return "\\cdot ".join(f"{p}^{e}" if e > 1 else str(p) for p, e in sorted(fact(n).items()))


def lcm(a, b):
    return a * b // gcd(a, b)


def lista(xs):
    return ",\\ ".join(map(str, xs))


# ================================================================== 01 · múltiplos y divisores
def e1_entre(r):
    n = r.randint(6, 15)
    a = r.randint(20, 60)
    ms = [m for m in range(a, a + 40) if m % n == 0]
    return E("Escribe los múltiplos del número que están en el intervalo indicado.", f"Múltiplos de ${n}$ entre ${a}$ y ${a + 39}$",
             f"$\\ro{{{lista(ms)}}}$", "B")


def e1_es(r):
    a, b = r.randint(3, 15), r.randint(30, 150)
    return E("Decide si el primer número es divisor del segundo y justifica con una división.", f"¿Es ${a}$ divisor de ${b}$?",
             f"${b}:{a}={b // a}$, resto ${b % a}$: \\ro{{{'sí' if b % a == 0 else 'no'}}}.", "B", "Argumentar")


def e1_cuantos(r):
    n = r.choice([12, 18, 20, 24, 30, 36, 40, 48])
    return E("Escribe todos los divisores del número y cuéntalos.", f"Divisores de ${n}$", f"$\\ro{{{lista(divisores(n))}}}$: son ${len(divisores(n))}$.", "M")


def e1_menor_mayor(r):
    n = r.randint(6, 15)
    lim = r.randint(100, 300)
    return E("Encuentra el mayor múltiplo del número que no supera el límite.", f"Mayor múltiplo de ${n}$ menor o igual que ${lim}$", f"$\\ro{{{lim - lim % n}}}$", "M")


def e1_verdadero(r):
    a = r.randint(2, 9)
    return E("Explica por qué la afirmación es verdadera.", f"Todo número es múltiplo de sí mismo y de $1$; por ejemplo ${a * 7}$.",
             f"${a * 7}={a * 7}\\cdot1$: \\ro{{es múltiplo de $1$ y de sí mismo}}.", "A", "Argumentar")


def e1_par_divisor(r):
    n = r.choice([24, 36, 48, 60])
    pares = [(d, n // d) for d in divisores(n) if d <= n // d]
    return E("Escribe el número como producto de dos factores de todas las formas posibles.", f"${n}$",
             "$\\ro{" + ";\\ ".join(f"{a}\\cdot{b}" for a, b in pares) + "}$", "M", "Representar")


def s1_rango(r):
    n = r.randint(6, 12)
    a = r.randint(30, 70)
    ms = [m for m in range(a, a + 30) if m % n == 0]
    if len(ms) < 2:
        return None
    return S(f"¿Cuántos múltiplos de ${n}$ hay entre ${a}$ y ${a + 29}$?", f"${len(ms)}$",
             [(f"${len(ms) + 1}$", "cuenta un múltiplo fuera del intervalo"), (f"${len(ms) - 1}$", "olvida un múltiplo"), (f"${30 // n + 2}$" if 30 // n + 2 != len(ms) else "$0$", "divide la amplitud sin revisar")],
             f"Son ${lista(ms)}$.", "M")


def s1_ndiv(r):
    n = r.choice([12, 18, 20, 28, 30, 36])
    k = len(divisores(n))
    return S(f"¿Cuántos divisores tiene ${n}$?", f"${k}$", [(f"${k - 2}$", "no cuenta el $1$ ni el número"), (f"${k - 1}$", "olvida un divisor"), (f"${k + 1}$", "cuenta un número que no divide")],
             f"Divisores: ${lista(divisores(n))}$.", "M")


def s1_mayor(r):
    n, lim = r.randint(6, 15), r.randint(100, 300)
    m = lim - lim % n
    return S(f"¿Cuál es el mayor múltiplo de ${n}$ que no supera ${lim}$?", f"${m}$",
             [(f"${m + n}$", "se pasa del límite"), (f"${m - n}$", "toma un múltiplo menor"), (f"${lim // n}$", "da el cociente")], f"${lim}:{n}={lim // n}$, resto ${lim % n}$.", "M")


# ================================================================== 02 · pares e impares
def e2_producto(r):
    a, b = r.randint(10, 99), r.randint(10, 99)
    par = (a * b) % 2 == 0
    return E("Sin calcular el producto, indica si es par o impar y justifica.", f"${a}\\cdot{b}$",
             f"\\ro{{{'Par' if par else 'Impar'}}}: " + ("al menos un factor es par." if par else "ambos factores son impares."), "B", "Argumentar")


def e2_suma_tres(r):
    xs = [r.randint(10, 99) for _ in range(3)]
    par = sum(xs) % 2 == 0
    return E("Sin calcular la suma, indica si es par o impar contando los sumandos impares.", "$" + "+".join(map(str, xs)) + "$",
             f"Hay ${sum(x % 2 for x in xs)}$ impares: \\ro{{{'par' if par else 'impar'}}}.", "M", "Argumentar")


def e2_expresion(r):
    k = r.choice(["2n", "2n+1", "2n+3", "4n", "2n-1"])
    par = k in ("2n", "4n")
    return E("Indica si la expresión representa siempre un número par o siempre uno impar, si $n$ es natural.", f"${k}$",
             f"Siempre \\ro{{{'par' if par else 'impar'}}}.", "M", "Argumentar")


def e2_consec(r):
    n = r.randint(10, 60)
    return E("Encuentra los dos números impares consecutivos cuya suma es la indicada.", f"Suma ${4 * n}$",
             f"$x+(x+2)={4 * n}$: $\\ro{{{2 * n - 1}}}$ y $\\ro{{{2 * n + 1}}}$.", "A", "Modelar", "problema_no_rutinario")


def e2_diferencia(r):
    a, b = r.randint(100, 999), r.randint(10, 99)
    par = (a - b) % 2 == 0
    return E("Sin calcular, indica si la diferencia es par o impar.", f"${a}-{b}$", f"\\ro{{{'Par' if par else 'Impar'}}}.", "B", "Argumentar")


def e2_potencia(r):
    a, e = r.randint(3, 15), r.randint(2, 5)
    return E("Indica si la potencia es par o impar y explica.", f"${a}^{e}$",
             f"\\ro{{{'Par' if a % 2 == 0 else 'Impar'}}}: es un producto de factores {'pares' if a % 2 == 0 else 'impares'}.", "M", "Argumentar")


def e2_completa(r):
    a = r.randint(100, 999)
    return E("Escribe todas las cifras que pueden ir en el recuadro para que el número sea par.", f"${a // 10}\\square$", "$\\ro{0,\\ 2,\\ 4,\\ 6,\\ 8}$", "B")


def s2_producto(r):
    a, b = 2 * r.randint(5, 40) + 1, 2 * r.randint(5, 40) + 1
    return S(f"Sin calcular, ¿cómo es el producto ${a}\\cdot{b}$?", "Impar", [("Par", "cree que el producto de impares es par"), ("Puede ser par o impar", "no aplica la regla"), ("Múltiplo de $10$", "mira solo la última cifra")],
             "Impar por impar es impar.", "B", "Argumentar")


def s2_expr(r):
    return S("Si $n$ es un número natural, ¿cuál expresión es siempre par?", "$2n+4$", [("$2n+1$", "olvida que sumar $1$ cambia la paridad"), ("$n+2$", "no ve que depende de $n$"), ("$3n$", "confunde múltiplo de $3$ con par")],
             "$2n+4=2(n+2)$.", "M", "Argumentar") if r.random() < 2 else None


def s2_tres(r):
    xs = [r.randint(10, 99) for _ in range(3)]
    par = sum(xs) % 2 == 0
    return S(f"Sin calcular, la suma $" + "+".join(map(str, xs)) + "$ es:", "par" if par else "impar",
             [("impar" if par else "par", "cuenta mal los sumandos impares"), ("múltiplo de $3$", "confunde paridad con divisibilidad por 3"), ("cero", "confunde la suma")],
             f"Hay ${sum(x % 2 for x in xs)}$ sumandos impares.", "M", "Argumentar")


def s2_consec(r):
    n = r.randint(10, 60)
    return S(f"La suma de dos números impares consecutivos es ${4 * n}$. ¿Cuál es el mayor?", f"${2 * n + 1}$",
             [(f"${2 * n - 1}$", "da el menor"), (f"${2 * n}$", "da un número par"), (f"${2 * n + 2}$", "suma dos al número par")], f"$x+(x+2)={4 * n}$, $x={2 * n - 1}$.", "A", "Modelar")


def s2_cuantos(r):
    a, b = r.randint(10, 40), r.randint(50, 90)
    k = sum(1 for x in range(a, b + 1) if x % 2 == 0)
    return S(f"¿Cuántos números pares hay entre ${a}$ y ${b}$, ambos incluidos?", f"${k}$",
             [(f"${b - a + 1}$", "cuenta todos los números"), (f"${(b - a) // 2}$" if (b - a) // 2 != k else f"${k + 1}$", "divide la diferencia sin revisar los extremos"), (f"${k - 1}$" if k - 1 != (b - a) // 2 else f"${k + 2}$", "omite un extremo")],
             "Se cuentan de $2$ en $2$.", "A")


def s2_potencia(r):
    a = 2 * r.randint(2, 9) + 1
    return S(f"¿Cómo es ${a}^{r.randint(2, 5)}$?", "Impar", [("Par", "cree que elevar cambia la paridad"), ("Puede ser par o impar", "no aplica la regla"), ("Múltiplo de $2$", "confunde con par")],
             "Producto de factores impares.", "B", "Argumentar")


def s2_resta(r):
    return S("La diferencia entre un número par y uno impar es siempre:", "impar", [("par", "aplica la regla de la suma de pares"), ("cero", "confunde la operación"), ("múltiplo de $4$", "generaliza un caso")],
             "Par menos impar es impar.", "M", "Argumentar") if r.random() < 2 else None


# ================================================================== 03 · criterios
def e3_cifra(r):
    a = r.randint(10, 99)
    return E("Escribe todas las cifras que pueden ir en el recuadro para que el número sea divisible por $3$.", f"${a}\\square$",
             "$\\ro{" + ",\\ ".join(str(d) for d in range(10) if (a * 10 + d) % 3 == 0) + "}$", "M")


def e3_nueve(r):
    a = r.randint(100, 999)
    return E("Escribe la cifra que completa el número para que sea divisible por $9$.", f"${a}\\square$",
             f"$\\ro{{{[d for d in range(10) if (a * 10 + d) % 9 == 0][0]}}}$", "M")


def e3_cinco_diez(r):
    a = r.randint(100, 9999)
    return E("Explica por qué el número no puede ser divisible por $10$ si no lo es por $5$.", f"${num(a * 10 + r.choice([1, 2, 3, 4, 6, 7, 8, 9]))}$",
             "Todo múltiplo de $10$ termina en $0$ y, por eso, también es múltiplo de $5$: \\ro{no es divisible por $10$}.", "A", "Argumentar")


def e3_menor(r):
    k = r.choice([3, 9])
    a = r.randint(100, 900)
    m = a + (-a) % k
    return E(f"Encuentra el menor número mayor o igual que el dado que sea divisible por ${k}$.", f"${a}$", f"$\\ro{{{m}}}$", "B")


def e3_tabla(r):
    xs = r.sample(range(100, 999), 3)
    return E("Marca, para cada número, si es divisible por $2$, $3$ y $5$.", ",\\ ".join(f"${x}$" for x in xs),
             "; ".join(f"${x}$: " + (", ".join(str(d) for d in (2, 3, 5) if x % d == 0) or "ninguno") for x in xs), "M", "Representar", "representacion")


def e3_suma_cifras(r):
    a = r.randint(1000, 9999)
    sc = sum(map(int, str(a)))
    return E("Usa la suma de las cifras para decidir si el número es divisible por $3$ y por $9$.", f"${num(a)}$",
             f"Suma de cifras ${sc}$: " + ("\\ro{divisible por 3}" if sc % 3 == 0 else "\\ro{no es divisible por 3}") + (" y \\ro{por 9}." if sc % 9 == 0 else " ni por 9." if sc % 3 else ", no por 9."), "M")


# ================================================================== 04 · por 4, 6 y 8
def e4_cifras4(r):
    a = r.randint(10, 99)
    return E("Escribe todas las cifras que pueden ir en el recuadro para que el número sea divisible por $4$.", f"${a}\\square$",
             "$\\ro{" + ",\\ ".join(str(d) for d in range(10) if (a * 10 + d) % 4 == 0) + "}$", "M")


def e4_seis(r):
    a = r.randint(100, 999)
    return E("Decide si el número es divisible por $6$ usando los criterios del $2$ y del $3$.", f"${a}$",
             f"{'Es par' if a % 2 == 0 else 'No es par'} y la suma de sus cifras es ${sum(map(int, str(a)))}$: \\ro{{{'sí' if a % 6 == 0 else 'no'}}}.", "B", "Argumentar")


def e4_ocho_tres(r):
    a = r.randint(1000, 9999)
    t = a % 1000
    return E("Usa las tres últimas cifras para decidir si el número es divisible por $8$.", f"${num(a)}$",
             f"${t}:8$ da resto ${t % 8}$: \\ro{{{'sí' if t % 8 == 0 else 'no'}}} es divisible por $8$.", "M")


def e4_por_que(r):
    return E("Explica por qué un número divisible por $8$ siempre es divisible por $4$.", "$8=2\\cdot4$",
             "Si $n=8k$, entonces $n=4\\cdot(2k)$: \\ro{también es múltiplo de $4$}.", "A", "Argumentar") if r.random() < 2 else None


def e4_contra(r):
    return E("Muestra con un ejemplo que un número divisible por $4$ no siempre es divisible por $8$.", "Divisibilidad por $4$ y por $8$",
             "Por ejemplo $\\ro{12}$: $12:4=3$, pero $12:8$ no es exacta.", "A", "Argumentar") if r.random() < 2 else None


def e4_menor6(r):
    a = r.randint(100, 500)
    m = a + (-a) % 6
    return E("Encuentra el menor número mayor o igual que el dado que sea divisible por $6$.", f"${a}$", f"$\\ro{{{m}}}$", "B")


def e4_cifra6(r):
    a = r.randint(10, 99)
    ops = [d for d in range(10) if (a * 10 + d) % 6 == 0]
    return E("Escribe todas las cifras que pueden ir en el recuadro para que el número sea divisible por $6$.", f"${a}\\square$",
             "$\\ro{" + ",\\ ".join(map(str, ops)) + "}$" if ops else "\\ro{Ninguna}.", "M")


def e4_clasifica(r):
    xs = r.sample(range(100, 999), 3)
    return E("Indica cuáles de los números son divisibles por $4$, cuáles por $6$ y cuáles por $8$.", ",\\ ".join(f"${x}$" for x in xs),
             "; ".join(f"${x}$: " + (", ".join(str(d) for d in (4, 6, 8) if x % d == 0) or "ninguno") for x in xs), "M", "Representar", "representacion")


def s4_seis(r):
    xs = [r.randint(100, 999) for _ in range(4)]
    seis = [x for x in xs if x % 6 == 0]
    if len(seis) != 1:
        return None
    otros = [x for x in xs if x not in seis]
    return S("¿Cuál de los siguientes números es divisible por $6$?", f"${seis[0]}$", [(f"${x}$", e) for x, e in zip(otros, ["solo revisa que sea par", "solo revisa la suma de cifras", "no aplica ningún criterio"])],
             "Divisible por $6$: par y con suma de cifras múltiplo de $3$.", "M")


def s4_cifra4(r):
    a = r.randint(10, 99)
    ops = [d for d in range(10) if (a * 10 + d) % 4 == 0]
    no = [d for d in range(10) if d not in ops]
    if not ops or len(no) < 3:
        return None
    return S(f"¿Qué cifra puede ir en el recuadro para que ${a}\\square$ sea divisible por $4$?", f"${ops[0]}$",
             [(f"${no[0]}$", "revisa solo la última cifra"), (f"${no[1]}$", "aplica el criterio del $2$"), (f"${no[2]}$", "aplica el criterio del $3$")],
             f"Las dos últimas cifras deben formar un múltiplo de $4$: ${(a % 10) * 10 + ops[0]}$.", "M")


def s4_ocho(r):
    t = r.randint(100, 999)
    a = r.randint(1, 9) * 1000 + t
    return S(f"¿Es ${num(a)}$ divisible por $8$?", "Sí" if t % 8 == 0 else "No",
             [("No" if t % 8 == 0 else "Sí", "revisa mal las tres últimas cifras"), ("Solo si es divisible por $10$", "confunde los criterios"), ("No se puede saber sin dividir todo el número", "no conoce el criterio")],
             f"Se revisan las tres últimas cifras: ${t}:8$ da resto ${t % 8}$.", "M")


def s4_relacion(r):
    return S("¿Cuál afirmación es correcta?", "Todo múltiplo de $8$ es múltiplo de $4$", [("Todo múltiplo de $4$ es múltiplo de $8$", "invierte la relación"),
                                                                                         ("Todo múltiplo de $6$ es múltiplo de $4$", "generaliza a partir de un ejemplo"), ("Ningún múltiplo de $6$ es par", "olvida que $6$ es par")],
             "$8=2\\cdot4$.", "A", "Argumentar") if r.random() < 2 else None


def s4_menor6(r):
    a = r.randint(100, 500)
    m = a + (-a) % 6
    return S(f"¿Cuál es el menor número mayor o igual que ${a}$ que es divisible por $6$?", f"${m}$",
             [(f"${m + 6}$", "salta un múltiplo"), (f"${a + (-a) % 2 if (a + (-a) % 2) != m else m + 2}$", "solo exige que sea par"), (f"${a + (-a) % 3 if (a + (-a) % 3) != m else m + 3}$", "solo exige múltiplo de 3")],
             "Debe ser par y múltiplo de $3$.", "M")


def s4_cuatro(r):
    xs = [r.randint(100, 999) for _ in range(4)]
    c = [x for x in xs if x % 4 == 0]
    if len(c) != 1:
        return None
    otros = [x for x in xs if x not in c]
    return S("¿Cuál de los siguientes números es divisible por $4$?", f"${c[0]}$", [(f"${x}$", e) for x, e in zip(otros, ["solo revisa que sea par", "mira solo la última cifra", "suma las cifras"])],
             "Se revisan las dos últimas cifras.", "B")


# ================================================================== 05 · primos y descomposición
def e5_arbol(r):
    n = r.choice([72, 84, 90, 96, 120, 126, 150, 180])
    return E("Descompón el número en factores primos con un árbol o una tabla y escríbelo con potencias.", f"${n}$", f"${n}=\\ro{{{tex_fact(n)}}}$", "B")


def e5_desde(r):
    f = r.choice([(2, 3, 5), (2, 2, 3, 7), (3, 3, 5), (2, 5, 7), (2, 2, 2, 3)])
    n = 1
    for x in f:
        n *= x
    return E("Calcula el número que tiene la descomposición dada.", "$" + "\\cdot ".join(map(str, f)) + "$", f"$\\ro{{{n}}}$", "B")


def e5_primo_siguiente(r):
    a = r.randint(20, 90)
    p = next(x for x in range(a + 1, 200) if primo(x))
    return E("Encuentra el menor número primo mayor que el dado y justifica que es primo.", f"${a}$", f"$\\ro{{{p}}}$: no es divisible por ningún primo menor o igual que su raíz.", "M", "Argumentar")


def e5_descompone_grande(r):
    n = r.choice([210, 252, 360, 420, 500, 660])
    return E("Descompón el número en factores primos.", f"${n}$", f"$\\ro{{{tex_fact(n)}}}$", "M")


# ================================================================== 06 · criba
def e6_contar(r):
    a = r.choice([1, 11, 21, 31, 41, 51])
    ps = [x for x in range(a, a + 10) if primo(x)]
    return E("Usa la criba o los criterios de divisibilidad para contar los primos de la decena indicada.", f"Del ${a}$ al ${a + 9}$",
             f"$\\ro{{{lista(ps)}}}$: son ${len(ps)}$.", "B")


def e6_tachar(r):
    p = r.choice([2, 3, 5, 7])
    return E("Escribe los primeros números que se tachan con el primo indicado en la criba de Eratóstenes (hasta $50$).", f"Primo ${p}$",
             f"Se tachan sus múltiplos desde ${p * p}$: $\\ro{{{lista([m for m in range(p * p, 51, p)][:6])},\\dots}}$", "M")


def e6_porque7(r):
    return E("Explica por qué en la criba hasta $100$ basta tachar los múltiplos de $2$, $3$, $5$ y $7$.", "Criba hasta $100$",
             "Todo compuesto menor o igual que $100$ tiene un factor primo menor o igual que $10$: \\ro{basta con $2,3,5,7$}.", "A", "Argumentar") if r.random() < 2 else None


def e6_gemelos(r):
    a = r.choice([1, 21, 41, 61])
    pares = [(x, x + 2) for x in range(a, a + 38) if primo(x) and primo(x + 2)]
    return E("Escribe los pares de primos gemelos (primos que se diferencian en $2$) del intervalo.", f"Entre ${a}$ y ${a + 39}$",
             "$\\ro{" + ";\\ ".join(f"({x};\\,{y})" for x, y in pares) + "}$" if pares else "\\ro{No hay}.", "M")


def e6_compuesto(r):
    n = r.choice([49, 77, 91, 119, 121, 143])
    d = next(x for x in range(2, n) if n % x == 0)
    return E("Demuestra que el número es compuesto encontrando un divisor distinto de $1$ y de él mismo.", f"${n}$", f"${n}={d}\\cdot{n // d}$: \\ro{{compuesto}}.", "M", "Argumentar")


def e6_quedan(r):
    p = r.choice([2, 3])
    return E("Indica qué número queda sin tachar inmediatamente después del primo indicado en la criba, y por qué es primo.", f"Después de tachar los múltiplos de ${p}$",
             f"El siguiente no tachado es $\\ro{{{3 if p == 2 else 5}}}$: no es múltiplo de ningún primo menor.", "B", "Argumentar")


def e6_suma(r):
    a = r.choice([10, 20, 30, 40])
    ps = [x for x in range(a, a + 10) if primo(x)]
    return E("Calcula la suma de los números primos de la decena indicada.", f"Del ${a}$ al ${a + 9}$", f"${'+'.join(map(str, ps))}=\\ro{{{sum(ps)}}}$", "M")


def s6_cuantos(r):
    a = r.choice([1, 11, 31, 41, 51, 61, 71])
    ps = [x for x in range(a, a + 10) if primo(x)]
    return S(f"¿Cuántos números primos hay entre ${a}$ y ${a + 9}$?", f"${len(ps)}$",
             [(f"${len(ps) + 1}$", "cuenta un impar compuesto como primo"), (f"${max(len(ps) - 1, 0)}$" if len(ps) > 1 else "$5$", "olvida un primo"), ("$5$" if len(ps) != 5 else "$6$", "cuenta todos los impares")],
             f"Primos: ${lista(ps)}$.", "M")


def s6_primer(r):
    p = r.choice([3, 5, 7])
    return S(f"En la criba de Eratóstenes, ¿desde qué número se empiezan a tachar los múltiplos de ${p}$?", f"${p * p}$",
             [(f"${p}$", "tacha el primo mismo"), (f"${2 * p}$", "no ve que ya está tachado"), (f"${p + 1}$", "tacha el siguiente número")],
             f"Los múltiplos menores que ${p * p}$ ya se tacharon con primos menores.", "A", "Argumentar")


def s6_gemelos(r):
    return S("¿Cuál de los siguientes pares es de primos gemelos?", "$41$ y $43$", [("$49$ y $51$", "no revisa si son primos"), ("$23$ y $29$", "no se diferencian en $2$"), ("$2$ y $4$", "incluye un número compuesto")],
             "Ambos son primos y se diferencian en $2$.", "M") if r.random() < 2 else None


def s6_compuesto(r):
    n = r.choice([51, 57, 87, 91, 111])
    d = next(x for x in range(2, n) if n % x == 0)
    return S(f"¿Por qué ${n}$ no es primo?", f"Porque ${n}={d}\\cdot{n // d}$", [("Porque es impar", "cree que los impares son compuestos"), ("Porque termina en " + str(n % 10), "mira solo la última cifra"),
                                                                                ("Sí es primo", "no busca divisores")], f"Tiene el divisor ${d}$.", "M", "Argumentar")


def s6_unico(r):
    return S("¿Cuál es el único número primo par?", "$2$", [("$4$", "confunde par con primo"), ("$0$", "cree que el cero es primo"), ("No hay primos pares", "olvida el $2$")],
             "El $2$ solo tiene como divisores a $1$ y a sí mismo.", "B") if r.random() < 2 else None


def s6_suma(r):
    a = r.choice([10, 20, 30])
    ps = [x for x in range(a, a + 10) if primo(x)]
    return S(f"¿Cuál es la suma de los números primos entre ${a}$ y ${a + 9}$?", f"${sum(ps)}$",
             [(f"${sum(ps) + a + 1 if not primo(a + 1) else sum(ps) + 1}$", "suma un impar compuesto"), (f"${sum(ps[:-1])}$" if len(ps) > 1 else "$0$", "olvida el último primo"), (f"${sum(range(a + 1, a + 10, 2))}$", "suma todos los impares")],
             f"${'+'.join(map(str, ps))}$.", "A")


def s6_siguiente(r):
    p = r.choice([2, 3])
    return S(f"En la criba, después de tachar los múltiplos de ${p}$, ¿cuál es el siguiente número que queda sin tachar?", f"${3 if p == 2 else 5}$",
             [("$4$", "no ve que ya está tachado"), ("$9$", "toma un múltiplo de 3"), (f"${5 if p == 2 else 7}$", "salta un primo")],
             "El siguiente no tachado es primo.", "B")


# ================================================================== 07 · divisores y múltiplos comunes
def e7_multiplos(r):
    a, b = r.sample([4, 6, 8, 9, 10, 12, 15], 2)
    c = [m for m in range(1, 121) if m % a == 0 and m % b == 0][:3]
    return E("Escribe los tres primeros múltiplos comunes de los números.", f"${a}$ y ${b}$", f"$\\ro{{{lista(c)}}}$", "B")


def e7_cuantos(r):
    a, b = r.sample([12, 18, 24, 30, 36, 48], 2)
    c = [d for d in divisores(a) if b % d == 0]
    return E("Cuenta los divisores comunes de los números.", f"${a}$ y ${b}$", f"${lista(c)}$: \\ro{{{len(c)}}} divisores comunes.", "M")


def e7_tres(r):
    a, b, c = r.choice([(12, 18, 30), (8, 12, 20), (16, 24, 40), (18, 27, 45)])
    d = [x for x in divisores(a) if b % x == 0 and c % x == 0]
    return E("Escribe los divisores comunes de los tres números.", f"${a}$, ${b}$ y ${c}$", f"$\\ro{{{lista(d)}}}$", "M")


def e7_diagrama(r):
    a, b = r.choice([(12, 18), (20, 30), (16, 24)])
    da, db = set(divisores(a)), set(divisores(b))
    return E("Organiza los divisores de los dos números en un diagrama de Venn: solo del primero, comunes y solo del segundo.", f"${a}$ y ${b}$",
             f"Solo ${a}$: ${lista(sorted(da - db))}$; comunes: $\\ro{{{lista(sorted(da & db))}}}$; solo ${b}$: ${lista(sorted(db - da))}$.", "M", "Representar", "representacion")


def e7_menor_comun(r):
    a, b = r.sample([3, 4, 5, 6, 8, 10], 2)
    lim = r.randint(50, 100)
    m = [x for x in range(lim, lim + 200) if x % a == 0 and x % b == 0][0]
    return E("Encuentra el menor múltiplo común de los números que sea mayor o igual que el límite.", f"${a}$ y ${b}$; mayor o igual que ${lim}$", f"$\\ro{{{m}}}$", "A")


def e7_es(r):
    a, b = r.sample([4, 6, 8, 9, 12], 2)
    m = r.choice([24, 36, 48, 72, 60])
    ok = m % a == 0 and m % b == 0
    return E("Decide si el número es múltiplo común de los dos y justifica.", f"¿Es ${m}$ múltiplo común de ${a}$ y ${b}$?",
             f"${m}:{a}$ {'exacta' if m % a == 0 else 'no exacta'} y ${m}:{b}$ {'exacta' if m % b == 0 else 'no exacta'}: \\ro{{{'sí' if ok else 'no'}}}.", "B", "Argumentar")


def e7_infinito(r):
    return E("Explica por qué dos números tienen infinitos múltiplos comunes pero solo una cantidad finita de divisores comunes.", "$6$ y $8$",
             "Los múltiplos comunes son $24,48,72,\\dots$ (sigue sin fin); los divisores comunes no superan al menor número: \\ro{$1$ y $2$}.", "A", "Argumentar") if r.random() < 2 else None


def s7_cuantos(r):
    a, b = r.sample([12, 18, 24, 30, 36], 2)
    c = [d for d in divisores(a) if b % d == 0]
    return S(f"¿Cuántos divisores comunes tienen ${a}$ y ${b}$?", f"${len(c)}$",
             [(f"${len(c) - 1}$", "no cuenta el $1$"), (f"${max(c)}$" if max(c) != len(c) else f"${len(c) + 2}$", "da el mayor divisor común"), (f"${len(c) + 1}$", "cuenta un divisor de uno solo")],
             f"Comunes: ${lista(c)}$.", "M")


def s7_multiplo(r):
    a, b = r.sample([4, 6, 8, 9, 10], 2)
    c = [m for m in range(1, 200) if m % a == 0 and m % b == 0][:2]
    return S(f"¿Cuál de los siguientes números es múltiplo común de ${a}$ y ${b}$?", f"${c[1]}$",
             [(f"${a * 5 if (a * 5) % b else a * 5 + a}$", f"es múltiplo solo de ${a}$"), (f"${b * 7 if (b * 7) % a else b * 7 + b}$", f"es múltiplo solo de ${b}$"), (f"${a + b}$", "suma los números")],
             "Debe dividirse exactamente por ambos.", "M")


def s7_tres(r):
    a, b, c = r.choice([(12, 18, 30), (8, 12, 20), (16, 24, 40)])
    d = [x for x in divisores(a) if b % x == 0 and c % x == 0]
    return S(f"¿Cuál es el conjunto de divisores comunes de ${a}$, ${b}$ y ${c}$?", f"$\\{{{lista(d)}\\}}$",
             [(f"$\\{{{lista(divisores(a))}\\}}$", f"da solo los divisores de ${a}$"), (f"$\\{{{lista(d[1:])}\\}}$", "olvida el $1$"), (f"$\\{{{lista(d + [max(d) * 2])}\\}}$", "incluye un número que no divide a todos")],
             "Se revisan los tres números.", "A")


def s7_venn(r):
    a, b = r.choice([(12, 18), (20, 30), (16, 24)])
    da, db = set(divisores(a)), set(divisores(b))
    return S(f"En un diagrama de Venn con los divisores de ${a}$ y de ${b}$, ¿qué números van en la intersección?", f"${lista(sorted(da & db))}$",
             [(f"${lista(sorted(da - db))}$", f"pone los divisores solo de ${a}$"), (f"${lista(sorted(db - da))}$", f"pone los divisores solo de ${b}$"), (f"${lista(sorted(da | db))[:40]}$", "pone todos los divisores")],
             "La intersección son los divisores comunes.", "M", "Representar")


def s7_menor(r):
    a, b = r.sample([3, 4, 5, 6, 8], 2)
    lim = r.randint(50, 100)
    m = [x for x in range(lim, lim + 200) if x % a == 0 and x % b == 0][0]
    return S(f"¿Cuál es el menor múltiplo común de ${a}$ y ${b}$ que es mayor que ${lim - 1}$?", f"${m}$",
             [(f"${m + lcm(a, b)}$", "salta un múltiplo común"), (f"${lim + (-lim) % a if (lim + (-lim) % a) != m else m + a}$", f"solo revisa el ${a}$"), (f"${a * b}$" if a * b != m else f"${m - lcm(a, b)}$", "multiplica los números")],
             f"Los múltiplos comunes son múltiplos de ${lcm(a, b)}$.", "A")


def s7_es(r):
    m = r.choice([24, 36, 48])
    return S(f"¿De qué par de números es ${m}$ un múltiplo común?", "$6$ y $8$" if m in (24, 48) else "$4$ y $9$",
             [("$5$ y $6$", "no revisa el $5$"), ("$7$ y $3$", "no revisa el $7$"), ("$10$ y $4$", "no revisa el $10$")], "Debe dividirse exactamente por ambos.", "M")


def s7_infinitos(r):
    return S("¿Cuántos múltiplos comunes tienen $4$ y $6$?", "Infinitos", [("$12$", "da el menor múltiplo común"), ("$2$", "da el mayor divisor común"), ("Ninguno", "cree que no comparten múltiplos")],
             "Todos los múltiplos de $12$ son múltiplos comunes.", "B", "Argumentar") if r.random() < 2 else None


# ================================================================== 08 y 09 · MCD y m.c.m.
def e8_tres(r):
    a, b, c = r.choice([(6, 8, 12), (10, 15, 20), (4, 6, 9), (12, 16, 24)])
    return E("Calcula el MCD y el m.c.m. de los tres números usando una tabla de divisiones sucesivas.", f"${a}$, ${b}$ y ${c}$",
             f"MCD $\\ro{{{gcd(gcd(a, b), c)}}}$; m.c.m. $\\ro{{{lcm(lcm(a, b), c)}}}$", "M")


def e8_producto(r):
    a, b = r.sample([4, 6, 8, 9, 10, 12, 15, 18], 2)
    return E("Calcula el MCD y el m.c.m. y comprueba que su producto es igual al producto de los números.", f"${a}$ y ${b}$",
             f"MCD ${gcd(a, b)}$, m.c.m. ${lcm(a, b)}$: ${gcd(a, b)}\\cdot{lcm(a, b)}={a * b}=\\ro{{{a}\\cdot{b}}}$.", "A", "Argumentar")


def e8_primos(r):
    a, b = r.choice([(4, 9), (8, 15), (7, 12), (5, 6)])
    return E("Calcula el MCD y el m.c.m. de los números primos entre sí y explica el resultado.", f"${a}$ y ${b}$",
             f"MCD $\\ro{{1}}$; m.c.m. $\\ro{{{a * b}}}$ (el producto, porque no tienen factores comunes).", "M", "Argumentar")


def e8_multiplo(r):
    a = r.randint(3, 9)
    b = a * r.randint(2, 5)
    return E("Calcula el MCD y el m.c.m. cuando uno de los números es múltiplo del otro.", f"${a}$ y ${b}$", f"MCD $\\ro{{{a}}}$; m.c.m. $\\ro{{{b}}}$", "B")


def e8_falta(r):
    a, b = r.choice([(6, 8), (9, 12), (10, 15), (12, 18)])
    return E("Encuentra el m.c.m. sabiendo el MCD y el producto de los números.", f"MCD$({a},{b})={gcd(a, b)}$ y ${a}\\cdot{b}={a * b}$",
             f"m.c.m.$={a * b}:{gcd(a, b)}=\\ro{{{lcm(a, b)}}}$", "A", "Argumentar")


def e9_potencias(r):
    a, b = r.choice([(2 ** 3 * 3, 2 * 3 ** 2), (2 ** 2 * 5, 2 * 5 ** 2), (2 ** 4 * 3, 2 ** 2 * 3 ** 2), (3 ** 2 * 5, 3 * 5 * 7)])
    return E("Calcula el MCD y el m.c.m. a partir de las descomposiciones (menor exponente para el MCD, mayor para el m.c.m.).",
             f"${a}={tex_fact(a)}$ y ${b}={tex_fact(b)}$", f"MCD $\\ro{{{gcd(a, b)}}}$; m.c.m. $\\ro{{{lcm(a, b)}}}$", "M")


def e9_grande(r):
    a, b = r.choice([(84, 126), (90, 150), (120, 180), (72, 108), (60, 210)])
    return E("Descompón ambos números en factores primos y calcula su MCD.", f"${a}$ y ${b}$", f"${a}={tex_fact(a)}$, ${b}={tex_fact(b)}$: MCD $\\ro{{{gcd(a, b)}}}$", "M")


def e9_mcm_grande(r):
    a, b = r.choice([(28, 42), (36, 60), (45, 75), (24, 90)])
    return E("Descompón ambos números en factores primos y calcula su m.c.m.", f"${a}$ y ${b}$", f"m.c.m. $\\ro{{{lcm(a, b)}}}$", "M")


def e9_error(r):
    a, b = r.choice([(12, 18), (20, 30), (24, 36)])
    return E("Revisa el procedimiento y corrígelo.", f"Para el MCD de ${a}$ y ${b}$, Lucas tomó los factores con el mayor exponente.",
             f"Eso da el m.c.m. (${lcm(a, b)}$). Para el MCD se toman los factores comunes con el menor exponente: $\\ro{{{gcd(a, b)}}}$.", "A", "Argumentar", "detecta_el_error")


def e9_tres(r):
    a, b, c = r.choice([(12, 18, 30), (20, 30, 50), (24, 36, 60)])
    return E("Descompón los tres números y calcula su MCD y su m.c.m.", f"${a}$, ${b}$ y ${c}$",
             f"MCD $\\ro{{{gcd(gcd(a, b), c)}}}$; m.c.m. $\\ro{{{lcm(lcm(a, b), c)}}}$", "A")


def e9_desde(r):
    a, b = r.choice([(2 ** 2 * 3 * 5, 2 * 3 ** 2 * 7), (2 ** 3 * 5, 2 ** 2 * 5 * 3)])
    return E("Escribe el MCD y el m.c.m. como producto de potencias de primos, sin calcular los números.", f"$A={tex_fact(a)}$ y $B={tex_fact(b)}$",
             f"MCD $=\\ro{{{tex_fact(gcd(a, b))}}}$; m.c.m. $=\\ro{{{tex_fact(lcm(a, b))}}}$", "M", "Representar")


def s8_tres(r):
    a, b, c = r.choice([(6, 8, 12), (10, 15, 20), (4, 6, 9)])
    m = lcm(lcm(a, b), c)
    return S(f"¿Cuál es el m.c.m. de ${a}$, ${b}$ y ${c}$?", f"${m}$",
             [(f"${a * b * c}$", "multiplica los tres números"), (f"${gcd(gcd(a, b), c)}$", "calcula el MCD"), (f"${lcm(a, b)}$" if lcm(a, b) != m else f"${m * 2}$", f"no considera el ${c}$")],
             "Se buscan los factores con su mayor exponente.", "M")


def s8_multiplo(r):
    a = r.randint(3, 9)
    b = a * r.randint(2, 5)
    return S(f"¿Cuál es el m.c.m. de ${a}$ y ${b}$?", f"${b}$", [(f"${a * b}$", "multiplica los números"), (f"${a}$", "da el MCD"), (f"${a + b}$", "suma los números")],
             f"${b}$ es múltiplo de ${a}$.", "B")


def s8_producto(r):
    a, b = r.choice([(6, 8), (9, 12), (10, 15)])
    return S(f"El MCD de ${a}$ y ${b}$ es ${gcd(a, b)}$. ¿Cuál es su m.c.m.?", f"${lcm(a, b)}$",
             [(f"${a * b}$", "no divide por el MCD"), (f"${a * b * gcd(a, b)}$", "multiplica por el MCD"), (f"${a + b}$", "suma los números")],
             "MCD por m.c.m. es igual al producto.", "A", "Argumentar")


def s9_potencias(r):
    a, b = r.choice([(2 ** 3 * 3, 2 * 3 ** 2), (2 ** 2 * 5, 2 * 5 ** 2), (2 ** 4 * 3, 2 ** 2 * 3 ** 2)])
    return S(f"Si ${a}={tex_fact(a)}$ y ${b}={tex_fact(b)}$, ¿cuál es su m.c.m.?", f"${lcm(a, b)}$",
             [(f"${gcd(a, b)}$", "toma los menores exponentes"), (f"${a * b}$", "multiplica los números"), (f"${lcm(a, b) // 2}$", "olvida un factor")],
             "Factores comunes y no comunes con su mayor exponente.", "M")


def s9_grande(r):
    a, b = r.choice([(84, 126), (90, 150), (120, 180), (72, 108)])
    g = gcd(a, b)
    return S(f"¿Cuál es el MCD de ${a}$ y ${b}$?", f"${g}$", [(f"${lcm(a, b)}$", "calcula el m.c.m."), (f"${g // 2}$", "olvida un factor"), (f"${g * 2}$", "toma un exponente mayor")],
             f"${a}={tex_fact(a)}$, ${b}={tex_fact(b)}$.", "M")


def s9_error(r):
    return S("Para calcular el MCD con la descomposición en factores primos, se toman:", "Los factores comunes con el menor exponente",
             [("Los factores comunes con el mayor exponente", "confunde con el m.c.m."), ("Todos los factores con el mayor exponente", "da el m.c.m."), ("Solo el factor primo más grande", "no considera los demás")],
             "Así se obtiene el mayor número que divide a ambos.", "B", "Argumentar") if r.random() < 2 else None


def s9_tres(r):
    a, b, c = r.choice([(12, 18, 30), (20, 30, 50), (24, 36, 60)])
    g = gcd(gcd(a, b), c)
    return S(f"¿Cuál es el MCD de ${a}$, ${b}$ y ${c}$?", f"${g}$", [(f"${gcd(a, b)}$" if gcd(a, b) != g else f"${g * 2}$", f"no considera el ${c}$"), (f"${lcm(lcm(a, b), c)}$", "calcula el m.c.m."), ("$1$", "cree que no tienen divisores comunes")],
             "Factores comunes a los tres con su menor exponente.", "A")


# ================================================================== 10 · primos entre sí
def e10_par(r):
    a, b = r.randint(10, 40), r.randint(10, 40)
    return E("Calcula el MCD y decide si los números son primos entre sí.", f"${a}$ y ${b}$",
             f"MCD $={gcd(a, b)}$: \\ro{{{'sí' if gcd(a, b) == 1 else 'no'}}} son primos entre sí.", "B", "Argumentar")


def e10_consec(r):
    n = r.randint(10, 90)
    return E("Explica por qué dos números consecutivos siempre son primos entre sí; verifícalo con el ejemplo.", f"${n}$ y ${n + 1}$",
             f"Un divisor común dividiría a su diferencia, que es $1$: MCD$=\\ro{{1}}$.", "A", "Argumentar")


def e10_buscar(r):
    n = r.choice([12, 15, 18, 20, 21])
    ps = [x for x in range(2, 16) if gcd(x, n) == 1]
    return E("Escribe todos los números del $2$ al $15$ que son primos entre sí con el número dado.", f"${n}$", f"$\\ro{{{lista(ps)}}}$", "M")


def e10_compuestos(r):
    a, b = r.choice([(8, 9), (15, 16), (14, 25), (21, 22), (9, 28)])
    return E("Muestra que los dos números son compuestos pero primos entre sí.", f"${a}$ y ${b}$",
             f"${a}={tex_fact(a)}$ y ${b}={tex_fact(b)}$ no tienen factores comunes: MCD$=\\ro{{1}}$.", "M", "Argumentar")


def e10_fraccion(r):
    a, b = r.choice([(7, 12), (9, 20), (8, 15), (11, 18)])
    return E("Explica por qué la fracción ya es irreductible.", f"$\\dfrac{{{a}}}{{{b}}}$", f"MCD$({a},{b})=1$: \\ro{{no se puede simplificar}}.", "M", "Argumentar")


def e10_dos_pares(r):
    a, b = 2 * r.randint(3, 20), 2 * r.randint(3, 20)
    return E("Explica por qué dos números pares nunca son primos entre sí.", f"${a}$ y ${b}$", "Ambos son divisibles por $2$: \\ro{MCD$\\geq2$}.", "A", "Argumentar")


def e10_mcm(r):
    a, b = r.choice([(4, 9), (5, 8), (7, 10), (9, 11)])
    return E("Calcula el m.c.m. de los números primos entre sí.", f"${a}$ y ${b}$", f"$\\ro{{{a * b}}}$ (su producto).", "B")


def s10_par(r):
    pares = [(r.randint(10, 40), r.randint(10, 40)) for _ in range(12)]
    si = [p for p in pares if gcd(*p) == 1]
    no = [p for p in pares if gcd(*p) > 1]
    if not si or len(no) < 3:
        return None
    return S("¿Cuál de los siguientes pares está formado por números primos entre sí?", f"${si[0][0]}$ y ${si[0][1]}$",
             [(f"${a}$ y ${b}$", f"no ve el divisor común ${gcd(a, b)}$") for a, b in no[:3]] if len({gcd(a, b) for a, b in no[:3]}) == 3 else
             [(f"${no[0][0]}$ y ${no[0][1]}$", "no busca divisores comunes"), (f"${no[1][0]}$ y ${no[1][1]}$", "cree que basta con que uno sea primo"), (f"${no[2][0]}$ y ${no[2][1]}$", "confunde con números consecutivos")],
             "Su único divisor común es $1$.", "M")


def s10_consec(r):
    n = r.randint(10, 90)
    return S(f"¿Cuál es el MCD de ${n}$ y ${n + 1}$?", "$1$", [(f"${n}$", "da el menor"), ("$2$", "cree que siempre comparten el $2$"), (f"${n * (n + 1)}$", "da el m.c.m.")],
             "Dos consecutivos son primos entre sí.", "M", "Argumentar")


def s10_mcm(r):
    a, b = r.choice([(4, 9), (5, 8), (7, 10), (9, 11)])
    return S(f"Si ${a}$ y ${b}$ son primos entre sí, ¿cuál es su m.c.m.?", f"${a * b}$", [(f"${a + b}$", "suma"), ("$1$", "da el MCD"), (f"${max(a, b)}$", "da el mayor")],
             "El m.c.m. de primos entre sí es su producto.", "B")


def s10_afirm(r):
    return S("Respecto de los números primos entre sí, ¿qué afirmación es correcta?", "Dos números compuestos pueden ser primos entre sí", [("Dos números primos entre sí deben ser primos", "confunde los conceptos"),
                                                                                                   ("Dos números pares pueden ser primos entre sí", "olvida el divisor $2$"), ("Un número y su doble son primos entre sí", "olvida que el número es divisor común")],
             "Por ejemplo $8$ y $9$.", "A", "Argumentar") if r.random() < 2 else None


def s10_fraccion(r):
    return S("¿Cuál de las fracciones es irreductible?", "$\\dfrac{9}{20}$", [("$\\dfrac{6}{15}$", "no ve el factor $3$"), ("$\\dfrac{14}{21}$", "no ve el factor $7$"), ("$\\dfrac{10}{25}$", "no ve el factor $5$")],
             "MCD$(9,20)=1$.", "M") if r.random() < 2 else None


def s10_cuantos(r):
    n = r.choice([12, 15, 18, 20])
    k = sum(1 for x in range(1, n + 1) if gcd(x, n) == 1)
    return S(f"¿Cuántos números del $1$ al ${n}$ son primos entre sí con ${n}$?", f"${k}$", [(f"${k + 1}$", "cuenta el propio número"), (f"${k - 1}$", "no cuenta el $1$"), (f"${n // 2}$", "cuenta solo los impares")],
             "Se cuentan los que no comparten factores primos con el número.", "A")


# ================================================================== 12 · problemas
def e12_buses(r):
    a, b = r.sample([10, 12, 15, 18, 20], 2)
    return E("Resuelve el problema usando el m.c.m. y responde con una oración.", f"Un bus pasa cada ${a}$ minutos y otro cada ${b}$. Si salen juntos a las 8:00, ¿cuándo vuelven a coincidir?",
             f"m.c.m.$({a},{b})={lcm(a, b)}$ minutos: a las \\ro{{{8 + lcm(a, b) // 60}:{lcm(a, b) % 60:02d}}}.", "M", "Modelar", "problema_rutinario")


def e12_baldosas(r):
    a, b = r.choice([(120, 180), (240, 360), (150, 210)])
    g = gcd(a, b)
    return E("Resuelve el problema usando el MCD y responde con una oración.", f"Un piso de ${a}$ cm por ${b}$ cm se cubre con baldosas cuadradas lo más grandes posible, sin cortar. ¿Cuánto mide el lado de cada baldosa y cuántas se usan?",
             f"MCD$={g}$ cm; se usan $\\ro{{{(a // g) * (b // g)}}}$ baldosas.", "A", "Modelar", "problema_no_rutinario")


def e12_ramos(r):
    a, b = r.choice([(24, 36), (30, 45), (28, 42)])
    g = gcd(a, b)
    return E("Resuelve el problema usando el MCD.", f"Con ${a}$ rosas y ${b}$ claveles se arman ramos iguales, lo más numerosos posible, sin que sobre ninguna flor. ¿Cuántos ramos se arman?",
             f"MCD$={g}$: \\ro{{{g}}} ramos de ${a // g}$ rosas y ${b // g}$ claveles.", "M", "Modelar", "problema_rutinario")


def e12_faros(r):
    a, b, c = r.choice([(6, 8, 12), (4, 6, 10), (8, 10, 12)])
    return E("Resuelve el problema usando el m.c.m.", f"Tres faros se encienden cada ${a}$, ${b}$ y ${c}$ segundos. Si se encienden juntos, ¿cada cuántos segundos vuelven a coincidir?",
             f"m.c.m.$=\\ro{{{lcm(lcm(a, b), c)}}}$ segundos.", "M", "Modelar", "problema_rutinario")


def e12_decide(r):
    return E("Decide si el problema se resuelve con el MCD o con el m.c.m. y justifica, sin resolverlo.",
             "Ana visita a su abuela cada $6$ días y su hermano cada $8$. ¿Cuándo coinciden de nuevo?",
             "Se busca un múltiplo común (un momento futuro): \\ro{m.c.m.}", "B", "Argumentar") if r.random() < 2 else None


def e9_divide(r):
    a = r.choice([2 ** 2 * 3 * 5, 2 * 3 ** 2 * 5, 2 ** 3 * 3 * 7])
    d = r.choice([6, 10, 12, 15, 9, 14, 21, 8])
    return E("Usa la descomposición en factores primos para decidir si el segundo número divide al primero.", f"${a}={tex_fact(a)}$; ¿lo divide ${d}={tex_fact(d)}$?",
             f"\\ro{{{'Sí' if a % d == 0 else 'No'}}}: " + ("todos los factores de " if a % d == 0 else "no todos los factores de ") + f"${d}$ están en ${a}$.", "M", "Argumentar")


PLANTILLAS = {
    1: {"ej": [e1_es, e1_entre, e1_cuantos, e1_menor_mayor, e1_par_divisor, e1_verdadero], "sm": [s1_ndiv, s1_mayor, s1_rango]},
    2: {"ej": [e2_completa, e2_producto, e2_diferencia, e2_suma_tres, e2_expresion, e2_potencia, e2_consec], "sm": [s2_producto, s2_potencia, s2_expr, s2_tres, s2_resta, s2_consec, s2_cuantos]},
    3: {"ej": [e3_menor, e3_cifra, e3_nueve, e3_suma_cifras, e3_tabla, e3_cinco_diez]},
    4: {"ej": [e4_seis, e4_menor6, e4_cifras4, e4_cifra6, e4_ocho_tres, e4_clasifica, e4_por_que, e4_contra], "sm": [s4_cuatro, s4_seis, s4_cifra4, s4_ocho, s4_menor6, s4_relacion]},
    5: {"ej": [e5_desde, e5_arbol, e5_descompone_grande, e5_primo_siguiente]},
    6: {"ej": [e6_contar, e6_quedan, e6_tachar, e6_compuesto, e6_suma, e6_gemelos, e6_porque7], "sm": [s6_unico, s6_siguiente, s6_cuantos, s6_compuesto, s6_gemelos, s6_primer, s6_suma]},
    7: {"ej": [e7_multiplos, e7_es, e7_cuantos, e7_tres, e7_diagrama, e7_menor_comun, e7_infinito], "sm": [s7_infinitos, s7_multiplo, s7_es, s7_cuantos, s7_venn, s7_tres, s7_menor]},
    8: {"ej": [e8_multiplo, e8_tres, e8_primos, e8_producto, e8_falta], "sm": [s8_multiplo, s8_tres, s8_producto]},
    9: {"ej": [e9_potencias, e9_grande, e9_mcm_grande, e9_desde, e9_tres, e9_error, e9_divide], "sm": [s9_error, s9_potencias, s9_grande, s9_tres]},
    10: {"ej": [e10_par, e10_mcm, e10_buscar, e10_compuestos, e10_fraccion, e10_consec, e10_dos_pares], "sm": [s10_mcm, s10_consec, s10_par, s10_fraccion, s10_afirm, s10_cuantos]},
    12: {"ej": [e12_decide, e12_buses, e12_ramos, e12_faros, e12_baldosas]},
}
