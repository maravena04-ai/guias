"""editorial.py · Guía teórico-práctica de la plataforma con estilo editorial (plantillas/editorial.sty).

Mezcla la ficha de trabajo del docente con la guía de estudio de editorial:
  · objetivos al inicio: el OA oficial y el objetivo propio de la guía (uno por subtema, o el de la receta),
  · por subtema: explicación en párrafos, definiciones y propiedades en cajas, pasos a seguir, ejemplos resueltos
    paso a paso, error frecuente y estrategia del experto (de teoria_ampliada.json),
  · ejercicios del banco en dos columnas (filas de dos recuadros de igual alto), cada uno numerado con su
    dificultad y cuadrícula; los que traen figura, tabla, recta o plano van a todo el ancho,
  · "Ponte a prueba" (opcional, solo si la receta trae "ponte_a_prueba": n): n preguntas de selección múltiple del
    banco de ítems; con ella, estudiante: hoja de respuestas y tabla de logro; docente: solucionario comentado (por qué cada distractor es
    incorrecto).
Sin portada ni índice. Lo usa armar_guia.tex_receta cuando la receta es tipo teoria, tiene hoja y su
estilo no es "ficha"."""
import random
import re

import graficas as GR
import latex as L
import objetivos as O

COLOR_EJE = {"numeros": "ed-numeros", "algebra": "ed-algebra", "geometria": "ed-geometria", "datos": "ed-datos",
             "probabilidad": "ed-datos", "estadistica": "ed-datos"}
ESPACIO_CM = {"linea": 1.5, "corto": 2.5, "medio": 3.5, "largo": 4.5}  # cuadrícula dentro del recuadro
DIF_TXT = {"B": "básico", "M": "medio", "A": "avanzado"}



def unir_pasos(pasos):
    """Un paso que solo dice «$=36$» continúa el cálculo del paso anterior: se escribe en la misma línea
    («$\\square=(-12)\\cdot(-3)=36$»), porque suelto parece que le falta el lado izquierdo (evaluación de la guía
    de Números de 8°, 14-12-2026). Lo usan el PDF y la vista previa web."""
    out = []
    for x in pasos or []:
        if out and isinstance(x, str) and x.lstrip().startswith("$="):
            p = out[-1].rstrip()
            punto = p.endswith(".")
            p = p[:-1] if punto else p
            if p.endswith("$"):
                y = p[:-1] + x.strip()[1:]
                out[-1] = y + "." if punto and not y.endswith(".") else y
                continue
        out.append(x)
    return out

def color(cat):
    for k, v in COLOR_EJE.items():
        if k in cat.get("carpeta", ""):
            return v
    return "ed-geometria"


def _caja(entorno, titulo, formula, lectura=None, concepto=None):
    """Recuadro de fórmula: primero la frase que define el concepto, después la fórmula y al final una línea natural
    por cada símbolo (pedidos del docente, 04-12-2026: «las fórmulas no queden sueltas», «que sea natural», «no
    defines nada, das la fórmula y después explicas»). Concepto y lectura vienen de lecturas_formulas.py."""
    if isinstance(lectura, str):
        lectura = [lectura]
    # una línea natural por símbolo, sin viñetas: «$a$ es …»
    pie = ("\\edlectura{" + "\\par ".join(L.tx(x) for x in lectura) + "}") if lectura else ""
    cab = f"\\edconcepto{{{L.tx(concepto)}}}" if concepto else ""
    # R36 (13-12-2026): un recuadro que solo tiene frases (\\text{…}) va como texto normal, no como fórmula
    if formula and not re.sub(r"\\text\{[^{}]*\}|\\\\|\\q?quad|[\s.,;:]", "", formula):
        lineas = [" ".join(re.findall(r"\\text\{([^{}]*)\}", x)).strip() for x in re.split(r"\\\\", formula)]
        return (f"\\begin{{{entorno}}}{{{titulo}}}{cab}\\par\\smallskip " + "\\par ".join(L.tx(x) for x in lineas if x)
                + f"{pie}\\end{{{entorno}}}")
    return (f"\\begin{{{entorno}}}{{{titulo}}}{cab}\\[\\begin{{gathered}}{L.tx(formula)}\\end{{gathered}}\\]{pie}"
            f"\\end{{{entorno}}}")


def _sin_dos_puntos(t):
    return t.strip().rstrip(":").strip()


EJE = {"NUM": "Números", "ALG": "Álgebra y funciones", "GEO": "Geometría", "DAT": "Probabilidad y estadística",
       "PRO": "Probabilidad y estadística", "EST": "Probabilidad y estadística"}


