"""
mp.py · Motor de expresiones de @modopaesmate.

Cada expresión se construye UNA sola vez y produce a la vez su LaTeX y su
valor exacto (Fraction), así el solucionario siempre coincide con el
enunciado. Es el núcleo paramétrico que luego usará la plataforma.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q
from math import gcd


# ---------------------------------------------------------------- formato
def miles(n: int) -> str:
    """12000 -> 12.000 (formato chileno)."""
    s = f"{abs(n):,}".replace(",", ".")
    return ("-" if n < 0 else "") + s


def num(n: int) -> str:
    """Entero en LaTeX con separador de miles chileno."""
    s = miles(n)
    return s.replace(".", "{.}")


def fr(q: Q) -> str:
    """Fraction -> LaTeX irreducible (signo fuera de la fracción)."""
    q = Q(q)
    if q.denominator == 1:
        return num(q.numerator)
    s = "-" if q < 0 else ""
    return f"{s}\\dfrac{{{abs(q.numerator)}}}{{{q.denominator}}}"


def mixto(q: Q) -> str:
    q = Q(q)
    s = "-" if q < 0 else ""
    a = abs(q)
    e, r = divmod(a.numerator, a.denominator)
    if r == 0:
        return f"{s}{e}"
    if e == 0:
        return fr(q)
    return f"{s}{e}\\dfrac{{{r}}}{{{a.denominator}}}"


def decimal_info(q: Q):
    """Devuelve (parte_entera, anteperiodo, periodo, signo) de q."""
    q = Q(q)
    sg = "-" if q < 0 else ""
    q = abs(q)
    ent, r = divmod(q.numerator, q.denominator)
    d = q.denominator
    digitos, vistos = [], {}
    while r and r not in vistos:
        vistos[r] = len(digitos)
        r *= 10
        digitos.append(str(r // d))
        r %= d
    if not r:
        return ent, "".join(digitos), "", sg
    i = vistos[r]
    return ent, "".join(digitos[:i]), "".join(digitos[i:]), sg


def dec(q: Q) -> str:
    """Fraction -> decimal en LaTeX con coma, período con \\overline."""
    ent, ante, per, sg = decimal_info(q)
    if not ante and not per:
        return f"{sg}{num(ent)}"
    s = f"{sg}{num(ent)},{ante}"
    if per:
        s += f"\\overline{{{per}}}"
    return s


def tipo_decimal(q: Q) -> str:
    ent, ante, per, sg = decimal_info(q)
    if not per:
        return "finito"
    return "semiperiódico" if ante else "periódico"


# ------------------------------------------------------------ expresiones
class E:
    """Expresión con LaTeX (l), valor (v) y precedencia (p): 3 átomo, 2 producto, 1 suma."""

    def __init__(self, l, v, p=3, neg=False):
        self.l, self.v, self.p, self.neg = l, Q(v), p, neg

    # envoltura con paréntesis cuando corresponde
    def _der(self, p_min):
        if self.neg or self.p < p_min:
            return f"\\left({self.l}\\right)"
        return self.l

    def _izq(self, p_min):
        if self.p < p_min:
            return f"\\left({self.l}\\right)"
        return self.l

    def __add__(self, o):
        o = a(o)
        return E(f"{self.l}+{o._der(2)}", self.v + o.v, 1, self.neg)

    def __sub__(self, o):
        o = a(o)
        return E(f"{self.l}-{o._der(2)}", self.v - o.v, 1, self.neg)

    def __mul__(self, o):
        o = a(o)
        return E(f"{self._izq(2)}\\cdot {o._der(3)}", self.v * o.v, 2, self.neg)

    def __truediv__(self, o):
        o = a(o)
        return E(f"{self._izq(2)}:{o._der(3)}", self.v / o.v, 2, self.neg)

    def __radd__(self, o):
        return a(o) + self

    def __rsub__(self, o):
        return a(o) - self

    def __rmul__(self, o):
        return a(o) * self

    def __rtruediv__(self, o):
        return a(o) / self


def a(x):
    """Convierte int/Fraction/E en E."""
    if isinstance(x, E):
        return x
    x = Q(x)
    return E(fr(x), x, 3, x < 0)


def F(n, d=1):
    return a(Q(n, d))


def M(e, n, d, signo=1):
    """Número mixto e n/d."""
    v = signo * (e + Q(n, d))
    s = "-" if signo < 0 else ""
    return E(f"{s}{e}\\dfrac{{{n}}}{{{d}}}", v, 3, signo < 0)


def D(texto: str):
    """Decimal finito escrito con coma: D('-1,25')."""
    v = Q(texto.replace(",", "."))
    return E(texto.replace(".", "{.}"), v, 3, v < 0)


def PER(ent: str, ante: str, per: str, signo=1):
    """Decimal periódico/semiperiódico: PER('2','3','1') = 2,3\\overline{1}."""
    entero = int(ent)
    if per:
        valor = Q(int(ent + ante + per) - int(ent + ante), int("9" * len(per) + "0" * len(ante)))
    else:
        valor = Q(int(ent + ante), 10 ** len(ante))
    valor *= signo
    s = "-" if signo < 0 else ""
    l = f"{s}{ent},{ante}" + (f"\\overline{{{per}}}" if per else "")
    return E(l, valor, 3, signo < 0)


def P(e):
    """Paréntesis explícitos."""
    e = a(e)
    return E(f"\\left({e.l}\\right)", e.v, 3)


def C(e):
    """Corchetes explícitos."""
    e = a(e)
    return E(f"\\left[{e.l}\\right]", e.v, 3)


def FC(num_e, den_e):
    """Fracción compuesta: numerador y denominador son expresiones."""
    num_e, den_e = a(num_e), a(den_e)
    return E(f"\\dfrac{{{num_e.l}}}{{{den_e.l}}}", num_e.v / den_e.v, 3)


def NEG(e):
    e = a(e)
    return E(f"-{e._der(3)}", -e.v, 1, True)


# ------------------------------------------------------------ potencias
def _root_exact(q: Q, n: int):
    """Raíz n-ésima exacta de un racional positivo, o None."""
    def iroot(k):
        r = round(k ** (1.0 / n))
        for c in (r - 1, r, r + 1):
            if c >= 0 and c ** n == k:
                return c
        return None
    q = Q(q)
    if q < 0:
        if n % 2 == 0:
            return None
        r = _root_exact(-q, n)
        return None if r is None else -r
    a_, b_ = iroot(q.numerator), iroot(q.denominator)
    return None if a_ is None or b_ is None else Q(a_, b_)


def POW(b, n):
    """Potencia b^n (n entero)."""
    b = a(b)
    base = f"\\left({b.l}\\right)" if (b.neg or b.p < 3 or "dfrac" in b.l) else b.l
    return E(f"{base}^{{{n}}}", b.v ** n, 3)


def POWQ(b, m, n):
    """Potencia de exponente racional b^(m/n), con valor exacto si existe."""
    b = a(b)
    base = f"\\left({b.l}\\right)" if (b.neg or b.p < 3 or "dfrac" in b.l) else b.l
    r = _root_exact(b.v, n)
    v = None if r is None else r ** m
    e = E(f"{base}^{{\\frac{{{m}}}{{{n}}}}}", v if v is not None else 0, 3)
    e.exacto = v is not None
    return e


def RAIZ(b, n=2):
    b = a(b)
    r = _root_exact(b.v, n)
    idx = "" if n == 2 else f"[{n}]"
    e = E(f"\\sqrt{idx}{{{b.l}}}", r if r is not None else 0, 3)
    e.exacto = r is not None
    return e


def cientifica(q) -> str:
    """Número en notación científica a{,}bc\\cdot10^{n}."""
    q = Q(q)
    s = "-" if q < 0 else ""
    q = abs(q)
    n = 0
    while q >= 10:
        q /= 10; n += 1
    while q < 1:
        q *= 10; n -= 1
    return f"{s}{dec(q)}\\cdot10^{{{n}}}"


def modelo_area(a_, b_, c_, d_, esc=2.6):
    """TikZ: modelo de área para (a/b)·(c/d) dentro de una unidad."""
    w, h = esc, esc
    t = [r"\begin{tikzpicture}"]
    t.append(rf"\fill[mpazul!25] (0,0) rectangle ({w*a_/b_:.3f},{h});")
    t.append(rf"\fill[mprojo!25] (0,0) rectangle ({w},{h*c_/d_:.3f});")
    t.append(rf"\fill[violet!45] (0,0) rectangle ({w*a_/b_:.3f},{h*c_/d_:.3f});")
    for i in range(1, b_):
        t.append(rf"\draw[gray] ({w*i/b_:.3f},0)--({w*i/b_:.3f},{h});")
    for j in range(1, d_):
        t.append(rf"\draw[gray] (0,{h*j/d_:.3f})--({w},{h*j/d_:.3f});")
    t.append(rf"\draw[thick] (0,0) rectangle ({w},{h});")
    t.append(r"\end{tikzpicture}")
    return "".join(t)
