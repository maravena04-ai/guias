"""Arma las páginas de ejercitación PAES de la unidad 0 (20 preguntas por clase).
Cada clave se comprueba por código en preguntas/cXX.py. Uso: python3 paes/ejercitacion/armar_ejercitacion.py"""
import importlib, json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI)
import base
CLASES = [("c01", 0, "0.1"), ("c02", 1, "0.2"), ("c03", 2, "0.3"), ("c04", 3, "0.4"), ("c05", 4, "0.5")]
HTML = '''<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Ejercitación {lab} · {t}</title><link rel="stylesheet" href="comun/ejercitacion.css"></head><body>
<a class="volver" href="../../index.html#paes-{idx}">← Volver</a>
<main class="ej"><h1>Clase {lab} · {t}</h1><p class="sub">20 preguntas tipo PAES · dificultad media y alta. Si te equivocas, verás por qué.</p><div id="ej"></div></main>
<script>window.EJ={datos};</script><script src="comun/ejercitacion.js"></script></body></html>'''
for mod, idx, lab in CLASES:
    if not os.path.exists(os.path.join(AQUI, "preguntas", mod + ".py")): continue
    base.PREG.clear(); m = importlib.import_module("preguntas." + mod)
    assert len(base.PREG) == 20, (mod, len(base.PREG))
    datos = json.dumps({"indice": idx, "preguntas": base.PREG}, ensure_ascii=False).replace("</", "<\\/")
    open(os.path.join(AQUI, f"clase-{lab.replace('.', '-')}.html"), "w").write(HTML.format(idx=idx, lab=lab, t=m.T, datos=datos))
    print(mod, "20 preguntas comprobadas")
