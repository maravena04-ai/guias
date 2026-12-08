"""variedad_4m_sm.py · Preguntas de alternativas de variedad para 4° medio (ver variedad.py y variedad_7b_sm.py)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math
from fractions import Fraction as F

from completar_20_plantillas import d, n
from variedad_7b_sm import iii, iii_alts, nom, paso
from variedad_8b import rq


def p_bin(r):
    nn, k = r.randint(4, 6), r.randint(1, 3)
    return paso("M", nom(r), f"calculó $P(X={k})$ para $X\\sim B({nn};\\,0{{,}}5)$:",
                [f"$P(X={k})=\\binom{{{nn}}}{{{k}}}\\,0{{,}}5^{k}\\,0{{,}}5^{{{nn - k}}}$", f"$\\binom{{{nn}}}{{{k}}}={nn * k}$", f"$P={rq(F(nn * k, 2 ** nn))}$"],
                1, f"$\\binom{{{nn}}}{{{k}}}={math.comb(nn, k)}$" if nn * k != math.comb(nn, k) else None)


def p_norm(r):
    mu, s = r.randint(50, 70), r.randint(4, 10)
    x = mu + 2 * s
    return paso("M", nom(r), f"calculó qué porcentaje supera ${x}$ en una normal con $\\mu={mu}$ y $\\sigma={s}$:",
                [f"$z=\\dfrac{{{x}-{mu}}}{{{s}}}=2$", "Entre $z=-2$ y $z=2$ está cerca del $95\\%$.", "Sobre $z=2$ queda el $5\\%$."],
                2, "el $5\\%$ restante se reparte en dos colas: sobre $z=2$ queda cerca del $2{,}5\\%$")


def p_fin(r):
    c, i = r.randint(2, 9) * 100000, r.choice([5, 10])
    return paso("M", nom(r), f"calculó el monto de $\\${n(c)}$ a interés compuesto del ${i}\\%$ anual en $2$ años:",
                [f"$M=C(1+i)^t$", f"$M={n(c)}\\cdot(1+{i})^2$", f"$M={n(c * (1 + i) ** 2)}$"],
                1, f"la tasa va en decimal: $(1+{d(i / 100, 2)})^2$, $M=\\${n(round(c * (1 + i / 100) ** 2))}$")


def p_anal(r):
    h, k, rr = r.randint(1, 5), r.randint(1, 5), r.randint(2, 5)
    return paso("M", nom(r), f"escribió la ecuación de la circunferencia de centro $({h},{k})$ y radio ${rr}$:",
                ["$(x-h)^2+(y-k)^2=r^2$", f"$(x-{h})^2+(y-{k})^2=r^2$", f"$(x-{h})^2+(y-{k})^2={rr}$"], 2, f"el radio va al cuadrado: $={rr * rr}$")


def t_pot(r):
    return iii_alts(r, iii("M", "Respecto de la función $f(x)=x^3$:", ["Es creciente en todo $\\mathbb{R}$.", "Su gráfico es simétrico respecto del eje $Y$.", "Pasa por el origen."], (True, False, True)))


def t_bin(r):
    nn = r.choice([10, 20, 40])
    return iii_alts(r, iii("M", f"Si $X\\sim B({nn};\\,0{{,}}5)$:", [f"$E(X)={nn // 2}$", f"$\\operatorname{{Var}}(X)={rq(F(nn, 4))}$", "Los ensayos son dependientes."], (True, True, False)))


def t_norm(r):
    return iii_alts(r, iii("M", "Respecto de la distribución normal:", ["Es simétrica respecto de su media.", "Su media, mediana y moda coinciden.", "Toma solo valores positivos."], (True, True, False)))


def t_anal(r):
    x1, y1 = r.randint(-4, 4), r.randint(-4, 4)
    dx, dy = r.choice([(3, 4), (6, 8)])
    return iii_alts(r, iii("M", f"Respecto de los puntos $A({x1},{y1})$ y $B({x1 + dx},{y1 + dy})$:",
                           [f"$d(A,B)={int(math.hypot(dx, dy))}$", f"La pendiente de $AB$ es ${rq(F(dy, dx))}$", f"El punto medio es $({x1 + dx},{y1 + dy})$"], (True, True, False)))


def c_fin(r):
    c, i, t = r.randint(2, 9) * 100000, r.choice([4, 6]), r.randint(2, 3)
    return ("M", "Resolver problemas", f"¿Cuánto hay al cabo de ${t}$ años si se depositan $\\${n(c)}$ al ${i}\\%$ anual de interés compuesto?",
            f"$\\${n(round(c * (1 + i / 100) ** t))}$", [(f"$\\${n(c + c * i * t // 100)}$", "usa interés simple"),
                                                        (f"$\\${n(round(c * (1 + i / 100) ** t) - c)}$", "da solo los intereses"),
                                                        (f"$\\${n(round(c * (1 + i / 100) * t))}$", "multiplica por los años en vez de elevar")])


def c_norm(r):
    mu, s = r.choice([(500, 100), (170, 10), (60, 8)])
    return ("M", "Resolver problemas", f"Los puntajes de una prueba siguen una normal de media ${mu}$ y desviación ${s}$. ¿Qué porcentaje aproximado obtiene entre ${mu - s}$ y ${mu + s}$?",
            "$68\\%$", [("$95\\%$", "usa dos desviaciones"), ("$34\\%$", "toma solo un lado de la media"), ("$50\\%$", "supone que es la mitad")])


def c_bin(r):
    nn, p = r.choice([(200, 0.15), (100, 0.3), (50, 0.4)])
    return ("M", "Resolver problemas", f"El ${int(p * 100)}\\%$ de los clientes de una tienda paga con tarjeta. Si llegan ${nn}$ clientes, ¿cuántos se espera que paguen con tarjeta?",
            f"${n(round(nn * p))}$",
            [(f"${int(p * 100)}$", "da el porcentaje"), (f"${nn - int(nn * p)}$", "calcula los que no pagan con tarjeta"), (f"${d(math.sqrt(nn * p * (1 - p)), 1)}$", "calcula la desviación estándar")])


PLANTILLAS = {
    "4M-EST-BIN-03": [p_bin], "4M-EST-BIN-05": [c_bin], "4M-EST-BIN-01": [t_bin],
    "4M-EST-NORM-08": [p_norm, c_norm], "4M-EST-NORM-03": [t_norm],
    "4M-NUM-FIN-02": [p_fin], "4M-NUM-FIN-08": [c_fin],
    "4M-GEO-ANAL-04": [p_anal], "4M-GEO-ANAL-01": [t_anal],
    "4M-ALG-POT-03": [t_pot],
}
