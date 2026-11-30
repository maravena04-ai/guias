"""ajuste_paginas.py · Menos espacio en blanco al pie de las páginas, igual en todas las guías.

Una pregunta con espacio de respuesta (\\espacioresp{Xcm}) no se corta entre páginas. Si no cabe al pie, salta
entera a la página siguiente y deja un hueco. Al compilar, este módulo mide dónde quedó cada pregunta (\\pdfsavepos)
y corrige (todas las de una pasada a la vez, hasta que no quede nada que achicar):

1. Si achicando el espacio de respuesta de la pregunta que saltó (como mucho a la mitad y nunca bajo 1 cm) cabe en
   el hueco, se achica y la pregunta sube a la página anterior.
2. Si no, la cuadrícula de la pregunta anterior crece hasta el pie de la página: el hueco queda cuadriculado, no en
   blanco. El espacio propio de cada pregunta se anticipa a su respuesta (latex.alto_respuesta).

3. Si lo que saltó no es una pregunta sino un bloque que no se achica (un título de tema, el apartado de
   construcción, un ejercicio de dibujo), se achican los espacios de respuesta de todas las preguntas de la página
   anterior (repartido según lo que cada una puede ceder, sin bajar de la mitad ni de 1 cm) hasta que el bloque
   suba. Si ni así cabe, el hueco pasa a la última pregunta de la página.

Una fila de dos columnas (\\edfila, editorial.sty) lleva un solo \\espacioresp: se trata como una pregunta y sus
dos cuadrículas crecen o se achican juntas.

Se aplica en armar_guia.compilar a todo documento que tenga \\espacioresp (teórico-prácticas, evaluaciones, tickets
y talleres). Las versiones docentes no llevan espacio de respuesta y no cambian.
"""
import os
import re
import subprocess

