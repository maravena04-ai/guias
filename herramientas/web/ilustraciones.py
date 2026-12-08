"""ilustraciones.py · Separa la ilustración de la teoría en cuadros: un dibujo por cuadro, con su rótulo debajo.

En teoria.json, "ilustracion" cita una figura (figuras/<código>.tex) que a veces junta varios dibujos (varios
tikzpicture seguidos: agudo, recto, obtuso…). Para la vista previa del generador, cada dibujo va en su propio
cuadro, y si el dibujo trae su nombre como un nodo de texto al pie (\\node[font=\\small] at (…) {agudo};), ese
texto pasa a ser el rótulo del cuadro. Los SVG de cada dibujo se guardan en salida/ilustraciones/ (material
generado, fuera de Git) y solo se recompilan cuando cambia su fuente.

Uso: ilustracion(código) → [{"c": código del SVG, "p": rótulo o ""}, …] y svg(código) → texto del SVG.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import hashlib
import os
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CACHE = os.path.join(RAIZ, "salida", "ilustraciones")
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
import figuras_svg  # noqa: E402

TIKZ = re.compile(r"\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}", re.S)
# nodo de rótulo: texto simple (sin fórmulas) en letra chica, que nombra el dibujo
ROTULO = re.compile(r"^[ \t]*\\node\[font=\\(?:small|footnotesize)\][^\n{]*\{([^${}\\]{2,40})\};[ \t]*\n?", re.M)


import json  # noqa: E402

_ROT = None


def rotulos():
    global _ROT
    if _ROT is None:
        ruta = os.path.join(RAIZ, "curriculo", "rotulos_ilustraciones.json")
        _ROT = json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else {}
    return _ROT


def piezas(cod):
    """Los dibujos de la figura, cada uno con su rótulo (o ""); None si la figura es un solo dibujo sin rótulo."""
    ruta = rutas.figura(cod, ".tex")
    if not os.path.exists(ruta):
        return None
    t = open(ruta, encoding="utf-8").read()
    dib = TIKZ.findall(t)
    if len(dib) < 2:
        return None
    r = []
    for k, d in enumerate(dib):
        rot = ROTULO.findall(d)
        if len(rot) == 1:
            d = ROTULO.sub("", d, count=1)
        c = f"{cod}~{k + 1}"
        r.append((c, d, rot[0].strip() if len(rot) == 1 else rotulos().get(c, "")))
    return r


def _compila(par):
    clave, fuente = par
    dest = os.path.join(CACHE, clave + ".svg")
    if os.path.exists(dest):
        return True
    with tempfile.TemporaryDirectory() as tmp:
        tex = os.path.join(tmp, "f.tex")
        open(tex, "w", encoding="utf-8").write("\\begin{center}" + fuente + "\\end{center}")
        ok = figuras_svg.convertir(tex, tmp)
        if ok:
            os.replace(os.path.join(tmp, "f.svg"), dest)
        return ok


def preparar(codigos):
    """Compila (en paralelo y solo lo nuevo) los dibujos sueltos de las figuras dadas; devuelve {código: cuadros}."""
    os.makedirs(CACHE, exist_ok=True)
    res, tareas = {}, []
    for cod in codigos:
        ps = piezas(cod)
        if not ps:
            continue
        cuadros = []
        for c, d, p in ps:
            clave = c.replace("~", "_") + "_" + hashlib.sha1(d.encode()).hexdigest()[:8]
            tareas.append((clave, d))
            cuadros.append({"c": c, "p": p, "_k": clave})
        res[cod] = cuadros
    with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as ex:
        list(ex.map(_compila, tareas))
    return res


def svg(clave):
    ruta = os.path.join(CACHE, clave + ".svg")
    return open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else None
