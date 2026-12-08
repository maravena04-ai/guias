"""ampliar_r30.py · Amplía los bancos para que toda guía cumpla la regla 30 (07-12-2026).

Regla 30 de docs/REGLAS_GUIAS.md: un mismo problema va a lo más 2 veces en una guía. Para que cualquier guía se
pueda armar así, cada temática necesita al menos 20 ejercicios y 10 preguntas de alternativas que quepan contando a
lo más 2 por grupo de casi clones (herramientas/web/forma.py). Esta fábrica agrega lo que falta con plantillas
nuevas, cada una con una forma (redacción) propia y la respuesta calculada por código:

  herramientas/fabricas/ampliacion/r30/<contenido sin guiones>.py   (por ejemplo r30/b7_alg_expr.py para 7B-ALG-EXPR)

Cada módulo define PLANTILLAS = {número de subtema: {"ej": [funciones], "sm": [funciones]}}. Una plantilla recibe un
generador aleatorio (random.Random) y devuelve:
  ejercicio: dict(instruccion, enunciado, solucion, dificultad, actividad, habilidad)
  pregunta:  dict(enunciado, correcta, distractores=[(texto, error)×3], resolucion, dificultad, habilidad)
o None si con esos números no sirve (se prueba con otros). De cada plantilla se usan a lo más dos versiones (otros
números, la misma forma), y solo hasta llegar a la meta de la temática: lo que ya hay no se toca.

Lo agregado lleva "origen": "regla30", revision.estado "pendiente" y verificado true. Al volver a correr, se rehace
solo lo de origen regla30 y se conserva la revisión del docente de lo que vuelve a salir igual.

Uso (desde la raíz):  python3 herramientas/fabricas/ampliacion/ampliar_r30.py [CONTENIDO ...]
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
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path[:0] = [AQUI, os.path.join(AQUI, "r30"), os.path.join(RAIZ, "herramientas"), os.path.join(RAIZ, "herramientas", "web")]
from forma import MAX_POR_GRUPO, grupo  # noqa: E402
from latex import catalogo_completo  # noqa: E402

ORIGEN = "regla30"
META_EJ, META_SM = 20, 10
HAB = ("Resolver problemas", "Representar", "Modelar", "Argumentar")


_UNO = re.compile(r"(?<![\d.,{}\w\\])1(?=[a-z](?![a-z]))")


def _limpia_mat(t):
    """Dentro de cada fórmula $...$: coeficiente 1 implícito (1x → x, -1x → -x, (1x → (x)."""
    if not isinstance(t, str):
        return t
    partes = t.split("$")
    for k in range(1, len(partes), 2):
        partes[k] = _UNO.sub("", partes[k])
    return "$".join(partes)


def limpia(x):
    """Arreglos de escritura que valen para todas las plantillas."""
    if not x:
        return x
    for k in ("enunciado", "solucion", "resolucion", "correcta"):
        if k in x:
            x[k] = _limpia_mat(x[k])
    if "distractores" in x:
        x["distractores"] = [(_limpia_mat(d), e) for d, e in x["distractores"]]
        if len({x["correcta"]} | {d for d, _ in x["distractores"]}) < 4:
            return None
    return x


def modulo_de(cod):
    n, e, c = cod.split("-")
    return f"{'b' if n.endswith('B') else 'm'}{n[0]}_{e.lower()}_{c.lower()}"


def vivo(r):
    return (r.get("revision") or {}).get("estado") != "rechazado"


def escribir(ruta, d):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)


class Banco:
    def __init__(self, c):
        self.c, self.cod = c, c["id"]
        self.dir = os.path.join(RAIZ, c["carpeta"])
        self.ej = json.load(open(os.path.join(self.dir, "ejercicios.json"), encoding="utf-8"))
        self.it = json.load(open(os.path.join(self.dir, "items.json"), encoding="utf-8"))
        self.prev = {r["id"]: r for r in self.ej["ejercicios"] + self.it["items"] if r.get("origen") == ORIGEN}
        self.ej["ejercicios"] = [r for r in self.ej["ejercicios"] if r.get("origen") != ORIGEN]
        self.it["items"] = [r for r in self.it["items"] if r.get("origen") != ORIGEN]
        self.nuevos_ej, self.nuevos_it = [], []
        self.textos = {r["enunciado"] for r in self.ej["ejercicios"] + self.it["items"]}
        self.n = {p: max([int(m.group(1)) for r in self.ej["ejercicios"] + self.it["items"]
                          if (m := re.search(rf"-{p}(\d+)$", r["id"]))] or [0]) for p in ("E", "SM")}

    def seccion(self, sub):
        for s in self.ej["banco"]["secciones"]:
            if s.get("subtema") == sub:
                return s["n"]
        n = max(s["n"] for s in self.ej["banco"]["secciones"]) + 1
        nom = next(s["nombre"] for s in self.c["subtemas"] if s["id"] == sub)
        self.ej["banco"]["secciones"].append({"n": n, "titulo": nom, "instruccion": "", "columnas": 1, "columnas_solucion": 1,
                                              "nota": "", "subtema": sub, "actividad": "practica"})
        return n

    def conteo(self, sub, tipo):
        if tipo == "ej":
            regs = [r for r in self.ej["ejercicios"] + self.nuevos_ej if r["subtema"] == sub and vivo(r)]
        else:
            regs = [r for r in self.it["items"] + self.nuevos_it if r["subtema"] == sub and vivo(r)
                    and r["tipo"] == "seleccion_multiple"]
        g = {}
        for r in regs:
            k = grupo(self.cod, r)
            g[k] = g.get(k, 0) + 1
        return g

    def conservar(self, r):
        """Si el registro ya existía igual (mismo id y textos), conserva su revisión."""
        p = self.prev.get(r["id"])
        if p and all(p.get(k) == r.get(k) for k in ("enunciado", "solucion", "alternativas", "clave")):
            for k in ("revision", "habilidad_revision", "habilidad_verificada"):
                if k in p:
                    r[k] = p[k]
        return r

    def ejercicio(self, sub, x):
        assert x["dificultad"] in "BMA" and x["habilidad"] in HAB, x
        assert x["instruccion"].strip().endswith((".", "?", ":")), x["instruccion"]
        self.n["E"] += 1
        r = {"id": f"{self.cod}-E{self.n['E']:03d}", "subtema": sub, "actividad": x.get("actividad", "practica"),
             "dificultad": x["dificultad"], "instruccion": x["instruccion"], "instruccion_original": x["instruccion"],
             "enunciado": x["enunciado"], "solucion": x["solucion"], "verificado": True, "seccion": self.seccion(sub),
             "habilidad": x["habilidad"], "habilidad_verificada": False,
             "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": ORIGEN}
        self.nuevos_ej.append(self.conservar(r))
        return r

    def pregunta(self, sub, x, rng):
        assert x["dificultad"] in "BMA" and x["habilidad"] in HAB, x
        alts = [x["correcta"]] + [d for d, _ in x["distractores"]]
        assert len(set(alts)) == 4, f"alternativas repetidas: {alts}"
        assert len({e for _, e in x["distractores"]}) == 3, f"errores repetidos: {x['distractores']}"
        self.n["SM"] += 1
        orden = list(range(4))
        random.Random(f"{self.cod}-{self.n['SM']}").shuffle(orden)
        letras = "ABCD"
        alternativas = [alts[k] for k in orden]
        clave = letras[orden.index(0)]
        errores = {letras[orden.index(k + 1)]: x["distractores"][k][1] for k in range(3)}
        r = {"id": f"{self.cod}-SM{self.n['SM']:02d}", "subtema": sub, "tipo": "seleccion_multiple", "dificultad": x["dificultad"],
             "enunciado": x["enunciado"], "alternativas": alternativas, "clave": clave, "errores": errores,
             "resolucion_completa": x["resolucion"], "habilidad": x["habilidad"], "habilidad_verificada": False,
             "verificado": True, "revision": {"estado": "pendiente", "fecha": "", "obs": ""}, "origen": ORIGEN}
        self.nuevos_it.append(self.conservar(r))
        return r

    def llenar(self, sub, tipo, plantillas, meta):
        """Agrega versiones de las plantillas hasta que la temática llegue a la meta (o se acaben las plantillas)."""
        rng = random.Random(f"{ORIGEN}-{sub}-{tipo}")
        g = self.conteo(sub, tipo)
        cap = sum(min(MAX_POR_GRUPO, v) for v in g.values())
        # primera vuelta: una versión de cada plantilla; segunda vuelta: una segunda versión (otros números)
        hechos = {}
        for vuelta in range(1, MAX_POR_GRUPO + 1):
            for p in plantillas:
                if cap >= meta:
                    break
                if hechos.get(p, 0) >= vuelta:
                    continue
                for _ in range(60):
                    x = limpia(p(rng))
                    if not x:
                        continue
                    reg = {"subtema": sub, "enunciado": x["enunciado"], **({"seccion": self.seccion(sub), "instruccion": x["instruccion"]} if tipo == "ej" else {})}
                    k = grupo(self.cod, reg)
                    if g.get(k, 0) >= vuelta or x["enunciado"] in self.textos:
                        continue
                    self.textos.add(x["enunciado"])
                    (self.ejercicio(sub, x) if tipo == "ej" else self.pregunta(sub, x, rng))
                    g[k] = g.get(k, 0) + 1
                    hechos[p] = hechos.get(p, 0) + 1
                    cap += 1
                    break
        if cap < meta and os.environ.get("R30_DEBUG"):
            print(f"  {sub} {tipo}: {cap}/{meta}", {p.__name__: hechos.get(p, 0) for p in plantillas})
        return cap

    def guardar(self):
        self.ej["ejercicios"] += self.nuevos_ej
        self.it["items"] += self.nuevos_it
        escribir(os.path.join(self.dir, "ejercicios.json"), self.ej)
        escribir(os.path.join(self.dir, "items.json"), self.it)


def ampliar(c):
    try:
        mod = importlib.import_module(modulo_de(c["id"]))
    except ModuleNotFoundError as e:
        if e.name == modulo_de(c["id"]):
            return None
        raise
    b = Banco(c)
    cortas = []
    for s in c["subtemas"]:
        k = int(s["id"].rsplit("-", 1)[1])
        pl = mod.PLANTILLAS.get(k, {})
        ce = b.llenar(s["id"], "ej", pl.get("ej", []), META_EJ)
        cs = b.llenar(s["id"], "sm", pl.get("sm", []), META_SM)
        if ce < META_EJ or cs < META_SM:
            cortas.append(f"{s['id']} (ej {ce}, sm {cs})")
    b.guardar()
    # figuras -Z de plantillas que se probaron y no quedaron: se borran
    usadas = set(re.findall(r"\[\[fig:([A-Za-z0-9-]+)\]\]", json.dumps(b.nuevos_ej + b.nuevos_it, ensure_ascii=False)))
    for f in rutas.figuras(".tex", c["id"], f"{c['id']}-Z*"):
        k = os.path.basename(f)[:-4]
        if k not in usadas:
            os.remove(f)
            if os.path.exists(f[:-4] + ".svg"):
                os.remove(f[:-4] + ".svg")
    print(f"{c['id']}: +{len(b.nuevos_ej)} ejercicios, +{len(b.nuevos_it)} alternativas"
          + (f" · aún cortas: {', '.join(cortas)}" if cortas else ""))
    return b


if __name__ == "__main__":
    os.environ["R30_ESCRIBIR"] = "1"
    pedidos = set(sys.argv[1:])
    for c in catalogo_completo(RAIZ)["contenidos"]:
        if c.get("carpeta") and (not pedidos or c["id"] in pedidos):
            ampliar(c)
