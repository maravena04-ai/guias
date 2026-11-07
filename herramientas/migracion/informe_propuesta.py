"""Escribe docs/PROPUESTA_<NIVEL>_tablas.md (catálogo y mapeo propuestos de un nivel) a partir de los datos.
Uso: python3 herramientas/migracion/informe_propuesta.py 7B [8B 1M 2M 3M 4M]"""
import collections
import json
import sys

NOMBRE = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
for nivel in sys.argv[1:] or ["7B"]:

    cat = json.load(open("curriculo/numeros.json"))
    mapeo = json.load(open(f"herramientas/migracion/mapeo_{nivel}.json"))
    out = []
    w = out.append
    for c in cat["contenidos"]:
        if c.get("estado") != "migrado" or c["id"][:2] != nivel:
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
            auto = [k for k, v in mapeo["ejercicios"].get(c["id"], {}).items() if v.get("metodo") == "parecido"]
            if auto:
                w(f"\nAsignados ejercicio por ejercicio según parecido con la teoría (revisar): {len(auto)} ejercicios.")
            if ej["ejercicios"] and not ej["ejercicios"][0]["verificado"]:
                w("\nBanco escrito a mano: subtema por palabras clave y dificultad por posición (40 % B, 40 % M, 20 % A); verificado: no.")
            vacios = [s["id"][-2:] for s in c["subtemas"] if not any(x["subtema"] == s["id"] for x in ej["ejercicios"])]
            if vacios:
                w(f"\nSubtemas sin ejercicios en el banco: {', '.join(vacios)}.")
    open(f"docs/PROPUESTA_{nivel}_tablas.md", "w").write(f"# Propuesta {NOMBRE[nivel]} · tablas generadas desde los datos\n" + "\n".join(out) + "\n")
    print(f"docs/PROPUESTA_{nivel}_tablas.md")