def objetivos_guia(r, subs, teo, nom, cats=None):
    """Objetivo de aprendizaje de la guía (no el OA del currículum): [(contenido o None, [acciones])].
    Sale de la receta (objetivo: texto o lista) o de las temáticas elegidas (objetivos.py); una temática con teoría
    ampliada usa su objetivo propio."""
    import armar_guia as A
    cats = cats or []
    propio = [r["objetivo"]] if isinstance(r.get("objetivo"), str) else list(r.get("objetivo") or [])
    usados = {A.contenido_de(s) for s in subs}
    if propio and len([c for c in cats if c["id"] in usados]) <= 1:
        return [(None, propio)]
    # guía de varios contenidos (REGLAS_GUIAS 34): el objetivo del docente va primero y cada contenido trae el suyo
    grupos = [(None, propio)] if propio else []
    for c in cats or [None]:
        temas = [(s, nom[s]) for s in subs if c is None or A.contenido_de(s) == c["id"]]
        if not temas:
            continue
        amp = {s: teo[s]["_amp"]["objetivo"] for s, _ in temas if (teo.get(s, {}).get("_amp") or {}).get("objetivo")}
        grupos.append((c["titulo"] if c and len(cats) > 1 else None,
                       O.acciones(c["titulo"] if c else "", temas, amp)))
    return grupos


def objetivo_breve(r, cats):
    """Objetivo de aprendizaje en una oración (pruebas, tickets, alternativas): el del docente (receta "objetivo") o
    una recomendación desde los contenidos, no desde cada temática, para que el recuadro no ocupe la página."""
    if r.get("objetivo"):
        o = r["objetivo"]
        return o if isinstance(o, str) else " ".join(o)
    temas = []
    for c in cats:
        tit = c["titulo"]
        if ":" in tit:  # "Números enteros: multiplicación y división" -> "multiplicación y división de números enteros"
            a, b = (x.strip() for x in tit.split(":", 1))
            tit = b + " de " + O._baja(a)
        temas.append(O._baja(tit))
    temas = list(dict.fromkeys(temas))
    t = temas[0] if len(temas) == 1 else ", ".join(temas[:-1]) + (", y " if len(temas) == 2 else " y ") + temas[-1]
    return "Resolver ejercicios y problemas de " + t + "."


def bases_breve(r, cats):
    """Bases Curriculares en una línea: el OA que escribe el docente (receta "oa") o el resumen de cada OA."""
    if r.get("oa"):
        return L.tx(r["oa"])
    niveles = len({c["nivel"] for c in cats}) > 1
    oas = list(dict.fromkeys((c["oa_numero"] + (f" ({L.NIVEL_TEXTO[c['nivel']]})" if niveles else ""),
                              c.get("oa_oficial") or c.get("oa_resumen") or "")
                             for c in cats))
    return "; ".join(f"\\textbf{{{n}:}} {t.rstrip('.')}" for n, t in oas) + "."


def objetivo_texto(grupos):
    """El objetivo de aprendizaje en una línea (recuadro de los tickets, pruebas y guías de alternativas)."""
    return " ".join((f"\\textbf{{{t}:}} " if t else "") + " ".join(a) for t, a in grupos)


def _objetivos(cats, grupos):
    """Recuadro de objetivos compacto: con 5 o más logros van en dos columnas, y los OA del currículum en una línea
    (texto oficial solo si es breve; si no, número y nombre corto del OA)."""
    # un OA compartido por varios contenidos se nombra una vez (con el texto oficial, que es el mismo)
    vistos = {}
    for c in cats:
        vistos.setdefault((c["oa_numero"], c.get("oa_oficial", "")), (c["oa_numero"], c.get("oa_oficial", ""), c.get("oa_resumen", "")))
    oas = list(vistos.values())
    total = sum(len(acc) for _, acc in grupos)
    lista = r"\begin{itemize}[leftmargin=*,itemsep=0pt,topsep=1pt,parsep=0pt,label={\color{uc}\ding{51}}]"
    t = [r"\begin{edobjetivos}{Objetivo de aprendizaje de esta guía}",
         r"Al terminar la guía, serás capaz de:\par\nopagebreak"]
    dos = total >= 5
    if dos:
        t.append(r"\begin{multicols}{2}\raggedcolumns\small")
    for tit, acc in grupos:
        if tit:
            t.append(f"\\par\\smallskip\\textbf{{\\color{{uc}}{tit}}}\\par\\nopagebreak")
        t.append(lista + "".join(f"\\item {L.tx(x)}" for x in acc) + r"\end{itemize}")
    if dos:
        t.append(r"\end{multicols}")
    largo = sum(len(o) for _, o, _ in oas)
    if largo:  # siempre el texto oficial completo de cada OA (REGLAS_GUIAS 34, pedido del docente 07-12-2026)
        # sin «.;» entre un OA y el siguiente: cada texto pierde su punto final y la lista cierra con uno solo
        pie = "; ".join(re.sub(r"(OA \d+:)", r"\\textbf{\1}", o.rstrip().rstrip(".")) if o.startswith("OA ")
                        else f"\\textbf{{{n}:}} {o.rstrip().rstrip('.')}" for n, o, _ in oas if o) + "."
    else:
        pie = "; ".join(f"\\textbf{{{n}:}} {r or o[:90]}" for n, o, r in oas)
    t.append(r"\par\smallskip{\color{uc!50}\hrule}\par\smallskip{\footnotesize\textbf{\color{uc}Bases Curriculares.} "
             + pie + "}")
    t.append(r"\end{edobjetivos}")
    return t


