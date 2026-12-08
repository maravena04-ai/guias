"""Regla 30 · 8B-GEO-ISO (isometrías, 8° básico). Sin figuras: las preguntas se responden con coordenadas."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import E


def e1_orientacion(r):
    t = r.choice([("una traslación", "conserva"), ("una rotación", "conserva"), ("una reflexión", "invierte")])
    return E("Indica si la transformación conserva o invierte la orientación de las figuras y explica.", f"Se aplica {t[0]} a un triángulo $ABC$ cuyos vértices se leen en sentido antihorario.",
             f"{t[0].capitalize()} \\ro{{{t[1]}}} la orientación: los vértices de la imagen se leen en sentido {'antihorario' if t[1] == 'conserva' else 'horario'}.", "M", "Argumentar")


def e1_conserva(r):
    l = r.randint(3, 12); g = r.choice([30, 45, 60, 75])
    return E("Responde usando lo que conserva toda isometría.", f"Un triángulo tiene un lado de ${l}$ cm y un ángulo de ${g}^\\circ$. Se le aplica {r.choice(['una rotación', 'una traslación', 'una reflexión'])}. ¿Cuánto miden ese lado y ese ángulo en la imagen?",
             f"Las isometrías conservan medidas: \\ro{{${l}$ cm y ${g}^\\circ$}}.", "B", "Argumentar")


def e1_es_iso(r):
    k = r.choice([2, 3])
    return E("Decide si la transformación es una isometría y justifica.", f"Una transformación multiplica por ${k}$ las coordenadas de cada punto.",
             f"\\ro{{No es una isometría}}: las distancias se multiplican por ${k}$ (es una homotecia), así que la figura cambia de tamaño.", "M", "Argumentar")


PLANTILLAS = {1: {"ej": [e1_orientacion, e1_conserva, e1_es_iso]}}
