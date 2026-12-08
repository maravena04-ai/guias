"""2M-ALG-EXP · Cambio porcentual constante: ejercicios con gráficos de valores período a período."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from comun import (A, NOMBRES, D, contexto, enun, plantilla, ro, sol)


def paso_y(vmax):
    for p in (1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000, 2000, 2500, 5000, 10000, 20000, 25000, 50000, 100000):
        if vmax / p <= 8:
            return p
    return 200000


def g_serie(vals, tx="período", ty="valor", unir=False, marcados=None, ancho=5.0):
    """Gráfico de puntos (n, valor) para n = 0, 1, 2, ... con eje y en pasos redondos."""
    n = len(vals) - 1
    py = paso_y(max(vals))
    ymax = py * (math.ceil(max(vals) / py) + 1)
    p = contexto((0, n + 1), (0, ymax), tx, ty, ancho=ancho, alto=3.8, px=1, py=py, mx=1, my=py * (2 if ymax / py > 8 else 1))
    if unir:
        p.curva(lambda x: vals[0] * (vals[1] / vals[0]) ** x, dom=(0, n), punteada=True, grosor=0.6)
    for k, v in enumerate(vals):
        p.punto(k, v, f"${D(v)}$" if marcados is None or k in marcados else None)
    return p


def serie(v0, f, n):
    return [round(v0 * f ** k, 6) for k in range(n + 1)]


def limpio(vals, dec=0):
    return all(abs(v * 10 ** dec - round(v * 10 ** dec)) < 1e-6 for v in vals)


def dat(r, crece=None, n=4):
    """(v0, porcentaje, factor, valores) con valores enteros en los períodos mostrados."""
    for _ in range(500):
        c = crece if crece is not None else r.random() < 0.6
        pct = r.choice([10, 20, 25, 50]) if c else r.choice([10, 20, 25, 50])
        f = 1 + pct / 100 if c else 1 - pct / 100
        v0 = r.choice([100, 200, 400, 800, 1000, 1600, 2000, 3200, 6400, 10000])
        vals = serie(v0, f, n)
        if limpio(vals):
            return v0, pct, f, [int(round(v)) for v in vals], c
    raise RuntimeError


# ================================================================== 01 · Factor de cambio
@plantilla("Factor de cambio en el gráfico", "Calcula el factor de cambio con dos valores consecutivos del gráfico.", habilidad="Resolver problemas")
def e01_factor(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=3)
    m = F(g_serie(vals).figura())
    return {"enunciado": enun("El gráfico muestra una cantidad que cambia en el mismo porcentaje cada período.", m, ["Calcula el factor de cambio.",
            "¿Qué porcentaje aumenta o disminuye por período?"]),
            "solucion": sol(f"$\\dfrac{{{vals[1]}}}{{{vals[0]}}}={ro(D(f))}$", f"{ro(('aumenta ' if c else 'disminuye ') + str(pct) + '\\%')}"),
            "dificultad": "B" if dif == "B" else "M"}


@plantilla("Del factor al valor siguiente", "Usa el factor de cambio para calcular el valor que falta en el gráfico.", actividad="numero_que_falta", habilidad="Resolver problemas")
def e01_falta(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=4)
    k = r.choice([2, 3])
    m = F(g_serie(vals, marcados=[i for i in range(5) if i != k]).figura())
    return {"enunciado": enun(f"En el gráfico falta el rótulo del período ${k}$. ¿Cuál es ese valor? Explica cómo lo calculaste.", m),
            "solucion": f"Factor $={D(f)}$; ${vals[k - 1]}\\cdot{D(f)}={ro(vals[k])}$.", "dificultad": "M"}


@plantilla("Aumento o disminución", "Decide si el gráfico muestra un aumento o una disminución porcentual y si el factor es mayor o menor que 1.", habilidad="Argumentar")
def e01_signo(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=4)
    m = F(g_serie(vals, marcados=[0, 1]).figura())
    return {"enunciado": enun("Observa el gráfico.", m, ["¿Muestra un aumento o una disminución?", "¿El factor de cambio es mayor o menor que $1$? ¿Cuánto vale?"]),
            "solucion": sol(ro("un aumento" if c else "una disminución"), f"{ro('mayor' if c else 'menor')} que $1$: ${ro(D(f))}$"), "dificultad": "B"}


# ================================================================== 02 · Cambio porcentual repetido
@plantilla("Varios períodos seguidos", "Calcula el cambio total después de varios períodos usando el factor.", actividad="practica", habilidad="Resolver problemas")
def e02_total(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=4)
    m = F(g_serie(vals[:3], marcados=[0, 1, 2]).figura())
    return {"enunciado": enun(f"El gráfico muestra los primeros períodos de un cambio de {'aumento' if c else 'disminución'} constante.", m,
                              ["¿Cuál será el valor en el período $4$?", "¿En qué porcentaje cambió en total entre el período $0$ y el $4$?"]),
            "solucion": sol(f"${v0}\\cdot{D(f)}^4={ro(vals[4])}$", f"{ro(D(abs(vals[4] / v0 - 1) * 100) + '\\%')} de {'aumento' if c else 'disminución'}"),
            "dificultad": "M"}


@plantilla("Detecta el error: porcentajes que se suman", "Explica el error del razonamiento usando el gráfico.", actividad="detecta_el_error", habilidad="Argumentar")
def e02_error(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=True, n=3)
    m = F(g_serie(vals).figura())
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"{nom} dice que, como cada período aumenta un ${pct}\\%$, en tres períodos aumentó un ${3 * pct}\\%$.", m),
            "solucion": f"Cada aumento se aplica sobre el valor anterior: ${v0}\\to{vals[3]}$ es un aumento de "
                        f"{ro(D((vals[3] / v0 - 1) * 100) + '\\%')}, más que el ${3 * pct}\\%$.", "dificultad": "M"}


@plantilla("Compara dos cambios repetidos", "Compara las dos series del gráfico.", habilidad="Argumentar")
def e02_compara(r, F, dif):
    v0 = r.choice([1000, 2000])
    s1 = serie(v0, 1.2, 4)
    s2 = [v0 + v0 * 0.2 * k for k in range(5)]
    py = paso_y(max(s1))
    p = contexto((0, 5), (0, py * (math.ceil(max(s1) / py) + 1)), "año", "\\$", alto=3.8, px=1, py=py, mx=1, my=py * 2)
    for k in range(5):
        p.punto(k, s1[k])
        p.punto(k, s2[k], abierto=True)
    m = F(p.figura())
    return {"enunciado": enun(f"Los puntos llenos muestran un ahorro que crece $20\\%$ anual sobre lo acumulado; los vacíos, uno que crece $20\\%$ del monto inicial cada año.", m,
                              ["¿Cuál crece más rápido? ¿Por qué?", "¿Cuánto hay en cada caso en el año $4$?"]),
            "solucion": sol(f"{ro('El de los puntos llenos')}: el $20\\%$ se calcula sobre un monto cada vez mayor.",
                            f"llenos: ${ro(D(s1[4]))}$; vacíos: ${ro(D(s2[4]))}$"), "dificultad": "A"}


# ================================================================== 03 · Forma recursiva
@plantilla("Regla recursiva desde el gráfico", "Escribe la regla recursiva que genera los valores del gráfico.", habilidad="Modelar")
def e03_regla(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=4)
    m = F(g_serie(vals).figura())
    return {"enunciado": enun("Escribe la forma recursiva $a_{n}=k\\cdot a_{n-1}$ con su valor inicial.", m),
            "solucion": f"${ro(f'a_0={v0}')}$ y ${ro(f'a_n={D(f)}\\cdot a_{{n-1}}')}$.", "dificultad": "M"}


@plantilla("Sigue la regla recursiva", "Usa la regla recursiva para continuar el gráfico.", actividad="practica", habilidad="Resolver problemas")
def e03_continua(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=4)
    m = F(g_serie(vals[:3]).figura())
    return {"enunciado": enun(f"Los valores siguen la regla $a_n={D(f)}\\cdot a_{{n-1}}$.", m, ["Calcula $a_3$ y $a_4$.", "¿Qué porcentaje de cambio representa la regla?"]),
            "solucion": sol(f"$a_3={ro(vals[3])}$, $a_4={ro(vals[4])}$", ro(('aumento' if c else 'disminución') + f' de {pct}\\%')), "dificultad": "B" if dif == "B" else "M"}


@plantilla("¿Qué regla corresponde?", "Elige la regla recursiva que corresponde al gráfico y justifica.", habilidad="Argumentar")
def e03_cual(r, F, dif):
    v0, pct, f, vals, c = dat(r, n=3)
    m = F(g_serie(vals).figura())
    falsas = [f"a_n=a_{{n-1}}{'+' if c else '-'}{pct}", f"a_n={D(2 - f if c else 1 + pct / 100)}\\cdot a_{{n-1}}"]
    opc = [f"a_n={D(f)}\\cdot a_{{n-1}}"] + falsas
    r.shuffle(opc)
    return {"enunciado": enun(f"¿Cuál de las reglas ${opc[0]}$, ${opc[1]}$ o ${opc[2]}$ genera los valores del gráfico (con $a_0={v0}$)?", m),
            "solucion": f"${ro(f'a_n={D(f)}\\cdot a_{{n-1}}')}$: ${v0}\\cdot{D(f)}={vals[1]}$.", "dificultad": "M"}


# ================================================================== 04 · Interés compuesto
@plantilla("Interés compuesto en el gráfico", "Lee el gráfico del ahorro y calcula la tasa de interés.", habilidad="Resolver problemas")
def e04_tasa(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=True, n=3)
    m = F(g_serie(vals, tx="año", ty="saldo (\\$)").figura())
    return {"enunciado": enun("El gráfico muestra el saldo de un depósito con interés compuesto anual.", m, ["¿Cuál fue el depósito inicial?",
            "¿Cuál es la tasa de interés anual?", "¿Cuánto interés se ganó en total en los tres años?"]),
            "solucion": sol(f"${ro(v0)}$", ro(f"{pct}\\%"), f"${vals[3]}-{v0}={ro(vals[3] - v0)}$"), "dificultad": "B" if dif == "B" else "M"}


@plantilla("Fórmula del interés compuesto", "Escribe la fórmula del saldo y úsala para un año que no aparece en el gráfico.", habilidad="Modelar")
def e04_formula(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=True, n=3)
    m = F(g_serie(vals, tx="año", ty="saldo (\\$)").figura())
    n = r.choice([5, 6])
    return {"enunciado": enun("El gráfico muestra un ahorro con interés compuesto.", m, ["Escribe la fórmula $C(t)=C_0\\cdot(1+i)^t$ del saldo.",
            f"Calcula el saldo en el año ${n}$."]),
            "solucion": sol(f"${ro(f'C(t)={v0}\\cdot {D(f)}^t')}$", f"${ro(D(round(v0 * f ** n, 2)))}$"), "dificultad": "M" if dif != "A" else "A"}


@plantilla("Simple o compuesto", "Decide qué serie corresponde a interés simple y cuál a interés compuesto.", habilidad="Argumentar")
def e04_simple(r, F, dif):
    v0 = r.choice([1000, 2000, 4000])
    i = r.choice([0.1, 0.2, 0.25])
    s1 = serie(v0, 1 + i, 4)
    s2 = [v0 * (1 + i * k) for k in range(5)]
    py = paso_y(max(s1))
    p = contexto((0, 5), (0, py * (math.ceil(max(s1) / py) + 1)), "año", "saldo (\\$)", alto=3.8, px=1, py=py, mx=1, my=py * 2)
    for k in range(5):
        p.punto(k, s1[k])
        p.punto(k, s2[k], abierto=True)
    m = F(p.figura())
    return {"enunciado": enun(f"Los puntos llenos y los vacíos muestran dos depósitos de ${v0}$ pesos al ${int(i * 100)}\\%$ anual.", m,
                              ["¿Cuáles corresponden a interés compuesto? Explica.", "¿Cuál es la diferencia entre los saldos al año $4$?"]),
            "solucion": sol(f"{ro('los llenos')}: el aumento crece cada año (en los vacíos aumenta siempre ${D(v0 * i)}$)", f"${ro(D(s1[4] - s2[4]))}$ pesos"),
            "dificultad": "A"}


# ================================================================== 05 · Crecimiento y decrecimiento exponencial
@plantilla("¿Crecimiento o decrecimiento exponencial?", "Clasifica cada gráfico como crecimiento o decrecimiento exponencial.", habilidad="Representar")
def e05_paneles(r, F, dif):
    tipos = [True, False, r.choice([True, False]), r.choice([True, False])]
    r.shuffle(tipos)
    pl = []
    for t in tipos:
        f = r.choice([1.2, 1.5, 2]) if t else r.choice([0.5, 0.6, 0.8])
        q = A.Plano((0, 5), (0, 10), ux=2.9 / 5, uy=2.9 / 10, paso=(1, 1), marcas=(1, 2), titulos=("$n$", "$y$"))
        v0 = 1 if t else 9
        for k in range(6):
            if v0 * f ** k <= 10:
                q.punto(k, v0 * f ** k)
        pl.append(q)
    m = F(A.paneles(pl))
    return {"enunciado": enun("Cada gráfico muestra una cantidad que cambia en un porcentaje constante.", m),
            "solucion": " ".join(f"{n}: {ro('crecimiento' if t else 'decrecimiento')}." for n, t in zip(["I", "II", "III", "IV"], tipos)), "dificultad": "B"}


@plantilla("Depreciación de un objeto", "Lee el gráfico de la depreciación y responde.", actividad="problema_rutinario", habilidad="Modelar")
def e05_deprec(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=False, n=4)
    obj = r.choice(["un auto", "un computador", "una máquina", "un celular"])
    m = F(g_serie(vals, tx="año", ty="valor (miles de \\$)").figura())
    return {"enunciado": enun(f"El gráfico muestra el valor de {obj} (en miles de pesos) que pierde el mismo porcentaje cada año.", m,
                              ["¿Qué porcentaje pierde cada año?", "Escribe la función del valor $V(t)$.", "¿Llegará a valer $0$? Explica."]),
            "solucion": sol(ro(f"{pct}\\%"), f"${ro(f'V(t)={v0}\\cdot {D(f)}^t')}$", f"{ro('No')}: cada año conserva el ${100 - pct}\\%$ de lo que valía, nunca llega a $0$."),
            "dificultad": "M"}


@plantilla("Población que crece", "Usa el gráfico para modelar la población y estimar un valor futuro.", actividad="problema_rutinario", habilidad="Modelar")
def e05_poblacion(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=True, n=3)
    m = F(g_serie(vals, tx="semana", ty="individuos").figura())
    return {"enunciado": enun("El gráfico muestra la cantidad de individuos de una colonia de insectos.", m, ["¿En qué porcentaje crece por semana?",
            "Escribe la función $P(n)$.", "¿Cuántos habrá en la semana $5$?"]),
            "solucion": sol(ro(f"{pct}\\%"), f"${ro(f'P(n)={v0}\\cdot {D(f)}^n')}$", f"${ro(D(round(v0 * f ** 5, 2)))}$"), "dificultad": "M"}


# ================================================================== 06 · Resolución de problemas
@plantilla("¿Cuándo se supera la meta?", "Usa el gráfico y el factor de cambio para encontrar el período pedido.", actividad="problema_no_rutinario", habilidad="Resolver problemas")
def e06_meta(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=True, n=3)
    meta = v0 * r.choice([2, 3])
    n = next(k for k in range(1, 40) if v0 * f ** k >= meta)
    m = F(g_serie(vals).figura())
    return {"enunciado": enun(f"La cantidad del gráfico sigue creciendo igual. ¿En qué período supera por primera vez ${meta}$?", m),
            "solucion": f"Con factor ${D(f)}$: en el período $n={ro(n)}$ vale ${D(round(v0 * f ** n, 2))}$.", "dificultad": "A"}


@plantilla("Descuentos sucesivos", "Lee los precios en el gráfico y responde sobre los descuentos.", actividad="problema_rutinario", habilidad="Resolver problemas")
def e06_descuentos(r, F, dif):
    v0, pct, f, vals, c = dat(r, crece=False, n=3)
    m = F(g_serie(vals, tx="rebaja", ty="precio (\\$)").figura())
    return {"enunciado": enun("Una tienda rebaja un producto varias veces, siempre en el mismo porcentaje.", m, ["¿De qué porcentaje es cada rebaja?",
            "¿Qué porcentaje del precio original se descontó en total después de tres rebajas?"]),
            "solucion": sol(ro(f"{pct}\\%"), f"${vals[3]}$ es el {D(vals[3] / v0 * 100)}\\% de ${v0}$: se descontó {ro(D(100 - vals[3] / v0 * 100) + '\\%')}"),
            "dificultad": "M"}


@plantilla("Vida media de un medicamento", "Lee el gráfico de la cantidad de medicamento y responde.", actividad="problema_rutinario", habilidad="Modelar")
def e06_medicamento(r, F, dif):
    v0 = r.choice([400, 800, 1600])
    vals = serie(v0, 0.5, 4)
    m = F(g_serie([int(v) for v in vals], tx="período (4 h)", ty="mg").figura())
    return {"enunciado": enun(f"La cantidad de un medicamento en la sangre baja a la mitad cada $4$ horas. El gráfico muestra la cantidad cada $4$ horas.", m,
                              ["¿En qué porcentaje disminuye cada período?", "¿Cuántos mg quedan después de $24$ horas?"]),
            "solucion": sol(ro("50\\%"), f"$24$ h son $6$ períodos: ${v0}\\cdot 0{{,}}5^6={ro(D(v0 * 0.5 ** 6))}$ mg"), "dificultad": "A" if dif == "A" else "M"}


PLANTILLAS = {
    "01": [e01_factor, e01_falta, e01_signo],
    "02": [e02_total, e02_error, e02_compara],
    "03": [e03_regla, e03_continua, e03_cual],
    "04": [e04_tasa, e04_formula, e04_simple],
    "05": [e05_paneles, e05_deprec, e05_poblacion],
    "06": [e06_meta, e06_descuentos, e06_medicamento],
}
