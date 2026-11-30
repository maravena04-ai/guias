"""Aplica las decisiones del menú «Aprobación de Números» (curriculo/aprobaciones/numeros.json).

- Tarjeta <contenido>-CAT aprobada  -> oa_verificado: true en curriculo/numeros.json.
- Tarjeta <contenido>-Snn aprobada  -> verificado: true en los ejercicios guardados en la decisión; si la instrucción
                                       se editó, se reemplaza la de la sección.
- Tarjeta IT-<subtema> aprobada     -> verificado: true en los ítems guardados en la decisión.
Solo agrega aprobaciones: no quita verificado: true a lo que ya estaba aprobado antes de este menú.
También sirve para el menú de secciones completadas (los dos ejes): se le pasa la ruta del archivo de decisiones.
Uso (desde la raíz):  python3 herramientas/aprobacion/aplicar_aprobacion_numeros.py [curriculo/aprobaciones/<archivo>.json]"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OK = {"aprobada", "editada"}


def main():
    arg = [a for a in sys.argv[1:] if a.endswith(".json")]
    ruta_dec = arg[0] if arg else os.path.join(RAIZ, "curriculo", "aprobaciones", "numeros.json")
    dec = json.load(open(ruta_dec, encoding="utf-8"))["decisiones"]
    ok = {k: d for k, d in dec.items() if d["estado"] in OK}
    ej_ok = {i for k, d in ok.items() if not k.startswith("IT-") for i in d["ejercicios"]}
    it_ok = {i for k, d in ok.items() if k.startswith("IT-") for i in d["ejercicios"]}
    n = {"oa": 0, "ej": 0, "it": 0, "instr": 0}
    for eje in ("numeros", "algebra"):
        aplicar_eje(eje, ok, ej_ok, it_ok, n)
    print(f"OA verificados ahora: {n['oa']} · ejercicios: {n['ej']} · ítems: {n['it']} · instrucciones editadas: {n['instr']}")


def aplicar_eje(eje, ok, ej_ok, it_ok, n):
    ruta_cat = os.path.join(RAIZ, "curriculo", f"{eje}.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    oa0 = n["oa"]
    for c in cat["contenidos"]:
        if f"{c['id']}-CAT" in ok and not c.get("oa_verificado"):
            c["oa_verificado"] = True
            n["oa"] += 1
        ruta = os.path.join(RAIZ, c["carpeta"], "ejercicios.json")
        doc = json.load(open(ruta, encoding="utf-8"))
        for s in doc["banco"]["secciones"]:
            d = ok.get(f"{c['id']}-S{s['n']:02d}")
            if d and d["estado"] == "editada" and d["instruccion"] and d["instruccion"] != s["instruccion"]:
                s["instruccion"] = d["instruccion"]
                n["instr"] += 1
        for e in doc["ejercicios"]:
            if e["id"] in ej_ok and not e["verificado"]:
                e["verificado"] = True
                n["ej"] += 1
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
        ruta_i = os.path.join(RAIZ, c["carpeta"], "items.json")
        di = json.load(open(ruta_i, encoding="utf-8"))
        for i in di["items"]:
            if i["id"] in it_ok and not i.get("verificado"):
                i["verificado"] = True
                n["it"] += 1
        with open(ruta_i, "w", encoding="utf-8") as f:
            json.dump(di, f, ensure_ascii=False, indent=1)
    if n["oa"] != oa0:
        with open(ruta_cat, "w", encoding="utf-8") as f:
            json.dump(cat, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
    import huellas  # congela lo recién aprobado (regla 13)
    huellas.main()
