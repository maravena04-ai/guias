"""respuesta.py · Saca de cada ejercicio una respuesta que la aplicación puede corregir sola.

    analizar(ejercicio) -> {"correccion": "automatica" | "con_pauta",
                            "respuesta": {"partes": [parte, ...], "unidad": str} | None,
                            "motivo": por qué no es automática (solo si es con_pauta)}
    parte = {"tex": LaTeX de la respuesta, "tipo": ..., "valor": número si es numérica,
             "tolerancia": si la solución usa ≈, "incognita": "x" si la respuesta venía como x=...}

Reglas:
- Álgebra marca la respuesta con \\ro{...}: cada \\ro es una parte.
- Verdadero o falso: la solución parte con V o F.
- Si no, la respuesta es la fórmula de la solución (o varias unidas por comas, punto y coma o «y»), tomando lo que
  sigue al último = o ≈. Puede terminar en una unidad o en una aclaración entre paréntesis.
- Es "con_pauta" si el enunciado pide justificar, explicar, representar o dar un ejemplo, si la solución admite
  varias respuestas, o si la respuesta es una frase.
- tipo: entero, decimal, fraccion, numero (otra expresión numérica), raiz, porcentaje, dinero, complejo, par,
  lista, conjunto, intervalo, desigualdad, relacion (<, > o =), vf, opcion (respuesta corta en palabras),
  expresion (algebraica) o texto (no se pudo clasificar)."""
import math
import re
import warnings

from tex_web import _llave

warnings.simplefilter("ignore", SyntaxWarning)

# Pedidos que no tienen una única respuesta escrita. En la instrucción solo cuentan los verbos fuertes, porque
# muchas instrucciones dicen «explica cómo llegaste a la respuesta» aunque la respuesta sea un número.
PAUTA_ENUN = re.compile(r"justific|explic|por qué|porqué|represent|grafic|dibuj|ubica|describ|interpret|inventa|"
                        r"\bcrea\b|redacta|plantea un|da un ejemplo|da dos ejemplos|escribe un número|escribe dos|"
                        r"fundament|analiza|demuestra|construye|traza|completa la tabla|¿qué significa|¿qué ocurre|"
                        r"¿qué observas|¿qué pasa|¿qué conviene|¿cuál conviene|¿conviene|decide|comprueba que|"
                        r"verifica|comprueba|compara\b", re.I)
PAUTA_INSTR = re.compile(r"justific|represent|grafic|dibuj|ubica|traza|construye|inventa|redacta|"
                         r"explica (qué|por qué|el error|cuál)", re.I)
PAUTA_SOL = re.compile(r"por ejemplo|p\. ej|respuesta abierta|varias respuestas|entre otr", re.I)
VF = re.compile(r"verdader|\(V\)|\bV o F\b", re.I)
RELACION = re.compile(r"completa con \$<\$|completa con \$>\$|\$<\$, \$>\$ o", re.I)
UNIDADES = re.compile(r"^\s*(años?|meses|mes|días?|horas?|minutos?|segundos?|s|h|cm|m|km|mm|kg|g|L|ml|mL|"
                      r"personas?|estudiantes?|alumnos?|veces|unidades|u|ohm|pesos|cuotas|períodos|bacterias|capas|"
                      r"décadas|grados|litros?|metros?|kilómetros?|libros?|cajas?|bolsas?|grupos?|filas?|"
                      r"trozos?|partes?|pasos?|entradas?|productos?|kilos?|gramos?)?\s*"
                      r"(\$\^\{?[23]\}?\$)?\s*(\(.*\))?\s*[.]?\s*$")
NUM = r"-?\d{1,3}(?:\{\.\}\d{3})*(?:\{,\}\d+)?|-?\d+(?:\{,\}\d+)?"


def rojos(t):
    out, i = [], 0
    while True:
        k = t.find("\\ro{", i)
        if k < 0:
            return out
        dentro, i = _llave(t, k + 3)
        out.append((dentro, bool(re.search(r"\\approx\s*$", t[:k]))))


def lado_final(f):
    """Lo que sigue al último = o \\approx fuera de llaves, y si fue ≈."""
    n, corte, aprox, i = 0, -1, False, 0
    while i < len(f):
        c = f[i]
        if c == "{":
            n += 1
        elif c == "}":
            n -= 1
        elif n == 0 and c == "=" and f[max(0, i - 1)] not in "<>!\\":
            corte, aprox = i + 1, False
        elif n == 0 and f.startswith("\\approx", i):
            corte, aprox = i + 7, True
        i += 1
    return (f[corte:] if corte >= 0 else f).strip(), aprox