def _fichas(t):
    return set(re.findall(r"[a-záéíóúñ]{3,}|\d+", re.sub(r"\\[a-zA-Z]+", " ", str(t or "")).lower()))


def _misma_caja(t1, c1, t2, c2):
    """Dos recuadros con el mismo título o con un 70 % o más de contenido en común."""
    n = lambda x: re.sub(r"[\s:.]", "", str(x or "")).lower()
    if n(t1) and n(t1) == n(t2) or n(c1) == n(c2):
        return True
    a, b = _fichas(c1), _fichas(c2)
    return bool(a and b) and len(a & b) / min(len(a), len(b)) >= 0.7


def _titulo(t):
    """Título de tema: un porcentaje escrito como fórmula ($100\\%$) va como texto (R23)."""
    return re.sub(r"\$(\d+(?:\{,\}\d+)?)\\%\$", r"\1\\%", t)


def _titulo_tema(b):
    """Título del tema; si es materia de cursos anteriores, lleva la etiqueta de repaso (R15)."""
    t = _titulo(b["titulo"])
    if b.get("ampliacion"):  # materia sobre el nivel (K03)
        t += " {\\normalfont\\small(Ampliación)}"
    return t + (f" {{\\normalfont\\small(Repaso {b['repaso']})}}" if b.get("repaso") else "")


