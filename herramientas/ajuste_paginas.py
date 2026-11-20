"""ajuste_paginas.py · Menos espacio en blanco al pie de las páginas, igual en todas las guías.

Una pregunta con espacio de respuesta (\\espacioresp{Xcm}) no se corta entre páginas. Si no cabe al pie, salta
entera a la página siguiente y deja un hueco. Al compilar, este módulo mide dónde quedó cada pregunta (\\pdfsavepos)
y corrige (todas las de una pasada a la vez, hasta que no quede nada que achicar):

1. Si achicando el espacio de respuesta de la pregunta que saltó (como mucho a la mitad y nunca bajo 1 cm) cabe en
   el hueco, se achica y la pregunta sube a la página anterior.
2. Si no, el hueco se entrega a la pregunta anterior: su espacio de respuesta crece hasta el pie de la página, así
   no queda blanco sin uso.

Se aplica en armar_guia.compilar a todo documento que tenga \\espacioresp (teórico-prácticas, evaluaciones, tickets
y talleres). Las versiones docentes no llevan espacio de respuesta y no cambian.
"""
import os
import re
import subprocess

CM = 1864679.8  # sp por cm
MIN_CM, MIN_FRAC = 1.0, 0.5  # un espacio achicado nunca baja de 1 cm ni de la mitad del original
HUECO_MIN = 1.5  # cm: huecos menores no se tocan
PAD = 0.35  # cm: del final de la cuadrícula al borde inferior de la caja de la pregunta
SEP = 0.65  # cm: separación entre dos preguntas
TOPE = 2.5  # cm: la pregunta que saltó empieza a lo más a esta distancia del borde superior del texto
VUELTAS = 12

ESP = re.compile(r"\\espacioresp\{([\d.]+)cm\}")
# entre dos preguntas seguidas solo puede haber instrucciones y listas; si hay otra cosa (título, teoría, ejemplos),
# el blanco no es un hueco entre preguntas y no se toca
ENTRE_OK = re.compile(r"^\s*$|^\s*(\\edneed\{[^}]*\})?\s*\\textit\{|^\s*\\(begin|end)\{enumerate\}")
MACROS = r"""
\newwrite\edposf
\AtBeginDocument{\immediate\openout\edposf=\jobname.pos
  \immediate\write\edposf{T \number\dimexpr\paperheight-1in-\voffset-\topmargin-\headheight-\headsep\relax}%
  \immediate\write\edposf{B \number\dimexpr\paperheight-1in-\voffset-\topmargin-\headheight-\headsep-\textheight\relax}}
\newcommand{\edini}[1]{\pdfsavepos\write\edposf{I #1 \number\count0 \space\number\pdflastypos}\nobreak}
\newcommand{\edfin}[1]{\pdfsavepos\write\edposf{F #1 \number\count0 \space\number\pdflastypos}}
"""


def _marcar(tex, esp):
    """Pone el espacio k-ésimo (esp[k], en cm) y las marcas \\edini{k} (antes de la pregunta) y \\edfin{k}."""
    k = -1
    out = []
    for linea in tex.split("\n"):
        if ESP.search(linea):
            def rep(m):
                nonlocal k
                k += 1
                return f"\\espacioresp{{{esp[k]:.2f}cm}}\\edfin{{{k}}}"
            nueva = ESP.sub(rep, linea)
            s = nueva.lstrip()
            if s.startswith("\\begin{edpregunta}") or s.startswith("\\item"):
                # la marca de inicio solo sirve si la línea tiene una sola pregunta
                if len(ESP.findall(linea)) == 1:
                    nueva = nueva[:len(nueva) - len(s)] + f"\\edini{{{k}}}" + s
            out.append(nueva)
        else:
            out.append(linea)
    return "\n".join(out)


