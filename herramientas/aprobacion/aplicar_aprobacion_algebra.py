"""Aplica las decisiones del menú de aprobación de Álgebra (curriculo/aprobaciones/algebra.json).

- Tarjeta de catálogo aprobada  -> oa_verificado: true en curriculo/algebra.json.
- Sección aprobada              -> verificado: true en todos sus ejercicios (los ids guardados en la decisión)
                                   y, si la instrucción se editó, se reemplaza la de la sección.
- Sección "rehacer"             -> queda con verificado: false (hay que corregir el modelo y volver a aprobar).
- Ítems (curriculo/aprobaciones/algebra_items.json, una decisión por subtema) -> verificado: true en los ítems
  de los subtemas aprobados.

Es idempotente. Hay que correrlo después de las fábricas y de algebra_ampliacion.py, porque ellas escriben
verificado: false. Uso (desde la raíz):  python3 herramientas/aprobacion/aplicar_aprobacion_algebra.py"""
import json
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def main():
    dec = json.load(open(os.path.join(RAIZ, "curriculo", "aprobaciones", "algebra.json"), encoding="utf-8"))["decisiones"]
    ok = {"aprobada", "editada"}
    ruta_it = os.path.join(RAIZ, "curriculo", "aprobaciones", "algebra_items.json")
    items_ok = set()
    if os.path.exists(ruta_it):
        for d in json.load(open(ruta_it, encoding="utf-8"))["decisiones"].values():
            if d["estado"] in ok:
                items_ok.update(d["items"])
    n_it = 0
    ruta_cat = os.path.join(RAIZ, "curriculo", "algebra.json")
    cat = json.load(open(ruta_cat, encoding="utf-8"))
    n_oa = n_ej = n_sec = n_instr = 0
    for c in cat["contenidos"]:
        d = dec.get(f"{c['id']}-CAT")
        c["oa_verificado"] = bool(d and d["estado"] in ok)
        n_oa += c["oa_verificado"]
        ruta = os.path.join(RAIZ, c["carpeta"], "ejercicios.json")
        doc = json.load(open(ruta, encoding="utf-8"))
        aprobados = set()
        for s in doc["banco"]["secciones"]:
            d = dec.get(f"{c['id']}-S{s['n']:02d}")
            if not d or d["estado"] not in ok:
                continue
            n_sec += 1
            aprobados.update(d["ejercicios"])
            if d["estado"] == "editada" and d["instruccion"] and d["instruccion"] != s["instruccion"]:
                s["instruccion"] = d["instruccion"]
                n_instr += 1
        for e in doc["ejercicios"]:
            e["verificado"] = e["id"] in aprobados
            n_ej += e["verificado"]
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
        ruta_i = os.path.join(RAIZ, c["carpeta"], "items.json")
        di = json.load(open(ruta_i, encoding="utf-8"))
        for i in di["items"]:
            i["verificado"] = i["id"] in items_ok
            n_it += i["verificado"]
        with open(ruta_i, "w", encoding="utf-8") as f:
            json.dump(di, f, ensure_ascii=False, indent=1)
    with open(ruta_cat, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
    print(f"OA verificados: {n_oa}/{len(cat['contenidos'])} · secciones aprobadas: {n_sec} · "
          f"ejercicios verificados: {n_ej} · ítems verificados: {n_it} · instrucciones editadas: {n_instr}")


if __name__ == "__main__":
    main()
    import huellas  # congela lo recién aprobado (regla 13)
    huellas.main()