def _teoria(b, cab=""):
    """Teoría de un subtema en cajas editoriales. b: bloque de teoria.json, con _amp si tiene teoría ampliada."""
    a = b.get("_amp") or {}
    t = []
    expl = a.get("explicacion") or [b["explicacion"]]
    figs = a.get("figuras", [])
    texto = "\n\n".join(L.tx(p) for p in expl)
    if len(figs) == 1 and "minipage" not in figs[0] and not a.get("lista"):
        # explicación y gráfico lado a lado; el título solo se pone si cabe con el bloque entero
        # si el bloque completo (banda, título y gráfico al lado) no cabe en lo que queda de página, la explicación
        # va a todo el ancho y el gráfico debajo: así se aprovecha el espacio y el título nunca queda solo
        extra = (r"+2cm" if "edbanda" in cab else "") + r"+3\baselineskip"
        # una figura del banco ([[fig:..]]) llega envuelta en center, que no puede ir dentro de la caja lateral
        fig = re.sub(r"^\s*\\begin\{center\}(.*)\\end\{center\}\s*$", r"\1", L.tx(figs[0]), flags=re.S)
        t.append(f"\\edladoarma{{{texto}}}{{{fig}}}\\par"
                 + (r"\edneed{8cm}" if "edbanda" in cab else r"\edneed{12\baselineskip}")
                 + r"\ifdim\dimexpr\ht\edladobox+\dp\edladobox" + extra + r"\relax>\dimexpr\pagegoal-\pagetotal\relax "
                 + cab + "\n\n" + texto
                 + r"\begin{center}" + fig + r"\end{center}\else " + cab + r"\edladopone\fi")
        figs = []
    else:
        t += [(r"\edneed{8cm}" if "edbanda" in cab else "") + cab, texto]
    if a.get("lista"):
        t.append(r"\begin{itemize}[leftmargin=*,itemsep=2pt,label={\color{uc}\ding{228}}]"
                 + "".join(f"\\item {L.tx(x)}" for x in a["lista"]) + r"\end{itemize}")
    if b.get("ilustracion"):
        t.append(r"\begin{center}" + L.tx(b["ilustracion"]) + r"\end{center}")
    t += [r"\begin{center}" + L.tx(f) + r"\end{center}" for f in figs]
    defs = [(d["titulo"], d["contenido"], d.get("lectura"), d.get("concepto")) for d in a.get("definiciones", [])]
    rec = b.get("recuadro")
    # un recuadro que repite (o casi repite) una definición de la teoría ampliada, por título o por contenido, no se
    # muestra dos veces (R17, revisión de la guía de números de 7°, 13-12-2026)
    if rec and "paso" in rec["titulo"].lower() and a.get("pasos"):  # R02: los pasos van una sola vez (lista)
        rec = None
    # misma frase de concepto también es la misma caja («Coeficientes fraccionarios» y «Eliminar denominadores», revisión de 8°, 14-12-2026)
    if rec and not any(_misma_caja(rec["titulo"], rec["contenido"], ti, c) or (con and con == rec.get("concepto"))
                       for ti, c, _, con in defs):
        t.append(_caja("edpropiedad", _sin_dos_puntos(L.tx(rec["titulo"])), rec["contenido"], rec.get("lectura"), rec.get("concepto")))
    # la fórmula del bloque base cierra la explicación como resumen; no se muestra si la teoría ampliada ya trae
    # sus propias definiciones o si solo repite lo que la explicación dijo sin expresar una relación
    if b.get("definicion") and not defs and not L.definicion_redundante(b):
        t.append(_caja("edpropiedad", "En resumen", b["definicion"], b.get("definicion_lectura"), b.get("definicion_concepto")))
    for ti, c, lec, con in defs:
        t.append(_caja("eddefinicion", _sin_dos_puntos(L.tx(ti)), c, lec, con))
    if not a.get("recordemos") and b.get("recordemos"):
        t.append(_caja("edpropiedad", "Recordemos que", b["recordemos"], b.get("recordemos_lectura"), b.get("recordemos_concepto")))
    t += [f"\\recordemostexto{{{L.tx(x)}}}" for x in a.get("recordemos", [])]
    t += [f"\\importante{{{L.tx(x)}}}" for x in b.get("importante", []) + a.get("importante", [])]
    t += [f"\\observacion{{{L.tx(x)}}}" for x in b.get("observacion", [])]
    if a.get("pasos"):
        t.append(f"\\edsub{{{_sin_dos_puntos(a.get('pasos_titulo', 'Pasos a seguir'))}}}")
        t.append(r"\begin{enumerate}[label=\textcolor{uc}{\textbf{\arabic*)}},itemsep=1pt]"
                 + "".join(f"\\item {L.tx(x)}" for x in a["pasos"]) + r"\end{enumerate}")
    ejemplos = a.get("ejemplos") or [dict(enunciado=e["enunciado"], pasos=[], resultado=e.get("resolucion", ""))
                                     for e in b.get("ejemplos", [])]
    if ejemplos:
        t.append(r"\edsub{Ejemplos resueltos}")
    for k, e in enumerate(ejemplos, 1):
        pasos = "".join(f"\\item {L.tx(x)}" for x in unir_pasos(e.get("pasos", [])))
        t.append(f"\\begin{{edejemplo}}{{Ejemplo resuelto {k}}}{L.tx(e['enunciado'])}\\par\\smallskip"
                 + (r"\textbf{Solución.}\begin{itemize}[leftmargin=1.3em,itemsep=0pt,topsep=2pt,"
                    r"label={\color{uc}\scriptsize$\blacktriangleright$}]" + pasos + r"\end{itemize}" if pasos else "")
                 + (f"\\textbf{{Respuesta:}} {L.tx(e['resultado'])}" if e.get("resultado") else "")
                 # comprobación del resultado (dimensión «Ejemplos resueltos» de la pauta del docente, 14-12-2026)
                 + (f"\\par\\smallskip{{\\color{{uc}}\\ding{{51}}}}~\\textbf{{Comprobación:}} {L.tx(e['comprobacion'])}"
                    if e.get("comprobacion") else "") + r"\end{edejemplo}")
    if a.get("error_frecuente"):
        t.append(f"\\begin{{ederror}}{L.tx(a['error_frecuente'])}\\end{{ederror}}")
    if a.get("consejo"):
        t.append(f"\\begin{{edconsejo}}{L.tx(a['consejo'])}\\end{{edconsejo}}")
    return t


