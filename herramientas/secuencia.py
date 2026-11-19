"""secuencia.py · Ningún ejercicio pide un concepto que se enseña en una temática posterior.

Dentro de cada contenido, las temáticas tienen un orden (01, 02, ...). Si un ejercicio de la temática 01 pide una
adición y la adición se enseña en la 05, el ejercicio pertenece en realidad a la 05: la guía lo pone allí, después de
su teoría. Cada concepto se reconoce por palabras del enunciado (adición, suma, MCD, potencia, ...) y, en el eje
Números, también por la operación escrita ($4+(-6)$, $2-5$, $3\\cdot 4$, ...). La temática que enseña un concepto es la
primera cuyo nombre lo menciona.

Uso: requerida(registro, temáticas_del_contenido) -> temática donde debe ir (la suya o una posterior).
     python3 herramientas/secuencia.py  -> informe de los ejercicios e ítems que cambian de temática."""
import re

# concepto: (nombre en la temática, palabras en el enunciado, operación escrita en Números). Solo operaciones y
# procedimientos que una temática enseña después de otras; no los conceptos que dan nombre al contenido (Pitágoras,
# probabilidad, volumen, potencia, ...), que se usan desde la primera temática aunque una posterior los nombre.
CONCEPTOS = {
    "adicion": (r"adici[óo]n|\bsuma", r"adici[óo]n|\bsuma[rs]?\b|\bsumando|\bsúmal", r"[\d)a-z]\s*\+\s*[\d(a-z\\]"),
    "sustraccion": (r"sustracci[óo]n|\bresta", r"sustracci[óo]n|\bresta[rs]?\b|\brestando", r"[\d)]\s*-\s*[\d(]"),
    "multiplicacion": (r"multiplicaci[óo]n|producto", r"multiplica(?!tivo)|\bproducto", r"\\cdot|\\times"),
    "division": (r"divisi[óo]n\b|cociente", r"\bdivid[ei]\w* (?:por|entre)|divisi[óo]n\b|cociente", r"\\div|\d\s*:\s*\(?-?\d"),
    "mcd": (r"\bMCD\b|m[áa]ximo com[úu]n", r"\bMCD\b|m[áa]ximo com[úu]n divisor", None),
    "mcm": (r"m\.c\.m|m[íi]nimo com[úu]n", r"m\.c\.m|m[íi]nimo com[úu]n m[úu]ltiplo", None),
    "primo": (r"\bprimos?\b", r"\bprimos?\b", None),
    "factorizacion": (r"factores primos|descomposici[óo]n", r"factores primos|descomp[óo]n", None),
    "valor_absoluto": (r"valor absoluto", r"valor absoluto", r"\|"),
    "opuesto": (r"opuesto", r"\bopuesto", None),
    "simplificacion": (r"simplifica", r"simplifica|irreductible", None),
    "amplificacion": (r"amplifica", r"amplifica", None),
}
# la operación escrita delata el concepto solo donde la operación es nueva: con enteros, fracciones y racionales
_OPERA = re.compile(r"-NUM-(?:ENT|FRAC|RAC|DEC)")
_OP_SIMBOLO = {"adicion", "sustraccion", "multiplicacion", "division"}
_MATE = re.compile(r"\$([^$]*)\$")
# nombres de temáticas que no enseñan un concepto aunque lo mencionen (repaso, integración, problemas)
_INTEGRA = re.compile(r"problemas|integraci[óo]n|repaso|combinad|s[íi]ntesis", re.I)


def _texto(x):
    t = x.get("enunciado", "") + " " + " ".join(x.get("alternativas") or [])
    for k in ("columna_a", "columna_b"):
        t += " " + " ".join(map(str, x.get(k) or []))
    return re.sub(r"\[\[fig:[^\]]*\]\]", "", t)


def introduce(temas):
    """concepto -> índice de la temática que lo enseña (la primera cuyo nombre lo menciona y no es de integración)."""
    out = {}
    for i, (s, nom) in enumerate(temas):
        if _INTEGRA.search(nom):
            continue
        for c, (rn, _, _) in CONCEPTOS.items():
            if c not in out and re.match(r"(?:" + rn + ")", nom, re.I):  # la temática trata de él: su nombre parte así
                out[c] = i
    return out


def conceptos(x, numeros):
    t = _texto(x)
    hay = {c for c, (_, rt, _) in CONCEPTOS.items() if re.search(rt, t, re.I)}
    if numeros:
        segs = _MATE.findall(t)  # cada fórmula por separado: "$0$, $-2$" no es una resta
        hay |= {c for c, (_, _, rs) in CONCEPTOS.items() if c in _OP_SIMBOLO and rs and any(re.search(rs, m) for m in segs)}
    return hay


def requerida(x, temas, intro=None):
    """Temática donde debe ir el registro x: la suya o la última de las que enseñan un concepto que usa."""
    idx = {s: i for i, (s, _) in enumerate(temas)}
    i = idx.get(x["subtema"])
    if i is None:
        return x["subtema"]
    intro = introduce(temas) if intro is None else intro
    # un concepto que ya nombra esta temática o una anterior no es nuevo (p. ej. "inverso multiplicativo")
    previos = " ".join(n for _, n in temas[:i + 1])
    usa = [c for c in conceptos(x, bool(_OPERA.search(x["subtema"]))) if c in intro
           and not re.search(CONCEPTOS[c][1], previos, re.I)]
    j = max([i] + [intro[c] for c in usa])
    return temas[j][0]


if __name__ == "__main__":
    import collections
    import os
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import armar_guia as A
    nom = A.nombres_subtemas()
    por = collections.defaultdict(list)
    for s, n in sorted(nom.items()):
        por[A.contenido_de(s)].append((s, n))
    tot = collections.Counter()
    filas = []
    for cod, temas in sorted(por.items()):
        _, _, e, i = A.contenido(cod)
        intro = introduce(temas)
        for x in e["ejercicios"] + i["items"]:
            r = requerida(x, temas, intro)
            tot[cod] += 0
            if r != x["subtema"]:
                tot[cod] += 1
                filas.append(f"{x['id']}\t{x['subtema']} -> {r}\t{x['enunciado'][:110]}")
    print("\n".join(filas))
    print(f"\n{len(filas)} registros cambian de temática", file=sys.stderr)
    for c, n in tot.most_common(15):
        print(f"  {c}: {n}", file=sys.stderr)
