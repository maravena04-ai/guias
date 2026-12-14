"""latex.py · Plantillas LaTeX de @modopaesmate: convierten los registros de contenido/ en .tex.

Reproducen exactamente el formato de las fábricas (doc.py, ficha.py, items.py y destacados.py), para que una guía
armada desde los JSON sea idéntica a la que producía el generador. Lo usan armar_guia.py y validar.py."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Ejercicios después de cada explicación (regla 14 de docs/REGLAS_GUIAS.md): los elige el docente, número par de
# 6 a 20, para que queden en filas completas de dos columnas.
EJ_MIN, EJ_MAX = 6, 20


def cantidad_ejercicios(n, donde="ejercicios_por_subtema"):
    """Valida la cantidad de ejercicios que el docente pidió tras una explicación; termina con un mensaje claro."""
    if isinstance(n, bool) or not isinstance(n, int) or not (EJ_MIN <= n <= EJ_MAX) or n % 2:
        raise SystemExit(f"{donde}: {n!r} no es válido. Elige un número par de {EJ_MIN} a {EJ_MAX} "
                         f"(6, 8, 10, …, 20) para que los ejercicios queden en dos columnas.")
    return n
LETRAS = "ABCD"

# Texto de nivel en las plantillas (tarea 2.5: en los datos solo se guarda el código).
NIVEL_TEXTO = {"7B": r"7.\textordmasculine{} básico", "8B": r"8.\textordmasculine{} básico", "1M": r"1.\textordmasculine{} medio",
               "2M": r"2.\textordmasculine{} medio", "3M": r"3.\textordmasculine{} medio", "4M": r"4.\textordmasculine{} medio"}
NIVEL_FICHA = {"7B": (r"$7^\circ$ Básico", r"$7^\circ$ básico"), "8B": (r"$8^\circ$ Básico", r"$8^\circ$ básico"),
               "1M": (r"$1^\circ$ Medio", r"$1^\circ$ medio"), "2M": (r"$2^\circ$ Medio", r"$2^\circ$ medio"),
               "3M": (r"$3^\circ$ Medio", r"$3^\circ$ medio"), "4M": (r"$4^\circ$ Medio", r"$4^\circ$ medio")}

MARCA_FIG = re.compile(r"\[\[fig:([A-Z0-9-]+)\]\]")
_cache_fig = {}


def figura(cod):
    if cod not in _cache_fig:
        fuente = open(rutas.figura(cod, ".tex"), encoding="utf-8").read().rstrip("\n")
        # sin líneas en blanco: la figura puede ir dentro de \textbf{...} (enunciado de un ítem) y una línea en blanco
        # es un fin de párrafo que LaTeX no acepta ahí
        # sin comentarios %: el editorial junta el ejercicio en una línea y un % se comería el resto (07-12-2026)
        sin_com = (re.sub(r"(?<!\\)%.*$", "", linea).rstrip() for linea in fuente.split("\n"))
        _cache_fig[cod] = "\n".join(linea for linea in sin_com if linea.strip())
    return _cache_fig[cod]


_MARCA_INC = re.compile(r"(?:(?<=^)|(?<=[\s:;.,]))(?:([a-h])\)|\((i|ii|iii|iv|v|vi|vii|viii)\))(?=\s)")
_ROMANOS = ["i", "ii", "iii", "iv", "v", "vi", "vii", "viii"]
_SEP = r"(?:\s|\\\\|\\qquad|\\quad|\\;|\\,|\\ |;)"


def _limpia(t):
    t = re.sub(r"^" + _SEP + "+", "", t)
    t = re.sub(_SEP + "+$", "", t)
    return re.sub(r"\s*\\\\\s*", " ", t).strip()


def _tabla_incisos(items):
    filas = []
    for k in range(0, len(items), 2):
        par = items[k:k + 2] + [("", "")] * (2 - len(items[k:k + 2]))
        filas.append(" & ".join(f"\\textbf{{{l}}}\\ {x}" if l else "" for l, x in par) + r"\\")
    return (r"{\renewcommand{\arraystretch}{1.35}\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X"
            r">{\raggedright\arraybackslash}X@{}}" + "".join(filas) + r"\end{tabularx}}")


def incisos(t):
    """Enunciado con incisos en línea (a) ... b) ... o (i) ... (ii) ...): el texto común arriba y los incisos en una
    tabla de dos columnas. Si no hay al menos dos incisos seguidos desde a) o (i), o el enunciado trae figura o tabla,
    queda igual."""
    if not t or "tikzpicture" in t or "tabular" in t:
        return t
    ms = list(_MARCA_INC.finditer(t))
    let = [m for m in ms if m.group(1)]
    rom = [m for m in ms if m.group(2)]
    ok_let = len(let) >= 2 and [m.group(1) for m in let] == list("abcdefgh"[:len(let)])
    ok_rom = len(rom) >= 2 and [m.group(2) for m in rom] == _ROMANOS[:len(rom)]
    usar = sorted((let if ok_let else []) + (rom if ok_rom else []), key=lambda m: m.start())
    if not usar or not ok_let:
        return t
    tramos = [(m, t[m.end():(usar[i + 1].start() if i + 1 < len(usar) else len(t))]) for i, m in enumerate(usar)]
    base = _limpia(t[:usar[0].start()])
    bloques, actual, tipo = [], [], None
    for m, x in tramos:
        tp = "l" if m.group(1) else "r"
        if tp != tipo and actual:
            bloques.append(actual)
            actual = []
        tipo = tp
        actual.append((m.group(0), _limpia(x)))
    bloques.append(actual)
    if len(bloques) == 2 and bloques[0][0][0].endswith(")") and bloques[1][0][0].startswith("("):
        return base + r"\par\nopagebreak\smallskip" + _tabla_unir(bloques[0], bloques[1])
    return base + "".join(r"\par\nopagebreak\smallskip" + _tabla_incisos(b) for b in bloques)


def _tabla_unir(izq, der):
    """Ejercicio de unir: dos columnas enfrentadas, cada elemento con un punto para trazar la línea."""
    filas = []
    for k in range(max(len(izq), len(der))):
        a = f"\\textbf{{{izq[k][0]}}}\\ {izq[k][1]}" if k < len(izq) else ""
        b = f"\\textbf{{{der[k][0]}}}\\ {der[k][1]}" if k < len(der) else ""
        filas.append(f"{a} & {'$\\bullet$' if a else ''} & {'$\\bullet$' if b else ''} & {b}\\\\[6pt]")
    return (r"{\renewcommand{\arraystretch}{1.3}\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X"
            r"c@{\hspace{2.6cm}}c>{\raggedright\arraybackslash}p{0.3\linewidth}@{}}" + "".join(filas) + r"\end{tabularx}}")


def _ro_en_math(s):
    """\\ro{$x$} escrito dentro de una fórmula abre y cierra otra fórmula: LaTeX da error.
    Ahí se deja como \\ro{x} (revisión de 7°, 14-12-2026)."""
    if "\\ro{$" not in s:
        return s
    out, i, en = [], 0, False
    while i < len(s):
        if s.startswith("\\$", i):
            out.append("\\$"); i += 2; continue
        if en and s.startswith("\\ro{$", i):
            j = s.find("$}", i + 5)
            if j > 0:
                out.append("\\ro{" + s[i + 5:j] + "}"); i = j + 2; continue
        if s[i] == "$":
            en = not en
        out.append(s[i]); i += 1
    return "".join(out)


def tx(s):
    """Texto de un registro -> LaTeX: cambia cada marca [[fig:CÓDIGO]] por la fuente de la figura."""
    if s is None:
        return None
    s = MARCA_FIG.sub(lambda m: figura(m.group(1)), _ro_en_math(limpiar_texto(s)))
    # el español de babel ya pone un espacio fino antes de \%: «\,\%» en modo matemático da
    # «Incompatible glue units» (revisión de 2° medio, 14-12-2026)
    s = s.replace("\\,\\%", "\\%")
    # un \\\\ justo después de una figura centrada no tiene línea que terminar: LaTeX da error (revisión de 7°, 14-12-2026)
    return re.sub(r"\\end\{center\}\s*\\\\(?:\[[^\]]*\])?", r"\\end{center}", s)


_TILDE = re.compile(r"(?<![\\A-Za-z])([A-Za-zÁÉÍÓÚÑáéíóúñü]*[ÁÉÍÓÚÑáéíóúñü][A-Za-zÁÉÍÓÚÑáéíóúñü]*)")


def _tildes_math(m):
    """Dentro de una fórmula, una palabra con tilde va como texto (\\text{}): en modo matemático la tilde queda como un
    acento suelto en la capa de texto del PDF («depoˊsito») y se rompe al copiar o buscar (R20, 13-12-2026)."""
    f, out, k = m.group(1), [], 0
    for t in re.finditer(r"\\(?:text|textbf|mathrm|operatorname)\{[^{}]*\}", f):
        out.append(_TILDE.sub(r"\\text{\1}", f[k:t.start()]) + t.group(0))
        k = t.end()
    out.append(_TILDE.sub(r"\\text{\1}", f[k:]))
    return "$" + "".join(out) + "$"


def limpiar_texto(s):
    """Arreglos de escritura que valen para todo lo que se imprime (revisión de la guía de números de 7°, 13-12-2026):
    comillas de LaTeX `` '' → «», palabras con tilde fuera del modo matemático y un salto de línea \\\\ justo antes de
    una figura (LaTeX lo leía como \\\\[medida] y se comía la figura, dejando un «]» suelto)."""
    if not isinstance(s, str):
        return s
    s = s.replace("\\\\[[fig:", "\\\\{}[[fig:").replace("``", "«")
    # '' tras un número es el símbolo de segundos (40°30'15''), no una comilla de cierre (revisión de 7°, 14-12-2026)
    s = re.sub(r"(?<![0-9'$}])''", "»", s)
    # «de \\ro{el eje X}» se lee «de el»: la contracción va fuera del rojo (revisión de 7°, 14-12-2026)
    s = re.sub(r"\bde \\ro\{el ", r"del \\ro{", s)
    if "$" in s and re.search(r"[áéíóúñÁÉÍÓÚÑü]", s):
        s = re.sub(r"(?<!\\)\$([^$]+)\$", _tildes_math, s)
    return s


# =============================================================================== banco de ejercicios (doc.py)
PAPEL = {"carta": "letterpaper", "oficio": "paperwidth=21.6cm,paperheight=33cm"}  # oficio chileno: 21,6 x 33 cm


def _esc(t):
    return "".join("\\" + c if c in "&%#_$" else c for c in t)


def _ruta_logo(logo):
    """Un logo con ruta relativa (por ejemplo plantillas/logos/liceo.png) se busca desde la raíz del repositorio,
    porque pdflatex compila dentro de salida/."""
    if logo and not os.path.isabs(logo):
        return os.path.join(RAIZ, logo).replace(os.sep, "/")
    return logo


def clase(hoja=None, pt=11):
    """\\documentclass, márgenes y modopaes. Sin hoja: carta con margen de 2 cm (documentos del repositorio).
    hoja (guía de la plataforma): {papel: carta|oficio, establecimiento, docente, logo (ruta)}; agrega \\datoshoja,
    que pone el logo y los datos del establecimiento en el encabezado."""
    if hoja is None:
        return f"\\documentclass[{pt}pt,letterpaper]{{article}}\n\\usepackage[margin=2cm]{{geometry}}\n\\usepackage{{modopaes}}\n"
    return (f"\\documentclass[{pt}pt]{{article}}\n"
            f"\\usepackage[{PAPEL[hoja.get('papel', 'carta')]},left=1.8cm,right=1.8cm,top=3cm,bottom=1.8cm,"
            "headheight=1.7cm,headsep=0.4cm]{geometry}\n\\usepackage{modopaes}\n"
            f"\\datoshoja{{{_esc(hoja.get('establecimiento', ''))}}}{{{_esc(hoja.get('docente', ''))}}}{{{_ruta_logo(hoja.get('logo') or '')}}}\n")


def colores_tex(r):
    """Color de la guía elegido en la receta: "eje" (por defecto), "gris" o un color "#RRGGBB" institucional."""
    c = str(r.get("color") or "eje").strip()
    if c == "gris":
        return [r"\coloresgris"]
    if re.fullmatch(r"#?[0-9A-Fa-f]{6}", c):
        return [f"\\coloresinst{{{c.lstrip('#').upper()}}}"]
    return []


def preambulo_banco(hoja=None):
    return clase(hoja) + "\\setlist[enumerate]{label=\\textbf{\\arabic*.},itemsep=\\dimexpr6pt+2mm\\relax}\n"


ESPACIO_CM = {"linea": 0.8, "corto": 2, "medio": 3.8, "largo": 8}


def espacio_tex(esp):
    """Espacio de respuesta bajo un ejercicio en la versión del estudiante (herramientas/web/estimar.py)."""
    if esp == "recta":
        return (r"\par\smallskip{\centering\begin{tikzpicture}\draw[{Stealth}-{Stealth}] (-7.3,0)--(7.3,0);"
                r"\foreach \x in {-7,...,7} \draw (\x*0.95,0.12)--(\x*0.95,-0.12);\end{tikzpicture}\par}")
    if esp == "grafico":
        # \edgrafmax: en las guías editoriales el plano se achica si la pregunta no cabe al pie (\edcabe)
        return (r"\par\smallskip{\centering\providecommand{\edgrafmax}{30cm}\adjustbox{max totalheight=\edgrafmax}{"
                r"\begin{tikzpicture}[scale=0.45]\draw[gray!35,very thin] (-6,-5) grid (6,5);"
                r"\draw[-{Stealth}] (-6.3,0)--(6.4,0) node[right]{\small $x$};\draw[-{Stealth}] (0,-5.3)--(0,5.4) "
                r"node[above]{\small $y$};\end{tikzpicture}}\par}")
    return f"\\par\\vspace{{{ESPACIO_CM.get(esp, 2)}cm}}"


def _visible(s):
    s = MARCA_FIG.sub(" ", s or "")  # la marca de una figura no es texto: sus guiones no son restas
    s = re.sub(r"\\d?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s or "")
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s)
    s = re.sub(r"[{}$\\^_&]", "", s)
    return re.sub(r"\s+", " ", s).strip()


_DIRECTO = re.compile(r"^\s*(?:Representa|Escribe|Indica|Completa|Ordena|Clasifica|Identifica|Nombra|Marca|Une|Señala|"
                      r"Relaciona|Expresa|Redondea|Aproxima|Compara|Determina si|Decide si|¿)", re.I)
_EXPLICA = re.compile(r"justific|explic|demuestr|argument|por qu[ée]|describ|fundament|interpreta|significa", re.I)
_CALCULA = re.compile(r"calcul|resuelv|resolv|determin|encuentr|hall|simplific|reduc|factoriz|efect[úu]a|desarroll|"
                      r"despej|plantea|construy|demuestr|verific|compru", re.I)
_DIBUJA = re.compile(r"recta num[ée]rica|gr[áa]fic|dibuj|constru|traza|plano cartesiano|ubica", re.I)
ALTO_EST = {"linea": 1.5, "corto": 2.5, "medio": 3.5, "largo": 4.5}


_UNIR = re.compile(r"^\s*(?:Une|Relaciona|Asocia)\b", re.I)


_OPS = re.compile(r"(?<=[\w)\]}²³])\s*[-+·×÷:/=]\s*(?=[\w(\[{-])|[(\[]")


def _pasos(enun):
    """Pasos de cálculo que pide la expresión: operaciones entre términos y paréntesis o corchetes que abrir."""
    m = re.split(r",?\s+(?:si|para|con|cuando)\s+", enun, maxsplit=1)
    expr = m[0]
    return len(_OPS.findall(expr)) + (1 if len(m) > 1 else 0)  # valorizar: reemplazar es un paso más


def _redondear(a):
    return round(max(1.0, a) * 2) / 2


# Espacio para responder (regla 16): "suficiente" (por defecto), "optimizado" (menos hojas) o "solo_enunciados"
# (sin espacio: se resuelve en el cuaderno). armar_guia.tex_receta lo fija según la receta antes de armar la guía.
ESPACIOS = ("suficiente", "optimizado", "solo_enunciados")
MODO_ESPACIO = "suficiente"


def modo_espacio(r):
    m = r.get("espacio", "suficiente")
    if m not in ESPACIOS:
        raise SystemExit(f"espacio: {m!r} no es válido; usa {', '.join(ESPACIOS)}")
    return m


def alto_respuesta(e, ancho=1.0):
    """Alto (cm) de la cuadrícula para responder, anticipado desde la respuesta del solucionario (regla 7 de
    docs/REGLAS_GUIAS.md). Se mira la instrucción de la sección y el enunciado:
    - unir con líneas: sin cuadrícula; recta numérica o plano: se dibujan; dibujar o construir: lo que estima
      herramientas/web/estimar.py.
    - respuesta directa (indica, escribe, clasifica, identifica, ¿cuál...?): lo que ocupa la respuesta escrita
      (1 cm por cada línea de unos 60 caracteres, más medio cm de holgura).
    - explicar o justificar: la respuesta más una línea, mínimo 2 cm.
    - cálculo (reduce, valoriza, resuelve, elimina paréntesis): la respuesta más 0,5 cm por cada paso
      (operación, paréntesis o reemplazo) que hay que escribir.
    - problema con contexto: la respuesta, el planteamiento y una línea por paso, mínimo 2 cm.
    Nunca más que la estimación de estimar.py y siempre en múltiplos de 0,5 cm. Devuelve "recta" o "grafico" si
    corresponde. ancho: fracción del ancho de la página que tiene la pregunta (0.5 en dos columnas: la mitad de
    caracteres por línea, así que la respuesta escrita ocupa más líneas)."""
    if e.get("_esp") in ("recta", "grafico"):
        return e["_esp"]
    enun = e.get("enunciado", "")
    ins = e.get("instruccion") or ""
    txt = ins + " " + enun
    if _UNIR.search(enun) and "(i)" in enun:
        return 0  # se responde uniendo con líneas: no lleva cuadrícula
    est = ALTO_EST.get(e.get("_esp"), 2.5)
    if re.search(r"(?:representa|ubica|marca)[^.?]*recta num[ée]rica", txt, re.I) and "[[fig:" not in enun:
        return "recta"
    holgado = MODO_ESPACIO != "optimizado"
    if _DIBUJA.search(enun):  # hay que dibujar: se respeta la estimación
        return max(est, 2.5) if holgado else est
    a = _alto_por_solucion(e, ancho, txt, _visible(enun), holgado, est)
    return max(a, _piso(e, txt, holgado)) if a else a


# Piso de la cuadrícula (03-12-2026, pedido del docente: «no queda espacio para resolver»). La resolución del
# solucionario es breve (muchas veces solo el resultado) y no refleja lo que el estudiante escribe, así que el alto
# calculado desde ella nunca baja de este piso. Las respuestas de una palabra (identifica, clasifica, nombra, sin
# cálculo ni justificación) conservan su renglón (pedido del 02-12-2026: «la concavidad no ocupa más de dos cuadraditos»).
PISO_DIF = {"B": 2.0, "M": 2.5, "A": 3.0}
_TRANSF = re.compile(r"\b(?:refleja|rota|gira|traslada|aplica)\b", re.I)
_EJEMPLO = re.compile(r"ejemplo|contraejemplo|justific|explic|por qu[ée]|argument|demuestr|comprueb|verific", re.I)


def _piso(e, txt, holgado):
    sol = e.get("solucion") or ""
    if _es_breve(e, txt):
        return 1.0
    p = PISO_DIF.get(e.get("dificultad"), 2.5)
    if str(e.get("actividad", "")).startswith("problema"):
        p += 0.5
    if "{cases}" in (e.get("enunciado") or "") + sol:
        p = max(p, 3.5)  # sistema de ecuaciones: se resuelve por sustitución, igualación o reducción
    if _TRANSF.search(e.get("enunciado") or "") and re.search(r"\(-?\d", e.get("enunciado") or ""):
        p = max(p, 2.5)  # transformar puntos del plano: se calcula o se bosqueja
    if _EJEMPLO.search(txt):
        p = max(p, 3.0)  # justificar o dar un ejemplo: la respuesta y el porqué
    if not holgado:
        p -= 0.5
    return p


def _es_breve(e, txt):
    """Respuesta de una palabra o un dato: identifica, clasifica, nombra o completa, sin cálculo en la resolución
    (lo que está fuera de \\ro) y sin pedir justificación. «¿Es…?» o «¿Son…?» no bastan: suelen pedir comprobar."""
    if not _BREVE_ID.search(txt) or _OPERA.search(txt) or _EJEMPLO.search(txt):
        return False
    sol = MARCA_FIG.sub(" ", e.get("solucion") or "")
    return (not _REL.search(sol) and len(_visible(sol)) <= 40 and sol.count("\\ro{") <= 1
            and not re.search(r"\d,\d|\{,\}|frac", sol)  # un decimal o una fracción salen de una cuenta
            and not str(e.get("actividad", "")).startswith("problema"))


_RO = re.compile(r"\\ro\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}")
_REL = re.compile(r"=|<|>|\\[lg]eq?\b|\\Rightarrow|\\implies|\\to\b|;")


def _alto_por_solucion(e, ancho, txt, venun, holgado, est):
    """Regla 7 (02-12-2026, pedido del docente): el espacio se calcula desde lo que el estudiante escribe, que es la
    resolución del solucionario. Un renglón manuscrito ocupa 1 cm (dos cuadritos) y caben unos 55 caracteres a todo
    el ancho (27 en media columna).
    - Respuesta breve (identificar, clasificar, nombrar: la resolución no trae cuentas): solo la respuesta final (lo
      marcado con \\ro), normalmente un renglón: 1 cm.
    - Cálculo (la resolución trae operaciones): un renglón por cada igualdad o paso, más medio renglón de holgura
      (y medio más si hay fracciones, que son más altas).
    - Explicar o justificar: un renglón más. Problema con cálculo cuya resolución solo da el resultado: un renglón más.
    - Mínimo 1 cm; máximo 6 cm («suficiente») o la estimación de estimar.py («optimizado»); múltiplos de 0,5 cm."""
    sol = MARCA_FIG.sub(" ", e.get("solucion") or "")
    finales = " ".join(_RO.findall(sol))
    ins = e.get("instruccion") or ""
    cpl = max(14, int(55 * ancho))
    largo = lambda t: max(1, -(-len(_visible(t)) // cpl))  # noqa: E731  renglones que ocupa un texto escrito a mano
    enun = MARCA_FIG.sub(" ", e.get("enunciado") or "")
    breve = _BREVE.search(ins + " " + enun) and not _OPERA.search(ins + " " + enun)
    if breve:  # identificar, clasificar, nombrar: se escribe solo la respuesta final
        lineas = largo(finales or sol) + (1 if _EXPLICA.search(txt) else 0)
        return _ajusta_alto(1.0 * lineas, holgado, est)
    rel = len(_REL.findall(sol))
    lineas = max(largo(sol), -(-rel // 3))
    # la cuenta que pide el enunciado (expresión que operar): un renglón cada tres operaciones, a lo más tres
    m = re.split(r"[.:;]\s|¿", venun)
    expr = m[-1] if len(m) > 1 else venun
    trabajo = min(3, -(-_pasos(expr) // 3)) if not re.search(r"[a-záéíóúñ]{4,}", expr, re.I) else 0
    if "=" in expr and not _OPERA.search(txt):
        trabajo = 0  # una definición como f(x)=… no es una cuenta que hacer, salvo que se pida operar
    lineas = max(lineas, trabajo)
    if _EXPLICA.search(txt):
        lineas += 1
    elif rel == 0 and trabajo == 0 and _OPERA.search(txt):
        lineas += 1  # hay que hacer la cuenta aunque la resolución solo muestre el resultado
    simple = lineas <= 1 and rel <= 1 and trabajo <= 1
    alto = 1.0 * lineas + (0 if simple else 0.5) + (0.5 if "frac" in sol + enun else 0)
    return _ajusta_alto(alto + (0.5 if holgado else 0), holgado, est)


_BREVE = re.compile(r"identific|\bindica|clasific|\bnombr|reconoc|concavidad|\bseñala|\bmarca|qu[ée] tipo|"
                    r"¿\s*es\s|¿\s*son\s|creciente o decreciente|verdadera o falsa|\bcompleta con\b", re.I)
_BREVE_ID = re.compile(r"identific|\bindica|clasific|\bnombr|reconoc|concavidad|\bseñala|\bmarca|qu[ée] tipo|"
                       r"creciente o decreciente|verdadera o falsa|\bcompleta con\b", re.I)
_OPERA = re.compile(r"calcul|resuelv|reduc|efect[úu]a|desarroll|evalú|valoriza|simplific|factoriz|multiplic|"
                    r"divid|despej|\bhall|m[áa]xim|m[íi]nim|cu[áa]nto|para qu[ée] valor|qu[ée] valor|cu[áa]l es (?:el|la) (?:valor|medida|área|perímetro|volumen|altura|distancia|probabilidad)", re.I)


def _ajusta_alto(alto, holgado, est):
    alto = max(1.0, _redondear(alto))
    return min(6.0, alto) if holgado else min(est, alto)


def espacio_respuesta(e, minimo=0):
    a = alto_respuesta(e)
    if isinstance(a, (int, float)) and a and minimo:
        a = max(a, minimo)
    if not a:
        return r"\par\medskip"
    return espacio_tex(a) if isinstance(a, str) else f"\\par\\vspace{{{a}cm}}"


def _lista(items, start, cols, sol=False):
    out = []
    if cols > 1:
        out.append(f"\\begin{{multicols}}{{{cols}}}")
    opt = f"start={start}" + (",itemsep=1pt" if sol else "")
    out.append(f"\\begin{{enumerate}}[{opt}]")
    for e in items:
        out.append("\\item " + (tx(e["solucion"]) if sol else f"\\dif{{{e['dificultad']}}} \\bloque{{{tx(e['enunciado'])}}}"
                                 + e.get("_espacio_tex", "")))
    out.append("\\end{enumerate}")
    if cols > 1:
        out.append("\\end{multicols}")
    return "\n".join(out)


def banco(nivel, cab, secciones, linea_extra=None, titulo_libre=False, hoja=None):
    """cab: titulo, tema_corto, subtitulo, oa. secciones: [{titulo, instruccion, columnas, columnas_solucion, nota, ejercicios}].
    hoja: papel y datos del establecimiento (guías de la plataforma; ver clase)."""
    secciones = [s for s in secciones if s["ejercicios"]]  # una sección sin ejercicios rompe LaTeX
    total = sum(len(s["ejercicios"]) for s in secciones)
    t = [preambulo_banco(hoja),
         f"\\estilobanco{{{NIVEL_TEXTO[nivel]}}}{{{cab['tema_corto']}}}",
         "\\begin{document}",
         f"\\{'tituloguia' if titulo_libre else 'titulobanco'}{{{cab['titulo']}}}{{{cab['subtitulo']}}}"
         f"{{{NIVEL_TEXTO[nivel]} \\textbullet\\ {cab['oa']} \\textbullet\\ "
         + (linea_extra or f"{total} ejercicios con solucionario") + "}"]
    n = 1
    for i, s in enumerate(secciones, 1):
        t.append(f"\\seccion{{{i}. {s['titulo']}}}{{{s['instruccion']}}}")
        if s.get("nota"):
            t.append(tx(s["nota"]) + "\\par\\smallskip")
        t.append(_lista(s["ejercicios"], n, s["columnas"]))
        s["_start"] = n
        n += len(s["ejercicios"])
    t.append("\\newpage\\section*{Solucionario}")
    for i, s in enumerate(secciones, 1):
        t.append(f"\\subsection*{{{i}. {s['titulo']}}}")
        t.append(_lista(s["ejercicios"], s["_start"], s["columnas_solucion"], sol=True))
    t.append("\\end{document}")
    return "\n\n".join(t)


def banco_completo(ej):
    """ejercicios.json completo -> el banco tal como lo producía la fábrica."""
    secs = []
    for s in ej["banco"]["secciones"]:
        secs.append(dict(s, ejercicios=[e for e in ej["ejercicios"] if e["seccion"] == s["n"]]))
    return banco(ej["contenido"][:2], ej["banco"], secs)


# =============================================================================== ficha (ficha.py + destacados.py)
PRE_FICHA = r"""\documentclass[10pt,a4paper]{article}
\usepackage[left=2.5cm,right=2.5cm,top=2.3cm,bottom=2cm,headheight=1.3cm]{geometry}
\usepackage{modopaes}
\setlist[enumerate,1]{label=\arabic*),itemsep=4pt}
\setlist[enumerate,2]{itemsep=8pt}
\renewcommand{\docente}{%s}
\renewcommand{\ciudad}{%s}
\renewcommand{\logo}{logo}
"""
INTRO_PROBLEMAS = (r"Aplica los cuatro pasos: \textbf{1)} identificar qué se pregunta, \textbf{2)} identificar "
                   r"los datos útiles, \textbf{3)} pensar una estrategia y llevarla a cabo, \textbf{4)} comprobar la solución.")


def lectura_tex(lec):
    """Lectura de una fórmula (lecturas_formulas.py): una línea natural por símbolo, separadas por \\par."""
    if not lec:
        return ""
    return "\\par ".join(tx(x) for x in ([lec] if isinstance(lec, str) else lec))


def caja(titulo, formula, lectura=None, concepto=None):
    """Recuadro de la ficha: frase que define el concepto, la fórmula y la lectura de sus símbolos (04-12-2026)."""
    lt = lectura_tex(lectura)
    if concepto:
        return f"\\recuadroc{{{tx(titulo)}}}{{{tx(concepto)}}}{{{tx(formula)}}}{{{lt}}}"
    return (f"\\recuadrol{{{tx(titulo)}}}{{{tx(formula)}}}{{{lt}}}" if lt
            else f"\\recuadro{{{tx(titulo)}}}{{{tx(formula)}}}")


def _recuadros(b):
    return [f"\\importante{{{tx(x)}}}" for x in b.get("importante", [])] + \
           [f"\\observacion{{{tx(x)}}}" for x in b.get("observacion", [])]


_REL = re.compile(r"=|\\iff|\\Leftrightarrow|\\Longleftrightarrow|\\Rightarrow|\\Longrightarrow|<|>|\\le|\\ge|\\neq|\\ne\\b|"
                  r"\\to|\\rightarrow|\\in\\b|\\approx|\\sim|\\cong|\\parallel|\\perp|\\subset|:")


def _plano(t):
    return re.sub(r"\\(?:,|;|quad|qquad|left|right|dfrac|tfrac|frac|text|mathrm|\s)|[\s$\\{}]", "", t or "")


def definicion_redundante(b):
    """La fórmula del recuadro no aporta: repite algo que la explicación ya dijo y no expresa ninguna relación
    (por ejemplo «(0,c)» después de «la parábola corta al eje Y en (0,c)»). Así no se muestra como propiedad."""
    d = b.get("definicion") or ""
    return bool(d) and not _REL.search(d) and _plano(d) in _plano(b.get("explicacion", ""))


def bloque_ampliado(b, a):
    """Un subtema con teoría ampliada (estilo ficha de trabajo): explicación en párrafos, definiciones, criterios,
    recordemos, pasos a seguir y ejemplos resueltos paso a paso. b: bloque de teoria.json; a: de teoria_ampliada.json."""
    t = [f"\\item \\textbf{{{b['titulo']}:}} " + "\\par ".join(tx(p) for p in (a.get("explicacion") or [b["explicacion"]]))]
    if a.get("lista"):
        t.append(r"\begin{itemize}[leftmargin=1.5em,itemsep=1pt]" + "".join(f"\\item {tx(x)}" for x in a["lista"]) + r"\end{itemize}")
    t += [r"\begin{center}" + tx(f) + r"\end{center}" for f in a.get("figuras", [])]
    if b.get("ilustracion"):
        t.append(tx(b["ilustracion"]))
    defs = [(d["titulo"], d["contenido"], d.get("lectura"), d.get("concepto")) for d in a.get("definiciones", [])]
    if b.get("definicion") and not defs and not definicion_redundante(b):
        defs.insert(0, ("En resumen:", b["definicion"], b.get("definicion_lectura"), b.get("definicion_concepto")))
    r = b.get("recuadro")
    if r and not any(re.sub(r"\s", "", r["contenido"]) == re.sub(r"\s", "", c) for _, c, _, _ in defs):
        defs.insert(0, (r["titulo"], r["contenido"], r.get("lectura"), r.get("concepto")))
    t += [caja(ti, c, lec, con) for ti, c, lec, con in defs]
    t += [f"\\recordemostexto{{{tx(x)}}}" for x in a.get("recordemos", [])]
    t += _recuadros(b) + [f"\\importante{{{tx(x)}}}" for x in a.get("importante", [])]
    if a.get("pasos"):
        t.append(f"\\textbf{{{a.get('pasos_titulo', 'Pasos a seguir')}:}}")
        t.append(r"\begin{enumerate}[label=\arabic*),itemsep=1pt]" + "".join(f"\\item {tx(x)}" for x in a["pasos"]) + r"\end{enumerate}")
    if not a.get("ejemplos"):
        a = dict(a, ejemplos=[dict(enunciado=e["enunciado"], pasos=[], resultado=e.get("resolucion", ""))
                              for e in b.get("ejemplos", [])])
    if a.get("ejemplos"):
        t.append(r"\textbf{Ejemplo:}")
        t.append(r"\begin{enumerate}[label=\Alph*),itemsep=6pt]")
        for e in a["ejemplos"]:
            pasos = "".join(f"\\item {tx(x)}" for x in e.get("pasos", []))
            t.append(f"  \\item \\bloque{{\\textbf{{{tx(e['enunciado'])}}}"
                     + (f"\\begin{{itemize}}[label=\\textcolor{{azul}}{{\\scriptsize$\\blacktriangleright$}},leftmargin=1.3em,"
                        f"itemsep=0pt,topsep=2pt]{pasos}\\end{{itemize}}" if pasos else "\\par")
                     + f"\\textbf{{Respuesta:}} {tx(e['resultado'])}"
                     + (f"\\par\\textbf{{Comprobación:}} {tx(e['comprobacion'])}" if e.get("comprobacion") else "") + "}")
        t.append(r"\end{enumerate}")
    return t


def bloque_ficha(b, ejercicios=None, con_ejercicios=True):
    """Un subtema de la ficha. ejercicios: lista alternativa de enunciados (guía con teoría)."""
    t = []
    if b.get("tipo") == "problemas":
        t.append(f"\\item \\textbf{{Resolución de problemas:}} {tx(b['explicacion'])}")
        if b.get("definicion"):
            t.append(caja("Definición:", b["definicion"], b.get("definicion_lectura"), b.get("definicion_concepto")))
        if b.get("recuadro"):
            t.append(caja(b["recuadro"]["titulo"], b["recuadro"]["contenido"], b["recuadro"].get("lectura"), b["recuadro"].get("concepto")))
        t += _recuadros(b)
        varios = len(b["ejemplos"]) > 1
        for i, ej in enumerate(b["ejemplos"], 1):
            t.append(f"\\textbf{{Ejemplo{f' {i}' if varios else ''}:}} {tx(ej['enunciado'])}")
            if ej.get("pasos"):
                t.append(r"\begin{enumerate}[label=\textbf{Paso \arabic*:},leftmargin=*]")
                t += [f"  \\item {tx(p)}" for p in ej["pasos"]]
                t.append(r"\end{enumerate}")
            elif ej.get("resolucion"):
                t.append(f"\\textbf{{Resolución:}} {tx(ej['resolucion'])}")
        lista = b["ejercicios"]["lista"] if ejercicios is None else ejercicios
        if con_ejercicios and lista:
            t.append(r"\textbf{Ejercicios:}")
            t.append(r"\begin{enumerate}[label=\Alph*)]")
            t += [f"  \\item \\textbf{{{tx(e['enunciado'])}}}" for e in lista]
            t.append(r"\end{enumerate}")
        return t
    t.append(f"\\item \\textbf{{{b['titulo']}:}} {tx(b['explicacion'])}")
    if b.get("ilustracion"):
        t.append(tx(b["ilustracion"]))
    if b.get("definicion"):
        t.append(caja("Definición:", b["definicion"], b.get("definicion_lectura"), b.get("definicion_concepto")))
    if b.get("recuadro"):
        t.append(caja(b["recuadro"]["titulo"], b["recuadro"]["contenido"], b["recuadro"].get("lectura"), b["recuadro"].get("concepto")))
    if b.get("recordemos"):
        t.append(caja("Recordemos que:", b["recordemos"], b.get("recordemos_lectura"), b.get("recordemos_concepto")))
    t += _recuadros(b)
    if b["ejemplos"]:
        t.append(r"\textbf{Ejemplo:}")
        t.append(r"\begin{enumerate}[label=\Alph*)]")
        t += [f"  \\item {tx(e['enunciado'])}" + (f" {tx(e['resolucion'])}" if e.get("resolucion") else "") for e in b["ejemplos"]]
        t.append(r"\end{enumerate}")
    ej = b["ejercicios"]
    lista = ej["lista"] if ejercicios is None else ejercicios
    if con_ejercicios and lista:
        instr = ej["instruccion"]
        t.append(r"\textbf{Ejercicios:}" + (f" \\textit{{{tx(instr)}}}" if instr else ""))
        cols = ej["columnas"]
        if cols > 1:
            t.append(f"\\begin{{multicols}}{{{cols}}}")
        lab = r"\arabic*." if ej["numeracion"] == "arabic" else r"\Alph*)"
        t.append(f"\\begin{{enumerate}}[label={lab}]")
        t += [f"  \\item {tx(e['enunciado'])}" for e in lista]
        t.append(r"\end{enumerate}")
        if cols > 1:
            t.append(r"\end{multicols}")
    t.append("")
    return t


def ficha(teo, docente="Marcelo Aravena Sagardía", ciudad="Temuco", bloques=None):
    """teoria.json -> ficha teórico-práctica. bloques: subconjunto de bloques (por defecto, todos)."""
    nivel = teo["contenido"][:2]
    f = teo["ficha"]
    curso, oa_nivel = NIVEL_FICHA[nivel]
    oa_nivel = f["oa"].get("nivel_texto", oa_nivel)
    t = [PRE_FICHA % (docente, ciudad), r"\begin{document}", r"\estiloficha", r"\cabeceraficha",
         f"\\tituloficha{{{f['numero']}}}{{{tx(f['titulo'])}}}", f"\\datosestudiante{{{curso}}}",
         f"\\oa{{{f['oa']['numero']}}}{{{f['oa']['texto']}}}{{{oa_nivel}}}",
         f"\\oaguia{{{f['objetivo']}}}" if f["objetivo"] else "",
         r"\textbf{Indicadores de evaluación:}", r"\begin{itemize}"]
    t += [f"  \\item {i}" for i in f["indicadores"]]
    t += [r"\end{itemize}", "", f"\\textbf{{Definición:}} {tx(f['definicion'])}", ""]
    if f["ejemplo"]:
        t += [f"\\textbf{{Ejemplo:}} \\quad {tx(f['ejemplo'])}", ""]
    t.append(r"\begin{enumerate}")
    for b in (teo["bloques"] if bloques is None else bloques):
        t += bloque_ficha(b)
    return "\n".join(t + [r"\end{enumerate}", r"\end{document}"])


# =============================================================================== banco de ítems (items.py)
ITEMS_EXTRA = r"""\usepackage{longtable}
\newif\ifdocente
\docente%s
%% Etiqueta de contenido y dificultad: visible solo en la versión docente.
\newcommand{\etiq}[2]{\ifdocente\hfill{\scriptsize\textcolor{gray}{[#1 \textbullet\ #2]}}\fi}
\newcommand{\vf}{\makebox[1.2cm]{\hrulefill}\ }
\newcommand{\parte}[2]{\needspace{6\baselineskip}\section*{#1}\textit{#2}\par\smallskip}
\setlist[enumerate]{label=\textbf{\arabic*.},itemsep=\dimexpr10pt+2mm\relax}
"""


INSTR_SM = ("Lee con atención cada pregunta y resuélvela en el espacio en blanco de la hoja. Luego encierra en un círculo "
            "la letra de la alternativa correcta. Cada pregunta tiene una sola respuesta correcta; si marcas más de una, "
            "la respuesta se considera incorrecta.")


def _alternativas(alts):
    """Siempre una alternativa bajo otra (preferencia del docente)."""
    return ("\\nopagebreak\\begin{enumerate}[label=\\Alph*),leftmargin=2.2em,itemsep=3pt,topsep=4pt]\n"
            + "\n".join(f"\\item {tx(a)}" for a in alts) + "\n\\end{enumerate}")


def items(nivel, cab, lista, nombres, docente=True, titulo=None, subtitulo=None, partes=("SM", "VF", "TP"), hoja=None):
    """lista: registros de items.json. nombres: código de subtema -> nombre (para la etiqueta docente).
    hoja: papel y datos del establecimiento (guías de la plataforma; ver clase)."""
    sm = [i for i in lista if i["tipo"] == "seleccion_multiple"]
    vf = [i for i in lista if i["tipo"] == "verdadero_falso"]
    tp = [i for i in lista if i["tipo"] == "terminos_pareados"]
    n_tp = sum(len(i["columna_a"]) for i in tp)
    niv = NIVEL_TEXTO[nivel]
    titulo = titulo or f"Banco de ítems: {cab['titulo']}"
    if subtitulo is None:
        subtitulo = (f"{{\\large Selección múltiple, verdadero o falso y términos pareados}}\\\\[2pt]"
                     f"{{\\small {niv} \\textbullet\\ {cab['oa']} \\textbullet\\ {len(sm)} de selección múltiple, "
                     f"{len(vf)} de verdadero o falso y {len(tp)} de términos pareados ({n_tp} pares)}}")
    t = [clase(hoja) + ITEMS_EXTRA % ("true" if docente else "false"),
         f"\\estilobanco{{{niv}}}{{{cab['tema_corto']}}}",
         "\\begin{document}",
         *([f"\\tituloguia{{{titulo}}}{{{subtitulo}}}{{}}"] if hoja else
           [f"\\begin{{center}}{{\\LARGE\\bfseries {titulo}}}\\\\[4pt]{subtitulo}\\end{{center}}", r"\lineaestudiante"])]
    rom = iter(["I", "II", "III"])
    if "SM" in partes and sm:
        t.append(f"\\parte{{{next(rom)}. Selección múltiple}}{{{INSTR_SM}}}")
        t.append(r"\begin{enumerate}")
        for it in sm:
            c, d = nombres[it["subtema"]], it["dificultad"]
            comp = it.get("complemento")
            t.append(f"\\item \\dif{{{d}}} \\bloque{{\\textbf{{{tx(it['enunciado'])}}} \\etiq{{{c}}}{{{d}}}"
                     + (f"\\par\\smallskip{{\\centering {tx(comp)}\\par}}" if comp else "")
                     + _alternativas(it["alternativas"]) + "}")
        t.append(r"\end{enumerate}")
    if "VF" in partes and vf:
        t.append(f"\\parte{{{next(rom)}. Verdadero o falso}}{{Escribe V si la afirmación es verdadera o F si es falsa. Justifica las falsas.}}")
        t.append(r"\begin{enumerate}[itemsep=\dimexpr7pt+2mm\relax]")
        for it in vf:
            c, d = nombres[it["subtema"]], it["dificultad"]
            t.append(f"\\item \\dif{{{d}}} \\vf {tx(it['enunciado'])} \\etiq{{{c}}}{{{d}}}")
        t.append(r"\end{enumerate}")
    if "TP" in partes and tp:
        t.append(f"\\parte{{{next(rom)}. Términos pareados}}{{Escribe en cada línea la letra de la columna B que corresponde. En la columna B puede sobrar alguna opción.}}")
        t.append(r"\begin{enumerate}[itemsep=\dimexpr14pt+2mm\relax]")
        for it in tp:
            a, b = it["columna_a"], it["columna_b"]
            cuerpo = []
            for i in range(max(len(a), len(b))):
                ca = f"{i + 1}. \\makebox[1cm]{{\\hrulefill}}\\ {tx(a[i])}" if i < len(a) else ""
                cb = f"{chr(97 + i)}) {tx(b[i])}" if i < len(b) else ""
                cuerpo.append(f"\\rule[-2.4ex]{{0pt}}{{6.4ex}}{ca} & {cb} \\\\")
            c, d = nombres[it["subtema"]], it["dificultad"]
            t.append(f"\\item \\dif{{{d}}} \\begin{{minipage}}[t]{{0.96\\linewidth}}\\textbf{{{tx(it['enunciado'])}}} \\etiq{{{c}}}{{{d}}}\\par\\smallskip\n"
                     "\\begin{tabular}{@{}p{0.47\\linewidth}|p{0.45\\linewidth}@{}}\n"
                     "\\textbf{Columna A} & \\textbf{Columna B} \\\\ \\hline\n" + "\n".join(cuerpo) + "\n\\end{tabular}\\end{minipage}")
        t.append(r"\end{enumerate}")
    if docente:
        t.append(solucionario_items(sm, vf, tp, nombres))
    t.append(r"\end{document}")
    return "\n\n".join(t)


def solucionario_items(sm, vf, tp, nombres):
    t = [r"\newpage\section*{Solucionario}"]
    rom = iter(["I", "II", "III"])
    if sm:
        r = next(rom)
        t.append(f"\\subsection*{{{r}. Selección múltiple: claves}}")
        filas, fila = [], []
        for i, it in enumerate(sm, 1):
            fila.append(f"{i}. {it['clave']}")
            if len(fila) == 8:
                filas.append(fila); fila = []
        if fila:
            filas.append(fila + [""] * (8 - len(fila)))
        t.append("\\begin{center}\\begin{tabular}{|c|c|c|c|c|c|c|c|}\\hline\n" + "\n".join(" & ".join(f) + r" \\ \hline" for f in filas)
                 + "\n\\end{tabular}\\end{center}")
        t.append(f"\\subsection*{{{r}. Análisis de distractores}}{{\\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in sm:
            errs = "; ".join(f"{L}) {tx(it['errores'][L])}" for L in LETRAS if L in it["errores"])
            t.append(f"\\item \\textbf{{Clave {it['clave']}.}} {errs}.")
        t.append(r"\end{enumerate}}")
    if vf:
        t.append(f"\\subsection*{{{next(rom)}. Verdadero o falso}}{{\\small")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in vf:
            t.append(f"\\item \\textbf{{{'V' if it['valor'] else 'F'}.}} {tx(it['justificacion'])}")
        t.append(r"\end{enumerate}}")
    if tp:
        t.append(f"\\subsection*{{{next(rom)}. Términos pareados}}")
        t.append(r"\begin{enumerate}[itemsep=3pt]")
        for it in tp:
            t.append("\\item " + ", \\ ".join(f"{k}--{c}" for k, c in it["pares"].items()))
        t.append(r"\end{enumerate}")
    t.append(r"\subsection*{Tabla de especificaciones}")
    t.append(tabla_especificaciones(sm + vf + tp, nombres))
    return "\n\n".join(t)


def tabla_especificaciones(todos, nombres, desarrollo=()):
    cont = []
    for it in list(todos) + list(desarrollo):
        if it["subtema"] not in cont:
            cont.append(it["subtema"])
    col_dev = bool(desarrollo)

    def fila(nombre, grupo, dev):
        cnt = [sum(i["tipo"] == k for i in grupo) for k in ("seleccion_multiple", "verdadero_falso", "terminos_pareados")]
        celdas = [nombre] + [str(x) for x in cnt] + ([str(len(dev))] if col_dev else [])
        celdas += [str(sum(i["dificultad"] == d for i in list(grupo) + list(dev))) for d in "BMA"]
        return " & ".join(celdas) + r" \\"

    filas = [fila(nombres[c], [i for i in todos if i["subtema"] == c], [e for e in desarrollo if e["subtema"] == c]) for c in cont]
    filas.append(r"\hline " + fila(r"\textbf{Total}", todos, desarrollo))
    cab = r"\textbf{Contenido} & \textbf{SM} & \textbf{VF} & \textbf{TP} & " + (r"\textbf{Des.} & " if col_dev else "") + \
          r"\textbf{B} & \textbf{M} & \textbf{A} \\ \hline"
    cols = "|p{6.2cm}|c|c|c|" + ("c|" if col_dev else "") + "c|c|c|"
    return "{\\small\\begin{longtable}{" + cols + "}\\hline\n" + cab + "\n" + "\n".join(filas) + "\n\\hline\\end{longtable}}"


def items_completo(it, nombres, docente=True):
    return items(it["contenido"][:2], it["banco_items"], it["items"], nombres, docente=docente)


def cargar(ruta):
    return json.load(open(ruta, encoding="utf-8"))


EJES_CATALOGO = ("numeros", "algebra", "geometria", "datos")


def catalogo_completo(raiz):
    """Une los catálogos por eje (curriculo/numeros.json, curriculo/algebra.json, ...) en uno solo."""
    cats = [cargar(os.path.join(raiz, "curriculo", e + ".json")) for e in EJES_CATALOGO
            if os.path.exists(os.path.join(raiz, "curriculo", e + ".json"))]
    return {"ejes": [c["eje"] for c in cats], "contenidos": [x for c in cats for x in c["contenidos"]]}
