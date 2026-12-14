"""armar_guia.py · Datos -> .tex -> PDF (tarea 2.8 del plan de mejoras).

Lee curriculo/numeros.json y contenido/ y escribe en salida/. Nunca se edita un .tex: se corrige el dato y se regenera.

Documentos completos de un contenido (los mismos que producían las fábricas):
  python3 herramientas/armar_guia.py ficha 7B-NUM-FRAC
  python3 herramientas/armar_guia.py banco 7B-NUM-FRAC
  python3 herramientas/armar_guia.py items 7B-NUM-FRAC            (versión docente y estudiante)
  python3 herramientas/armar_guia.py nivel 7B                      (todo lo anterior para cada contenido migrado del nivel)

Guías a pedido, a partir de una receta JSON (ver docs/RECETAS.md y recetas/):
  python3 herramientas/armar_guia.py receta recetas/ejemplo_prueba.json
  tipos: alternativas · teoria · ejercicios · taller · prueba · ticket. Cada receta produce versión docente y estudiante.

Cambiar una pregunta: lista las que la reemplazan (mismo subtema, tipo y dificultad, que no estén en la guía):
  python3 herramientas/armar_guia.py cambiar 7B-NUM-FRAC-SM03 recetas/ejemplo_prueba.json
Para aplicar el cambio, la receta lleva "cambiar": [{"id": ..., "por": "similar" | "facil" | "dificil"}]; ver aplicar_cambios.

Opción --pdf: compila con pdflatex (dos pasadas) usando la única copia de plantillas/modopaes.sty."""
import collections
import glob
import json
import re
import unicodedata
import os
import random
import zlib
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import latex as L  # noqa: E402
import secuencia as S  # noqa: E402
import graficas as GR  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "web"))
from forma import MAX_POR_GRUPO, grupo as _grupo  # noqa: E402
from estimar import estimar, secciones_de  # noqa: E402

RAIZ = L.RAIZ
SALIDA = os.path.join(RAIZ, "salida")


# =============================================================================== datos
def catalogo():
    return L.catalogo_completo(RAIZ)


def contenido(cod):
    c = next((c for c in catalogo()["contenidos"] if c["id"] == cod), None)
    if c is None or c.get("estado") != "migrado":
        sys.exit(f"{cod}: no existe o todavía no está migrado a datos")
    d = os.path.join(RAIZ, c["carpeta"])
    ej, it = L.cargar(f"{d}/ejercicios.json"), L.cargar(f"{d}/items.json")
    # lo que el docente rechazó no entra en ninguna guía (queda en el banco como registro)
    vivo = lambda x: x.get("revision", {}).get("estado") != "rechazado"
    ej = dict(ej, ejercicios=[x for x in ej["ejercicios"] if vivo(x)])
    it = dict(it, items=[x for x in it["items"] if vivo(x)])
    return c, L.cargar(f"{d}/teoria.json"), ej, it


def nombres_subtemas():
    return {s["id"]: s["nombre"] for c in catalogo()["contenidos"] for s in c.get("subtemas", [])}


def contenido_de(subtema):
    return subtema.rsplit("-", 1)[0]


# =============================================================================== salida
def escribir(nombre, tex, pdf=False, carpeta=None):
    d = carpeta or SALIDA
    os.makedirs(d, exist_ok=True)
    ruta = os.path.join(d, nombre + ".tex")
    open(ruta, "w", encoding="utf-8").write(tex)
    if pdf:
        compilar(ruta)
    print("·", os.path.relpath(ruta, RAIZ))
    return ruta


def compilar(ruta):
    d, n = os.path.split(ruta)
    env = dict(os.environ, TEXINPUTS=os.path.join(RAIZ, "plantillas") + os.pathsep + os.environ.get("TEXINPUTS", ""))
    import ajuste_paginas  # menos blanco al pie: ajusta los espacios de respuesta (igual en todas las guías)
    n_aj = ajuste_paginas.ajustar(ruta, env)
    if n_aj:
        print(f"  ajuste de páginas: {n_aj} espacios de respuesta ajustados en {n}")
    for _ in range(2):
        r = subprocess.run(["pdflatex", "-interaction=nonstopmode", "-halt-on-error", n], cwd=d, env=env,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        if r.returncode:
            print(r.stdout.decode(errors="ignore")[-1500:])
            sys.exit(f"pdflatex falló en {ruta}")
    for ext in (".aux", ".log", ".out"):
        p = ruta[:-4] + ext
        if os.path.exists(p):
            os.remove(p)


# =============================================================================== documentos completos
def doc_ficha(cod, pdf, carpeta=None):
    c, teo, _, _ = contenido(cod)
    return escribir(f"ficha_{cod}", L.ficha(teo), pdf, carpeta)


def doc_banco(cod, pdf, carpeta=None):
    c, _, ej, _ = contenido(cod)
    if not ej["ejercicios"]:
        print(f"· {cod}: sin ejercicios de banco (hueco de la fase 3)")
        return None
    return escribir(f"banco_{cod}", L.banco_completo(ej), pdf, carpeta)


def doc_items(cod, pdf, carpeta=None):
    c, _, _, it = contenido(cod)
    nom = nombres_subtemas()
    a = escribir(f"items_{cod}", L.items_completo(it, nom, True), pdf, carpeta)
    b = escribir(f"items_{cod}_estudiante", L.items_completo(it, nom, False), pdf, carpeta)
    return a, b


def doc_nivel(nivel, pdf):
    carpeta = os.path.join(SALIDA, nivel)
    for c in catalogo()["contenidos"]:
        if c["nivel"] == nivel and c.get("estado") == "migrado":
            doc_ficha(c["id"], pdf, carpeta)
            doc_banco(c["id"], pdf, carpeta)
            doc_items(c["id"], pdf, carpeta)


# =============================================================================== recetas
def _orden(nom_orden, banco=False):
    """Orden de la guía: por subtema (el de la receta) y, dentro de cada subtema, de lo básico a lo avanzado,
    aunque los ejercicios vengan de secciones distintas del banco (muchas secciones traen un solo nivel).
    banco=True (alternativas, ticket y evaluación, que no llevan teoría): manda el subtema del banco, de la primera
    temática a la última, aunque secuencia.py haya asignado el registro a una temática posterior."""
    return lambda r: (nom_orden.get(r.get("_subtema_banco", r["subtema"]) if banco else r["subtema"], 999),
                      "BMA".index(r.get("dificultad", "M")), r["id"])


def grupo(r):
    """Grupo de casi clones del registro (herramientas/web/forma.py)."""
    return _grupo("-".join(r["id"].split("-")[:3]), r)


# Regla 18: en unidades con gráficos o figuras (geometría, funciones, gráficos de datos, problemas con dibujo)
# entre el 40 y el 60 % de las preguntas elegidas lleva figura. armar() lo activa según el banco de la guía.
FIG_META = None  # (mínimo, máximo) mientras se arma una guía de una unidad con gráficos


def tiene_figura(r):
    t = (r.get("enunciado") or "") + (r.get("complemento") or "") + " ".join(r.get("alternativas") or [])
    return "[[fig:" in t or "tikzpicture" in t


# REGLAS_GUIAS 35: un ejemplo resuelto de la teoría no vuelve como ejercicio para el estudiante, y una misma guía
# no repite un problema con los mismos datos. La «firma» de un texto son sus números y sus palabras de contenido.
_NUM = re.compile(r"\d+(?:\{,\}\d+|[.,]\d+)?")
_PAL = re.compile(r"[a-záéíóúñ]{4,}")
_VACIAS = {"para", "como", "cada", "tiene", "tienen", "cual", "cuál", "este", "esta", "está", "estos", "sobre", "entre",
           "desde", "hasta", "cuánto", "cuánta", "cuántos", "cuántas", "cuanto", "mide", "miden", "valor", "luego",
           "dato", "datos", "usa", "usando", "calcula", "encuentra", "determina", "indica", "responde"}


def firma(texto):
    t = re.sub(r"\[\[fig:[^\]]*\]\]|\\[a-zA-Z]+", " ", str(texto or "")).lower()
    return tuple(sorted(n.replace("{,}", ",") for n in _NUM.findall(t))), frozenset(_PAL.findall(t)) - _VACIAS


# Regla 44 (revisión de la guía de 2° medio de álgebra, 08-12-2026): una misma función o ecuación va a lo más una
# vez en la guía y nunca igual a un ejemplo resuelto; un mismo gráfico (o uno idéntico con otro nombre) tampoco se
# repite. Las figuras genéricas que el banco usa en muchas preguntas (un triángulo rotulado, un cono) no cuentan:
# sus datos van en el texto.
_MATE = re.compile(r"\$([^$]+)\$")


def expresiones(texto):
    """Funciones y ecuaciones de un texto, normalizadas: x^2+6x+5 es la misma en «f(x)=x^2+6x+5» y en «x^2+6x+5=0»."""
    out = set()
    for m in _MATE.findall(str(texto or "")):
        t = re.sub(r"\\(left|right|,|;|!|quad|qquad)|\s|\\displaystyle", "", m).replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
        for parte in re.split(r"=|\\geq?|\\leq?|<|>|,|\\text\{[^}]*\}", t):
            parte = re.sub(r"^[a-zA-Z](\^\{?-1\}?)?\([a-z]\)$", "", parte)
            if len(parte) >= 5 and re.search(r"[a-z]", re.sub(r"\\[a-zA-Z]+", "", parte)) and re.search(r"[-+*/^]|\\cdot|\\frac", parte):
                out.add(parte)
    return out


_USO_FIG = None


def _uso_figuras():
    global _USO_FIG
    if _USO_FIG is None:
        _USO_FIG = collections.Counter()
        for f in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "*.json")):
            try:
                t = open(f, encoding="utf-8").read()
            except OSError:
                continue
            for k in set(re.findall(r"\[\[fig:([^\]]+)\]\]", t)):
                _USO_FIG[k] += t.count(f"[[fig:{k}]]")
    return _USO_FIG


