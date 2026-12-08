"""diagnostico.py · Diagnóstico automático del banco completo (Plan Maestro, pilares 1–6).

Solo lee: no modifica contenido/ ni curriculo/. Mide lo que se puede medir sin revisión humana:
cobertura (contenido × subtema × dificultad × habilidad × actividad × formato), campos faltantes,
calidad estructural de los ítems (distractores, claves, justificaciones), repetición mecánica
(enunciados que solo cambian sus números) y señales técnicas LaTeX→JSON (delimitadores, figuras).

Uso (desde la raíz):
    python3 herramientas/diagnostico.py [--md docs/DIAGNOSTICO_BANCO.md] [--json salida/diagnostico.json]
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import argparse
import collections as C
import glob
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EJES = {"numeros": "Números", "algebra": "Álgebra", "geometria": "Geometría", "datos": "Datos y azar"}
NIVELES = ["7B", "8B", "1M", "2M", "3M", "4M"]
HABS = ["Resolver problemas", "Modelar", "Representar", "Argumentar"]
MEZCLA = {"B": 0.35, "M": 0.45, "A": 0.20}
TOL = 0.10
ERR_GENERICO = re.compile(r"^\s*(error( de cálculo)?|distractor|incorrect[oa]|otro|confunde)\s*\.?\s*$", re.I)
CAMPOS_FUTUROS_IT = ["resolucion_completa", "habilidad_secundaria", "errores_codigo", "oa", "uso"]
CAMPOS_FUTUROS_EJ = ["resolucion_completa", "habilidad_secundaria", "familia"]


def cargar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def plantilla(txt):
    """Enunciado sin números ni letras sueltas: dos ejercicios con la misma plantilla solo cambian sus datos."""
    t = re.sub(r"\\[a-zA-Z]+", "", txt or "")
    t = re.sub(r"\d+([.,]\d+)?", "#", t)
    t = re.sub(r"\$[^$]*\$", lambda m: re.sub(r"\b[a-zA-Z]\b", "x", m.group(0)), t)
    return re.sub(r"\s+", " ", t).strip().lower()


def problemas_latex(txt):
    """Señales de texto que puede perderse o romperse al pasar de LaTeX a JSON/app."""
    out = []
    if not isinstance(txt, str) or not txt:
        return out
    sin_esc = txt.replace(r"\$", "")
    if sin_esc.count("$") % 2:
        out.append("$ impar")
    prof = 0
    limpio = re.sub(r"\\\\", "", txt)  # quita \\ (salto de línea) antes de mirar \{ y \}
    limpio = limpio.replace(r"\{", "").replace(r"\}", "")
    for ch in limpio:
        if ch == "{":
            prof += 1
        elif ch == "}":
            prof -= 1
            if prof < 0:
                break
    if prof != 0:
        out.append("llaves desbalanceadas")
    if txt.count(r"\left") != txt.count(r"\right"):
        out.append(r"\left/\right")
    if "??" in txt or "TODO" in txt or "XXX" in txt:
        out.append("marca pendiente")
    return out


def textos(reg):
    for k, v in reg.items():
        if k in ("id", "subtema", "tipo", "dificultad", "actividad", "clave", "habilidad", "origen", "seccion"):
            continue
        if isinstance(v, str):
            yield k, v
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, str):
                    yield k, x
                elif isinstance(x, list):
                    for y in x:
                        if isinstance(y, str):
                            yield k, y
        elif isinstance(v, dict):
            for x in v.values():
                if isinstance(x, str):
                    yield k, x


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", default=os.path.join(RAIZ, "docs", "DIAGNOSTICO_BANCO.md"))
    ap.add_argument("--json", default=os.path.join(RAIZ, "salida", "diagnostico.json"))
    a = ap.parse_args()

    catalogo = {}
    for eje in EJES:
        p = os.path.join(RAIZ, "curriculo", f"{eje}.json")
        if os.path.exists(p):
            for c in cargar(p)["contenidos"]:
                c["_eje"] = eje
                catalogo[c["id"]] = c
    huellas = cargar(os.path.join(RAIZ, "curriculo", "huellas.json"))
    figs = {os.path.splitext(os.path.basename(f))[0] for f in rutas.figuras(".svg")}

    E, I = [], []
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json"))):
        eje = f.split(os.sep)[-4]
        d = cargar(f)
        for e in d["ejercicios"]:
            e["_eje"], e["_cont"] = eje, d["contenido"] if isinstance(d["contenido"], str) else d["contenido"].get("id")
            E.append(e)
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        eje = f.split(os.sep)[-4]
        d = cargar(f)
        for it in d["items"]:
            it["_eje"], it["_cont"] = eje, d["contenido"] if isinstance(d["contenido"], str) else d["contenido"].get("id")
            I.append(it)
    for r in E + I:
        if not r["_cont"] or not isinstance(r["_cont"], str):
            r["_cont"] = "-".join(r["id"].split("-")[:3])

    R = {"totales": {}, "por_eje": {}, "por_contenido": {}, "hallazgos": {}}
    H = R["hallazgos"]

    # ---------- 1. Totales y por eje ----------
    R["totales"] = {"ejercicios": len(E), "items": len(I), "contenidos": len({r["_cont"] for r in E + I}),
                    "tipos_item": dict(C.Counter(i["tipo"] for i in I))}
    for eje in EJES:
        e = [x for x in E if x["_eje"] == eje]
        i = [x for x in I if x["_eje"] == eje]
        R["por_eje"][eje] = {
            "contenidos": len({x["_cont"] for x in e + i}), "ejercicios": len(e), "items": len(i),
            "items_por_100_ej": round(100 * len(i) / max(1, len(e)), 1),
            "dif_ej": dict(C.Counter(x["dificultad"] for x in e)),
            "hab_ej": dict(C.Counter(x.get("habilidad") or "(sin)" for x in e)),
            "hab_it": dict(C.Counter(x.get("habilidad") or "(sin)" for x in i)),
            "act_ej": dict(C.Counter(x.get("actividad") for x in e)),
            "tipos_it": dict(C.Counter(x["tipo"] for x in i)),
            "verificado_ej": sum(1 for x in e if x.get("verificado")),
            "verificado_it": sum(1 for x in i if x.get("verificado")),
        }

    # ---------- 2. Por contenido y subtema ----------
    por_c = C.defaultdict(lambda: {"E": [], "I": []})
    for x in E:
        por_c[x["_cont"]]["E"].append(x)
    for x in I:
        por_c[x["_cont"]]["I"].append(x)
    mezcla_fuera, sub_sin_ej, sub_sin_it, sub_sin_dif, pocos_items, poca_div = [], [], [], [], [], []
    for cid in sorted(por_c, key=lambda c: (c.split("-")[1], NIVELES.index(c.split("-")[0]), c)):
        e, i = por_c[cid]["E"], por_c[cid]["I"]
        n = max(1, len(e))
        dif = C.Counter(x["dificultad"] for x in e)
        desv = {k: round(dif[k] / n - MEZCLA[k], 3) for k in MEZCLA}
        if any(abs(v) > TOL for v in desv.values()):
            mezcla_fuera.append((cid, {k: round(100 * dif[k] / n) for k in MEZCLA}))
        acts = C.Counter(x.get("actividad") for x in e)
        top_act = acts.most_common(1)[0] if acts else (None, 0)
        tpl = C.Counter(plantilla(x.get("enunciado", "")) for x in e)
        repetidos = sum(c for t, c in tpl.items() if c >= 5)
        subs_cat = [s["id"] for s in catalogo.get(cid, {}).get("subtemas", [])]
        ej_sub = C.Counter(x["subtema"] for x in e)
        it_sub = C.Counter(x["subtema"] for x in i)
        for s in subs_cat:
            if not ej_sub[s]:
                sub_sin_ej.append(s)
            if not it_sub[s]:
                sub_sin_it.append(s)
            falt = [d for d in "BMA" if not any(x["subtema"] == s and x["dificultad"] == d for x in e)]
            if ej_sub[s] and falt:
                sub_sin_dif.append((s, falt))
        if len(i) < 40:
            pocos_items.append((cid, len(i)))
        if len(acts) <= 3 or top_act[1] / n > 0.6:
            poca_div.append((cid, len(acts), top_act[0], round(100 * top_act[1] / n)))
        R["por_contenido"][cid] = {
            "titulo": catalogo.get(cid, {}).get("titulo", ""), "eje": cid.split("-")[1], "nivel": cid.split("-")[0],
            "subtemas_catalogo": len(subs_cat), "ejercicios": len(e), "items": len(i),
            "items_tipo": dict(C.Counter(x["tipo"] for x in i)),
            "dif_pct": {k: round(100 * dif[k] / n) for k in "BMA"},
            "hab_pct": {h: round(100 * sum(1 for x in e if x.get("habilidad") == h) / n) for h in HABS},
            "actividades_distintas": len(acts), "actividad_dominante": [top_act[0], round(100 * top_act[1] / n)],
            "plantillas_distintas": len(tpl), "en_plantillas_x5": repetidos,
            "pct_repeticion_mecanica": round(100 * repetidos / n),
            "verificado_pct": round(100 * sum(1 for x in e + i if x.get("verificado")) / max(1, len(e) + len(i))),
            "matriz": {s: {"B": sum(1 for x in e if x["subtema"] == s and x["dificultad"] == "B"),
                           "M": sum(1 for x in e if x["subtema"] == s and x["dificultad"] == "M"),
                           "A": sum(1 for x in e if x["subtema"] == s and x["dificultad"] == "A"),
                           "Eval": it_sub[s]} for s in subs_cat},
        }
    H["mezcla_fuera_de_tolerancia"] = mezcla_fuera
    H["subtemas_sin_ejercicios"] = sub_sin_ej
    H["subtemas_sin_items"] = sub_sin_it
    H["subtemas_sin_alguna_dificultad"] = sub_sin_dif
    H["contenidos_con_menos_de_40_items"] = pocos_items
    H["contenidos_poca_diversidad_actividad"] = poca_div

    # ---------- 3. Campos ----------
    H["ej_sin_habilidad"] = [x["id"] for x in E if not x.get("habilidad")]
    H["it_sin_habilidad"] = [x["id"] for x in I if not x.get("habilidad")]
    H["habilidad_verificada"] = {"ejercicios": sum(1 for x in E if x.get("habilidad_verificada")),
                                 "items": sum(1 for x in I if x.get("habilidad_verificada"))}
    H["ej_sin_solucion"] = [x["id"] for x in E if not str(x.get("solucion") or "").strip()]
    H["ej_A_solucion_corta"] = [x["id"] for x in E if x["dificultad"] == "A"
                                and x.get("actividad", "").startswith(("problema", "desafio"))
                                and len(re.sub(r"\s", "", str(x.get("solucion") or ""))) < 25]
    H["campos_futuros_ausentes"] = {
        "ejercicios": {k: sum(1 for x in E if k not in x) for k in CAMPOS_FUTUROS_EJ},
        "items": {k: sum(1 for x in I if k not in x) for k in CAMPOS_FUTUROS_IT}}
    H["no_verificado"] = {"ejercicios": [x["id"] for x in E if not x.get("verificado")],
                          "items": [x["id"] for x in I if not x.get("verificado")]}
    H["origen_ejercicios"] = dict(C.Counter(str(x.get("origen") or "(generador original)") for x in E))
    ver = [x["id"] for x in E + I if x.get("verificado")]
    H["verificado_sin_huella"] = [k for k in ver if k not in huellas]

    # ---------- 4. Ítems ----------
    sm = [x for x in I if x["tipo"] == "seleccion_multiple"]
    H["sm_claves"] = dict(C.Counter(x["clave"] for x in sm))
    H["sm_sin_instruccion"] = [x["id"] for x in sm if not re.search(
        r"[A-Za-zÁÉÍÓÚáéíóúñÑ]{2,}", re.sub(r"\\[a-zA-Z]+", "", re.sub(r"\$[^$]*\$", "", x.get("enunciado") or "")))]
    H["sm_alt_repetidas"] = [x["id"] for x in sm if len({str(a).strip() for a in x["alternativas"]}) < len(x["alternativas"])]
    H["sm_n_alt_distinto_4"] = [x["id"] for x in sm if len(x["alternativas"]) != 4]
    falta_err, gen_err, err_rep = [], [], []
    for x in sm:
        letras = [l for l in "ABCD"[:len(x["alternativas"])] if l != x["clave"]]
        er = x.get("errores") or {}
        if any(not str(er.get(l) or "").strip() for l in letras):
            falta_err.append(x["id"])
        if any(ERR_GENERICO.match(str(er.get(l) or "")) for l in letras):
            gen_err.append(x["id"])
        vals = [str(er.get(l) or "").strip().lower() for l in letras]
        if len(set(vals)) < len(vals):
            err_rep.append(x["id"])
    H["sm_distractor_sin_error"] = falta_err
    H["sm_error_generico"] = gen_err
    H["sm_errores_repetidos_en_item"] = err_rep
    # ¿La clave es reconocible por forma? (la alternativa correcta es la más larga y única en serlo)
    H["sm_clave_mas_larga"] = round(100 * sum(
        1 for x in sm if (lambda L: L["ABCD".index(x["clave"])] == max(L) and L.count(max(L)) == 1)(
            [len(str(a)) for a in x["alternativas"]])) / max(1, len(sm)))
    vf = [x for x in I if x["tipo"] == "verdadero_falso"]
    H["vf_valor"] = dict(C.Counter(str(x.get("valor")) for x in vf))
    H["vf_sin_justificacion"] = [x["id"] for x in vf if not str(x.get("justificacion") or "").strip()]
    tp = [x for x in I if x["tipo"] == "terminos_pareados"]
    H["tp_pares_incompletos"] = [x["id"] for x in tp if len(x.get("pares") or []) < len(x.get("columna_a") or [])]
    H["dif_items"] = dict(C.Counter(x["dificultad"] for x in I))
    H["hab_items_por_tipo"] = {t: dict(C.Counter(x.get("habilidad") for x in I if x["tipo"] == t))
                               for t in ("seleccion_multiple", "verdadero_falso", "terminos_pareados")}

    # ---------- 5. Técnica LaTeX → JSON ----------
    lat = C.Counter()
    ej_lat = []
    for x in E + I:
        malos = [(k, p) for k, t in textos(x) for p in problemas_latex(t)]
        if malos:
            ej_lat.append((x["id"], malos[0][0], malos[0][1]))
            for _, p in malos:
                lat[p] += 1
    H["latex_problemas"] = dict(lat)
    H["latex_ids"] = ej_lat
    fig_falt = []
    for x in E + I:
        for k, t in textos(x):
            for m in re.findall(r"\[\[fig:([A-Za-z0-9-]+)\]\]", t):
                if m not in figs:
                    fig_falt.append((x["id"], m))
        fg = x.get("figura") or []
        for m in ([fg] if isinstance(fg, str) else fg):
            if m not in figs:
                fig_falt.append((x["id"], m))
    H["figuras_faltantes"] = fig_falt
    # enunciados idénticos dentro del mismo contenido
    dup = C.Counter((x["_cont"], (x.get("instruccion") or "") + "|" + (x.get("enunciado") or "")) for x in E)
    H["ej_duplicados_exactos"] = sum(c - 1 for c in dup.values() if c > 1)

    os.makedirs(os.path.dirname(a.json), exist_ok=True)
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(R, f, ensure_ascii=False, indent=1)
    with open(a.md, "w", encoding="utf-8") as f:
        f.write(informe_md(R, E, I))
    print(f"Diagnóstico: {len(E)} ejercicios, {len(I)} ítems → {os.path.relpath(a.md, RAIZ)}, {os.path.relpath(a.json, RAIZ)}")


def pct(a, b):
    return f"{100 * a / max(1, b):.1f} %".replace(".", ",")


def mil(n):
    return f"{n:,}".replace(",", ".")


def informe_md(R, E, I):
    H, T = R["hallazgos"], R["totales"]
    L = []
    w = L.append
    w("# Diagnóstico automático del banco ModoPAESMate\n")
    w("_Generado por `herramientas/diagnostico.py` (solo lectura). Vuelve a generarse en cada lote; los números de este archivo "
      "corresponden al commit en que se generó._\n")
    w(f"**{mil(T['ejercicios'])} ejercicios · {mil(T['items'])} ítems · {T['contenidos']} contenidos · 4 ejes.** "
      f"Ítems: {mil(T['tipos_item'].get('seleccion_multiple', 0))} selección múltiple, "
      f"{T['tipos_item'].get('verdadero_falso', 0)} V/F, {T['tipos_item'].get('terminos_pareados', 0)} términos pareados.\n")

    w("## 1. Resumen de hallazgos\n")
    nE, nI = len(E), len(I)
    sm = T["tipos_item"].get("seleccion_multiple", 0)
    filas = [
        ("Ejercicios sin habilidad", len(H["ej_sin_habilidad"]), nE, "Números (origen «equilibrar»)" if H["ej_sin_habilidad"] else ""),
        ("Ítems sin habilidad", len(H["it_sin_habilidad"]), nI, "todos los ítems tienen una asignada"),
        ("Ejercicios con habilidad **verificada** por docente", H["habilidad_verificada"]["ejercicios"], nE, "asignación automática pendiente de revisar"),
        ("Ítems con habilidad **verificada** por docente", H["habilidad_verificada"]["items"], nI, ""),
        ("Ejercicios sin `verificado`", len(H["no_verificado"]["ejercicios"]), nE, "agregados a mano, pendientes de revisión"),
        ("Ítems sin `verificado`", len(H["no_verificado"]["items"]), nI, ""),
        ("Aprobados sin huella (no congelados)", len(H["verificado_sin_huella"]), nE + nI, "correr `huellas.py`"),
        ("Ítems sin `resolucion_completa`", H["campos_futuros_ausentes"]["items"]["resolucion_completa"], nI, "campo nuevo de la Especificación"),
        ("SM con distractor sin error escrito", len(H["sm_distractor_sin_error"]), sm, ""),
        ("SM con error genérico («error de cálculo»…)", len(H["sm_error_generico"]), sm, "no sirve para retroalimentar"),
        ("SM con dos distractores con el mismo error", len(H["sm_errores_repetidos_en_item"]), sm, ""),
        ("SM sin instrucción (enunciado = solo una expresión)", len(H["sm_sin_instruccion"]), sm, "redactar instrucción completa"),
        ("SM con alternativas repetidas", len(H["sm_alt_repetidas"]), sm, ""),
        ("V/F sin justificación", len(H["vf_sin_justificacion"]), T["tipos_item"].get("verdadero_falso", 0), ""),
        ("Ejercicios sin solución", len(H["ej_sin_solucion"]), nE, ""),
        ("Problemas nivel A con solución de < 25 caracteres", len(H["ej_A_solucion_corta"]), nE, "solo resultado, sin desarrollo"),
        ("Registros con señal LaTeX sospechosa", len(H["latex_ids"]), nE + nI, ", ".join(f"{k}: {v}" for k, v in H["latex_problemas"].items())),
        ("Figuras citadas que no existen", len(H["figuras_faltantes"]), nE + nI, ""),
        ("Ejercicios duplicados exactos (mismo contenido)", H["ej_duplicados_exactos"], nE, ""),
    ]
    w("| Indicador | Cantidad | % | Nota |\n|---|---:|---:|---|")
    for n, c, b, nota in filas:
        w(f"| {n} | {mil(c)} | {pct(c, b)} | {nota} |")
    claves = H["sm_claves"]
    w(f"\nClaves SM: " + ", ".join(f"{k} {v}" for k, v in sorted(claves.items())) +
      f". En el {H['sm_clave_mas_larga']} % de los SM la clave es la alternativa más larga (azar ≈ 25 %; por encima de 35 % es una pista).")
    w("V/F: " + ", ".join(f"{k} {v}" for k, v in H["vf_valor"].items()) + ".\n")

    w("## 2. Por eje\n")
    w("| Eje | Cont. | Ejercicios | Ítems | Ítems/100 ej. | B/M/A ej. | Res./Mod./Rep./Arg. ej. | Verificado ej. |\n|---|---:|---:|---:|---:|---|---|---:|")
    for eje, r in R["por_eje"].items():
        n = max(1, r["ejercicios"])
        dif = "/".join(f"{round(100 * r['dif_ej'].get(k, 0) / n)}" for k in "BMA")
        hab = "/".join(f"{round(100 * r['hab_ej'].get(h, 0) / n)}" for h in HABS)
        w(f"| {EJES[eje]} | {r['contenidos']} | {mil(r['ejercicios'])} | {mil(r['items'])} | {r['items_por_100_ej']} | {dif} | {hab} | {pct(r['verificado_ej'], n)} |")
    w("\nHabilidad de los ítems por formato:\n")
    for t, d in H["hab_items_por_tipo"].items():
        w(f"- {t}: " + ", ".join(f"{k} {v}" for k, v in d.items()))
    w("\nOrigen de los ejercicios: " + ", ".join(f"{k} {v}" for k, v in sorted(H["origen_ejercicios"].items(), key=lambda z: -z[1])) + ".\n")

    w("## 3. Cobertura curricular\n")
    w(f"- Subtemas del catálogo **sin ejercicios**: {len(H['subtemas_sin_ejercicios'])}" +
      (f" ({', '.join(H['subtemas_sin_ejercicios'][:15])}{'…' if len(H['subtemas_sin_ejercicios']) > 15 else ''})" if H['subtemas_sin_ejercicios'] else ""))
    w(f"- Subtemas **sin ítems evaluativos**: {len(H['subtemas_sin_items'])}" +
      (f" ({', '.join(H['subtemas_sin_items'][:20])}{'…' if len(H['subtemas_sin_items']) > 20 else ''})" if H['subtemas_sin_items'] else ""))
    w(f"- Subtemas a los que les falta algún nivel B/M/A: {len(H['subtemas_sin_alguna_dificultad'])}")
    w(f"- Contenidos con menos de 40 ítems: {len(H['contenidos_con_menos_de_40_items'])} — " +
      ", ".join(f"{c} ({n})" for c, n in sorted(H["contenidos_con_menos_de_40_items"], key=lambda z: z[1])))
    w(f"- Contenidos con la mezcla B/M/A fuera de 35/45/20 ± 10: {len(H['mezcla_fuera_de_tolerancia'])} — " +
      ", ".join(f"{c} ({d['B']}/{d['M']}/{d['A']})" for c, d in H["mezcla_fuera_de_tolerancia"]))
    w(f"- Contenidos con poca diversidad de actividades (≤ 3 tipos o una actividad > 60 %): {len(H['contenidos_poca_diversidad_actividad'])} — " +
      ", ".join(f"{c} ({a} {p} %)" for c, n, a, p in H["contenidos_poca_diversidad_actividad"]) + "\n")

    w("## 4. Tabla por contenido\n")
    w("Rep. = % de ejercicios que pertenecen a una plantilla usada 5 veces o más (mismo enunciado, solo cambian los números). "
      "Es una señal para revisar, no un error: la práctica de procedimientos necesita repetición.\n")
    w("| Contenido | Título | Subt. | Ej. | Ítems (SM/VF/TP) | B/M/A % | Res/Mod/Rep/Arg % | Act. | Rep. % | Verif. % |\n|---|---|---:|---:|---|---|---|---:|---:|---:|")
    for cid, c in R["por_contenido"].items():
        it = c["items_tipo"]
        w(f"| {cid} | {c['titulo'][:38]} | {c['subtemas_catalogo']} | {c['ejercicios']} | {c['items']} ({it.get('seleccion_multiple', 0)}/{it.get('verdadero_falso', 0)}/{it.get('terminos_pareados', 0)}) | "
          f"{c['dif_pct']['B']}/{c['dif_pct']['M']}/{c['dif_pct']['A']} | {'/'.join(str(c['hab_pct'][h]) for h in HABS)} | "
          f"{c['actividades_distintas']} | {c['pct_repeticion_mecanica']} | {c['verificado_pct']} |")
    w("\nLa matriz completa subtema × B/M/A × ítems de cada contenido está en `salida/diagnostico.json` (`por_contenido.<id>.matriz`).\n")

    w("## 5. Lo que este diagnóstico NO comprueba\n")
    w("- Que la respuesta sea matemáticamente correcta: eso lo garantizan los `assert` de los generadores (auditoría de generadores + muestra) "
      "y la revisión docente de lo escrito a mano (`verificado: false`).")
    w("- Que la habilidad o la dificultad asignadas sean las adecuadas: solo cuenta cuántas están confirmadas por un docente.")
    w("- Que el PDF y la app se vean bien: eso lo revisan `validar.py` (comandos LaTeX permitidos) y la vista previa.\n")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    main()
