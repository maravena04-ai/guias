"""2M-GEO-ESF · Esfera: ejercicios con figura sobre sus elementos y cuerpos semejantes (π ≈ 3,14)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import enun, plantilla, ro, sol
from geo_comun import n, tz


def esfera(R, x0=0.0, rot_r=None, gran=True):
    s = [f"\\draw[thick] ({n(x0)},0) circle ({n(R)});"]
    if gran:
        s += [f"\\draw ({n(x0 - R)},0) arc (180:360:{n(R)} and {n(0.3 * R)});", f"\\draw[oculta] ({n(x0 + R)},0) arc (0:180:{n(R)} and {n(0.3 * R)});"]
    s.append(f"\\fill ({n(x0)},0) circle (1.3pt);")
    if rot_r:
        s.append(f"\\draw ({n(x0)},0) -- ({n(x0 + R * 0.7)},{n(R * 0.71)}) node[midway, above left, font=\\small] {{{rot_r}}};")
    return s


def D(v):
    return f"{v:.2f}".rstrip("0").rstrip(".").replace(".", "{,}")


@plantilla("Elementos de la esfera", "Identifica los elementos de la esfera y calcula la longitud del círculo máximo.", habilidad="Representar")
def e01_elementos(r, F, dif):
    R = r.choice([3, 4, 5, 6, 10])
    s = esfera(1.4, rot_r=f"${R}$ cm") + ["\\node[font=\\small] at (0.2,-0.2) {$O$};", "\\draw[->, thin] (2.0,-0.9) node[right, font=\\small] {I} -- (1.1,-0.35);"]
    m = F(tz(s))
    return {"enunciado": enun("Observa la esfera de centro $O$.", m, [f"¿Qué elemento es el segmento de ${R}$ cm? ¿Cuánto mide el diámetro?",
            "¿Cómo se llama la circunferencia I, que pasa por el centro?", "Calcula su longitud."]),
            "solucion": sol(f"el {ro('radio')}; diámetro ${ro(2 * R)}$ cm", ro("circunferencia máxima"), f"$2\\cdot3{{,}}14\\cdot{R}={ro(D(6.28 * R))}$ cm"), "dificultad": "B"}


@plantilla("Esferas semejantes", "Usa la razón de semejanza para comparar áreas y volúmenes de las esferas.", habilidad="Resolver problemas")
def e04_semejantes(r, F, dif):
    R = r.choice([2, 3, 5])
    k = r.choice([2, 3])
    s = esfera(0.6, rot_r=f"${R}$") + esfera(0.6 * k, x0=0.6 + 0.6 * k + 0.6, rot_r=f"${k * R}$")
    m = F(tz(s))
    return {"enunciado": enun("Dos esferas tienen radios en cm como indica la figura.", m, ["¿Cuál es la razón de semejanza?", "¿Cuántas veces mayor es el área de la superficie de la grande?",
            "¿Cuántas veces mayor es su volumen?"]),
            "solucion": sol(f"$k={ro(k)}$", f"$k^2={ro(k * k)}$", f"$k^3={ro(k ** 3)}$"), "dificultad": "M"}


PLANTILLAS = {"01": [e01_elementos], "04": [e04_semejantes]}
