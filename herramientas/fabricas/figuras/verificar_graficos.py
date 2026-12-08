"""verificar_graficos.py · Comprueba que lo agregado por algebra_graficos.py está en los bancos y en orden.

Para cada contenido de funciones revisa:
1. Datos: cada ítem y ejercicio nuevo (origen "graficos") existe, su figura existe (.tex y .svg) y el orden del
   archivo es por tipo, subtema (orden de la ficha) y dificultad B, M, A; las secciones del banco van agrupadas por
   subtema y cada ejercicio está en una sección existente.
2. PDF (salida/items_<cod>.pdf y salida/banco_<cod>.pdf, versión docente): la cantidad de preguntas de cada parte
   coincide con los datos, las etiquetas [subtema · dificultad] del PDF aparecen en el mismo orden que en los datos,
   los títulos de sección del banco salen en el orden de los datos y cada pregunta nueva aparece en el PDF.
Uso (desde la raíz, después de armar los PDF):  python3 herramientas/fabricas/figuras/verificar_graficos.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_H = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)).split(_os.sep + "herramientas")[0], "herramientas")
if _H not in _sys.path:
    _sys.path.append(_H)
import rutas  # noqa: E402  (dónde vive cada figura: carpeta figuras/ de su unidad)
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import algebra_graficos as G  # noqa: E402

RAIZ = G.RAIZ
SAL = os.path.join(RAIZ, "salida")
TIPOS = {"seleccion_multiple": 0, "verdadero_falso": 1, "terminos_pareados": 2}


def texto_pdf(ruta):
    return subprocess.run(["pdftotext", ruta, "-"], capture_output=True, text=True).stdout


def plano(t, es_pdf=False):
    """Texto comparable: solo las palabras de 4 letras o más fuera de las fórmulas (la fórmula se extrae distinta del PDF)."""
    t = re.sub(r"\[\[fig:[^\]]*\]\]", " ", t)
    if not es_pdf:
        t = re.sub(r"\$[^$]*\$", " ", t)
        t = re.sub(r"\\[a-zA-Z]+", " ", t)
    return "".join(w for w in re.findall(r"[A-Za-zÁÉÍÓÚáéíóúñÑüÜ]+", t) if len(w) >= 4)


def revisar(cod):
    cfg = G.CONTENIDOS[cod]
    orden = G.orden_subtemas(cod)
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "algebra.json"), encoding="utf-8"))
    nombres = {s["id"]: s["nombre"] for c in cat["contenidos"] if c["id"] == cod for s in c["subtemas"]}
    it = json.load(open(os.path.join(RAIZ, cfg["carpeta"], "items.json"), encoding="utf-8"))["items"]
    ej = json.load(open(os.path.join(RAIZ, cfg["carpeta"], "ejercicios.json"), encoding="utf-8"))
    errores = []
    # ---- datos: orden y figuras
    clave = [(TIPOS[i["tipo"]], orden[i["subtema"]], "BMA".index(i["dificultad"])) for i in it]
    if clave != sorted(clave):
        errores.append("items.json no está ordenado por tipo, subtema y dificultad")
    nuevos_it = [i for i in it if i.get("origen") == G.ORIGEN]
    nuevos_ej = [e for e in ej["ejercicios"] if e.get("origen") == G.ORIGEN]
    for r in nuevos_it + nuevos_ej:
        for c in re.findall(r"\[\[fig:([^\]]+)\]\]", json.dumps(r, ensure_ascii=False)):
            for ext in (".tex", ".svg"):
                if not os.path.exists(rutas.figura(c, ext)):
                    errores.append(f"{r['id']}: falta figuras/{c}{ext}")
    secs = ej["banco"]["secciones"]
    so = [orden[s["subtema"]] for s in secs]
    if so != sorted(so):
        errores.append("las secciones del banco no van agrupadas por subtema")
    lugar = {s["n"]: k for k, s in enumerate(secs)}
    lugares = [lugar.get(e["seccion"], -1) for e in ej["ejercicios"]]
    if -1 in lugares or lugares != sorted(lugares):
        errores.append("hay ejercicios fuera de su sección o desordenados")
    # ---- PDF de ítems: etiquetas en el mismo orden que los datos
    tx = texto_pdf(os.path.join(SAL, f"items_{cod}.pdf"))
    etiq = re.findall(r"\\etiq\{([^{}]*)\}\{([BMA])\}", open(os.path.join(SAL, f"items_{cod}.tex"), encoding="utf-8").read())
    esperado = [(nombres[i["subtema"]], i["dificultad"]) for i in it]
    obtenido = [(re.sub(r"\s+", " ", a).strip(), d) for a, d in etiq]
    if obtenido != esperado:
        errores.append(f"PDF de ítems: {len(obtenido)} etiquetas en el PDF, {len(esperado)} en los datos o en otro orden")
    tp = plano(tx, True)
    faltan = [i["id"] for i in nuevos_it if plano(i["enunciado"].split("[[fig:")[0])[:45] not in tp]
    if faltan:
        errores.append(f"PDF de ítems: no aparecen {faltan}")
    # ---- PDF del banco: títulos de sección en orden y ejercicios nuevos presentes
    tb = texto_pdf(os.path.join(SAL, f"banco_{cod}.pdf"))
    enun = tb.split("Solucionario")[0]
    pos, ult = [], -1
    for k, s in enumerate(secs, 1):
        p = enun.find(f"{k}. {s['titulo'].replace('$', '')}"[:30], ult + 1)
        pos.append(p)
        if p < 0:
            errores.append(f"PDF del banco: no encuentro la sección {k}. {s['titulo']}")
        else:
            ult = p
    tbp = plano(enun, True)
    faltan = [e["id"] for e in nuevos_ej if plano(e["enunciado"].split("[[fig:")[0])[:45] not in tbp]
    if faltan:
        errores.append(f"PDF del banco: no aparecen {faltan}")
    con_graf = [e for e in ej["ejercicios"] if "Gráfica:\\\\[[fig:" in e["solucion"]]
    # cada figura citada en los datos está dibujada en el .tex que se compiló
    for nom, regs in ((f"banco_{cod}", ej["ejercicios"]), (f"items_{cod}", it)):
        citadas = sum(json.dumps(r, ensure_ascii=False).count("[[fig:") for r in regs)
        dibujadas = open(os.path.join(SAL, nom + ".tex"), encoding="utf-8").read().count("\\begin{tikzpicture}")
        if citadas != dibujadas:
            errores.append(f"{nom}: {citadas} figuras en los datos y {dibujadas} dibujadas")
    print(f"{cod}: {len(nuevos_it)} ítems nuevos, {len(nuevos_ej)} ejercicios nuevos, {len(con_graf)} soluciones con gráfica, "
          f"{len(secs)} secciones · " + ("OK" if not errores else "ERRORES"))
    for e in errores:
        print("   ", e)
    return not errores


def main():
    ok = all([revisar(c) for c in G.CONTENIDOS])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
