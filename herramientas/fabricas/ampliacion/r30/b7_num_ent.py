"""Regla 30 · 7B-NUM-ENT (números enteros, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E, S, num


def p(n):
    return f"({n})" if n < 0 else str(n)


# 01 · contexto
def s1_temp(r):
    t = r.randint(2, 15)
    return S(f"¿Qué número entero representa una temperatura de ${t}$ grados bajo cero?", f"$-{t}$",
             [(f"${t}$", "olvida el signo negativo"), ("$0$", "cree que bajo cero es el cero"), (f"$-{t + 1}$", "cuenta un grado de más")],
             f"Bajo cero se representa con números negativos: $-{t}$.", "B", "Representar")


def s1_deuda(r):
    d = r.randint(2, 30) * 1000
    return S(f"Martina debe $\\${d:,}$ a su hermana. ¿Qué número entero representa su saldo?".replace(",", "{.}"), f"$-{d:,}$".replace(",", "{.}"),
             [(f"${d:,}$".replace(",", "{.}"), "no considera que la deuda es negativa"), ("$0$", "cree que una deuda no se representa"), (f"$-{d // 1000}$", "omite los miles")],
             "Una deuda se representa con un número negativo.", "B", "Representar")


def s1_piso(r):
    a, b = r.randint(2, 5), r.randint(3, 9)
    return S(f"Un ascensor está en el piso $-{a}$ y sube ${b}$ pisos. ¿En qué piso queda?", f"${b - a}$",
             [(f"${-a - b}$", "baja en vez de subir"), (f"${a + b}$", "ignora el signo del piso inicial"), (f"${b}$", "cuenta solo lo que sube")],
             f"$-{a}+{b}={b - a}$.", "M", "Modelar")


def s1_altura(r):
    a, b = r.randint(100, 900), r.randint(10, 90)
    return S(f"Un avión vuela a ${a}$ m sobre el nivel del mar y un submarino está a ${b}$ m bajo ese nivel. ¿Qué par de números los representa?",
             f"${a}$ y $-{b}$", [(f"$-{a}$ y ${b}$", "intercambia los signos"), (f"${a}$ y ${b}$", "olvida el signo negativo"), (f"$-{a}$ y $-{b}$", "pone ambos negativos")],
             "Sobre el nivel: positivo; bajo el nivel: negativo.", "B", "Representar")


def s1_situacion(r):
    n = r.randint(2, 9)
    return S(f"¿Qué situación se representa con el número $-{n}$?", f"Retroceder ${n}$ pasos",
             [(f"Avanzar ${n}$ pasos", "confunde el sentido"), (f"Ganar ${n}$ puntos", "asocia el número sin el signo"), (f"Subir ${n}$ pisos", "confunde subir con bajar")],
             "El signo negativo indica el sentido contrario: retroceder.", "B", "Representar")


def s1_cambio(r):
    t1, t2 = -r.randint(1, 8), r.randint(1, 12)
    return S(f"En la mañana la temperatura fue ${t1}\\,^\\circ$C y en la tarde ${t2}\\,^\\circ$C. ¿Cuántos grados subió?", f"${t2 - t1}$",
             [(f"${t2 + t1}$", "suma sin considerar el signo"), (f"${t1 - t2}$", "resta en el orden equivocado"), (f"${t2}$", "solo mira la temperatura final")],
             f"${t2}-({t1})={t2 - t1}$.", "M", "Modelar")


def s1_cuenta(r):
    a, b = r.randint(5, 20) * 1000, r.randint(21, 40) * 1000
    return S("Una cuenta tiene un saldo de $\\$" + f"{a:,}".replace(",", "{.}") + "$ y se paga una compra de $\\$" + f"{b:,}".replace(",", "{.}") + "$. ¿Cuál es el nuevo saldo?",
             f"$-{b - a:,}$".replace(",", "{.}"), [(f"${b - a:,}$".replace(",", "{.}"), "olvida que el saldo queda negativo"), (f"${a + b:,}$".replace(",", "{.}"), "suma la compra"),
                                                   (f"$-{b:,}$".replace(",", "{.}"), "olvida el saldo inicial")], "Se resta la compra al saldo.", "A", "Modelar")


# 03 · opuesto y valor absoluto
def s3_mayor_abs(r):
    xs = r.sample(range(-20, 21), 4)
    if 0 in xs or len({abs(x) for x in xs}) < 4:
        return None
    ok = max(xs, key=abs)
    return S("¿Cuál de los siguientes números tiene el mayor valor absoluto?", f"${ok}$",
             [(f"${x}$", e) for x, e in zip([x for x in xs if x != ok], ["compara sin valor absoluto", "elige el mayor positivo", "elige el más cercano a cero"])],
             f"$|{ok}|={abs(ok)}$ es el mayor.", "M")


def s3_suma(r):
    a, b = r.randint(2, 15), r.randint(2, 15)
    return S(f"¿Cuál es el valor de $|-{a}|+|{b}|$?", f"${a + b}$",
             [(f"${b - a}$", "no aplica el valor absoluto al negativo"), (f"$-{a + b}$", "cree que el resultado es negativo"), (f"${abs(a - b)}$", "resta los valores absolutos")],
             f"${a}+{b}={a + b}$.", "B")


def s3_dos(r):
    a = r.randint(2, 20)
    return S(f"¿Qué números enteros tienen valor absoluto ${a}$?", f"${a}$ y $-{a}$",
             [(f"Solo ${a}$", "olvida el negativo"), (f"Solo $-{a}$", "olvida el positivo"), (f"$0$ y ${a}$", "confunde con la distancia desde cero hasta el número")],
             f"Hay dos números a ${a}$ unidades del cero.", "M")


# 04 · distancia
def e4_temp(r):
    a, b = -r.randint(1, 12), r.randint(1, 15)
    return E("Calcula la diferencia entre las temperaturas como la distancia en la recta numérica.", f"Mínima ${a}\\,^\\circ$C y máxima ${b}\\,^\\circ$C.",
             f"$|{b}-({a})|=\\ro{{{b - a}}}$ grados.", "B", "Modelar", "problema_rutinario")


def e4_punto_medio(r):
    a, d = -r.randint(2, 12), r.randint(1, 8) * 2
    return E("Encuentra el número entero que está justo en la mitad entre los dos números.", f"${a}$ y ${a + d}$", f"$\\ro{{{a + d // 2}}}$ (a ${d // 2}$ unidades de cada uno).", "M")


def e4_desde(r):
    a, d = r.randint(-9, 9), r.randint(2, 9)
    return E("Escribe los números enteros que están a la distancia indicada del número dado.", f"A ${d}$ unidades de ${a}$", f"$\\ro{{{a - d}}}$ y $\\ro{{{a + d}}}$", "B")


def e4_historia(r):
    a, b = r.randint(100, 500), r.randint(1000, 2026)
    return E("Calcula cuántos años pasaron entre los dos hechos (considera que no hubo año $0$).", f"Un hecho ocurrió el año ${a}$ a. C. y otro el año ${b}$ d. C.",
             f"${b}+{a}-1=\\ro{{{b + a - 1}}}$ años.", "A", "Modelar", "problema_no_rutinario")


def e4_buzo(r):
    a, b = r.randint(5, 30), r.randint(2, 15)
    return E("Calcula la distancia entre la gaviota y el buzo.", f"Una gaviota vuela a ${b}$ m sobre el mar y un buzo está a ${a}$ m de profundidad.",
             f"$|{b}-(-{a})|=\\ro{{{a + b}}}$ m", "B", "Modelar", "problema_rutinario")


def e4_cuantos(r):
    a, b = -r.randint(2, 9), r.randint(2, 9)
    return E("Cuenta cuántos números enteros hay estrictamente entre los dos números.", f"${a}$ y ${b}$", f"$\\ro{{{b - a - 1}}}$ números.", "M")


def e4_compara(r):
    a, b, c = r.randint(-9, -1), r.randint(1, 9), r.randint(-9, 9)
    return E("Decide cuál de los dos puntos está más lejos de $0$ y explica.", f"${a}$ y ${b}$",
             f"$|{a}|={-a}$ y $|{b}|={b}$: " + ("están a la misma distancia." if -a == b else f"está más lejos \\ro{{{a if -a > b else b}}}."), "B", "Argumentar")


def s4_temp(r):
    a, b = -r.randint(1, 12), r.randint(1, 15)
    return S(f"La temperatura mínima fue ${a}\\,^\\circ$C y la máxima ${b}\\,^\\circ$C. ¿Cuál fue la diferencia?", f"${b - a}\\,^\\circ$C",
             [(f"${b + a}\\,^\\circ$C", "suma con signo"), (f"${abs(a) - b if abs(a) > b else b - abs(a)}\\,^\\circ$C", "resta los valores absolutos"), (f"${a - b}\\,^\\circ$C", "resta al revés")],
             f"${b}-({a})={b - a}$.", "M", "Modelar")


def s4_medio(r):
    a, d = -r.randint(2, 12), r.randint(2, 8) * 2
    return S(f"¿Qué número está justo en la mitad entre ${a}$ y ${a + d}$?", f"${a + d // 2}$",
             [(f"${d // 2}$", "da la mitad de la distancia"), (f"${a + d}$", "da el extremo derecho"), (f"${a - d // 2}$", "avanza hacia la izquierda")],
             f"Distancia ${d}$; mitad ${d // 2}$: ${a}+{d // 2}={a + d // 2}$.", "A")


def s4_buzo(r):
    a, b = r.randint(5, 30), r.randint(2, 15)
    return S(f"Una gaviota vuela a ${b}$ m sobre el mar y un buzo está a ${a}$ m de profundidad. ¿Qué distancia vertical los separa?", f"${a + b}$ m",
             [(f"${abs(a - b)}$ m", "resta las alturas sin signos"), (f"$-{a + b}$ m", "da una distancia negativa"), (f"${a}$ m", "considera solo al buzo")],
             f"${b}-(-{a})={a + b}$.", "B", "Modelar")


def s4_cuantos(r):
    a, b = -r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Cuántos números enteros hay estrictamente entre ${a}$ y ${b}$?", f"${b - a - 1}$",
             [(f"${b - a}$", "cuenta uno de los extremos"), (f"${b - a + 1}$", "cuenta ambos extremos"), (f"${b + a - 1}$", "resta los valores absolutos")],
             f"Entre ${a}$ y ${b}$ hay ${b - a}-1={b - a - 1}$.", "M")


# 05 · adición
def s5_tres(r):
    a, b, c = -r.randint(2, 9), r.randint(2, 9), -r.randint(2, 9)
    return S(f"¿Cuál es el resultado de ${a}+{b}+{p(c)}$?", f"${a + b + c}$",
             [(f"${a + b - c}$", "cambia el signo del último sumando"), (f"${-a + b - c}$", "ignora los signos negativos"), (f"${a - b + c}$", "resta el positivo")],
             f"${a}+{b}={a + b}$; ${a + b}+{p(c)}={a + b + c}$.", "M")


def s5_contexto(r):
    a, b = r.randint(5, 20), r.randint(2, 15)
    return S(f"Un equipo tenía ${a}$ puntos y perdió ${b}$ en una penalización. ¿Qué adición representa la situación?", f"${a}+(-{b})={a - b}$",
             [(f"${a}+{b}={a + b}$", "suma la pérdida como ganancia"), (f"$-{a}+{b}={b - a}$", "pone el signo al número equivocado"), (f"$-{a}+(-{b})={-a - b}$", "pone ambos negativos")],
             "Perder se representa con un sumando negativo.", "B", "Modelar")


# 06 · adición en la recta
def e6_desplaza(r):
    a, b = r.randint(-8, 8), r.choice([-1, 1]) * r.randint(2, 7)
    return E("Describe el desplazamiento en la recta numérica y escribe el resultado.", f"Partir de ${a}$ y sumar ${b}$",
             f"Moverse ${abs(b)}$ unidades hacia la {'derecha' if b > 0 else 'izquierda'}: $\\ro{{{a + b}}}$.", "B", "Representar", "representacion")


def e6_desde_fin(r):
    a, b = r.randint(-8, 8), r.choice([-1, 1]) * r.randint(2, 7)
    return E("Encuentra el número de partida a partir del desplazamiento y del punto de llegada.", f"Se sumó ${b}$ y se llegó a ${a + b}$.",
             f"${a + b}-{p(b)}=\\ro{{{a}}}$", "M", "Representar")


def e6_dos_mov(r):
    a, b, c = r.randint(-5, 5), r.randint(2, 6), -r.randint(2, 9)
    return E("Representa los dos movimientos en la recta numérica y escribe la adición.", f"Desde ${a}$, avanzar ${b}$ y luego retroceder ${-c}$",
             f"${a}+{b}+({c})=\\ro{{{a + b + c}}}$", "M", "Representar", "representacion")


def s6_llega(r):
    a, b = r.randint(-8, 3), r.randint(2, 9)
    return S(f"En la recta numérica, un punto parte en ${a}$ y se mueve ${b}$ unidades a la izquierda. ¿Dónde llega?", f"${a - b}$",
             [(f"${a + b}$", "se mueve a la derecha"), (f"${-a - b}$" if a else f"${b}$", "cambia el signo del punto de partida"), (f"${b - a}$", "resta en el orden equivocado")],
             f"${a}+(-{b})={a - b}$.", "B", "Representar")


def s6_partida(r):
    a, b = r.randint(-8, 8), r.randint(2, 7)
    return S(f"Un punto se movió ${b}$ unidades a la derecha y llegó a ${a + b}$. ¿Dónde partió?", f"${a}$",
             [(f"${a + 2 * b}$", "suma el desplazamiento en vez de restarlo"), (f"${b}$", "da el desplazamiento"), (f"${-a}$" if a else f"${-b}$", "cambia el signo")],
             f"${a + b}-{b}={a}$.", "M", "Representar")


def s6_suma_neg(r):
    return S("En la recta numérica, ¿qué significa sumar un número negativo?", "Desplazarse hacia la izquierda",
             [("Desplazarse hacia la derecha", "confunde el sentido"), ("Quedarse en el mismo lugar", "cree que el negativo anula"), ("Saltar al opuesto del número", "confunde con el opuesto")],
             "Sumar un negativo es avanzar hacia la izquierda.", "B", "Representar") if r.random() < 2 else None


def s6_dos(r):
    a, b, c = r.randint(-5, 5), r.randint(2, 6), r.randint(2, 9)
    return S(f"Desde ${a}$ se avanza ${b}$ y luego se retrocede ${c}$. ¿Dónde se llega?", f"${a + b - c}$",
             [(f"${a + b + c}$", "avanza en ambos movimientos"), (f"${a - b - c}$", "retrocede en ambos"), (f"${b - c}$", "olvida el punto de partida")],
             f"${a}+{b}-{c}={a + b - c}$.", "M", "Representar")


def s6_temp(r):
    a, b, c = -r.randint(1, 6), r.randint(3, 9), r.randint(2, 7)
    return S(f"A las 7:00 había ${a}\\,^\\circ$C; a mediodía subió ${b}$ grados y en la noche bajó ${c}$. ¿Qué temperatura hubo en la noche?", f"${a + b - c}\\,^\\circ$C",
             [(f"${a + b + c}\\,^\\circ$C", "suma la bajada"), (f"${-a + b - c}\\,^\\circ$C", "ignora el signo inicial"), (f"${a + b}\\,^\\circ$C", "olvida la bajada")],
             f"${a}+{b}-{c}={a + b - c}$.", "M", "Modelar")


def s6_flecha(r):
    a, b = r.randint(-6, 6), -r.randint(2, 7)
    return S(f"¿Qué adición representa una flecha que parte en ${a}$ y termina en ${a + b}$?", f"${a}+({b})={a + b}$",
             [(f"${a}+{-b}={a - b}$", "invierte el sentido de la flecha"), (f"${a + b}+({b})={a + 2 * b}$", "parte desde la llegada"), (f"${b}+{f'({a + b})' if a + b < 0 else a + b}={a + 2 * b}$", "suma los extremos")],
             f"La flecha mide ${-b}$ hacia la izquierda: se suma ${b}$.", "A", "Representar")


# 07 · propiedades
def s7_conmut(r):
    a, b = -r.randint(2, 20), r.randint(2, 20)
    return S(f"¿Qué propiedad se aplica en ${a}+{b}={b}+({a})$?", "Conmutativa",
             [("Asociativa", "confunde cambiar el orden con agrupar"), ("Elemento neutro", "cree que se suma cero"), ("Elemento inverso", "cree que se suma el opuesto")],
             "Se cambia el orden de los sumandos.", "B", "Argumentar")


def s7_asoc(r):
    a, b, c = r.randint(2, 9), -r.randint(2, 9), r.randint(2, 9)
    return S(f"¿Qué propiedad se aplica en $({a}+({b}))+{c}={a}+(({b})+{c})$?", "Asociativa",
             [("Conmutativa", "confunde agrupar con cambiar el orden"), ("Elemento neutro", "cree que se suma cero"), ("Distributiva", "confunde con la multiplicación")],
             "Se cambia la forma de agrupar.", "M", "Argumentar")


def s7_neutro(r):
    a = r.choice([-1, 1]) * r.randint(2, 30)
    return S(f"¿Qué propiedad se aplica en ${a}+0={a}$?", "Elemento neutro",
             [("Elemento inverso", "confunde neutro con inverso"), ("Conmutativa", "cree que se cambió el orden"), ("Asociativa", "cree que se agrupó")],
             "Sumar $0$ no cambia el número.", "B", "Argumentar")


def s7_inverso(r):
    a = r.randint(2, 30)
    return S(f"¿Qué número se debe sumar a $-{a}$ para obtener $0$?", f"${a}$",
             [(f"$-{a}$", "suma el mismo número"), ("$0$", "confunde con el neutro"), (f"${2 * a}$", "duplica el número")],
             "El inverso aditivo (opuesto) de un número suma $0$ con él.", "B")


def s7_conveniente(r):
    a, b, c = r.randint(11, 39), r.randint(2, 9), r.randint(11, 39)
    return S(f"¿Cuál es la forma más conveniente de calcular ${a}+{p(-b)}+{p(-a)}$?", f"$({a}+{p(-a)})+{p(-b)}=-{b}$",
             [(f"$({a}+{p(-b)})+{p(-a)}={2 * a - b}$", "suma el opuesto en vez del negativo"),
              (f"$({a}+{p(-a)})+{p(-b)}={b}$", "olvida el signo del resultado"), (f"$({a}+{b})+{p(-a)}={b}$", "cambia el signo de un sumando")],
             "Se agrupan los opuestos (conmutativa y asociativa).", "A", "Argumentar")


def s7_cual_verdad(r):
    a, b = r.randint(2, 9), r.randint(2, 9)
    return S("¿Cuál de las siguientes igualdades es verdadera para todos los enteros $a$ y $b$?", "$a+b=b+a$",
             [("$a-b=b-a$", "cree que la resta es conmutativa"), ("$a+0=0$", "confunde el neutro"), ("$a+(-a)=a$", "confunde el inverso")],
             "La adición es conmutativa; la sustracción no.", "A", "Argumentar") if r.random() < 2 else None


def s7_resta(r):
    a, b = r.sample(range(2, 15), 2)
    return S(f"Se calcula ${a}-{b}$ y ${b}-{a}$. ¿Qué se puede concluir?", "La sustracción no es conmutativa",
             [("La sustracción es conmutativa", "no compara los resultados"), ("Ambas restas dan cero", "confunde con el inverso"), ("Las restas dan el mismo resultado", "olvida el signo")],
             f"${a - b}\\neq{b - a}$.", "M", "Argumentar")


def s7_falta(r):
    a, b = -r.randint(2, 20), r.randint(2, 20)
    return S(f"¿Qué número completa ${a}+\\square={b}+({a})$ usando la propiedad conmutativa?", f"${b}$",
             [(f"${a}$", "repite el mismo sumando"), (f"$-{b}$", "pone el opuesto"), (f"${a + b}$", "pone la suma")],
             "Conmutativa: se intercambian los sumandos.", "B", "Argumentar")


# 09 · sustracción como variación
def e9_ascensor(r):
    a, b = r.randint(-4, 2), r.randint(3, 15)
    return E("Calcula la variación entre las dos posiciones del ascensor.", f"Pasó del piso ${a}$ al piso ${b}$.", f"${b}-{p(a)}=\\ro{{{b - a}}}$ pisos.", "B", "Modelar", "problema_rutinario")


def e9_cuenta(r):
    a, b = r.randint(-20, 5) * 1000, r.randint(6, 40) * 1000
    return E("Calcula la variación del saldo de la cuenta.", f"El saldo pasó de $\\${num(a)}$ a $\\${num(b)}$.",
             f"${num(b)}-{p(a) if a >= 0 else '(' + num(a) + ')'}=\\ro{{{num(b - a)}}}$", "M", "Modelar", "problema_rutinario")


def e9_descenso(r):
    a, b = r.randint(0, 200), r.randint(10, 300)
    return E("Calcula la variación de altura e interpreta su signo.", f"Un dron pasa de ${a}$ m de altura a ${a - b if a - b >= 0 else 0}$ m.",
             f"$\\ro{{{-(b if a - b >= 0 else a)}}}$ m: el signo negativo indica que bajó.", "B", "Argumentar")


def e9_puntos(r):
    a, b = r.randint(-10, 10), r.randint(-15, 15)
    if a == b:
        return None
    return E("Calcula la variación del puntaje entre la primera y la segunda ronda.", f"Primera ronda ${a}$ puntos; segunda ronda ${b}$ puntos.",
             f"${b}-{p(a)}=\\ro{{{b - a}}}$", "M", "Modelar", "problema_rutinario")


def e9_cual(r):
    t = [r.randint(-8, 12) for _ in range(4)]
    dias = ["lunes", "martes", "miércoles", "jueves"]
    var = [t[k + 1] - t[k] for k in range(3)]
    k = max(range(3), key=lambda i: abs(var[i]))
    return E("Calcula la variación de temperatura entre días consecutivos e indica dónde fue mayor el cambio.",
             ", ".join(f"{d}: ${x}\\,^\\circ$C" for d, x in zip(dias, t)),
             "Variaciones $" + ";\\ ".join(str(v) for v in var) + f"$; mayor cambio entre \\ro{{{dias[k]} y {dias[k + 1]}}}.", "A", "Argumentar")


# 11 · combinadas
def s11_corchete(r):
    a, b, c = r.randint(2, 9), r.randint(2, 9), r.randint(2, 9)
    v = a - (b - (c - a))
    return S(f"¿Cuál es el resultado de ${a}-[{b}-({c}-{a})]$?", f"${v}$",
             [(f"${a - b - c + a}$" if a - b - c + a != v else f"${v + 2}$", "no cambia los signos al eliminar el paréntesis interior"), (f"${a - b + c + a}$" if a - b + c + a != v else f"${v - 2}$", "elimina el corchete sin cambiar signos"),
              (f"${-v}$", "invierte el signo del resultado")], f"${c}-{a}={c - a}$; ${b}-({c - a})={b - c + a}$; ${a}-({b - c + a})={v}$.", "A")


def s11_menos(r):
    a, b, c = r.randint(2, 15), r.randint(2, 15), r.randint(2, 15)
    v = -(a - b) - c
    return S(f"¿Cuál es el resultado de $-({a}-{b})-{c}$?", f"${v}$",
             [(f"${-a - b - c}$", "cambia solo el primer signo"), (f"${a - b - c}$", "no cambia los signos del paréntesis"), (f"${-(a - b) + c}$", "suma el último número")],
             f"$-({a - b})-{c}={v}$.", "M")


def s11_mult(r):
    a, b, c = r.randint(2, 9), r.randint(2, 5), r.randint(2, 9)
    v = a + b * (c - 2 * c)
    return S(f"¿Cuál es el resultado de ${a}+{b}\\cdot({c}-{2 * c})$?", f"${v}$",
             [(f"${(a + b) * (c - 2 * c)}$", "suma antes de multiplicar"), (f"${a + b * c}$", "olvida el signo del paréntesis"), (f"${a + b - c}$", "suma en vez de multiplicar")],
             f"${c}-{2 * c}={-c}$; ${b}\\cdot({-c})={-b * c}$; ${a}+({-b * c})={v}$.", "A")


# 12 · término desconocido
def e12_texto(r):
    a, x = r.randint(-15, 15), r.randint(-15, 15)
    return E("Plantea una igualdad con $\\square$ y encuentra el número desconocido.", f"¿Qué número sumado con ${a}$ da ${a + x}$?",
             f"$\\square+{p(a)}={a + x}$; $\\square=\\ro{{{x}}}$", "M", "Modelar")


def s12_temp(r):
    a, x = -r.randint(1, 10), r.randint(3, 15)
    return S(f"La temperatura era ${a}\\,^\\circ$C y ahora es ${a + x}\\,^\\circ$C. ¿Cuántos grados subió?", f"${x}$",
             [(f"${a + x + a}$" if a + x + a not in (x, a + x, -x) else f"${x + 1}$", "resta sin considerar el signo"), (f"${a + x}$", "da la temperatura final"), (f"${-x}$", "pone signo negativo a una subida")],
             f"${a}+\\square={a + x}$, $\\square={x}$.", "M", "Modelar")


def s12_resta(r):
    a, x = r.randint(-12, 12), r.randint(-12, 12)
    return S(f"¿Qué número hace verdadera la igualdad $\\square-{p(a)}={x - a}$?", f"${x}$",
             [(f"${x - 2 * a}$", "resta en vez de sumar"), (f"${a - x}$" if a - x != x else f"${x + 1}$", "invierte el orden"), (f"${-x}$" if x else "$1$", "cambia el signo")],
             f"$\\square={x - a}+{p(a)}={x}$.", "M")


PLANTILLAS = {
    1: {"sm": [s1_temp, s1_situacion, s1_piso, s1_altura, s1_deuda, s1_cambio, s1_cuenta]},
    3: {"sm": [s3_suma, s3_dos, s3_mayor_abs]},
    4: {"ej": [e4_desde, e4_temp, e4_buzo, e4_compara, e4_cuantos, e4_punto_medio, e4_historia], "sm": [s4_buzo, s4_temp, s4_cuantos, s4_medio]},
    5: {"sm": [s5_contexto, s5_tres]},
    6: {"ej": [e6_desplaza, e6_dos_mov, e6_desde_fin], "sm": [s6_suma_neg, s6_llega, s6_partida, s6_dos, s6_temp, s6_flecha]},
    7: {"sm": [s7_conmut, s7_neutro, s7_inverso, s7_falta, s7_asoc, s7_resta, s7_cual_verdad, s7_conveniente]},
    9: {"ej": [e9_ascensor, e9_descenso, e9_puntos, e9_cuenta, e9_cual]},
    11: {"sm": [s11_menos, s11_corchete, s11_mult]},
    12: {"ej": [e12_texto], "sm": [s12_resta, s12_temp]},
}
