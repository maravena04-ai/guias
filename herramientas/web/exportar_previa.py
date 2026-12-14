"""exportar_previa.py · Datos de la vista previa real del generador web (web/prototipo/previa/).

La vista previa arma la guía en el navegador con las preguntas reales del banco. Para eso necesita, por contenido,
los ítems, los ejercicios, la teoría y las figuras (SVG) que esos textos citan. Este script los escribe comprimidos,
uno por contenido (previa/<contenido>.json), y deja junto a ellos KaTeX (fórmulas) con sus fuentes incrustadas.
Es material generado: no va a Git (ver .gitignore) y se vuelve a crear con este script.

Uso (desde la raíz):  python3 herramientas/web/exportar_previa.py
Requiere KaTeX en /opt/npm-tools/node_modules/katex (o la ruta de la variable KATEX).
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import base64
import glob
import gzip
import json
import os
import re
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DEST = os.path.join(RAIZ, "web", "prototipo", "previa")
KATEX = os.environ.get("KATEX", "/opt/npm-tools/node_modules/katex/dist")
sys.path[:0] = [os.path.join(RAIZ, "herramientas"), os.path.join(RAIZ, "herramientas", "web")]
import latex as L  # noqa: E402
from estimar import estimar, secciones_de  # noqa: E402
import ilustraciones  # noqa: E402
from forma import grupo  # noqa: E402

import armar_guia as A  # noqa: E402  (las mismas reglas de repetición que el PDF: 35 y 38)
import editorial as E  # noqa: E402  (recuadros repetidos: R17)
import secuencia as S  # noqa: E402  (orden académico: regla 42)

FIG = re.compile(r"\[\[fig:([A-Za-z0-9-]+)\]\]")
NOMBRES = A.nombres_subtemas()


def reglas(cod, regs):
    """Datos para que la vista previa aplique las reglas del PDF a cada pregunta:
    x  = 1 si repite un ejemplo resuelto o la actividad de construcción de su contenido (reglas 35 y 38);
    k  = conceptos que usa su enunciado (regla 42); fn y fw = números y palabras de su firma (regla 38)."""
    c, t, e, i = A.contenido(cod)
    teo = {b["subtema"]: b for b in t["bloques"]}
    amp = os.path.join(RAIZ, c["carpeta"], "teoria_ampliada.json")
    if os.path.exists(amp):
        for a in L.cargar(amp)["bloques"]:
            if a["subtema"] in teo:
                teo[a["subtema"]] = dict(teo[a["subtema"]], _amp=a)
    for sub, g in A.GR.cargar(os.path.join(RAIZ, c["carpeta"])).items():
        if sub in teo:
            teo[sub] = dict(teo[sub], _graf=g)
    quedan, _ = A.sin_ejemplos(regs, A.firmas_ejemplos(teo), A.textos_ejemplos(teo), True)
    ok = {r["id"] for r in quedan}
    for r in regs:
        if r["id"] not in ok:
            r["x"] = 1
        k = sorted(S._usados(r))
        if k:
            r["k"] = k
        fx = sorted(A.expresiones(r.get("enunciado", "")))
        fh = sorted(A.figuras_propias(r.get("enunciado", "") + " " + " ".join(r.get("alternativas") or [])))
        if fx:
            r["fx"] = fx
        if fh:
            r["fh"] = fh
        fn, fw = A.firma(r.get("enunciado", ""))
        if fn:
            r["fn"] = list(fn)
        if fw:
            r["fw"] = sorted(fw)


def temas(cod):
    """Qué conceptos enseña cada temática del contenido (sin los que el estudiante ya trae de niveles anteriores)."""
    c = A.contenido(cod)[0]
    con = S.conocidas_antes(cod[:2], NOMBRES) - S.SIEMPRE
    subs = [s for s in NOMBRES if s.rsplit("-", 1)[0] == cod]  # orden del catálogo (no el del código)
    ens = {}
    for s in subs:
        k = (S.raices(NOMBRES[s]) - con) | {x for x, (_, pn) in S._SENALES.items() if re.search(pn, S._sin_tilde(NOMBRES[s]))}
        if k:
            ens[s] = sorted(k)
    nombrados = set().union(*map(set, ens.values())) if ens else set()
    return {"orden": subs, "ens": ens, "tit": sorted(S.raices(c.get("titulo", "")) - con - nombrados)}

CAMPOS_ITEM = ("id", "subtema", "tipo", "dificultad", "enunciado", "alternativas", "clave", "valor", "justificacion",
               "columna_a", "columna_b", "pares", "habilidad", "errores")
CAMPOS_EJ = ("id", "subtema", "actividad", "dificultad", "instruccion", "instruccion_original", "enunciado", "solucion",
             "figura", "ayuda", "seccion", "prioridad", "requiere", "habilidad")
CAMPOS_TEO = ("subtema", "titulo", "explicacion", "definicion", "definicion_lectura", "definicion_concepto", "recordemos",
              "recordemos_lectura", "recordemos_concepto",
              "recuadro", "importante", "observacion", "ejemplos", "ilustracion", "repaso", "ampliacion")
# teoría ampliada: la misma que usa el PDF de la teórico-práctica (editorial.py), para que la vista previa web muestre
# la misma explicación, las fórmulas con su lectura, los pasos y los ejemplos resueltos paso a paso
CAMPOS_TEOA = ("subtema", "explicacion", "lista", "definiciones", "recordemos", "importante", "pasos", "pasos_titulo",
               "ejemplos", "error_frecuente", "consejo")


def con_complemento(i):
    """El complemento (fórmula o figura bajo el enunciado) va dentro del enunciado en la web: sin él, preguntas como
    «El valor de la expresión es:» quedaban sin la expresión."""
    return dict(i, enunciado=i["enunciado"] + "\\\\" + i["complemento"]) if i.get("complemento") else i


def recorta(d, campos):
    return {k: d[k] for k in campos if d.get(k) not in (None, "", [])}


def svg_limpio(t):
    t = re.sub(r"<\?xml[^>]*>\s*", "", t)
    return re.sub(r">\s+<", "><", t).strip()


def altos(e, ej, cod):
    """Alto de la cuadrícula de respuesta, el mismo que usa el PDF (latex.alto_respuesta): [suficiente y optimizado
    en dos columnas, suficiente y optimizado a todo el ancho]. "recta" o "grafico" si se dibuja eso."""
    instr = secciones_de(ej)
    x = dict(e, _esp=estimar(e, instr.get(e.get("seccion"), ""), f"{cod}-S{e.get('seccion', 0):02d}")["espacio"])
    r = []
    for ancho in (0.5, 1.0):
        for modo in ("suficiente", "optimizado"):
            L.MODO_ESPACIO = modo
            r.append(L.alto_respuesta(x, ancho))
    L.MODO_ESPACIO = "suficiente"
    return r


def main():
    os.makedirs(DEST, exist_ok=True)
    total, nfig = 0, 0
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = os.path.dirname(f)
        its = json.load(open(f, encoding="utf-8"))
        cod = its["contenido"]
        # g: grupo de casi clones; la vista previa no pone más de 2 del mismo grupo en una guía (regla 30)
        datos = {"c": cod, "items": [dict(recorta(con_complemento(i), CAMPOS_ITEM), g=grupo(cod, i)) for i in its["items"]
                                     if i.get("revision", {}).get("estado") != "rechazado"]}
        datos["temas"] = temas(cod)
        if os.path.exists(os.path.join(d, "ejercicios.json")):
            ej = json.load(open(os.path.join(d, "ejercicios.json"), encoding="utf-8"))
            datos["ej"] = [dict(recorta(e, CAMPOS_EJ), _a=altos(e, ej, cod), g=grupo(cod, e)) for e in ej["ejercicios"]
                           if e.get("revision", {}).get("estado") != "rechazado"]  # lo rechazado no sale en la vista previa
            datos["ej"] = A.unificar_instrucciones(datos["ej"])  # sin dos instrucciones casi iguales seguidas
        if os.path.exists(os.path.join(d, "teoria.json")):
            te = json.load(open(os.path.join(d, "teoria.json"), encoding="utf-8"))
            datos["teo"] = [recorta(b, CAMPOS_TEO) for b in te["bloques"]]
        if os.path.exists(os.path.join(d, "teoria_ampliada.json")):
            ta = json.load(open(os.path.join(d, "teoria_ampliada.json"), encoding="utf-8"))
            datos["teoA"] = [recorta(b, CAMPOS_TEOA) for b in ta["bloques"]]
            for b in datos["teoA"]:  # «$=36$» suelto va en la línea del paso anterior, como en el PDF
                for e in b.get("ejemplos", []):
                    if e.get("pasos"):
                        e["pasos"] = E.unir_pasos(e["pasos"])
            con_defs = {b["subtema"] for b in ta["bloques"] if b.get("definiciones")}
            # como en el PDF: el «En resumen» del bloque base no va si hay definiciones o si es redundante
            for b, b0 in zip(datos.get("teo", []), te["bloques"] if os.path.exists(os.path.join(d, "teoria.json")) else []):
                if b.get("definicion") and (b["subtema"] in con_defs or L.definicion_redundante(b0)):
                    b.pop("definicion", None)
                    b.pop("definicion_lectura", None)
                    b.pop("definicion_concepto", None)
            # como en el PDF (editorial.py, R17 y R02): sin el recuadro que repite una definición o los pasos
            amp = {a["subtema"]: a for a in ta["bloques"]}
            for b in datos.get("teo", []):
                rec, a = b.get("recuadro"), amp.get(b["subtema"], {})
                defs = a.get("definiciones", [])
                if rec and (("paso" in rec.get("titulo", "").lower() and a.get("pasos"))
                            or any(E._misma_caja(rec.get("titulo"), rec.get("contenido"), x["titulo"], x["contenido"]) for x in defs)):
                    b.pop("recuadro")
        reglas(cod, datos["items"] + datos.get("ej", []))
        # ilustraciones con varios dibujos: un cuadro por dibujo, con su rótulo (ver ilustraciones.py)
        svg = {}
        cods = [m for b in datos.get("teo", []) for m in FIG.findall(b.get("ilustracion", ""))]
        cuadros = ilustraciones.preparar(cods)
        for b in datos.get("teo", []):
            m = FIG.findall(b.get("ilustracion", ""))
            if len(m) == 1 and m[0] in cuadros and b["ilustracion"].strip() == f"[[fig:{m[0]}]]":
                b["ilus"] = []
                for q in cuadros[m[0]]:
                    t = ilustraciones.svg(q["_k"])
                    if t:
                        svg[q["c"]] = svg_limpio(t)
                        b["ilus"].append({"c": q["c"], "p": q["p"]})
                if len(b["ilus"]) < 2:
                    del b["ilus"]
        texto = json.dumps(datos, ensure_ascii=False)
        for k in sorted(set(FIG.findall(texto))):
            ruta = rutas.figura(k, ".svg")
            if os.path.exists(ruta):
                svg[k] = svg_limpio(open(ruta, encoding="utf-8").read())
        datos["svg"] = svg
        nfig += len(svg)
        # comprimido y en base64 dentro de un .json (el servidor de artefactos solo sirve tipos de texto conocidos)
        b = gzip.compress(json.dumps(datos, ensure_ascii=False, separators=(",", ":")).encode(), 9, mtime=0)
        texto = json.dumps({"gz": base64.b64encode(b).decode()})
        open(os.path.join(DEST, cod + ".json"), "w", encoding="utf-8").write(texto)
        total += len(texto)
    # KaTeX: el script tal cual y la hoja de estilo con las fuentes woff2 incrustadas (la página no puede cargarlas)
    open(os.path.join(DEST, "katex.min.js"), "w", encoding="utf-8").write(open(os.path.join(KATEX, "katex.min.js"), encoding="utf-8").read())
    css = open(os.path.join(KATEX, "katex.min.css"), encoding="utf-8").read()

    def fuente(m):
        ruta = os.path.join(KATEX, m.group(1))
        return "url(data:font/woff2;base64," + base64.b64encode(open(ruta, "rb").read()).decode() + ") format(\"woff2\")"
    css = re.sub(r"url\((fonts/[^)]+\.woff2)\) format\(\"woff2\"\)", fuente, css)
    css = re.sub(r",\s*url\(fonts/[^)]+\.(woff|ttf)\) format\(\"(woff|truetype)\"\)", "", css)
    open(os.path.join(DEST, "katex.css"), "w", encoding="utf-8").write(css)
    print(f"{len(glob.glob(os.path.join(DEST, '*.json')))} contenidos, {nfig} figuras, {total / 1e6:.1f} MB comprimidos")


if __name__ == "__main__":
    main()
