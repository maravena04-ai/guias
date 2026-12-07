"""Regla 30 · 3M-GEO-CIRC (circunferencia, 3° medio)."""
from util import E


def e1_tangente(r):
    rad, d = r.choice([(3, 5), (5, 13), (8, 17), (6, 10)])
    t = int((d * d - rad * rad) ** 0.5)
    return E("Calcula la longitud del segmento tangente usando que el radio es perpendicular a la tangente.", f"Desde un punto a ${d}$ cm del centro de una circunferencia de radio ${rad}$ cm se traza una tangente.",
             f"$\\sqrt{{{d}^2-{rad}^2}}=\\ro{{{t}}}$ cm.", "M")


def e1_cuerda(r):
    rad, dist = r.choice([(5, 3), (13, 5), (10, 6), (17, 8)])
    m = int((rad * rad - dist * dist) ** 0.5)
    return E("Calcula la longitud de la cuerda usando que la perpendicular desde el centro la divide en dos partes iguales.", f"Una cuerda está a ${dist}$ cm del centro de una circunferencia de radio ${rad}$ cm.",
             f"Media cuerda: $\\sqrt{{{rad}^2-{dist}^2}}={m}$; cuerda \\ro{{${2 * m}$ cm}}.", "M")


PLANTILLAS = {1: {"ej": [e1_tangente, e1_cuerda]}}
