"""equilibrio_geo.py · Preguntas de alternativas que equilibran los bancos de geometría (01-12-2026).

El análisis de los bancos de geometría mostró tres desequilibrios: pocas preguntas fáciles en Semejanza,
Isometrías, Circunferencia (3° medio) y Cono y pirámide; pocas difíciles en Ángulos y Triángulos; y muy pocas
de Representar y Argumentar. Esta fábrica agrega preguntas escritas para eso (datos en equilibrio_geo_datos.py),
con la clave comprobada por código (verificado: false en las afirmaciones conceptuales) y revision.estado pendiente.

No modifica ninguna pregunta existente. Lo agregado lleva "origen": "equilibrio_geo", códigos SM501 en adelante y
figuras <contenido>-EQnnn. Las fábricas graficos_complemento.py y ampliacion_120.py no cuentan estas preguntas.
Es idempotente: al volver a ejecutarlo reemplaza solo lo de este origen y conserva la revisión de lo que no cambió.

Uso (desde la raíz):  python3 herramientas/fabricas/ampliacion/equilibrio_geo.py      Después: python3 herramientas/validar.py
"""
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
import collections
import json
import os
import re
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import evaluaciones_docente as ED  # noqa: E402  (verificación, carpetas y orden del banco)
from equilibrio_geo_datos import FIGS, PREGUNTAS  # noqa: E402

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
ORIGEN = "equilibrio_geo"
PRIMER_ID = 501


def escribir_figuras():
    patron = re.compile(r"^[0-9][BM]-[A-Z]+-[A-Z]+-EQ\d{3}\.(tex|svg)$")
    for p in rutas.figuras(".tex") + rutas.figuras(".svg"):
        f = os.path.basename(p)
        if patron.match(f) and f.rsplit(".", 1)[0] not in FIGS:
            os.remove(p)
    cambiadas = []
    for k, tz in FIGS.items():
        texto = "\\begin{center}" + tz + "\\end{center}\n"
        ruta = rutas.figura(k, ".tex", crear=True)
        if not (os.path.exists(ruta) and open(ruta, encoding="utf-8").read() == texto and os.path.exists(rutas.figura(k, ".svg"))):
            with open(ruta, "w", encoding="utf-8") as fh:
                fh.write(texto)
            cambiadas.append(k)
    if cambiadas:
        subprocess.run([sys.executable, f"{RAIZ}/herramientas/figuras_svg.py", *cambiadas], check=True)
    print(f"Figuras: {len(FIGS)} ({len(cambiadas)} nuevas o cambiadas)")


def main():
    escribir_figuras()
    por_cod = collections.defaultdict(list)
    for q in PREGUNTAS:
        q["verificado"] = ED.verificar(q)
        por_cod[q["cod"]].append(q)
    total = 0
    for cod, qs in sorted(por_cod.items()):
        ruta = f"{ED.carpeta_de(cod)}/items.json"
        with open(ruta, encoding="utf-8") as f:
            di = json.load(f)
        resto = [i for i in di["items"] if i.get("origen") != ORIGEN]
        previas = {i["id"]: i for i in di["items"] if i.get("origen") == ORIGEN}
        claves = collections.Counter(i["clave"] for i in resto if i["tipo"] == "seleccion_multiple")
        nuevos = []
        for n, q in enumerate(qs):
            alts, err, k = list(q["alts"]), list(q["err"]), q["k"]
            if not q.get("fijo"):
                j = "ABCD".index(min("ABCD", key=lambda L: (claves[L], L)))
                alts[k], alts[j] = alts[j], alts[k]
                err[k], err[j] = err[j], err[k]
                k = j
            claves["ABCD"[k]] += 1
            item = {"id": f"{cod}-SM{PRIMER_ID + n}", "subtema": f"{cod}-{q['sub']}", "tipo": "seleccion_multiple",
                    "dificultad": q["dif"], "enunciado": q["en"], "alternativas": alts, "clave": "ABCD"[k],
                    "errores": {"ABCD"[i]: err[i] for i in range(4) if i != k},
                    "habilidad": q["hab"], "habilidad_verificada": False, "verificado": q["verificado"],
                    "revision": {"estado": "pendiente", "fecha": "", "obs": q.get("nota", "")},
                    "origen": ORIGEN, "fuente": q["fuente"]}
            antes = previas.get(item["id"])
            if antes and all(antes.get(c) == item[c] for c in ("enunciado", "alternativas", "clave")):
                item["revision"] = antes["revision"]
            nuevos.append(item)
        di["items"] = ED.ordenar(cod, resto + nuevos)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(di, f, ensure_ascii=False, indent=1)
            f.write("\n")
        total += len(nuevos)
        print(f"{cod}: {len(nuevos)} preguntas")
    print(f"Total: {total} preguntas para equilibrar geometría")


if __name__ == "__main__":
    main()
