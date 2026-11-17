"""tex_web.py · Convierte el texto LaTeX de los contenidos a HTML para la aplicación web.

El texto queda en HTML y las fórmulas entre \\( ... \\) (en línea) o \\[ ... \\] (destacadas), listas para KaTeX con
las macros de herramientas/web/macros_katex.json. Un signo $ que queda en el texto es un peso, no una fórmula.
Las figuras [[fig:ID]] pasan a <figure data-fig="ID"></figure>, para que la app ponga el SVG.

No cambia los contenidos: la fuente sigue siendo LaTeX (para los PDF) y esto se aplica al exportar.

    texto_web(t)        campo de texto con fórmulas entre $...$ (instrucción, enunciado, solución, alternativas)
    formula_web(t)      campo que es fórmula completa (definición, recuadro), con líneas separadas por \\\\
    restos(html)        comandos LaTeX que quedaron fuera de fórmula (deberían ser ninguno)"""
import html
import re

TEXTO_SIMPLE = {"\\dots": "…", "\\ldots": "…", "\\checkmark": "✓", "\\quad": "\u2003", "\\qquad": "\u2003\u2003",
                "\\%": "%", "\\&": "&amp;", "\\#": "#", "\\_": "_", "\\,": "\u2009", "\\;": " ", "\\ ": " ",
                "\\desafio": "<strong>(Desafío)</strong> ", "\\par": "<br>", "\\newline": "<br>", "\\noindent": "",
                "\\fp": '<span class="ficha mas">+</span>', "\\fn": '<span class="ficha menos">−</span>', "\\smallskip": "", "\\medskip": "", "\\bigskip": "", "\\centering": "", "\\hfill": " "}
ENVOLTORIOS = {"\\textbf": ("<strong>", "</strong>"), "\\textit": ("<em>", "</em>"), "\\emph": ("<em>", "</em>"),
               "\\underline": ("<u>", "</u>"), "\\textsf": ("", ""), "\\text": ("", ""), "\\mbox": ("", ""),
               "\\fbox": ('<span class="caja">', "</span>"), "\\ro": ('<span class="ro">', "</span>"),
               "\\az": ('<span class="az">', "</span>"), "\\ci": ('<span class="ci">', "</span>")}


def _llave(t, i):
    """t[i] == '{' -> (contenido, índice después de la llave que cierra)."""
    assert t[i] == "{", t[i:i + 20]
    n, j = 0, i
    while j < len(t):
        if t[j] == "\\":
            j += 2
            continue
        if t[j] == "{":
            n += 1
        elif t[j] == "}":
            n -= 1
            if n == 0:
                return t[i + 1:j], j + 1
        j += 1
    raise ValueError("llave sin cerrar: " + t[i:i + 40])


def normalizar_formula(m):
    """Ajustes para que KaTeX acepte lo que pdflatex acepta."""
    m = re.sub(r"\\,\s*\^", r"\\,{}^", m)          # 77\,^\circ: KaTeX no pone exponente sobre un espacio
    m = re.sub(r"(^|[^\\])\\\s*\^", r"\1{}^", m)
    return m.strip()


def texto_web(t):
    out, i, n = [], 0, len(t)
    while i < n:
        c = t[i]
        if c == "$":
            doble = t.startswith("$$", i)
            a = i + (2 if doble else 1)
            j = a
            while j < n and not (t[j] == "$" and t[j - 1] != "\\"):
                j += 1
            f = normalizar_formula(t[a:j])
            out.append(f"\\[{f}\\]" if doble else f"\\({f}\\)")
            i = j + (2 if doble else 1)
        elif t.startswith("\\[", i) and "\\]" in t[i:]:
            j = t.index("\\]", i)
            out.append(f"\\[{normalizar_formula(t[i + 2:j])}\\]")
            i = j + 2
        elif t.startswith("\\begin{itemize}", i) or t.startswith("\\begin{enumerate}", i):
            out.append("<ul>" if "itemize" in t[i:i + 16] else "<ol>")
            i = t.index("}", i) + 1
        elif t.startswith("\\end{itemize}", i) or t.startswith("\\end{enumerate}", i):
            out.append("</li></ul>" if "itemize" in t[i:i + 14] else "</li></ol>")
            i = t.index("}", i) + 1
        elif t.startswith("\\item", i):
            prev = "".join(out)
            abierto = prev.rfind("<li>") > max(prev.rfind("<ul>"), prev.rfind("<ol>"))
            out.append(("</li>" if abierto else "") + "<li>")
            i += 5
        elif t.startswith("\\definicion{", i) or t.startswith("\\recordemos{", i):
            dentro, fin = _llave(t, t.index("{", i))
            clase = "definicion" if t.startswith("\\definicion", i) else "recordemos"
            out.append(f'<div class="{clase}">{formula_web(dentro)}</div>')
            i = fin
        elif t.startswith("[[fig:", i):
            j = t.index("]]", i)
            out.append(f'<figure data-fig="{t[i + 6:j]}"></figure>')
            i = j + 2
        elif c == "\\":
            m = re.match(r"\\\\(\[(?!\[)[^\]]*\])?|\\[a-zA-Z]+\*?|\\.", t[i:])
            cmd = m.group(0)
            if cmd.startswith("\\\\"):
                out.append("<br>")
                i += len(cmd)
            elif cmd == "\\$":
                out.append("$")
                i += 2
            elif cmd in ENVOLTORIOS:
                k = i + len(cmd)
                while k < n and t[k] == " ":
                    k += 1
                if k < n and t[k] == "{":
                    dentro, fin = _llave(t, k)
                    a, b = ENVOLTORIOS[cmd]
                    out.append(a + texto_web(dentro) + b)
                    i = fin
                else:
                    out.append(cmd)
                    i += len(cmd)
            elif cmd in TEXTO_SIMPLE:
                out.append(TEXTO_SIMPLE[cmd])
                i += len(cmd)
                if cmd[1:].isalpha() and i < n and t[i] == " " and TEXTO_SIMPLE[cmd] in ("", "<br>"):
                    i += 1
            else:
                out.append(cmd)            # queda a la vista: restos() lo informa
                i += len(cmd)
        elif c == "{" and t.startswith("{,}", i):
            out.append(",")
            i += 3
        elif c in "{}":
            i += 1
        elif c == "~":
            out.append("\u00a0")
            i += 1
        elif c == "\n":
            out.append(" ")
            i += 1
        else:
            out.append(html.escape(c, quote=False))
            i += 1
    return re.sub(r"(<br>\s*)+$", "", "".join(out)).strip()


def formula_web(t):
    """Campo que completo es fórmula (definición o recuadro de la teoría)."""
    if "\\begin" in t:
        return f"\\[\\displaystyle {normalizar_formula(t)}\\]"
    return "".join(f"\\[\\displaystyle {normalizar_formula(x)}\\]" for x in t.split("\\\\") if x.strip())


def restos(h):
    """Comandos LaTeX que quedaron en la parte de texto (fuera de \\( \\) y \\[ \\])."""
    solo = re.sub(r"\\\(.*?\\\)|\\\[.*?\\\]", "", h, flags=re.S)
    return sorted(set(re.findall(r"\\[a-zA-Z]+|\\.", solo)))


def formulas(h):
    """[(fórmula, destacada)] de un HTML producido por texto_web o formula_web."""
    return [(m.group(1) or m.group(2), m.group(2) is not None) for m in re.finditer(r"\\\((.*?)\\\)|\\\[(.*?)\\\]", h, flags=re.S)]
