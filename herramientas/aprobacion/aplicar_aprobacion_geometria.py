"""Aplica las decisiones del menú «Aprobación de Geometría» (curriculo/aprobaciones/geometria.json).

El archivo se obtiene descargando la colección "decisiones" del artifact del menú (una entrada por tarjeta, con
tipo, estado, instruccion, comentario y los ids que la tarjeta mostraba en "ejercicios").
- Tarjeta catalogo  (<contenido>-CAT) aprobada -> oa_verificado: true en curriculo/geometria.json.
- Tarjeta seccion   (<contenido>-Snn) aprobada o editada -> verificado: true en sus ejercicios; si la instrucción
                                                           se editó, se reemplaza la de la sección.
- Tarjeta items     (<subtema>-I) aprobada -> verificado: true en sus ítems.
- Tarjeta teoria    (<subtema>-T): la teoría no lleva verificado; solo se cuenta.
- Estado "rehacer": no se aprueba nada y se lista con su comentario, para corregir la fábrica y volver a aprobar.
Solo agrega aprobaciones (no quita verificado: true). Es idempotente; se corre después de las fábricas, porque ellas
escriben verificado: false, y al final congela lo aprobado con huellas.py (regla 13).
Uso (desde la raíz):  python3 herramientas/aprobacion/aplicar_aprobacion_geometria.py [curriculo/aprobaciones/<archivo>.json]"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OK = {"aprobada", "editada"}


def guardar(ruta, doc):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    arg = [a for a in sys.argv[1:] if a.endswith(".json")]
    ruta_dec = arg[0] if arg else os.path.join(RAIZ, "curriculo", "aprobaciones", "geometria.json")
    dec = json.load(open(ruta_dec, encoding="utf-8"))["decisiones"]
    ok = {k: d for k, d in dec.items() if d.get("estado") in OK}
    tipo = lambda k, d: d.get("tipo") or ("catalogo" if k.endswith("-CAT") else "items" if k.endswith("-I") else "teoria" if k.endswith("-T") else "seccion")  # noqa: E731
    ej_ok = {i for k, d in ok.items() if tipo(k, d) == "seccion" for i in d.get("ejercicios", [])}
    it_ok = {i for k, d in ok.items() if tipo(k, d) == "items" for i in d.get("ejercicios", [])}
    n = {"oa": 0, "ej": 0, "it": 0, "instr": 0, "teoria": sum(tipo(k, d) == "teoria" for k, d in ok.items())}

    ruta_cat = os.path.join(RAIZ, "curriculo", "geometria.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    for c in cat["contenidos"]:
        if c.get("estado") != "migrado":
            continue
        if f"{c['id']}-CAT" in ok and not c.get("oa_verificado"):
            c["oa_verificado"] = True
            n["oa"] += 1
        ruta = os.path.join(RAIZ, c["carpeta"], "ejercicios.json")
        doc = json.load(open(ruta, encoding="utf-8"))
        for s in doc["banco"]["secciones"]:
            d = ok.get(f"{c['id']}-S{s['n']:02d}")
            if d and d["estado"] == "editada" and d.get("instruccion") and d["instruccion"] != s["instruccion"]:
                s["instruccion"] = d["instruccion"]
                n["instr"] += 1
        for e in doc["ejercicios"]:
            if e["id"] in ej_ok and not e.get("verificado"):
                e["verificado"] = True
                n["ej"] += 1
        guardar(ruta, doc)
        ruta_i = os.path.join(RAIZ, c["carpeta"], "items.json")
        di = json.load(open(ruta_i, encoding="utf-8"))
        for i in di["items"]:
            if i["id"] in it_ok and not i.get("verificado"):
                i["verificado"] = True
                n["it"] += 1
        guardar(ruta_i, di)
    guardar(ruta_cat, cat)

    print(f"OA verificados ahora: {n['oa']} · ejercicios: {n['ej']} · ítems: {n['it']} · "
          f"instrucciones editadas: {n['instr']} · bloques de teoría aprobados: {n['teoria']}")
    rehacer = {k: d for k, d in dec.items() if d.get("estado") == "rehacer"}
    if rehacer:
        print(f"\nPor rehacer ({len(rehacer)}):")
        for k, d in sorted(rehacer.items()):
            print(f"  {k}: {d.get('comentario', '')}")


if __name__ == "__main__":
    main()
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import huellas  # congela lo recién aprobado (regla 13)
    huellas.main()
