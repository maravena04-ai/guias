"""Regla 30 · 4M-ALG-POT (función potencia, 4° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import q
from util import E, S, num


def s2_par(r):
    n = r.choice([2, 4, 6]); x = r.randint(2, 3)
    return S(f"Si $f(x)=x^{{{n}}}$, ¿qué relación hay entre $f({x})$ y $f(-{x})$?", "Son iguales",
             [(f"$f(-{x})=-f({x})$", "la trata como impar"), (f"$f(-{x})=0$", "confunde"), (f"$f(-{x})$ es mayor", "no evalúa")], "Exponente par: la función es par.", "M")


def s2_simetria(r):
    n = r.choice([2, 4, 6])
    return S(f"¿Respecto de qué es simétrica la gráfica de $f(x)=x^{{{n}}}$?", "Del eje $Y$",
             [("Del origen", "la trata como impar"), ("Del eje $X$", "confunde el eje"), ("No tiene simetría", "no conoce la propiedad")], "Es una función par.", "B", "Representar")


def s2_valor(r):
    n = r.choice([2, 4]); x = r.randint(-3, -2)
    return S(f"Si $f(x)=x^{{{n}}}$, ¿cuánto vale $f({x})$?", f"${x ** n}$",
             [(f"${-(x ** n)}$", "deja el signo negativo"), (f"${x * n}$", "multiplica"), (f"${abs(x) * n}$", "multiplica sin signo")], "Exponente par da resultado positivo.", "B") if len({x ** n, -(x ** n), x * n, abs(x) * n}) == 4 else None


def s3_impar(r):
    n = r.choice([3, 5]); x = r.randint(2, 3)
    return S(f"Si $f(x)=x^{{{n}}}$, ¿cuánto vale $f(-{x})$?", f"${-(x ** n)}$",
             [(f"${x ** n}$", "olvida el signo"), (f"${-x * n}$", "multiplica"), (f"${x * n}$", "multiplica sin signo")], "Exponente impar conserva el signo.", "B")


def s3_simetria(r):
    n = r.choice([3, 5, 7])
    return S(f"¿Respecto de qué es simétrica la gráfica de $f(x)=x^{{{n}}}$?", "Del origen",
             [("Del eje $Y$", "la trata como par"), ("Del eje $X$", "confunde el eje"), ("De la recta $y=x$", "confunde con la inversa")], "Es una función impar.", "B", "Representar")


def s3_crece(r):
    n = r.choice([3, 5])
    return S(f"¿Cómo es la función $f(x)=x^{{{n}}}$ en todo su dominio?", "Creciente",
             [("Decreciente", "invierte"), ("Decrece y luego crece", "la confunde con una par"), ("Constante", "confunde")], "Si $x$ aumenta, $x^n$ aumenta para $n$ impar.", "M")


def s3_recorrido(r):
    n = r.choice([3, 5, 7])
    return S(f"¿Cuál es el recorrido de $f(x)=x^{{{n}}}$?", "Todos los números reales",
             [("Los reales no negativos", "la trata como par"), ("Los reales positivos", "olvida el 0 y los negativos"), (f"Los reales mayores que ${n}$", "confunde con el exponente")], "Toma valores positivos y negativos.", "M")


def s4_valor(r):
    n, x = r.choice([1, 2]), r.choice([2, 4, -2, 5])
    v = 1 / x ** n
    return S(f"Si $f(x)=x^{{-{n}}}$, ¿cuánto vale $f({x})$?", f"${q(v) if v == int(v) else ('-' if v < 0 else '') + '\\dfrac{1}{' + str(abs(x) ** n) + '}'}$",
             [(f"${-x * n}$" if x * n != 0 else "$0$", "multiplica por el exponente"), (f"${x ** n}$", "ignora el signo del exponente"), (f"${-(x ** n)}$", "pone el signo al resultado")], "$x^{-n}=\\dfrac{1}{x^n}$.", "M") if len({-x * n, x ** n, -(x ** n)}) == 3 else None


def s4_dominio(r):
    n = r.choice([1, 2, 3])
    return S(f"¿Cuál es el dominio de $f(x)=x^{{-{n}}}$?", "Los reales distintos de $0$",
             [("Todos los reales", "olvida la división por cero"), ("Los reales positivos", "cree que no acepta negativos"), (f"Los reales distintos de ${n}$", "confunde con el exponente")], "No se puede dividir por cero.", "M")


def s4_asintota(r):
    n = r.choice([1, 2])
    return S(f"¿Qué ocurre con $f(x)=x^{{-{n}}}$ cuando $x$ toma valores muy grandes?", "Se acerca a $0$",
             [("Crece sin límite", "la confunde con $x^n$"), ("Se acerca a $1$", "cree que se estabiliza en 1"), ("Se hace negativa", "confunde el signo del exponente")], "$\\dfrac{1}{x^n}$ se achica.", "M")


def s5_coef(r):
    a, n, x = r.choice([2, 3, -2, 0.5]), r.choice([2, 3]), r.randint(1, 3)
    return S(f"La gráfica de $f(x)=ax^{{{n}}}$ pasa por $({x},{q(a * x ** n)})$. ¿Cuánto vale $a$?", f"${q(a)}$",
             [(f"${q(a * x ** n)}$", "da el valor de $y$"), (f"${q(a * x ** n / x)}$" if x != 1 else f"${q(-a)}$", "divide por $x$ y no por $x^n$" if x != 1 else "cambia el signo"), (f"${q(a * x ** n - x ** n)}$", "resta en vez de dividir")], f"$a=\\dfrac{{{q(a * x ** n)}}}{{{x}^{n}}}$.", "M") if len({a, a * x ** n, (a * x ** n / x) if x != 1 else -a, a * x ** n - x ** n}) == 4 else None


def s5_negativo(r):
    a, n = r.choice([-1, -2, -3]), r.choice([2, 4])
    return S(f"Respecto de $y=x^{{{n}}}$, ¿cómo es la gráfica de $y={a if a != -1 else '-'}x^{{{n}}}$?", "Se refleja respecto del eje $X$" + ("" if a == -1 else " y se estira verticalmente"),
             [("Se refleja respecto del eje $Y$", "confunde el eje"), ("Se traslada hacia abajo", "lo confunde con restar"), ("Es la misma gráfica", "ignora el coeficiente")], "Coeficiente negativo: refleja.", "M", "Representar")


def s5_estira(r):
    a = r.choice([2, 3, 4])
    return S(f"Si $f(x)=x^3$ y $g(x)={a}x^3$, ¿cómo se obtiene la gráfica de $g$?", f"Estirando verticalmente la de $f$ por ${a}$",
             [(f"Trasladando la de $f$ ${a}$ unidades hacia arriba", "lo confunde con sumar"), (f"Estirando horizontalmente por ${a}$", "confunde la dirección"), ("Reflejando la de $f$", "confunde con un signo")], "Cada $y$ se multiplica por " + str(a) + ".", "M", "Representar")


def s6_par(r):
    return S("¿Cuál de estas funciones cumple $f(-x)=f(x)$ para todo $x$?", f"$f(x)={r.choice(['2', '3', '-'])}x^{{{r.choice([2, 4])}}}$",
             [("$f(x)=x^3$", "confunde par con impar"), ("$f(x)=2x^5$", "mira el coeficiente"), ("$f(x)=x^{-1}$", "confunde con exponente negativo")], "Exponente par.", "B") if r else None


def e8_modelo(r):
    k, n = r.choice([(2, 2), (0.5, 3), (3, 2)]); x1 = r.randint(2, 4)
    return E("Modela con una función potencia y responde.", f"Una magnitud cumple $y={num(k)}x^{{{n}}}$. ¿Qué pasa con $y$ si $x$ se duplica?",
             f"$y$ se multiplica por $2^{{{n}}}=\\ro{{{2 ** n}}}$.", "M", "Modelar") if x1 else None


PLANTILLAS = {2: {"sm": [s2_par, s2_simetria, s2_valor]}, 3: {"sm": [s3_impar, s3_simetria, s3_crece, s3_recorrido]}, 4: {"sm": [s4_valor, s4_dominio, s4_asintota]},
              5: {"sm": [s5_coef, s5_negativo, s5_estira]}, 6: {"sm": [s6_par]}, 8: {"ej": [e8_modelo]}}
