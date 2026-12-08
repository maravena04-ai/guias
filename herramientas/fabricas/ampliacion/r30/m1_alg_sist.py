"""Regla 30 · 1M-ALG-SIST (sistemas de ecuaciones, 1° medio)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from alg import pol
from util import S


def sis(a, b, c, d, e, f):
    return f"\\begin{{cases}}{pol([(a, 'x'), (b, 'y')])}={c}\\\\{pol([(d, 'x'), (e, 'y')])}={f}\\end{{cases}}"



def s3_param(r):
    a, b = r.randint(1, 4), r.randint(1, 4); k = r.randint(2, 3); c = r.randint(1, 9)
    s = f"\\begin{{cases}}{pol([(a, 'x'), (b, 'y')])}={c}\\\\{pol([(k * a, 'x')])}+my={k * c + 1}\\end{{cases}}"
    return S(f"¿Para qué valor de $m$ el sistema ${s}$ no tiene solución?", f"$m={k * b}$",
             [(f"$m={b}$", "no amplifica la ecuación"), (f"$m={k * c + 1}$", "usa el término libre"), (f"$m={-k * b}$", "cambia el signo")], f"Con $m={k * b}$ las rectas son paralelas y distintas.", "A") if len({k * b, b, k * c + 1, -k * b}) == 4 else None


def s3_unica(r):
    a, b = r.randint(1, 4), r.randint(1, 4); k = r.randint(2, 3)
    s = f"\\begin{{cases}}{pol([(a, 'x'), (b, 'y')])}=5\\\\{pol([(k * a, 'x')])}+my=7\\end{{cases}}"
    return S(f"¿Para qué valores de $m$ el sistema ${s}$ tiene solución única?", f"$m\\ne{k * b}$",
             [(f"$m={k * b}$", "invierte la condición"), (f"$m\\ne{b}$", "no amplifica la ecuación"), ("Para todo $m$", "no considera el caso paralelo")], "Solución única si las pendientes son distintas.", "A")


def s3_infinitas(r):
    a, b, c = r.randint(1, 4), r.randint(1, 4), r.randint(1, 9); k = r.randint(2, 4)
    s = f"\\begin{{cases}}{pol([(a, 'x'), (b, 'y')])}={c}\\\\{pol([(k * a, 'x'), (k * b, 'y')])}=n\\end{{cases}}"
    return S(f"¿Para qué valor de $n$ el sistema ${s}$ tiene infinitas soluciones?", f"$n={k * c}$",
             [(f"$n={c}$", "no amplifica el término libre"), (f"$n={k * c + k}$", "suma la constante"), ("Para ningún valor", "no ve que son la misma recta")], "Las dos ecuaciones deben ser equivalentes.", "A") if k * c + k != c else None


def s4_sust(r):
    x, y = r.randint(-5, 5), r.randint(-5, 5); m = r.choice([2, 3, -2]); a, b = r.randint(1, 3), r.randint(1, 3)
    n = y - m * x
    s = f"\\begin{{cases}}y={pol([(m, 'x'), (n, '')])}\\\\{pol([(a, 'x'), (b, 'y')])}={a * x + b * y}\\end{{cases}}"
    return S(f"Al resolver por sustitución, ¿cuál es la solución de ${s}$?", f"$x={x},\\ y={y}$",
             [(f"$x={y},\\ y={x}$", "invierte los valores"), (f"$x={x},\\ y={m * x}$", "olvida el término libre"), (f"$x={-x},\\ y={y}$" if x else f"$x=1,\\ y={y}$", "se equivoca en un signo")], "Se reemplaza $y$ en la segunda ecuación.", "M") if x != y and n else None


def s4_paso(r):
    m, n = r.choice([2, 3, -1]), r.randint(1, 6); a, b, c = r.randint(1, 4), r.randint(1, 4), r.randint(5, 20)
    return S(f"En el sistema $y={pol([(m, 'x'), (n, '')])}$ y ${pol([(a, 'x'), (b, 'y')])}={c}$, al sustituir $y$ se obtiene:", f"${a}x+{b}({pol([(m, 'x'), (n, '')])})={c}$",
             [(f"${a}x+{b}x={c}$", "reemplaza $y$ por $x$"), (f"${a}({pol([(m, 'x'), (n, '')])})+{b}y={c}$", "reemplaza la variable equivocada"), (f"${a}x+{pol([(m, 'x'), (n, '')])}={c}$", "olvida el coeficiente de $y$")], "Se reemplaza $y$ por su expresión.", "M") if b != 1 else None


def s5_igual(r):
    x = r.randint(-5, 5); m1, m2 = r.sample([1, 2, 3, -1, -2], 2); y = r.randint(-5, 5)
    n1, n2 = y - m1 * x, y - m2 * x
    return S(f"Al igualar $y={pol([(m1, 'x'), (n1, '')])}$ e $y={pol([(m2, 'x'), (n2, '')])}$, ¿qué valor se obtiene para $x$?", f"$x={x}$",
             [(f"$x={-x}$" if x else "$x=1$", "despeja con el signo cambiado"), (f"$x={y}$", "da el valor de $y$"), (f"$x={n1 + n2}$", "suma los términos libres")], "Se igualan las expresiones y se despeja $x$.", "M") if len({x, -x if x else 1, y, n1 + n2}) == 4 else None


def s5_paso(r):
    a, b, c, d = r.randint(1, 5), r.randint(1, 9), r.randint(1, 5), r.randint(1, 9)
    if a == c:
        return None
    return S(f"Para resolver por igualación $y={a}x+{b}$ e $y={c}x+{d}$, el primer paso es:", f"${a}x+{b}={c}x+{d}$",
             [(f"${a}x+{c}x={b}+{d}$", "junta términos sin restar"), (f"${a}x+{b}+{c}x+{d}=0$", "suma las ecuaciones"), (f"${a}x={c}x$", "olvida los términos libres")], "Se igualan los segundos miembros.", "B")


PLANTILLAS = {3: {"sm": [s3_param, s3_unica, s3_infinitas]}, 4: {"sm": [s4_sust, s4_paso]}, 5: {"sm": [s5_igual, s5_paso]}}
