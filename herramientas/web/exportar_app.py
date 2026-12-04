"""exportar_app.py · Exporta Álgebra y Números al formato de la aplicación web (etapa 1).

Por cada eje escribe salida/app/<eje>.json con el catálogo, la teoría, los ejercicios y los ítems:
- todo el texto en HTML con fórmulas \\( \\) y \\[ \\] para KaTeX (herramientas/web/tex_web.py);
- cada ejercicio con su instrucción, su tipo de corrección y, si es automática, la respuesta legible por la máquina
  (herramientas/web/respuesta.py);
- los ítems con alternativas, clave y el error que produce cada distractor.
Además escribe salida/app/formulas.json (todas las fórmulas, para revisar con revisar_katex.js) y
salida/app/resumen.json. Los contenidos no cambian: la fuente sigue siendo el LaTeX de contenido/.

Uso (desde la raíz):  python3 herramientas/web/exportar_app.py
                      node herramientas/web/revisar_katex.js salida/app/formulas.json <node_modules con katex>"""
import collections
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from respuesta import analizar_completo as analizar  # noqa: E402
from tex_web import formula_web, formulas, restos, texto_web  # noqa: E402
from errores import CATALOGO, clasificar  # noqa: E402
from forma import forma, grupo  # noqa: E402
from estimar import estimar, secciones_de  # noqa: E402

RUTA_PISTAS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "curriculo", "app")


def _lista(x):
    """Las lecturas de fórmulas son una lista de líneas naturales (se acepta texto suelto)."""
    return [x] if isinstance(x, str) else list(x)


def _json_o_vacio(nombre):
    ruta = os.path.join(RUTA_PISTAS, nombre)
    return json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else {}


RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
EJES = ("algebra", "numeros", "geometria", "datos")
VERSION = 3
PISTAS, ASIGNACION = {}, {}


def _cargar(c, nombre):
    ruta = os.path.join(RAIZ, c["carpeta"], nombre)
    return json.load(open(ruta, encoding="utf-8")) if os.path.exists(ruta) else None


def exportar_eje(eje, F, R):
    cat = json.load(open(os.path.join(RAIZ, "curriculo", f"{eje}.json"), encoding="utf-8"))
    out = {"version": VERSION, "eje": eje, "nombre": cat["nombre"], "contenidos": []}

    def T(h, donde):
        for f, disp in formulas(h):
            F.append({"id": donde, "f": f, "d": disp})
        for r in restos(h):
            R[r].append(donde)
        return h

    def tw(t, donde):
        return T(texto_web(t), donde) if t else ""

    def fw(t, donde):
        return T(formula_web(t), donde) if t else ""

    for c in cat["contenidos"]:
        teo, ej, it = _cargar(c, "teoria.json"), _cargar(c, "ejercicios.json"), _cargar(c, "items.json")
        cont = {k: c.get(k) for k in ("id", "nivel", "titulo", "oa_numero", "oa_resumen", "prerrequisitos", "continua_en")}
        cont["oa"] = tw(c.get("oa_oficial", ""), c["id"])
        cont["subtemas"] = [{"id": s["id"], "nombre": tw(s["nombre"], s["id"])} for s in c["subtemas"]]
        cont["teoria"] = []
        for b in (teo or {}).get("bloques", []):
            d = b["subtema"]
            bl = {"subtema": d, "titulo": tw(b["titulo"], d), "tipo": b.get("tipo", "concepto"),
                  "explicacion": tw(b.get("explicacion", ""), d)}
            for k in ("definicion", "recordemos"):
                if b.get(k):
                    bl[k] = fw(b[k], d)
                if b.get(k + "_concepto"):
                    bl[k + "_concepto"] = tw(b[k + "_concepto"], d)
                if b.get(k + "_lectura"):
                    bl[k + "_lectura"] = [tw(x, d) for x in _lista(b[k + "_lectura"])]
            if b.get("recuadro"):
                bl["recuadro"] = {"titulo": tw(b["recuadro"].get("titulo", ""), d), "contenido": fw(b["recuadro"]["contenido"], d)}
                if b["recuadro"].get("concepto"):
                    bl["recuadro"]["concepto"] = tw(b["recuadro"]["concepto"], d)
                if b["recuadro"].get("lectura"):
                    bl["recuadro"]["lectura"] = [tw(x, d) for x in _lista(b["recuadro"]["lectura"])]
            for k in ("importante", "observacion"):
                if b.get(k):
                    bl[k] = [tw(x, d) for x in (b[k] if isinstance(b[k], list) else [b[k]])]
            if b.get("ilustracion"):
                bl["ilustracion"] = tw(b["ilustracion"], d)
            bl["ejemplos"] = []
            for e in b.get("ejemplos", []):
                x = {"enunciado": tw(e.get("enunciado", ""), d)}
                if e.get("pasos"):
                    x["pasos"] = [tw(p, d) for p in e["pasos"]]
                elif e.get("resolucion"):
                    x["resolucion"] = tw(e["resolucion"], d)
                bl["ejemplos"].append(x)
            cont["teoria"].append(bl)
        cont["ejercicios"] = []
        cont["secciones"] = []
        for s in (ej or {}).get("banco", {}).get("secciones", []):
            clave = f"{c['id']}-S{s['n']:02d}"
            sec = {"id": clave, "titulo": tw(s["titulo"], clave), "instruccion": tw(s.get("instruccion", ""), clave)}
            pi = PISTAS.get(clave)
            if pi:
                sec["pistas"] = [{"tipo": p["tipo"], "html": tw(p["tex"], clave)} for p in pi["pistas"]]
                sec["pistas_aprobadas"] = pi.get("aprobada", False)
            cont["secciones"].append(sec)
        instr = secciones_de(ej or {})
        for e in (ej or {}).get("ejercicios", []):
            a = analizar(e)
            est = estimar(e, instr.get(e["seccion"], ""), f"{c['id']}-S{e['seccion']:02d}")
            x = {"id": e["id"], "subtema": e["subtema"], "dificultad": e["dificultad"], "actividad": e.get("actividad"),
                 "instruccion": tw(e.get("instruccion", ""), e["id"]), "enunciado": tw(e["enunciado"], e["id"]),
                 "solucion": tw(e["solucion"], e["id"]), "correccion": a["correccion"], "verificado": e.get("verificado", False),
                 "familia": f"{c['id']}-S{e['seccion']:02d}", "forma": forma(e["enunciado"]),
                 "grupo": grupo(c["id"], e), "minutos": est["minutos"], "espacio": est["espacio"],
                 "habilidad": e.get("habilidad")}
            if a["respuesta"]:
                x["respuesta"] = a["respuesta"]
            else:
                x["motivo_pauta"] = a["motivo"]
            cont["ejercicios"].append(x)
        cont["items"] = []
        for i in (it or {}).get("items", []):
            if i.get("revision", {}).get("estado") == "rechazado":
                continue  # rechazado por el docente: no va a la app ni a los juegos
            x = {"id": i["id"], "subtema": i["subtema"], "tipo": i["tipo"], "dificultad": i["dificultad"],
                 "enunciado": tw(i["enunciado"] + ("\\\\" + i["complemento"] if i.get("complemento") else ""), i["id"]),
                 "verificado": i.get("verificado", False)}
            if i["tipo"] == "seleccion_multiple":
                x["alternativas"] = [tw(alt, i["id"]) for alt in i["alternativas"]]
                x["clave"] = i["clave"]
                x["errores"] = {k: tw(v, i["id"]) for k, v in i.get("errores", {}).items()}
                x["errores_codigo"] = {k: ASIGNACION.get(f"{i['id']}:{k}") or clasificar(v, c["id"])
                                       for k, v in i.get("errores", {}).items()}
            else:
                for k, v in i.items():
                    if k not in x and k not in ("enunciado",):
                        x[k] = v
            cont["items"].append(x)
        out["contenidos"].append(cont)
    return out


