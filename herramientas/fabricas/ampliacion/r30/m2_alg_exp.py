"""Regla 30 · 2M-ALG-EXP (cambio porcentual y crecimiento exponencial, 2° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from util import E, num


def p(x):
    return f"\\${num(round(x))}"


def e3_recursiva(r):
    f0 = r.choice([100, 200, 500, 1000]); k = r.choice([1.1, 1.2, 0.9, 0.8, 1.5])
    vals = [f0 * k ** t for t in range(4)]
    return E("Usa la forma recursiva para calcular los valores pedidos.", f"$f(t+1)={num(k)}\\cdot f(t)$ y $f(0)={num(f0)}$. Calcula $f(1)$, $f(2)$ y $f(3)$.",
             f"${', '.join(num(round(v, 2)) for v in vals[1:])}$.", "B")


def e3_explicita(r):
    f0 = r.choice([50, 80, 300]); k = r.choice([1.05, 1.3, 0.75])
    return E("Escribe la forma explícita a partir de la forma recursiva y úsala para calcular $f(5)$.", f"$f(t+1)={num(k)}\\cdot f(t)$, $f(0)={f0}$.",
             f"$f(t)={f0}\\cdot{num(k)}^t$; $f(5)\\approx\\ro{{{num(round(f0 * k ** 5, 2))}}}$.", "M", "Representar")


def e3_factor(r):
    a = r.choice([100, 200, 400]); k = r.choice([1.1, 1.25, 0.8, 0.5])
    return E("Encuentra el factor de cambio y escribe la forma recursiva.", f"Una sucesión toma los valores ${num(a)}$, ${num(round(a * k, 2))}$, ${num(round(a * k * k, 2))}$, …",
             f"Factor $={num(k)}$: \\ro{{$f(t+1)={num(k)}\\cdot f(t)$}}, con $f(0)={num(a)}$. Hay {'crecimiento' if k > 1 else 'decrecimiento'}.", "M")


def e3_porcentaje(r):
    a = r.choice([5, 8, 12, 15, 20]); s = r.choice([1, -1])
    k = 1 + s * a / 100
    return E("Escribe la forma recursiva del modelo e indica el factor de cambio.", f"Una población {'aumenta' if s > 0 else 'disminuye'} un ${a}\\%$ cada año y hoy es de ${num(2000)}$ individuos.",
             f"Factor ${num(k)}$: \\ro{{$P(t+1)={num(k)}\\cdot P(t)$}}, $P(0)=2{{.}}000$.", "M", "Modelar")


def e3_tabla(r):
    f0 = r.choice([10, 20, 40]); k = r.choice([2, 3, 0.5])
    return E("Completa la tabla de la sucesión definida de forma recursiva.", f"$f(0)={f0}$ y $f(t+1)={num(k)}\\cdot f(t)$, para $t=0$ a $t=4$.",
             f"${', '.join(num(f0 * k ** t) for t in range(5))}$.", "B", "Representar")


def e4_monto(r):
    C = r.choice([100000, 250000, 500000, 1000000]); t = r.choice([3, 4, 5, 6, 8]); n = r.choice([3, 4, 5])
    return E("Calcula el monto final con interés compuesto.", f"Capital ${p(C)}$ al ${t}\\%$ anual compuesto durante ${n}$ años.",
             f"$M={p(C)}\\cdot{num(1 + t / 100)}^{{{n}}}\\approx\\ro{{{p(C * (1 + t / 100) ** n)}}}$.", "M")


def e4_interes(r):
    C = r.choice([200000, 300000, 600000]); t = r.choice([4, 5, 6]); n = r.choice([2, 3])
    M = C * (1 + t / 100) ** n
    return E("Calcula cuánto interés se gana con interés compuesto.", f"Se depositan ${p(C)}$ al ${t}\\%$ anual compuesto durante ${n}$ años.",
             f"$M\\approx{p(M)}$; interés \\ro{{${p(M - C)}$}}.", "M")


def e4_capital(r):
    M = r.choice([1000000, 2000000, 5000000]); t = r.choice([5, 8, 10]); n = r.choice([2, 3])
    return E("Calcula el capital inicial necesario.", f"¿Cuánto hay que depositar hoy al ${t}\\%$ anual compuesto para tener ${p(M)}$ en ${n}$ años?",
             f"$C=\\dfrac{{{p(M)}}}{{{num(1 + t / 100)}^{{{n}}}}}\\approx\\ro{{{p(M / (1 + t / 100) ** n)}}}$.", "A")


def e4_tabla(r):
    C, t = r.choice([100000, 200000]), r.choice([10, 20])
    return E("Completa una tabla con el monto al final de cada año.", f"${p(C)}$ al ${t}\\%$ anual compuesto, durante $3$ años.",
             "; ".join(f"año {k}: ${p(C * (1 + t / 100) ** k)}$" for k in (1, 2, 3)) + ".", "B", "Representar")


def e4_compara(r):
    C, t, n = r.choice([100000, 500000]), r.choice([6, 8]), r.choice([5, 10])
    s, c = C * (1 + t / 100 * n), C * (1 + t / 100) ** n
    return E("Compara el monto con interés simple y con interés compuesto.", f"${p(C)}$ al ${t}\\%$ anual durante ${n}$ años.",
             f"Simple: ${p(s)}$. Compuesto: ${p(c)}$. El compuesto da \\ro{{${p(c - s)}$}} más.", "M", "Argumentar")


def e4_duplica(r):
    t = r.choice([5, 6, 8, 10, 12])
    n = next(k for k in range(1, 50) if (1 + t / 100) ** k >= 2)
    return E("Calcula probando años, sin logaritmos, en cuántos años se duplica el capital.", f"Interés compuesto del ${t}\\%$ anual.",
             f"$(1{{,}}{t:02d})^{{{n - 1}}}\\approx{num(round((1 + t / 100) ** (n - 1), 3))}<2$ y $(1{{,}}{t:02d})^{{{n}}}\\approx{num(round((1 + t / 100) ** n, 3))}\\ge2$: \\ro{{{n} años}}.", "A")


def e4_mensual(r):
    C, t = r.choice([100000, 300000]), r.choice([1, 2])
    return E("Calcula el monto con interés compuesto mensual.", f"${p(C)}$ al ${t}\\%$ mensual compuesto durante $12$ meses.",
             f"$M={p(C)}\\cdot{num(1 + t / 100)}^{{12}}\\approx\\ro{{{p(C * (1 + t / 100) ** 12)}}}$.", "M")


def e4_tasa(r):
    C, t, n = r.choice([100000, 400000]), r.choice([5, 10]), 2
    M = C * (1 + t / 100) ** 2
    return E("Encuentra la tasa anual de interés compuesto.", f"Un capital de ${p(C)}$ se convirtió en ${p(M)}$ en $2$ años.",
             f"$(1+i)^2=\\dfrac{{{p(M)}}}{{{p(C)}}}={num(round(M / C, 4))}$, $1+i={num(1 + t / 100)}$: \\ro{{${t}\\%$}}.", "A")


def e4_depreciacion(r):
    V, t, n = r.choice([8000000, 12000000]), r.choice([10, 15, 20]), r.choice([3, 4])
    return E("Calcula el valor después de la depreciación compuesta.", f"Un auto de ${p(V)}$ pierde el ${t}\\%$ de su valor cada año. ¿Cuánto vale después de ${n}$ años?",
             f"${p(V)}\\cdot{num(1 - t / 100)}^{{{n}}}\\approx\\ro{{{p(V * (1 - t / 100) ** n)}}}$.", "M", "Modelar")


def e5_tipo(r):
    a, k = r.choice([200, 500, 1000]), r.choice([1.04, 0.96, 1.5, 0.7, 2])
    return E("Indica si hay crecimiento o decrecimiento exponencial y en qué porcentaje por período.", f"$f(t)={num(a)}\\cdot{num(k)}^t$",
             f"{'Crecimiento' if k > 1 else 'Decrecimiento'} del ${num(round(abs(k - 1) * 100, 1))}\\%$ por período.", "B")


def e5_mitad(r):
    a = r.choice([800, 1600, 3200])
    return E("Escribe el modelo y calcula lo pedido.", f"Una sustancia de ${a}$ mg pierde la mitad de su masa cada hora. ¿Cuánto queda después de $4$ horas?",
             f"$m(t)={a}\\cdot0{{,}}5^t$; $m(4)=\\ro{{{num(a / 16)}}}$ mg.", "M", "Modelar")


def e5_compara(r):
    return E("Compara el crecimiento de los dos modelos y explica cuál crece más rápido a largo plazo.", f"$f(t)={r.choice([100, 500])}+20t$ y $g(t)=10\\cdot1{{,}}2^t$.",
             "El lineal suma lo mismo cada período; el exponencial multiplica. Aunque al inicio el lineal sea mayor, a largo plazo el exponencial lo supera.", "M", "Argumentar")


PLANTILLAS = {3: {"ej": [e3_recursiva, e3_explicita, e3_factor, e3_porcentaje, e3_tabla]},
              4: {"ej": [e4_monto, e4_interes, e4_capital, e4_tabla, e4_compara, e4_duplica, e4_mensual, e4_tasa, e4_depreciacion]},
              5: {"ej": [e5_tipo, e5_mitad, e5_compara]}}
