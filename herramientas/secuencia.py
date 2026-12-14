"""secuencia.py · Ningún ejercicio pide un concepto que se enseña en una temática posterior.

Dentro de cada contenido, las temáticas tienen un orden (01, 02, ...). Si un ejercicio de la temática 01 pide una
adición y la adición se enseña en la 05, el ejercicio pertenece en realidad a la 05: la guía lo pone allí, después de
su teoría. Cada concepto se reconoce por palabras del enunciado (adición, suma, MCD, potencia, ...) y, en el eje
Números, también por la operación escrita ($4+(-6)$, $2-5$, $3\\cdot 4$, ...). La temática que enseña un concepto es la
primera cuyo nombre lo menciona.

Uso: requerida(registro, temáticas_del_contenido) -> temática donde debe ir (la suya o una posterior).
     python3 herramientas/secuencia.py  -> informe de los ejercicios e ítems que cambian de temática."""
import json
import os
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


# ===================================================================================================================
# Orden académico entre temáticas y entre contenidos (regla 42 de docs/REGLAS_GUIAS.md, pedido del docente 08-12-2026)
# Un concepto se enseña en la primera temática cuyo nombre lo nombra («Seno, coseno y tangente» enseña la tangente).
# Un ejercicio no puede usar un concepto que se enseña en una temática posterior de su contenido ni en un contenido
# que la guía trae después. Solo cuentan los conceptos de la lista VOCABULARIO (palabras técnicas que no se usan en
# el lenguaje de todos los días); los que el estudiante ya trae de niveles anteriores no cuentan, salvo SIEMPRE.
import unicodedata as _ud

# raíz -> True si la palabra debe ser exactamente esa (con o sin plural); False si basta que empiece así
VOCABULARIO = {
    "seno": True, "coseno": True, "tangente": False, "trigonometr": False, "elevacion": True, "depresion": True,
    "vector": False, "modulo": True, "componente": True, "unitario": True, "paralelismo": True,
    "volumen": True, "volumenes": True, "arquimedes": True, "hipotenusa": True, "cateto": True, "pitagoras": True,
    "homotecia": True, "bisectriz": True, "mediatriz": True, "baricentro": True, "ortocentro": True,
    "circuncentro": True, "incentro": True, "transversal": False, "congruencia": True, "isometria": True,
    "traslacion": True, "rotacion": True, "reflexion": True, "logaritmo": False, "exponencial": False,
    "discriminante": True, "parabola": True, "pendiente": True, "dominio": True, "recorrido": True, "percentil": True,
    "cuartil": True, "varianza": True, "desviacion": True, "factorial": True, "permutacion": True, "binomial": True,
    "generatriz": True, "apotema": True, "esfera": False, "cono": True, "cilindro": True, "piramide": True,
    "prisma": True, "criba": True, "primo": True, "primos": True,
    # revisión de la guía de 2° medio de álgebra (08-12-2026)
    "canonica": True, "preimagen": True, "preimagene": True, "concavidad": True, "recursiva": True, "recursivo": True,
    "compuesto": False, "completacion": True, "factorizacion": True, "parametro": True, "dilatacion": True,
    "contraccion": True, "vertice": True,
}
SIEMPRE = {"volumen", "vector", "componente", "paralelismo"}
# Conceptos automáticos (herramientas/conceptos.py): palabras técnicas de los nombres de todas las temáticas
_AUTO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "curriculo", "conceptos_auto.json")
if os.path.exists(_AUTO):
    for _w in json.load(open(_AUTO, encoding="utf-8"))["conceptos"]:
        VOCABULARIO.setdefault(_w, True)
# Señales: conceptos que se reconocen por la forma del enunciado. clave -> (patrón en el enunciado, patrón en el
# nombre de la temática que lo enseña)
_SENALES = {
    "@escalar": (r"(?<![\w.{^_])\d+\s*\\vec|\\cdot\s*\\vec|\d\s*\\overrightarrow|\b[kλ]\s*\\vec|\\lambda\s*\\vec",
                 r"producto por un escalar"),
    "@tangente": (r"\\tan\b", r"tangente"),
    "@seno": (r"\\(sin|cos)\b|\\operatorname\{sen\}", r"\bseno\b"),
    "@fundir": (r"\b(fund[eiea]\w*|fusi[oó]n\w*|derrit\w*)\b", r"cuerpos compuestos|fusion"),
    "@combinacion": (r"combinaci[oó]n lineal", r"combinacion lineal"),
    "@cientifica": (r"notaci[oó]n cient[ií]fica", r"notacion cientifica"),
    # una función escrita como a(x-h)^2+k está en forma canónica (revisión del 08-12-2026: T24 la usaba antes del T26)
    "@canonica": (r"(f\(x\)|g\(x\)|h\(x\)|\by)\s*=\s*-?\d*(\\dfrac\{\d+\}\{\d+\})?\(x\s*[-+]\s*\d+\)\^2", r"forma canonica"),
}
_PAL = re.compile(r"[a-zñ]{4,}")


