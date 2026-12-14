"""Ayudas para escribir preguntas tipo PAES con la clave comprobada por código."""
from fractions import Fraction as F
PREG = []

def Q(e, correcta, distractores, x, v=None, calc=None, alg=None, meta=None):
    """e: enunciado; correcta: texto; distractores: [(texto, retroalimentación)] (3);
    x: explicación de la respuesta. v: valores numéricos de las 4 alternativas (correcta primero);
    calc: valor calculado que debe coincidir con v[0]. alg: 4 expresiones en n (correcta primero)
    y meta: expresión objetivo; la correcta debe ser equivalente y las otras no."""
    assert len(distractores) == 3, e
    textos = [correcta] + [d for d, _ in distractores]
    assert len(set(textos)) == 4, ("alternativas repetidas", e)
    assert all(fb for _, fb in distractores), e
    if v is not None:
        assert len(v) == 4 and len(set(v)) == 4, ("valores repetidos", e)
        assert calc is not None and v[0] == calc, ("clave incorrecta", e, v[0], calc)
    if alg is not None:
        ev = lambda s, n: eval(s, {"F": F}, {"n": F(n)})
        ns = [2, 3, 5, 7, 10, -4]
        assert all(ev(alg[0], k) == ev(meta, k) for k in ns), ("clave algebraica", e)
        for a in alg[1:]:
            assert any(ev(a, k) != ev(meta, k) for k in ns), ("distractor equivalente", e, a)
    PREG.append({"e": e, "o": [[correcta, None]] + [list(d) for d in distractores], "x": x})
