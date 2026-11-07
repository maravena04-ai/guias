"""Tarea 3.2 (parte técnica) para 7° básico: pasa legado/bancos_a_mano/banco_7b_enteros_docente.tex a ejercicios.json.

El banco escrito a mano tiene 10 secciones: las 8 primeras son de enteros (7B-NUM-ENT) y las 2 últimas de
divisibilidad (7B-NUM-DIV), así que también llena parte del hueco de la tarea 3.1.
Como no tiene metadatos, el subtema y la dificultad son una PROPUESTA:
  - subtema: por sección, con reglas por palabras clave en las secciones mezcladas;
  - dificultad: por posición dentro de la sección (primer 40 % B, siguiente 40 % M, último 20 % A), siguiendo el
    orden de menor a mayor dificultad del estándar. Hay que revisarla.
Todos quedan con verificado: false (el plan: lo escrito a mano queda en no hasta la revisión docente).
Uso (desde la raíz, después de migrar.py):  python3 herramientas/migracion/migrar_banco_a_mano_7B.py"""
import json
import re
import sys

sys.path.insert(0, "herramientas/migracion")
from migrar import Figuras, figuras_en  # noqa: E402

FUENTE = "legado/bancos_a_mano/banco_7b_enteros_docente.tex"


def secciones(cuerpo, patron):
    """[(número, título, texto de la sección)]"""
    partes = re.split(patron, cuerpo)
    return [(int(partes[i]), partes[i + 1], partes[i + 2]) for i in range(1, len(partes), 3)]


def items(texto):
    m = re.search(r"\\begin\{enumerate\}\[([^\]]*)\]\n(.*?)\n\\end\{enumerate\}", texto, re.S)
    start = int(re.search(r"start=(\d+)", m.group(1)).group(1))
    its = [x.strip() for x in re.split(r"(?m)^\\item ", m.group(2)) if x.strip()]
    return start, its


def cols(texto):
    m = re.search(r"\\begin\{multicols\}\{(\d+)\}", texto)
    return int(m.group(1)) if m else 1


def subtema_ent(sec, e):
    t = e.lower()
    falta = r"\square" in e
    if sec == 1:
        if "situación" in t:
            return "01", "representacion"
        if "distancia" in t:
            return "04", "practica"
        if "opuesto" in t or "|" in e:
            return "03", "practica"
        return "02", "representacion" if "recta" in t or "punto" in t else "practica"
    if sec in (2, 3, 5):
        if falta or "obtener" in t:
            return "12", "numero_que_falta"
        return {2: "05", 3: "08", 5: "11"}[sec], "practica"
    if sec == 4:
        if "recta" in t or "diagrama" in t:
            return "06", "representacion"
        if "quitar" in t or ")-(" in e or "2-5" in e:
            return "08", "representacion"
        return "05", "representacion"
    if sec == 6:
        return "01", "practica"
    if sec == 7:
        return "13", "problema_rutinario"
    if sec == 8:
        if "opuesto" in t or "absoluto" in t or "|" in e:
            return "03", "practica"
        return "02", "practica"
    raise ValueError(sec)


def subtema_div(sec, e):
    t = e.lower()
    if sec == 9:
        if "repartir" in t:
            return "12", "problema_rutinario"
        if "verdadero o falso" in t:
            return "01", "practica"
        if "primo" in t or "descomp" in t:
            return "05", "practica"
        if "divisible" in t:
            return "03", "numero_que_falta" if r"\square" in e else "practica"
        return "01", "practica"
    if sec == 10:
        if "tabla" in t:
            return "08", "practica"
        if "comprueba" in t:
            return "08", "practica"
        return "11", "problema_rutinario"
    raise ValueError(sec)


def limpiar(t):
    """Espaciado propio del .tex escrito a mano que no es contenido: \\par\\smallskip -> salto de párrafo."""
    t = re.sub(r"^(\\par\\smallskip\s*)+", "", t.strip())
    return t.replace("\\par\\smallskip", "\\par ").replace("\\par  ", "\\par ")


