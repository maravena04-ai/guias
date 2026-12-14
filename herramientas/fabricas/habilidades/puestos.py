"""Completa los puestos de la instrucción maestra (13-12-2026, sección 2) en cada temática de un nivel.

Cada temática de la teórico-práctica lleva: análisis de error, justificar, modelación y desafío. Si el banco de
ejercicios de una temática no tiene alguno, se arma desde los ítems ya verificados de esa misma temática:
- análisis de error: una pregunta de alternativas con su distractor y el error que lo explica;
- justificar: una afirmación de verdadero o falso, con su justificación;
- modelación y desafío: una pregunta de alternativas en contexto (o de dificultad alta), sin alternativas.
La respuesta viene del ítem verificado, el origen es «puestos» y la revisión queda pendiente para el docente.

Uso (desde la raíz): python3 herramientas/fabricas/habilidades/puestos.py 7B
"""
import glob
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
J = re.compile(r"justific|explica|verdadero o falso|¿es (siempre )?(cierto|posible|correcto)|¿tiene razón|decide si|¿por qué|argumenta|contraejemplo", re.I)
CTX = re.compile(r"\b(compr|pag|cuesta|\$\d|tiene|kg|km|litros?|metros|cm|personas|estudiantes|curso|tienda|precio|días|horas)", re.I)
NOMBRES = ["Tomás", "Josefa", "Benjamín", "Antonia", "Vicente", "Martina", "Matías", "Florencia", "Agustín", "Isidora"]


def _t(x):
    return (x.get("instruccion") or "") + " " + x["enunciado"]


# mismos criterios que la vista previa (PV_PUESTOS en generador_plantilla.html)
PUESTOS = {
    "error": lambda x: x["actividad"] == "detecta_el_error",
    "justificar": lambda x: x["actividad"] != "detecta_el_error" and (x.get("habilidad") == "Argumentar" or bool(J.search(_t(x)))),
    "modelacion": lambda x: x["actividad"] == "problema_rutinario" or x.get("habilidad") == "Modelar"
    or (len(x["enunciado"]) > 90 and bool(CTX.search(x["enunciado"]))),
    "desafio": lambda x: x["actividad"] in ("desafio", "problema_no_rutinario")
    or (x["dificultad"] == "A" and x.get("habilidad") in ("Argumentar", "Modelar", "Resolver problemas") and len(x["enunciado"]) > 70),
}


SIN_OPC = re.compile(r"cu[aá]l(es)? de (las|los|estas|estos|ellas|ellos)|siguientes|alternativa|opci[oó]n", re.I)


def _vigente(x):
    return x.get("revision", {}).get("estado") != "rechazado"


def _respuesta(i):
    sol = i.get("resolucion_completa") or ""
    clave = i["alternativas"]["ABCD".index(i["clave"])]
    return (sol + " " if sol else "") + "Respuesta: \\ro{" + clave.rstrip(".") + "}."


def _nuevo(base, sub, actividad, dificultad, habilidad, instr, enun, sol, origen_item):
    return dict(base, subtema=sub, actividad=actividad, dificultad=dificultad, instruccion=instr, instruccion_original=instr,
                enunciado=enun, solucion=sol, verificado=True, habilidad=habilidad, habilidad_verificada=False,
                revision={"estado": "pendiente", "fecha": "", "obs": f"Desde el ítem {origen_item}."}, origen="puestos")


def completar(carpeta):
    fe, fi = os.path.join(carpeta, "ejercicios.json"), os.path.join(carpeta, "items.json")
    if not (os.path.exists(fe) and os.path.exists(fi)):
        return 0
    raw = open(fe, encoding="utf-8").read()
    d = json.loads(raw)
    E = d["ejercicios"]
    its = [i for i in json.load(open(fi, encoding="utf-8"))["items"] if _vigente(i)]
    usados = {x.get("revision", {}).get("obs", "") for x in E}
    pref = E[0]["id"].rsplit("-E", 1)[0]
    n = max(int(x["id"].rsplit("-E", 1)[1]) for x in E)
    nuevos = 0
    for k, sub in enumerate(sorted({x["subtema"] for x in E})):
        ej = [x for x in E if x["subtema"] == sub and _vigente(x)]
        base = {c: v for c, v in ej[0].items() if c in ("seccion",)}
        it = [i for i in its if i["subtema"] == sub and f"Desde el ítem {i['id']}." not in usados]
        sm = [i for i in it if i["tipo"] == "seleccion_multiple" and not SIN_OPC.search(i["enunciado"]) and not i["enunciado"].rstrip().endswith(":")]
        hechos = []
        for p, ok in PUESTOS.items():
            if any(ok(x) for x in ej):
                continue
            nombre = NOMBRES[(k + len(hechos)) % len(NOMBRES)]
            x = None
            if p == "error":
                c = next((i for i in sm if i.get("errores") and i["id"] not in hechos), None)
                if c:
                    L = sorted(c["errores"])[0]
                    x = _nuevo(base, sub, "detecta_el_error", "M", "Argumentar",
                               "Explica por qué el razonamiento del estudiante es incorrecto y escribe la respuesta correcta.",
                               f"{c['enunciado']}\\\\{nombre} respondió {c['alternativas']['ABCD'.index(L)]}. Su razonamiento fue: «{c['errores'][L]}».",
                               f"El razonamiento es incorrecto: {c['errores'][L]}. " + _respuesta(c), c["id"])
            elif p == "justificar":
                c = next((i for i in it if i["tipo"] == "verdadero_falso" and i["id"] not in hechos), None)
                if c:
                    v = "Verdadera" if c.get("valor") in (True, "V", "verdadero") else "Falsa"
                    x = _nuevo(base, sub, "practica", "M", "Argumentar",
                               "Decide si la afirmación es verdadera o falsa. Justifica con un cálculo, una explicación o un contraejemplo.",
                               f"«{c['enunciado'].rstrip('.')}».", f"\\ro{{{v}}}. {c.get('justificacion', '')}".strip(), c["id"])
            elif p == "modelacion":
                c = next((i for i in sm if CTX.search(i["enunciado"]) and len(i["enunciado"]) > 60 and i["id"] not in hechos), None)
                if c:
                    x = _nuevo(base, sub, "problema_rutinario", "M", "Modelar",
                               "Resuelve el problema y responde con una oración completa.", c["enunciado"], _respuesta(c), c["id"])
            elif p == "desafio":
                c = next((i for i in sm if i["dificultad"] == "A" and i["id"] not in hechos), None) or \
                    next((i for i in sm if i["dificultad"] == "M" and i["id"] not in hechos), None)
                if c:
                    x = _nuevo(base, sub, "desafio", "A", "Resolver problemas",
                               "Desafío: resuelve, explica tu estrategia y comprueba tu respuesta.", c["enunciado"], _respuesta(c), c["id"])
            if x:
                n += 1
                x["id"] = f"{pref}-E{n:03d}"
                E.append(x)
                hechos.append(c["id"])
                nuevos += 1
    if nuevos:
        ind = 1 if raw.startswith('{\n "') else 2
        open(fe, "w", encoding="utf-8").write(json.dumps(d, ensure_ascii=False, indent=ind) + "\n")
    return nuevos


if __name__ == "__main__":
    nivel = sys.argv[1] if len(sys.argv) > 1 else "7B"
    tot = 0
    for c in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", nivel, "*"))):
        k = completar(c)
        if k:
            print(os.path.relpath(c, RAIZ), k)
        tot += k
    print("ejercicios nuevos:", tot)