def _tex_a_py(t):
    s = re.sub(r"\\sqrt(\d)", r"\\sqrt{\1}", t)
    s = re.sub(r"\\([dt]?frac)(\d)(\d)", r"\\\1{\2}{\3}", s)
    s = re.sub(r"(?<![\w}])(-?)(\d+)\\[dt]?frac\{(\d+)\}\{(\d+)\}", r"\1(\2+\3/\4)", s)   # número mixto
    s = s.replace("{.}", "")
    s = re.sub(r"(\d)\.(\d{3})(?!\d)", r"\1\2", s)                                   # 14.958 = catorce mil
    s = s.replace("{,}", ".").replace("\\,", "").replace("\\left", "").replace("\\right", "")
    s = re.sub(r"(\d),(\d)", r"\1.\2", s.strip())                              # icomma: 0,4 es decimal
    s = s.replace("\\cdot", "*").replace("\\times", "*").replace(":", "/").replace("\\%", "/100").replace("\\$", "")
    for _ in range(5):
        s = re.sub(r"\\[dt]?frac\{([^{}]*)\}\{([^{}]*)\}", r"((\1)/(\2))", s)
        s = re.sub(r"\\sqrt\[(\d+)\]\{([^{}]*)\}", r"((\2)**(1/(\1)))", s)
        s = re.sub(r"\\sqrt\{([^{}]*)\}", r"((\1)**0.5)", s)
        s = re.sub(r"\^\{([^{}]*)\}", r"**(\1)", s)
    s = re.sub(r"\^(\d)", r"**\1", s)
    s = re.sub(r"\\log_\{?(\w+)\}?\s*\{?([\w.]+)\}?", r"(log(\2)/log(\1))", s)
    s = re.sub(r"\\log\s*\{?([\w.]+)\}?", r"(log(\1)/log(10))", s)
    s = re.sub(r"\\ln\s*\{?([\w.]+)\}?", r"log(\1)", s)
    s = s.replace("\\pi", "pi").replace("{", "(").replace("}", ")").replace(" ", "")
    s = re.sub(r"(\d|\))(\(|pi)", r"\1*\2", s)
    return s


def valor(t):
    s = _tex_a_py(t)
    if not s or re.search(r"[a-zA-Z_\\]", s.replace("pi", "").replace("log", "")):
        return None
    try:
        v = complex(eval(s, {"__builtins__": {}}, {"pi": math.pi, "log": math.log}))
    except Exception:
        return None
    return float(f"{v.real:.10g}") if abs(v.imag) < 1e-12 else None


def complejo(t):
    """a+bi -> (a, b) o None."""
    s = _tex_a_py(t)
    s = re.sub(r"(?<=[\d)])i\b", "*1j", s)
    s = re.sub(r"(?<![\w.])i\b", "1j", s)
    if re.search(r"[a-zA-Z_\\]", s.replace("1j", "")):
        return None
    try:
        v = complex(eval(s, {"__builtins__": {}}, {}))
    except Exception:
        return None
    return float(f"{v.real:.10g}"), float(f"{v.imag:.10g}")


def tipo(t):
    s = t.strip()
    sin = s.replace("\\left", "").replace("\\right", "")
    if re.fullmatch(r"\\text\{[VF]\}|[VF]", s):
        return "vf"
    if s in ("<", ">", "="):
        return "relacion"
    if re.search(r"\\(le|ge|leq|geq|ne|neq)\b|<|>", s):
        return "desigualdad"
    if re.search(r"\\left[\]\[]|\\right[\]\[]|\\infty|^\]|\[$", s):
        return "intervalo"
    if s.startswith("\\{") or "\\varnothing" in s or "\\emptyset" in s or "\\mathbb" in s:
        return "conjunto"
    if re.fullmatch(r"\(\s*[^,()]+(\([^()]*\))?[^,()]*,\s*[^,()]+(\([^()]*\))?[^,()]*\)", sin):
        return "par"
    if re.fullmatch(r"\([^()]*\)(\s*,\s*\([^()]*\))+", sin):
        return "lista"
    if re.fullmatch(r"(%s)(,(\s+|\\ )(%s))+" % (NUM, NUM), s):
        return "lista"
    if "\\$" in s:
        return "dinero"
    if "\\%" in s:
        return "porcentaje"
    if re.search(r"(\d|\}|^|[+-])\\?,?\s*i$", s) and re.fullmatch(r"[-+\d\s{},.\\a-z]*i", s) and "\\" not in s.replace("\\dfrac", "").replace("\\frac", "").replace("\\sqrt", "").replace("\\,", ""):
        return "complejo"
    if re.fullmatch(r"-?\d+,\d+", s):
        return "decimal"
    if re.fullmatch(NUM, s):
        return "decimal" if "{,}" in s else "entero"
    if re.fullmatch(r"-?\\[dt]?frac\{?-?\d+\}?\{?\d+\}?", s):
        return "fraccion"
    if valor(s) is not None:
        return "raiz" if "\\sqrt" in s else "numero"
    if re.search(r"[a-zA-Z]", re.sub(r"\\[a-zA-Z]+", "", s)):
        return "expresion"
    return "texto"