def _contiguas(tex):
    """seguida[k]: True si entre la pregunta k-1 y la k solo hay instrucciones o cambios de lista."""
    lineas = tex.split("\n")
    idx = [i for i, l in enumerate(lineas) for _ in ESP.findall(l)]
    seguida = [False]
    for k in range(1, len(idx)):
        a, b = idx[k - 1], idx[k]
        seguida.append(a == b or all(ENTRE_OK.match(l) for l in lineas[a + 1:b]))
    return seguida


def _leer(pos):
    T = B = None
    ini, fin = {}, {}
    for l in open(pos, encoding="utf-8", errors="ignore"):
        p = l.split()
        if not p:
            continue
        if p[0] == "T":
            T = int(p[1]) / CM
        elif p[0] == "B":
            B = int(p[1]) / CM
        elif p[0] in ("I", "F") and len(p) == 4:
            (ini if p[0] == "I" else fin)[int(p[1])] = (int(p[2]), int(p[3]) / CM)
    return T, B, ini, fin


def _compilar(d, n, env):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-draftmode", n], cwd=d, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode == 0


def ajustar(ruta, env):
    """Reescribe el .tex de ruta con los espacios de respuesta ajustados. Devuelve cuántos cambios hizo."""
    if os.environ.get("SIN_AJUSTE"):
        return 0
    tex = open(ruta, encoding="utf-8").read()
    if "\\espacioresp{" not in tex or "\\begin{document}" not in tex:
        return 0
    orig = [float(x) for x in ESP.findall(tex)]
    if not orig:
        return 0
    esp = list(orig)
    seguida = _contiguas(tex)
    d, n = os.path.split(ruta)
    base = n[:-4]
    trabajo = base + "_ajuste"
    pre = tex.replace("\\begin{document}", MACROS + "\\begin{document}", 1)
    hechos, extendidos = 0, set()
    for _ in range(VUELTAS):
        open(os.path.join(d, trabajo + ".tex"), "w", encoding="utf-8").write(_marcar(pre, esp))
        if not _compilar(d, trabajo + ".tex", env):
            break
        T, B, ini, fin = _leer(os.path.join(d, trabajo + ".pos"))
        if T is None or not fin:
            break
        achicar, extender = [], []
        for k in range(1, len(esp)):
            if not seguida[k] or k not in fin or k - 1 not in fin or k not in ini:
                continue
            p, yk = fin[k]
            pa, ya = fin[k - 1]
            pi, yi = ini[k]
            if pa != p - 1:
                continue  # la anterior no está en la página previa
            if not (pi == p - 1 or (pi == p and yi >= T - TOPE)):
                continue  # la pregunta no abre la página: el salto lo causó otra cosa (título, teoría)
            hueco = (ya - PAD - SEP) - B
            if hueco < HUECO_MIN:
                continue
            falta = (T - yk + PAD) - hueco + 0.25
            if falta <= esp[k] - max(MIN_CM, MIN_FRAC * orig[k]):
                achicar.append((k, falta))
            elif k - 1 not in extendidos:
                extender.append((k - 1, hueco))
        if achicar:  # todas a la vez: si una ya no hacía falta, solo queda un poco más chica
            for k, falta in achicar:
                esp[k] = round(esp[k] - falta - 0.05, 2)
            hechos += len(achicar)
            continue
        if not extender:
            break
        # sin nada más que achicar, la página ya no se mueve: los huecos pasan a la pregunta anterior
        for k, hueco in extender:
            esp[k] = round(esp[k] + hueco - 0.3, 2)
            extendidos.add(k)
        hechos += len(extender)
        break
    for ext in (".tex", ".aux", ".log", ".out", ".pos", ".pdf"):
        p = os.path.join(d, trabajo + ext)
        if os.path.exists(p):
            os.remove(p)
    if hechos:
        # el documento final no lleva marcas: solo los espacios corregidos
        k = iter(range(len(esp)))
        tex = ESP.sub(lambda m: f"\\espacioresp{{{esp[next(k)]:.2f}cm}}", tex)
        open(ruta, "w", encoding="utf-8").write(tex)
    return hechos