_HUELLA_FIG = {}


def huella_figura(cod):
    """Huella del dibujo (su SVG o su .tex): dos figuras con otro nombre pero el mismo dibujo son la misma."""
    if cod not in _HUELLA_FIG:
        import hashlib
        import rutas
        t = ""
        for ext in (".svg", ".tex"):
            try:
                r = rutas.figura(cod, ext, crear=False)
            except Exception:
                r = None
            if r and os.path.exists(r):
                t = open(r, encoding="utf-8", errors="ignore").read()
                break
        _HUELLA_FIG[cod] = hashlib.sha1(t.encode()).hexdigest()[:12] if t else cod
    return _HUELLA_FIG[cod]


def figuras_propias(texto):
    """Huellas de las figuras específicas de un texto (las que el banco usa en 5 preguntas o menos)."""
    uso = _uso_figuras()
    return {huella_figura(k) for k in re.findall(r"\[\[fig:([^\]]+)\]\]", str(texto or "")) if uso[k] <= 5}


_RELLENO = {"el", "la", "los", "las", "un", "una", "unos", "unas", "de", "del", "al", "cada", "con", "usando", "general",
            "siguiente", "dado", "dada", "indicado", "indicada", "mediante", "aplicando", "y"}


def _palabras_instr(t):
    """Palabras de la instrucción en orden, sin artículos ni relleno, en singular (las fórmulas aparte)."""
    t = unicodedata.normalize("NFD", re.sub(r"\$[^$]*\$", " $ ", str(t or "")).lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    out = []
    for w in re.findall(r"[a-zñ0-9.]+|\$", t):
        w = w.strip(".")
        if not w or w in _RELLENO:
            continue
        out.append(w[:-2] if w.endswith("es") and len(w) > 6 else (w[:-1] if w.endswith("s") and len(w) > 3 else w))
    return tuple(out)


def _misma_instruccion(a, b):
    """Las mismas palabras en el mismo orden, salvo artículos, singular o plural y relleno («usando», «general»)."""
    return a == b and len(a) >= 2


def unificar_instrucciones(registros):
    """Dos instrucciones casi iguales de una misma temática («Resuelve la ecuación cuadrática incompleta» y «Resuelve
    las ecuaciones cuadráticas incompletas») no van una tras otra: la segunda toma la redacción de la primera
    (revisión de la guía de 2° medio, 08-12-2026). Devuelve los registros con la instrucción unificada."""
    vistas = {}
    out = []
    for r in registros:
        t = r.get("instruccion") or r.get("instruccion_original") or ""
        pw = _palabras_instr(t)
        lista = vistas.setdefault(r.get("subtema"), [])
        mates = re.findall(r"\$[^$]*\$", t)
        igual = next((t0 for t0, p0 in lista if t0 != t and _misma_instruccion(pw, p0)
                      and re.findall(r"\$[^$]*\$", t0) in (mates, [])), None)
        if igual:
            r = dict(r, instruccion=igual)
        elif t and all(t0 != t for t0, _ in lista):
            lista.append((t, pw))
        out.append(r)
    return out


def mismos_datos(a, b):
    """Dos textos con los mismos números (dos o más, o uno distintivo) y buena parte de las palabras en común."""
    (na, pa), (nb, pb) = a, b
    if not na or na != nb:
        return False
    # R1 (revisión de la guía de números de 7°, 13-12-2026): tres o más números iguales, o dos con alguna palabra en
    # común (o sin palabras, como «15 − [8 − (−3)]»), ya son el mismo ejercicio
    if len(na) >= 3 or (len(na) == 2 and (not pa or not pb or pa & pb)):
        return True
    if not pa or not pb:
        return len(na) == 1 and len(na[0].replace(",", "").replace(".", "")) >= 3
    if len(pa & pb) < min(2, len(pa), len(pb)):  # una palabra suelta no basta, salvo en textos de una o dos palabras
        return False
    comunes = len(pa & pb) / min(len(pa), len(pb))
    if len(na) == 1:
        return na[0] not in ("0", "1", "2", "3") and comunes >= 0.5
    return comunes >= 0.34


def textos_ejemplos(teo):
    """Enunciados que la guía ya muestra resueltos o como actividad: ejemplos de la teoría (y de la ampliada) y el
    ejemplo y la práctica de la construcción de figuras (graficas.json)."""
    out = []
    for b in teo.values():
        for e in list(b.get("ejemplos") or []) + list((b.get("_amp") or {}).get("ejemplos") or []):
            out.append(e.get("enunciado", ""))
        for k in ("ejemplo", "practica"):
            out.append(((b.get("_graf") or {}).get(k) or {}).get("enunciado", ""))
    return [t for t in out if t]


def firmas_ejemplos(teo):
    return [f for f in (firma(t) for t in textos_ejemplos(teo)) if f[0]]


def sin_ejemplos(registros, ejemplos, textos=(), parecido=False):
    """Quita del banco de la guía lo que repite los datos de un ejemplo resuelto (y, en las fichas, lo que es casi el
    mismo problema que un ejemplo o que la actividad de construcción) y lo que usa la misma función (regla 44)."""
    exp_ej = set().union(*map(expresiones, textos)) if textos else set()
    fuera = [r for r in registros if any(mismos_datos(firma(r["enunciado"]), f) for f in ejemplos)
             or (parecido and any(parecidos(r["enunciado"], t) for t in textos))
             or (exp_ej and expresiones(r["enunciado"]) & exp_ej)]
    return [r for r in registros if r not in fuera], len(fuera)


def unidad_con_graficos(cats, pool):
    """Unidad con gráficos: todo Geometría, los contenidos con gráficas obligatorias (graficas.json: funciones) y los
    de Datos y Azar de la lista contenidos_con_figuras de curriculo/listas.json. Cualquier otro contenido entra si al
    menos el 15 % de su banco (ejercicios e ítems) trae figura o gráfico."""
    lista = set(L.cargar(os.path.join(RAIZ, "curriculo", "listas.json")).get("contenidos_con_figuras", {}).get("lista", []))
    for c in cats:
        if c.get("eje") == "geometria" or c.get("id", "").split("-")[1:2] == ["GEO"] or c.get("id") in lista:
            return True
        if os.path.exists(os.path.join(RAIZ, c.get("carpeta", ""), "graficas.json")):
            return True
    return bool(pool) and sum(map(tiene_figura, pool)) >= 0.15 * len(pool)


def _muestra(cand, n, rng, vistos, solo_estricto=False):
    """n registros de cand. En una unidad con gráficos (FIG_META), entre el 40 y el 60 % con figura (el porcentaje
    exacto varía con la semilla), si el banco las tiene."""
    if not FIG_META or n <= 0:
        return _muestra_base(cand, n, rng, vistos, solo_estricto)
    figs = [r for r in cand if tiene_figura(r)]
    otras = [r for r in cand if not tiene_figura(r)]
    lo, hi = -(-n * int(FIG_META[0] * 10) // 10), n * int(FIG_META[1] * 10) // 10
    nf = min(len(figs), rng.randint(lo, max(lo, hi)))
    # las figuras primero, pero sin repetir un molde (si no hay figuras de moldes distintos, se completa sin figura)
    out = _muestra_base(figs, nf, rng, vistos, True)
    out += _muestra_base(otras, n - len(out), rng, vistos, solo_estricto)
    if len(out) < n:  # no alcanzan las preguntas sin figura: se completa con más figuras
        out += _muestra_base([r for r in figs if r not in out], n - len(out), rng, vistos, solo_estricto)
    return out


_EXPR = {}  # funciones y figuras propias de lo ya elegido en cada guía (regla 44)
_FIRMAS = {}  # firmas de lo ya elegido en cada guía (clave: el contador vistos de esa guía)


_FIG_ID = re.compile(r"\[\[fig:([^\]]+)\]\]")


SIN_PARECIDOS = True  # ninguna guía lleva dos problemas casi iguales (misma plantilla, otros números)


def parecidos(a, b):
    """Dos enunciados con casi las mismas palabras (6 o más palabras de contenido y 70 % en común)."""
    pa, pb = firma(a)[1], firma(b)[1]
    return min(len(pa), len(pb)) >= 6 and len(pa & pb) / len(pa | pb) >= 0.7


def _repite(r, vistos):
    """¿r tiene los mismos datos que algo ya elegido en esta guía? (regla 35). Dos ejercicios con figuras distintas
    no se repiten aunque su texto diga los mismos números: los datos están en la figura."""
    f = firma(r["enunciado"])
    figs = frozenset(_FIG_ID.findall(r["enunciado"]))
    ya = _FIRMAS.get(id(vistos), [])
    texto = r["enunciado"] + " " + " ".join(r.get("alternativas") or [])
    ex, fp = expresiones(r["enunciado"]), figuras_propias(texto)
    if any((ex & e2) or (fp & f2) for e2, f2 in _EXPR.get(id(vistos), [])):
        return True
    if SIN_PARECIDOS and any(parecidos(r["enunciado"], t) and not (figs and gf and figs != gf) for _, gf, t in ya):
        return True
    return bool(f[0]) and any(mismos_datos(f, g) and not (figs and gf and figs != gf) for g, gf, _ in ya)


_MOLDES = {}  # plantilla y palabras de lo ya elegido en cada guía (pares repetidos, 14-12-2026)


def _palabras_molde(t):
    t = re.sub(r"\$[^$]*\$|\[\[fig:[^\]]*\]\]|\\[a-zA-Z]+", " ", str(t or "")).lower()
    return frozenset(re.findall(r"[a-záéíóúñü]{4,}", t)) - _VACIAS


def _mismo_molde(r, vistos):
    """¿Cuántas versiones de r hay ya en la guía? Misma plantilla de fábrica, o casi las mismas palabras
    (la mitad o más) aunque cambien los números o la figura. Pauta del docente (calidad de los ejercicios: «sin pares
    repetidos»): primero se eligen preguntas de moldes distintos y solo si no alcanzan se repite un molde."""
    pl, pa = r.get("plantilla"), _palabras_molde(r["enunciado"])
    return sum(1 for pl2, pb in _MOLDES.get(id(vistos), [])
               if (pl and pl == pl2) or (min(len(pa), len(pb)) >= 3 and len(pa & pb) / len(pa | pb) >= 0.5))


def _muestra_base(cand, n, rng, vistos, solo_estricto=False):
    """n registros de cand respetando la regla 30: primero uno por grupo de casi clones y, si no alcanzan, un segundo
    del mismo grupo; nunca un tercero (vistos: cuántos de cada grupo ya hay en la guía). Si ni así alcanzan, la guía
    queda más corta y se avisa."""
    cand = list(cand)
    rng.shuffle(cand)
    # lo marcado como prioridad (casos que el docente pidió cubrir: R35, 13-12-2026) entra primero
    cand.sort(key=lambda r: not r.get("prioridad"))
    out = []
    pasadas = [(True, t) for t in range(1, MAX_POR_GRUPO + 1)]
    if not solo_estricto:
        pasadas += [(False, t) for t in range(1, MAX_POR_GRUPO + 1)]
    for estricto, tope in pasadas:
        for r in cand:
            if len(out) == n:
                break
            if (r not in out and vistos[grupo(r)] < tope and not _repite(r, vistos)
                    and _mismo_molde(r, vistos) < (1 if estricto else 2)):  # nunca tres del mismo molde
                out.append(r)
                vistos[grupo(r)] += 1
                _MOLDES.setdefault(id(vistos), []).append((r.get("plantilla"), _palabras_molde(r["enunciado"])))
                _FIRMAS.setdefault(id(vistos), []).append((firma(r["enunciado"]), frozenset(_FIG_ID.findall(r["enunciado"])), r["enunciado"]))
                _EXPR.setdefault(id(vistos), []).append((expresiones(r["enunciado"]), figuras_propias(r["enunciado"] + " " + " ".join(r.get("alternativas") or []))))
    if len(out) < n and not solo_estricto:
        print(f"  aviso: solo caben {len(out)} de los {n} pedidos sin repetir un mismo problema más de "
              f"{MAX_POR_GRUPO} veces (regla 30)")
    return out


SOLO_FIJOS = False  # True cuando la receta trae "solo_fijos": usa solo las preguntas de "fijos"


def elegir(pool, cantidad, dificultad, rng, fijos=(), excluir=(), vistos=None, solo_estricto=False):
    """Elige registros del pool. dificultad: None, lista de letras, o {"B": n, "M": n, "A": n} (cantidad por letra).
    Respeta la regla 30 (a lo más dos por grupo de casi clones) (vistos se comparte entre las llamadas de una misma guía)."""
    vistos = collections.Counter() if vistos is None else vistos
    pool = [r for r in pool if r["id"] not in excluir]
    elegidos = [r for r in pool if r["id"] in fijos]
    vistos.update(grupo(r) for r in elegidos)
    if SOLO_FIJOS:  # receta copiada de la vista previa: las mismas preguntas, en su orden (mejora 2, 08-12-2026)
        orden_f = {k: i for i, k in enumerate(fijos)}
        return sorted(elegidos, key=lambda r: orden_f.get(r["id"], 0))
    resto = [r for r in pool if r["id"] not in fijos]
    if isinstance(dificultad, dict):
        for d, n in dificultad.items():
            cand = [r for r in resto if r["dificultad"] == d]
            elegidos += _muestra(cand, min(n, len(cand)), rng, vistos, solo_estricto)
            if len(cand) < n:
                print(f"  aviso: se pidieron {n} de dificultad {d} y solo hay {len(cand)}")
    else:
        if dificultad:
            resto = [r for r in resto if r["dificultad"] in dificultad]
        falta = max(0, (cantidad or len(resto)) - len(elegidos))
        elegidos += _muestra(resto, min(falta, len(resto)), rng, vistos, solo_estricto)
        if falta > len(resto) and not solo_estricto:
            print(f"  aviso: se pidieron {cantidad} y solo hay {len(resto) + len(fijos)} disponibles")
    return elegidos


RAZONAR = True
_ACT_RAZONA = {"detecta_el_error", "problema_no_rutinario", "desafio"}


def razona(r):
    """¿La pregunta pide razonar más allá del cálculo? (habilidad Argumentar o Modelar, o actividad de análisis)"""
    return r.get("habilidad") in ("Argumentar", "Modelar") or r.get("actividad") in _ACT_RAZONA


def elegir_par(pool, n, dificultad, rng, fijos, excl, vistos, subtema):
    """n ejercicios de un subtema para después de su explicación (n par, regla 14). Si en la dificultad pedida no
    alcanzan, se completa con las otras dificultades del mismo subtema; si el banco entero no alcanza, se usa el
    mayor número par disponible (las filas de dos columnas quedan completas) y se avisa."""
    el = []
    if RAZONAR and not SOLO_FIJOS and not fijos:
        # pauta del docente (desarrollo del razonamiento): al menos un tercio de los ejercicios de cada temática
        # pide argumentar, modelar, detectar un error o resolver un problema no rutinario, si el banco los tiene
        el = elegir([x for x in pool if razona(x)], n // 3, None, rng, (), excl, vistos, True)
        ids = {x["id"] for x in el}
        pool = [x for x in pool if x["id"] not in ids]
    el += elegir(pool, n - len(el), dificultad, rng, fijos, excl, vistos)
    if len(el) < n and dificultad:
        ids = {x["id"] for x in el}
        el += elegir([x for x in pool if x["id"] not in ids], n - len(el), None, rng, (), excl, vistos)
    if len(el) < n and not SOLO_FIJOS:
        print(f"  aviso: {subtema} tiene {len(el)} ejercicios disponibles de los {n} pedidos")
    if len(el) % 2 and not SOLO_FIJOS:  # con las preguntas de la vista previa, todas (la fila impar va a lo ancho)
        el = el[:-1]
    return el


def version_b(sel, pools, rng):
    """Versión B de una guía: cada registro se cambia por otro que no esté en la versión A, en este orden de
    preferencia: un hermano (mismo grupo de casi clones), otro de la misma sección y dificultad, otro del mismo
    subtema y dificultad. Si no hay, se repite el de la versión A y se avisa."""
    usados = {x["id"] for v in sel.values() for x in v}
    out, repetidos = {}, 0
    for t, lista in sel.items():
        pool = pools.get(t, [])
        out[t] = []
        for x in lista:
            criterios = (lambda r: grupo(r) == grupo(x) and r["dificultad"] == x["dificultad"],
                         lambda r: grupo(r) == grupo(x),
                         lambda r: r.get("seccion") is not None and r.get("seccion") == x.get("seccion")
                         and r["subtema"] == x["subtema"] and r["dificultad"] == x["dificultad"],
                         lambda r: r["subtema"] == x["subtema"] and r["dificultad"] == x["dificultad"])
            nuevo = None
            for crit in criterios:
                cand = [r for r in pool if r["id"] not in usados and crit(r)]
                if cand:
                    nuevo = rng.choice(cand)
                    break
            if nuevo is None:
                nuevo, repetidos = x, repetidos + 1
            usados.add(nuevo["id"])
            out[t].append(nuevo)
    if repetidos:
        print(f"  aviso: versión B repite {repetidos} pregunta(s) de la versión A (no hay otra equivalente)")
    return out


def datos_receta(r):
    subtemas = r["subtemas"]
    conts = []
    for s in subtemas:
        if contenido_de(s) not in conts:
            conts.append(contenido_de(s))
    teo, ejs, its, cats = {}, [], [], []
    for cod in conts:
        c, t, e, i = contenido(cod)
        cats.append(c)
        teo.update({b["subtema"]: b for b in t["bloques"]})
        amp = os.path.join(RAIZ, c["carpeta"], "teoria_ampliada.json")
        if os.path.exists(amp):  # teoría ampliada (estilo ficha de trabajo) para la guía teórico-práctica
            for a in L.cargar(amp)["bloques"]:
                if a["subtema"] in teo:
                    teo[a["subtema"]] = dict(teo[a["subtema"]], _amp=a)
        for sub, g in GR.cargar(os.path.join(RAIZ, c["carpeta"])).items():  # gráficas obligatorias (graficas.py)
            if sub in teo:
                teo[sub] = dict(teo[sub], _graf=g)
        instr = secciones_de(e)
        # secuencia: un ejercicio que usa un concepto de una temática posterior va en esa temática (secuencia.py)
        temas = [(k, v) for k, v in nombres_subtemas().items() if contenido_de(k) == cod]  # orden del catálogo
        intro = S.introduce(temas)
        e = dict(e, ejercicios=[dict(x, subtema=S.requerida(x, temas, intro), _subtema_banco=x["subtema"]) for x in e["ejercicios"]])
        i = dict(i, items=[dict(x, subtema=S.requerida(x, temas, intro), _subtema_banco=x["subtema"]) for x in i["items"]])
        for x in e["ejercicios"]:
            if x["subtema"] in subtemas:
                est = estimar(x, instr.get(x["seccion"], ""), f"{cod}-S{x['seccion']:02d}")
                ejs.append(dict(x, _min=est["minutos"], _esp=est["espacio"]))
        its += [x for x in i["items"] if x["subtema"] in subtemas]
    # orden académico (regla 42): nada de materia que la guía enseña después
    noms = nombres_subtemas()
    tits = {cod: c.get("titulo", "") for cod, c in zip(conts, cats)}
    nivel = conts[0].split("-")[0] if conts else ""
    ejs, m1, q1 = S.ordenar_guia(ejs, conts, set(subtemas), noms, tits, nivel)
    its, m2, q2 = S.ordenar_guia(its, conts, set(subtemas), noms, tits, nivel)
    if m1 + m2 + q1 + q2:
        print(f"  orden académico (regla 42): {m1 + m2} preguntas pasan a la temática donde se enseña lo que piden "
              f"y {q1 + q2} no se usan porque piden materia que esta guía no enseña antes")
    ejs = unificar_instrucciones(ejs)
    ejemplos, textos = firmas_ejemplos(teo), textos_ejemplos(teo)
    ejs, n1 = sin_ejemplos(ejs, ejemplos, textos, True)
    its, n2 = sin_ejemplos(its, ejemplos, textos, True)
    if n1 + n2:
        print(f"  {n1 + n2} preguntas del banco no se usan porque repiten los datos de un ejemplo resuelto (regla 35)")
    orden = {s: k for k, s in enumerate(subtemas)}
    return cats, teo, ejs, its, orden


# Tipo de las preguntas de desarrollo de una evaluación (campo desarrollo_tipo de la receta)
DESARROLLO_TIPOS = {
    "problemas": {"problema_rutinario", "problema_no_rutinario", "desafio"},
    "ejercicios": {"practica", "representacion", "calculo_mental", "numero_que_falta", "detecta_el_error"},
    "mixto": None,
}


def elegir_desarrollo(ejs, n, dif, rng, fijos, excl, vistos, tipo="problemas"):
    """Preguntas de desarrollo de la evaluación según su tipo: problemas (por defecto), ejercicios o mixto.
    Si no alcanzan las del tipo pedido, se completa con las demás para no dejar la evaluación corta."""
    acts = DESARROLLO_TIPOS.get(tipo or "problemas", DESARROLLO_TIPOS["problemas"])
    if acts is None:
        return elegir(ejs, n, dif, rng, fijos, excl, vistos)
    el = elegir([x for x in ejs if x.get("actividad") in acts or x["id"] in fijos], n, dif, rng, fijos, excl, vistos)
    if len(el) < n:
        ya = {x["id"] for x in el}
        el += elegir([x for x in ejs if x["id"] not in ya], n - len(el), dif, rng, (), excl, vistos)
    return el


def armar(r):
    """Devuelve (registros elegidos por tipo) para una receta. Determinista según la semilla."""
    global FIG_META
    rng = random.Random(r.get("semilla", 1))
    cats, teo, ejs, its, orden = datos_receta(r)
    FIG_META = (0.4, 0.6) if r.get("figuras", True) and unidad_con_graficos(cats, ejs + its) else None
    global SOLO_FIJOS
    fijos, excl = list(r.get("fijos", [])), set(r.get("excluir", []))
    SOLO_FIJOS = bool(r.get("solo_fijos") and fijos)
    if SOLO_FIJOS:
        hay = {x["id"] for x in ejs + its}
        faltan = [k for k in fijos if k not in hay]
        if faltan:
            print(f"  aviso: {len(faltan)} preguntas de la vista previa ya no están en el banco o no calzan con las "
                  f"reglas: {', '.join(faltan[:8])}")
    tipo = r["tipo"]
    vistos = collections.Counter()  # cuántos de cada grupo de casi clones lleva la guía (regla 30)
    _FIRMAS.clear()
    _EXPR.clear()
    _MOLDES.clear()
    global SIN_PARECIDOS
    SIN_PARECIDOS = True  # REGLAS_GUIAS 38: en todas las guías (pedido del docente, 08-12-2026)
    sel = {"sm": [], "vf": [], "tp": [], "ej": []}
    sm = [x for x in its if x["tipo"] == "seleccion_multiple"]
    vf = [x for x in its if x["tipo"] == "verdadero_falso"]
    tp = [x for x in its if x["tipo"] == "terminos_pareados"]
    if tipo == "alternativas":
        sel["sm"] = elegir(sm, r.get("cantidad", 10), r.get("dificultad"), rng, fijos, excl, vistos)
    elif tipo == "ticket":
        assert 3 <= r.get("cantidad", 3) <= 5, "ticket: de 3 a 5 preguntas"
        pool = [x for x in sm + vf if x["tipo"] in ["seleccion_multiple" if t == "SM" else "verdadero_falso" for t in r.get("tipos", ["SM", "VF"])]]
        el = elegir(pool, r.get("cantidad", 3), r.get("dificultad"), rng, fijos, excl, vistos)
        sel["sm"] = [x for x in el if x["tipo"] == "seleccion_multiple"]
        sel["vf"] = [x for x in el if x["tipo"] == "verdadero_falso"]
        falta = r.get("cantidad", 3) - len(el)
        if falta > 0 and r.get("completar"):  # sin ítems suficientes: preguntas cortas de desarrollo
            sel["ej"] = elegir(ejs, (falta + 1) // 2, r.get("dificultad") or ["B", "M"], rng, fijos, excl, vistos)
    elif tipo in ("teoria", "taller", "ejercicios"):
        acts = r.get("actividades")
        if not acts and tipo in ("taller", "ejercicios") and r.get("desarrollo_tipo"):  # ejercicios / problemas / mixto
            acts = DESARROLLO_TIPOS.get(r["desarrollo_tipo"])
        pool = [x for x in ejs if not acts or x["actividad"] in acts]
        por_sub = r.get("ejercicios_por_subtema")
        if por_sub or tipo == "ejercicios":
            por_sub = L.cantidad_ejercicios(por_sub or 6)  # par de 6 a 20, lo elige el docente (regla 14)
        if tipo == "ejercicios":  # por temática, del tipo pedido; si no alcanzan, se completa con otros de la temática
            for s in r["subtemas"]:
                el = elegir_desarrollo([x for x in ejs if x["subtema"] == s], por_sub, r.get("dificultad"), rng,
                                       fijos, excl, vistos, r.get("desarrollo_tipo") or "mixto")
                sel["ej"] += el[:len(el) // 2 * 2]  # filas completas de dos columnas
        elif por_sub:
            for s in r["subtemas"]:
                sel["ej"] += elegir_par([x for x in pool if x["subtema"] == s], por_sub, r.get("dificultad"), rng,
                                        fijos, excl, vistos, s)
        else:
            sel["ej"] = elegir(pool, r.get("cantidad", 20), r.get("dificultad"), rng, fijos, excl, vistos)
        if tipo == "taller" and r.get("items_sm"):
            sel["sm"] = elegir(sm, r["items_sm"], None, rng, fijos, excl, vistos)
    elif tipo == "prueba":
        cant = r.get("cantidad_por_tipo", {})
        dif = r.get("dificultad")
        sel["sm"] = elegir(sm, cant.get("seleccion_multiple", 0), dif, rng, fijos, excl, vistos) if cant.get("seleccion_multiple") else []
        sel["vf"] = elegir(vf, cant.get("verdadero_falso", 0), dif, rng, fijos, excl, vistos) if cant.get("verdadero_falso") else []
        sel["tp"] = elegir(tp, cant.get("terminos_pareados", 0), None, rng, fijos, excl, vistos) if cant.get("terminos_pareados") else []
        falta = (cant.get("seleccion_multiple", 0) - len(sel["sm"])) + (cant.get("verdadero_falso", 0) - len(sel["vf"]))
        extra = -(-falta // 3) if r.get("completar") and falta > 0 else 0  # cada desarrollo reemplaza ~3 ítems
        n_des = cant.get("desarrollo", 0) + extra
        sel["ej"] = elegir_desarrollo(ejs, n_des, dif, rng, fijos, excl, vistos, r.get("desarrollo_tipo", "problemas")) if n_des else []
    else:
        sys.exit("tipo de guía desconocido: " + tipo)
    if r.get("version", "A") == "B":
        pools = {"sm": sm, "vf": vf, "tp": tp,
                 "ej": [x for x in ejs if not r.get("actividades") or x["actividad"] in r["actividades"]]}
        sel = version_b(sel, pools, random.Random(r.get("semilla", 1) + 1))
    if r.get("cambiar"):
        acts = r.get("actividades")
        pools = {"sm": sm, "vf": vf, "tp": tp, "ej": [x for x in ejs if not acts or x["actividad"] in acts]}
        sel = aplicar_cambios(sel, pools, r["cambiar"], excl)
    banco = tipo in ("alternativas", "ticket", "prueba")
    k = _orden(orden, banco=banco)
    for t in sel:
        if banco:  # sin teoría: etiqueta y tabla de especificaciones con la temática del banco
            sel[t] = [dict(x, subtema=x.get("_subtema_banco", x["subtema"])) for x in sel[t]]
        sel[t].sort(key=k)
    if FIG_META:
        todas = [x for t in ("sm", "vf", "ej") for x in sel[t]]
        con = sum(map(tiene_figura, todas))
        if todas and con < FIG_META[0] * len(todas):
            print(f"  aviso: unidad con gráficos, pero solo {con} de {len(todas)} preguntas traen figura "
                  f"(regla 18: entre 40 y 60 %); faltan preguntas con figura en el banco")
    return cats, teo, sel


_DIF = "BMA"


def aplicar_cambios(sel, pools, cambios, excl=()):
    """El docente cambia ejercicios de su guía. cambios: [{"id": ..., "por": "similar" | "facil" | "dificil"}].
    Cada uno se reemplaza en su mismo lugar por otro del mismo subtema y tipo que no esté en la guía: de la misma
    dificultad (similar), de una menor (facil) o de una mayor (dificil); si no hay, de la dificultad más cercana,
    y si el subtema ya no tiene ejercicios libres, de otro subtema de la misma guía."""
    usados = {x["id"] for v in sel.values() for x in v}
    for c in cambios:
        lugar = next(((t, i) for t, v in sel.items() for i, x in enumerate(v) if x["id"] == c["id"]), None)
        if not lugar:
            print(f"  aviso: {c['id']} no está en la guía; no se cambia")
            continue
        t, i = lugar
        x = sel[t][i]
        d = _DIF.index(x["dificultad"])
        por = c.get("por", "similar")
        orden = {"similar": [d], "facil": list(range(d - 1, -1, -1)) or [d],
                 "dificil": list(range(d + 1, 3)) or [d]}[por]
        orden += sorted({0, 1, 2} - set(orden), key=lambda k: abs(k - d))
        cuenta = collections.Counter(grupo(z) for v in sel.values() for z in v if z["id"] != x["id"])
        libres = [y for y in pools[t] if y.get("tipo", "desarrollo") == x.get("tipo", "desarrollo")
                  and y["id"] not in usados and y["id"] not in excl and cuenta[grupo(y)] < MAX_POR_GRUPO]  # regla 30
        nuevo = None
        # primero el mismo subtema; si ya se usaron todos, otro subtema de la misma guía
        for cand in ([y for y in libres if y["subtema"] == x["subtema"]], libres):
            for k in orden:
                op = [y for y in cand if y["dificultad"] == _DIF[k]]
                if op:
                    nuevo = random.Random(zlib.crc32(c["id"].encode())).choice(sorted(op, key=lambda y: y["id"]))
                    break
            if nuevo:
                break
        if not nuevo:
            print(f"  aviso: no quedan ejercicios libres para reemplazar {c['id']}")
            continue
        sel[t][i] = nuevo
        usados.add(nuevo["id"])
        print(f"  cambio: {c['id']} [{x['dificultad']}] -> {nuevo['id']} [{nuevo['dificultad']}] ({por})")
    return sel


def grupos_instruccion(ejs, docente, por_tema=False):
    """6.1: agrupa ejercicios por instrucción (en orden de aparición). Mientras instruccion esté vacía se usa
    instruccion_original y, en la versión docente, el grupo se marca [instrucción pendiente].
    Devuelve [(texto LaTeX de la instrucción, ayuda, ejercicios)]."""
    out = {}
    for e in ejs:
        texto = e.get("instruccion") or e.get("instruccion_original", "")
        pend = not e.get("instruccion")
        k = (texto, pend, e.get("ayuda", ""))
        out.setdefault(k, []).append(e)
    res = []
    if por_tema:  # evaluación y ticket: se respeta el orden de la guía (de la primera temática a la última);
        grupos = []  # solo se juntan ejercicios seguidos que comparten instrucción
        for e in ejs:
            texto = e.get("instruccion") or e.get("instruccion_original", "")
            k = (texto, not e.get("instruccion"), e.get("ayuda", ""))
            if grupos and grupos[-1][0] == k:
                grupos[-1][1].append(e)
            else:
                grupos.append((k, [e]))
        for (texto, pend, ayuda), lista in grupos:
            if pend and docente:
                texto = (texto + " " if texto else "") + r"\textcolor{red}{[instrucción pendiente]}"
            res.append((L.tx(texto), L.tx(ayuda), lista))
        return res
    # de lo básico a lo avanzado: primero los grupos más fáciles (promedio de dificultad), cada uno ordenado por dificultad
    nivel = lambda e: "BMA".index(e.get("dificultad", "M"))  # noqa: E731
    grupos = sorted(out.items(), key=lambda kv: sum(map(nivel, kv[1])) / len(kv[1]))
    for (texto, pend, ayuda), lista in grupos:
        lista = sorted(lista, key=nivel)
        if pend and docente:
            texto = (texto + " " if texto else "") + r"\textcolor{red}{[instrucción pendiente]}"
        res.append((L.tx(texto), L.tx(ayuda), lista))
    return res


def minutos(sel):
    """Tiempo estimado de los ejercicios de desarrollo de la guía, redondeado a 5 minutos."""
    m = sum(e.get("_min", 0) for e in sel["ej"])
    return int(5 * round(m / 5)) if m >= 5 else int(round(m))


def titulo_mayuscula(t):
    """El tema del título parte con mayúscula: «Teórico-práctica: triángulos» -> «Teórico-práctica: Triángulos»."""
    t = t[:1].upper() + t[1:]
    return re.sub(r"(:\s*)([a-záéíóúñ])", lambda m: m.group(1) + m.group(2).upper(), t, count=1)


def tex_receta(r, docente):
    tex = _tex_receta(r, docente)
    if L.MODO_ESPACIO == "optimizado":  # ajuste_paginas puede achicar espacios para usar menos hojas (regla 16)
        tex = "% espacio: optimizado\n" + tex
    return tex


def _tex_receta(r, docente):
    cats, teo, sel = armar(r)
    L.MODO_ESPACIO = L.modo_espacio(r)  # suficiente, optimizado o solo_enunciados (regla 16)
    if r.get("disposicion", "dos_columnas") not in ("dos_columnas", "una_columna"):
        raise SystemExit(f"disposicion: {r['disposicion']!r} no es válida; usa dos_columnas o una_columna")
    if r.get("hoja"):  # plataforma: incisos en línea (a), b), ...) pasan a dos columnas bajo el enunciado
        sel["ej"] = [dict(e, enunciado=L.incisos(e["enunciado"])) for e in sel["ej"]]
    if not docente and r.get("espacio_respuesta") and L.MODO_ESPACIO != "solo_enunciados":
        # en una prueba el desarrollo se evalúa con puntaje: al menos 3,5 cm para mostrar el procedimiento
        minimo = 3.5 if r["tipo"] == "prueba" else 0
        sel["ej"] = [dict(e, _espacio_tex=L.espacio_respuesta(e, minimo) if r.get("hoja") else L.espacio_tex(e["_esp"]))
                    for e in sel["ej"]]
    dur = f" \\textbullet\\ unos {minutos(sel)} minutos" if sel["ej"] and 0 < minutos(sel) <= 120 else ""
    nom = nombres_subtemas()
    nivel = cats[0]["nivel"]
    cab = dict(titulo=titulo_mayuscula(r.get("titulo", "Guía")), tema_corto=r.get("tema_corto", cats[0]["titulo"]),
               subtitulo=r.get("subtitulo", ""), oa=r.get("oa", ", ".join(dict.fromkeys(c["oa_numero"] for c in cats))))
    tipo = r["tipo"]
    if tipo == "alternativas" and r.get("hoja") and r.get("estilo", "paes") != "clasico":
        import alternativas as ALT  # formato del docente: recuadros por pregunta y solucionario (alternativas.sty)
        return ALT.guia(r, cats, teo, sel, nom, docente, nivel, cab)
    if tipo in ("alternativas", "ticket", "prueba") or (tipo == "taller" and not sel["ej"]):
        lista = sel["sm"] + sel["vf"] + sel["tp"]
        partes = ", ".join(x for x in (f"{len(sel['sm'])} de selección múltiple" if sel["sm"] else "",
                                       f"{len(sel['vf'])} de verdadero o falso" if sel["vf"] else "",
                                       f"{len(sel['tp'])} de términos pareados" if sel["tp"] else "",
                                       f"{len(sel['ej'])} de desarrollo" if sel["ej"] else "") if x)
        sub = f"{{\\small {L.NIVEL_TEXTO[nivel]} \\textbullet\\ {cab['oa']} \\textbullet\\ {partes}}}"
        if cab["subtitulo"]:
            sub = f"{{\\large {cab['subtitulo']}}}\\\\[2pt]" + sub
        if r.get("hoja"):  # guías de la plataforma: sin la línea «nivel · OA · cantidades» bajo el título
            sub = f"{{\\large {cab['subtitulo']}}}" if cab["subtitulo"] else ""
        tex = L.items(nivel, cab, lista, nom, docente=docente, titulo=cab["titulo"], subtitulo=sub, hoja=r.get("hoja"))
        if sel["ej"]:  # prueba con preguntas de desarrollo: se agregan como parte final
            tex = _agregar_desarrollo(tex, sel, nom, docente, len(lista) > 0)
        return _plataforma(tex, r, cats, sel) if r.get("hoja") else tex
    # teoria y taller: ejercicios por subtema (teoría de la ficha antes de cada subtema en la guía con teoría)
    secs = []
    for s in r["subtemas"]:
        ej = [e for e in sel["ej"] if e["subtema"] == s]
        if not ej:
            continue
        for instr, ayuda, grupo in grupos_instruccion(ej, docente):
            secs.append(dict(titulo=nom[s], instruccion=instr, columnas=1, columnas_solucion=1,
                             nota=f"\\textit{{Ayuda: {ayuda}}}" if ayuda else "", ejercicios=grupo, subtema=s))
    if tipo == "teoria":  # regla del motor: los contenidos con gráficos no se arman sin sus gráficas
        falta = GR.faltantes(cats, r["subtemas"], {k: v.get("_graf", {}) for k, v in teo.items()})
        if falta:
            raise SystemExit("Guía sin gráficas: estos temas necesitan «Construcción de gráficas» en graficas.json "
                             "de su contenido: " + ", ".join(falta))
    if tipo == "ejercicios" and not r.get("hoja"):
        raise SystemExit("La guía de ejercicios es de la plataforma: la receta necesita «hoja».")
    if tipo in ("teoria", "ejercicios") and r.get("hoja") and r.get("estilo", "editorial") == "editorial":
        import editorial as E
        its = datos_receta(r)[3]
        return E.guia(r, cats, teo, sel, its, nom, secs, docente, nivel, cab, dur)[0]
    if tipo == "taller":
        tex = L.banco(nivel, cab, secs, linea_extra=f"{len(sel['ej'])} ejercicios" + (" con solucionario" if docente else "") + dur,
                      titulo_libre=True, hoja=r.get("hoja"))
    else:
        tex = _guia_teoria(nivel, cab, secs, teo, docente, r.get("ejercicios_ficha", False), dur, r.get("hoja"))
    if not docente:
        tex = _sin_solucionario(tex)
    return _plataforma(tex, r, cats, sel) if r.get("hoja") else tex


def _plataforma(tex, r, cats, sel):
    """Aspecto de la plataforma (solo guías con hoja): ver \\estiloplataforma en modopaes.sty."""
    pre = [r"\estiloplataforma", *L.colores_tex(r)]
    import editorial as E
    pre.append(r"\def\objetivohoja{" + E.bases_breve(r, cats) + "}")
    pre.append(r"\def\objetivoguia{" + L.tx(E.objetivo_breve(r, cats)) + "}")
    if r["tipo"] == "prueba":
        pts = len(sel["sm"]) + len(sel["vf"]) + sum(len(t.get("columna_a", [])) for t in sel["tp"]) + 3 * len(sel["ej"])
        pre.append(r"\def\puntajehoja{" + str(pts) + " pts}")
    tex = tex.replace("\\begin{document}", "\n".join(pre) + "\n\\begin{document}", 1)
    tex = tex.replace(r"\textbf{Ejercicios:}", r"\rotulo[naranjo]{Ejercicios}")
    tex = re.sub(r"\\textbf\{(Ejemplo[^:{}]*|Práctica de la ficha):\}", lambda m: f"\\rotulo[verde]{{{m.group(1)}}}", tex)
    tex = re.sub(r"\\textbf\{(Pasos [^:{}]*):\}", lambda m: f"\\rotulo[azul]{{{m.group(1)}}}", tex)
    tex = re.sub(r"(?m)^\\item \\textbf\{([^{}]+):\}", lambda m: f"\\needspace{{14\\baselineskip}}\\item \\tema{{{m.group(1)}}}", tex)
    tex = re.sub(r"\\par\\vspace\{([\d.]+)cm\}", lambda m: f"\\par\\espacioresp{{{max(1.0, float(m.group(1)))}cm}}", tex)
    fig = re.compile(r"(\\bloque\{(?:\\textbf\{)?)((?:(?!\\bloque\{|\\item ).)*?)\\\\\s*\\begin\{center\}"
                     r"(\\begin\{tikzpicture\}(?:(?!\\end\{tikzpicture\}).)*\\end\{tikzpicture\}(?:\\noescala)?)\\end\{center\}", re.S)
    # alternativas con gráfico: enunciado y alternativas a la izquierda, gráfico a la derecha (sin cuadrícula)
    figalt = re.compile(r"\\bloque\{\\textbf\{((?:(?!\\bloque\{|\\item ).)*?)\\\\\s*\\begin\{center\}"
                        r"(\\begin\{tikzpicture\}(?:(?!\\end\{tikzpicture\}).)*\\end\{tikzpicture\}(?:\\noescala)?)\\end\{center\}\}"
                        r"(\s*\\etiq\{[^{}]*\}\{[^{}]*\})(\\nopagebreak\\begin\{enumerate\}\[label=\\Alph\*\).*?\\end\{enumerate\})\}", re.S)
    tex = figalt.sub(lambda m: "\\bloque{\\ejfigalt{\\textbf{" + m.group(1) + "}" + m.group(3) + "}{" + m.group(2) + "}{"
                     + m.group(4) + "}}", tex)
    tex = fig.sub(lambda m: m.group(1) + "\\ejfig{" + m.group(2) + "}{" + m.group(3) + "}", tex)
    # una instrucción nunca queda sola al pie: no se permite el salto entre ella y su lista
    tex = re.sub(r"(?m)^(\\textit\{.*?)(\\par\\smallskip)?(\s*\n\s*\\begin\{enumerate\})",
                 lambda m: m.group(1) + r"\par\nopagebreak\smallskip" + m.group(3), tex)
    if r["tipo"] == "ticket":  # media página o una página: desarrollo corto
        tex = tex.replace(r"\espacioresp{2.5cm}", r"\espacioresp{1.5cm}")
        auto = (r"\par\smallskip\begin{tcolorbox}[colback=naranjoC, colframe=naranjo, boxrule=0.6pt, arc=2pt, top=2pt, bottom=2pt]\small\sffamily"
                r"\textbf{\textcolor{naranjo}{¿Cómo me fue hoy?}}\hfill$\bigcirc$ Lo logré \quad $\bigcirc$ Casi \quad"
                r" $\bigcirc$ Necesito ayuda\par\smallskip Lo que me costó: \dotfill\end{tcolorbox}")
        i = tex.rfind("\\end{document}") if "Solucionario" not in tex else tex.find("\\newpage\\section*{Solucionario}")
        tex = tex[:i] + auto + "\n" + tex[i:]
    return tex


def _sin_solucionario(tex):
    i = tex.find("\\newpage\\section*{Solucionario}")
    return tex if i < 0 else tex[:i] + "\\end{document}"


def _guia_teoria(nivel, cab, secs, teo, docente, con_ficha=False, dur="", hoja=None):
    """Guía con teoría: por cada subtema, el bloque de teoría de la ficha y los ejercicios elegidos del banco.
    hoja: papel y datos del establecimiento (guías de la plataforma; ver latex.clase)."""
    previo, desde = None, 1
    for s in secs:
        s["_previo"], s["_desde"] = previo, (desde if previo == s["subtema"] else 1)
        desde = s["_desde"] + len(s["ejercicios"])
        previo = s["subtema"]
    t = [L.preambulo_banco(hoja), f"\\estilobanco{{{L.NIVEL_TEXTO[nivel]}}}{{{cab['tema_corto']}}}", GR.COLORES_TEX,
         "\\begin{document}",
         f"\\tituloguia{{{cab['titulo']}}}{{{cab['subtitulo']}}}"
         + ("{}" if hoja else f"{{{L.NIVEL_TEXTO[nivel]} \\textbullet\\ {cab['oa']}{dur}}}"),
         r"\begin{enumerate}[label=\textbf{\arabic*.}]"]
    for s in secs:
        b = dict(teo[s["subtema"]])
        if b["subtema"] != s.get("_previo"):
            t += L.bloque_ampliado(b, b["_amp"]) if hoja and b.get("_amp") else L.bloque_ficha(b, con_ejercicios=False)
            if b.get("_graf"):  # gráficas obligatorias (graficas.py)
                t += GR.construccion(b["_graf"], r"\needspace{12\baselineskip}\par\medskip\textbf{Construcción de gráficas:}",
                                     GR.CAJA_SIMPLE)
            t.append(r"\needspace{6\baselineskip}\textbf{Ejercicios:}")
        if s["instruccion"]:
            t.append(f"\\textit{{{s['instruccion']}}}" + (f"\\par {s['nota']}" if s["nota"] else ""))
        t.append(f"\\begin{{enumerate}}[label=\\alph*),start={s['_desde']}]")
        t += [f"  \\item \\dif{{{e['dificultad']}}} \\bloque{{{L.tx(e['enunciado'])}}}{e.get('_espacio_tex', '')}" for e in s["ejercicios"]]
        t.append(r"\end{enumerate}")
        ult_sub = s is secs[-1] or secs[secs.index(s) + 1]["subtema"] != s["subtema"]
        if ult_sub and b.get("_graf"):
            t.append(r"\needspace{14\baselineskip}\textit{" + GR.instruccion(b["_graf"]) + "}"
                     r"\par\nopagebreak\smallskip\noindent " + GR.practica_enunciado(b["_graf"])
                     + (r"\par\textit{Solución:}" + GR.practica_solucion(b["_graf"]) if docente else ""))
        ult = s is secs[-1] or secs[secs.index(s) + 1]["subtema"] != s["subtema"]
        if con_ficha and ult and b["ejercicios"]["lista"]:  # ejercicios de la ficha del mismo subtema
            fe = b["ejercicios"]
            t.append(r"\textbf{Práctica de la ficha:}" + (f" \\textit{{{L.tx(fe['instruccion'])}}}" if fe["instruccion"] else ""))
            t.append(r"\begin{enumerate}[label=\roman*)]")
            t += [f"  \\item {L.tx(e['enunciado'])}" for e in fe["lista"]]
            t.append(r"\end{enumerate}")
        t.append("")
    t.append(r"\end{enumerate}")
    if docente:
        t.append("\\newpage\\section*{Solucionario}")
        orden = list(dict.fromkeys(s["subtema"] for s in secs))
        for k, sub in enumerate(orden, 1):
            ejs = [e for s in secs if s["subtema"] == sub for e in s["ejercicios"]]
            t.append(f"\\subsection*{{{k}. {nom_sub(secs, sub)}}}")
            t.append(r"\begin{enumerate}[label=\alph*),itemsep=1pt]")
            t += [f"  \\item {L.tx(e['solucion'])}" for e in ejs]
            t.append(r"\end{enumerate}")
            if con_ficha and teo[sub]["ejercicios"]["lista"]:
                t.append(r"\textit{Práctica de la ficha:}")
                t.append(r"\begin{enumerate}[label=\roman*),itemsep=1pt]")
                t += [f"  \\item {L.tx(e['solucion']) if e.get('solucion') else r'\textcolor{red}{[solución pendiente]}'}"
                      for e in teo[sub]["ejercicios"]["lista"]]
                t.append(r"\end{enumerate}")
    t.append("\\end{document}")
    return "\n\n".join(t)


def nom_sub(secs, sub):
    return next(s["titulo"] for s in secs if s["subtema"] == sub)


def _agregar_desarrollo(tex, sel, nom, docente, hay_items):
    rom = ["I", "II", "III", "IV"][sum(bool(sel[k]) for k in ("sm", "vf", "tp"))]
    parte = [f"\\parte{{{rom}. Desarrollo}}{{Resuelve mostrando tu procedimiento.}}"]
    n, orden = 1, []
    for instr, ayuda, grupo in grupos_instruccion(sel["ej"], docente, por_tema=True):
        if instr:
            parte.append(f"\\textit{{{instr}}}" + (f"\\par\\textit{{Ayuda: {ayuda}}}" if ayuda else "") + "\\par\\smallskip")
        parte.append(f"\\begin{{enumerate}}[start={n}]")
        parte += [f"\\item \\dif{{{e['dificultad']}}} \\bloque{{{L.tx(e['enunciado'])} \\etiq{{{nom[e['subtema']]}}}{{{e['dificultad']}}}}}"
                  + (r"\par\medskip" if docente or L.MODO_ESPACIO == "solo_enunciados" else L.espacio_respuesta(e, 3.5))
                  for e in grupo]
        parte.append(r"\end{enumerate}")
        n += len(grupo)
        orden += grupo
    sel["ej"] = orden  # el solucionario sigue el orden impreso
    marca = "\\newpage\\section*{Solucionario}" if docente else "\\end{document}"
    i = tex.find(marca)
    tex = tex[:i] + "\n\n".join(parte) + "\n\n" + tex[i:]
    if docente:
        sol = [f"\\subsection*{{{rom}. Desarrollo}}{{\\small", r"\begin{enumerate}[itemsep=3pt]"]
        sol += [f"\\item {L.tx(e['solucion'])}" for e in sel["ej"]]
        sol.append(r"\end{enumerate}}")
        j = tex.find(r"\subsection*{Tabla de especificaciones}")
        tex = tex[:j] + "\n\n".join(sol) + "\n\n" + tex[j:]
        # la tabla de especificaciones incluye la columna de desarrollo
        k0 = tex.find("{\\small\\begin{longtable}", j)
        k1 = tex.find("\\end{longtable}}", k0) + len("\\end{longtable}}")
        tex = tex[:k0] + L.tabla_especificaciones(sel["sm"] + sel["vf"] + sel["tp"], nom, sel["ej"]) + tex[k1:]
    return tex


def doc_planificacion(r, base, pdf):
    """Receta del diseñador en modo planificación ({"planificacion": [recetas...]}): arma cada documento en orden,
    en salida/guias/<base>/, y con excluir_vistos ningún ejercicio ni ítem se repite entre los documentos (cada uno
    excluye lo que usaron los anteriores)."""
    carpeta = os.path.join(SALIDA, "guias", base)
    usados = set()
    for k, rr in enumerate(r["planificacion"], 1):
        rr = dict(rr)
        if rr.get("excluir_vistos"):
            rr["excluir"] = sorted(set(rr.get("excluir", [])) | usados)
        t = unicodedata.normalize("NFKD", rr.get("titulo", rr["tipo"])).encode("ascii", "ignore").decode()
        nom = f"{k:02d}_" + re.sub(r"[^a-z0-9]+", "_", t.lower()).strip("_")[:60]
        escribir(nom + "_docente", tex_receta(rr, True), pdf, carpeta)
        escribir(nom + "_estudiante", tex_receta(rr, False), pdf, carpeta)
        usados |= {x["id"] for v in armar(rr)[2].values() for x in v}


def doc_receta(ruta, pdf):
    r = L.cargar(ruta)
    base = r.get("nombre") or os.path.splitext(os.path.basename(ruta))[0]
    if "planificacion" in r:
        return doc_planificacion(r, base, pdf)
    carpeta = os.path.join(SALIDA, "guias")
    if r["tipo"] == "guia_tp":
        import guia_tp
        c, teo, ej, it = contenido(r["contenido"])
        escribir(base + "_docente", guia_tp.guia(r, c, teo, ej, it, True), pdf, carpeta)
        escribir(base + "_estudiante", guia_tp.guia(r, c, teo, ej, it, False), pdf, carpeta)
        return
    if r.get("versiones") == 2:      # filas A y B: misma guía con otros ejercicios equivalentes
        for v in ("A", "B"):
            rv = dict(r, version=v, subtitulo=(r.get("subtitulo", "") + f" (Fila {v})").strip())
            escribir(f"{base}_{v}_docente", tex_receta(rv, True), pdf, carpeta)
            escribir(f"{base}_{v}_estudiante", tex_receta(rv, False), pdf, carpeta)
        return
    escribir(base + "_docente", tex_receta(r, True), pdf, carpeta)
    escribir(base + "_estudiante", tex_receta(r, False), pdf, carpeta)


def cambiar(id_, ruta):
    """Preguntas que pueden reemplazar a id_ en la guía de la receta: mismo subtema, tipo y dificultad, no usadas."""
    r = L.cargar(ruta)
    _, _, sel = armar(r)
    usados = {x["id"] for v in sel.values() for x in v}
    if id_ not in usados:
        print(f"{id_}: esa pregunta no está en la guía")
        return []
    cod = "-".join(id_.split("-")[:3])
    _, _, ej, it = contenido(cod)
    todos = ej["ejercicios"] + it["items"]
    x = next(r_ for r_ in todos if r_["id"] == id_)
    tipo = x.get("tipo", "desarrollo")
    cand = [r_ for r_ in todos if r_.get("tipo", "desarrollo") == tipo and r_["subtema"] == x["subtema"]
            and r_["dificultad"] == x["dificultad"] and r_["id"] not in usados and r_["id"] != id_]
    print(f"{id_} ({tipo}, {x['subtema']}, {x['dificultad']}): {len(cand)} reemplazos posibles")
    for c in cand:
        print("  ", c["id"], "·", c["enunciado"][:80])
    if not cand:  # respaldo: mismo subtema y tipo, otra dificultad (la app lo mostraría como segunda opción)
        otros = [r_ for r_ in todos if r_.get("tipo", "desarrollo") == tipo and r_["subtema"] == x["subtema"]
                 and r_["id"] not in usados and r_["id"] != id_]
        print(f"  sin reemplazo de la misma dificultad; {len(otros)} del mismo subtema con otra dificultad:")
        for c in otros:
            print("  ", c["id"], f"[{c['dificultad']}]", "·", c["enunciado"][:80])
    return cand


def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    pdf = "--pdf" in sys.argv
    if not a:
        sys.exit(__doc__)
    orden, args = a[0], a[1:]
    if orden == "ficha":
        doc_ficha(args[0], pdf)
    elif orden == "banco":
        doc_banco(args[0], pdf)
    elif orden == "items":
        doc_items(args[0], pdf)
    elif orden == "nivel":
        doc_nivel(args[0], pdf)
    elif orden == "receta":
        for ruta in args:
            doc_receta(ruta, pdf)
    elif orden == "cambiar":
        cambiar(args[0], args[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
