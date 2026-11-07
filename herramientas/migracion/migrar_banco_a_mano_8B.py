"""Tarea 3.2 (parte técnica) para 8° básico: pasa legado/bancos_a_mano/banco_8b_enteros_docente.tex a
contenido/numeros/8B/enteros/ejercicios.json (8B-NUM-ENT no tiene banco en las fábricas).
Mismo método que migrar_banco_a_mano_7B.py: subtema por sección con reglas de palabras clave y dificultad por posición
(40 % B, 40 % M, 20 % A). Todo queda verificado: false hasta la revisión docente.
Uso (desde la raíz, después de migrar.py 8B):  python3 herramientas/migracion/migrar_banco_a_mano_8B.py [--forzar]"""
import json
import re
import sys

sys.path.insert(0, "herramientas/migracion")
from migrar import Figuras, figuras_en  # noqa: E402
from migrar_banco_a_mano_7B import secciones, cols, limpiar, dificultad  # noqa: E402

FUENTE = "legado/bancos_a_mano/banco_8b_enteros_docente.tex"
COD = "8B-NUM-ENT"


def items(texto):
    """Todos los \\item de la sección, aunque estén en varios enumerate (comprueba que la numeración sea seguida)."""
    start, its = None, []
    for opc, cuerpo in re.findall(r"\\begin\{enumerate\}\[([^\]]*)\]\n(.*?)\n\\end\{enumerate\}", texto, re.S):
        s = int(re.search(r"start=(\d+)", opc).group(1))
        if start is None:
            start = s
        assert s == start + len(its), (s, start, len(its))
        its += [x.strip() for x in re.split(r"(?m)^\\item ", cuerpo) if x.strip()]
    return start, its


def regla(sec, e):
    t = e.lower()
    falta = r"\square" in e
    if sec == 1:
        if falta:
            return "01", "numero_que_falta"
        if re.search(r"\(-1\)\\cdot|\\cdot ?\(-1\)|\\cdot 0\b|0\\cdot", e):
            return "03", "practica"
        if len(re.findall(r"\\cdot", e)) >= 2:
            return "04", "practica"
        return "01", "practica"
    if sec == 2:
        if falta:
            return "05", "numero_que_falta"
        if "comprueba" in t or "por qué" in t:
            return "06", "practica"
        return "05", "practica"
    if sec == 3:
        if "patrón" in t:
            return "02", "representacion"
        if "explica" in t and "(-2)\\cdot(-3)" in e:
            return "02", "representacion"
        if ":" in e or "reparten" in t or "grupos de" in t:
            return "05", "representacion"
        return "01", "representacion"
    if sec == 4:
        if "signo" in t or "verdadera" in t:
            return "04", "practica"
        if "producto sea" in t:
            return "08", "practica"
        return "07", "practica"
    if sec == 5:
        if re.search(r"(^|[\$\[\(+])-\(", e.replace("\\mbox{", "")):
            return "10", "practica"
        return "09", "practica"
    if sec == 6:
        if "promedio" in t:
            return "11", "problema_rutinario"
        return "13", "problema_rutinario"
    if sec == 7:
        if "ronda" in t:
            return "12", "problema_no_rutinario"
        return "13", "problema_no_rutinario"
    raise ValueError(sec)


def main():
    tex = open(FUENTE, encoding="utf-8").read()
    enun, sol = tex.split(r"\newpage\section*{Solucionario}")
    se = secciones(enun, r"\\needspace\{8\\baselineskip\}\\section\*\{(\d+)\. (.*?)\}\n")
    ss = {n: t for n, _, t in secciones(sol, r"\\subsection\*\{(\d+)\. (.*?)\}\n")}
    fig = Figuras(COD, desde_disco=True)
    secs, ejs, equiv, n = [], [], {}, 0
    for num, titulo, texto in se:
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
            r = dict(id=f"{COD}-E{n:03d}", subtema=f"{COD}-{st}", actividad=act, dificultad=dificultad(pos, len(its)),
                     instruccion="", instruccion_original=sec["instruccion"],
                     enunciado=limpiar(fig.extraer(e)), solucion=limpiar(fig.extraer(s)))
            f = figuras_en(r["enunciado"], r["solucion"])
            if f:
                r["figura"] = f[0] if len(f) == 1 else f
            r.update(verificado=False, seccion=k, origen="banco a mano 8° (dificultad y subtema propuestos)")
            ejs.append(r)
            equiv[f"banco_8b_enteros_docente#{start + pos}"] = r["id"]
    ruta = "contenido/numeros/8B/enteros/ejercicios.json"
    if json.load(open(ruta))["ejercicios"] and "--forzar" not in sys.argv:
        sys.exit(f"{ruta} ya tiene ejercicios; no se sobrescribe")
    cab = dict(titulo="Números enteros", tema_corto="Números enteros", oa="OA 1",
               subtitulo="Multiplicación y división de números enteros")
    json.dump(dict(contenido=COD, banco=dict(cab, secciones=secs), ejercicios=ejs), open(ruta, "w"), ensure_ascii=False, indent=1)
    fig.guardar()
    eq = json.load(open("herramientas/migracion/equivalencias_8B.json"))
    eq["ejercicios"].update(equiv)
    json.dump(eq, open("herramientas/migracion/equivalencias_8B.json", "w"), ensure_ascii=False, indent=1)
    print(COD, len(ejs), "ejercicios")


if __name__ == "__main__":
    main()
