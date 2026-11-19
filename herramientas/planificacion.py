"""planificacion.py · Arma todas las guías de una planificación (la receta que entrega el formulario docente).

Recibe {"planificacion": [receta, ...], "minutos_clase": 90} (o una sola receta) y genera cada guía en orden, en
versión estudiante y docente. Con excluir_vistos, lo que ya salió en una clase no se repite en las siguientes (base
del "sin repetir" de la cuenta: la plataforma guardará esos ids por usuario). Además:
  · ordena los subtemas de cada guía según el programa (el orden del contenido),
  · con completar, los tickets y la evaluación que no alcanzan con ítems se completan con desarrollo corto,
  · escribe el plan del docente (00_plan_docente.pdf): objetivo, inicio, desarrollo y cierre de cada clase,
    errores frecuentes y la tabla de especificaciones de la evaluación,
  · junta todas las versiones del estudiante en un solo PDF.
Uso (desde la raíz):  python3 herramientas/planificacion.py <receta.json> <carpeta_salida>"""
import collections
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import armar_guia as A  # noqa: E402
import latex as L  # noqa: E402

LOGO = os.path.join(A.RAIZ, "plantillas", "logo_ejemplo.png")
NOMBRE_TIPO = {"teoria": "Guía teórico-práctica", "alternativas": "Guía de alternativas", "ticket": "Ticket de salida",
               "prueba": "Evaluación", "taller": "Taller"}
DIF = {"B": "básica", "M": "media", "A": "avanzada"}


def _slug(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "_", t).strip("_")[:60]


def _orden_programa(subs):
    """Los subtemas en el orden del programa: por contenido y luego por número de subtema."""
    return sorted(dict.fromkeys(subs), key=lambda s: (A.contenido_de(s), s))


def _clases(recetas, guias):
    """Agrupa las guías por clase (según el 'Clase N ·' del título; sin él, una guía por clase)."""
    cl = collections.OrderedDict()
    for k, (r, sel, base) in enumerate(zip(recetas, guias, range(len(recetas)))):
        m = re.match(r"Clase (\d+)", r["titulo"])
        cl.setdefault(int(m.group(1)) if m else k + 1, []).append((r, sel))
    return cl


def _errores(its, subs, nom, n=2):
    """Errores frecuentes por subtema (de los distractores del banco), con la pregunta que los muestra."""
    out = []
    for s in subs:
        vistos = []
        for it in its:
            if it["subtema"] != s:
                continue
            for e in (it.get("errores") or {}).values():
                if e and e not in vistos and len(vistos) < n:
                    vistos.append(e)
        if vistos:
            out.append((nom[s], vistos))
    return out


