"""variedad_8b.py · Plantillas de variedad para 8° básico (ver variedad.py).

Cada plantilla devuelve (dificultad, actividad, habilidad, enunciado, solución, instrucción) con la respuesta
calculada por código. Tipos: «detecta el error» (E), problema en contexto (C) y desafío (D)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n, par
from variedad_7b import C, D, E, RO, fx, mcd, nom

def rq(q):
    """Fracción irreducible con el signo adelante: -\\dfrac{5}{6}."""
    q = F(q)
    return ("-" + fx(-q)) if q < 0 else fx(q)


def sg(k, x="x"):
    """Coeficiente con signo para escribir términos: 3x, -x, +2x…"""
    return {1: x, -1: "-" + x}.get(k, f"{k}{x}")


# ================================================================== 8B-NUM-ENT · multiplicación y división de enteros
def ent01_e(r):
    a, b = -r.randint(2, 9), -r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} calculó $({a})\\cdot({b})={a * b * -1}$.",
             f"Negativo por negativo da positivo: $({a})\\cdot({b})=" + RO(str(a * b)) + "$.")


def ent01_c(r):
    b, k = r.randint(2, 6), r.randint(3, 8)
    return C("B", f"Un buzo desciende ${b}$ m por minuto. Representa con un número entero su posición después de ${k}$ minutos, "
                  f"si partió desde la superficie.",
             f"$({-b})\\cdot{k}=" + RO(str(-b * k)) + f"$ m, es decir, ${b * k}$ m bajo la superficie.")


def ent02_d(r):
    a = r.randint(2, 6)
    return D("A", f"Completa el patrón y explica qué muestra: ${a}\\cdot(-2)=-{2 * a}$, ${a - 1}\\cdot(-2)=-{2 * (a - 1)}$, …, "
                  f"$0\\cdot(-2)=0$, $(-1)\\cdot(-2)=\\ ?$, $(-2)\\cdot(-2)=\\ ?$",
             "Cada vez que el primer factor baja en $1$, el producto sube en $2$: $(-1)\\cdot(-2)=" + RO("2")
             + "$ y $(-2)\\cdot(-2)=" + RO("4") + "$. Así se ve por qué negativo por negativo da positivo.")


def ent03_e(r):
    a = r.randint(5, 40)
    q = nom(r)
    return E("B", f"{q} dice que $0\\cdot(-{a})=-{a}$ «porque se conserva el número negativo».",
             f"Todo número multiplicado por $0$ da $0$: $0\\cdot(-{a})=" + RO("0") + "$.")


def ent04_e(r):
    xs = [-r.randint(1, 5) for _ in range(3)] + [r.randint(2, 5)]
    p = math.prod(xs)
    q = nom(r)
    return E("M", f"{q} dice que $" + "\\cdot".join(par(x) for x in xs) + f"$ es positivo «porque hay más negativos que positivos».",
             f"Se cuenta la cantidad de factores negativos: son $3$ (impar), así que el producto es negativo: " + RO(f"${p}$") + ".")


def ent04_d(r):
    k = r.randint(5, 9)
    return D("M", f"Sin calcular, ¿qué signo tiene $(-1)\\cdot(-2)\\cdot(-3)\\cdots(-{k})$? Justifica.",
             f"Hay ${k}$ factores negativos; como ${k}$ es {'par' if k % 2 == 0 else 'impar'}, el producto es "
             + RO("positivo" if k % 2 == 0 else "negativo") + ".")


def ent05_e(r):
    b = -r.randint(2, 9)
    a = b * r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} dividió ${a}:({b})={-(a // b)}$.",
             f"Signos iguales dan cociente positivo: ${a}:({b})=" + RO(str(a // b)) + "$.")


def ent05_c(r):
    t = -r.randint(2, 6) * 6
    h = 6
    return C("M", f"En ${h}$ horas la temperatura de una cámara de frío bajó ${-t}\\,^\\circ$C a ritmo constante. "
                  f"¿Cuál fue la variación por hora?",
             f"${t}:{h}=" + RO(f"{t // h}\\,^\\circ\\text{{C}}") + "$ por hora.")


def ent06_e(r):
    a, b = -r.randint(2, 9), r.randint(2, 9)
    q = nom(r)
    return E("M", f"Para comprobar ${a * b}:{b}={a}$, {q} multiplicó ${a * b}\\cdot{b}$.",
             f"Se comprueba multiplicando el cociente por el divisor: $({a})\\cdot{b}=" + RO(str(a * b)) + "$.")


def ent07_e(r):
    a, b, c = r.randint(2, 9), -r.randint(2, 9), r.randint(2, 9)
    if b == -c:
        return None
    q = nom(r)
    return E("M", f"{q} aplicó la distributividad así: ${a}\\cdot({b}+{c})={a}\\cdot{par(b)}+{c}={a * b + c}$.",
             f"Se multiplica cada término: ${a}\\cdot{par(b)}+{a}\\cdot{c}=" + RO(str(a * (b + c))) + "$.")


def ent07_d(r):
    k = r.randint(11, 29)
    return D("M", f"Calcula mentalmente $(-25)\\cdot{k}\\cdot4$ eligiendo un buen orden. ¿Qué propiedades usaste?",
             f"Conmutativa y asociativa: $(-25\\cdot4)\\cdot{k}=-100\\cdot{k}=" + RO(n(-100 * k)) + "$.")


def ent08_e(r):
    a = r.choice([6, 8, 10, 12])
    q = nom(r)
    divs = [k for k in range(1, a + 1) if a % k == 0]
    return E("M", f"{q} dice que los divisores de ${a}$ en los enteros son ${', '.join(map(str, divs))}$.",
             "Faltan los negativos: " + RO("$\\pm" + ",\\ \\pm".join(map(str, divs)) + "$") + f" (${2 * len(divs)}$ divisores).")


def ent09_e(r):
    a, b, c = r.randint(2, 9), -r.randint(2, 6), r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} calculó ${a}+({b})\\cdot{c}$ así: $({a + b})\\cdot{c}={(a + b) * c}$.",
             f"Primero la multiplicación: ${a}+({b * c})=" + RO(str(a + b * c)) + "$.")


def ent09_c(r):
    g, p, e = r.randint(5, 12), r.randint(2, 8), r.randint(1, 5)
    return C("M", f"En un torneo se dan $3$ puntos por partido ganado, $-1$ por perdido y $0$ por empate. Un equipo ganó ${g}$, "
                  f"perdió ${p}$ y empató ${e}$. ¿Cuántos puntos tiene?",
             f"${g}\\cdot3+{p}\\cdot(-1)+{e}\\cdot0=" + RO(str(3 * g - p)) + "$ puntos.")


def ent10_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b:
        return None
    q = nom(r)
    return E("M", f"{q} escribió $-({a}-{b})=-{a}-{b}$.",
             f"El signo menos cambia todos los signos del paréntesis: $-{a}+{b}=" + RO(str(-a + b)) + "$.")


def ent11_e(r):
    xs = [r.randint(-8, 8) for _ in range(5)]
    q = nom(r)
    mal = sum(abs(x) for x in xs) / 5
    return E("M", f"Temperaturas de una semana en Puerto Natales: ${', '.join(map(str, xs))}\\,^\\circ$C. {q} sumó los valores sin "
                  f"signo y obtuvo un promedio de ${d(mal, 1)}\\,^\\circ$C.",
             f"Hay que sumar con signo: $\\dfrac{{{sum(xs)}}}{{5}}=" + RO(d(sum(xs) / 5, 1)) + "\\,^\\circ$C.")


def ent12_d(r):
    a, k = r.randint(-5, 5), -r.randint(2, 4)
    xs = [a + k * i for i in range(4)]
    return D("M", f"La secuencia ${', '.join(map(str, xs))},\\dots$ sigue un patrón. ¿Cuál es el término número $20$?",
             f"Baja ${-k}$ cada vez: $t_n={a}+(n-1)\\cdot({k})$; $t_{{20}}=" + RO(str(a + 19 * k)) + "$.")


def ent13_d(r):
    p = r.randint(2, 5)
    return D("A", f"El producto de dos números enteros es ${-p * (p + 1)}$ y su suma es $1$. ¿Cuáles son?",
             f"Como el producto es negativo, tienen signos distintos; probando: " + RO(f"${p + 1}$ y ${-p}$") + ".")


# ================================================================== 8B-NUM-RAC · racionales
def rac01_e(r):
    a, b = r.randint(1, 7), r.randint(2, 9)
    if mcd(a, b) > 1:
        return None
    q = nom(r)
    return E("B", f"{q} dice que $-\\dfrac{{{a}}}{{{b}}}$ y $\\dfrac{{-{a}}}{{-{b}}}$ son iguales.",
             f"$\\dfrac{{-{a}}}{{-{b}}}=\\dfrac{{{a}}}{{{b}}}$ es positivo. Lo igual a $-\\dfrac{{{a}}}{{{b}}}$ es "
             + RO(f"$\\dfrac{{-{a}}}{{{b}}}$ o $\\dfrac{{{a}}}{{-{b}}}$") + ".")


def rac02_e(r):
    a, b = r.choice([(1, 2), (1, 3), (2, 3), (3, 4)])
    c, e = r.choice([(3, 4), (2, 5), (5, 6)])
    if F(a, b) == F(c, e):
        return None
    q = nom(r)
    big = F(a, b) > F(c, e)
    return E("M", f"{q} dice que $-\\dfrac{{{a}}}{{{b}}}" + (">" if big else "<") + f"-\\dfrac{{{c}}}{{{e}}}$ porque $\\dfrac{{{a}}}{{{b}}}"
             + (">" if big else "<") + f"\\dfrac{{{c}}}{{{e}}}$.",
             "Entre negativos, el de mayor valor absoluto es el menor: "
             + RO(f"$-\\dfrac{{{a}}}{{{b}}}" + ("<" if big else ">") + f"-\\dfrac{{{c}}}{{{e}}}$") + ".")


def rac02_c(r):
    t = sorted(r.sample([-25, -18, -12, -7, -3, 4, 9], 4))
    xs = [x / 10 for x in t]
    r.shuffle(xs)
    return C("B", f"Las temperaturas mínimas de cuatro días fueron ${',\\ '.join(d(x, 1) for x in xs)}\\,^\\circ$C. Ordénalas de "
                  f"la más fría a la menos fría.",
             RO("$" + "<".join(d(x / 10, 1) for x in sorted(t)) + "$"))


def rac03_e(r):
    a, b = r.randint(2, 7), r.randint(3, 9)
    if mcd(a, b) > 1:
        return None
    q = nom(r)
    return E("M", f"{q} dice que el inverso multiplicativo de $-\\dfrac{{{a}}}{{{b}}}$ es $\\dfrac{{{b}}}{{{a}}}$.",
             f"El inverso conserva el signo (su producto debe ser $1$): " + RO(f"$-\\dfrac{{{b}}}{{{a}}}$") + ".")


def rac04_e(r):
    a, b = r.randint(1, 5), r.randint(2, 6)
    c, e = r.randint(1, 5), r.randint(2, 6)
    if b == e or a == c:
        return None
    q = nom(r)
    s = F(-a, b) + F(c, e)
    return E("M", f"{q} calculó $-\\dfrac{{{a}}}{{{b}}}+\\dfrac{{{c}}}{{{e}}}=\\dfrac{{{c - a}}}{{{b + e}}}$.",
             f"Se iguala el denominador: $\\dfrac{{{-a * e}}}{{{b * e}}}+\\dfrac{{{c * b}}}{{{b * e}}}=" + RO(rq(s)) + "$.")


def rac04_c(r):
    s = r.randint(200, 900) / 10
    g, a = r.randint(150, 600) / 10, r.randint(100, 400) / 10
    return C("M", f"El saldo de una tarjeta bip! es $\\${n(int(s * 100))}$. Se descuentan $\\${n(int(g * 100))}$ y se cargan "
                  f"$\\${n(int(a * 100))}$. ¿Cuál es el saldo final?",
             f"${n(int(s * 100))}-{n(int(g * 100))}+{n(int(a * 100))}=" + RO(f"\\${n(int(s * 100) - int(g * 100) + int(a * 100))}") + "$")


def rac05_e(r):
    a, b, c, e = r.randint(1, 5), r.randint(2, 7), r.randint(1, 5), r.randint(2, 7)
    q = nom(r)
    return E("M", f"{q} calculó $\\left(-\\dfrac{{{a}}}{{{b}}}\\right)\\cdot\\left(-\\dfrac{{{c}}}{{{e}}}\\right)=-\\dfrac{{{a * c}}}{{{b * e}}}$.",
             f"Negativo por negativo es positivo: " + RO(f"$\\dfrac{{{a * c}}}{{{b * e}}}" + (f"={rq(F(a * c, b * e))}" if mcd(a * c, b * e) > 1 else "") + "$") + ".")


def rac05_c(r):
    p = r.choice([2, 3, 4]) * 0.5
    k = r.randint(3, 8)
    return C("M", f"Un estanque pierde ${d(p, 1)}$ L de agua por hora. ¿Cuál es la variación del volumen en ${k}$ horas? "
                  f"Exprésala con un número negativo.",
             f"$-{d(p, 1)}\\cdot{k}=" + RO(d(-p * k, 1)) + "$ L.")


def rac06_e(r):
    a, b, c, e = r.randint(1, 5), r.randint(2, 7), r.randint(1, 5), r.randint(2, 7)
    q = nom(r)
    res = F(-a, b) / F(c, e)
    return E("M", f"{q} dividió $-\\dfrac{{{a}}}{{{b}}}:\\dfrac{{{c}}}{{{e}}}=-\\dfrac{{{a}}}{{{b}}}\\cdot\\dfrac{{{c}}}{{{e}}}$.",
             f"Se multiplica por el inverso del divisor: $-\\dfrac{{{a}}}{{{b}}}\\cdot\\dfrac{{{e}}}{{{c}}}=" + RO(rq(res)) + "$.")


def rac07_e(r):
    a, b = r.choice([(1, 2), (1, 3), (3, 4)])
    c = r.randint(2, 5)
    q = nom(r)
    mal = (F(-1) + F(a, b)) * c
    bien = F(-1) + F(a, b) * c
    return E("M", f"{q} calculó $-1+\\dfrac{{{a}}}{{{b}}}\\cdot{c}$ sumando primero y obtuvo ${rq(mal)}$.",
             f"Primero se multiplica: $-1+{rq(F(a * c, b))}=" + RO(rq(bien)) + "$.")


def rac08_d(r):
    a = r.choice([2, 3, 4])
    return D("A", f"Encuentra un número racional entre $-\\dfrac{{1}}{{{a}}}$ y $-\\dfrac{{1}}{{{a + 1}}}$ y explica cómo lo hallaste.",
             f"El promedio: $\\dfrac{{1}}{{2}}\\left(-\\dfrac{{1}}{{{a}}}-\\dfrac{{1}}{{{a + 1}}}\\right)=" + RO(rq(F(-1, 2) * (F(1, a) + F(1, a + 1)))) + "$.")


# ================================================================== 8B-NUM-POT · potencias
def pot01_e(r):
    b, e = -r.randint(2, 4), 2 * r.randint(1, 2)
    q = nom(r)
    return E("B", f"{q} escribió $-{-b}^{e}={b ** e}$ pensando que era $({b})^{e}$.",
             f"Sin paréntesis el exponente afecta solo al ${-b}$: $-{-b}^{e}=" + RO(str(-(b ** e))) + f"$; en cambio $({b})^{e}={b ** e}$.")


def pot02_c(r):
    a = r.randint(6, 25)
    return C("B", f"Una plaza cuadrada mide ${a}$ m de lado. ¿Cuántas baldosas de $1$ m$^2$ se necesitan para cubrirla?",
             f"${a}^2=" + RO(str(a * a)) + "$ baldosas.")


def pot03_e(r):
    a = r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} calculó el volumen de un cubo de arista ${a}$ cm como ${a}\\cdot3={3 * a}$ cm$^3$.",
             f"El cubo de un número es multiplicarlo tres veces: ${a}^3=" + RO(str(a ** 3)) + "$ cm$^3$.")


def pot04_e(r):
    q = nom(r)
    return E("M", f"{q} dice que $2^5<5^2$ «porque $2<5$».",
             "Hay que calcular: $2^5=32$ y $5^2=25$, así que " + RO("$2^5>5^2$") + ".")


def pot04_d(r):
    return D("A", "Sin calculadora, ordena de menor a mayor: $2^{30}$, $3^{20}$ y $10^{10}$. (Pista: escríbelas con exponente $10$.)",
             "$2^{30}=8^{10}$, $3^{20}=9^{10}$, $10^{10}$: " + RO("$2^{30}<3^{20}<10^{10}$") + ".")


def pot05_e(r):
    b, m, k = r.randint(2, 7), r.randint(2, 6), r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} calculó ${b}^{m}\\cdot{b}^{k}={b * b}^{{{m + k}}}$.",
             f"Se conserva la base y se suman los exponentes: " + RO(f"${b}^{{{m + k}}}$") + ".")


def pot06_e(r):
    a, b, m = r.randint(2, 5), r.randint(2, 5), r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} calculó ${a}^{m}\\cdot{b}^{m}=({a}\\cdot{b})^{{{2 * m}}}$.",
             f"Con igual exponente se multiplican las bases y se conserva el exponente: " + RO(f"${a * b}^{m}$") + ".")


def pot07_e(r):
    b, m, k = r.randint(2, 7), r.randint(6, 10), r.randint(2, 5)
    q = nom(r)
    return E("B", f"{q} calculó ${b}^{{{m}}}:{b}^{k}={b}^{{{m // k if m % k == 0 else m + k}}}$.",
             f"Se restan los exponentes: " + RO(f"${b}^{{{m - k}}}$") + ".")


def pot08_c(r):
    a, b = r.choice([(12, 4), (15, 5), (20, 4), (18, 6)])
    m = r.randint(2, 3)
    return C("M", f"Se reparten ${a}^{m}$ dulces en ${b}^{m}$ bolsas iguales. ¿Cuántos dulces van en cada bolsa? Usa potencias.",
             f"$\\dfrac{{{a}^{m}}}{{{b}^{m}}}=\\left(\\dfrac{{{a}}}{{{b}}}\\right)^{m}={a // b}^{m}=" + RO(str((a // b) ** m)) + "$")


def pot09_e(r):
    a, b = r.randint(2, 4), r.randint(2, 3)
    q = nom(r)
    return E("M", f"{q} calculó $2\\cdot{a}^{b}=({2 * a})^{b}={(2 * a) ** b}$.",
             f"Primero la potencia: $2\\cdot{a ** b}=" + RO(str(2 * a ** b)) + "$.")


def pot10_c(r):
    b, h = r.choice([(2, 3), (2, 4), (3, 2)])
    hh = h * r.randint(3, 5)
    return C("M", f"Una bacteria se divide en ${b}$ cada ${h}$ horas. Si al inicio hay $1$, ¿cuántas hay después de ${hh}$ horas? "
                  f"Escribe el resultado como potencia.",
             f"Hay ${hh // h}$ divisiones: " + RO(f"${b}^{{{hh // h}}}={n(b ** (hh // h))}$") + " bacterias.")


def pot11_d(r):
    k = r.randint(4, 7)
    return D("A", f"Si doblas una hoja por la mitad ${k}$ veces, ¿cuántas capas obtienes? ¿Y cuántas veces debes doblarla para "
                  f"tener más de $1{{.}}000$ capas?",
             f"$2^{k}=" + RO(str(2 ** k)) + "$ capas; como $2^{10}=1{.}024$, se necesitan " + RO("$10$ dobleces") + ".")


# ================================================================== 8B-NUM-RAIZ · raíces
def raiz01_e(r):
    a = r.choice([20, 40, 50, 90])
    q = nom(r)
    return E("B", f"{q} dice que ${a}$ es un cuadrado perfecto porque «termina en $0$».",
             f"No: entre ${math.isqrt(a)}^2={math.isqrt(a) ** 2}$ y ${math.isqrt(a) + 1}^2={(math.isqrt(a) + 1) ** 2}$ no hay ningún "
             f"cuadrado. ${a}$ " + RO("no es cuadrado perfecto") + ".")


def raiz02_c(r):
    a = r.randint(5, 30)
    return C("B", f"Un terreno cuadrado tiene ${a * a}$ m$^2$. ¿Cuántos metros de malla se necesitan para cercarlo?",
             f"Lado $\\sqrt{{{a * a}}}={a}$ m; perímetro $4\\cdot{a}=" + RO(str(4 * a)) + "$ m.")


def raiz03_e(r):
    a = r.randint(4, 15)
    q = nom(r)
    return E("B", f"{q} calculó $\\sqrt{{{a * a}}}={a * a // 2}$.",
             f"La raíz es el número que al cuadrado da ${a * a}$: " + RO(str(a)) + f", porque ${a}^2={a * a}$.")


def raiz04_e(r):
    a = r.randint(11, 40) * 10
    q = nom(r)
    return E("M", f"{q} calculó $\\sqrt{{{n(a * a)}}}={a * 10}$.",
             f"Las dos cifras cero del radicando dan un cero en la raíz: $\\sqrt{{{n(a * a)}}}=" + RO(str(a)) + "$.")


def raiz05_e(r):
    m = r.randint(3, 9)
    x = m * m + r.randint(1, 2 * m)
    q = nom(r)
    return E("M", f"{q} dice que $\\sqrt{{{x}}}$ está entre ${m - 1}$ y ${m}$.",
             f"${m}^2={m * m}<{x}<{(m + 1) ** 2}={m + 1}^2$: está entre " + RO(f"${m}$ y ${m + 1}$") + ".")


def raiz05_c(r):
    a = r.choice([30, 45, 60, 75, 90])
    return C("M", f"Un cuadrado tiene ${a}$ cm$^2$ de área. ¿Entre qué números enteros está la medida de su lado?",
             f"${math.isqrt(a)}^2={math.isqrt(a) ** 2}<{a}<{(math.isqrt(a) + 1) ** 2}$: entre " + RO(f"${math.isqrt(a)}$ y ${math.isqrt(a) + 1}$") + " cm.")


def raiz06_e(r):
    m = r.randint(3, 9)
    x = m * m + m + 1
    v = math.sqrt(x)
    if round(v, 1) == m + 0.5:
        return None
    q = nom(r)
    return E("A", f"{q} aproximó $\\sqrt{{{x}}}\\approx{d(m + 0.5, 1)}$ «porque está justo al medio de ${m * m}$ y ${(m + 1) ** 2}$».",
             f"Hay que probar: ${d(m + 0.5, 1)}^2={d((m + 0.5) ** 2, 2)}$ y ${d(round(v, 1), 1)}^2={d(round(v, 1) ** 2, 2)}$. "
             f"A la décima, $\\sqrt{{{x}}}\\approx" + RO(d(round(v, 1), 1)) + "$.")


def raiz07_d(r):
    a, b = r.choice([(1, 1), (1, 2), (2, 1)])
    return D("A", f"¿Cómo ubicarías $\\sqrt{{{a * a + b * b}}}$ en la recta numérica usando regla y compás? Explica.",
             f"Se dibuja un triángulo rectángulo de catetos ${a}$ y ${b}$; su hipotenusa mide $\\sqrt{{{a * a + b * b}}}$. "
             "Con el compás se traslada esa medida desde $0$ sobre la recta. " + RO("Hipotenusa con compás") + ".")


def raiz08_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} calculó $\\sqrt{{0{{,}}{a * a:02d}}}=0{{,}}0{a}$." if a * a < 10 else
             f"{q} calculó $\\sqrt{{0{{,}}{a * a}}}=0{{,}}0{a}$.",
             f"$0{{,}}{a}^2=0{{,}}{a * a:02d}$; por lo tanto la raíz es " + RO(f"$0{{,}}{a}$") + ".")


def raiz09_e(r):
    a, b = r.choice([(9, 16), (36, 64), (25, 144), (16, 9)])
    q = nom(r)
    return E("M", f"{q} escribió $\\sqrt{{{a}+{b}}}=\\sqrt{{{a}}}+\\sqrt{{{b}}}={math.isqrt(a) + math.isqrt(b)}$.",
             f"La raíz no se distribuye en la suma: $\\sqrt{{{a + b}}}=" + RO(d(math.sqrt(a + b), 2) if math.isqrt(a + b) ** 2 != a + b else str(math.isqrt(a + b))) + "$.")


def raiz10_e(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} calculó $\\sqrt{{{a * a}}}\\cdot\\sqrt{{{b * b}}}+1=\\sqrt{{{a * a * b * b + 1}}}$.",
             f"Primero las raíces: ${a}\\cdot{b}+1=" + RO(str(a * b + 1)) + "$.")


def raiz11_c(r):
    a = r.randint(3, 10)
    return C("M", f"Un cubo tiene caras de ${a * a}$ cm$^2$. ¿Cuál es su volumen?",
             f"Arista $\\sqrt{{{a * a}}}={a}$ cm; volumen ${a}^3=" + RO(n(a ** 3)) + "$ cm$^3$.")


def raiz12_d(r):
    k = r.choice([2, 3, 4])
    return D("A", f"Si el lado de un cuadrado se multiplica por ${k}$, ¿por cuánto se multiplica su área? ¿Y si el área se "
                  f"multiplica por ${k * k}$, por cuánto se multiplica el lado?",
             f"El área por " + RO(f"${k * k}$") + f" y el lado por " + RO(f"${k}$") + f" (porque $\\sqrt{{{k * k}}}={k}$).")


# ================================================================== 8B-NUM-PORC · variación porcentual
def porc01_e(r):
    p = r.choice([5, 8, 12, 15])
    q = nom(r)
    return E("B", f"{q} dice que aumentar un ${p}\\%$ equivale a multiplicar por ${d(p / 100, 2)}$.",
             f"Se conserva el $100\\%$ y se agrega el ${p}\\%$: factor " + RO(d(1 + p / 100, 2)) + ".")


def porc02_c(r):
    s = r.randint(40, 90) * 10000
    p = r.choice([4, 5, 6, 8])
    return C("B", f"Un sueldo de $\\${n(s)}$ se reajusta un ${p}\\%$. ¿Cuál es el nuevo sueldo?",
             f"${d(1 + p / 100, 2)}\\cdot{n(s)}=" + RO(f"\\${n(s * (100 + p) // 100)}") + "$")


def porc03_e(r):
    p = r.choice([15, 20, 30, 35])
    q = nom(r)
    return E("B", f"Para descontar un ${p}\\%$, {q} multiplicó el precio por ${d(p / 100, 2)}$.",
             f"Eso da el descuento. El precio a pagar se obtiene multiplicando por " + RO(d(1 - p / 100, 2)) + ".")


def porc04_e(r):
    f = r.choice([1.07, 1.15, 0.85, 0.92])
    q = nom(r)
    ok = round((f - 1) * 100)
    return E("M", f"{q} dice que multiplicar por ${d(f, 2)}$ es " + ("aumentar" if f > 1 else "disminuir") +
             f" un ${round(f * 100)}\\%$.",
             "Se compara con $1$: " + RO(("aumentar" if f > 1 else "disminuir") + f" un ${abs(ok)}\\%$") + ".")


def porc05_e(r):
    a = r.randint(20, 80) * 100
    b = a + r.choice([10, 20, 25]) * a // 100
    q = nom(r)
    return E("M", f"Un precio pasó de $\\${n(a)}$ a $\\${n(b)}$. {q} calculó la variación como $\\dfrac{{{n(b - a)}}}{{{n(b)}}}\\cdot100\\%$.",
             f"Se divide por el valor inicial: $\\dfrac{{{n(b - a)}}}{{{n(a)}}}\\cdot100=" + RO(f"{d(100 * (b - a) / a, 1)}\\%") + "$.")


def porc05_c(r):
    a, b = r.choice([(1200, 1500), (800, 680), (2500, 3000), (1600, 1200), (750, 900)])
    v = 100 * (b - a) / a
    que = "subió" if b > a else "bajó"
    return C("M", f"Un producto {que} de $\\${n(a)}$ a $\\${n(b)}$. ¿Cuál fue la variación porcentual?",
             f"$\\dfrac{{{n(b)}-{n(a)}}}{{{n(a)}}}\\cdot100=" + RO(f"{d(v, 1)}\\%") + f"$ ({que} un ${d(abs(v), 1)}\\%$).")


def porc06_e(r):
    p = r.choice([20, 25, 30])
    f = r.randint(8, 30) * 1000 * (100 - p) // 100
    o = f * 100 // (100 - p)
    q = nom(r)
    return E("A", f"Con ${p}\\%$ de descuento se pagaron $\\${n(f)}$. {q} calculó el precio original sumando el ${p}\\%$ de "
                  f"${n(f)}$: $\\${n(round(f * (100 + p) / 100))}$.",
             f"El ${p}\\%$ es del precio original: $\\dfrac{{{n(f)}}}{{{d((100 - p) / 100, 2)}}}=" + RO(f"\\${n(o)}") + "$.")


def porc07_e(r):
    neto = r.randint(10, 80) * 1000
    q = nom(r)
    return E("M", f"Un producto cuesta $\\${n(neto)}$ más IVA ($19\\%$). {q} dice que el total es $\\${n(neto + 19)}$.",
             f"El IVA es el $19\\%$ del neto: $1{{,}}19\\cdot{n(neto)}=" + RO(f"\\${n(neto * 119 // 100)}") + "$.")


def porc07_c(r):
    tot = r.randint(10, 60) * 1190
    return C("M", f"Una boleta dice total $\\${n(tot)}$, IVA incluido. ¿Cuánto es el valor neto y cuánto el IVA?",
             f"Neto $\\dfrac{{{n(tot)}}}{{1{{,}}19}}={n(tot * 100 // 119)}$; " + RO(f"neto \\${n(tot * 100 // 119)}") + " e "
             + RO(f"IVA \\${n(tot - tot * 100 // 119)}") + ".")


def porc08_e(r):
    a, b = r.choice([(10, 20), (20, 10), (30, 20), (25, 20)])
    q = nom(r)
    f = (1 + a / 100) * (1 - b / 100)
    return E("A", f"Un precio sube un ${a}\\%$ y luego baja un ${b}\\%$. {q} dice que en total sube un ${a - b}\\%$.",
             f"Factores: ${d(1 + a / 100, 2)}\\cdot{d(1 - b / 100, 2)}={d(f, 2)}$: "
             + (RO("el precio vuelve a ser el mismo") if abs(f - 1) < 1e-9 else
                RO(("sube" if f > 1 else "baja") + f" un ${d(abs(f - 1) * 100, 1)}\\%$")) + ".")


def porc09_e(r):
    c, i, t = r.randint(2, 9) * 100000, r.choice([2, 3, 4]), r.randint(2, 5)
    q = nom(r)
    return E("M", f"Con interés simple del ${i}\\%$ anual, {q} calculó que $\\${n(c)}$ ganan en ${t}$ años "
                  f"$\\${n(c * i // 100)}$.",
             f"Eso es un año. En ${t}$ años: ${n(c)}\\cdot{d(i / 100, 2)}\\cdot{t}=" + RO(f"\\${n(c * i * t // 100)}") + "$.")


def porc10_c(r):
    c, i = r.randint(2, 9) * 100000, r.choice([3, 4, 5])
    f = c * (100 + i) ** 2 // 10000
    return C("A", f"Se depositan $\\${n(c)}$ en una cuenta de ahorro con ${i}\\%$ de interés anual que se suma al capital cada año. "
                  f"¿Cuánto hay al final del segundo año?",
             f"${n(c)}\\cdot{d(1 + i / 100, 2)}^2\\approx" + RO(f"\\${n(f)}") + "$", act="problema_no_rutinario")


def porc12_d(r):
    p = r.choice([10, 20, 50])
    return D("A", f"Un precio sube un ${p}\\%$ cada año. ¿Se duplica en menos de ${100 // p}$ años? Justifica con cálculos.",
             f"Con factor ${d(1 + p / 100, 1)}$: ${d(1 + p / 100, 1)}^{{{100 // p}}}\\approx{d((1 + p / 100) ** (100 // p), 2)}>2$: "
             + RO("sí, se duplica antes") + ", porque cada aumento se aplica sobre un valor mayor.")


# ================================================================== 8B-ALG-ECU · ecuaciones
def ecu01_e(r):
    a, b, x = r.randint(2, 6), r.randint(2, 12), r.randint(-5, 9)
    c = a * x + b
    q = nom(r)
    return E("B", f"{q} resolvió ${a}x+{b}={c}$ así: ${a}x={c}+{b}$, $x={rq(F(c + b, a))}$.",
             f"Se resta ${b}$ a ambos lados: ${a}x={c - b}$, $x=" + RO(str(x)) + "$.")


def ecu01_c(r):
    p, x = r.randint(3, 9) * 100, r.randint(4, 12)
    f = r.randint(10, 30) * 100
    return C("M", f"Una entrada al cine cuesta $\\${n(f)}$ y cada cabritas $\\${n(p)}$. Si se pagaron $\\${n(f + p * x)}$ en total, "
                  f"¿cuántas cabritas se compraron? Plantea y resuelve una ecuación.",
             f"${n(f)}+{n(p)}x={n(f + p * x)}$: $x=" + RO(str(x)) + "$ cabritas.", hab="Modelar")


def ecu02_e(r):
    a, b, c, x = r.randint(2, 5), r.randint(1, 6), r.randint(2, 9), r.randint(1, 6)
    rhs = a * (x - b) + c
    q = nom(r)
    return E("M", f"{q} resolvió ${a}(x-{b})+{c}={rhs}$ empezando por ${a}x-{b}+{c}={rhs}$.",
             f"El ${a}$ multiplica a ambos términos: ${a}x-{a * b}+{c}={rhs}$, $x=" + RO(str(x)) + "$.")


def ecu03_e(r):
    a, b, x = r.choice([2, 3, 4]), r.choice([3, 5, 6]), r.randint(1, 9)
    if a == b:
        return None
    m = a * b
    c = F(x, a) + F(x, b)
    q = nom(r)
    return E("M", f"Para resolver $\\dfrac{{x}}{{{a}}}+\\dfrac{{x}}{{{b}}}={rq(c)}$, {q} multiplicó solo el lado izquierdo por ${m}$.",
             f"Se multiplican ambos lados por ${m}$: ${b}x+{a}x={rq(c * m)}$, $x=" + RO(str(x)) + "$.")


def ecu04_e(r):
    q = nom(r)
    return E("M", f"Para despejar $h$ en $A=\\dfrac{{b\\cdot h}}{{2}}$, {q} escribió $h=\\dfrac{{A}}{{2b}}$.",
             "Se multiplica por $2$ y se divide por $b$: " + RO("$h=\\dfrac{2A}{b}$") + ".")


def ecu04_c(r):
    v, t = r.randint(40, 100), r.randint(2, 5)
    return C("M", f"La fórmula $d=v\\cdot t$ relaciona distancia, velocidad y tiempo. Despeja $t$ y calcula cuánto demora un bus en "
                  f"recorrer ${v * t}$ km a ${v}$ km/h.",
             f"$t=\\dfrac{{d}}{{v}}=\\dfrac{{{v * t}}}{{{v}}}=" + RO(f"{t}") + "$ horas.", hab="Modelar")


def ecu05_d(r):
    s = r.randint(10, 40) * 3 + 3
    return D("A", f"La suma de tres números consecutivos es ${s}$. ¿Puede la suma de tres consecutivos ser ${s + 1}$? Justifica.",
             f"$x+(x+1)+(x+2)=3x+3$: la suma siempre es múltiplo de $3$. Con ${s}$: los números son ${(s - 3) // 3},{(s - 3) // 3 + 1},"
             f"{(s - 3) // 3 + 2}$; ${s + 1}$ " + RO("no es posible") + ".", hab="Modelar")


# ================================================================== 8B-ALG-INEC · inecuaciones
def inec01_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    if a == b:
        return None
    q = nom(r)
    lo, hi = min(a, b), max(a, b)
    return E("M", f"{q} dice que si ${lo}<{hi}$, entonces $-{lo}<-{hi}$.",
             f"Al multiplicar por $-1$ la desigualdad cambia de sentido: " + RO(f"$-{lo}>-{hi}$") + ".")


def inec02_e(r):
    a = r.randint(-5, 5)
    q = nom(r)
    return E("B", f"{q} representó $x\\ge{a}$ con un círculo vacío en ${a}$ y una flecha hacia la derecha.",
             f"Como incluye al ${a}$, el círculo va " + RO("relleno") + f"; el intervalo es $[{a},+\\infty[$.")


def inec03_e(r):
    a, b = r.randint(2, 6), r.randint(1, 12)
    c = b - a * r.randint(1, 5)
    q = nom(r)
    lim = F(c - b, -a)
    return E("M", f"{q} resolvió $-{a}x+{b}<{c}$ así: $-{a}x<{c - b}$, $x<{rq(lim)}$.",
             f"Al dividir por $-{a}$ cambia el sentido: " + RO(f"$x>{rq(lim)}$") + ".")


def inec03_c(r):
    s, p = r.randint(10, 20) * 1000, r.randint(15, 40) * 100
    k = s // p
    return C("M", f"{nom(r)} tiene $\\${n(s)}$ y quiere comprar cuadernos de $\\${n(p)}$. Plantea una inecuación y determina cuántos "
                  f"cuadernos puede comprar como máximo.",
             f"${n(p)}x\\le{n(s)}$: $x\\le{d(s / p, 2)}$; como máximo " + RO(f"${k}$ cuadernos") + ".", hab="Modelar")


def inec04_e(r):
    a, b = r.choice([2, 3, 4]), r.randint(1, 6)
    q = nom(r)
    return E("M", f"Para resolver $\\dfrac{{x}}{{{a}}}-{b}>1$, {q} multiplicó por ${a}$ solo el término $\\dfrac{{x}}{{{a}}}$: $x-{b}>1$.",
             f"Se multiplica todo: $x-{a * b}>{a}$, " + RO(f"$x>{a * b + a}$") + ".")


def inec05_d(r):
    a, b = r.randint(3, 6), r.randint(10, 20)
    return D("A", f"Un plan de celular cobra $\\${n(b * 1000)}$ fijos y otro $\\${n(a * 1000)}$ fijos más $\\$1{{.}}000$ por GB. "
                  f"¿Desde cuántos GB conviene el plan fijo?",
             f"${n(a * 1000)}+1{{.}}000x>{n(b * 1000)}$: $x>{b - a}$. Desde " + RO(f"${b - a + 1}$ GB") + " conviene el plan fijo.", hab="Modelar")


# ================================================================== 8B-ALG-FUN y 8B-ALG-AFIN · funciones
def fun01_e(r):
    pares = [(1, r.randint(2, 9)), (2, r.randint(2, 9)), (3, r.randint(2, 9))]
    q = nom(r)
    return E("M", f"Para la relación $\\{{" + ",".join(f"({a},{b})" for a, b in pares) + f"\\}}$, {q} dice que el dominio es "
                  f"$\\{{{','.join(str(b) for _, b in pares)}\\}}$.",
             "El dominio son las primeras componentes: " + RO("$\\{1,2,3\\}$") + "; lo que escribió es el recorrido.")


def fun02_e(r):
    a, b = r.randint(2, 4), r.randint(2, 4)
    q = nom(r)
    return E("M", f"Si $A$ tiene ${a}$ elementos y $B$ tiene ${b}$, {q} dice que $A\\times B$ tiene ${a + b}$ pares.",
             f"Cada elemento de $A$ se combina con cada uno de $B$: ${a}\\cdot{b}=" + RO(f"{a * b}") + "$ pares.")


def fun03_e(r):
    a, b = r.randint(2, 5), r.randint(-5, 5)
    x = r.randint(-4, 4)
    q = nom(r)
    return E("B", f"Si $f(x)={a}x{'+' if b >= 0 else ''}{b}$, {q} dice que $f({x})$ es el valor de $x$ que da ${x}$.",
             f"$f({x})$ es la imagen de ${x}$: $f({x})={a}\\cdot{par(x)}{'+' if b >= 0 else ''}{b}=" + RO(str(a * x + b)) + "$.")


def fun04_e(r):
    q = nom(r)
    a = r.randint(1, 5)
    return E("M", f"{q} dice que la relación $\\{{({a},2),({a},5),({a + 1},3)\\}}$ es función porque «cada imagen tiene una preimagen».",
             f"Una función asigna una sola imagen a cada elemento: el ${a}$ tiene dos imágenes. " + RO("No es función") + ".")


def fun05_c(r):
    p = r.randint(5, 15) * 100
    return C("M", f"El costo de imprimir $x$ hojas en una librería es $C(x)={p // 100 * 10}x+500$ pesos. Calcula $C(40)$ e interprétalo.",
             f"$C(40)={p // 100 * 10}\\cdot40+500=" + RO(n(p // 100 * 400 + 500)) + f"$: imprimir $40$ hojas cuesta $\\${n(p // 100 * 400 + 500)}$.",
             hab="Modelar")


def fun06_e(r):
    m = r.randint(2, 4)
    xs = [0, 1, 2, 3]
    ys = [m * x for x in xs]
    q = nom(r)
    return E("M", f"En la tabla $x$: ${', '.join(map(str, xs))}$; $y$: ${', '.join(map(str, ys))}$, {q} dice que «$y$ es el doble de $x$».",
             f"Cada $y$ es ${m}$ veces $x$: " + RO(f"$y={m}x$") + "." if m != 2 else None)


def afin01_e(r):
    m, b = r.randint(-5, 5), r.randint(-6, 6)
    if m in (0, 1) or b == 0 or m == b:
        return None
    q = nom(r)
    return E("B", f"En $f(x)={sg(m)}{'+' if b > 0 else ''}{b}$, {q} dice que la pendiente es ${b}$ y el coeficiente de posición es ${m}$.",
             f"La pendiente acompaña a $x$: " + RO(f"pendiente ${m}$") + " y " + RO(f"coeficiente de posición ${b}$") + ".")


def afin02_e(r):
    m, b = r.choice([2, 3, 4, 5]), r.randint(2, 12)
    q = nom(r)
    return E("M", f"Para la intersección de $y={m}x-{b}$ con el eje $X$, {q} reemplazó $x=0$ y obtuvo $(0,-{b})$.",
             f"Esa es la intersección con el eje $Y$. Con el eje $X$ se hace $y=0$: $x=" + RO(rq(F(b, m))) + f"$, punto $\\left({rq(F(b, m))},0\\right)$.")


def afin03_e(r):
    m, b = -r.randint(2, 5), r.randint(1, 9)
    q = nom(r)
    return E("B", f"{q} dice que $f(x)={b}{m}x$ es creciente porque «el ${b}$ es positivo».",
             f"Lo decide la pendiente, $m={m}<0$: es " + RO("decreciente") + ".")


def afin04_e(r):
    m, b = r.randint(2, 5), r.randint(-6, 6)
    y = m * r.randint(1, 6) + b
    q = nom(r)
    return E("M", f"Si $f(x)={m}x{'+' if b >= 0 else ''}{b}$, para hallar la preimagen de ${y}$ {q} calculó $f({y})$.",
             f"Hay que resolver ${m}x{'+' if b >= 0 else ''}{b}={y}$: $x=" + RO(rq(F(y - b, m))) + "$.")


def afin05_c(r):
    p = r.choice([1200, 1500, 990, 1100])
    return C("B", f"Un kilo de pan cuesta $\\${n(p)}$. Escribe la función del costo $C(x)$ de $x$ kilos y calcula el costo de $2{{,}}5$ kg.",
             f"$C(x)={n(p)}x$; $C(2{{,}}5)=" + RO(f"\\${n(int(p * 2.5))}") + "$", hab="Modelar")


def afin06_e(r):
    k = r.randint(-5, 9)
    q = nom(r)
    return E("M", f"{q} dice que la función $f(x)={k}$ no tiene gráfico «porque no tiene $x$».",
             f"Es una función constante: su gráfico es " + RO(f"la recta horizontal $y={k}$") + ".")


def afin07_e(r):
    x1, y1 = r.randint(-3, 2), r.randint(-5, 5)
    x2, y2 = x1 + r.randint(1, 4), y1 + r.randint(-6, 6)
    q = nom(r)
    m = F(y2 - y1, x2 - x1)
    return E("M", f"Para la pendiente entre $({x1},{y1})$ y $({x2},{y2})$, {q} calculó $\\dfrac{{{x2}-({x1})}}{{{y2}-({y1})}}$.",
             f"Es diferencia de $y$ sobre diferencia de $x$: $m=\\dfrac{{{y2 - y1}}}{{{x2 - x1}}}" + (f"={rq(m)}" if m.denominator != x2 - x1 or m.numerator != y2 - y1 else "") + "$. Pendiente " + RO(f"${rq(m)}$") + "." if y2 != y1 else None)


def afin08_d(r):
    a, b = r.randint(3, 6) * 1000, r.randint(8, 15) * 100
    c, e = a + r.randint(4, 10) * 1000, b - r.randint(3, 6) * 100
    x = F(c - a, b - e)
    return D("A", f"Un gimnasio A cobra $\\${n(a)}$ de matrícula y $\\${n(b)}$ por clase; el B, $\\${n(c)}$ de matrícula y "
                  f"$\\${n(e)}$ por clase. ¿Desde cuántas clases conviene el B?",
             f"${n(a)}+{n(b)}x>{n(c)}+{n(e)}x$: $x>{d(float(x), 2)}$. Conviene el B desde " + RO(f"${math.floor(x) + 1}$ clases") + ".", hab="Modelar")


# ================================================================== 8B-EST · conteo, probabilidad y posición
def comb01_e(r):
    q = nom(r)
    return E("B", f"{q} contó los números de dos cifras distintas que se forman con $1$, $2$ y $3$ y escribió: $12, 13, 23$.",
             "El orden importa: faltan $21, 31, 32$. Son " + RO("$6$ números") + ".")


def comb02_c(r):
    a, b, c = r.randint(2, 4), r.randint(2, 3), r.randint(2, 3)
    return C("M", f"Para un uniforme hay ${a}$ poleras, ${b}$ pantalones y ${c}$ pares de zapatillas. Con un diagrama de árbol "
                  f"(o el principio multiplicativo), ¿cuántas tenidas distintas hay?",
             f"${a}\\cdot{b}\\cdot{c}=" + RO(str(a * b * c)) + "$ tenidas.")


def comb03_e(r):
    k = r.randint(3, 4)
    q = nom(r)
    return E("M", f"{q} dice que una clave de ${k}$ dígitos ($0$ a $9$, que pueden repetirse) tiene $10\\cdot{k}={10 * k}$ posibilidades.",
             f"Cada dígito tiene $10$ opciones: $10^{k}=" + RO(n(10 ** k)) + "$ claves.")


def comb04_e(r):
    a, b = r.randint(3, 8), r.randint(3, 8)
    q = nom(r)
    return E("M", f"Para ir de Temuco a Santiago hay ${a}$ buses y ${b}$ vuelos. {q} dice que hay ${a * b}$ formas de viajar.",
             f"Se elige bus o avión (no ambos): principio aditivo, ${a}+{b}=" + RO(str(a + b)) + "$ formas.")


def comb05_e(r):
    q = nom(r)
    return E("M", f"{q} dice que al lanzar dos monedas $P(\\text{{dos caras}})=\\dfrac{{1}}{{3}}$, porque «puede salir $0$, $1$ o $2$ caras».",
             "Esos tres casos no son igual de probables. Con $\\{CC,CS,SC,SS\\}$: $P=" + RO("\\dfrac{1}{4}") + "$.")


def comb05_c(r):
    a = r.randint(2, 5)
    return C("M", f"Se lanza un dado y una moneda. ¿Cuál es la probabilidad de obtener cara y un número mayor que ${a}$?",
             f"$\\dfrac{{1}}{{2}}\\cdot\\dfrac{{{6 - a}}}{{6}}=" + RO(rq(F(6 - a, 12))) + "$")


def comb06_d(r):
    k = r.randint(4, 7)
    return D("A", f"En un grupo de ${k}$ amigos, cada uno saluda de mano a todos los demás una vez. ¿Cuántos saludos hay?",
             f"Cada uno saluda a ${k - 1}$, pero cada saludo se cuenta dos veces: $\\dfrac{{{k}\\cdot{k - 1}}}{{2}}=" + RO(str(k * (k - 1) // 2)) + "$.")


def pos01_e(r):
    xs = sorted(r.sample(range(1, 40), 8))
    q = nom(r)
    return E("M", f"Para los datos ordenados ${', '.join(map(str, xs))}$, {q} dice que $Q_1$ es el ${xs[2]}$ «porque es el tercero de ocho».",
             f"$Q_1$ es la mediana de la mitad inferior (${', '.join(map(str, xs[:4]))}$): $Q_1=" + RO(d((xs[1] + xs[2]) / 2, 1)) + "$.")


def pos02_c(r):
    p = r.choice([25, 50, 75, 90])
    return C("B", f"En una prueba nacional, un estudiante quedó en el percentil ${p}$. ¿Qué significa?",
             f"Que aproximadamente el " + RO(f"${p}\\%$") + " de los estudiantes obtuvo un puntaje menor o igual que el suyo.")


def pos02_e(r):
    p = r.choice([60, 70, 80])
    q = nom(r)
    return E("M", f"{q} dice que estar en el percentil ${p}$ significa haber respondido bien el ${p}\\%$ de la prueba.",
             f"El percentil compara con los demás: el ${p}\\%$ " + RO("de los estudiantes obtuvo igual o menos puntaje") + ".")


def pos04_e(r):
    a = sorted(r.sample(range(10, 60), 5))
    q = nom(r)
    return E("M", f"En un diagrama de cajón con mínimo ${a[0]}$, $Q_1={a[1]}$, mediana ${a[2]}$, $Q_3={a[3]}$ y máximo ${a[4]}$, "
                  f"{q} dice que el rango intercuartil es ${a[4] - a[0]}$.",
             f"Eso es el rango. El rango intercuartil es $Q_3-Q_1={a[3]}-{a[1]}=" + RO(str(a[3] - a[1])) + "$.")


def pos05_d(r):
    m1, m2 = r.randint(55, 60), r.randint(55, 60)
    return D("A", f"Dos cursos tienen la misma mediana (${m1}$ puntos), pero el rango intercuartil del A es $8$ y el del B es $25$. "
                  f"¿Qué curso es más parejo? ¿Por qué no basta con la mediana para compararlos?",
             "El \\ro{curso A}: su $50\\%$ central está más concentrado. La mediana indica el centro, no la dispersión.")


def pos06_c(r):
    return C("M", "Para mostrar cómo cambió la cantidad de estudiantes de un liceo entre 2015 y 2025, ¿qué gráfico conviene: circular, "
                  "de líneas o de barras? Justifica.",
             "Un \\ro{gráfico de líneas}, porque muestra la evolución en el tiempo.")


# ================================================================== 8B-GEO · isometrías, Pitágoras y cuerpos
def iso02_e(r):
    a, b, u, v = r.randint(-4, 4), r.randint(-4, 4), r.randint(-5, 5), r.randint(-5, 5)
    q = nom(r)
    return E("M", f"{q} trasladó $P({a},{b})$ según el vector $({u},{v})$ y obtuvo $({a + v},{b + u})$.",
             f"Se suma componente a componente: " + RO(f"$({a + u},{b + v})$") + "." if u != v else None)


def iso03_e(r):
    a, b = r.randint(1, 7), r.randint(1, 7)
    q = nom(r)
    return E("M", f"{q} reflejó $P({a},{b})$ respecto del eje $Y$ y obtuvo $({a},{-b})$.",
             f"Respecto del eje $Y$ cambia la abscisa: " + RO(f"$({-a},{b})$") + ".")


def iso04_e(r):
    a, b = r.randint(1, 7), -r.randint(1, 7)
    q = nom(r)
    return E("M", f"{q} aplicó una simetría central en el origen a $P({a},{b})$ y obtuvo $({-a},{b})$.",
             f"Cambian ambas coordenadas: " + RO(f"$({-a},{-b})$") + ".")


def iso05_e(r):
    a, b = r.randint(1, 6), r.randint(1, 6)
    if a == b:
        return None
    q = nom(r)
    return E("A", f"{q} rotó $P({a},{b})$ en $90^\\circ$ en sentido antihorario con centro en el origen y obtuvo $({b},{-a})$.",
             f"Eso es en sentido horario. Antihorario: $(x,y)\\to(-y,x)$: " + RO(f"$({-b},{a})$") + ".")


def iso06_d(r):
    k = r.randint(2, 6)
    return D("A", f"Si reflejas una figura respecto de la recta $x=0$ y luego respecto de $x={k}$, ¿qué transformación única obtienes?",
             f"Una " + RO(f"traslación según el vector $({2 * k},0)$") + ": el doble de la distancia entre los ejes.")


def iso07_c(r):
    k = r.choice([3, 4, 5, 6, 8])
    return C("M", f"Una señal de tránsito tiene forma de polígono regular de ${k}$ lados. ¿Cuántos ejes de simetría tiene y en qué "
                  f"ángulos tiene simetría de rotación?",
             RO(f"${k}$ ejes") + f"; rota en múltiplos de $\\dfrac{{360^\\circ}}{{{k}}}=" + RO(f"{d(360 / k, 1)}^\\circ") + "$.")


def pit01_e(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13)])
    q = nom(r)
    return E("B", f"{q} escribió el teorema de Pitágoras para catetos ${a}$ y ${b}$ así: ${a}+{b}={c}$.",
             f"Se suman los cuadrados: ${a}^2+{b}^2={a * a + b * b}=" + RO(f"{c}^2") + "$.")


def pit02_e(r):
    a, b = r.randint(3, 9), r.randint(3, 9)
    q = nom(r)
    h = math.sqrt(a * a + b * b)
    return E("M", f"{q} calculó la hipotenusa de un triángulo de catetos ${a}$ y ${b}$ como $\\sqrt{{{a}^2+{b}^2}}={a}+{b}={a + b}$.",
             f"La raíz no se distribuye: $\\sqrt{{{a * a + b * b}}}\\approx" + RO(d(h, 2) if h != int(h) else str(int(h))) + "$.")


def pit03_e(r):
    a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (8, 15, 17)])
    q = nom(r)
    return E("M", f"Un triángulo rectángulo tiene hipotenusa ${c}$ y un cateto ${a}$. {q} calculó el otro cateto como "
                  f"$\\sqrt{{{c}^2+{a}^2}}$.",
             f"Para un cateto se resta: $\\sqrt{{{c * c}-{a * a}}}=" + RO(str(b)) + "$.")


def pit04_e(r):
    a, b, c = r.choice([(5, 6, 8), (4, 6, 7), (6, 7, 9)])
    q = nom(r)
    return E("M", f"{q} dice que el triángulo de lados ${a}$, ${b}$ y ${c}$ es rectángulo porque ${a}+{b}>{c}$.",
             f"Eso solo dice que existe. Para ser rectángulo: ${a}^2+{b}^2={a * a + b * b}\\ne{c * c}={c}^2$: " + RO("no es rectángulo") + ".")


def pit05_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} dice que la diagonal de un cuadrado de lado ${a}$ mide ${2 * a}$.",
             f"Por Pitágoras: $\\sqrt{{{a}^2+{a}^2}}=" + RO(f"{a}\\sqrt{{2}}\\approx{d(a * 1.414, 2)}") + "$.")


def pit06_c(r):
    a, b = r.choice([(30, 40), (60, 80), (90, 120), (50, 120)])
    return C("M", f"Un televisor mide ${a}$ cm de alto y ${b}$ cm de ancho. ¿Cuánto mide su diagonal?",
             f"$\\sqrt{{{a}^2+{b}^2}}=" + RO(str(int(math.hypot(a, b)))) + "$ cm.")


def pit07_d(r):
    a, b = r.choice([(3, 4), (6, 8), (5, 12)])
    return D("A", f"Una escalera de ${int(math.hypot(a, b))}$ m está apoyada en una pared con el pie a ${a}$ m de ella. Si el pie se "
                  f"aleja $1$ m más, ¿la parte de arriba baja también $1$ m? Calcula.",
             f"Antes llegaba a ${b}$ m; ahora a $\\sqrt{{{int(math.hypot(a, b))}^2-{a + 1}^2}}\\approx{d(math.sqrt(a * a + b * b - (a + 1) ** 2), 2)}$ m: "
             f"baja " + RO(f"{d(b - math.sqrt(a * a + b * b - (a + 1) ** 2), 2)}") + " m, no $1$ m.", hab="Resolver problemas")


def pris01_e(r):
    k = r.randint(3, 8)
    q = nom(r)
    return E("M", f"{q} dice que un prisma de base de ${k}$ lados tiene ${k}$ caras, ${2 * k}$ vértices y ${3 * k}$ aristas.",
             f"Tiene ${k}$ caras laterales y $2$ bases: " + RO(f"${k + 2}$ caras") + f". Euler: ${k + 2}+{2 * k}-{3 * k}=2$.")


def pris02_e(r):
    a, b, c = r.randint(2, 8), r.randint(2, 8), r.randint(2, 8)
    q = nom(r)
    return E("M", f"{q} calculó el área total de una caja de ${a}\\times{b}\\times{c}$ cm sumando solo tres caras: ${a * b + b * c + a * c}$ cm$^2$.",
             f"Las caras van de a pares: $2({a * b}+{b * c}+{a * c})=" + RO(str(2 * (a * b + b * c + a * c))) + "$ cm$^2$.")


def pris03_e(r):
    v = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} convirtió ${v}$ m$^3$ a litros multiplicando por $100$: ${v * 100}$ L.",
             f"$1$ m$^3=1{{.}}000$ L: " + RO(f"${n(v * 1000)}$ L") + ".")


def pris04_c(r):
    a, b, c = r.randint(3, 8) * 10, r.randint(2, 6) * 10, r.randint(3, 6) * 10
    return C("M", f"Un acuario mide ${a}$ cm de largo, ${b}$ cm de ancho y ${c}$ cm de alto. ¿Cuántos litros de agua caben?",
             f"${a}\\cdot{b}\\cdot{c}={n(a * b * c)}$ cm$^3=" + RO(d(a * b * c / 1000, 1)) + "$ L.")


def pris05_e(r):
    b, h, H = r.randint(3, 8), r.randint(3, 8), r.randint(5, 12)
    q = nom(r)
    return E("M", f"Un prisma tiene base triangular de base ${b}$ cm y altura ${h}$ cm, y altura del prisma ${H}$ cm. {q} calculó el "
                  f"volumen como ${b}\\cdot{h}\\cdot{H}={b * h * H}$ cm$^3$.",
             f"El área de la base es $\\dfrac{{{b}\\cdot{h}}}{{2}}$: $V=" + RO(d(b * h * H / 2, 1)) + "$ cm$^3$.")


def pris06_e(r):
    rr, h = r.randint(2, 6), r.randint(5, 12)
    q = nom(r)
    return E("M", f"{q} calculó el volumen de un cilindro de radio ${rr}$ y altura ${h}$ como $2\\pi\\cdot{rr}\\cdot{h}$.",
             f"Eso es el área lateral. $V=\\pi r^2h=" + RO(f"{rr * rr * h}\\pi") + "$.")


def pris06_c(r):
    dd, h = r.choice([(8, 12), (10, 15), (6, 10)])
    return C("M", f"Un tarro de conserva cilíndrico mide ${dd}$ cm de diámetro y ${h}$ cm de alto. ¿Cuánto papel se necesita para la "
                  f"etiqueta que lo rodea? (Usa $\\pi\\approx3{{,}}14$.)",
             f"Área lateral $=\\pi\\cdot d\\cdot h=3{{,}}14\\cdot{dd}\\cdot{h}=" + RO(d(3.14 * dd * h, 1)) + "$ cm$^2$.")


def pris08_d(r):
    a = r.randint(2, 5)
    return D("A", f"Si se duplica la arista de un cubo de ${a}$ cm, ¿cuántas veces aumenta su volumen? ¿Y su área total?",
             f"Volumen: de ${n(a ** 3)}$ a ${n((2 * a) ** 3)}$, " + RO("$8$ veces") + "; área: " + RO("$4$ veces") + ".")


PLANTILLAS = {
    "8B-NUM-ENT-01": [ent01_e, ent01_c], "8B-NUM-ENT-02": [ent02_d], "8B-NUM-ENT-03": [ent03_e], "8B-NUM-ENT-04": [ent04_e, ent04_d],
    "8B-NUM-ENT-05": [ent05_e, ent05_c], "8B-NUM-ENT-06": [ent06_e], "8B-NUM-ENT-07": [ent07_e, ent07_d], "8B-NUM-ENT-08": [ent08_e],
    "8B-NUM-ENT-09": [ent09_e, ent09_c], "8B-NUM-ENT-10": [ent10_e], "8B-NUM-ENT-11": [ent11_e], "8B-NUM-ENT-12": [ent12_d],
    "8B-NUM-ENT-13": [ent13_d],
    "8B-NUM-RAC-01": [rac01_e], "8B-NUM-RAC-02": [rac02_e, rac02_c], "8B-NUM-RAC-03": [rac03_e], "8B-NUM-RAC-04": [rac04_e, rac04_c],
    "8B-NUM-RAC-05": [rac05_e, rac05_c], "8B-NUM-RAC-06": [rac06_e], "8B-NUM-RAC-07": [rac07_e], "8B-NUM-RAC-08": [rac08_d],
    "8B-NUM-POT-01": [pot01_e], "8B-NUM-POT-02": [pot02_c], "8B-NUM-POT-03": [pot03_e], "8B-NUM-POT-04": [pot04_e, pot04_d],
    "8B-NUM-POT-05": [pot05_e], "8B-NUM-POT-06": [pot06_e], "8B-NUM-POT-07": [pot07_e], "8B-NUM-POT-08": [pot08_c],
    "8B-NUM-POT-09": [pot09_e], "8B-NUM-POT-10": [pot10_c], "8B-NUM-POT-11": [pot11_d],
    "8B-NUM-RAIZ-01": [raiz01_e], "8B-NUM-RAIZ-02": [raiz02_c], "8B-NUM-RAIZ-03": [raiz03_e], "8B-NUM-RAIZ-04": [raiz04_e],
    "8B-NUM-RAIZ-05": [raiz05_e, raiz05_c], "8B-NUM-RAIZ-06": [raiz06_e], "8B-NUM-RAIZ-07": [raiz07_d], "8B-NUM-RAIZ-08": [raiz08_e],
    "8B-NUM-RAIZ-09": [raiz09_e], "8B-NUM-RAIZ-10": [raiz10_e], "8B-NUM-RAIZ-11": [raiz11_c], "8B-NUM-RAIZ-12": [raiz12_d],
    "8B-NUM-PORC-01": [porc01_e], "8B-NUM-PORC-02": [porc02_c], "8B-NUM-PORC-03": [porc03_e], "8B-NUM-PORC-04": [porc04_e],
    "8B-NUM-PORC-05": [porc05_e, porc05_c], "8B-NUM-PORC-06": [porc06_e], "8B-NUM-PORC-07": [porc07_e, porc07_c],
    "8B-NUM-PORC-08": [porc08_e], "8B-NUM-PORC-09": [porc09_e], "8B-NUM-PORC-10": [porc10_c], "8B-NUM-PORC-12": [porc12_d],
    "8B-ALG-ECU-01": [ecu01_e, ecu01_c], "8B-ALG-ECU-02": [ecu02_e], "8B-ALG-ECU-03": [ecu03_e], "8B-ALG-ECU-04": [ecu04_e, ecu04_c],
    "8B-ALG-ECU-05": [ecu05_d],
    "8B-ALG-INEC-01": [inec01_e], "8B-ALG-INEC-02": [inec02_e], "8B-ALG-INEC-03": [inec03_e, inec03_c], "8B-ALG-INEC-04": [inec04_e],
    "8B-ALG-INEC-05": [inec05_d],
    "8B-ALG-FUN-01": [fun01_e], "8B-ALG-FUN-02": [fun02_e], "8B-ALG-FUN-03": [fun03_e], "8B-ALG-FUN-04": [fun04_e],
    "8B-ALG-FUN-05": [fun05_c], "8B-ALG-FUN-06": [fun06_e],
    "8B-ALG-AFIN-01": [afin01_e], "8B-ALG-AFIN-02": [afin02_e], "8B-ALG-AFIN-03": [afin03_e], "8B-ALG-AFIN-04": [afin04_e],
    "8B-ALG-AFIN-05": [afin05_c], "8B-ALG-AFIN-06": [afin06_e], "8B-ALG-AFIN-07": [afin07_e], "8B-ALG-AFIN-08": [afin08_d],
    "8B-EST-COMB-01": [comb01_e], "8B-EST-COMB-02": [comb02_c], "8B-EST-COMB-03": [comb03_e], "8B-EST-COMB-04": [comb04_e],
    "8B-EST-COMB-05": [comb05_e, comb05_c], "8B-EST-COMB-06": [comb06_d],
    "8B-EST-POS-01": [pos01_e], "8B-EST-POS-02": [pos02_e, pos02_c], "8B-EST-POS-04": [pos04_e], "8B-EST-POS-05": [pos05_d],
    "8B-EST-POS-06": [pos06_c],
    "8B-GEO-ISO-02": [iso02_e], "8B-GEO-ISO-03": [iso03_e], "8B-GEO-ISO-04": [iso04_e], "8B-GEO-ISO-05": [iso05_e],
    "8B-GEO-ISO-06": [iso06_d], "8B-GEO-ISO-07": [iso07_c],
    "8B-GEO-PIT-01": [pit01_e], "8B-GEO-PIT-02": [pit02_e], "8B-GEO-PIT-03": [pit03_e], "8B-GEO-PIT-04": [pit04_e],
    "8B-GEO-PIT-05": [pit05_e], "8B-GEO-PIT-06": [pit06_c], "8B-GEO-PIT-07": [pit07_d],
    "8B-GEO-PRIS-01": [pris01_e], "8B-GEO-PRIS-02": [pris02_e], "8B-GEO-PRIS-03": [pris03_e], "8B-GEO-PRIS-04": [pris04_c],
    "8B-GEO-PRIS-05": [pris05_e], "8B-GEO-PRIS-06": [pris06_e, pris06_c], "8B-GEO-PRIS-08": [pris08_d],
}
