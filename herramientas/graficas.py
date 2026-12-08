"""graficas.py · Gráficas obligatorias en las guías teórico-prácticas.

Regla del motor: un contenido marcado en el catálogo con "graficos": true (funciones, rectas, sistemas, etc.) no
se arma como guía teórico-práctica sin gráficas. Cada uno de sus temas lleva:

  · el apartado «Construcción de gráficas»: pasos (tabla de valores, ubicar los puntos, trazar), un ejemplo con su
    tabla de valores y la gráfica dibujada al lado;
  · un ejercicio «Construye la gráfica»: tabla por completar y plano cartesiano vacío (estudiante); en la versión
    docente, el solucionario trae la tabla completa y la gráfica.

Los datos van en graficas.json de cada contenido (los arma herramientas/fabricas/figuras/graficas_funciones.py):

  {"contenido": "8B-ALG-AFIN", "bloques": [{"subtema": "8B-ALG-AFIN-01",
      "ejemplo":  {"enunciado": "...", "curvas": [{"f": "f(x)=2x-1", "expr": "2*(\\x)-1", "xs": [-1,0,1,2],
                    "sust": "2\\cdot{x}-1"}], "puntos": [[0,-1,"$(0,-1)$"]], "comentario": "..."},
      "practica": {"enunciado": "...", "curvas": [...]}}]}

curva: f (rótulo TeX sin $), expr (TikZ, variable (\\x)), xs (valores de la tabla; acepta "1/4"), dom ([a,b]
opcional, para dibujar), sust (opcional: cálculo con {x}), tabla (false: no lleva tabla), trazo ("recta", "curva"
o "puntos"). Opcionales del gráfico: xr, yr (si faltan se calculan), puntos [[x,y,rótulo]], extra (TikZ),
pasos (lista que reemplaza los pasos de siempre), pares [[x,y],...] (sin curva: solo ubicar puntos).
"""
import json
import math
import os
import re
from fractions import Fraction

import graficos_teoria as G

COLORES = ["uc", "naranjo", "verde", "gris"]


def cargar(carpeta):
    ruta = os.path.join(carpeta, "graficas.json")
    if not os.path.exists(ruta):
        return {}
    return {b["subtema"]: b for b in json.load(open(ruta, encoding="utf-8"))["bloques"]}


# ------------------------------------------------------------------ números
def _num(v):
    if isinstance(v, str):
        return Fraction(v)
    return Fraction(v).limit_denominator(1000) if isinstance(v, float) else Fraction(v)


def evaluar(expr, x):
    e = expr.replace(r"(\x)", "(x)").replace(r"\x", "x").replace("^", "**")
    f = {"math": math, "x": float(x), "ln": math.log, "log10": math.log10, "log2": math.log2, "sqrt": math.sqrt,
         "exp": math.exp, "abs": abs, "e": math.e}
    return eval(e, f)


def _exacto(v):
    """Fracción si el valor es (casi) racional sencillo; si no, None."""
    fr = Fraction(v).limit_denominator(64)
    return fr if abs(float(fr) - v) < 1e-9 else None


def fmt(v, dec=2):
    """Número en TeX: entero, fracción (\\tfrac) o decimal con coma."""
    fr = v if isinstance(v, Fraction) else _exacto(v)
    if fr is not None:
        if fr.denominator == 1:
            return str(fr.numerator)
        s = "-" if fr < 0 else ""
        return f"{s}\\tfrac{{{abs(fr.numerator)}}}{{{fr.denominator}}}"
    r = round(v, dec)
    return f"{r:.{dec}f}".rstrip("0").rstrip(".").replace(".", "{,}")


def _sust(plantilla, x):
    xs = fmt(x)
    if x < 0 or "frac" in xs:
        xs = f"\\left({xs}\\right)"
    return plantilla.replace("{x}", xs)


# ------------------------------------------------------------------ datos
def puntos_tabla(c):
    """[(x (Fraction), y (float))] de una curva."""
    out = []
    for x in c.get("xs", []):
        x = _num(x)
        out.append((x, evaluar(c["expr"], x)))
    return out


def _todos(g):
    pts = []
    for c in g.get("curvas", []):
        pts += [(float(x), y) for x, y in puntos_tabla(c)]
    pts += [(float(_num(p[0])), float(_num(p[1]))) for p in g.get("puntos", []) + g.get("pares", [])]
    return pts