def _respuesta(e):
    """Espacio para responder bajo el enunciado (solo estudiante): cuadrícula, recta o plano."""
    a = L.alto_respuesta(e)  # según lo que debe responder el estudiante (latex.alto_respuesta)
    if not a:
        return ""
    return L.espacio_tex(a) if isinstance(a, str) else f"\\espacioresp{{{a}cm}}"


_FIG = re.compile(r"^((?:(?!\\begin\{center\}).)*?)\\\\\s*\\begin\{center\}(\\begin\{tikzpicture\}"
                  r"(?:(?!\\end\{tikzpicture\}).)*\\end\{tikzpicture\}(?:\\noescala)?)\\end\{center\}(.*)$", re.S)


_FIG_CENTRO = re.compile(r"\\begin\{center\}\s*(\\begin\{tikzpicture\}(?:(?!\\end\{tikzpicture\}).)*\\end\{tikzpicture\})", re.S)


def _enunciado(txt):
    """Si el enunciado trae una figura al final, la pone al lado del texto (\\ejfig)."""
    m = _FIG.match(txt)
    if m and not m.group(3).strip():
        return f"\\ejfig{{{L.incisos(m.group(1))}}}{{{m.group(2)}}}"
    return txt


ANCHO_COL = 0.45  # caracteres por línea de una pregunta en media columna, respecto de una a todo el ancho
_ANCHA = re.compile(r"\\begin\{tabular\}|\\hspace\{2\.6cm\}")  # tabla de datos o unir con líneas: todo el ancho
# plano cartesiano o dos dibujos lado a lado: en media columna se achican hasta no leerse (pedido del docente, 08-12-2026)
_ANCHA_FIG = re.compile(r"\\plano\{|\\begin\{scope\}\[shift=\{\(\s*[3-9]")
_PLANO_CHICO = re.compile(r"(\\begin\{tikzpicture\}\[geo, scale=)0\.[1-4]\d*(\]\s*\\plano\{)")
_FIG_OK = re.compile(r"\\ejfig\{|\\adjustbox\{max width=\\linewidth, max totalheight=\\edgrafmax\}")


def _pregunta(e, docente):
    """(enunciado LaTeX, espacio de respuesta a todo el ancho, alto en cm si va en media columna o None si va a todo
    el ancho: tabla, unir con líneas, recta numérica o plano). Una figura va bajo el enunciado en la media columna."""
    en = _FIG_CENTRO.sub(lambda m: r"\begin{center}\adjustbox{max width=\linewidth, max totalheight=\edgrafmax}{"
                         + m.group(1) + "}", _enunciado(L.tx(e['enunciado'])))
    r = "" if docente else _respuesta(e)
    a = L.alto_respuesta(e, ANCHO_COL)  # la versión docente se arma igual (mismo orden y numeración), sin cuadrícula
    figs_sueltas = en.count(r"\begin{tikzpicture}") > len(_FIG_OK.findall(en))
    en = _PLANO_CHICO.sub(r"\g<1>0.5\2", en)
    if _ANCHA.search(en) or _ANCHA_FIG.search(en) or figs_sueltas or not isinstance(a, (int, float)) or not a:
        return en, r, None
    return en, r, (0 if docente else a)


def _una_linea(x):
    return re.sub(r"\s*\n\s*\n\s*", r"\\par ", x).replace("\n", " ")


