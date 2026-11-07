"""Escribe docs/PROPUESTA_7B.md (tablas de la propuesta de catálogo y mapeo de 7°) a partir de los datos."""
import collections
import json

cat = json.load(open("curriculo/numeros.json"))
mapeo = json.load(open("herramientas/migracion/mapeo_7B.json"))
out = []
w = out.append
for c in cat["contenidos"]:
    if c.get("estado") != "migrado":
        continue
    d = c["carpeta"]
    teo = json.load(open(f"{d}/teoria.json"))
    ej = json.load(open(f"{d}/ejercicios.json"))
    it = json.load(open(f"{d}/items.json"))
    w(f"\n## {c['id']} · {c['titulo']}\n")
    w(f"Antes: `{c['id_v06']}`, {len(cat and c['subtemas'])} subtemas en la ficha. Fase {c['fase']}, línea {c['linea']}." +
      (" Contenido de nivelación." if c.get("nivelacion") else ""))
    w("\n| Código | Subtema | Ejemplos | Ejercicios B/M/A | Ítems SM/VF/TP |\n|---|---|---|---|---|")
    for s in c["subtemas"]:
        b = [x for x in teo["bloques"] if x["subtema"] == s["id"]]
        e = collections.Counter(x["dificultad"] for x in ej["ejercicios"] if x["subtema"] == s["id"])
        i = collections.Counter(x["tipo"] for x in it["items"] if x["subtema"] == s["id"])
        w(f"| {s['id']} | {s['nombre']} | {sum(len(x['ejemplos']) for x in b)} | {e['B']}/{e['M']}/{e['A']} | "
          f"{i['seleccion_multiple']}/{i['verdadero_falso']}/{i['terminos_pareados']} |")
    if ej["banco"]:
        w("\n**Secciones del banco → subtema y actividad**\n\n| Sección | Ejercicios | Subtema | Actividad |\n|---|---|---|---|")
        nombres = {s["id"]: s["nombre"] for s in c["subtemas"]}
        for s in ej["banco"]["secciones"]:
            es = [x for x in ej["ejercicios"] if x["seccion"] == s["n"]]
            subs = collections.Counter(x["subtema"] for x in es)
            acts = collections.Counter(x["actividad"] for x in es)
            sub_txt = "; ".join(f"{k[-2:]} {nombres[k]} ({n})" if len(subs) > 1 else f"{k[-2:]} {nombres[k]}" for k, n in subs.most_common())
            act_txt = ", ".join(f"{k} ({n})" if len(acts) > 1 else k for k, n in acts.most_common())
            w(f"| {s['n']}. {s['titulo']} | {len(es)} | {sub_txt} | {act_txt} |")
open("docs/PROPUESTA_7B_tablas.md", "w").write("# Propuesta 7° básico · tablas generadas desde los datos\n" + "\n".join(out) + "\n")
print("ok")