NUMERICOS = {"entero", "decimal", "fraccion", "numero", "raiz", "porcentaje", "dinero"}


def _parte(tex, aprox=False):
    tex = tex.strip().strip("$").strip().rstrip(".,;")
    p = {}
    m = re.fullmatch(r"([a-zA-Z](?:_\{?\w+\}?)?|\([a-z],\s*[a-z]\))\s*=\s*([^=]+)", tex)
    if m:
        p["incognita"], tex = m.group(1), m.group(2).strip()
    if re.fullmatch(r"[Ss]í|[Nn]o", tex) or re.search(r"[a-záéíóúñ]{4,}", re.sub(r"\$[^$]*\$|\\[a-zA-Z]+(\{[^}]*\})?", "", tex)):
        p.update({"tex": tex, "tipo": "opcion"})
        return p
    if "\\pm" in tex:
        vs = [valor(tex.replace("\\pm", x)) for x in "+-"]
        p.update({"tex": tex, "tipo": "dos_valores"})
        if None not in vs:
            p["valores"] = sorted(vs)
        return p
    p.update({"tex": tex, "tipo": tipo(tex)})
    if p["tipo"] == "complejo":
        z = complejo(tex)
        if z:
            p["re"], p["im"] = z
    if p["tipo"] in NUMERICOS:
        v = valor(tex)
        if v is not None:
            p["valor"] = v
            if aprox:
                m = re.search(r"\{,\}(\d+)|,(\d+)\s*$", tex)
                dec = len(m.group(1) or m.group(2)) if m else 0
                p["tolerancia"] = 0.5 * 10 ** -dec
    return p


def _niveles(t):
    """Recorre t y entrega (i, carácter, profundidad de llaves, dentro de $)."""
    n, m, i = 0, False, 0
    while i < len(t):
        c = t[i]
        if c == "\\":
            yield i, t[i:i + 2], n, m
            i += 2
            continue
        if c == "{":
            n += 1
        elif c == "}":
            n -= 1
        elif c == "$":
            m = not m
        yield i, c, n, m
        i += 1


def _primera_oracion(t):
    """Hasta el primer punto seguido de espacio fuera de fórmulas y llaves (lo que sigue suele ser la explicación)."""
    for i, c, n, m in _niveles(t):
        if c == "." and n == 0 and not m and t[i + 1:i + 2] in (" ", ""):
            return t[:i]
    return t


def _clausulas(t):
    out, ini = [], 0
    for i, c, n, m in _niveles(t):
        if c == ";" and n == 0 and not m:
            out.append(t[ini:i])
            ini = i + 1
    out.append(t[ini:])
    return out


def _pauta(motivo):
    return {"correccion": "con_pauta", "respuesta": None, "motivo": motivo}