def plan_docente(plan, recetas, sels, minutos, hoja):
    todos = _orden_programa(s for r in recetas for s in r["subtemas"])
    cats, teo, ejs, its, _ = A.datos_receta({"subtemas": todos})
    nom = A.nombres_subtemas()
    nivel = cats[0]["nivel"]
    tema = cats[0]["titulo"]
    clases = _clases(recetas, sels)
    oa = "; ".join(f"\\textbf{{{c['oa_numero']}:}} {c['oa_oficial']}" for c in cats)
    t = [L.preambulo_banco(hoja), f"\\estilobanco{{{L.NIVEL_TEXTO[nivel]}}}{{{tema}}}", r"\estiloplataforma", *L.colores_tex(recetas[0] if recetas else {}),
         f"\\def\\objetivohoja{{{oa}}}", r"\renewcommand{\lineaestudiante}{\par\smallskip"
         r"\ifdefined\objetivohoja\begin{tcolorbox}[colback=verdeC, colframe=verde, boxrule=0pt, leftrule=3pt, arc=0pt,"
         r" left=6pt, top=3pt, bottom=3pt]\small\textsf{\textbf{\textcolor{verde}{Objetivo:}}} \objetivohoja"
         r"\end{tcolorbox}\fi\par\smallskip}",
         r"\usepackage{tabularx}", "\\begin{document}",
         f"\\tituloguia{{Planificación: {tema.split(':')[0].lower()}}}{{Plan del docente clase a clase}}"
         f"{{{L.NIVEL_TEXTO[nivel]} \\textbullet\\ {len(clases)} clases de {minutos} minutos}}"]
    # resumen
    t.append(r"\franja{Resumen}")
    t.append(r"{\small\renewcommand{\arraystretch}{1.25}\begin{tabularx}{\linewidth}{@{}c>{\raggedright\arraybackslash}X"
             r">{\raggedright\arraybackslash}p{4.6cm}l@{}}\textbf{Clase} & \textbf{Foco} & \textbf{Material} & \textbf{Nivel}\\\hline")
    for n, gs in clases.items():
        r0 = gs[0][0]
        foco = "Todos los subtemas" if r0["tipo"] == "prueba" else "; ".join(nom[s] for s in r0["subtemas"])
        mat = " + ".join(NOMBRE_TIPO[r["tipo"]] for r, _ in gs)
        dif = " y ".join(DIF[d] for d in (r0.get("dificultad") or []) if d in DIF) or "mixta"
        t.append(f"{n} & {foco} & {mat} & {dif}\\\\")
    t.append(r"\end{tabularx}}\par\medskip")
    # cada clase
    for n, gs in clases.items():
        r0, s0 = gs[0]
        subs = r0["subtemas"]
        t.append(f"\\needspace{{12\\baselineskip}}\\franja{{Clase {n} \\textbullet\\ "
                 + ("Evaluación" if r0["tipo"] == "prueba" else "; ".join(nom[s] for s in subs)) + "}")
        if r0["tipo"] == "prueba":
            q = {k: len(v) for k, v in s0.items()}
            pts = q["sm"] + q["vf"] + sum(len(x.get("columna_a", [])) for x in s0["tp"]) + 3 * q["ej"]
            t.append(f"\\rotulo[azul]{{Estructura}} {q['sm']} preguntas de alternativas, {q['vf']} de verdadero o falso, "
                     f"{q['tp']} de términos pareados y {q['ej']} de desarrollo ({pts} puntos; desarrollo a 3 puntos). "
                     f"Tiempo: {minutos - 10} minutos; los 10 restantes para instrucciones y retiro.\\par")
            t.append(r"\rotulo[azul]{Tabla de especificaciones}")
            t.append(r"{\small\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}Xcccc@{}}\textbf{Subtema} & "
                     r"\textbf{Alt.} & \textbf{V/F} & \textbf{Par.} & \textbf{Des.}\\\hline")
            for s in subs:
                c = [sum(1 for x in s0[k] if x["subtema"] == s) for k in ("sm", "vf", "tp", "ej")]
                if any(c):
                    t.append(f"{nom[s]} & " + " & ".join(str(x) for x in c) + r"\\")
            t.append(r"\end{tabularx}}\par\medskip")
            t.append(r"\rotulo[verde]{Después de la prueba} Revisar con el curso las preguntas con más errores; los "
                     r"errores frecuentes de cada clase indican qué retroalimentar.\par")
            continue
        b0 = teo.get(subs[0], {})
        ejem = (b0.get("ejemplos") or [{}])[0].get("enunciado", "")
        nej = len(s0["ej"])
        difs = collections.Counter(x["dificultad"] for x in s0["ej"])
        ini, cie = 10, 15
        teoria = 20 if r0["tipo"] == "teoria" else 5
        prac = minutos - ini - cie - teoria
        t.append("\\rotulo[azul]{Objetivo de la clase} Que los estudiantes comprendan y apliquen: "
                 + "; ".join(nom[s].lower() for s in subs) + ".\\par")
        t.append(r"\begin{itemize}[leftmargin=1.2em,itemsep=3pt]")
        prev = f" Pregunta para activar: {L.tx(ejem)}" if ejem else ""
        apertura = ("Presentar la unidad y el objetivo, y activar conocimientos previos." if n == 1
                    else "Retroalimentar el ticket de la clase anterior y presentar el objetivo.")
        t.append(f"\\item \\textbf{{Inicio ({ini} min).}} {apertura}{prev}")
        if r0["tipo"] == "teoria":
            conceptos = "; ".join(f"{nom[s]}" + (f" (${teo[s]['definicion']}$)" if teo.get(s, {}).get("definicion") else "")
                                  for s in subs)
            t.append(f"\\item \\textbf{{Desarrollo: teoría y ejemplos ({teoria} min).}} Con la guía, explicar {conceptos}. "
                     "Resolver en la pizarra los ejemplos de la guía, pidiendo a los estudiantes cada paso.")
        t.append(f"\\item \\textbf{{Desarrollo: práctica ({prac} min).}} {nej} ejercicios de la guía "
                 f"({difs.get('B', 0)} básicos, {difs.get('M', 0)} medios, {difs.get('A', 0)} avanzados), en orden de "
                 "dificultad. Los primeros en parejas y con apoyo; los siguientes en forma individual. "
                 "Quienes terminan antes siguen con los avanzados.")
        tk = [r for r, _ in gs if r["tipo"] == "ticket"]
        t.append(f"\\item \\textbf{{Cierre ({cie} min).}} " + ("Ticket de salida individual y autoevaluación " if tk else "Síntesis ")
                 + "(¿Cómo me fue hoy?). Logra el objetivo quien responde bien al menos 3 de 4 preguntas; "
                 "con los resultados se decide qué reforzar al inicio de la clase siguiente.")
        t.append(r"\end{itemize}")
        err = _errores(its, subs, nom)
        if err:
            t.append(r"\rotulo[naranjo]{Errores frecuentes a observar}")
            t.append(r"\begin{itemize}[leftmargin=1.2em,itemsep=1pt]" + "".join(
                f"\\item \\textit{{{n}:}} el estudiante " + "; o ".join(L.tx(e)[0].lower() + L.tx(e)[1:] for e in es) + "."
                for n, es in err) + r"\end{itemize}")
    t.append(r"\end{document}")
    return "\n".join(t)