CM = 1864679.8  # sp por cm
MIN_CM, MIN_FRAC = 1.0, 0.5  # un espacio achicado nunca baja de 1 cm ni de la mitad del original
HUECO_MIN = 1.5  # cm: huecos menores no se tocan
CRECE_MAX = 30.0  # cm: el hueco al pie se cuadricula entero (preferencia del docente: no dejar blanco)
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
\newcommand{\edlin}[1]{\pdfsavepos\write\edposf{L #1 \number\count0 \space\number\pdflastypos}}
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
            if s.startswith(("\\begin{edpregunta}", "\\item", "\\edfila")):
                # la marca de inicio solo sirve si la línea tiene una sola pregunta
                if len(ESP.findall(linea)) == 1:
                    nueva = nueva[:len(nueva) - len(s)] + f"\\edini{{{k}}}" + s
            out.append(nueva)
        else:
            out.append(linea)
    return "\n".join(out)


BLOQUE = re.compile(r"^(\\edneed\{[^}]*\}|(?:\\edbanda\{[^\n]*?\}\{[^\n]*?\})?\\edtema\{[^}]*\}\{[^}]*\})")
NEED = re.compile(r"^\\edneed\{([\d.]+)(cm|\\baselineskip)\}")


def _bloques(tex):
    """Marca \\edlin{j} justo después del comienzo de cada bloque que no se achica (título de tema, apartado,
    ejercicio de dibujo) que sigue a una pregunta con espacio de respuesta. Devuelve el tex y, por bloque, la
    pregunta que lo antecede y cuánto espacio pide (cm, de su \\edneed; 3 cm si no dice)."""
    lineas = tex.split("\n")
    out, info, k, j = [], [], -1, 0
    for l in lineas:
        n = len(ESP.findall(l))
        m = BLOQUE.match(l)
        if m and k >= 0 and not n:
            nd = NEED.match(l)
            pide = (float(nd.group(1)) * (1 if nd.group(2) == "cm" else 0.48)) if nd else 3.0
            resto = l[m.end():]
            # una marca suelta entre párrafos puede quedar al pie mientras el texto salta: va dentro del párrafo
            marca = ("\\leavevmode" if resto.startswith("\\textit") else "") + f"\\edlin{{{j}}}"
            out.append(l[:m.end()] + marca + resto)
            info.append((k, pide, not info or info[-1][0] != k))  # primero: el bloque va justo tras la pregunta
            j += 1
        else:
            out.append(l)
        k += n
    return "\n".join(out), info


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
    ini, fin, lin = {}, {}, {}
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
        elif p[0] == "L" and len(p) == 4:
            lin[int(p[1])] = (int(p[2]), int(p[3]) / CM)
    return T, B, ini, fin, lin


def _compilar(d, n, env):
    r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", "-draftmode", n], cwd=d, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return r.returncode == 0


def _bloques_arriba(d, trabajo, pre, esp, orig, env, ampliadas):
    """Fase 2: un bloque que no se achica saltó a la página siguiente dejando un hueco: se achican las preguntas de
    la página anterior hasta que suba; si no alcanza, el hueco pasa a la última pregunta. Cambia esp en el lugar."""
    con_marcas, info = _bloques(pre)
    if not info:
        return 0
    base = list(esp)
    pedido = {}  # bloque j -> cm que se quitan a su página
    fallidos = {}  # bloque j -> (pregunta k, hueco)
    hueco0 = {}  # hueco medido antes de achicar nada
    hechos = 0
    for _ in range(VUELTAS):
        esp[:] = base
        for j, D in pedido.items():
            _repartir(esp, orig, D, _pagina_de(j, info, fin_ref))
        open(os.path.join(d, trabajo + ".tex"), "w", encoding="utf-8").write(_marcar(con_marcas, esp))
        if not _compilar(d, trabajo + ".tex", env):
            break
        T, B, ini, fin, lin = _leer(os.path.join(d, trabajo + ".pos"))
        if T is None:
            break
        fin_ref.clear()
        fin_ref.update(fin)
        cambio = False
        for j, (k, pide, primero) in enumerate(info):
            if j not in lin or k not in fin:
                continue
            pl, yl = lin[j]
            pk, yk = fin[k]
            if pl != pk + 1 or yl < T - 3.5:
                continue  # el bloque no saltó (o ya subió)
            if primero and j not in hueco0 and j not in pedido:
                hueco0[j] = (yk - PAD) - B
            if primero:
                hueco = (yk - PAD) - B
                if hueco < HUECO_MIN and j not in pedido:
                    continue
            else:
                # tras otro bloque (p. ej. el ejercicio de dibujo): ese bloque debe haber quedado en la página anterior
                if j - 1 not in lin or lin[j - 1][0] != pk:
                    continue
                hueco = None
            paginas = [q for q, (pq, _) in fin.items() if pq == pk]
            capacidad = sum(esp[q] - max(MIN_CM, MIN_FRAC * orig[q]) for q in paginas) + pedido.get(j, 0)
            D = pedido.get(j, max(0.5, pide - hueco + 0.3) if hueco is not None else 1.0) + (1.0 if j in pedido else 0)
            if D <= capacidad and D < 15:
                pedido[j] = D
                cambio = True
            elif j not in fallidos:
                pedido.pop(j, None)
                fallidos[j] = (k, hueco0.get(j) if primero else None)
                ampliadas.setdefault(k, (pk, None))
                cambio = True
        if os.environ.get("AJUSTE_DEBUG"):
            print("fase2", dict(pedido), fallidos, {j: lin.get(j) for j in list(pedido)[:5]})
        if not cambio:
            break
    esp[:] = base
    for j, D in pedido.items():
        hechos += _repartir(esp, orig, D, _pagina_de(j, info, fin_ref))
    for j, (k, hueco) in fallidos.items():
        if hueco is not None and hueco >= HUECO_MIN:
            ampliadas[k] = (ampliadas.get(k, (None,))[0], esp[k])
            esp[k] = round(esp[k] + min(CRECE_MAX, hueco - 0.3), 2)
            hechos += 1
    return hechos


fin_ref = {}


def _verificar(d, trabajo, pre, esp, ampliadas, env):
    """Comprobación final: una pregunta agrandada para llenar un hueco no puede terminar empujada a la página
    siguiente (los demás ajustes mueven el contenido de arriba). Si pasó, vuelve a su espacio anterior."""
    deshechas = 0
    for _ in range(3):
        cand = {k: v for k, v in ampliadas.items() if v[0] is not None and v[1] is not None}
        if not cand:
            break
        open(os.path.join(d, trabajo + ".tex"), "w", encoding="utf-8").write(_marcar(pre, esp))
        if not _compilar(d, trabajo + ".tex", env):
            break
        _, _, ini, fin, _ = _leer(os.path.join(d, trabajo + ".pos"))
        malas = [k for k, (pag, _) in cand.items() if k in ini and ini[k][0] > pag]
        if os.environ.get("AJUSTE_DEBUG"):
            print("verificar", malas)
        if not malas:
            break
        for k in malas:
            esp[k] = ampliadas.pop(k)[1]
            deshechas += 1
    return deshechas


def _pagina_de(j, info, fin):
    """Preguntas de la página donde quedó la pregunta que antecede al bloque j."""
    k = info[j][0]
    if k not in fin:
        return [k]
    p = fin[k][0]
    return [q for q, (pq, _) in fin.items() if pq == p]


def _repartir(esp, orig, D, preguntas):
    """Quita D cm entre las preguntas, en proporción a lo que cada una puede ceder."""
    holg = {q: max(0.0, esp[q] - max(MIN_CM, MIN_FRAC * orig[q])) for q in preguntas}
    tot = sum(holg.values())
    if tot <= 0:
        return 0
    f = min(1.0, D / tot)
    for q, h in holg.items():
        esp[q] = round(esp[q] - h * f, 2)
    return len([h for h in holg.values() if h > 0])


def ajustar(ruta, env):
    """Reescribe el .tex de ruta con los espacios de respuesta ajustados. Devuelve cuántos cambios hizo."""
    if os.environ.get("SIN_AJUSTE"):
        return 0
    tex = open(ruta, encoding="utf-8").read()
    if "\\espacioresp{" not in tex or "\\begin{document}" not in tex:
        return 0
    # regla 16: por defecto el espacio de cada pregunta es el que necesita para resolverla y no se achica (solo
    # crece para cuadricular un hueco); con "% espacio: optimizado" se puede achicar a la mitad para ahorrar hojas
    global MIN_FRAC
    MIN_FRAC = 0.5 if tex.startswith("% espacio: optimizado") else 1.0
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
    ampliadas = {}  # pregunta -> (página donde estaba, espacio antes de agrandarla)
    for _ in range(VUELTAS):
        open(os.path.join(d, trabajo + ".tex"), "w", encoding="utf-8").write(_marcar(pre, esp))
        if not _compilar(d, trabajo + ".tex", env):
            break
        T, B, ini, fin, _ = _leer(os.path.join(d, trabajo + ".pos"))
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
            propia = esp[k] - max(MIN_CM, MIN_FRAC * orig[k])
            if falta <= propia:
                achicar.append((k, falta, []))
                continue
            # no basta con achicar la que saltó: también ceden las preguntas de la página anterior
            antes = [q for q, (pq, _) in fin.items() if pq == p - 1 and q not in extendidos]
            cap = sum(max(0.0, esp[q] - max(MIN_CM, MIN_FRAC * orig[q])) for q in antes)
            if falta <= propia + cap and propia + cap > 0.05:
                achicar.append((k, propia, [(antes, falta - propia)]))
            elif k - 1 not in extendidos:
                extender.append((k - 1, hueco))
        # los huecos que no se pueden cerrar pasan a la pregunta anterior (no mueve nada más)
        for k, hueco in extender:
            ampliadas.setdefault(k, (fin[k][0], esp[k]))
            esp[k] = round(esp[k] + min(CRECE_MAX, hueco - 0.3), 2)
            extendidos.add(k)
        hechos += len(extender)
        if not achicar:
            break
        for k, falta, grupos in achicar:  # todas a la vez: si una ya no hacía falta, solo queda un poco más chica
            esp[k] = round(esp[k] - falta - 0.05, 2)
            for qs, D in grupos:
                _repartir(esp, orig, D + 0.05, qs)
        hechos += len(achicar)
    hechos += _bloques_arriba(d, trabajo, pre, esp, orig, env, ampliadas)
    hechos += _verificar(d, trabajo, pre, esp, ampliadas, env)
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
