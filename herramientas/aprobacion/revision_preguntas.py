"""revision_preguntas.py · Datos de la página «Revisión de preguntas» con todas las preguntas pendientes.

Arma, para la página de revisión del docente (artifact «Revisión de preguntas»), una tarjeta por cada pregunta de
items.json con revision.estado = "pendiente": enunciado, alternativas (o Verdadero/Falso, o los pares de términos
pareados), clave, error de cada distractor, figura, nota de corrección y origen. La página guarda cada decisión en
su colección "decisiones" (clave = id de la pregunta); aplicar_revision.py las pasa después al banco.

Orden: primero las preguntas de las evaluaciones del docente, luego el resto por nivel, contenido y subtema.

Uso (desde la raíz):  python3 herramientas/aprobacion/revision_preguntas.py
  -> salida/revision/plantillas.json y salida/revision/figuras/<contenido>.json (se publican junto a index.html del artifact)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import base64
import glob
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(RAIZ, "salida", "revision")
NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
EJE = {"NUM": "Números", "ALG": "Álgebra", "GEO": "Geometría", "EST": "Datos y azar"}
ORDEN_NIV = list(NIV)
FIG = re.compile(r"\[\[fig:([A-Za-z0-9-]+)\]\]")
ORIGEN = {"evaluaciones_docente": "Tu evaluación (importada)", "ampliacion_bancos": "Ampliación del banco",
          "generado": "Generada por plantilla", "graficos": "Preguntas con gráfico", "complemento": "Complemento",
          "ampliacion": "Ampliación", "equilibrio_geo": "Equilibrio de geometría", "figuras_40_60": "Figuras 40-60 %"}


def texto(t):
    """Texto para la página: los saltos de LaTeX fuera de las fórmulas pasan a \\newline (la página los convierte en
    salto de línea); dentro de $…$ (tablas, por ejemplo) se dejan tal cual para MathJax."""
    partes = re.split(r"(\$[^$]*\$)", t or "")
    for k in range(0, len(partes), 2):
        partes[k] = re.sub(r"\\\\(?![a-zA-Z])|\\par\b|\\newline", r"\\newline", partes[k])
    return re.sub(r"\s+", " ", "".join(partes)).strip()


def catalogo():
    nombres = {}
    for f in glob.glob(os.path.join(RAIZ, "curriculo", "*.json")):
        d = json.load(open(f, encoding="utf-8"))
        for c in d.get("contenidos", []) if isinstance(d, dict) else []:
            nombres[c["id"]] = c["titulo"]
            for s in c.get("subtemas", []):
                nombres[s["id"]] = s["nombre"]
    return nombres


def tarjeta(it, cod, nom):
    en = texto(it["enunciado"])
    figs = FIG.findall(en)
    en = FIG.sub(" ", en).strip()
    if it.get("complemento"):
        en += " \\newline " + texto(it["complemento"])
    t = it["tipo"]
    if t == "seleccion_multiple":
        alts, clave, err = [texto(a) for a in it["alternativas"]], it["clave"], it.get("errores") or {}
    elif t == "verdadero_falso":
        alts, clave = ["Verdadero", "Falso"], "A" if it.get("valor") else "B"
        err = {("B" if it.get("valor") else "A"): texto(it.get("justificacion", ""))}
    else:  # términos pareados: cada par en una línea, la «clave» es la lista completa
        a, b = it.get("columna_a", []), it.get("columna_b", [])
        pares = it.get("pares") or {}
        letra = lambda v: "abcdefghij".index(v) if isinstance(v, str) and v in "abcdefghij" else int(v) - 1  # noqa: E731
        alts = [f"{texto(x)} → {letra(pares[str(k + 1)]) + 1 and texto(b[letra(pares[str(k + 1)])])}"
                if str(k + 1) in pares else texto(x) for k, x in enumerate(a)]
        clave, err = "", {}
    o = it.get("origen")
    return {"k": it["id"], "cod": cod, "niv": NIV.get(cod[:2], cod[:2]), "eje": EJE.get(cod.split("-")[1], ""),
            "tema": nom.get(cod, cod), "sub": nom.get(it["subtema"], it["subtema"]), "dif": it.get("dificultad"),
            "hab": it.get("habilidad"), "en": en, "alts": alts, "clave": clave, "err": err,
            "fig": figs[0] if figs else None, "nota": texto(it.get("nota", "")), "n": 1,
            "doc": o == "evaluaciones_docente",
            "ej": it.get("fuente") or ORIGEN.get(o if isinstance(o, str) else "", "Banco base") + " · " + it["id"],
            "tipo": {"seleccion_multiple": "Alternativas", "verdadero_falso": "Verdadero o falso",
                     "terminos_pareados": "Términos pareados"}[t]}


def main():
    os.makedirs(DEST, exist_ok=True)
    nom = catalogo()
    tarjetas, figs = [], {}
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = json.load(open(f, encoding="utf-8"))
        for it in d["items"]:
            if it.get("revision", {}).get("estado") != "pendiente":
                continue
            c = tarjeta(it, d["contenido"], nom)
            tarjetas.append(c)
            if c["fig"] and c["fig"] not in figs:
                ruta = rutas.figura(c["fig"], ".svg")
                if os.path.exists(ruta):
                    figs[c["fig"]] = base64.b64encode(open(ruta, "rb").read()).decode()
    tarjetas.sort(key=lambda c: (not c["doc"], ORDEN_NIV.index(c["cod"][:2]), c["cod"], c["k"]))
    json.dump(tarjetas, open(os.path.join(DEST, "plantillas.json"), "w", encoding="utf-8"), ensure_ascii=False,
              separators=(",", ":"))
    # figuras: un archivo por contenido (la página carga solo las del contenido que se está revisando)
    os.makedirs(os.path.join(DEST, "figuras"), exist_ok=True)
    por_cont = {}
    for c in tarjetas:
        if c["fig"] in figs:
            por_cont.setdefault(c["cod"], {})[c["fig"]] = figs[c["fig"]]
    for cod, fs in por_cont.items():
        json.dump(fs, open(os.path.join(DEST, "figuras", cod + ".json"), "w", encoding="utf-8"), separators=(",", ":"))
    print(f"{len(tarjetas)} preguntas pendientes ({sum(c['doc'] for c in tarjetas)} de tus evaluaciones), "
          f"{len(figs)} figuras -> salida/revision/")


if __name__ == "__main__":
    main()
