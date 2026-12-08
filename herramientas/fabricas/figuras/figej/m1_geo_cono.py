"""1M-GEO-CONO · Cono: un problema más con figura en cuerpos compuestos (π se deja expresado)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, tz
from geo_dibujo import cilindro, cono


@plantilla("Copas cónicas y una jarra cilíndrica", "Compara el volumen del cono y del cilindro para responder.", actividad="problema_rutinario", habilidad="Modelar")
def k06_copas(r, F, dif):
    rc, hc = r.choice([(3, 8), (4, 9), (3, 10), (4, 6)])
    rj, hj = r.choice([(6, 16), (6, 20), (8, 18)])
    vc = Q(rc * rc * hc, 3)
    vj = rj * rj * hj
    k = 0.16
    s = [cono(0, k * hc, k * rc, -k * hc, base_oculta=False),
         f"\\node[above] at (0,{n(k * hc + 0.1)}) {{$r={rc}$}};", f"\\node[left] at ({n(-k * rc)},{n(k * hc / 2)}) {{$h={hc}$}};",
         cilindro(3.0, 0, k * rj, k * hj), f"\\node[below] at (3.0,-0.35) {{$r={rj}$}};", f"\\node[right] at ({n(3.0 + k * rj)},{n(k * hj / 2)}) {{$h={hj}$}};"]
    m = F(tz(s))
    nom = r.choice(NOMBRES)
    q = vj / vc
    return {"enunciado": enun(f"{nom} llenará copas con forma de cono (medidas en cm) usando la jarra cilíndrica llena.", m,
            ["Calcula el volumen de una copa y el de la jarra (deja $\\pi$ expresado).", "¿Cuántas copas completas puede llenar?"]),
            "solucion": sol(f"copa ${ro(f'{vc}\\pi')}$ cm³, jarra ${ro(f'{vj}\\pi')}$ cm³", f"${vj}\\pi:{vc}\\pi\\approx{float(q):.2f}$".replace(".", "{,}") + f": ${ro(int(q))}$ copas"),
            "dificultad": "M"}


PLANTILLAS = {"06": [k06_copas]}