def _sin_tilde(t):
    return "".join(c for c in _ud.normalize("NFD", t.lower()) if _ud.category(c) != "Mn")


def _singular(w):
    if w.endswith("es") and w[-3:-2] in "nrldz" and w[:-2] in VOCABULARIO:
        return w[:-2]
    return w[:-1] if w.endswith("s") else w


def conceptos_de(texto):
    """Conceptos de VOCABULARIO que nombra un texto (fuera de las fórmulas)."""
    t = re.sub(r"\$[^$]*\$", " ", _sin_tilde(re.sub(r"\[\[fig:[^\]]*\]\]", "", texto)))
    out = set()
    for w in _PAL.findall(t):
        for cand in (w, _singular(w)):
            if VOCABULARIO.get(cand) is True:
                out.add(cand)
        for raiz, exacta in VOCABULARIO.items():
            if not exacta and w.startswith(raiz):
                out.add(raiz)
    return out


def raices(texto):
    """Conceptos que enseña una temática (los de su nombre)."""
    return conceptos_de(texto)


# Lo que el estudiante ya trae de 1° a 6° básico (el banco empieza en 7° básico): no es materia nueva aunque una
# temática de 7° lo nombre («Multiplicación y división de enteros» no enseña a dividir).
BASICA = set("""adicion sustraccion multiplicacion division fraccion fraccione fraccionario decimal decimale primo primos
divisore multiplo potencia exponente porcentaje frecuencia perimetro grafico""".split())


def conocidas_antes(nivel, nombres):
    """Conceptos de los nombres de temáticas de los niveles anteriores a nivel (7B, 8B, 1M…), más lo de básica."""
    niv = ["7B", "8B", "1M", "2M", "3M", "4M"]
    if nivel not in niv:
        return set(BASICA)
    out = set(BASICA)
    for s, n in nombres.items():
        if s[:2] in niv and niv.index(s[:2]) < niv.index(nivel):
            out |= raices(n)
    return out


def mapa_conceptos(orden, conocidas=()):
    """orden: [(subtema, nombre_temática, título_del_contenido)] en orden académico -> {concepto: posición donde se
    enseña}. Un concepto del título de un contenido que ninguna temática nombra se enseña en su primera temática.
    conocidas: lo que se trae de niveles anteriores."""
    out = {}
    for i, (s, nom, tit) in enumerate(orden):
        for r in raices(nom):
            if r not in conocidas or r in SIEMPRE:
                out.setdefault(r, i)
        for k, (_, pat_nom) in _SENALES.items():
            if re.search(pat_nom, _sin_tilde(nom)):
                out.setdefault(k, i)
    nombrados = set().union(*[raices(n) for _, n, _ in orden]) if orden else set()
    for i, (s, nom, tit) in enumerate(orden):
        if i == 0 or orden[i - 1][2] != tit:
            for r in raices(tit) - nombrados:
                if r not in conocidas or r in SIEMPRE:
                    out.setdefault(r, i)
    return out


def _usados(reg):
    enun = reg.get("enunciado", "")
    return conceptos_de(enun) | {r for r, (pat, _) in _SENALES.items() if re.search(pat, enun)}


def adelantados(reg, pos, intro, orden):
    """Conceptos que el enunciado usa antes de que se enseñen (vacío si respeta el orden). Solo se mira el
    enunciado: una alternativa incorrecta puede nombrar otra cosa sin pedirla."""
    return [f"«{r}» se enseña en {orden[intro[r]][0]} ({orden[intro[r]][1]})"
            for r in sorted(_usados(reg)) if r in intro and intro[r] > pos]


def posicion_requerida(reg, pos, intro, orden):
    """Posición de la temática más avanzada que el enunciado necesita (pos si no adelanta nada)."""
    # «requiere»: el docente indicó la temática donde se enseña lo que pide (revisión de geometría de 7°, 13-12-2026)
    pedida = [k for k, (s, _, _) in enumerate(orden) if s == reg.get("requiere")]
    return max([pos] + pedida + [intro[r] for r in _usados(reg) if r in intro])


def ordenar_guia(registros, conts, subtemas_guia, nombres, titulos, nivel):
    """Regla 42: cada pregunta va en la temática donde ya se enseñó todo lo que pide. Si esa temática no está en la
    guía, la pregunta no se usa. conts: contenidos de la guía en su orden; nombres: {subtema: nombre};
    titulos: {contenido: título}. Devuelve (registros, movidas, quitadas)."""
    orden = [(s, nombres[s], titulos[c]) for c in conts for s in nombres if s.rsplit("-", 1)[0] == c]  # orden del catálogo
    pos = {s: k for k, (s, _, _) in enumerate(orden)}
    intro = mapa_conceptos(orden, conocidas_antes(nivel, nombres))
    out, mov, qui = [], 0, 0
    for x in registros:
        p = pos.get(x["subtema"])
        q = p if p is None else posicion_requerida(x, p, intro, orden)
        if q == p:
            out.append(x)
        elif orden[q][0] in subtemas_guia:
            out.append(dict(x, subtema=orden[q][0]))
            mov += 1
        else:
            qui += 1
    return out, mov, qui