def _paso_eje(span):
    """Separación de las marcas: 1 hasta 12 unidades; si no, 2, 5, 10, 20, 25, 50... para unas 8 marcas."""
    if span <= 12:
        return 1
    for p in (2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000):
        if span / p <= 9:
            return p
    return 10 ** len(str(int(span // 9)))


def rango(g):
    """xr, yr del gráfico: los de la ficha o los que encierran la tabla (y el origen) con un margen."""
    pts = _todos(g)
    xs = [x for x, _ in pts] or [0]
    ys = [y for _, y in pts] or [0]
    def r(a, b):
        p = _paso_eje(b - a)
        return [p * math.floor(a / p) - p, p * math.ceil(b / p) + p]
    xr = g.get("xr") or r(min(min(xs), 0), max(max(xs), 0))
    yr = g.get("yr") or r(min(min(ys), 0), max(max(ys), 0))
    return xr, yr


def grafico(g, vacio=False, ancho=6.2, alto=6.2):
    """TikZ del gráfico. vacio: solo el plano cartesiano (para que el estudiante dibuje)."""
    xr, yr = rango(g)
    dx, dy = xr[1] - xr[0], yr[1] - yr[0]
    if not g.get("escala_libre") and max(dx, dy) <= 16:
        # misma escala en los dos ejes y plano cuadrado (de al menos 8 unidades): la gráfica no queda angosta
        lado = max(dx, dy, 8)
        def ampliar(r, d):
            extra = lado - d
            izq = extra // 2
            return [r[0] - izq, r[1] + extra - izq]
        if not g.get("xr"):
            xr = ampliar(xr, dx)
        if not g.get("yr"):
            yr = ampliar(yr, dy)
        dx, dy = xr[1] - xr[0], yr[1] - yr[0]
    u = min(0.65, ancho / dx)
    uy = min(0.65, alto / dy)
    if not g.get("escala_libre") and 0.6 < u / uy < 1.67:
        u = uy = min(u, uy)
    fs, pts, lab = [], [], []
    if not vacio:
        for k, c in enumerate(g.get("curvas", [])):
            col = c.get("color") or COLORES[k % len(COLORES)]
            if c.get("trazo") != "puntos":
                fs.append((c["expr"], f"{col},line width=1.1pt", tuple(c["dom"]) if c.get("dom") else None))
            pts += [(float(x), y, "", "above") for x, y in puntos_tabla(c) if yr[0] <= y <= yr[1]]
            if c.get("ley", True):
                lab.append((0, 0, f"${c['f']}$", col))
        pts += [(float(_num(p[0])), float(_num(p[1])), "", "above") for p in g.get("pares", [])]
        pts += [(float(_num(p[0])), float(_num(p[1])), p[2] if len(p) > 2 else "", p[3] if len(p) > 3 else "above right")
                for p in g.get("puntos", [])]
    extra = "" if vacio else g.get("extra", "")
    if extra:  # lo agregado (asíntotas, y = x, flechas) no se sale del plano
        extra = rf"\begin{{scope}}\clip ({xr[0]},{yr[0]}) rectangle ({xr[1]},{yr[1]});" + extra + r"\end{scope}"
    if not vacio and g.get("pares") and g.get("unir"):
        extra += r"\draw[uc,line width=1pt] " + "--".join(f"({float(_num(a))},{float(_num(b))})" for a, b in g["pares"]) + ";"
    tz = G.graf(fs, xr, yr, pts, u=round(u, 3), uy=round(uy, 3), xt=_paso_eje(dx), yt=_paso_eje(dy), extra=extra,
                lab=lab if len(lab) > 1 or (lab and not vacio) else ())
    return tz


# ------------------------------------------------------------------ TeX
def _tabla(c, completa=True):
    """Tabla de valores vertical: x | f(x) | punto. completa=False: en blanco para el estudiante."""
    nombre = c.get("col") or (c["f"].split("=")[0].strip() if "=" in c["f"] else "y")
    filas = []
    for x, y in puntos_tabla(c):
        if completa:
            calc = (_sust(c["sust"], x) + " = ") if c.get("sust") else ""
            filas.append(f"${fmt(x)}$ & ${calc}{fmt(y)}$ & $({fmt(x)},\\,{fmt(y)})$")
        else:
            filas.append(f"${fmt(x)}$ & & $(\\quad\\ ,\\quad\\ )$")
    alto = r"\rule{0pt}{2.6ex}" if completa else r"\rule[-1.2ex]{0pt}{4.2ex}"
    col = "c" if completa else "p{2.6cm}"
    return (r"{\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|" + col + r"|c|}\hline"
            + f"$\\boldsymbol{{{c.get('var', 'x')}}}$ & $\\boldsymbol{{{nombre}}}$ & \\textbf{{Punto}}\\\\\\hline "
            + "".join(f"{alto}{f}\\\\\\hline " for f in filas) + r"\end{tabular}}")


def _tabla_pares(g, completa=True):
    filas = "".join(f"${fmt(_num(a))}$ & ${fmt(_num(b))}$\\\\\\hline " if completa else
                    r"\rule[-1.2ex]{0pt}{4.2ex} & \\\hline " for a, b in g["pares"])
    return (r"{\small\renewcommand{\arraystretch}{1.25}\begin{tabular}{|c|c|}\hline$\boldsymbol{x}$ & $\boldsymbol{y}$\\\hline "
            + filas + r"\end{tabular}}")


def _tablas(g, completa=True):
    ts = [(c, _tabla(c, completa)) for c in g.get("curvas", []) if c.get("tabla", True)]
    out = []
    for c, t in ts:
        cab = f"${c['f']}$" if len(ts) > 1 or not completa else ""
        out.append((r"{\small " + cab + r"}\\[2pt]" if cab else "") + t)
    if g.get("pares") and g.get("tabla_pares", True):
        out.append(_tabla_pares(g))
    return r"\\[6pt]".join(out)


def pasos(g):
    if g.get("pasos"):
        return g["pasos"]
    trazos = {c.get("trazo", "recta") for c in g.get("curvas", [])}
    if not g.get("curvas"):
        return ["Lee cada par ordenado $(x,y)$: el primer número se mide en el eje $X$ y el segundo en el eje $Y$.",
                "Ubica cada punto en el plano cartesiano y márcalo con un punto.",
                "Revisa que cada punto quede donde se cruzan las dos coordenadas."]
    trazo = ("une los puntos con una \\textbf{recta} y prolóngala más allá de ellos" if trazos == {"recta"} else
             "une los puntos con una \\textbf{curva suave}, sin trazos rectos entre ellos" if "puntos" not in trazos else
             "deja los puntos sueltos: la gráfica son solo esos puntos")
    return ["Elige valores para $x$ (incluye $x=0$ cuando se pueda) y calcula su imagen reemplazando en la regla: "
            "completa la \\textbf{tabla de valores}.",
            "Escribe cada par ordenado $(x,\\,y)$ y \\textbf{ubícalo} en el plano cartesiano.",
            f"Para trazar la gráfica, {trazo}. Rotúlala con el nombre de la función."]


def _lado(izq, der, wi=0.44, adapta=False):
    if adapta:  # el dibujo se achica si el bloque no cabe al pie (\edcabe en editorial.sty)
        der = r"\adjustbox{max totalheight=\edgrafmax}{" + der + "}"
    return (r"\par\noindent\begin{minipage}[c]{" + f"{wi}" + r"\linewidth}\centering " + izq + r"\end{minipage}\hfill"
            r"\begin{minipage}[c]{" + f"{0.98 - wi:.2f}" + r"\linewidth}\centering " + der + r"\end{minipage}\par")


COLORES_TEX = (r"\providecommand{\edgrafmax}{30cm}\providecolor{uc}{HTML}{1F4E79}\providecolor{tinta}{HTML}{1F2937}\providecolor{gris}{HTML}{6B7280}"
               r"\providecolor{naranjo}{HTML}{C2410C}\providecolor{verde}{HTML}{15803D}")
CAJA_SIMPLE = (r"\begin{tcolorbox}[colback=gray!5,colframe=gray!60,boxrule=0.5pt,arc=2pt,title={#},fonttitle=\bfseries\small]",
               r"\end{tcolorbox}")


def es_figura(g):
    """Tema de geometría: se construye una figura (pasos y dibujo), no una gráfica con tabla de valores."""
    return bool(g["ejemplo"].get("figura"))


def titulo(g):
    return "Construcción de figuras" if es_figura(g) else "Construcción de gráficas"


def instruccion(g):
    return ("Construcción de figuras: dibuja la figura en la cuadrícula siguiendo los pasos del ejemplo."
            if es_figura(g) else "Construcción de gráficas: completa la tabla y dibuja la gráfica en el plano.")


def _pasos_tex(ps):
    return (r"\begin{enumerate}[label=\textcolor{uc}{\textbf{\arabic*)}},itemsep=1pt,topsep=2pt,leftmargin=1.6em]"
            + "".join(f"\\item {p}" for p in ps) + r"\end{enumerate}")


def construccion(g, titulo_tex, caja=None):
    """Apartado «Construcción de gráficas» (o «de figuras») de un tema: pasos, ejemplo y el dibujo terminado."""
    e = g["ejemplo"]
    titulo_tex = titulo_tex.replace("Construcción de gráficas", titulo(g))
    ini, fin = caja or (r"\edcabe{\begin{edejemplo}{#}", r"\end{edejemplo}}")
    coment = (r"\par\smallskip " + e["comentario"] if e.get("comentario") else "")
    if es_figura(g):
        return [titulo_tex,
                ini.replace("#", "Ejemplo: construcción de la figura") + e["enunciado"] + r"\par\medskip"
                + _lado(r"\raggedright " + _pasos_tex(e["pasos"]), e["figura"], wi=0.5, adapta=True) + coment + fin]
    return [titulo_tex, _pasos_tex(pasos(e)),
            ini.replace("#", "Ejemplo: construcción de la gráfica") + e["enunciado"] + r"\par\medskip"
            + _lado(_tablas(e), grafico(e), adapta=True) + coment + fin]


def _cuadricula(alto):
    return (r"\par\smallskip\noindent\begin{tikzpicture}\draw[gray!28,very thin,step=0.5cm] (0,0) grid "
            f"(\\linewidth-1pt,{alto}cm);\\end{{tikzpicture}}")


def practica_enunciado(g):
    p = g["practica"]
    if es_figura(g):
        return p["enunciado"] + _cuadricula(p.get("alto", 6))
    return (p["enunciado"] + r"\par\smallskip"
            + _lado(_tablas(p, completa=False), grafico(p, vacio=True, ancho=7.5, alto=7.5), adapta=True))


def practica_solucion(g):
    p = g["practica"]
    if es_figura(g):
        return (r"\par\nopagebreak\begin{center}" + p["figura"] + r"\end{center}"
                + (p["comentario"] if p.get("comentario") else ""))
    return (r"\par\nopagebreak" + _lado(_tablas(p), grafico(p, ancho=5, alto=5), wi=0.5)
            + (p["comentario"] if p.get("comentario") else ""))


# ------------------------------------------------------------------ regla
def faltantes(cats, subtemas, graf):
    """Subtemas de contenidos con gráficos obligatorios que no tienen ejemplo y práctica de construcción."""
    marcados = {c["id"] for c in cats if c.get("graficos")}
    return [s for s in subtemas if s.rsplit("-", 1)[0] in marcados
            and not (graf.get(s, {}).get("ejemplo") and graf.get(s, {}).get("practica"))]


def revisar(g):
    """Errores de un bloque de graficas.json (para validar.py)."""
    errs = []
    for k in ("ejemplo", "practica"):
        x = g.get(k)
        if not x:
            errs.append(f"falta {k}")
            continue
        if not x.get("enunciado"):
            errs.append(f"{k}: falta enunciado")
        if x.get("figura") or (k == "practica" and g["ejemplo"].get("figura")):
            if not x.get("figura") or "tikzpicture" not in x["figura"]:
                errs.append(f"{k}: falta la figura (TikZ)")
            if k == "ejemplo" and len(x.get("pasos", [])) < 2:
                errs.append("ejemplo: la construcción necesita al menos 2 pasos")
            continue
        if not x.get("curvas") and not x.get("pares"):
            errs.append(f"{k}: sin curvas ni pares")
        xr, yr = rango(x)
        for c in x.get("curvas", []):
            try:
                for xv, yv in puntos_tabla(c):
                    if not (xr[0] <= float(xv) <= xr[1] and yr[0] <= yv <= yr[1]):
                        errs.append(f"{k}: el punto ({fmt(xv)}, {fmt(yv)}) de {c['f']} queda fuera del gráfico")
            except Exception as ex:  # noqa: BLE001
                errs.append(f"{k}: {c.get('f')}: no se puede evaluar ({ex})")
    return errs