def main():
    dest = os.path.join(RAIZ, "salida", "app")
    os.makedirs(dest, exist_ok=True)
    F, R, resumen = [], collections.defaultdict(list), {}
    global PISTAS, ASIGNACION
    PISTAS, ASIGNACION = _json_o_vacio("pistas.json"), _json_o_vacio("errores_asignacion.json")
    for eje in EJES:
        d = exportar_eje(eje, F, R)
        json.dump(d, open(os.path.join(dest, f"{eje}.json"), "w", encoding="utf-8"), ensure_ascii=False)
        ej = [e for c in d["contenidos"] for e in c["ejercicios"]]
        tipos = collections.Counter(p["tipo"] for e in ej if e.get("respuesta") for p in e["respuesta"]["partes"])
        resumen[eje] = {"contenidos": len(d["contenidos"]), "ejercicios": len(ej),
                        "automaticos": sum(e["correccion"] == "automatica" for e in ej),
                        "con_pauta": sum(e["correccion"] == "con_pauta" for e in ej),
                        "motivos_pauta": dict(collections.Counter(e.get("motivo_pauta") for e in ej if e["correccion"] == "con_pauta")),
                        "tipos_respuesta": dict(tipos.most_common()),
                        "items": sum(len(c["items"]) for c in d["contenidos"]),
                        "bloques_teoria": sum(len(c["teoria"]) for c in d["contenidos"])}
    resumen["latex_fuera_de_formula"] = {k: {"n": len(v), "ejemplos": v[:5]} for k, v in sorted(R.items(), key=lambda x: -len(x[1]))}
    resumen["formulas"] = len(F)
    apr = os.path.join(RAIZ, "curriculo", "app", "aprobacion_etapa2.json")
    ok = {k[4:] for k, d in (json.load(open(apr, encoding="utf-8"))["decisiones"].items() if os.path.exists(apr) else [])
          if k.startswith("ERR-") and d["estado"] == "aprobada"}
    cat = {k: {"grupo": v["grupo"], "nombre": v["nombre"], "mensaje": texto_web(v["mensaje"]), "aprobado": k in ok}
           for k, v in CATALOGO.items()}
    for k, v in cat.items():
        for f, d in formulas(v["mensaje"]):
            F.append({"id": k, "f": f, "d": d})
    json.dump(cat, open(os.path.join(dest, "errores.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump(F, open(os.path.join(dest, "formulas.json"), "w", encoding="utf-8"), ensure_ascii=False)
    json.dump(resumen, open(os.path.join(dest, "resumen.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(resumen, ensure_ascii=False, indent=1)[:3000])


if __name__ == "__main__":
    main()
