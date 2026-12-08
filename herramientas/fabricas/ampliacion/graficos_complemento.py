"""graficos_complemento.py · Más preguntas de alternativas con figura (auditoría de figuras, 30-11-2026).

La auditoría de figuras encontró que, en las unidades de geometría, funciones y gráficos, menos del 40 % de las
preguntas de selección múltiple traían figura (en Datos y Azar, casi ninguna). Este script agrega preguntas nuevas
de «leer la figura», con datos al azar (semilla fija) y respuestas calculadas por código, hasta que cada contenido
tenga alrededor del 45 % de sus alternativas con figura (40 % en Datos y Azar, que partía de cero). No modifica ninguna pregunta existente, así que no toca lo
ya aprobado por el docente.

- Funciones (9 contenidos): reutiliza las plantillas de algebra_graficos.py con otra semilla.
- Datos y Azar y Geometría: plantillas propias en graficos_complemento_datos.py y graficos_complemento_geo.py.

Lo agregado lleva "origen": "graficos_complemento" y figuras <contenido>-Pnnn (no chocan con -F, -G, -H ni -FSM).
Es idempotente: al volver a ejecutarlo, primero quita lo que agregó y lo vuelve a generar igual.
Va después de todas las demás fábricas (en particular de algebra_graficos.py y datos_graficos_7b.py).

Uso (desde la raíz):
    python3 herramientas/fabricas/ampliacion/graficos_complemento.py              todos los contenidos
    python3 herramientas/fabricas/ampliacion/graficos_complemento.py 2M-ALG-INV   solo ese contenido
    python3 herramientas/fabricas/ampliacion/graficos_complemento.py --informe    solo muestra el % actual, sin escribir
Después: python3 herramientas/figuras_svg.py y python3 herramientas/validar.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import glob
import importlib
import json
import math
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]

ORIGEN = "graficos_complemento"
POSTERIORES = {"ampliacion_120"}  # orígenes de fábricas que corren después de esta
NO_CUENTAN = {"evaluaciones_docente", "equilibrio_geo"}  # preguntas del docente y de equilibrio_geo.py: no cuentan
META = 0.45          # parte de las alternativas con figura que se busca en cada contenido
ROM = ["I", "II", "III", "IV"]


# ------------------------------------------------------------------ registro de figuras -Pnnn
class RegP:
    """Figuras de este complemento: <contenido>-Pnnn (otra letra con «letra»). Solo borra sus propios archivos."""

    def __init__(self, cod, letra="P"):
        self.cod, self.letra, self.fuentes, self.ix = cod, letra, {}, {}

    def __call__(self, tz):
        k = self.ix.get(tz)
        if k is None:
            k = f"{self.cod}-{self.letra}{len(self.fuentes) + 1:03d}"
            self.fuentes[k] = tz
            self.ix[tz] = k
        return f"[[fig:{k}]]"

    def escribir(self, usados=None):
        """Reescribe las figuras de este registro. usados: códigos que quedaron en alguna pregunta (las figuras de
        los candidatos descartados no se escriben)."""
        d = rutas.dir_figuras(self.cod, crear=True)
        pat = re.compile(re.escape(self.cod) + "-" + self.letra + r"\d{3}\.(tex|svg)$")
        for f in os.listdir(d):
            if pat.match(f):
                os.remove(os.path.join(d, f))
        for k, v in self.fuentes.items():
            if usados is not None and k not in usados:
                continue
            try:  # regla 45: un rótulo de punto no tapa un número del eje
                from arreglar_rotulos import arreglar as _sin_tapar
                v = _sin_tapar(v)
            except ImportError:
                pass
            with open(os.path.join(d, k + ".tex"), "w", encoding="utf-8") as fh:
                fh.write("\\begin{center}" + v + "\\end{center}\n")
        return len(self.fuentes)


# ------------------------------------------------------------------ utilidades
def tiene_figura(it):
    t = (it.get("enunciado") or "") + (it.get("complemento") or "") + " ".join(it.get("alternativas") or [])
    return "[[fig:" in t or "tikzpicture" in t


def carpeta_de(cod):
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        try:
            cat = json.load(open(f, encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
        for c in cat.get("contenidos", []) if isinstance(cat, dict) else []:
            if c.get("id") == cod:
                return c["carpeta"], {s["id"]: k for k, s in enumerate(c.get("subtemas", []))}
    raise KeyError(cod)


def cargar(carpeta, n):
    return json.load(open(os.path.join(RAIZ, carpeta, n), encoding="utf-8"))


def guardar(carpeta, n, d):
    with open(os.path.join(RAIZ, carpeta, n), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


FIG = re.compile(r"\[\[fig:([^\]]+)\]\]")


def firma(texto, F):
    """Texto con cada marca de figura reemplazada por la fuente TikZ de la figura: dos preguntas son la misma solo
    si coinciden el texto y el dibujo (muchas plantillas tienen el mismo enunciado y cambian solo la gráfica)."""
    def fuente(m):
        k = m.group(1)
        if F is not None and k in F.fuentes:
            return F.fuentes[k]
        ruta = rutas.figura(k, ".tex")
        return open(ruta, encoding="utf-8").read() if os.path.exists(ruta) else k
    return FIG.sub(lambda m: fuente(m).replace("\\begin{center}", "").replace("\\end{center}", "").strip(), texto)


def faltan(base_sm, meta=META):
    """Cuántas preguntas con figura hay que agregar para llegar a la meta."""
    s, f = len(base_sm), sum(map(tiene_figura, base_sm))
    return max(0, math.ceil((meta * s - f) / (1 - meta)))


def armar_paneles(g, r, F, letra, paneles):
    """Alternativas I a IV: el gráfico correcto va en la posición de la clave (igual que algebra_graficos.py)."""
    pe = g["paneles"]
    pos = "ABCD".index(letra)
    otros = r.sample(range(1, 4), 3)
    idx = otros[:pos] + [0] + otros[pos:]
    fig = F(paneles([pe[t][0] for t in idx]))
    g["enun"] = f"{g['enun']}\\\\{fig}"
    g["errs"] = {"ABCD"[p]: pe[idx[p]][1] for p in range(4) if p != pos}


# ------------------------------------------------------------------ fuentes de plantillas
def plantillas_algebra():
    """{contenido: ([plantillas], función paneles)} desde algebra_graficos.py."""
    import alg_graficos as A
    import algebra_graficos as AG
    return {cod: ([g for g, _ in c["sm"]], A.paneles, META) for cod, c in AG.CONTENIDOS.items()}


def plantillas_extra():
    out = {}
    for m in ("graficos_complemento_datos", "graficos_complemento_geo"):
        try:
            mod = importlib.import_module(m)
        except ModuleNotFoundError as e:
            if e.name == m:
                continue
            raise
        meta = getattr(mod, "META", META)
        out.update({k: (g, p, meta) for k, (g, p) in mod.PLANTILLAS.items()})
    return out


# ------------------------------------------------------------------ armado de un contenido
def armar(cod, gens, paneles, meta=META, informe=False, origen=ORIGEN, letra="P", total=None, semilla="complemento"):
    """Agrega preguntas de las plantillas gens. Con total, completa hasta esa cantidad de alternativas (ampliación);
    si no, hasta que la parte con figura llegue a meta."""
    carpeta, orden = carpeta_de(cod)
    di = cargar(carpeta, "items.json")
    # lo que agregan las fábricas posteriores (ampliacion_120.py) no cuenta aquí y se conserva tal cual
    posteriores = [i for i in di["items"] if i.get("origen") in POSTERIORES and origen not in POSTERIORES]
    base = [i for i in di["items"] if i.get("origen") != origen and i not in posteriores]
    # la revisión del docente se conserva si la pregunta vuelve a salir igual (mismo id, enunciado, alternativas y clave)
    previas = {i["id"]: i for i in di["items"] if i.get("origen") == origen}
    base_sm = [i for i in base if i["tipo"] == "seleccion_multiple" and i.get("origen") not in NO_CUENTAN]
    n = max(0, total - len(base_sm)) if total else faltan(base_sm, meta)
    antes = sum(map(tiene_figura, base_sm)) / len(base_sm)
    if informe:
        return cod, len(base_sm), antes, n
    r = random.Random(f"{semilla}-{cod}")
    F = RegP(cod, letra)
    vistos = {firma(i["enunciado"], None) + "|" + "|".join(sorted(i.get("alternativas", []))) for i in base
              if i.get("origen") not in NO_CUENTAN}
    huellas = set()
    nuevos = []
    activos = list(gens)
    fallas = {g: 0 for g in gens}
    k = 0
    while len(nuevos) < n and activos:
        gen = activos[k % len(activos)]
        k += 1
        g = gen(r, F)
        h = g and g.get("huella", g["enun"])
        limpio = g and (firma(g["enun"], F) + "|" + "|".join(sorted([g["c"]] + [a for a, _ in g["d"]]))
                        + ("|" + h if g.get("romanos") else ""))
        if not g or h in huellas or limpio in vistos:
            fallas[gen] += 1
            if fallas[gen] >= 80:  # la plantilla ya no da preguntas distintas: sale de la rotación
                activos.remove(gen)
            continue
        fallas[gen] = 0
        huellas.add(h)
        vistos.add(limpio)
        g["_plantilla"] = gen.__name__
        nuevos.append(g)
    if len(nuevos) < n:
        print(f"  aviso: {cod} solo admite {len(nuevos)} preguntas nuevas distintas de las {n} buscadas")
    nsm = max([int(mm.group(1)) for i in base if i.get("origen") not in NO_CUENTAN
               and (mm := re.search(r"-SM(\d+)$", i["id"]))] or [0])
    assert nsm + len(nuevos) <= 999, "los ids SM tienen a lo más tres dígitos"
    nuevos.sort(key=lambda g: (orden.get(f"{cod}-{g['sub']}", 99), "BMA".index(g["dif"])))
    usadas = {L: sum(1 for i in base_sm if i["clave"] == L) for L in "ABCD"}
    out = []
    for j, g in enumerate(nuevos):
        menor = min(usadas.values())
        clave = r.choice([L for L in "ABCD" if usadas[L] == menor])
        usadas[clave] += 1
        if g.get("romanos"):
            armar_paneles(g, r, F, clave, g.get("paneles_fn") or paneles)
            alts, errs = ROM[:], g["errs"]
        else:
            pos = "ABCD".index(clave)
            alts = [a for a, _ in g["d"]]
            es = [e for _, e in g["d"]]
            alts.insert(pos, g["c"])
            es.insert(pos, None)
            errs = {"ABCD"[i]: e for i, e in enumerate(es) if e}
        assert len(set(alts)) == 4, (cod, g["enun"][:60])
        out.append({"id": f"{cod}-SM{nsm + j + 1:02d}", "subtema": f"{cod}-{g['sub']}", "tipo": "seleccion_multiple",
                    "dificultad": g["dif"], "enunciado": g["enun"], "alternativas": alts, "clave": clave,
                    "errores": errs, "habilidad": g["hab"], "habilidad_verificada": False, "verificado": True,
                    "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": origen, "plantilla": g["_plantilla"]})
    for i in out:
        antes_i = previas.get(i["id"])
        if antes_i and all(antes_i.get(c) == i[c] for c in ("enunciado", "alternativas", "clave")):
            i["revision"] = antes_i["revision"]
    assert total or all(tiene_figura(i) for i in out)
    tipos = {"seleccion_multiple": 0, "verdadero_falso": 1, "terminos_pareados": 2}
    todos = base + out + posteriores
    pos = {i["id"]: k for k, i in enumerate(todos)}
    todos.sort(key=lambda i: (tipos.get(i["tipo"], 9), orden.get(i["subtema"], 99), "BMA".index(i.get("dificultad", "M")),
                              i.get("origen") == origen, pos[i["id"]]))
    di["items"] = todos
    guardar(carpeta, "items.json", di)
    F.escribir({k for i in out for k in FIG.findall(i["enunciado"] + " ".join(i["alternativas"]))})
    sm = [i for i in todos if i["tipo"] == "seleccion_multiple"]
    return cod, len(sm), sum(map(tiene_figura, sm)) / len(sm), len(out)


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    informe = "--informe" in sys.argv
    todas = {**plantillas_algebra(), **plantillas_extra()}
    for cod, (gens, paneles, meta) in todas.items():
        if solo and cod not in solo:
            continue
        c, s, p, n = armar(cod, gens, paneles, meta, informe)
        print(f"{c:14} {s:3} alternativas · {p:4.0%} con figura · {'faltan' if informe else 'agregadas'} {n}")


if __name__ == "__main__":
    main()
