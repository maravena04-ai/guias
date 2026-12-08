"""arreglar_trazos.py · Repara la leyenda y los trazos de gráficos ya escritos (regla 45, revisión del 08-12-2026).

Las fábricas antiguas (algebra_graficos.py, graficos_complemento.py, ampliaciones) dibujaban la muestra de la leyenda
siempre como línea continua y a veces distinguían dos curvas solo por el color o el grosor. Esas fábricas ya no se
pueden volver a correr sin rehacer el banco, así que este script corrige el .tex de cada figura en su lugar:

- cada curva con nombre queda con un trazo propio (continuo, segmentado o punteado);
- la muestra de la leyenda dibuja el trazo de su curva.

Solo toca figuras que revisar_graficos.py marca y en las que puede emparejar sin dudas cada nombre de la leyenda con
su curva (curvas en el mismo orden que la leyenda). Después hay que regenerar los SVG (figuras_svg.py).

Uso (desde la raíz):  python3 herramientas/fabricas/figuras/arreglar_trazos.py [--escribir]
"""
import os
import re
import sys

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path[:0] = [os.path.join(RAIZ, "herramientas"), os.path.join(RAIZ, "herramientas", "fabricas", "base")]
import rutas  # noqa: E402
import revisar_graficos as RG  # noqa: E402
from alg_graficos import _MUESTRA  # noqa: E402

TRAZOS = ["", ", dashed", ", dash pattern=on 1.2pt off 1.8pt"]
_LEY = re.compile(r"\\textcolor\{([^}]*)\}\{((?:\\rule\[[^\]]*\]\{[^}]*\}\{[^}]*\}(?:\\hspace\{[^}]*\})?)+)\}\\,")
_DRAW = re.compile(r"\\draw\[([^\]]*)\](\s*(?:\([-\d.]+,[-\d.]+\)\s*--\s*){5,}\([-\d.]+,[-\d.]+\))")


def _trazo(st):
    return ", dashed" if "dashed" in st else (TRAZOS[2] if "dash pattern" in st else "")


def arreglar_panel(p):
    ley = list(_LEY.finditer(p))
    if len(ley) < 2:
        return p, False
    # curvas: tramos consecutivos con el mismo estilo son una curva (las ramas no se separan)
    curvas = []
    for d in _DRAW.finditer(p):
        st = d.group(1)
        if "gray!" in st or "line width" not in st:  # la cuadrícula y los ejes no son curvas
            continue
        if curvas and curvas[-1]["st"] == st:
            curvas[-1]["tramos"].append(d)
        else:
            curvas.append({"st": st, "tramos": [d]})
        curvas[-1]["fin"] = d.end()
    # unir curvas del mismo estilo separadas solo por espacios
    if len(curvas) != len(ley) or any(c["st"].split(",")[0].strip() != l.group(1) for c, l in zip(curvas, ley)):
        return p, False
    usados, cambios = [], {}
    for i, c in enumerate(curvas):
        t = _trazo(c["st"])
        if t in usados:
            t = next(x for x in TRAZOS if x not in usados)
            cambios[i] = t
        usados.append(t)
        c["nuevo"] = t
    # reescribe de atrás hacia adelante
    reemplazos = []
    for i, c in enumerate(curvas):
        if i in cambios:
            base = re.sub(r",\s*dashed|,\s*dash pattern=[^,\]]*", "", c["st"])
            for d in c["tramos"]:
                reemplazos.append((d.start(1), d.end(1), base + c["nuevo"]))
    for i, l in enumerate(ley):
        reemplazos.append((l.start(2), l.end(2), _MUESTRA[curvas[i]["nuevo"]]))
    for a, b, txt in sorted(reemplazos, reverse=True):
        p = p[:a] + txt + p[b:]
    return p, True


def arreglar(tex):
    partes = re.split(r"(\\begin\{scope\}\[shift=)", tex)
    out, cambio = [], False
    for parte in partes:
        nueva, c = arreglar_panel(parte) if not parte.startswith("\\begin{scope}[shift=") else (parte, False)
        out.append(nueva)
        cambio |= c
    return "".join(out), cambio


def main():
    escribir = "--escribir" in sys.argv
    hechos, quedan = [], []
    for f in rutas.figuras(".tex"):
        t = open(f, encoding="utf-8").read()
        prob = RG.problemas(t)
        if not any("leyenda" in x for x in prob):
            continue
        nuevo, c = arreglar(t)
        cod = os.path.basename(f)[:-4]
        if c and not any("leyenda" in x for x in RG.problemas(nuevo)):
            hechos.append(cod)
            if escribir:
                open(f, "w", encoding="utf-8").write(nuevo)
        else:
            quedan.append(cod)
    print(f"reparadas: {len(hechos)} · sin reparar: {len(quedan)} {quedan}")
    open("/tmp/trazos_reparados.txt", "w").write("\n".join(hechos))


if __name__ == "__main__":
    main()