def dificultad(pos, n):
    f = pos / n
    return "B" if f < 0.4 else ("M" if f < 0.8 else "A")


def main():
    tex = open(FUENTE, encoding="utf-8").read()
    enun, sol = tex.split(r"\newpage\section*{Solucionario}")
    se = secciones(enun, r"\\needspace\{8\\baselineskip\}\\section\*\{(\d+)\. (.*?)\}\n")
    ss = {n: t for n, _, t in secciones(sol, r"\\subsection\*\{(\d+)\. (.*?)\}\n")}
    salida = {}
    for cod, rango, regla, cab in (
            ("7B-NUM-ENT", range(1, 9), subtema_ent,
             dict(titulo="Números enteros", tema_corto="Números enteros", oa="OA 1",
                  subtitulo="Números enteros: recta numérica, adición, sustracción y problemas")),
            ("7B-NUM-DIV", range(9, 11), subtema_div,
             dict(titulo="Divisibilidad", tema_corto="Divisibilidad",
                  oa="OA 1 de 6.\\textsuperscript{o} (nivelación)", subtitulo="Múltiplos, divisores, primos, MCD y m.c.m."))):
        fig = Figuras(cod, desde_disco=True)
        secs, ejs, n = [], [], 0
        equiv = {}
        for num, titulo, texto in se:
            if num not in rango:
                continue
            k = len(secs) + 1
            antes = texto.split("\\begin{enumerate}")[0]
            instr = re.search(r"\\textit\{(.*?)\}\\par\\smallskip", antes)
            nota = re.sub(r"\\begin\{multicols\}\{\d+\}", "", antes.replace(instr.group(0) if instr else "", "")).strip()
            start, its = items(texto)
            s_start, sols = items(ss[num])
            assert start == s_start and len(its) == len(sols), (num, len(its), len(sols))
            sec = dict(n=k, titulo=titulo, instruccion=instr.group(1) if instr else "", columnas=cols(texto),
                       columnas_solucion=cols(ss[num]), nota=fig.extraer(nota.replace("\\par\\smallskip", "").strip()),
                       subtema=None, actividad=None)
            secs.append(sec)
            for pos, (e, s) in enumerate(zip(its, sols)):
                n += 1
                st, act = regla(num, e)
                r = dict(id=f"{cod}-E{n:03d}", subtema=f"{cod}-{st}", actividad=act, dificultad=dificultad(pos, len(its)),
                         instruccion="", instruccion_original=sec["instruccion"],
                         enunciado=limpiar(fig.extraer(e)), solucion=limpiar(fig.extraer(s)))
                f = figuras_en(r["enunciado"], r["solucion"])
                if f:
                    r["figura"] = f[0] if len(f) == 1 else f
                r.update(verificado=False, seccion=k, origen="banco a mano 7° (dificultad y subtema propuestos)")
                ejs.append(r)
                equiv[f"banco_7b_enteros_docente#{start + pos}"] = r["id"]
        carpeta = {"7B-NUM-ENT": "enteros", "7B-NUM-DIV": "divisibilidad"}[cod]
        ruta = f"contenido/numeros/7B/{carpeta}/ejercicios.json"
        actual = json.load(open(ruta))
        if actual["ejercicios"] and "--forzar" not in sys.argv:
            sys.exit(f"{ruta} ya tiene ejercicios; no se sobrescribe")
        json.dump(dict(contenido=cod, banco=dict(cab, secciones=secs), ejercicios=ejs), open(ruta, "w"), ensure_ascii=False, indent=1)
        fig.guardar()
        eq = json.load(open("herramientas/migracion/equivalencias_7B.json"))
        eq["ejercicios"].update(equiv)
        json.dump(eq, open("herramientas/migracion/equivalencias_7B.json", "w"), ensure_ascii=False, indent=1)
        salida[cod] = len(ejs)
    print(salida)


if __name__ == "__main__":
    main()
