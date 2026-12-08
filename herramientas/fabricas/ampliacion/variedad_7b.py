"""variedad_7b.py · Plantillas de variedad para 7° básico (ver variedad.py).

Cada plantilla devuelve (dificultad, actividad, habilidad, enunciado, solución, instrucción) con la respuesta
calculada por código. Tres tipos: «detecta el error» (E), problema en contexto (C) y desafío (D)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, fr, n, par

I_ERR = "Encuentra el error en el procedimiento y escribe el resultado correcto."
I_CTX = "Lee la situación, resuélvela mostrando tus cálculos y responde con una frase."
I_DES = "Desafío: razona, prueba con casos y justifica tu respuesta."
NOM = ["Sofía", "Benjamín", "Martina", "Matías", "Isidora", "Vicente", "Agustina", "Tomás", "Florencia", "Joaquín",
       "Antonia", "Lucas", "Emilia", "Maximiliano", "Josefa", "Diego", "Catalina", "Cristóbal", "Fernanda", "Gaspar"]
RO = lambda s: f"\\ro{{{s}}}"


def nom(r):
    return r.choice(NOM)


def E(dif, enun, sol, hab="Argumentar"):
    return (dif, "detecta_el_error", hab, enun, sol, I_ERR)


def C(dif, enun, sol, act="problema_rutinario", hab="Resolver problemas"):
    return (dif, act, hab, enun, sol, I_CTX)


def D(dif, enun, sol, hab="Argumentar"):
    return (dif, "desafio", hab, enun, sol, I_DES)


def mcd(a, b):
    return math.gcd(a, b)


def mcm(a, b):
    return a * b // math.gcd(a, b)


def fx(q):
    """Fracción en línea para enunciados."""
    q = F(q)
    return f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}" if q.denominator != 1 else n(q.numerator)


# ================================================================== 7B-NUM-DIV · divisibilidad
def div01_e(r):
    a = r.choice([6, 8, 9, 12, 15, 18])
    k = r.randint(3, 8)
    m = a * k
    q = nom(r)
    return E("B", f"{q} dice: «${a}$ es múltiplo de ${m}$, porque ${m}:{a}={k}$». ¿Tiene razón?",
             f"No. Confunde los papeles: ${m}$ es \\ro{{múltiplo de ${a}$}} y ${a}$ es divisor de ${m}$.")


def div01_c(r):
    t = r.choice([4, 6, 8, 12])
    tot = t * r.randint(4, 9) + r.randint(1, t - 1)
    return C("M", f"Una profesora quiere repartir ${tot}$ lápices en grupos de ${t}$ sin que sobre ninguno. ¿Puede hacerlo? "
                  f"Si no, ¿cuántos lápices debe agregar como mínimo?",
             f"${tot}$ no es múltiplo de ${t}$ (sobran ${tot % t}$). Debe agregar \\ro{{${t - tot % t}$}} lápices.")


def div02_e(r):
    a, b = r.choice([3, 5, 7, 9, 11]), r.choice([13, 15, 17, 21])
    q = nom(r)
    return E("B", f"{q} afirma: «Si sumo dos números impares, como ${a}$ y ${b}$, el resultado es impar».",
             f"Falso: ${a}+{b}={a + b}$ es par. La suma de dos impares siempre es \\ro{{par}}.")


def div02_d(r):
    k = r.choice([3, 5, 7])
    return D("A", f"¿Puede ser impar la suma de ${k + 1}$ números impares? Justifica.",
             f"No: los impares se agrupan de a dos y cada par de impares suma un número par. Con ${k + 1}$ (cantidad par) "
             f"la suma es \\ro{{siempre par}}.")


def div03_e(r):
    while True:
        x = r.randint(100, 999)
        if sum(map(int, str(x))) % 3 != 0 and x % 10 == 3:
            break
    q = nom(r)
    return E("B", f"{q} dice que ${x}$ es divisible por $3$ «porque termina en $3$». ¿Tiene razón?",
             f"No. El criterio del $3$ mira la suma de las cifras: ${'+'.join(str(x))}={sum(map(int, str(x)))}$, que no es "
             f"múltiplo de $3$. ${x}$ \\ro{{no es divisible por $3$}}.")


def div03_c(r):
    while True:
        x = r.randint(1200, 9800)
        if x % 9 != 0:
            break
    falta = (9 - x % 9) % 9
    return C("M", f"En una bodega hay ${n(x)}$ botellas que se guardan en cajas de $9$. ¿Quedan cajas incompletas? "
                  f"Usa el criterio del $9$ sin hacer la división.",
             f"Suma de cifras: ${sum(map(int, str(x)))}$, no es múltiplo de $9$: \\ro{{sí queda una caja incompleta}} "
             f"(le faltan ${falta}$ botellas).")


def div04_e(r):
    while True:
        x = r.randint(1000, 9999)
        if x % 2 == 0 and x % 4 != 0:
            break
    q = nom(r)
    return E("M", f"{q} dice que ${n(x)}$ es divisible por $4$ «porque es par». ¿Tiene razón?",
             f"No basta con ser par: se miran las dos últimas cifras, ${x % 100:02d}$, que no es múltiplo de $4$. "
             f"${n(x)}$ \\ro{{no es divisible por $4$}}.")


def div04_d(r):
    a = r.randint(1, 9)
    return D("A", f"¿Qué cifras puede tener $\\square$ para que ${a}{a}{a}\\square$ sea divisible por $6$? Explica.",
             "Debe ser par y su suma de cifras múltiplo de $3$: "
             + RO("$\\square=" + ",\\ ".join(str(c) for c in range(10) if c % 2 == 0 and (3 * a + c) % 3 == 0) + "$") + ".")


def div05_e(r):
    p = r.choice([(2, 2, 3), (2, 3, 3), (2, 2, 5), (3, 5, 5), (2, 2, 7), (2, 3, 7)])
    x = p[0] * p[1] * p[2]
    q = nom(r)
    mal, comp = {12: ("2\\cdot6", 6), 18: ("3\\cdot6", 6), 20: ("4\\cdot5", 4), 75: ("3\\cdot25", 25),
                 28: ("4\\cdot7", 4), 42: ("6\\cdot7", 6)}[x]
    return E("M", f"{q} descompuso ${x}$ en factores primos así: ${x}={mal}$. ¿Qué error cometió?",
             f"${comp}$ no es primo, hay que seguir descomponiéndolo. La descomposición correcta es ${x}="
             + RO("\\cdot".join(map(str, p))) + "$.")


def div05_c(r):
    a = r.choice([2, 3, 5])
    b = r.choice([q for q in (7, 11, 13) if q != a])
    x = a * b
    return C("M", f"Un patio rectangular tiene ${x}$ baldosas cuadradas. ¿De cuántas formas distintas se pueden ordenar "
                  f"en filas iguales (al menos $2$ filas y $2$ columnas)?",
             f"${x}={a}\\cdot{b}$ con ${a}$ y ${b}$ primos: solo \\ro{{$2$ formas}}: ${a}$ filas de ${b}$ o ${b}$ filas de ${a}$.")


def div06_e(r):
    x = r.choice([51, 57, 87, 91, 93])
    f = {51: (3, 17), 57: (3, 19), 87: (3, 29), 91: (7, 13), 93: (3, 31)}[x]
    q = nom(r)
    return E("M", f"En la criba de Eratóstenes, {q} dejó sin tachar el ${x}$ porque «no es par ni termina en $5$». ¿Es primo?",
             f"No: ${x}={f[0]}\\cdot{f[1]}$. Debía tacharlo al tachar los múltiplos de ${f[0]}$. ${x}$ \\ro{{es compuesto}}.")


def div06_d(r):
    m = r.choice([50, 100, 120])
    raiz = int(m ** .5)
    ps = [p for p in range(2, raiz + 1) if all(p % k for k in range(2, p))]
    return D("A", f"Para hallar los primos hasta ${m}$ con la criba, ¿hasta qué número basta con tachar múltiplos? ¿Por qué?",
             f"Hasta ${raiz}$, porque ${raiz + 1}^2>{m}$: todo compuesto menor que ${m}$ tiene un factor $\\le{raiz}$. "
             f"Basta con \\ro{{${','.join(map(str, ps))}$}}.")


def div07_e(r):
    a, b = r.choice([(4, 6), (6, 9), (8, 12), (6, 10)])
    q = nom(r)
    return E("B", f"{q} dice que los múltiplos comunes de ${a}$ y ${b}$ son ${a * b}, {2 * a * b}, {3 * a * b},\\dots$ "
                  f"y que no hay uno menor que ${a * b}$. ¿Tiene razón?",
             f"No: ${mcm(a, b)}$ ya es múltiplo de ${a}$ y de ${b}$. El menor múltiplo común es \\ro{{${mcm(a, b)}$}}.")


def div07_c(r):
    a, b = r.choice([(3, 4), (4, 6), (6, 8), (5, 6)])
    return C("M", f"Una micro pasa por el paradero cada ${a}$ minutos y otra cada ${b}$ minutos. Si pasaron juntas a las "
                  f"$8{{:}}00$, ¿a qué horas vuelven a coincidir antes de las $9{{:}}00$?",
             "Múltiplos comunes de " + f"${a}$ y ${b}$ menores que $60$: "
             + RO(", ".join(f"$8{{:}}{k:02d}$" for k in range(mcm(a, b), 60, mcm(a, b)))) + ".")


def div08_e(r):
    a, b = r.choice([(12, 18), (8, 20), (15, 25), (18, 24)])
    q = nom(r)
    return E("M", f"Con la tabla de divisiones sucesivas, {q} obtuvo para ${a}$ y ${b}$: «MCD $={a * b // mcd(a, b)}$ y "
                  f"m.c.m. $={mcd(a, b)}$».",
             f"Intercambió los resultados: \\ro{{MCD $={mcd(a, b)}$}} y \\ro{{m.c.m. $={mcm(a, b)}$}}. "
             f"Comprueba: el MCD no puede ser mayor que ${min(a, b)}$.")


def div08_c(r):
    a, b = r.choice([(24, 36), (30, 45), (40, 60), (28, 42)])
    return C("M", f"Se tienen ${a}$ chocolates y ${b}$ jugos para armar colaciones iguales, sin que sobre nada. "
                  f"¿Cuántas colaciones como máximo? ¿Qué lleva cada una?",
             f"MCD$({a},{b})={mcd(a, b)}$: \\ro{{${mcd(a, b)}$ colaciones}}, cada una con ${a // mcd(a, b)}$ chocolates "
             f"y ${b // mcd(a, b)}$ jugos.")


def div09_e(r):
    a, b = r.choice([(12, 18), (20, 30), (18, 27), (24, 40)])
    q = nom(r)
    return E("A", f"{q} calculó el m.c.m. de ${a}$ y ${b}$ multiplicando: ${a}\\cdot{b}={a * b}$. ¿Es correcto?",
             f"No: ${a * b}$ es múltiplo común, pero no el menor. Con factores primos se toman los comunes y no comunes "
             f"con su mayor exponente: m.c.m. $=" + RO(str(mcm(a, b))) + "$.")


def div09_c(r):
    a, b, c = r.choice([(6, 8, 12), (4, 6, 10), (3, 4, 10), (6, 9, 15)])
    m = mcm(mcm(a, b), c)
    return C("A", f"Tres faros se encienden cada ${a}$, ${b}$ y ${c}$ segundos. Si se encienden juntos, ¿cada cuántos "
                  f"segundos vuelve a pasar? ¿Cuántas veces ocurre en $10$ minutos?",
             f"m.c.m.$({a},{b},{c})={m}$ s: \\ro{{cada ${m}$ segundos}}, \\ro{{${600 // m}$ veces}} en $600$ s.",
             act="problema_no_rutinario")


def div10_e(r):
    a, b = r.choice([(9, 15), (8, 14), (10, 25), (12, 21)])
    q = nom(r)
    return E("M", f"{q} dice que ${a}$ y ${b}$ son primos entre sí porque «ninguno de los dos es primo». ¿Tiene razón?",
             f"No: ser primos entre sí significa que su MCD es $1$. Aquí MCD$({a},{b})={mcd(a, b)}$, así que "
             f"\\ro{{no son primos entre sí}}.")


def div10_d(r):
    k = r.randint(5, 40)
    return D("A", f"¿Son primos entre sí ${k}$ y ${k + 1}$? ¿Y dos números consecutivos cualesquiera? Justifica.",
             "Sí. Un divisor común de dos consecutivos divide a su diferencia, que es $1$: el MCD es $1$, así que "
             "\\ro{dos consecutivos siempre son primos entre sí}.")


def div11_e(r):
    a, b = r.choice([(12, 18), (8, 12), (15, 20)])
    q = nom(r)
    return E("M", f"«Un dentista atiende a un paciente cada ${a}$ días y otro cada ${b}$. ¿En cuántos días coinciden?». "
                  f"{q} respondió: «MCD $={mcd(a, b)}$ días».",
             f"Coincidir en el futuro es un múltiplo común: se usa el m.c.m. Coinciden en \\ro{{${mcm(a, b)}$ días}}.")


def div12_d(r):
    a, b = r.choice([(4, 6), (6, 10), (9, 12)])
    m = mcm(a, b)
    return D("A", f"Encuentra el menor número que al dividirlo por ${a}$ y por ${b}$ deja resto $1$, y que es mayor que $1$.",
             f"Es un múltiplo común más $1$: ${m}+1=" + RO(str(m + 1)) + "$.")


# ================================================================== 7B-NUM-ENT · enteros
def ent01_c(r):
    t1, t2 = -r.randint(2, 9), r.randint(3, 14)
    return C("B", f"En Punta Arenas la mínima fue ${t1}\\,^\\circ$C y la máxima ${t2}\\,^\\circ$C. ¿Cuántos grados subió la temperatura?",
             f"${t2}-({t1})={t2 - t1}$: subió \\ro{{${t2 - t1}\\,^\\circ$C}}.")


def ent01_e(r):
    p = r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} representa «${p}$ pisos bajo el nivel de la calle» con el número $+{p}$.",
             f"Bajo el nivel cero se usa el signo negativo: \\ro{{$-{p}$}}.")


def ent02_e(r):
    a, b = -r.randint(2, 9), -r.randint(10, 20)
    q = nom(r)
    return E("B", f"{q} dice que ${b}>{a}$ porque «${-b}$ es mayor que ${-a}$».",
             f"En la recta, ${b}$ está más a la izquierda que ${a}$: \\ro{{${b}<{a}$}}.")


def ent02_c(r):
    a, b = -r.randint(3, 9), -r.randint(1, 2)
    return C("B", f"Dos congeladores marcan ${a}\\,^\\circ$C y ${b}\\,^\\circ$C. ¿Cuál está más frío?",
             f"${a}<{b}$: el que marca \\ro{{${a}\\,^\\circ$C}}.")


def ent03_e(r):
    a = -r.randint(3, 15)
    q = nom(r)
    return E("B", f"{q} escribió: $|{a}|={a}$.",
             f"El valor absoluto es una distancia, nunca negativa: $|{a}|=" + RO(str(-a)) + "$.")


def ent03_d(r):
    k = r.randint(3, 9)
    return D("M", f"¿Qué números enteros cumplen $|x|<{k}$? ¿Cuántos son?",
             f"Desde ${-(k - 1)}$ hasta ${k - 1}$: \\ro{{${2 * k - 1}$ números}}.")


def ent04_e(r):
    a, b = -r.randint(2, 9), r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} calculó la distancia entre ${a}$ y ${b}$ como ${b}-{-a}={b + a}$.",
             f"Debe restar con el signo: ${b}-({a})={b - a}$. La distancia es \\ro{{${b - a}$}}.")


def ent04_c(r):
    h, p = r.randint(1500, 6000), -r.randint(20, 300)
    return C("M", f"Un avión vuela a ${n(h)}$ m de altura y un submarino está a ${p}$ m. ¿Qué distancia vertical los separa?",
             f"${n(h)}-({p})={n(h - p)}$: \\ro{{${n(h - p)}$ m}}.")


def ent05_e(r):
    a, b = -r.randint(3, 12), -r.randint(3, 12)
    q = nom(r)
    return E("B", f"{q} sumó ${a}+({b})={-(a + b)}$, porque «menos con menos da más».",
             f"Esa regla es de la multiplicación. Al sumar dos negativos se suman los valores absolutos y se mantiene el signo: "
             f"${a}+({b})=" + RO(str(a + b)) + "$.")


def ent05_c(r):
    s, g, a = r.randint(5, 30), r.randint(20, 60), r.randint(5, 40)
    fin = s * 1000 - g * 1000 + a * 1000
    return C("M", f"Una cuenta tiene $\\${n(s * 1000)}$. Se paga una cuenta de $\\${n(g * 1000)}$ y luego se depositan "
                  f"$\\${n(a * 1000)}$. ¿Cuál es el saldo final?",
             f"${n(s * 1000)}-{n(g * 1000)}+{n(a * 1000)}={n(fin)}$: \\ro{{$\\${n(fin)}$}}" + (" (saldo negativo)." if fin < 0 else "."))


def ent06_e(r):
    a, b = r.randint(2, 6), -r.randint(7, 10)
    q = nom(r)
    return E("M", f"Para calcular ${a}+({b})$ en la recta, {q} partió en ${a}$ y avanzó ${-b}$ lugares a la derecha.",
             f"Sumar un negativo es avanzar hacia la izquierda: ${a}+({b})=" + RO(str(a + b)) + "$.")


def ent07_e(r):
    a, b, c = r.randint(2, 9), -r.randint(2, 9), r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} afirma: «Como la adición es conmutativa, ${a}-({b})$ es igual a ${b}-{a}$».",
             f"La sustracción no es conmutativa: ${a}-({b})={a - b}$ y ${b}-{a}={b - a}$. Son \\ro{{distintos}}.")


def ent07_d(r):
    xs = [r.randint(-20, 20) for _ in range(6)]
    xs.append(-sum(xs))
    s = "+".join(par(x) for x in xs).replace("+-", "-")
    return D("M", f"Calcula de la forma más rápida: ${'+'.join(par(x) for x in xs)}$. ¿Qué propiedad usaste?",
             f"Agrupando opuestos y usando conmutatividad y asociatividad, la suma es \\ro{{$0$}}.")


def ent08_e(r):
    a, b = r.randint(2, 9), -r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} resolvió ${a}-({b})={a + b}$.",
             f"Restar un número es sumar su opuesto: ${a}-({b})={a}+{-b}=" + RO(str(a - b)) + "$.")


def ent08_c(r):
    e1, e2 = -r.randint(10, 300), r.randint(100, 500)
    return C("M", f"Un historiador compara un hecho del año ${-e1}$ a.C. (año ${e1}$) con otro del año ${e2}$ d.C. "
                  f"¿Cuántos años pasaron entre ellos? (No existe el año $0$.)",
             f"${e2}-({e1})={e2 - e1}$; sin año $0$: \\ro{{${e2 - e1 - 1}$ años}}.", act="problema_no_rutinario")


def ent09_e(r):
    t1, t2 = -r.randint(2, 8), r.randint(2, 8)
    q = nom(r)
    return E("M", f"La temperatura pasó de ${t1}\\,^\\circ$C a ${t2}\\,^\\circ$C. {q} dice que la variación fue "
                  f"${t2}-{-t1}={t2 + t1}\\,^\\circ$C.",
             f"Variación = final $-$ inicial $={t2}-({t1})=" + RO(f"{t2 - t1}\\,^\\circ\\text{{C}}") + "$.")


def ent10_e(r):
    a, b, c = r.randint(3, 9), r.randint(3, 9), r.randint(3, 9)
    q = nom(r)
    return E("M", f"{q} resolvió ${a}-{b}-{c}={a}-({b - c})={a - b + c}$.",
             f"Se opera de izquierda a derecha: ${a}-{b}-{c}=" + RO(str(a - b - c)) + "$.")


def ent10_c(r):
    v = [r.randint(-9, 9) for _ in range(4)]
    s = sum(v)
    return C("M", f"En un juego, {nom(r)} anota estos puntajes en cuatro rondas: " + ", ".join(f"${x}$" for x in v)
             + ". ¿Cuál es su puntaje total?",
             "$" + "+".join(par(x) for x in v) + "=" + RO(str(s)) + "$")


def ent11_e(r):
    a, b, c = r.randint(5, 15), r.randint(2, 8), r.randint(2, 8)
    q = nom(r)
    return E("M", f"{q} resolvió ${a}-({b}-{c})={a}-{b}-{c}={a - b - c}$.",
             f"Al quitar un paréntesis precedido de $-$ cambian los signos interiores: ${a}-{b}+{c}=" + RO(str(a - b + c)) + "$.")


def ent12_e(r):
    a, b = r.randint(3, 12), -r.randint(3, 12)
    q = nom(r)
    return E("M", f"Para resolver $x+{a}={b}$, {q} escribió $x={b}+{a}={b + a}$.",
             f"Se resta ${a}$ a ambos lados: $x={b}-{a}=" + RO(str(b - a)) + "$.")


def ent12_d(r):
    s = r.randint(-5, 5)
    return D("A", f"Encuentra dos números enteros cuya suma sea ${s}$ y cuya diferencia sea ${s + 2 * r.randint(3, 6)}$.",
             "")  # se rellena en ent12_d2


def ent12_d2(r):
    a, b = r.randint(-9, 9), -r.randint(1, 9)
    return D("A", f"Encuentra dos números enteros cuya suma sea ${a + b}$ y cuya diferencia sea ${a - b}$.",
             f"Si $x+y={a + b}$ y $x-y={a - b}$, sumando: $2x={2 * a}$. Los números son \\ro{{${a}$ y ${b}$}}.")


def ent13_d(r):
    dd = r.randint(2, 4)
    H = r.randint(9, 15) + dd
    u = dd + 2
    k = next(k for k in range(1, 60) if 2 * (k - 1) + u >= H)
    return D("A", f"Un caracol está en el fondo de un pozo de ${H}$ m. Cada día sube ${u}$ m y cada noche resbala ${dd}$ m. "
                  f"¿En qué día sale del pozo?",
             f"Cada día completo avanza $2$ m. Al empezar el día ${k}$ está a ${2 * (k - 1)}$ m y ese día sube ${u}$ m, "
             f"llegando a ${2 * (k - 1) + u}\\ge{H}$: sale el " + RO(f"día ${k}$") + " (no el día $" + str(math.ceil(H / 2)) + "$).",
             hab="Resolver problemas")


# ================================================================== 7B-NUM-FRAC · fracciones
def frac01_e(r):
    a, b = r.randint(1, 4), r.randint(5, 9)
    q = nom(r)
    return E("B", f"Una pizza se cortó en ${b}$ trozos y se comieron ${a}$. {q} dice que se comió $\\dfrac{{{a}}}{{{b - a}}}$ de la pizza.",
             f"El denominador es el total de partes, no las que quedan: se comió " + RO(f"$\\dfrac{{{a}}}{{{b}}}$") + ".")


def frac01_c(r):
    t, a = r.choice([(24, 3), (30, 5), (36, 4), (40, 8)])
    p = r.randint(1, a - 1)
    return C("B", f"En un curso de ${t}$ estudiantes, $\\dfrac{{{p}}}{{{a}}}$ viaja en micro. ¿Cuántos estudiantes son?",
             f"${t}:{a}={t // a}$ y ${t // a}\\cdot{p}={t // a * p}$: \\ro{{${t // a * p}$ estudiantes}}.")


def frac02_e(r):
    a, b, k = r.randint(1, 5), r.randint(6, 9), r.randint(2, 4)
    q = nom(r)
    return E("B", f"Para amplificar $\\dfrac{{{a}}}{{{b}}}$ por ${k}$, {q} escribió $\\dfrac{{{a * k}}}{{{b}}}$.",
             f"Se multiplican numerador y denominador: " + RO(f"$\\dfrac{{{a * k}}}{{{b * k}}}$") + ".")


def frac02_c(r):
    a, b = r.choice([(3, 4), (2, 5), (5, 6), (3, 8)])
    return C("M", f"Una receta usa $\\dfrac{{{a}}}{{{b}}}$ de taza de azúcar, pero la taza de medir tiene marcas cada "
                  f"$\\dfrac{{1}}{{{b * 2}}}$. ¿Hasta qué marca se llena?",
             f"$\\dfrac{{{a}}}{{{b}}}=\\dfrac{{{2 * a}}}{{{2 * b}}}$: hasta la \\ro{{marca ${2 * a}$}}.")


def frac03_e(r):
    a, b = r.choice([(16, 64), (19, 95), (26, 65), (49, 98)])
    q = nom(r)
    mal = {(16, 64): "\\dfrac{1}{4}", (19, 95): "\\dfrac{1}{5}", (26, 65): "\\dfrac{2}{5}", (49, 98): "\\dfrac{4}{8}"}[(a, b)]
    ok = F(a, b)
    return E("M", f"{q} simplificó $\\dfrac{{{a}}}{{{b}}}$ «tachando» la cifra que se repite y obtuvo ${mal}$. ¿Es válido su método?",
             f"No: solo se pueden dividir numerador y denominador por un mismo número. Con MCD$={mcd(a, b)}$: "
             f"$\\dfrac{{{a}}}{{{b}}}=" + RO(fx(ok)) + "$. (Aquí coincide por casualidad o no, pero el método no sirve.)")


def frac03_c(r):
    p, t = r.choice([(12, 18), (15, 25), (24, 36), (20, 32)])
    return C("B", f"Un equipo ganó ${p}$ de sus ${t}$ partidos. Expresa con una fracción irreducible la parte de partidos ganados.",
             f"$\\dfrac{{{p}}}{{{t}}}=" + RO(fx(F(p, t))) + "$")


def frac04_e(r):
    a, b = r.choice([(4, 2), (8, 3), (6, 5)])
    q = nom(r)
    return E("M", f"{q} dice que $\\dfrac{{1}}{{{max(a, b) + 4}}}>\\dfrac{{1}}{{{min(a, b) + 1}}}$ porque ${max(a, b) + 4}>{min(a, b) + 1}$.",
             f"Con igual numerador, mientras mayor es el denominador, más pequeñas son las partes: "
             + RO(f"$\\dfrac{{1}}{{{max(a, b) + 4}}}<\\dfrac{{1}}{{{min(a, b) + 1}}}$") + ".")


def frac04_c(r):
    a, b, c, e = r.choice([(2, 3, 3, 5), (3, 4, 5, 7), (5, 8, 3, 5), (4, 7, 3, 5)])
    g = "primero" if F(a, b) > F(c, e) else "segundo"
    return C("M", f"Dos amigos leen el mismo libro: uno lleva $\\dfrac{{{a}}}{{{b}}}$ y el otro $\\dfrac{{{c}}}{{{e}}}$. ¿Quién lleva más?",
             f"Con denominador ${b * e}$: $\\dfrac{{{a * e}}}{{{b * e}}}$ y $\\dfrac{{{c * b}}}{{{b * e}}}$. Lleva más el \\ro{{{g}}}.")


def frac05_e(r):
    e, a, b = r.randint(1, 4), r.randint(1, 4), r.randint(5, 8)
    if math.gcd(a, b) > 1:
        return None
    q = nom(r)
    return E("M", f"{q} convirtió ${e}\\dfrac{{{a}}}{{{b}}}$ en fracción impropia así: $\\dfrac{{{e * a + b}}}{{{b}}}$.",
             f"Se multiplica el entero por el denominador y se suma el numerador: $\\dfrac{{{e}\\cdot{b}+{a}}}{{{b}}}="
             + RO(f"\\dfrac{{{e * b + a}}}{{{b}}}") + "$.")


def frac05_c(r):
    t, k = r.choice([(3, 4), (2, 3), (5, 8)])
    x = r.randint(9, 20)
    return C("M", f"Para un cumpleaños se compran ${x}$ botellas de bebida de $\\dfrac{{{t}}}{{{k}}}$ L cada una. "
                  f"¿Cuántos litros son en total? Escríbelo como número mixto.",
             f"${x}\\cdot\\dfrac{{{t}}}{{{k}}}=\\dfrac{{{x * t}}}{{{k}}}=" + RO(
                 f"{x * t // k}" + (f"\\dfrac{{{(x * t) % k}}}{{{k}}}" if (x * t) % k else "")) + "$ L")


def frac06_e(r):
    b = r.randint(3, 6)
    a = r.randint(1, b - 1)
    q = nom(r)
    return E("M", f"Para ubicar $\\dfrac{{{a}}}{{{b}}}$ en la recta, {q} dividió la unidad en ${b + 1}$ partes iguales.",
             f"La unidad se divide en tantas partes como indica el denominador: en \\ro{{${b}$ partes}} y se cuentan ${a}$.")


def frac06_d(r):
    a, b = r.choice([(1, 3), (2, 5), (1, 4), (3, 7)])
    return D("A", f"Escribe tres fracciones que estén entre $\\dfrac{{{a}}}{{{b}}}$ y $\\dfrac{{{a + 1}}}{{{b}}}$.",
             f"Amplificando por $4$: entre $\\dfrac{{{4 * a}}}{{{4 * b}}}$ y $\\dfrac{{{4 * a + 4}}}{{{4 * b}}}$ están "
             + RO(f"$\\dfrac{{{4 * a + 1}}}{{{4 * b}}},\\ \\dfrac{{{4 * a + 2}}}{{{4 * b}}},\\ \\dfrac{{{4 * a + 3}}}{{{4 * b}}}$") + ".")


def frac07_e(r):
    a, b, c, e = r.randint(1, 3), r.randint(4, 6), r.randint(1, 3), r.randint(7, 9)
    q = nom(r)
    s = F(a, b) + F(c, e)
    return E("B", f"{q} sumó $\\dfrac{{{a}}}{{{b}}}+\\dfrac{{{c}}}{{{e}}}=\\dfrac{{{a + c}}}{{{b + e}}}$.",
             f"No se suman los denominadores: se iguala el denominador. $\\dfrac{{{a * e}}}{{{b * e}}}+\\dfrac{{{c * b}}}{{{b * e}}}="
             + RO(fx(s)) + "$.")


def frac07_c(r):
    a, b, c, e = r.choice([(1, 4), (1, 3)]) + r.choice([(2, 5), (1, 6), (3, 8)])
    rest = 1 - F(a, b) - F(c, e)
    return C("M", f"{nom(r)} gasta $\\dfrac{{{a}}}{{{b}}}$ de su mesada en transporte y $\\dfrac{{{c}}}{{{e}}}$ en colaciones. "
                  f"¿Qué fracción le queda?",
             f"$1-\\dfrac{{{a}}}{{{b}}}-\\dfrac{{{c}}}{{{e}}}=" + RO(fx(rest)) + "$")


def frac08_e(r):
    a, b, c, e = r.randint(1, 4), r.randint(5, 7), r.randint(1, 4), r.randint(5, 7)
    q = nom(r)
    return E("M", f"{q} multiplicó $\\dfrac{{{a}}}{{{b}}}\\cdot\\dfrac{{{c}}}{{{e}}}$ igualando primero los denominadores y obtuvo "
                  f"$\\dfrac{{{a * e * c * b}}}{{{b * e}}}$.",
             f"En la multiplicación no se igualan denominadores: numerador por numerador y denominador por denominador: "
             + RO(f"$\\dfrac{{{a * c}}}{{{b * e}}}" + (f"={fx(F(a * c, b * e))}" if math.gcd(a * c, b * e) > 1 else "") + "$") + ".")


def frac08_c(r):
    a, b, t = r.choice([(2, 3, 450), (3, 4, 600), (3, 5, 750)])
    c, e = r.choice([(1, 2), (1, 3)])
    x = F(t) * F(a, b) * F(c, e)
    return C("M", f"Un terreno de ${t}$ m$^2$ tiene $\\dfrac{{{a}}}{{{b}}}$ sembrado; de eso, $\\dfrac{{{c}}}{{{e}}}$ son papas. "
                  f"¿Cuántos m$^2$ hay de papas?",
             f"$\\dfrac{{{c}}}{{{e}}}\\cdot\\dfrac{{{a}}}{{{b}}}\\cdot{t}=" + RO(fx(x)) + "$ m$^2$")


def frac09_e(r):
    a, b, c, e = r.randint(1, 5), r.randint(6, 9), r.randint(1, 5), r.randint(6, 9)
    q = nom(r)
    return E("M", f"{q} dividió $\\dfrac{{{a}}}{{{b}}}:\\dfrac{{{c}}}{{{e}}}$ invirtiendo la primera fracción: "
                  f"$\\dfrac{{{b}}}{{{a}}}\\cdot\\dfrac{{{c}}}{{{e}}}$.",
             f"Se invierte el divisor (la segunda): $\\dfrac{{{a}}}{{{b}}}\\cdot\\dfrac{{{e}}}{{{c}}}=" + RO(fx(F(a, b) / F(c, e))) + "$.")


def frac09_c(r):
    t, a, b = r.choice([(3, 1, 4), (6, 3, 4), (2, 1, 5), (5, 1, 3)])
    return C("M", f"¿Cuántos vasos de $\\dfrac{{{a}}}{{{b}}}$ L se llenan con ${t}$ L de jugo?",
             f"${t}:\\dfrac{{{a}}}{{{b}}}={t}\\cdot\\dfrac{{{b}}}{{{a}}}=" + RO(fx(F(t) / F(a, b))) + "$ vasos")


def frac10_e(r):
    a, b = r.choice([(3, 4), (1, 5), (3, 8), (7, 20)])
    q = nom(r)
    return E("B", f"{q} escribió $\\dfrac{{{a}}}{{{b}}}={a}{{,}}{b}$.",
             f"La fracción es una división: ${a}:{b}=" + RO(d(a / b, 3)) + "$.")


def frac10_c(r):
    a, b = r.choice([(1, 4), (3, 4), (2, 5), (1, 8)])
    p = r.randint(2, 9) * 1000
    return C("B", f"Un kilo de pan cuesta $\\${n(p)}$. ¿Cuánto se paga por ${d(a / b, 3)}$ kg? Usa la fracción equivalente.",
             f"${d(a / b, 3)}=\\dfrac{{{a}}}{{{b}}}$: $\\dfrac{{{a}}}{{{b}}}\\cdot{n(p)}=" + RO(f"\\${n(p * a // b)}") + "$")


def frac11_e(r):
    a, b = r.randint(11, 49) / 10, r.randint(101, 499) / 100
    q = nom(r)
    mal = (int(a * 10) + int(round(b * 100))) / 100
    return E("M", f"{q} sumó ${d(a)}+{d(b)}={d(mal)}$, alineando las cifras por la derecha.",
             f"Se alinea la coma: ${d(a, 2)}+{d(b)}=" + RO(d(a + b)) + "$.")


def frac11_c(r):
    p = [r.randint(5, 30) * 100 + r.choice([0, 50]) for _ in range(3)]
    pg = 10000 if sum(p) < 10000 else 20000
    return C("M", f"En el kiosco se compran tres cosas de $\\${n(p[0])}$, $\\${n(p[1])}$ y $\\${n(p[2])}$. "
                  f"Si se paga con $\\${n(pg)}$, ¿cuánto es el vuelto?",
             f"${n(pg)}-{n(sum(p))}=" + RO(f"\\${n(pg - sum(p))}") + "$")


def frac12_e(r):
    a, b, c = r.randint(1, 3), r.randint(2, 5), r.randint(2, 5)
    q = nom(r)
    mal = (F(1, 2) + F(a, b)) * c
    bien = F(1, 2) + F(a, b) * c
    return E("M", f"{q} calculó $\\dfrac{{1}}{{2}}+\\dfrac{{{a}}}{{{b}}}\\cdot{c}$ sumando primero y obtuvo ${fx(mal)}$.",
             f"Primero se multiplica: $\\dfrac{{1}}{{2}}+\\dfrac{{{a * c}}}{{{b}}}=" + RO(fx(bien)) + "$.")


def frac13_d(r):
    a = r.choice([2, 3, 4])
    return D("A", f"{nom(r)} gastó la mitad de su dinero y luego $\\dfrac{{1}}{{{a}}}$ de lo que le quedaba. Le sobran "
                  f"$\\${n(1000 * (a - 1))}$. ¿Cuánto tenía al principio?",
             f"Le queda $\\dfrac{{1}}{{2}}\\cdot\\dfrac{{{a - 1}}}{{{a}}}={fx(F(a - 1, 2 * a))}$ del total, que son "
             f"$\\${n(1000 * (a - 1))}$: tenía " + RO(f"\\${n(2000 * a)}") + ".", hab="Resolver problemas")


# ================================================================== 7B-NUM-PORC · porcentajes
def porc01_e(r):
    p = r.choice([5, 8, 4, 2])
    q = nom(r)
    return E("B", f"{q} dice que $0{{,}}{p}=" + f"{p}\\%$.",
             f"$0{{,}}{p}=\\dfrac{{{p * 10}}}{{100}}=" + RO(f"{p * 10}\\%") + f"$; el ${p}\\%$ es $0{{,}}0{p}$.")


def porc02_c(r):
    a, b = r.choice([(3, 4), (2, 5), (7, 10), (1, 8)])
    return C("B", f"En una encuesta, $\\dfrac{{{a}}}{{{b}}}$ de los vecinos quiere una plaza nueva. ¿Qué porcentaje es?",
             f"$\\dfrac{{{a}}}{{{b}}}={d(a / b, 3)}=" + RO(f"{d(100 * a / b, 1)}\\%") + "$")


def porc02_e(r):
    p = r.choice([25, 40, 75, 60])
    q = nom(r)
    return E("B", f"{q} escribió ${p}\\%=\\dfrac{{1}}{{{p}}}$.",
             f"${p}\\%$ significa ${p}$ de cada $100$: $\\dfrac{{{p}}}{{100}}=" + RO(fx(F(p, 100))) + "$.")


def porc03_e(r):
    t = r.randint(3, 19) * 20
    q = nom(r)
    return E("B", f"Para calcular el $25\\%$ de ${t}$, {q} dividió ${t}$ por $25$.",
             f"El $25\\%$ es la cuarta parte: ${t}:4=" + RO(str(t // 4)) + "$.")


def porc03_c(r):
    pr = r.randint(4, 30) * 1000
    return C("B", f"Unas zapatillas de $\\${n(pr)}$ tienen $50\\%$ de descuento y una polera de $\\${n(pr // 2)}$ tiene "
                  f"$25\\%$. ¿En cuál se ahorra más dinero?",
             f"Zapatillas: $\\${n(pr // 2)}$; polera: $\\${n(pr // 8)}$. Se ahorra más en las \\ro{{zapatillas}}.")


def porc04_d(r):
    t = r.randint(2, 9) * 40
    return D("M", f"Calcula mentalmente el $35\\%$ de ${t}$ usando el $10\\%$ y el $5\\%$. Explica tus pasos.",
             f"$10\\%={t // 10}$, $30\\%={3 * t // 10}$, $5\\%={d(t / 20)}$; $35\\%=" + RO(d(0.35 * t)) + "$.")


def porc04_e(r):
    t = r.randint(2, 9) * 100
    q = nom(r)
    return E("B", f"{q} calcula mentalmente el $1\\%$ de ${t}$ y dice que es ${t // 10}$.",
             f"El $1\\%$ es dividir por $100$: " + RO(str(t // 100)) + f"; ${t // 10}$ es el $10\\%$.")


def porc05_c(r):
    s = r.randint(40, 90) * 10000
    p = r.choice([7, 10, 12, 13])
    return C("M", f"Una persona gana $\\${n(s)}$ al mes y ahorra el ${p}\\%$. ¿Cuánto ahorra en un año?",
             f"${p}\\%$ de ${n(s)}={n(s * p // 100)}$; en $12$ meses: " + RO(f"\\${n(12 * s * p // 100)}") + ".")


def porc06_e(r):
    p, t = r.choice([(20, 45), (30, 70), (40, 90)])
    q = nom(r)
    return E("M", f"Para el ${p}\\%$ de ${t}$, {q} planteó $\\dfrac{{{p}}}{{100}}=\\dfrac{{{t}}}{{x}}$.",
             f"La parte va con ${p}$ y el total con $100$: $\\dfrac{{{p}}}{{100}}=\\dfrac{{x}}{{{t}}}$, $x=" + RO(d(p * t / 100)) + "$.")


def porc07_e(r):
    a, t = r.choice([(12, 40), (9, 30), (18, 60), (21, 35)])
    q = nom(r)
    return E("M", f"De ${t}$ estudiantes, ${a}$ juegan fútbol. {q} dice que es el $\\dfrac{{{t}}}{{{a}}}\\cdot100\\%$.",
             f"Es parte sobre total: $\\dfrac{{{a}}}{{{t}}}\\cdot100=" + RO(f"{d(100 * a / t, 1)}\\%") + "$.")


def porc07_c(r):
    a, t = r.choice([(3, 25), (6, 40), (9, 60), (14, 56)])
    return C("M", f"En una prueba de ${t}$ preguntas, {nom(r)} respondió mal ${a}$. ¿Qué porcentaje respondió bien?",
             f"Bien: ${t - a}$; $\\dfrac{{{t - a}}}{{{t}}}\\cdot100=" + RO(f"{d(100 * (t - a) / t, 1)}\\%") + "$")


def porc08_e(r):
    p, parte = r.choice([(20, 30), (25, 40), (40, 60)])
    q = nom(r)
    return E("M", f"«El ${p}\\%$ de un número es ${parte}$». {q} respondió que el número es ${d(p * parte / 100)}$.",
             f"Calculó el ${p}\\%$ de ${parte}$. El total es ${parte}:{d(p / 100)}=" + RO(str(parte * 100 // p)) + "$.")


def porc08_c(r):
    p, x = r.choice([(15, 6), (20, 9), (12, 3), (8, 4)])
    t = x * 100 // p
    return C("M", f"En un liceo, ${x * 10}$ estudiantes son el ${p}\\%$ del total. ¿Cuántos estudiantes tiene el liceo?",
             f"${x * 10}:{d(p / 100)}=" + RO(n(x * 1000 // p)) + "$") if (x * 1000) % p == 0 else None


def porc09_e(r):
    t = r.randint(2, 9) * 10
    q = nom(r)
    return E("M", f"{q} dice que el $150\\%$ de ${t}$ no existe, «porque no se puede tener más del todo».",
             f"Sí existe: es más que el total, $1{{,}}5\\cdot{t}=" + RO(str(t * 3 // 2)) + "$.")


def porc10_e(r):
    a, ta, b, tb = r.choice([(18, 30, 30, 60), (12, 20, 21, 42), (9, 15, 16, 40)])
    q = nom(r)
    return E("M", f"El curso A tiene ${a}$ de ${ta}$ aprobados y el B ${b}$ de ${tb}$. {q} dice que «el B tiene más aprobados, en proporción».",
             f"A: ${d(100 * a / ta, 1)}\\%$; B: ${d(100 * b / tb, 1)}\\%$. En proporción le va mejor al " + RO("curso A") + ".")


def porc11_c(r):
    p = r.choice([10, 20, 25, 30, 40])
    t = r.randint(4, 12) * 20
    return C("M", f"En un gráfico circular sobre ${t}$ personas, el sector «bicicleta» mide ${360 * p // 100}^\\circ$. "
                  f"¿Cuántas personas usan bicicleta?",
             f"${360 * p // 100}^\\circ$ son el ${p}\\%$ de $360^\\circ$: ${p}\\%$ de ${t}=" + RO(str(t * p // 100)) + "$.")


def porc12_e(r):
    pr = r.randint(10, 40) * 1000
    p = r.choice([10, 20, 30])
    q = nom(r)
    return E("A", f"Un producto de $\\${n(pr)}$ sube un ${p}\\%$ y luego baja un ${p}\\%$. {q} dice que vuelve a costar $\\${n(pr)}$.",
             f"Sube a ${n(pr * (100 + p) // 100)}$ y baja el ${p}\\%$ de ese valor: " + RO(f"\\${n(pr * (100 + p) * (100 - p) // 10000)}") + ".")


def porc12_c(r):
    pr = r.randint(10, 60) * 1000
    p = r.choice([15, 20, 30, 35])
    return C("M", f"Un polerón cuesta $\\${n(pr)}$ y tiene ${p}\\%$ de descuento. ¿Cuánto se paga?",
             f"Se paga el ${100 - p}\\%$: ${d((100 - p) / 100)}\\cdot{n(pr)}=" + RO(f"\\${n(pr * (100 - p) // 100)}") + "$")


def porc13_d(r):
    p = r.choice([10, 20, 25])
    return D("A", f"Un precio baja un ${p}\\%$. ¿En qué porcentaje debe subir después para volver al precio original?",
             f"Queda el ${100 - p}\\%$; hay que multiplicar por $\\dfrac{{100}}{{{100 - p}}}$: subir un "
             + RO(f"{d(100 * p / (100 - p), 1)}\\%") + ".", hab="Resolver problemas")


# ================================================================== 7B-NUM-POT · potencias de base 10
def pot01_e(r):
    b, e = r.randint(2, 6), r.randint(3, 5)
    q = nom(r)
    return E("B", f"{q} calculó ${b}^{e}={b * e}$.",
             "La potencia es multiplicación repetida: $" + "\\cdot".join([str(b)] * e) + "=" + RO(n(b ** e)) + "$.")


def pot02_c(r):
    e = r.randint(4, 8)
    return C("B", f"Un servidor guarda $10^{e}$ archivos. Escribe el número sin potencia y léelo en palabras.",
             f"$10^{e}=" + RO(n(10 ** e)) + "$ (un uno seguido de " + f"${e}$ ceros).")


def pot03_e(r):
    b = r.randint(2, 12)
    q = nom(r)
    return E("B", f"{q} escribió ${b}^0=0$.", "Toda potencia de base distinta de cero y exponente cero vale $1$: "
             f"${b}^0=" + RO("1") + "$.")


def pot04_e(r):
    x = r.randint(10000, 99999)
    c = str(x)[1]
    q = nom(r)
    return E("M", f"En ${n(x)}$, {q} dice que la cifra ${c}$ vale ${c}\\cdot10^4$.",
             f"Está en las unidades de mil: vale ${c}\\cdot10^3=" + RO(n(int(c) * 1000)) + "$.")


def pot05_e(r):
    a, b, c = r.randint(1, 9), r.randint(1, 9), r.randint(1, 9)
    x = a * 10000 + b * 100 + c
    q = nom(r)
    return E("M", f"{q} descompuso ${n(x)}={a}\\cdot10^4+{b}\\cdot10^3+{c}$.",
             f"La cifra ${b}$ está en las centenas: ${n(x)}=" + RO(f"{a}\\cdot10^4+{b}\\cdot10^2+{c}\\cdot10^0") + "$.")


def pot06_c(r):
    a, b = r.randint(2, 9), r.randint(1, 9)
    return C("M", f"Un estadio tiene ${a}\\cdot10^4+{b}\\cdot10^3$ asientos. ¿Cuántos asientos son?",
             f"${n(a * 10000)}+{n(b * 1000)}=" + RO(n(a * 10000 + b * 1000)) + "$ asientos")


def pot07_e(r):
    x, e = r.randint(11, 99) / 10, r.randint(2, 3)
    q = nom(r)
    return E("M", f"{q} multiplicó ${d(x)}\\cdot10^{e}$ agregando ${e}$ ceros: ${d(x)}" + "0" * e + "$.",
             f"Se corre la coma ${e}$ lugares a la derecha: " + RO(d(x * 10 ** e)) + ".")


def pot08_e(r):
    x, e = r.randint(120, 980), r.randint(2, 3)
    q = nom(r)
    return E("M", f"{q} dividió ${x}:10^{e}$ y obtuvo ${n(x * 10 ** e)}$.",
             f"Dividir por $10^{e}$ corre la coma ${e}$ lugares a la izquierda: " + RO(d(x / 10 ** e, 3)) + ".")


def pot08_c(r):
    t = r.randint(120, 980) * 10
    return C("B", f"Se reparten $\\${n(t * 100)}$ en partes iguales entre $100$ personas. ¿Cuánto recibe cada una?",
             f"${n(t * 100)}:10^2=" + RO(f"\\${n(t)}") + "$")


def pot09_e(r):
    a, b = r.randint(2, 6), r.randint(2, 6)
    q = nom(r)
    return E("M", f"{q} calculó $10^{a}\\cdot10^{b}=10^{{{a * b}}}$.",
             f"Al multiplicar potencias de igual base se suman los exponentes: " + RO(f"$10^{{{a + b}}}$") + ".")


def pot10_e(r):
    m, e = r.randint(11, 99), r.randint(3, 6)
    q = nom(r)
    return E("M", f"{q} escribió ${n(m * 10 ** e)}$ en notación científica como ${m}\\cdot10^{e}$.",
             f"La mantisa debe estar entre $1$ y $10$: " + RO(f"${d(m / 10)}\\cdot10^{{{e + 1}}}$") + ".")


def pot10_c(r):
    a = r.choice([("la distancia de la Tierra al Sol", 150000000, "km"), ("la población de Chile", 19700000, "personas"),
                  ("el diámetro de la Tierra", 12700, "km")])
    m = a[1] / 10 ** (len(str(a[1])) - 1)
    return C("B", f"Escribe {a[0]}, unos ${n(a[1])}$ {a[2]}, en notación científica.",
             RO(f"${d(m, 2)}\\cdot10^{{{len(str(a[1])) - 1}}}$") + f" {a[2]}.")


def pot11_e(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    e1 = r.randint(4, 6)
    e2 = e1 + r.randint(1, 3)
    if a <= b:
        return None
    q = nom(r)
    return E("M", f"{q} dice que ${a}\\cdot10^{e1}>{b}\\cdot10^{e2}$ porque ${a}>{b}$.",
             f"Primero se comparan los exponentes: $10^{e2}>10^{e1}$, así que " + RO(f"${b}\\cdot10^{e2}$ es mayor") + ".")


def pot12_d(r):
    e = r.randint(6, 9)
    return D("A", f"Si una hoja de papel mide $0{{,}}1$ mm de grosor, ¿cuántas hojas forman una pila de $10^{e}$ mm? "
                  f"Escribe el resultado en notación científica.",
             f"$10^{e}:10^{{-1}}=10^{{{e + 1}}}$: " + RO(f"$1\\cdot10^{{{e + 1}}}$ hojas") + ".", hab="Resolver problemas")


# ================================================================== 7B-ALG-EXPR · expresiones algebraicas
def expr01_e(r):
    a = r.randint(2, 9)
    q = nom(r)
    return E("B", f"{q} dice que en el término $-{a}x^2$ el coeficiente es ${a}$ y el grado es ${a}$.",
             f"El coeficiente incluye el signo y el grado es el exponente: coeficiente \\ro{{$-{a}$}}, grado \\ro{{$2$}}.")


def expr02_e(r):
    k = r.randint(2, 6)
    q = nom(r)
    return E("B", f"{q} tradujo «el doble de la suma de un número y ${k}$» como $2x+{k}$.",
             f"Primero se suma y después se duplica: " + RO(f"$2(x+{k})$") + f". La expresión $2x+{k}$ es «el doble de un número, más ${k}$».")


def expr02_c(r):
    p, f = r.randint(3, 9) * 100, r.randint(5, 15) * 100
    return C("M", f"Un taxi cobra $\\${n(f)}$ por bajada de bandera y $\\${n(p)}$ por cada $200$ m. Escribe una expresión "
                  f"para el costo de un viaje de $x$ tramos de $200$ m y calcula el de $10$ tramos.",
             f"Costo $={n(f)}+{n(p)}x$; con $x=10$: " + RO(f"\\${n(f + 10 * p)}") + ".", hab="Modelar")


def expr03_e(r):
    a, b = r.randint(2, 6), r.randint(2, 5)
    q = nom(r)
    return E("M", f"{q} dice que $x^{a}y^{b}$ tiene grado ${max(a, b)}$.",
             f"El grado de un término es la suma de los exponentes: ${a}+{b}=" + RO(str(a + b)) + "$.")


def expr04_e(r):
    x = -r.randint(2, 5)
    q = nom(r)
    return E("M", f"Para valorizar $x^2$ con $x={x}$, {q} escribió ${x}^2={-x * x}$.",
             f"Hay que usar paréntesis: $({x})^2=" + RO(str(x * x)) + "$.")


def expr04_c(r):
    t = r.randint(15, 35)
    return C("M", f"La fórmula $F=1{{,}}8C+32$ convierte grados Celsius a Fahrenheit. ¿Cuántos grados Fahrenheit son ${t}\\,^\\circ$C?",
             f"$F=1{{,}}8\\cdot{t}+32=" + RO(d(1.8 * t + 32, 1)) + "\\,^\\circ$F")


def expr05_e(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    q = nom(r)
    return E("B", f"{q} redujo ${a}x+{b}x={a + b}x^2$.",
             f"Al sumar términos semejantes solo se suman los coeficientes: " + RO(f"${a + b}x$") + ".")


def expr05_d(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    return D("M", f"Un rectángulo mide ${a}x$ de largo y ${b}x$ de ancho. Escribe su perímetro reducido y explica por qué "
                  f"no se puede sumar el perímetro con el área.",
             f"Perímetro: $2({a}x+{b}x)=" + RO(f"{2 * (a + b)}x") + f"$. El área es ${a * b}x^2$: no es término semejante a $x$.")


def expr06_e(r):
    a, b, c = r.randint(2, 6), r.randint(2, 6), r.randint(2, 6)
    q = nom(r)
    if a == b:
        return None
    co = {1: "", -1: "-"}.get(a - b, str(a - b))
    return E("M", f"{q} redujo ${a}x-({b}x-{c})={a}x-{b}x-{c}={co}x-{c}$.",
             f"El signo $-$ delante del paréntesis cambia todos los signos: ${a}x-{b}x+{c}=" + RO(f"{a - b}x+{c}".replace("1x", "x") if a - b != 1 else f"x+{c}") + "$.")


def expr07_d(r):
    k = r.randint(2, 5)
    return D("A", f"Piensa un número, súmale ${k}$, multiplica por $2$, resta $2\\cdot{k}$ y divide por $2$. ¿Qué obtienes "
                  f"siempre? Demuéstralo con álgebra.",
             f"$\\dfrac{{2(x+{k})-{2 * k}}}{{2}}=\\dfrac{{2x}}{{2}}=x$: \\ro{{siempre el número pensado}}.", hab="Modelar")


# ================================================================== 7B-ALG-PROP · razones y proporciones
def prop01_e(r):
    a, b = r.randint(8, 20), r.randint(8, 20)
    q = nom(r)
    return E("B", f"En un curso hay ${a}$ niñas y ${b}$ niños. {q} dice que la razón entre niñas y niños es ${b}:{a}$.",
             f"Se respeta el orden de la pregunta: niñas a niños es " + RO(f"${a}:{b}$" + (f"$={a // mcd(a, b)}:{b // mcd(a, b)}$" if mcd(a, b) > 1 else "")) + ".")


def prop01_c(r):
    a, b = r.choice([(2, 3), (1, 4), (3, 5)])
    t = (a + b) * r.randint(3, 8)
    return C("M", f"Para hacer jugo se mezcla concentrado y agua en razón ${a}:{b}$. ¿Cuánto concentrado se necesita para "
                  f"${t}$ vasos de jugo?",
             f"${t}$ vasos en ${a + b}$ partes: cada parte ${t // (a + b)}$. Concentrado: " + RO(f"${a * t // (a + b)}$ vasos") + ".")


def prop02_e(r):
    a, b, c = r.randint(2, 6), r.randint(3, 9), r.randint(4, 12)
    if a == b or c == b:
        return None
    q = nom(r)
    return E("M", f"Para resolver $\\dfrac{{{a}}}{{{b}}}=\\dfrac{{x}}{{{c}}}$, {q} hizo $x={a}\\cdot{b}:{c}$.",
             f"Producto cruzado: $x\\cdot{b}={a}\\cdot{c}$, $x=" + RO(fx(F(a * c, b))) + "$.")


def prop03_d(r):
    a, b = r.randint(2, 5), r.randint(2, 5)
    k = r.randint(2, 6)
    return D("A", f"Si $\\dfrac{{x}}{{y}}=\\dfrac{{{a}}}{{{b}}}$ y $x+y={(a + b) * k}$, encuentra $x$ e $y$ usando una propiedad de las proporciones.",
             f"$\\dfrac{{x+y}}{{y}}=\\dfrac{{{a + b}}}{{{b}}}$, así $y={b * k}$ y $x=" + RO(f"{a * k}") + f"$, $y=" + RO(f"{b * k}") + "$.")


def prop04_c(r):
    a, b, c = r.choice([(2, 3, 5), (1, 2, 3), (3, 4, 5)])
    t = (a + b + c) * r.randint(2, 9) * 1000
    return C("M", f"Tres hermanos se reparten $\\${n(t)}$ en razón ${a}:{b}:{c}$. ¿Cuánto recibe cada uno?",
             f"Cada parte vale ${n(t // (a + b + c))}$: " + RO(f"\\${n(a * t // (a + b + c))},\\ \\${n(b * t // (a + b + c))},\\ \\${n(c * t // (a + b + c))}") + ".")


def prop05_e(r):
    a, p = r.randint(2, 5), r.randint(2, 4) * 500
    b = a * r.randint(2, 3)
    q = nom(r)
    return E("M", f"Si ${a}$ kg de manzanas cuestan $\\${n(a * p)}$, {q} dice que ${b}$ kg cuestan $\\${n(a * p + (b - a) * 100)}$, "
                  f"«porque se suma lo mismo».",
             f"Es proporcionalidad directa: se multiplica. ${b}$ kg cuestan " + RO(f"\\${n(b * p)}") + ".")


def prop05_c(r):
    k = r.randint(55, 90)
    h = r.choice([2, 3, 4])
    return C("M", f"Un bus recorre ${k}$ km por hora a velocidad constante. ¿Cuántos km recorre en ${h}$ horas y media?",
             f"${k}\\cdot{h}{{,}}5=" + RO(d(k * (h + 0.5), 1)) + "$ km")


def prop06_e(r):
    p, dd = r.choice([(3, 12), (4, 15), (6, 10)])
    p2 = p * 2
    q = nom(r)
    return E("M", f"${p}$ pintores pintan una casa en ${dd}$ días. {q} dice que ${p2}$ pintores tardan ${dd * 2}$ días.",
             f"Es proporcionalidad inversa: más pintores, menos días. ${p}\\cdot{dd}={p2}\\cdot x$, $x=" + RO(d(dd / 2, 1)) + "$ días.")


def prop06_c(r):
    v, t = r.choice([(60, 3), (80, 3), (90, 2), (50, 4)])
    v2 = r.choice([x for x in (40, 60, 80, 100, 120) if (v * t * 60) % x == 0 and x != v])
    return C("M", f"Un viaje dura ${t}$ horas a ${v}$ km/h. ¿Cuánto dura a ${v2}$ km/h?",
             f"Inversa: ${v}\\cdot{t}={v2}\\cdot x$, $x=" + RO(d(v * t / v2, 2)) + "$ horas")


def prop07_d(r):
    g, dd = r.choice([(4, 6), (6, 8), (5, 12)])
    return D("A", f"${g}$ gallinas ponen ${g}$ huevos en ${dd}$ días. ¿Cuántos huevos ponen ${2 * g}$ gallinas en ${dd // 2}$ días?",
             f"Doble de gallinas duplica y mitad de días reduce a la mitad: \\ro{{${g}$ huevos}}.", hab="Resolver problemas")


# ================================================================== 7B-EST · tablas, tendencia y probabilidad
def tabl01_e(r):
    v = r.choice(["el número de hermanos", "la cantidad de goles en un partido"])
    q = nom(r)
    return E("B", f"{q} dice que {v} es una variable cualitativa porque «se pregunta en una encuesta».",
             "Toma valores numéricos que se cuentan: es \\ro{cuantitativa discreta}.")


def tabl01_c(r):
    t, m = r.choice([(800, 80), (1200, 60), (950, 50)])
    return C("B", f"Para saber el deporte favorito de los ${n(t)}$ estudiantes de un liceo se encuesta a ${m}$. Indica la población, "
                  f"la muestra y el tamaño de la muestra.",
             f"Población: \\ro{{los ${n(t)}$ estudiantes}}; muestra: \\ro{{los ${m}$ encuestados}}; tamaño \\ro{{${m}$}}.")


def tabl03_e(r):
    fs = [r.randint(2, 9) for _ in range(4)]
    tot = sum(fs)
    q = nom(r)
    return E("M", f"En una tabla con frecuencias ${', '.join(map(str, fs))}$, {q} calculó la frecuencia relativa del primer "
                  f"dato como $\\dfrac{{{fs[0]}}}{{4}}$.",
             f"Se divide por el total de datos, ${tot}$: $\\dfrac{{{fs[0]}}}{{{tot}}}" + (f"=" + RO(fx(F(fs[0], tot))) if True else "") + "$.")


def tabl04_e(r):
    fs = [r.randint(2, 9) for _ in range(4)]
    q = nom(r)
    mal = [fs[0], fs[0] + fs[1], fs[1] + fs[2], fs[2] + fs[3]]
    ok = [sum(fs[:k + 1]) for k in range(4)]
    return E("M", f"Frecuencias: ${', '.join(map(str, fs))}$. {q} escribió como acumuladas ${', '.join(map(str, mal))}$.",
             f"Se acumula todo lo anterior: " + RO(f"${', '.join(map(str, ok))}$") + "; la última debe ser el total.")


def tabl05_e(r):
    a, b = r.randint(10, 20), r.randint(21, 30)
    q = nom(r)
    return E("M", f"En un gráfico de barras el eje vertical empieza en ${a - 5}$. La barra A llega a ${a}$ y la B a ${b}$. "
                  f"{q} dice que B es «muchas veces» A porque su barra es mucho más alta.",
             f"El eje no parte en $0$ y exagera la diferencia: ${b}:{a}\\approx" + RO(d(b / a, 1)) + "$ veces.")


def tabl06_c(r):
    t = r.randint(3, 9) * 40
    p = r.choice([10, 15, 20, 25, 30, 35])
    return C("M", f"En una encuesta a ${t}$ personas, el ${p}\\%$ prefiere el té. ¿Cuántos grados mide ese sector del gráfico circular?",
             f"${p}\\%$ de $360^\\circ=" + RO(f"{d(3.6 * p, 1)}^\\circ") + "$")


def tabl07_e(r):
    q = nom(r)
    return E("M", f"{q} dibujó un histograma dejando espacios entre las barras, como en un gráfico de barras.",
             "En el histograma los intervalos son continuos: las barras van \\ro{pegadas}, sin espacios.")


def tabl08_c(r):
    v = [r.randint(10, 40) for _ in range(5)]
    m = ["lunes", "martes", "miércoles", "jueves", "viernes"]
    i = max(range(4), key=lambda k: v[k + 1] - v[k])
    return C("M", f"Las ventas de un kiosco (en miles de pesos) fueron: " + ", ".join(f"{m[k]} ${v[k]}$" for k in range(5))
             + ". Si se hace un gráfico de líneas, ¿entre qué días sube más?",
             f"Entre el \\ro{{{m[i]} y el {m[i + 1]}}} (aumento de ${v[i + 1] - v[i]}$ mil).")


def mtc01_e(r):
    xs = [r.randint(3, 9) for _ in range(5)]
    q = nom(r)
    return E("B", f"Para la media de ${', '.join(map(str, xs))}$, {q} sumó ${sum(xs)}$ y dividió por $10$.",
             f"Se divide por la cantidad de datos, $5$: ${sum(xs)}:5=" + RO(d(sum(xs) / 5, 1)) + "$.")


def mtc01_c(r):
    ns = [r.randint(40, 65) / 10 for _ in range(3)]
    need = round(5.0 * 4 - sum(ns), 1)
    if need > 7 or need < 1:
        return None
    nt = lambda x: f"{x:.1f}".replace(".", "{,}")
    return C("M", f"{nom(r)} tiene notas ${',\\ '.join(nt(x) for x in ns)}$. ¿Qué nota necesita en la cuarta prueba para tener promedio $5{{,}}0$?",
             f"Las cuatro deben sumar $20$: $20-{nt(sum(ns))}=" + RO(nt(need)) + "$.", act="problema_no_rutinario")


def mtc02_e(r):
    xs = r.sample(range(1, 30), 6)
    q = nom(r)
    s = sorted(xs)
    return E("M", f"Para la mediana de ${', '.join(map(str, xs))}$, {q} tomó los dos datos del centro sin ordenar: ${xs[2]}$ y ${xs[3]}$.",
             f"Primero se ordenan: ${', '.join(map(str, s))}$. Mediana $=\\dfrac{{{s[2]}+{s[3]}}}{{2}}=" + RO(d((s[2] + s[3]) / 2, 1)) + "$.")


def mtc03_e(r):
    m = r.randint(2, 6)
    xs = [m, m, m, r.randint(7, 9), r.randint(7, 9) + 3]
    q = nom(r)
    return E("B", f"En los datos ${', '.join(map(str, xs))}$, {q} dice que la moda es $3$ «porque se repite $3$ veces».",
             f"La moda es el dato que más se repite, no las veces: moda $=" + RO(str(m)) + "$.")


def mtc04_e(r):
    xs = [r.randint(5, 40) for _ in range(6)]
    q = nom(r)
    return E("B", f"{q} calculó el rango de ${', '.join(map(str, xs))}$ restando el último dato menos el primero.",
             f"Rango = mayor $-$ menor $={max(xs)}-{min(xs)}=" + RO(str(max(xs) - min(xs))) + "$.")


def mtc05_e(r):
    vs = [1, 2, 3, 4]
    fs = [r.randint(2, 8) for _ in vs]
    q = nom(r)
    m = F(sum(v * f for v, f in zip(vs, fs)), sum(fs))
    return E("A", f"Una tabla muestra el número de mascotas ($1$ a $4$) con frecuencias ${', '.join(map(str, fs))}$. {q} "
                  f"calculó la media como $\\dfrac{{1+2+3+4}}{{4}}=2{{,}}5$.",
             f"Hay que ponderar por las frecuencias: $\\dfrac{{{sum(v * f for v, f in zip(vs, fs))}}}{{{sum(fs)}}}\\approx" + RO(d(float(m), 2)) + "$.")


def prob01_e(r):
    q = nom(r)
    return E("B", f"{q} dice que el espacio muestral de lanzar dos monedas es $\\{{CC,\\ CS,\\ SS\\}}$.",
             "Falta distinguir el orden: $\\Omega=" + RO("\\{CC,\\ CS,\\ SC,\\ SS\\}") + "$, con $4$ resultados.")


def prob02_c(r):
    t = r.randint(4, 10) * 10
    c = r.randint(t // 3, 2 * t // 3)
    return C("B", f"Se lanzó una chinche ${t}$ veces y cayó con la punta hacia arriba ${c}$ veces. Estima la probabilidad de "
                  f"que caiga con la punta hacia arriba.",
             f"Frecuencia relativa: $\\dfrac{{{c}}}{{{t}}}=" + RO(fx(F(c, t))) + f"\\approx{d(c / t, 2)}$")


def prob03_e(r):
    a, b = r.randint(2, 6), r.randint(3, 8)
    if a == b:
        return None
    q = nom(r)
    return E("B", f"Una bolsa tiene ${a}$ bolitas rojas y ${b}$ azules. {q} dice que $P(\\text{{roja}})=\\dfrac{{{a}}}{{{b}}}$.",
             "Dividió los casos favorables por los desfavorables; se divide por el total de casos: "
             f"$P(\\text{{roja}})=" + RO(fx(F(a, a + b))) + "$.")


def prob03_d(r):
    a = r.randint(2, 6)
    return D("A", f"Una bolsa tiene ${a}$ bolitas rojas. ¿Cuántas azules hay que agregar para que la probabilidad de sacar roja sea $\\dfrac{{1}}{{3}}$?",
             f"Las rojas deben ser un tercio del total: total ${3 * a}$, hay que agregar " + RO(f"${2 * a}$ azules") + ".")


def prob04_e(r):
    a, b = r.choice([(1, 4), (3, 5), (2, 8)])
    q = nom(r)
    return E("B", f"{q} expresa la probabilidad $\\dfrac{{{a}}}{{{b}}}$ como ${a}{b}\\%$.",
             f"$\\dfrac{{{a}}}{{{b}}}={d(a / b, 3)}=" + RO(f"{d(100 * a / b, 1)}\\%") + "$.")


def prob05_c(r):
    a, b = r.choice([(2, 3), (3, 2), (3, 4), (2, 4)])
    return C("M", f"Un menú tiene ${a}$ platos de fondo y ${b}$ postres. Con un diagrama de árbol, ¿cuántos almuerzos "
                  f"distintos se pueden armar con un fondo y un postre?",
             f"Cada fondo se combina con ${b}$ postres: ${a}\\cdot{b}=" + RO(f"{a * b}") + "$ almuerzos.")


def prob06_e(r):
    q = nom(r)
    return E("M", f"Al lanzar una moneda $10$ veces salió cara $7$ veces. {q} concluye que $P(\\text{{cara}})=\\dfrac{{7}}{{10}}$ "
                  f"y que la moneda está cargada.",
             "Con pocos lanzamientos la frecuencia relativa varía mucho; la probabilidad teórica sigue siendo $\\dfrac12$. "
             "\\ro{No se puede concluir} que está cargada.")


def prob07_d(r):
    return D("A", "Se lanzan dos dados y se suman los puntos. ¿Qué suma es la más probable? ¿Por qué no son todas igual de probables?",
             "La suma $7$ tiene $6$ casos de $36$: \\ro{$7$}; las sumas extremas ($2$ y $12$) tienen solo $1$ caso.")


# ================================================================== 7B-GEO · geometría (sin figura)
def ang03_e(r):
    a, b = r.randint(20, 50), r.randint(35, 55)
    c, e = r.randint(10, 40), r.randint(30, 55)
    q = nom(r)
    mm = b + e
    return E("M", f"{q} sumó ${a}^\\circ{b}'+{c}^\\circ{e}'={a + c}^\\circ{mm}'$.",
             f"$60'=1^\\circ$: ${a + c}^\\circ{mm}'=" + RO(f"{a + c + mm // 60}^\\circ{mm % 60}'") + "$.")


def ang06_e(r):
    a = r.randint(20, 70)
    q = nom(r)
    return E("B", f"{q} dice que el complemento de ${a}^\\circ$ es ${180 - a}^\\circ$.",
             f"Eso es el suplemento. El complemento suma $90^\\circ$: " + RO(f"${90 - a}^\\circ$") + ".")


def ang06_d(r):
    k = r.randint(2, 4)
    x = F(180, k + 1)
    return D("A", f"El suplemento de un ángulo es ${k}$ veces el ángulo. ¿Cuánto mide el ángulo y cuánto su complemento?",
             f"$x+{k}x=180$: $x=" + RO(f"{d(float(x), 1)}^\\circ") + "$; complemento $" + RO(f"{d(90 - float(x), 1)}^\\circ") + "$.")


def ang08_e(r):
    k = r.choice([5, 6, 8, 10])
    q = nom(r)
    return E("M", f"{q} calculó la suma de los ángulos interiores de un polígono de ${k}$ lados como $180^\\circ\\cdot{k}$.",
             f"Se usa $180^\\circ(n-2)$: $180^\\circ\\cdot{k - 2}=" + RO(f"{n(180 * (k - 2))}^\\circ") + "$.")


def area02_e(r):
    a, b = r.randint(4, 12), r.randint(3, 9)
    q = nom(r)
    return E("B", f"{q} calculó el perímetro de un rectángulo de ${a}$ cm por ${b}$ cm así: ${a}+{b}={a + b}$ cm.",
             f"Se suman los cuatro lados: $2\\cdot({a}+{b})=" + RO(f"{2 * (a + b)}") + "$ cm.")


def area03_e(r):
    x = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} convirtió ${x}$ m$^2$ a cm$^2$ multiplicando por $100$: ${x * 100}$ cm$^2$.",
             f"$1$ m$^2=100\\cdot100$ cm$^2$: " + RO(f"${n(x * 10000)}$ cm$^2$") + ".")


def area04_c(r):
    a, b = r.randint(3, 6), r.randint(3, 5)
    p = r.choice([8000, 12000, 15000])
    return C("M", f"Se quiere alfombrar una pieza de ${a}$ m por ${b}$ m. La alfombra cuesta $\\${n(p)}$ el m$^2$. ¿Cuánto cuesta?",
             f"Área ${a * b}$ m$^2$; costo ${a * b}\\cdot{n(p)}=" + RO(f"\\${n(a * b * p)}") + "$.")


def area05_e(r):
    b, h = r.randint(4, 12), r.randint(3, 10)
    q = nom(r)
    return E("B", f"{q} calculó el área de un triángulo de base ${b}$ cm y altura ${h}$ cm como ${b * h}$ cm$^2$.",
             f"Falta dividir por $2$: $\\dfrac{{{b}\\cdot{h}}}{{2}}=" + RO(d(b * h / 2, 1)) + "$ cm$^2$.")


def area06_e(r):
    B, b, h = r.randint(8, 14), r.randint(3, 7), r.randint(3, 8)
    q = nom(r)
    return E("M", f"{q} calculó el área de un trapecio de bases ${B}$ y ${b}$ y altura ${h}$ como $\\dfrac{{{B}\\cdot{b}}}{{2}}\\cdot{h}$.",
             f"Se suman las bases: $\\dfrac{{({B}+{b})\\cdot{h}}}{{2}}=" + RO(d((B + b) * h / 2, 1)) + "$.")


def area09_d(r):
    p = r.choice([16, 20, 24])
    return D("A", f"De todos los rectángulos con lados enteros y perímetro ${p}$ cm, ¿cuál tiene mayor área? Prueba con varios.",
             f"El cuadrado de lado ${p // 4}$ cm: área " + RO(f"${(p // 4) ** 2}$ cm$^2$") + ".")


def cart01_e(r):
    a, b = r.randint(2, 7), r.randint(2, 7)
    if a == b:
        return None
    q = nom(r)
    return E("B", f"{q} ubicó el punto $({a},{b})$ contando ${a}$ hacia arriba y ${b}$ hacia la derecha.",
             f"La primera coordenada es horizontal: ${a}$ \\ro{{a la derecha}} y ${b}$ \\ro{{hacia arriba}}.")


def cart02_e(r):
    a, b = -r.randint(1, 8), r.randint(1, 8)
    q = nom(r)
    return E("B", f"{q} dice que el punto $({a},{b})$ está en el cuarto cuadrante.",
             f"$x<0$ e $y>0$: está en el \\ro{{segundo cuadrante}}.")


def cart03_e(r):
    a, b = r.randint(1, 8), r.randint(1, 8)
    q = nom(r)
    return E("M", f"{q} reflejó $({a},{b})$ respecto del eje $X$ y obtuvo $({-a},{b})$.",
             f"Respecto del eje $X$ cambia la ordenada: " + RO(f"$({a},{-b})$") + ".")


def cart04_e(r):
    a, b = (r.randint(-5, 5), r.randint(-5, 5)), (r.randint(-5, 5), r.randint(-5, 5))
    q = nom(r)
    return E("M", f"{q} calculó el vector que va de $A({a[0]},{a[1]})$ a $B({b[0]},{b[1]})$ como $A-B=({a[0] - b[0]},{a[1] - b[1]})$.",
             f"Es final menos inicial: $B-A=" + RO(f"({b[0] - a[0]},{b[1] - a[1]})") + "$.")


def cart05_d(r):
    a, b = r.randint(1, 4), r.randint(1, 4)
    w, h = r.randint(3, 6), r.randint(2, 5)
    return D("A", f"Tres vértices de un rectángulo son $({a},{b})$, $({a + w},{b})$ y $({a + w},{b + h})$. ¿Cuál es el cuarto "
                  f"vértice? ¿Cuánto miden su perímetro y su área?",
             f"Cuarto vértice " + RO(f"$({a},{b + h})$") + f"; perímetro ${2 * (w + h)}$ y área ${w * h}$.")


def circ03_e(r):
    rr = r.randint(2, 9)
    q = nom(r)
    return E("M", f"{q} calculó la longitud de una circunferencia de radio ${rr}$ cm como $\\pi\\cdot{rr}^2$.",
             f"Eso es el área. La longitud es $2\\pi r=" + RO(f"{2 * rr}\\pi\\approx{d(2 * rr * 3.14, 2)}") + "$ cm.")


def circ04_c(r):
    dd = r.choice([20, 30, 40])
    return C("M", f"Una pizza familiar tiene ${dd}$ cm de diámetro y una mediana ${dd // 2 + 5}$ cm. ¿Cuántas veces es más "
                  f"grande el área de la familiar? Usa $\\pi\\approx3{{,}}14$.",
             f"Áreas: ${d(3.14 * (dd / 2) ** 2, 1)}$ y ${d(3.14 * ((dd // 2 + 5) / 2) ** 2, 1)}$ cm$^2$: "
             + RO(f"{d((dd / (dd // 2 + 5)) ** 2, 2)}") + " veces.")


def circ05_e(r):
    a = r.choice([45, 60, 90, 120])
    rr = r.randint(3, 9)
    q = nom(r)
    return E("A", f"{q} calculó el área de un sector de ${a}^\\circ$ y radio ${rr}$ como $\\dfrac{{{a}}}{{180}}\\pi\\cdot{rr}^2$.",
             f"Se divide por $360^\\circ$: $\\dfrac{{{a}}}{{360}}\\pi\\cdot{rr * rr}=" + RO(fx(F(a * rr * rr, 360)) + "\\pi") + "$.")


def sec01_e(r):
    q = nom(r)
    return E("M", f"{q} dice que la simetral de un segmento es cualquier recta que pase por su punto medio.",
             "Además debe ser \\ro{perpendicular} al segmento en su punto medio.")


def sec04_c(r):
    return C("M", "Tres casas están en los vértices de un triángulo. Se quiere poner una antena a la misma distancia de las tres. "
                  "¿Qué punto notable del triángulo hay que buscar?",
             "El \\ro{circuncentro}, intersección de las simetrales.", act="problema_no_rutinario")


def sec05_c(r):
    return C("M", "En un terreno triangular se quiere construir una pileta circular lo más grande posible que toque los tres "
                  "bordes. ¿Dónde va su centro?",
             "En el \\ro{incentro}, intersección de las bisectrices.", act="problema_no_rutinario")


def sec06_e(r):
    m = r.randint(6, 15) * 3
    q = nom(r)
    return E("A", f"Una transversal de gravedad mide ${m}$ cm. {q} dice que el baricentro está a ${m // 2}$ cm de cada extremo.",
             f"El baricentro divide la transversal en razón $2:1$: " + RO(f"${2 * m // 3}$ cm y ${m // 3}$ cm") + ".")


def tri02_e(r):
    q = nom(r)
    return E("B", f"{q} dice que un triángulo puede tener dos ángulos obtusos.",
             "No: dos ángulos obtusos ya suman más de $180^\\circ$. Un triángulo tiene \\ro{a lo más un ángulo obtuso}.")


def tri03_e(r):
    a, b = r.randint(30, 70), r.randint(30, 70)
    q = nom(r)
    return E("M", f"Un triángulo tiene ángulos interiores ${a}^\\circ$ y ${b}^\\circ$. {q} dice que el ángulo exterior del "
                  f"tercer vértice mide ${180 - a - b}^\\circ$.",
             f"Ese es el interior. El exterior es la suma de los dos no adyacentes: " + RO(f"${a + b}^\\circ$") + ".")


def tri05_e(r):
    a, b = r.randint(3, 6), r.randint(3, 6)
    c = a + b + r.randint(1, 3)
    q = nom(r)
    return E("M", f"{q} intentó construir un triángulo con lados ${a}$, ${b}$ y ${c}$ cm y no pudo. ¿Por qué?",
             f"Desigualdad triangular: ${a}+{b}={a + b}<{c}$. \\ro{{No existe}} ese triángulo.")


def tri05_d(r):
    a, b = r.randint(3, 8), r.randint(3, 8)
    return D("A", f"Dos lados de un triángulo miden ${a}$ y ${b}$ cm. ¿Qué valores enteros puede tener el tercer lado?",
             f"Entre ${abs(a - b)}$ y ${a + b}$, sin incluirlos: " + RO(", ".join(str(k) for k in range(abs(a - b) + 1, a + b))) + ".")


def tri06_e(r):
    q = nom(r)
    return E("M", f"{q} dice que dos triángulos con sus tres ángulos iguales son congruentes.",
             "No: pueden tener distinto tamaño (son semejantes). El caso AAA \\ro{no asegura congruencia}.")


PLANTILLAS = {
    "7B-NUM-DIV-01": [div01_e, div01_c], "7B-NUM-DIV-02": [div02_e, div02_d], "7B-NUM-DIV-03": [div03_e, div03_c],
    "7B-NUM-DIV-04": [div04_e, div04_d], "7B-NUM-DIV-05": [div05_e, div05_c], "7B-NUM-DIV-06": [div06_e, div06_d],
    "7B-NUM-DIV-07": [div07_e, div07_c], "7B-NUM-DIV-08": [div08_e, div08_c], "7B-NUM-DIV-09": [div09_e, div09_c],
    "7B-NUM-DIV-10": [div10_e, div10_d], "7B-NUM-DIV-11": [div11_e], "7B-NUM-DIV-12": [div12_d],
    "7B-NUM-ENT-01": [ent01_e, ent01_c], "7B-NUM-ENT-02": [ent02_e, ent02_c], "7B-NUM-ENT-03": [ent03_e, ent03_d],
    "7B-NUM-ENT-04": [ent04_e, ent04_c], "7B-NUM-ENT-05": [ent05_e, ent05_c], "7B-NUM-ENT-06": [ent06_e],
    "7B-NUM-ENT-07": [ent07_e, ent07_d], "7B-NUM-ENT-08": [ent08_e, ent08_c], "7B-NUM-ENT-09": [ent09_e],
    "7B-NUM-ENT-10": [ent10_e, ent10_c], "7B-NUM-ENT-11": [ent11_e], "7B-NUM-ENT-12": [ent12_e, ent12_d2],
    "7B-NUM-ENT-13": [ent13_d],
    "7B-NUM-FRAC-01": [frac01_e, frac01_c], "7B-NUM-FRAC-02": [frac02_e, frac02_c], "7B-NUM-FRAC-03": [frac03_c],
    "7B-NUM-FRAC-04": [frac04_e, frac04_c], "7B-NUM-FRAC-05": [frac05_e, frac05_c], "7B-NUM-FRAC-06": [frac06_e, frac06_d],
    "7B-NUM-FRAC-07": [frac07_e, frac07_c], "7B-NUM-FRAC-08": [frac08_e, frac08_c], "7B-NUM-FRAC-09": [frac09_e, frac09_c],
    "7B-NUM-FRAC-10": [frac10_e, frac10_c], "7B-NUM-FRAC-11": [frac11_e, frac11_c], "7B-NUM-FRAC-12": [frac12_e],
    "7B-NUM-FRAC-13": [frac13_d],
    "7B-NUM-PORC-01": [porc01_e], "7B-NUM-PORC-02": [porc02_e, porc02_c], "7B-NUM-PORC-03": [porc03_e, porc03_c],
    "7B-NUM-PORC-04": [porc04_e, porc04_d], "7B-NUM-PORC-05": [porc05_c], "7B-NUM-PORC-06": [porc06_e],
    "7B-NUM-PORC-07": [porc07_e, porc07_c], "7B-NUM-PORC-08": [porc08_e, porc08_c], "7B-NUM-PORC-09": [porc09_e],
    "7B-NUM-PORC-10": [porc10_e], "7B-NUM-PORC-11": [porc11_c], "7B-NUM-PORC-12": [porc12_e, porc12_c],
    "7B-NUM-PORC-13": [porc13_d],
    "7B-NUM-POT-01": [pot01_e], "7B-NUM-POT-02": [pot02_c], "7B-NUM-POT-03": [pot03_e], "7B-NUM-POT-04": [pot04_e],
    "7B-NUM-POT-05": [pot05_e], "7B-NUM-POT-06": [pot06_c], "7B-NUM-POT-07": [pot07_e], "7B-NUM-POT-08": [pot08_e, pot08_c],
    "7B-NUM-POT-09": [pot09_e], "7B-NUM-POT-10": [pot10_e, pot10_c], "7B-NUM-POT-11": [pot11_e], "7B-NUM-POT-12": [pot12_d],
    "7B-ALG-EXPR-01": [expr01_e], "7B-ALG-EXPR-02": [expr02_e, expr02_c], "7B-ALG-EXPR-03": [expr03_e],
    "7B-ALG-EXPR-04": [expr04_e, expr04_c], "7B-ALG-EXPR-05": [expr05_e, expr05_d], "7B-ALG-EXPR-06": [expr06_e],
    "7B-ALG-EXPR-07": [expr07_d],
    "7B-ALG-PROP-01": [prop01_e, prop01_c], "7B-ALG-PROP-02": [prop02_e], "7B-ALG-PROP-03": [prop03_d],
    "7B-ALG-PROP-04": [prop04_c], "7B-ALG-PROP-05": [prop05_e, prop05_c], "7B-ALG-PROP-06": [prop06_e, prop06_c],
    "7B-ALG-PROP-07": [prop07_d],
    "7B-EST-TABL-01": [tabl01_e, tabl01_c], "7B-EST-TABL-03": [tabl03_e], "7B-EST-TABL-04": [tabl04_e],
    "7B-EST-TABL-05": [tabl05_e], "7B-EST-TABL-06": [tabl06_c], "7B-EST-TABL-07": [tabl07_e], "7B-EST-TABL-08": [tabl08_c],
    "7B-EST-MTC-01": [mtc01_e, mtc01_c], "7B-EST-MTC-02": [mtc02_e], "7B-EST-MTC-03": [mtc03_e], "7B-EST-MTC-04": [mtc04_e],
    "7B-EST-MTC-05": [mtc05_e],
    "7B-EST-PROB-01": [prob01_e], "7B-EST-PROB-02": [prob02_c], "7B-EST-PROB-03": [prob03_e, prob03_d],
    "7B-EST-PROB-04": [prob04_e], "7B-EST-PROB-05": [prob05_c], "7B-EST-PROB-06": [prob06_e], "7B-EST-PROB-07": [prob07_d],
    "7B-GEO-ANG-03": [ang03_e], "7B-GEO-ANG-06": [ang06_e, ang06_d], "7B-GEO-ANG-08": [ang08_e],
    "7B-GEO-AREA-02": [area02_e], "7B-GEO-AREA-03": [area03_e], "7B-GEO-AREA-04": [area04_c], "7B-GEO-AREA-05": [area05_e],
    "7B-GEO-AREA-06": [area06_e], "7B-GEO-AREA-09": [area09_d],
    "7B-GEO-CART-01": [cart01_e], "7B-GEO-CART-02": [cart02_e], "7B-GEO-CART-03": [cart03_e], "7B-GEO-CART-04": [cart04_e],
    "7B-GEO-CART-05": [cart05_d],
    "7B-GEO-CIRC-03": [circ03_e], "7B-GEO-CIRC-04": [circ04_c], "7B-GEO-CIRC-05": [circ05_e],
    "7B-GEO-SEC-01": [sec01_e], "7B-GEO-SEC-04": [sec04_c], "7B-GEO-SEC-05": [sec05_c], "7B-GEO-SEC-06": [sec06_e],
    "7B-GEO-TRI-02": [tri02_e], "7B-GEO-TRI-03": [tri03_e], "7B-GEO-TRI-05": [tri05_e, tri05_d], "7B-GEO-TRI-06": [tri06_e],
}