def _ejercicios(items, docente, dos_columnas=True):
    """Ejercicios de un subtema en dos columnas (regla 14): filas de dos recuadros de igual alto. En cada fila TeX
    mide los dos enunciados y reparte la cuadrícula para que ambos terminen a la misma altura (\\edfila en
    editorial.sty). Los ejercicios se agrupan por instrucción y la instrucción va siempre sobre su grupo, fuera
    de los recuadros; si a un grupo le sobra uno, va a todo el ancho. Las preguntas que necesitan
    todo el ancho (tabla, unir con líneas, recta o plano) van al final, una por fila, igual que una que quede sin
    pareja. Con dos_columnas=False (el docente eligió «a todo el ancho») van todas una por fila, en su orden.
    docente: sin cuadrícula (versión docente o «solo enunciados»).
    items: [(instrucción, nota, ejercicio)]. Devuelve (líneas tex, ejercicios en el orden impreso)."""
    qs = [(ins, nota, e, *_pregunta(e, docente)) for ins, nota, e in items]
    cab = lambda q: (q[0] + (f" {q[1]}" if q[1] else "")) if q[0] else ""  # noqa: E731
    out, ultima = [], None

    def alto_fila(*qs):
        """Alto aproximado (cm) de la fila que sigue a una instrucción: enunciado, figura y cuadrícula. La instrucción
        pide ese espacio antes de escribirse, para no quedar sola al pie de la página (pedido del docente, 03-12-2026)."""
        alto = 0.0
        for q in qs:
            en = q[3]
            fig = 4.0 if r"\begin{tikzpicture}" in en or "[[fig:" in en else 0.0
            alto = max(alto, 1.6 + fig + (q[5] if isinstance(q[5], (int, float)) else 3.0))
        return min(alto + 1.0, 12.0)

    def instruccion(q, *fila):
        nonlocal ultima
        if cab(q) and cab(q) != ultima:
            out.append(f"\\edneed{{{alto_fila(*(fila or (q,))):.1f}cm}}\\textit{{{cab(q)}}}" + r"\par\nopagebreak")
        ultima = cab(q)

    # la instrucción siempre va fuera del recuadro (pedido del docente, 08-12-2026): los ejercicios se agrupan por
    # instrucción; cada grupo va en filas de dos y, si le sobra uno, ese va a todo el ancho bajo la misma instrucción
    grupos = {}
    for q in qs:
        grupos.setdefault(cab(q), []).append(q)
    orden = []
    for qg in grupos.values():
        pg = [q for q in qg if q[5] is not None] if dos_columnas else []
        ag = [q for q in qg if q[5] is None] if dos_columnas else list(qg)
        if len(pg) % 2:
            ag.insert(0, pg.pop())
        for i in range(0, len(pg), 2):
            izq, der = pg[i], pg[i + 1]
            instruccion(izq, izq, der)
            a1, a2 = izq[5], der[5]
            alto = max(a1, a2)
            esp = "" if docente else f"\\espacioresp{{{alto}cm}}"
            out.append(f"\\edfila{{{izq[2].get('dificultad', 'M')}}}{{{_una_linea(izq[3])}}}{{{a1}}}"
                       f"{{{der[2].get('dificultad', 'M')}}}{{{_una_linea(der[3])}}}{{{a2}}}{{{alto}}}{{{esp}}}")
            orden += [izq, der]
        for q in ag:
            instruccion(q)
            e, en, r, a = q[2], q[3], q[4], q[5]
            q2 = f"\\begin{{edpregunta}}[{e.get('dificultad', 'M')}]{en}" + r + r"\end{edpregunta}"
            # con plano o figura grande: el dibujo se achica (hasta 4 cm) antes de que la pregunta salte de página
            out.append("\\edcabe{" + q2 + "}" if "edgrafmax" in r + en else q2)
            orden.append(q)
    return out, [q[2] for q in orden]


def _alternativas(it):
    alts = [L.tx(a) for a in it["alternativas"]]
    return "\\edalternativasL" + "".join(f"{{{a}}}" for a in alts)  # siempre en vertical


def ponte_a_prueba(its, subs, n, excl, semilla):
    """n preguntas de selección múltiple, repartidas entre los subtemas y en orden de dificultad."""
    rng = random.Random(semilla)
    por = {s: [x for x in its if x["subtema"] == s and x["tipo"] == "seleccion_multiple" and x["id"] not in excl
               and x.get("verificado", True) and len(x.get("alternativas", [])) == 4] for s in subs}
    for v in por.values():
        rng.shuffle(v)
    out = []
    while len(out) < n and any(por.values()):
        for s in subs:
            if por[s] and len(out) < n:
                out.append(por[s].pop())
    return sorted(out, key=lambda x: (subs.index(x["subtema"]), "BMA".index(x.get("dificultad", "M"))))