def _analizar(e):
    instr, enun, sol = e.get("instruccion", ""), e["enunciado"], e["solucion"]
    es_vf = VF.search(instr + enun)
    if not es_vf and (PAUTA_ENUN.search(enun) or PAUTA_INSTR.search(instr)):
        return _pauta("el enunciado pide argumentar o representar")
    if PAUTA_SOL.search(sol):
        return _pauta("hay varias respuestas posibles")
    if "[[fig:" in sol:
        return _pauta("la solución es una figura")
    m = re.match(r"^\s*(\\ro\{)?\s*(V|F|Verdader[oa]|Fals[oa])\b", sol)
    if es_vf and m:
        partes = [{"tex": m.group(2)[0], "tipo": "vf"}]
        resto = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", sol)
        if m.group(2)[0] == "F" and resto:
            c = _parte(lado_final(resto[-1])[0])
            if c["tipo"] != "texto":
                partes.append(dict(c, rol="correccion"))
        return {"correccion": "automatica", "respuesta": {"partes": partes}}
    if RELACION.search(instr + enun):
        f = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", sol)
        if f:
            rel = re.findall(r"(?<![\\a-z])(<|>|=)", re.sub(r"\{[^{}]*\}", "", f[0]))
            if len(set(rel)) == 1:
                return {"correccion": "automatica", "respuesta": {"partes": [{"tex": rel[0], "tipo": "relacion"}]}}
    r = rojos(sol)
    if r:
        # varias cláusulas (separadas por ;) y alguna sin \ro: la respuesta tiene partes en palabras sin marcar
        claus = [c for c in _clausulas(_primera_oracion(sol)) if c.strip()]
        if len(claus) > 1 and any("\\ro{" not in c and re.search(r"[a-záéíóúñ]{4,}", re.sub(r"\$[^$]*\$", "", c)) for c in claus):
            return _pauta("la respuesta tiene varias partes en palabras")
        r = [(y.strip(), ap) for x, ap in r for y in (re.split(r";\s*", x) if ";" in x else [x])]
        r2 = []
        for x, ap in r:
            fs_ = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", x)
            resto_ = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", "", x)
            if len(fs_) > 1 and re.fullmatch(r"[\s,;y]*", resto_):
                r2 += [(f_, ap) for f_ in fs_]
            else:
                r2.append((x, ap))
        r = r2
        partes = [_parte(*lado_final(x.strip("$"))) if "=" in x and not re.match(r"\s*\(?[a-z]", x) else _parte(x, ap)
                  for x, ap in r]
        if all(p["tipo"] != "opcion" or len(p["tex"]) <= 40 for p in partes):
            return {"correccion": "automatica", "respuesta": {"partes": partes}}
        return _pauta("la respuesta es una frase")
    fs = re.findall(r"(?<!\\)\$(.+?)(?<!\\)\$", sol)
    if not fs:
        return _pauta("la solución no tiene fórmula")
    trozos = re.sub(r"(?<!\\)\$(.+?)(?<!\\)\$", "\x00", sol).split("\x00")
    cola = trozos[-1]
    if trozos[0].strip() or not UNIDADES.match(cola):
        return _pauta("la respuesta es una frase")
    if not all(re.fullmatch(r"\s*[,;]?\s*(\\ |\\;|\\quad)?\s*(y|e)?\s*", x) for x in trozos[1:-1]):
        return _pauta("la respuesta es una frase")
    unidad = re.sub(r"\(.*\)", "", cola).strip(" .")
    partes = [_parte(*lado_final(f)) for f in fs]
    if any(p["tipo"] == "texto" for p in partes):
        return _pauta("no pude leer la respuesta")
    res = {"partes": partes}
    if unidad:
        res["unidad"] = unidad
    return {"correccion": "automatica", "respuesta": res}


APROX = re.compile(r"aproxim|redonde|a la décima|a la centésima|a la milésima|estima", re.I)


def analizar(e):
    r = _analizar(e)
    if r["respuesta"] and APROX.search(e.get("instruccion", "") + " " + e["enunciado"]):
        for p in r["respuesta"]["partes"]:
            if "valor" in p and "tolerancia" not in p:
                m = re.search(r"\{,\}(\d+)|,(\d+)\s*$", p["tex"])
                p["tolerancia"] = 0.5 * 10 ** -(len(m.group(1) or m.group(2)) if m else 0)
    return r


FORMA = re.compile(r"amplific|simplific|irreductible|factoriz|notación científica|como potencia|forma binomial|"
                   r"fracción mixta|número mixto|como decimal|como fracción|como porcentaje|racionaliz|"
                   r"descomp|un solo logaritmo|una sola raíz|una sola potencia|forma \$a\+bi\$", re.I)


def analizar_completo(e):
    """analizar() más la forma exigida: la app debe comparar la forma escrita y no solo el valor."""
    r = analizar(e)
    if r["respuesta"]:
        m = FORMA.search(e.get("instruccion", "") + " " + e["enunciado"])
        if m:
            r["respuesta"]["forma_exigida"] = m.group(0).lower()
    return r