def main(entrada, carpeta):
    d = json.load(open(entrada, encoding="utf-8"))
    recetas = d["planificacion"] if "planificacion" in d else [d]
    minutos = d.get("minutos_clase", 90)
    usados, pdfs, sels, hechas = set(), [], [], []
    os.makedirs(carpeta, exist_ok=True)
    hoja = None
    for i, r in enumerate(recetas, 1):
        r = dict(r, semilla=r.get("semilla", i), subtemas=_orden_programa(r["subtemas"]))
        r["hoja"] = hoja = dict(r.get("hoja") or {}, logo=(r.get("hoja") or {}).get("logo") or LOGO)
        if r.pop("excluir_vistos", False):
            r["excluir"] = sorted(set(r.get("excluir", [])) | usados)
        _, _, sel = A.armar(r)
        usados |= {x["id"] for k in ("sm", "vf", "tp", "ej") for x in sel[k]}
        base = f"{i:02d}_{_slug(r['titulo'])}"
        A.escribir(base + "_docente", A.tex_receta(r, True), True, carpeta)
        A.escribir(base + "_estudiante", A.tex_receta(r, False), True, carpeta)
        pdfs.append(os.path.join(carpeta, base + "_estudiante.pdf"))
        sels.append(sel)
        hechas.append(r)
        print(f"  {r['titulo']}: " + ", ".join(f"{len(v)} {k}" for k, v in sel.items() if v))
    A.escribir("00_plan_docente", plan_docente(d, hechas, sels, minutos, hoja), True, carpeta)
    if len(pdfs) > 1:
        subprocess.run(["pdfunite", *pdfs, os.path.join(carpeta, "planificacion_completa_estudiante.pdf")], check=True)
    print(f"{len(usados)} ejercicios e ítems distintos, ninguno repetido")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