def guia(r, cats, teo, sel, its, nom, secs, docente, nivel, cab, dur):
    """Tex completo de la guía editorial. secs: grupos de ejercicios por subtema (armar_guia.tex_receta)."""
    hoja = r["hoja"]
    if len(cats) > 1 and "tema_corto" not in r:  # encabezado: el eje, no el primer contenido
        cab = dict(cab, tema_corto=EJE.get(cats[0].get("eje"), cats[0]["titulo"]) + f" ({len(cats)} contenidos)")
    subs = list(dict.fromkeys(s["subtema"] for s in secs))
    excl = set(r.get("excluir", [])) | {x["id"] for k in sel for x in sel[k]}
    # «Ponte a prueba» (selección múltiple al final) es opcional: solo si la receta lo pide, con la cantidad que el
    # docente elija ("ponte_a_prueba": n). Sin el campo, o con 0, la guía no lo lleva.
    n_prueba = int(r.get("ponte_a_prueba") or 0)
    prueba = ponte_a_prueba(its, subs, n_prueba, excl, r.get("semilla", 1)) if n_prueba > 0 else []
    t = [L.preambulo_banco(hoja).replace(r"\usepackage{modopaes}", "\\usepackage{modopaes}\n\\usepackage{editorial}"),
         f"\\estilobanco{{{L.NIVEL_TEXTO[nivel]}}}{{{cab['tema_corto']}}}", r"\estiloplataforma",
         f"\\estiloeditorial{{{color(cats[0])}}}", *L.colores_tex(r), r"\begin{document}",
         # sin la línea «nivel · OA · n ejercicios y n preguntas» bajo el título (pedido del docente)
         f"\\tituloguia{{{cab['titulo']}}}{{{cab['subtitulo']}}}{{}}"]
    solo_ej = r["tipo"] == "ejercicios"  # guía de ejercicios: sin teoría ni ejemplos, objetivo breve (REGLAS_GUIAS 15)
    if solo_ej:
        t += [r"\begin{edobjetivos}{Objetivo de aprendizaje}" + L.tx(objetivo_breve(r, cats)),
              r"\par\smallskip{\color{uc!50}\hrule}\par\smallskip{\footnotesize\textbf{\color{uc}Bases Curriculares.} "
              + bases_breve(r, cats) + "}", r"\end{edobjetivos}"]
    else:
        t += _objetivos(cats, objetivos_guia(r, subs, teo, nom, cats))
    # disposición (regla 14) y espacio para responder (regla 16), elegidos por el docente
    # solo la teórico-práctica puede ir en dos columnas; la guía de ejercicios va a todo el ancho (pedido del docente)
    dos_col = r.get("tipo") == "teoria" and r.get("disposicion", "dos_columnas") != "una_columna"
    cuaderno = L.MODO_ESPACIO == "solo_enunciados"
    if cuaderno and not docente:
        t.append(r"\par\smallskip{\small\itshape\color{uc} Guía para desarrollar en el cuaderno: copia cada ejercicio "
                 r"y resuélvelo mostrando tu procedimiento.}\par")
    varios = len(cats) > 1
    cont = None
    for k, s in enumerate(subs, 1):
        b = teo[s]
        c = next((x for x in cats if s.startswith(x["id"] + "-")), None)
        if varios and c and c is not cont:  # guía de varios contenidos: banda al empezar cada uno
            cont = c
            oa_txt = c.get('oa_oficial') or c.get('oa_resumen') or ''
            pre = "" if oa_txt.startswith("OA ") else f"{c['oa_numero']} "  # «OA 9: … OA 10: …» ya trae sus números
            if len(re.findall(r"\bOA \d+:", oa_txt)) == 1 and oa_txt.startswith("OA "):  # un solo OA: «OA 6 (8.º básico): …», no «(8.º básico): OA 6: …» (revisión de 8°, 14-12-2026)
                pre, oa_txt = oa_txt.split(":", 1)[0] + " ", oa_txt.split(":", 1)[1].lstrip()
            nv = "" if re.search(r"básico|medio", c["oa_numero"]) else f"({L.NIVEL_TEXTO[c['nivel']]})"  # «OA 1 (6° básico)» ya dice su nivel
            banda = f"\\edbanda{{{c['titulo']}}}{{{(pre + nv).strip()}: {oa_txt}}}"
        else:
            banda = ""
        # la banda del contenido y el título del tema van juntos con el comienzo de la teoría
        grf = b.get("_graf")
        if solo_ej:
            t.append(r"\edneed{7cm}" + banda + f"\\edtema{{{k}}}{{{_titulo_tema(b)}}}")
            grf = None
        else:
            t += _teoria(b, banda + f"\\edtema{{{k}}}{{{_titulo_tema(b)}}}")
        if grf:  # gráficas obligatorias: construcción con tabla y gráfica (graficas.py)
            t += GR.construccion(grf, r"\edneed{3cm}\edsub{Construcción de gráficas}")
        gs = [x for x in secs if x["subtema"] == s]
        # de menor a mayor dificultad y el desafío siempre al final (R5, 13-12-2026)
        _rango = lambda q: (q[2].get("actividad") == "desafio", "BMA".index(q[2].get("dificultad", "M")))
        lineas, orden = _ejercicios(sorted([(g["instruccion"], g["nota"], e) for g in gs for e in g["ejercicios"]], key=_rango),
                                    docente or cuaderno, dos_col)
        if not solo_ej:  # el título «Ejercicios» va con su instrucción y la primera fila: nunca solo al pie
            m = re.match(r"\\edneed\{([\d.]+)cm\}", lineas[0]) if lineas else None
            t.append(f"\\edneed{{{float(m.group(1)) + 1.2 if m else 3:.1f}cm}}\\edsub{{Ejercicios}}")
        t += lineas
        for k_, g in enumerate(gs):  # el solucionario sigue el orden impreso
            g["ejercicios"] = orden if k_ == 0 else []
        if grf:
            t.append(r"\edneed{2cm}\textit{" + GR.instruccion(grf) + r"}\par\nopagebreak")
            t.append(f"\\edcabe{{\\begin{{edpregunta}}[{grf['practica'].get('dificultad', 'M')}]{GR.practica_enunciado(grf)}"
                     r"\end{edpregunta}}")
        t.append("")
    if prueba:
        t.append(r"\newpage\markboth{Ponte a prueba}{}\setcounter{edpreg}{0}")
        t.append(f"\\edbanda{{Ponte a prueba: {len(prueba)} preguntas de selección múltiple}}"
                 f"{{{L.INSTR_SM} Tiempo sugerido: {5 * round(2.5 * len(prueba) / 5)} minutos.}}")
        for it in prueba:
            en, m = L.tx(it['enunciado']), _FIG.match(L.tx(it['enunciado']))
            if m and not m.group(3).strip():  # con gráfico: enunciado y alternativas a la izquierda, gráfico a la derecha
                t.append(f"\\begin{{edpregunta}}\\ejfigalt{{{L.incisos(m.group(1))}}}{{{m.group(2)}}}{{{_alternativas(it)}}}\\end{{edpregunta}}")
            else:
                t.append(f"\\begin{{edpregunta}}{_enunciado(en)}{_alternativas(it)}\\end{{edpregunta}}")
    if not docente and prueba:
        t.append(r"\par\bigskip\edneed{12cm}\edbanda{Hoja de respuestas}{Rellena la alternativa elegida. "
                 r"Luego revisa con tu profesor o profesora.}")
        t.append(f"\\begin{{center}}\\edhoja{{{len(prueba)}}}\\end{{center}}")
        t.append(r"\begin{center}\begin{tabular}{ccc}\toprule\textbf{Correctas} & \textbf{Porcentaje de logro} & "
                 r"\textbf{Nivel}\\\midrule" + f"\\rule{{1.2cm}}{{0.4pt}} / {len(prueba)}"
                 r" & \rule{1.5cm}{0.4pt}\,\% & \rule{2.5cm}{0.4pt}\\\bottomrule\end{tabular}\par\smallskip"
                 r"{\footnotesize\color{gris} Nivel: 90\,\% o más Destacado \;·\; 70\,\% a 89\,\% Adecuado \;·\; "
                 r"50\,\% a 69\,\% Elemental \;·\; menos de 50\,\% Insuficiente (repasa la teoría).}\end{center}")
    if docente:
        t.append(r"\newpage\markboth{Solucionario comentado}{}")
        t.append(r"\edbanda{Solucionario comentado}{}")
        t.append(r"{\small")
        for k, s in enumerate(subs, 1):
            ejs = [e for g in secs if g["subtema"] == s for e in g["ejercicios"]]
            t.append(f"\\edcabsol{{Tema {k} \\textbullet\\ {teo[s]['titulo']}}}")
            t.append(r"\begin{itemize}[leftmargin=1.2cm,itemsep=2pt,labelsep=8pt]")
            t += [f"\\edsol{{{i}}}{{{L.tx(e['solucion'])}}}" for i, e in enumerate(ejs, 1)]
            if teo[s].get("_graf") and not solo_ej:
                t.append(f"\\edsol{{{len(ejs) + 1}}}{{{GR.titulo(teo[s]['_graf'])}.{GR.practica_solucion(teo[s]['_graf'])}}}")
            t.append(r"\end{itemize}")
        if prueba:
            t.append(r"\edcabsol{Ponte a prueba}")
            t.append(r"\begin{itemize}[leftmargin=1.5cm,itemsep=2pt,labelsep=8pt]")
            for i, it in enumerate(prueba, 1):
                errs = "".join(f" \\emph{{Distractor {l}: {L.tx(m)}.}}" for l, m in sorted((it.get("errores") or {}).items()) if m)
                t.append(f"\\edsol{{{i} \\textperiodcentered\\ {it['clave']}}}{{{L.tx(it['alternativas']['ABCD'.index(it['clave'])])}"
                         f" ({nom[it['subtema']].lower()}).{errs}}}")
            t.append(r"\end{itemize}")
        t.append("}")
    t.append(r"\end{document}")
    return "\n".join(t), prueba
