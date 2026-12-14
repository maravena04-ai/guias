#!/usr/bin/env python3
"""modelar_argumentar.py · Preguntas nuevas de Modelar y Argumentar (debilidad 3 de la auditoría, 06-12-2026).

Tras revisar las habilidades (habilidades.py), «Modelar» quedó en el 1 % de los ítems y en 57 de 66 contenidos bajo
el 5 %. Esta fábrica agrega, sin tocar nada existente, preguntas de selección múltiple hasta que cada contenido tenga
al menos un 8 % de ítems de Modelar y un 12 % de Argumentar:

- Modelar: plantillas de mod_num.py, mod_alg.py, mod_geo.py y mod_dat.py. Una situación y la pregunta «¿qué
  expresión, ecuación o modelo la representa?». La correcta se arma con los datos de la situación; los distractores
  son errores típicos de traducción.
- Argumentar: «detecta el error». Se toma una pregunta ya aprobada por el docente, se dice que un estudiante marcó
  una alternativa incorrecta y se pregunta qué error cometió. La respuesta es el error registrado para esa
  alternativa; los distractores son los errores de las otras alternativas y uno de otra pregunta del mismo subtema.

Lo agregado lleva "origen": "modelar_argumentar", verificado: true (respuesta construida por código) y revisión
pendiente. Es idempotente: al volver a ejecutarlo quita lo que agregó y lo genera igual (semilla fija); conserva la
revisión del docente si una pregunta sale idéntica.

Uso: python3 herramientas/fabricas/habilidades/modelar_argumentar.py [CONTENIDO ...] [--informe]
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import collections
import itertools
import glob
import importlib
import json
import os
import random
import re
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path.insert(0, AQUI)

ORIGEN = "modelar_argumentar"
META = {"Modelar": 0.08, "Argumentar": 0.12}
MODULOS = ["mod_num", "mod_alg", "mod_geo", "mod_dat"]
FECHA = "2026-12-06"
NOMBRES = ["Sofía", "Benjamín", "Valentina", "Matías", "Florencia", "Tomás", "Antonia", "Joaquín", "Isidora", "Vicente",
           "Catalina", "Agustín", "Javiera", "Martín", "Fernanda", "Lucas", "Emilia", "Diego"]
GENERICOS = re.compile(r"error de c[aá]lculo|se equivoca (al|en el) c[aá]lculo|se equivoca al calcular|^se equivoca$|^otro error|"
                       r"^se equivoca (al|en la|en el) (multiplicar|sumar|restar|dividir|simplificar|contar|operar|"
                       r"multiplicación|suma|resta|división|signo)\.?$", re.I)


def plantillas():
    out, sub = {}, {}
    for nombre in MODULOS:
        try:
            mod = importlib.import_module(nombre)
        except ModuleNotFoundError as e:
            if e.name == nombre:
                continue
            raise
        for cod, gens in mod.PLANTILLAS.items():
            out.setdefault(cod, []).extend(gens)
        sub.update(getattr(mod, "SUBTEMA", {}))
    return out, sub


def falta(n, c, meta):
    """Cuántas preguntas hay que agregar para que c/n llegue a meta (agregando todas de esa habilidad)."""
    x = 0
    while (c + x) / (n + x) < meta:
        x += 1
    return x


def parecidas(a, b):
    """Dos explicaciones casi iguales («Suma las cantidades…» y «Suma también las cantidades…») no sirven juntas."""
    pa = set(re.findall(r"\w{3,}", a.lower()))
    pb = set(re.findall(r"\w{3,}", b.lower()))
    return bool(pa and pb) and len(pa & pb) / min(len(pa), len(pb)) >= 0.75


def frase(e):
    e = e.strip().rstrip(".")
    return e[:1].upper() + e[1:] + "."


def detecta_error(base, r, cuantas):
    """Preguntas «¿qué error cometió?» a partir de ítems aprobados con errores bien escritos."""
    por_sub = collections.defaultdict(list)
    fuentes = []
    for i in base:
        if i["tipo"] != "seleccion_multiple" or i.get("origen") == ORIGEN:
            continue
        if (i.get("revision") or {}).get("estado") not in ("aprobado", "revisado") or not i.get("verificado"):
            continue
        errs = {k: v for k, v in (i.get("errores") or {}).items() if v and len(v) >= 12 and not GENERICOS.search(v)}
        for v in errs.values():
            por_sub[i["subtema"]].append(v)
        en = i["enunciado"]
        if len(errs) < 3 or "\\\\" in en.replace("\\\\[[fig:", "") or "\\newline" in en or "?" not in en or len(en) > 260:
            continue
        if re.search(r"\b(I|II|III)\)|afirmaci|error|equivoc", en):
            continue
        fuentes.append((i, errs))
    r.shuffle(fuentes)
    sm = [i for i in base if i["tipo"] == "seleccion_multiple"]
    if sm and sum("[[fig:" in i["enunciado"] for i in sm) / len(sm) >= 0.35:
        # unidad con gráficos (regla 18): primero las que traen figura, para no bajar la parte con figura del banco
        fuentes.sort(key=lambda t: "[[fig:" not in t[0]["enunciado"])
    out = []
    usados = set()
    for i, errs in fuentes:
        if len(out) >= cuantas:
            break
        clave_en = re.sub(r"\\\\\[\[fig:[^\]]+\]\]", "", i["enunciado"]).strip()
        if clave_en in usados:  # una sola pregunta por enunciado (varias fuentes repiten el texto con otra figura)
            continue
        usados.add(clave_en)
        letra = r.choice(sorted(errs))
        marcada = i["alternativas"]["ABCD".index(letra)]
        correcta = frase(errs[letra])
        otros = [frase(v) for k, v in sorted(errs.items()) if k != letra]
        ajenos = [frase(v) for v in por_sub[i["subtema"]] if frase(v) not in otros + [correcta]
                  and "$" not in v and not re.match(r"(sí|si|no)\b", v.strip(), re.I) and len(v) <= 90]
        if not ajenos:
            continue
        dist = otros[:2] + [r.choice(ajenos)]
        if len({correcta, *dist}) != 4 or any(parecidas(x, y) for x, y in itertools.combinations([correcta, *dist], 2)):
            continue
        nombre = r.choice(NOMBRES)
        fig = re.search(r"\\\\\[\[fig:[^\]]+\]\]", i["enunciado"])
        en = i["enunciado"].replace(fig.group(0), "") if fig else i["enunciado"]
        en = con_opciones(en, i["alternativas"])  # regla 43: si la pregunta dice «¿cuál de estas…?», se muestran
        texto = (f"{nombre} respondió esta pregunta: «{en.strip()}» y marcó {marcada}. ¿Qué error cometió?"
                 + (fig.group(0) if fig else ""))
        out.append({"sub": i["subtema"].split("-")[-1], "enun": texto, "c": correcta,
                    "d": [(x, f"le atribuye un error que no cometió: «{x.rstrip('.')}»") for x in dist], "dif": i.get("dificultad", "M"),
                    "hab": "Argumentar", "_plantilla": f"detecta_error:{i['id']}",
                    "fuente_correcta": i["alternativas"]["ABCD".index(i["clave"])] if isinstance(i.get("clave"), str) else ""})
    return out


_PIDE_OPCIONES = re.compile(r"cu[aá]l(es)? de (estas|estos|las siguientes|los siguientes)|(las|los) siguientes", re.I)


def con_opciones(pregunta, alternativas):
    """Una pregunta que se refiere a sus opciones no se cita sin ellas (regla 43 de docs/REGLAS_GUIAS.md)."""
    pregunta = pregunta.strip()
    if not _PIDE_OPCIONES.search(pregunta) or "A)" in pregunta:
        return pregunta
    ops = "; ".join(f"{l}) {a.rstrip('.')}" for l, a in zip("ABCD", alternativas))
    return f"{pregunta} Opciones: {ops}."


EJ_POR_CONTENIDO = 10  # ejercicios nuevos de cada habilidad por contenido (para bajar la parte de práctica mecánica)
SECCIONES = {
    "Modelar": ("Modelar situaciones", "Escribe la expresión, ecuación o función que representa la situación. No es necesario calcular el resultado.",
                "problema_rutinario"),
    "Argumentar": ("Detecta el error", "Explica qué error cometió el estudiante y escribe la respuesta correcta.", "detecta_el_error"),
}


def ejercicios_nuevos(cod, d, gens, subs, base_items, vistos):
    """Ejercicios de desarrollo con las mismas ideas: modelar la situación y explicar el error de un estudiante."""
    previas = {e["id"]: e for e in d["ejercicios"] if e.get("origen") == ORIGEN}
    base = [e for e in d["ejercicios"] if e.get("origen") != ORIGEN]
    secs = [s for s in d["banco"]["secciones"] if s.get("origen") != ORIGEN]
    r = random.Random(f"modelar-argumentar-ejercicios-{cod}")
    nuevos = {"Modelar": [], "Argumentar": []}
    activos = list(gens.get(cod, []))
    fallas = collections.Counter()
    k = 0
    while len(nuevos["Modelar"]) < EJ_POR_CONTENIDO and activos:
        gen = activos[k % len(activos)]
        k += 1
        g = gen(r)
        if not g or g["enun"] in vistos:
            fallas[gen.__name__] += 1
            if fallas[gen.__name__] >= 60:
                activos.remove(gen)
            continue
        vistos.add(g["enun"])
        nuevos["Modelar"].append({"sub": subs.get((cod, gen.__name__), g["sub"]), "enun": g["enun"], "sol": g["c"], "dif": g["dif"]})
    sin_fig = [i for i in base_items if "[[fig:" not in i["enunciado"]]
    for g in detecta_error(sin_fig, r, EJ_POR_CONTENIDO * 3):
        if len(nuevos["Argumentar"]) >= EJ_POR_CONTENIDO:
            break
        en = g["enun"].replace(" ¿Qué error cometió?", "").replace("respondió esta pregunta:", "respondió la pregunta")
        en = en.replace("» y marcó ", "» y obtuvo ")
        # si la respuesta marcada es una frase y no un número, «y obtuvo depende del radio» no se lee bien (14-12-2026)
        en = re.sub(r"» y obtuvo ([a-záéíóúñ][^.]*)\.$", r"» y respondió: «\1».", en)
        if en in vistos:
            continue
        vistos.add(en)
        correcta = g["fuente_correcta"]
        sol = f"{g['c'][:-1]}. La respuesta correcta es \\ro{{{correcta}}}." if "$" in correcta else f"{g['c'][:-1]}. La respuesta correcta es: \\ro{{{correcta}}}."
        nuevos["Argumentar"].append({"sub": g["sub"], "enun": en, "sol": sol, "dif": g["dif"]})
    n_sec = max([s["n"] for s in secs] or [0])
    n_ej = max([int(mm.group(1)) for e in base if (mm := re.search(r"-E(\d+)$", e["id"]))] or [0])
    agregados, nuevas_secs = [], []
    for hab in ("Modelar", "Argumentar"):
        if not nuevos[hab]:
            continue
        n_sec += 1
        tit, ins, act = SECCIONES[hab]
        nuevas_secs.append({"n": n_sec, "titulo": tit, "instruccion": ins, "columnas": 1, "columnas_solucion": 1, "nota": "",
                            "subtema": None, "actividad": act, "origen": ORIGEN})
        for g in nuevos[hab]:
            n_ej += 1
            sol = g["sol"] if hab == "Argumentar" else f"\\ro{{{g['sol']}}}"
            e = {"id": f"{cod}-E{n_ej:03d}", "subtema": f"{cod}-{g['sub']}", "actividad": act, "dificultad": g["dif"],
                 "instruccion": ins, "enunciado": g["enun"], "solucion": sol, "verificado": True, "seccion": n_sec,
                 "origen": ORIGEN, "habilidad": hab, "habilidad_verificada": False,
                 "habilidad_revision": {"estado": "revisada", "criterio": "ESPECIFICACION_MAESTRA §3", "fecha": FECHA},
                 "revision": {"estado": "pendiente", "fecha": "", "obs": ""}}
            antes = previas.get(e["id"])
            if antes and all(antes.get(c) == e[c] for c in ("enunciado", "solucion")):
                e["revision"] = antes["revision"]
            agregados.append(e)
    d["ejercicios"] = base + agregados
    d["banco"]["secciones"] = secs + nuevas_secs
    return len(nuevos["Modelar"]), len(nuevos["Argumentar"])


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    informe = "--informe" in sys.argv
    gens, subs = plantillas()
    total = collections.Counter()
    for p in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        d = json.load(open(p, encoding="utf-8"))
        cod = d["contenido"]
        if solo and cod not in solo:
            continue
        previas = {i["id"]: i for i in d["items"] if i.get("origen") == ORIGEN}
        base = [i for i in d["items"] if i.get("origen") != ORIGEN]
        n = len(base)
        hab = collections.Counter(i.get("habilidad") for i in base)
        x_mod = falta(n, hab["Modelar"], META["Modelar"])
        x_arg = falta(n + x_mod, hab["Argumentar"], META["Argumentar"])
        r = random.Random(f"modelar-argumentar-{cod}")
        vistos = {i["enunciado"] for i in base}
        nuevos = []
        activos = list(gens.get(cod, []))
        fallas = collections.Counter()
        k = 0
        while sum(1 for g in nuevos if g["hab"] == "Modelar") < x_mod and activos:
            gen = activos[k % len(activos)]
            k += 1
            g = gen(r)
            if not g or g["enun"] in vistos:
                fallas[gen.__name__] += 1
                if fallas[gen.__name__] >= 60:
                    activos.remove(gen)
                continue
            vistos.add(g["enun"])
            g["sub"] = subs.get((cod, gen.__name__), g["sub"])
            g["_plantilla"] = gen.__name__
            nuevos.append(g)
        n_mod = len(nuevos)
        x_arg = falta(n + n_mod, hab["Argumentar"], META["Argumentar"])
        nuevos += detecta_error(base, r, x_arg)
        n_arg = len(nuevos) - n_mod
        aviso = ""
        if n_mod < x_mod or n_arg < x_arg:
            aviso = f"  (faltaron {x_mod - n_mod} de Modelar y {x_arg - n_arg} de Argumentar)"
        print(f"{cod:13} +{n_mod:2} Modelar  +{n_arg:2} Argumentar{aviso}")
        total["Modelar"] += n_mod
        total["Argumentar"] += n_arg
        if informe:
            continue
        nsm = max([int(mm.group(1)) for i in base if (mm := re.search(r"-SM(\d+)$", i["id"]))] or [0])
        usadas = collections.Counter(i["clave"] for i in base if i["tipo"] == "seleccion_multiple")
        agregados = []
        for j, g in enumerate(nuevos):
            menor = min(usadas.get(L, 0) for L in "ABCD")
            clave = r.choice([L for L in "ABCD" if usadas.get(L, 0) == menor])
            usadas[clave] += 1
            pos = "ABCD".index(clave)
            alts = [a for a, _ in g["d"]]
            es = [e for _, e in g["d"]]
            alts.insert(pos, g["c"])
            es.insert(pos, None)
            assert len(set(alts)) == 4, (cod, g["enun"][:60])
            it = {"id": f"{cod}-SM{nsm + j + 1:02d}", "subtema": f"{cod}-{g['sub']}", "tipo": "seleccion_multiple",
                  "dificultad": g["dif"], "enunciado": g["enun"], "alternativas": alts, "clave": clave,
                  "errores": {"ABCD"[q]: e for q, e in enumerate(es) if e}, "habilidad": g["hab"],
                  "habilidad_verificada": False,
                  "habilidad_revision": {"estado": "revisada", "criterio": "ESPECIFICACION_MAESTRA §3", "fecha": FECHA},
                  "verificado": True, "revision": {"estado": "pendiente", "fecha": "", "obs": ""},
                  "origen": ORIGEN, "plantilla": g["_plantilla"]}
            antes = previas.get(it["id"])
            if antes and all(antes.get(c) == it[c] for c in ("enunciado", "alternativas", "clave")):
                it["revision"] = antes["revision"]
            agregados.append(it)
        # las nuevas van al final de las de selección múltiple
        sm = [i for i in base if i["tipo"] == "seleccion_multiple"]
        resto = [i for i in base if i["tipo"] != "seleccion_multiple"]
        d["items"] = sm + agregados + resto
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
        pe = os.path.join(os.path.dirname(p), "ejercicios.json")
        de = json.load(open(pe, encoding="utf-8"))
        vistos_e = {e["enunciado"] for e in de["ejercicios"] if e.get("origen") != ORIGEN} | {i["enunciado"] for i in d["items"]}
        em, ea = ejercicios_nuevos(cod, de, gens, subs, base, vistos_e)
        total["ej_Modelar"] += em
        total["ej_Argumentar"] += ea
        with open(pe, "w", encoding="utf-8") as f:
            json.dump(de, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"Ejercicios: +{total['ej_Modelar']} Modelar, +{total['ej_Argumentar']} Argumentar")
    print(f"Total: +{total['Modelar']} Modelar, +{total['Argumentar']} Argumentar")


if __name__ == "__main__":
    main()
