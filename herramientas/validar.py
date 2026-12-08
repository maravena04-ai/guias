"""validar.py · Revisa curriculo/ y contenido/ con las Reglas de validación del plan de mejoras (tarea 2.9).

Estructura (si falla, es ERROR y el contenido no pasa a la app):
  1. Cada código es único en todo el proyecto.
  2. Cada subtema usado en teoría, ejercicios e ítems existe en numeros.json (y es de ese contenido).
  3. Cada contenido de numeros.json corresponde a una celda de progresion.json, con la misma fase.
  4. dificultad, actividad y tipo usan solo valores de sus listas cerradas (curriculo/listas.json).
  5. Cada ítem de selección múltiple tiene 4 alternativas distintas, una clave y un error escrito para cada distractor.
  6. El texto solo usa comandos LaTeX permitidos, y cada figura citada existe en figuras/ (.tex y .svg). Todo signo %
     va escrito \\% (en LaTeX un % solo borra el resto de la línea: el texto sale cortado o la guía no compila).
Cobertura (si falla, es AVISO para el docente):
  7. Cada subtema tiene definición (o recuadro) y al menos 2 ejemplos en teoria.json. El subtema de resolución de
     problemas (tipo "problemas") no necesita definición y le basta 1 ejemplo resuelto en 4 pasos. (Auditoría D05)
  8. Cada subtema tiene al menos 8 ejercicios, con al menos 2 B, 2 M y 1 A. (Auditoría D04)
  9. Cada contenido se acerca a la mezcla del estándar (35 % B, 45 % M, 20 % A), con tolerancia de 10 puntos.
 10. Las claves de selección múltiple están repartidas en partes iguales entre A, B, C y D.
 11. (6.1) Cada ejercicio tiene instrucción aprobada por el docente (campo instruccion no vacío).
 12. (6.1) Ninguna instrucción en uso (campo instruccion) depende de la posición ("los primeros", "1 a 6", ...).
     instruccion_original es historial y no se revisa. (Auditoría D06)
 15. Ningún enunciado menciona una figura que no trae ("en la figura", "la figura del ejercicio anterior"...): en una
     guía armada al azar esa figura no aparece.
 16. En las unidades con gráficos (regla 18 de docs/REGLAS_GUIAS.md: Geometría, contenidos con graficas.json y la lista
     contenidos_con_figuras de curriculo/listas.json), al menos el 40 % de las alternativas trae figura.
 17. Regla 30 de docs/REGLAS_GUIAS.md: en una guía un mismo problema va a lo más 2 veces. Cada temática debe tener al
     menos 20 ejercicios y 10 preguntas de alternativas que quepan en una guía contando a lo más 2 por grupo de casi
     clones (herramientas/web/forma.py).
Sentido (ERROR):
 18. Cada ejercicio e ítem se entiende por sí solo y sus datos son posibles (herramientas/sentido.py): no remite a
     «el ejercicio anterior» ni a «la misma figura», no escribe coeficientes 1 de más («1x») y no trae pirámides o
     conos con medidas imposibles.
Gráficas obligatorias (ERROR):
 14. Un contenido con "graficos": true en el catálogo tiene, en graficas.json, construcción de gráficas (ejemplo con
     tabla y gráfica, y práctica) en cada uno de sus temas, y cada punto de las tablas cabe en su gráfico. Sin eso la
     guía teórico-práctica no se arma (herramientas/graficas.py).
Además valida revision.estado (lista cerrada) y la habilidad de los ítems de selección múltiple (Auditoría D02, D03),
informa cuántos registros hay en cada estado de revisión y cuántos ejercicios están con verificado: no.

Uso (desde la raíz):  python3 herramientas/validar.py [--detalle] [--json salida/validacion.json]
Devuelve código 1 si hay errores (para usarlo antes de publicar o en integración continua)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import collections
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOL_MEZCLA = 0.10
MIN_EJ_SUB = 8
MIN_EJ_DIF = {"B": 2, "M": 2, "A": 1}

RE_ID = {
    "contenido": re.compile(r"^(7B|8B|1M|2M|3M|4M)-(NUM|ALG|GEO|EST)-[A-Z]{2,5}$"),
    "subtema": re.compile(r"^(7B|8B|1M|2M|3M|4M)-(NUM|ALG|GEO|EST)-[A-Z]{2,5}-\d{2}$"),
    "ejercicio": re.compile(r"^(7B|8B|1M|2M|3M|4M)-(NUM|ALG|GEO|EST)-[A-Z]{2,5}-E\d{3}$"),
    "item": re.compile(r"^(7B|8B|1M|2M|3M|4M)-(NUM|ALG|GEO|EST)-[A-Z]{2,5}-(SM|VF|TP)\d{2,3}$"),
}
POSICION = re.compile(r"\b(primer[oa]s|últim[oa]s|siguientes|anteriores)\b|\(?\b\d+\s+(a|y)\s+\d+\)|\bdel? \d+ al \d+\b", re.I)
MARCA_FIG = re.compile(r"\[\[fig:([A-Za-z0-9-]+)\]\]")


class Informe:
    def __init__(self):
        self.errores, self.avisos, self.info = [], [], []

    def error(self, regla, donde, msg):
        self.errores.append(dict(regla=regla, donde=donde, mensaje=msg))

    def aviso(self, regla, donde, msg):
        self.avisos.append(dict(regla=regla, donde=donde, mensaje=msg))


# «de la figura» y «en el gráfico/la gráfica» solo cuentan si no siguen con «de una función», «de $f$», «obtenida»,
# «y la imagen»...: hablar del gráfico de una función en general no es mencionar un dibujo que falta (etapa 5).
COORD_AMBIGUA = re.compile(r"\((-?\d+\{,\}\d+\s*,\s*-?\d+(\{,\}\d+)?|-?\d+\s*,\s*-?\d+\{,\}\d+)\)")
MENCION_FIG = re.compile(r"(en la figura|de la figura(?! (obtenida|y la imagen|original))(?=[ .,;:?]|$)(?<!orientación de la figura)|"
                         r"la figura (adjunta|siguiente|muestra)|según (la figura|el gráfico|la gráfica|el diagrama)|"
                         r"el gráfico (adjunto|siguiente|muestra)|en (el gráfico|la gráfica)(?! de (una|la|f|g|barras|\$))|en el diagrama|"
                         r"observa (la|el) (figura|gráfico|dibujo)|"
                         r"como muestra|la siguiente (figura|gráfica|imagen)|el siguiente (gráfico|diagrama|dibujo)|(ejercicio|pregunta) anterior)", re.I)


def cargar(p):
    return json.load(open(p, encoding="utf-8"))


def textos(reg, campos_excluidos=("id", "subtema", "tipo", "dificultad", "actividad", "clave", "valor", "pares",
                                   "figura", "figuras", "revision", "habilidad", "habilidad_secundaria",
                                   "habilidad_revision", "dificultad_revision", "dificultad_empirica", "seccion", "contenido")):
    """Todos los textos de un registro (recursivo), con su ruta."""
    out = []

    def rec(x, ruta):
        if isinstance(x, str):
            out.append((ruta, x))
        elif isinstance(x, dict):
            for k, v in x.items():
                if k not in campos_excluidos:
                    rec(v, f"{ruta}.{k}")
        elif isinstance(x, list):
            for i, v in enumerate(x):
                rec(v, f"{ruta}[{i}]")
    rec(reg, "")
    return out


def revisar_latex(inf, donde, reg, permitidos, entornos):
    for ruta, t in textos(reg):
        for c in re.findall(r"\[\[fig:([^\]]*)\]\]", t):
            if not (os.path.exists(rutas.figura(c, ".tex")) and os.path.exists(rutas.figura(c, ".svg"))):
                inf.error(6, donde + ruta, f"figura {c} no existe en la carpeta figuras/ de su unidad (falta .tex o .svg)")
        s = MARCA_FIG.sub("", t)
        malos = sorted({c for c in re.findall(r"\\\\|\\([A-Za-z]+)", s) if c and c not in permitidos})
        if malos:
            inf.error(6, donde + ruta, "comandos no permitidos: " + ", ".join("\\" + m for m in malos))
        for e in re.findall(r"\\begin\{([^}]*)\}", s):
            if e not in entornos:
                inf.error(6, donde + ruta, f"entorno no permitido: {e}")
        if s.count("{") != s.count("}"):
            inf.error(6, donde + ruta, "llaves desbalanceadas")
        if (s.count("$") - s.count("\\$")) % 2:
            inf.error(6, donde + ruta, "cantidad impar de $")
        if re.search(r"(?<!\\)%", s):
            inf.error(6, donde + ruta, "signo % sin escribir como \\% (corta el texto en el PDF)")


def main():
    inf = Informe()
    listas = cargar(f"{RAIZ}/curriculo/listas.json")
    prog = cargar(f"{RAIZ}/curriculo/progresion.json")
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from latex import catalogo_completo
    cat = catalogo_completo(RAIZ)
    lx = listas["latex"]
    permitidos = set(lx["color"] + lx["propios"] + lx["texto"] + lx["matematica"])
    entornos = set(lx["entornos"])
    codigos = collections.Counter()

    # ------------------------------------------------------------ catálogo y progresión (reglas 1, 3)
    celdas = {(l["id"], c["nivel"]): c["fase"] for e in prog["ejes"] if e["id"] in cat["ejes"] for l in e["lineas"] for c in l["celdas"]}
    usadas = set()
    subtemas = {}
    for c in cat["contenidos"]:
        codigos[c["id"]] += 1
        if not RE_ID["contenido"].match(c["id"]):
            inf.error(1, c["id"], "código de contenido con formato inválido")
        if c["fase"] not in listas["fases"]:
            inf.error(4, c["id"], f"fase {c['fase']} no está en la lista cerrada")
        clave = (c["linea"], c["nivel"])
        if c.get("nivelacion"):
            if clave in celdas:
                usadas.add(clave)
            inf.info.append(f"{c['id']}: contenido de nivelación (sin celda propia en la progresión)")
        elif clave not in celdas:
            inf.error(3, c["id"], f"no hay celda en la progresión para línea '{c['linea']}' en {c['nivel']}")
        elif celdas[clave] != c["fase"]:
            inf.error(3, c["id"], f"fase {c['fase']} distinta de la progresión ({celdas[clave]}) en línea '{c['linea']}'")
        else:
            usadas.add(clave)
        for p in c.get("prerrequisitos", []) + c.get("continua_en", []):
            if p not in {x["id"] for x in cat["contenidos"]}:
                inf.error(2, c["id"], f"prerrequisito o continuación {p} no existe")
        for s in c.get("subtemas", []):
            codigos[s["id"]] += 1
            subtemas[s["id"]] = c["id"]
            if not RE_ID["subtema"].match(s["id"]) or not s["id"].startswith(c["id"] + "-"):
                inf.error(1, s["id"], "código de subtema inválido o de otro contenido")
    # Una celda sin contenido propio puede estar cubierta por un contenido de otra línea («cubierta_por»), quedar fuera
    # del alcance de una guía impresa («fuera_de_alcance») o esperar un contenido nuevo («pendiente»).
    ids = {x["id"] for x in cat["contenidos"]}
    extra = {(l["id"], c["nivel"]): c for e in prog["ejes"] if e["id"] in cat["ejes"] for l in e["lineas"] for c in l["celdas"]}
    for clave, fase in celdas.items():
        if clave in usadas:
            continue
        c = extra[clave]
        for x in c.get("cubierta_por", []):
            if x not in ids:
                inf.error(3, f"{clave[0]} {clave[1]}", f"cubierta_por: el contenido {x} no existe")
        if c.get("cubierta_por") or c.get("fuera_de_alcance"):
            continue
        motivo = f": {c['pendiente']}" if c.get("pendiente") else ""
        inf.info.append(f"celda de la progresión sin contenido en el catálogo: línea '{clave[0]}', {clave[1]} (fase {fase}){motivo}")

    # ------------------------------------------------------------ contenido migrado
    resumen = []
    con_figuras = set(listas.get("contenidos_con_figuras", {}).get("lista", []))
    for c in cat["contenidos"]:
        if c.get("estado") != "migrado":
            continue
        d = f"{RAIZ}/{c['carpeta']}"
        cod = c["id"]
        subs = [s["id"] for s in c["subtemas"]]
        teo, ej, it = cargar(f"{d}/teoria.json"), cargar(f"{d}/ejercicios.json"), cargar(f"{d}/items.json")
        for nombre, doc in (("teoria", teo), ("ejercicios", ej), ("items", it)):
            if doc.get("contenido") != cod:
                inf.error(2, f"{cod}/{nombre}.json", "el campo contenido no coincide con la carpeta")

        def sub_ok(reg, donde):
            if reg.get("subtema") not in subs:
                inf.error(2, donde, f"subtema {reg.get('subtema')} no existe en el catálogo de {cod}")

        # teoría
        por_sub_teo = collections.defaultdict(list)
        revisar_latex(inf, f"{cod}/teoria.json:ficha", teo["ficha"], permitidos, entornos)
        for b in teo["bloques"]:
            sub_ok(b, f"{cod}/teoria.json:{b.get('subtema')}")
            por_sub_teo[b.get("subtema")].append(b)
            revisar_latex(inf, f"{cod}/teoria.json:{b['subtema']}", b, permitidos, entornos)
        for s in subs:
            bl = por_sub_teo.get(s, [])
            if not bl:
                inf.aviso(7, s, "sin bloque de teoría")
                continue
            prob = all(b.get("tipo") == "problemas" for b in bl)
            if not prob and not any(b.get("definicion") or b.get("recuadro") or b.get("recordemos")
                                    or "\\definicion{" in b.get("ilustracion", "") for b in bl):
                inf.aviso(7, s, "sin definición (recuadro Definición/Recordemos)")
            n_ej = sum(len(b["ejemplos"]) for b in bl)
            if n_ej < (1 if prob else 2):
                inf.aviso(7, s, f"{n_ej} ejemplo(s) en teoria.json (mínimo {1 if prob else 2})")

        # gráficas obligatorias (regla 14)
        if c.get("graficos"):
            import graficas as GR
            gr = GR.cargar(d)
            for s in subs:
                if s not in gr:
                    inf.error(14, s, "contenido con gráficos obligatorios: falta la construcción de gráficas en graficas.json")
                    continue
                for m in GR.revisar(gr[s]):
                    inf.error(14, s, m)

        # ejercicios
        dif_cont = collections.Counter()
        por_sub_dif = collections.defaultdict(collections.Counter)
        estados = collections.Counter()
        for e in ej["ejercicios"]:
            donde = f"{cod}/ejercicios.json:{e.get('id')}"
            codigos[e["id"]] += 1
            if not RE_ID["ejercicio"].match(e["id"]) or not e["id"].startswith(cod + "-"):
                inf.error(1, donde, "código de ejercicio inválido")
            sub_ok(e, donde)
            if e.get("dificultad") not in listas["dificultad"]:
                inf.error(4, donde, f"dificultad '{e.get('dificultad')}' fuera de la lista")
            if e.get("actividad") not in listas["actividades"]:
                inf.error(4, donde, f"actividad '{e.get('actividad')}' fuera de la lista")
            if not e.get("enunciado") or e.get("solucion") is None:
                inf.error(5, donde, "falta enunciado o solución")
            rev = (e.get("revision") or {}).get("estado")
            if rev not in listas["revision"]:
                inf.error(4, donde, f"revision.estado '{rev}' fuera de la lista")
            estados[rev] += 1
            if not e.get("instruccion", "").strip():
                inf.aviso(11, donde, "instrucción pendiente (instruccion vacía)")
            for campo in ("instruccion",):
                if POSICION.search(e.get(campo, "")):
                    inf.aviso(12, donde, f"{campo} depende de la posición: «{e[campo]}»")
            dif_cont[e.get("dificultad")] += 1
            por_sub_dif[e.get("subtema")][e.get("dificultad")] += 1
            revisar_latex(inf, donde, e, permitidos, entornos)
        for s in subs:
            c = por_sub_dif[s]
            faltan = {d: MIN_EJ_DIF[d] - c[d] for d in "BMA" if c[d] < MIN_EJ_DIF[d]}
            tot = sum(c[d] for d in "BMA")
            if faltan or tot < MIN_EJ_SUB:
                inf.aviso(8, s, "cobertura insuficiente: " + ", ".join([f"faltan {n} {d}" for d, n in faltan.items()]
                          + ([f"total {tot} (mínimo {MIN_EJ_SUB})"] if tot < MIN_EJ_SUB else []))
                          + f" (hay B {c['B']}, M {c['M']}, A {c['A']})")
        inf.info.append(f"{cod}: revisión de ejercicios: " + ", ".join(f"{k} {estados[k]}" for k in listas["revision"] if estados[k]))

        # ítems
        dif_items = collections.Counter()
        claves = collections.Counter()
        for i in it["items"]:
            donde = f"{cod}/items.json:{i.get('id')}"
            codigos[i["id"]] += 1
            if not RE_ID["item"].match(i["id"]) or not i["id"].startswith(cod + "-"):
                inf.error(1, donde, "código de ítem inválido")
            sub_ok(i, donde)
            if i.get("tipo") not in listas["tipos_item"]:
                inf.error(4, donde, f"tipo '{i.get('tipo')}' fuera de la lista")
            if i.get("dificultad") not in listas["dificultad"]:
                inf.error(4, donde, f"dificultad '{i.get('dificultad')}' fuera de la lista")
            sigla = {"seleccion_multiple": "SM", "verdadero_falso": "VF", "terminos_pareados": "TP"}.get(i.get("tipo"))
            if sigla and f"-{sigla}" not in i["id"]:
                inf.error(1, donde, f"el código no corresponde al tipo {i.get('tipo')}")
            if i.get("tipo") == "seleccion_multiple":
                alts = i.get("alternativas", [])
                if len(alts) != 4 or len(set(alts)) != 4:
                    inf.error(5, donde, "debe tener 4 alternativas distintas")
                if i.get("clave") not in ("A", "B", "C", "D"):
                    inf.error(5, donde, "clave inválida")
                else:
                    claves[i["clave"]] += 1
                    distractores = {"A", "B", "C", "D"} - {i["clave"]}
                    err = i.get("errores", {})
                    if set(err) != distractores or not all(str(err[k]).strip() for k in err):
                        inf.error(5, donde, "falta el error escrito de algún distractor (o hay error para la clave)")
            elif i.get("tipo") == "verdadero_falso":
                if not isinstance(i.get("valor"), bool) or not i.get("justificacion"):
                    inf.error(5, donde, "V o F sin valor booleano o sin justificación")
            elif i.get("tipo") == "terminos_pareados":
                a, b, p = i.get("columna_a", []), i.get("columna_b", []), i.get("pares", {})
                letras = [chr(97 + k) for k in range(len(b))]
                if len(p) != len(a) or any(v not in letras for v in p.values()) or len(set(p.values())) != len(p):
                    inf.error(5, donde, "pares inconsistentes con las columnas")
            if (i.get("revision") or {}).get("estado") not in listas["revision"]:
                inf.error(4, donde, "revision.estado fuera de la lista")
            if i.get("tipo") == "seleccion_multiple" and i.get("habilidad") not in listas["habilidades"]:
                inf.error(4, donde, f"habilidad '{i.get('habilidad')}' fuera de la lista")
            dif_items[i.get("dificultad")] += 1
            revisar_latex(inf, donde, i, permitidos, entornos)

        # mezcla (regla 9) y claves (regla 10)
        for nombre, cnt in (("ejercicios", dif_cont), ("ítems", dif_items)):
            tot = sum(cnt.values())
            if not tot:
                inf.aviso(9, cod, f"sin {nombre}")
                continue
            lejos = [f"{d} {cnt[d] / tot:.0%} (meta {m:.0%})" for d, m in listas["mezcla_dificultad"].items()
                     if abs(cnt[d] / tot - m) > TOL_MEZCLA]
            if lejos:
                inf.aviso(9, cod, f"mezcla de dificultad en {nombre} lejos del estándar: " + ", ".join(lejos))
        if claves and max(claves.values()) - min(claves.get(L, 0) for L in "ABCD") > 2:
            inf.aviso(10, cod, "claves desbalanceadas: " + ", ".join(f"{L} {claves.get(L, 0)}" for L in "ABCD"))
        # figuras (reglas 15 y 16)
        for reg in ej["ejercicios"] + it["items"]:
            t = reg.get("enunciado") or ""
            # «Si una figura se divide…»: el mismo enunciado presenta la figura de la que habla.
            if MENCION_FIG.search(t) and "[[fig:" not in t and "tikzpicture" not in t and not re.search(r"\buna figura\b", t) \
                    and (reg.get("revision") or {}).get("estado") != "rechazado":
                inf.aviso(15, f"{cod}:{reg.get('id')}", "el enunciado menciona una figura que no trae")
            # regla 29 de REGLAS_GUIAS: con coma decimal, las coordenadas se separan con punto y coma
            todo = json.dumps({k: reg.get(k) for k in ("enunciado", "alternativas", "solucion", "pares")}, ensure_ascii=False)
            if COORD_AMBIGUA.search(todo.replace("\\\\", "\\")):
                inf.aviso(15, f"{cod}:{reg.get('id')}", "coordenadas con coma decimal separadas por coma: usa punto y coma")
        # regla 18: cada ejercicio e ítem tiene sentido por sí solo (herramientas/sentido.py)
        import sentido as SEN
        for reg in ej["ejercicios"] + it["items"]:
            if (reg.get("revision") or {}).get("estado") != "rechazado":
                for p_ in SEN.problemas(reg):
                    inf.error(18, f"{cod}:{reg.get('id')}", p_)
        # regla 18: dos ejercicios con el mismo enunciado y la misma instrucción son el mismo ejercicio (mejora 1)
        vistos_en = {}
        for reg in ej["ejercicios"]:
            if (reg.get("revision") or {}).get("estado") == "rechazado":
                continue
            clave_en = (re.sub(r"\s+", " ", reg.get("enunciado", "")).strip(), reg.get("instruccion", ""))
            if len(clave_en[0]) > 25 and clave_en in vistos_en:
                inf.aviso(18, f"{cod}:{reg.get('id')}", f"mismo enunciado e instrucción que {vistos_en[clave_en]}")
            vistos_en.setdefault(clave_en, reg.get("id"))
        sm = [i for i in it["items"] if i.get("tipo") == "seleccion_multiple"]
        if sm and (cod.split("-")[1] == "GEO" or cod in con_figuras or os.path.exists(f"{d}/graficas.json")):
            con = sum(1 for i in sm if "[[fig:" in (i.get("enunciado", "") + " ".join(i.get("alternativas", []))))
            if con < 0.4 * len(sm):
                inf.aviso(16, cod, f"solo {con} de {len(sm)} alternativas ({con / len(sm):.0%}) traen figura; la regla 18 pide 40 %")
        # regla 17 (regla 30 de las guías): capacidad de cada temática sin repetir un problema más de 2 veces
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "web"))
        import forma as FM
        vivo = lambda r: (r.get("revision") or {}).get("estado") != "rechazado"  # noqa: E731
        for s in subs:
            ce = FM.capacidad([e for e in ej["ejercicios"] if e["subtema"] == s and vivo(e)], cod)
            cs = FM.capacidad([i for i in sm if i["subtema"] == s and vivo(i)], cod)
            if ce < 20 or cs < 10:
                inf.aviso(17, s, f"caben {ce} ejercicios (mínimo 20) y {cs} alternativas (mínimo 10) sin repetir un problema más de 2 veces")
        resumen.append((cod, len(teo["bloques"]), len(ej["ejercicios"]), len(it["items"]),
                        {d: dif_cont[d] for d in "BMA"}, {d: dif_items[d] for d in "BMA"}))

    # figuras (regla 1: códigos de figura únicos y con nombre de su contenido)
    for f in rutas.figuras(".tex"):
        codigos[os.path.basename(f)[:-4]] += 1
    for k, n in codigos.items():
        if n > 1:
            inf.error(1, k, f"código repetido {n} veces")

    # ids aprobados congelados (regla 13)
    import huellas
    huellas.revisar(inf)

    # ------------------------------------------------------------ informe
    print("Contenidos migrados:")
    for cod, nb, ne, ni, de, di in resumen:
        print(f"  {cod:12s} teoría {nb:2d} bloques · ejercicios {ne:3d} {de} · ítems {ni:2d} {di}")
    print()
    for etiqueta, lista in (("ERRORES", inf.errores), ("AVISOS", inf.avisos)):
        cnt = collections.Counter(x["regla"] for x in lista)
        print(f"{etiqueta}: {len(lista)}" + ("  (" + ", ".join(f"regla {r}: {n}" for r, n in sorted(cnt.items())) + ")" if lista else ""))
        limite = None if "--detalle" in sys.argv else 12
        for x in lista[:limite]:
            print(f"  [{x['regla']}] {x['donde']}: {x['mensaje']}")
        if limite and len(lista) > limite:
            print(f"  ... y {len(lista) - limite} más (usa --detalle)")
    if inf.info:
        print("INFORMACIÓN:")
        for x in inf.info:
            print("  " + x)
    if "--json" in sys.argv:
        ruta = sys.argv[sys.argv.index("--json") + 1]
        os.makedirs(os.path.dirname(os.path.abspath(ruta)), exist_ok=True)
        json.dump(dict(errores=inf.errores, avisos=inf.avisos, info=inf.info), open(ruta, "w"), ensure_ascii=False, indent=1)
    sys.exit(1 if inf.errores else 0)


if __name__ == "__main__":
    main()
