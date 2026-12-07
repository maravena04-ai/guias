"""Regla 30 · 1M-GEO-CONO (pirámide y cono, 1° medio)."""
from util import S


def s1_piramide(r):
    n = r.randint(3, 10)
    return S(f"Una pirámide de base de ${n}$ lados, ¿cuántas caras, vértices y aristas tiene?", f"${n + 1}$ caras, ${n + 1}$ vértices y ${2 * n}$ aristas",
             [(f"${n + 2}$ caras, ${2 * n}$ vértices y ${3 * n}$ aristas", "la confunde con un prisma"), (f"${n}$ caras, ${n + 1}$ vértices y ${2 * n}$ aristas", "olvida la base"), (f"${n + 1}$ caras, ${n}$ vértices y ${n}$ aristas", "olvida el ápice")], "Cumple $C+V-A=2$.", "M")


PLANTILLAS = {1: {"sm": [s1_piramide]}}
