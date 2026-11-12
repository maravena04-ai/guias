"""Arma la página de validación de instrucciones de un nivel (salida/validacion/instrucciones_<NIVEL>.html).
Datos: herramientas/migracion/grupos_<NIVEL>.json + borradores_instrucciones_<NIVEL>.py. Las decisiones del docente se
guardan en la base de datos de la página (colección "decisiones", un documento por grupo) y se leen con
aplicar_instrucciones.py. Uso: python3 herramientas/validacion/pagina_instrucciones.py 7B"""
import base64
import importlib
import json
import os
import re
import sys

sys.path.insert(0, "herramientas/migracion")
NIVEL = sys.argv[1]
NOMBRE = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
ACT = {"practica": "Práctica", "representacion": "Representación", "calculo_mental": "Cálculo mental",
       "numero_que_falta": "Número que falta", "detecta_el_error": "Detecta el error",
       "problema_rutinario": "Problema rutinario", "problema_no_rutinario": "Problema no rutinario", "desafio": "Desafío"}


def fuera_de_math(s, f):
    """Aplica f solo al texto fuera de $...$ (respetando \\$)."""
    partes, buf, en_math, i = [], "", False, 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s):
            buf += s[i:i + 2]; i += 2; continue
        if s[i] == "$":
            partes.append((en_math, buf)); buf = ""; en_math = not en_math; i += 1; continue
        buf += s[i]; i += 1
    partes.append((en_math, buf))
    return "".join(f"${t}$" if m else f(t) for m, t in partes)


def html(s, figs):
    s = re.sub(r"\\mbox\{(\$[^$]*\$)\}", r"\1", s or "")
    s = re.sub(r"\[\[fig:([A-Za-z0-9-]+)\]\]", lambda m: figs.setdefault(m.group(1), None) or f"@@FIG:{m.group(1)}@@", s)

    def texto(t):
        t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        t = re.sub(r"\\\\(\[[^\]]*\])?", "<br>", t)
        t = re.sub(r"\\(par|smallskip|medskip)\b", "<br>", t)
        t = t.replace("\\fp", "(ficha +)").replace("\\fn", "(ficha −)")
        t = re.sub(r"\\fbox\{", "{", t)
        t = t.replace("\\desafio", "<b>Desafío.</b> ").replace("``", "“").replace("''", "”")
        t = re.sub(r"\\(textbf)\{([^}]*)\}", r"<b>\2</b>", t)
        t = re.sub(r"\\(textit|emph)\{([^}]*)\}", r"<i>\2</i>", t)
        t = re.sub(r"\\(;|quad|qquad|,|:|!| )", " ", t)
        t = t.replace("\\$", "$").replace("\\%", "%").replace("{.}", ".")
        t = t.replace("{", "").replace("}", "")
        return t.replace("$", "&#36;")
    out = fuera_de_math(s, texto)
    return re.sub(r"@@FIG:([A-Za-z0-9-]+)@@", lambda m: f'<img class="fig" alt="figura {m.group(1)}" src="{FIGS[m.group(1)]}">', out)


FIGS = {}
grupos = json.load(open(f"herramientas/migracion/grupos_{NIVEL}.json"))
B = importlib.import_module(f"borradores_instrucciones_{NIVEL}").B
cat = {c["id"]: c["titulo"] for c in [x for e in ("numeros", "algebra") for x in json.load(open(f"curriculo/{e}.json"))["contenidos"]]}
for g in grupos:
    for e in g["ejercicios_texto"].values():
        for f in re.findall(r"\[\[fig:([A-Za-z0-9-]+)\]\]", e):
            if f not in FIGS:
                FIGS[f] = "data:image/svg+xml;base64," + base64.b64encode(open(f"figuras/{f}.svg", "rb").read()).decode()
datos = []
for g in grupos:
    corto = g["id"].split("-", 2)[2]
    b, ayuda = B[corto]
    datos.append(dict(id=g["id"], contenido=g["contenido"], tema=cat[g["contenido"]], seccion=g["seccion"],
                      titulo=html(g["titulo"], {}), subtemas=[html(s["nombre"], {}) for s in g["subtemas"]],
                      actividad=ACT[g["actividad"]], original=html(g["original"], {}), borrador=b, ayuda=ayuda,
                      ejercicios=[html(t, {}) for t in g["ejercicios_texto"].values()],
                      ids=g["ejercicios"]))
plantilla = open("herramientas/validacion/plantilla_instrucciones.html").read()
pagina = (plantilla.replace("@@NIVEL@@", NOMBRE[NIVEL]).replace("@@CODNIVEL@@", NIVEL)
          .replace("@@DATOS@@", json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")))
os.makedirs("salida/validacion", exist_ok=True)
open(f"salida/validacion/instrucciones_{NIVEL}.html", "w").write(pagina)
print(f"salida/validacion/instrucciones_{NIVEL}.html", len(datos), "grupos", len(FIGS), "figuras", len(pagina) // 1024, "KB")
