"""Menú de aprobación de tiempo y espacio estimados (herramientas/web/estimar.py), para el generador de guías.

Una tarjeta por contenido con una fila por sección: cuántos ejercicios tiene, los minutos estimados (mediana y rango),
el espacio de respuesta que más se repite y dos ejemplos. El docente comenta solo las secciones que quiere ajustar
(por ejemplo «S03: 3 min, espacio medio»); los ajustes van a curriculo/app/estimaciones.json.

Uso (desde la raíz):  python3 herramientas/aprobacion/menu_estimaciones.py  -> salida/menu_estimaciones.html"""
import collections
import json
import os
import random
import statistics
import sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # HERRAMIENTAS_EN_PATH: módulos de herramientas/

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web"))
from menu_aprobacion_algebra import web  # noqa: E402
from estimar import estimar, secciones_de  # noqa: E402

NIV = {"7B": "7° básico", "8B": "8° básico", "1M": "1° medio", "2M": "2° medio", "3M": "3° medio", "4M": "4° medio"}
ESP = {"linea": "una línea", "corto": "3 líneas", "medio": "6 líneas", "largo": "media página",
       "recta": "recta numérica", "grafico": "plano con cuadrícula"}
LEAD = ("Para que la página diga cuánto dura una guía y deje espacio para responder, cada ejercicio tiene minutos "
        "estimados y un espacio de respuesta: <b>una línea</b>, <b>3 líneas</b>, <b>6 líneas</b>, <b>media página</b>, "
        "<b>recta numérica</b> o <b>plano con cuadrícula</b>. Son estimaciones según el tipo de actividad, la dificultad y "
        "lo que pide la instrucción, pensadas para un estudiante promedio del nivel. Comenta solo las secciones que "
        "quieras ajustar, por ejemplo «S03: 3 min, 6 líneas», y aprueba el resto con «Aprobar las pendientes que se ven».")


def fmt(m):
    return (f"{m:.1f}".rstrip("0").rstrip(".")).replace(".", ",")


def main():
    random.seed(11)
    G = []
    for eje in ("algebra", "numeros"):
        cat = json.load(open(f"curriculo/{eje}.json", encoding="utf-8"))
        for c in cat["contenidos"]:
            J = json.load(open(os.path.join(c["carpeta"], "ejercicios.json"), encoding="utf-8"))
            S = secciones_de(J)
            tit = {s["n"]: s["titulo"] for s in J["banco"]["secciones"]}
            por = collections.defaultdict(list)
            for e in J["ejercicios"]:
                por[e["seccion"]].append((e, estimar(e, S.get(e["seccion"], ""), f"{c['id']}-S{e['seccion']:02d}")))
            filas, total = [], []
            for n in sorted(por):
                v = por[n]
                ms = [x["minutos"] for _, x in v]
                total += ms
                esp = collections.Counter(x["espacio"] for _, x in v).most_common()
                otros = f" (y {', '.join(ESP[k] for k, _ in esp[1:])})" if len(esp) > 1 else ""
                rango = fmt(min(ms)) if min(ms) == max(ms) else f"{fmt(min(ms))} a {fmt(max(ms))}"
                ej = random.sample(v, min(2, len(v)))
                ejs = "".join(f'<span class="sol">{web(e["enunciado"])} · <b>{fmt(x["minutos"])} min, {ESP[x["espacio"]]}</b></span>'
                              for e, x in ej)
                filas.append(f'<li><b>S{n:02d} · {web(tit.get(n, ""))}</b> · {len(v)} ejercicios'
                             + (f'<br><i>{web(S.get(n, ""))}</i>' if S.get(n) else "")
                             + f'<br>Minutos: <b>{rango}</b> (mediana {fmt(statistics.median(ms))}) · Espacio: '
                               f'<b>{ESP[esp[0][0]]}</b>{otros}{ejs}</li>')
            G.append({"id": f"EST-{c['id']}", "tipo": "libre", "contenido": c["id"], "nivel": c["nivel"], "tema": c["titulo"],
                      "titulo": "Tiempo y espacio · " + web(c["titulo"]), "sub": NIV[c["nivel"]], "origen": eje,
                      "etiquetas": [f"{len(por)} secciones", f"mediana {fmt(statistics.median(total))} min por ejercicio"],
                      "html": f'<ol class="ej">{"".join(filas)}</ol>', "borrador": "", "ids": [f"{c['id']}-S{n:02d}" for n in por]})
    plantilla = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "menu_aprobacion_plantilla.html"), encoding="utf-8").read()
    ori = '[["todas", "Todo"], ["ficha", "De las fichas"], ["nueva", "Nuevas"]]'
    assert ori in plantilla
    datos = json.dumps(G, ensure_ascii=False).replace("</", "<\\/")
    pagina = (plantilla.replace("__NOMBRE__", "Tiempo y espacio").replace("__TITULO__", "Generador · tiempo y espacio estimados")
              .replace("__LEAD__", LEAD).replace("__DATOS__", datos)
              .replace(ori, '[["todas", "Todo"], ["algebra", "Álgebra"], ["numeros", "Números"]]'))
    os.makedirs("salida", exist_ok=True)
    ruta = "salida/menu_estimaciones.html"
    open(ruta, "w", encoding="utf-8").write(pagina)
    print(ruta, len(G), "tarjetas", os.path.getsize(ruta) // 1024, "KB")


if __name__ == "__main__":
    main()
