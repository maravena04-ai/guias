"""sentido.py · Revisa que cada ejercicio e ítem tenga sentido por sí solo (pedido del docente, 07-12-2026).

Lo usa validar.py (regla 18, ERROR). Detecta:
  · referencias a otro ejercicio sin sus datos («la pirámide anterior», «con los datos anteriores», «en la misma
    figura»): en una guía armada al azar el ejercicio anterior no aparece;
  · coeficientes o términos escritos con un 1 que sobra: «1x», «(1x+9)», «1+1i»;
  · medidas imposibles en pirámides y conos: la apotema de una pirámide regular de base cuadrada debe ser mayor que
    la mitad del lado basal (si no, la altura da 0 o no existe), y la generatriz de un cono mayor que su radio y que
    su altura.
Uso: python3 herramientas/sentido.py   (informe de todo el banco)"""
import re

_NUM = r"(\d+(?:\{,\}\d+)?)"
_REF = re.compile(r"\b(?:del? (?:ejercicio|problema) (?:anterior|previo)|(?:la|el|los|las) (?:pirámide|cono|prisma|cilindro|"
                  r"triángulo|figura|mapa|problema|ejercicio|datos|cuerpo|gráfico|tabla)s? anterior(?:es)?|con los datos anteriores|"
                  r"(?:en|de) la misma figura|en el mismo gráfico)\b", re.I)
_UNO = re.compile(r"(?<![\d.,}{\\_^a-zA-Z])1(?=[a-z](?![a-zA-Z_]))")


def _n(s):
    return float(s.replace("{,}", "."))


def _limpio(t):
    return re.sub(r"\[\[fig:[^\]]*\]\]", "", t or "")


# Regla 43: enunciados completos. Una pregunta citada que habla de «estas opciones» las trae; una que nombra «la
# figura» o «la tabla» la muestra; en Chile el seno se escribe sen.
_OPCIONES = re.compile(r"cu[aá]l(?:es)? de (?:estas|estos|las siguientes|los siguientes)\b", re.I)
_FIGURA = re.compile(r"\b(?:con|en|según) (?:la|esta) (?:figura|imagen adjunta)\b"
                     r"|\bobserva (?:la|el) (?:figura|gráfico|tabla|dibujo|diagrama)\b"
                     r"|\b(?:en|según) la tabla\b(?! de Galton)(?!\s*[$:(])|\bla tabla de doble entrada\b"
                     r"|\bno está en la tabla\b", re.I)
_TIENE_FIG = re.compile(r"\[\[fig:|tikzpicture|\\begin\{(?:tabular|array)|\\plano|\\includegraphics|\\tabla")
_SIN = re.compile(r"\\sin(?![a-zA-Z])")


def incompleto(reg):
    """Problemas de enunciado incompleto (regla 43)."""
    t = reg.get("enunciado") or ""
    out = []
    m = re.search(r"«(.*)»", t, re.S)
    citada = m.group(1) if m else ""
    if citada and _OPCIONES.search(citada) and "A)" not in t and "Opciones:" not in t:
        out.append("cita una pregunta que habla de sus opciones sin mostrarlas")
    if not reg.get("alternativas") and _OPCIONES.search(t.replace(citada, "")) and not re.search(r":|\\newline|\bI\)|\ba\)", t):
        out.append("pregunta «¿cuál de estas…?» sin mostrar las opciones")
    if _FIGURA.search(t) and not _TIENE_FIG.search(t) and not reg.get("figura") and not reg.get("tabla"):
        out.append(f"nombra una figura o tabla que no muestra («{_FIGURA.search(t).group(0)}»)")
    textos = [t, reg.get("solucion") or "", reg.get("instruccion") or ""] + [str(a) for a in (reg.get("alternativas") or [])]
    if any(_SIN.search(x) for x in textos):
        out.append("escribe \\sin: en Chile el seno es sen (\\operatorname{sen})")
    return out


def problemas(reg):
    """Lista de problemas de sentido del registro (vacía si está bien)."""
    t = reg.get("enunciado") or ""
    out = []
    if reg.get("tipo") != "verdadero_falso" and _REF.search(t):
        out.append(f"remite a otro ejercicio («{_REF.search(t).group(0)}»): escribe sus datos en el enunciado")
    textos = [t, reg.get("solucion") or ""] + list(reg.get("alternativas") or [])
    for x in textos:
        for m in re.findall(r"\$[^$]*\$", x):
            if _UNO.search(m):
                out.append(f"coeficiente 1 escrito de más en «{m}»")
                break
        else:
            continue
        break
    out += incompleto(reg)
    tl = _limpio(t)
    # pirámide regular de base cuadrada: apotema > lado / 2
    if re.search(r"pirámide", tl, re.I) and re.search(r"apotema", tl, re.I) and not re.search(r"hexagonal|triangular|basal \$", tl, re.I):
        a = re.search(r"(?:\$a=|arista(?: basal)? (?:de )?\$|lado(?: basal)? (?:de )?\$)" + _NUM, tl)
        ap = re.search(r"(?:\$ap=|apotema (?:de )?\$(?:ap=)?)" + _NUM, tl)
        if a and ap and _n(ap.group(1)) <= _n(a.group(1)) / 2:
            out.append(f"pirámide imposible: la apotema ({ap.group(1)}) debe ser mayor que la mitad del lado ({a.group(1)})")
    # cono: generatriz mayor que radio y altura
    if re.search(r"\bcono", tl, re.I):
        g = re.search(r"(?:\$g=|generatriz (?:de )?\$(?:g=)?)" + _NUM, tl)
        rr = re.search(r"(?:\$r=|radio (?:de )?\$(?:r=)?)" + _NUM, tl)
        h = re.search(r"(?:\$h=|altura (?:de )?\$(?:h=)?)" + _NUM, tl)
        if g and rr and _n(g.group(1)) <= _n(rr.group(1)):
            out.append(f"cono imposible: la generatriz ({g.group(1)}) debe ser mayor que el radio ({rr.group(1)})")
        if g and h and _n(g.group(1)) <= _n(h.group(1)):
            out.append(f"cono imposible: la generatriz ({g.group(1)}) debe ser mayor que la altura ({h.group(1)})")
    return out


if __name__ == "__main__":
    import glob
    import json
    import os
    raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    n = 0
    for f in sorted(glob.glob(os.path.join(raiz, "contenido", "*", "*", "*", "*.json"))):
        if not f.endswith(("ejercicios.json", "items.json")):
            continue
        d = json.load(open(f, encoding="utf-8"))
        for r in d.get("ejercicios") or d.get("items") or []:
            if (r.get("revision") or {}).get("estado") == "rechazado":
                continue
            for p in problemas(r):
                n += 1
                print(r["id"], "·", p)
    print(f"{n} problemas de sentido")
