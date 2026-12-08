"""1M-GEO-HOM · Homotecia: ejercicios con figura sobre razones, perímetro y área, centro y razón, y modelos a escala."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from fractions import Fraction as Q

from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import n, pt, tz
from geo_dibujo import cuadricula
from b8_geo_iso import poli

FORMAS = [[(0, 0), (2, 0), (0, 2)], [(0, 0), (2, 0), (2, 1), (0, 1)], [(0, 0), (2, 0), (1, 2)], [(0, 0), (3, 0), (1, 2)], [(0, 0), (2, 0), (2, 2), (0, 1)]]


def fr(q):
    q = Q(q)
    return str(q.numerator) if q.denominator == 1 else f"\\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def area(ps):
    return abs(sum(ps[i][0] * ps[(i + 1) % len(ps)][1] - ps[(i + 1) % len(ps)][0] * ps[i][1] for i in range(len(ps)))) / 2


def homo(ps, O, k):
    return [(O[0] + k * (x - O[0]), O[1] + k * (y - O[1])) for x, y in ps]


# ================================================================== 01 · Razones y proporciones
@plantilla("Razón entre segmentos", "Escribe la razón entre los segmentos y simplifícala.", habilidad="Representar")
def h01_segmentos(r, F, dif):
    a, b = r.sample([2, 3, 4, 6, 8, 9, 10], 2)
    s = [cuadricula([], 6, ejes=False), f"\\draw[line width=1.6pt] (-5,3) -- ({-5 + a},3) node[midway, above, font=\\small] {{$AB$}};",
         f"\\draw[line width=1.6pt, dashed] (-5,-1) -- ({-5 + b},-1) node[midway, above, font=\\small] {{$CD$}};"]
    m = F(tz(s, 0.4))
    g = Q(a, b)
    return {"enunciado": enun("Cada cuadrito mide $1$ cm.", m, ["Escribe la razón $AB:CD$ y simplifícala.", "¿Cuántas veces cabe $CD$ en $AB$?"]),
            "solucion": sol(f"${a}:{b}={ro(f'{g.numerator}:{g.denominator}')}$", f"${ro(fr(g))}$"), "dificultad": "B"}


@plantilla("Rectángulos proporcionales", "Usa una proporción para encontrar el lado que falta.", actividad="numero_que_falta", habilidad="Resolver problemas")
def h01_rect(r, F, dif):
    a, b = r.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5)])
    k = r.choice([Q(3, 2), 2, Q(5, 2), 3])
    A, B = a * k, b * k
    if Q(A).denominator != 1 or Q(B).denominator != 1:
        return None
    u = 0.32
    s = [f"\\draw[fig] (0,0) rectangle ({n(u * b * 2)},{n(u * a * 2)});", f"\\node[below] at ({n(u * b)},0) {{${2 * b}$}};", f"\\node[left] at (0,{n(u * a)}) {{${2 * a}$}};",
         f"\\draw[fig] ({n(u * b * 2 + 1)},0) rectangle ({n(u * b * 2 + 1 + u * B * 2)},{n(u * A * 2)});", f"\\node[below] at ({n(u * b * 2 + 1 + u * B)},0) {{${2 * B}$}};",
         f"\\node[right] at ({n(u * b * 2 + 1 + u * B * 2)},{n(u * A)}) {{$x$}};"]
    m = F(tz(s, 0.7))
    return {"enunciado": enun("Los rectángulos son proporcionales (sus lados están en la misma razón). Encuentra $x$.", m),
            "solucion": f"$\\dfrac{{{2 * a}}}{{{2 * b}}}=\\dfrac{{x}}{{{2 * B}}}\\Rightarrow x={ro(2 * A)}$", "dificultad": "M"}


@plantilla("Dividir un segmento en una razón", "Usa la razón para calcular las partes del segmento.", habilidad="Resolver problemas")
def h01_division(r, F, dif):
    p, q = r.choice([(1, 2), (2, 3), (3, 2), (1, 3), (3, 4), (2, 5)])
    L = (p + q) * r.choice([2, 3, 4, 5])
    W = 5.0
    s = [f"\\draw[thick] (0,0) -- ({W},0);", "\\fill (0,0) circle (1.5pt) node[below] {$A$};", f"\\fill ({W},0) circle (1.5pt) node[below] {{$B$}};",
         f"\\fill ({n(W * p / (p + q))},0) circle (1.5pt) node[below] {{$P$}};"]
    for i in range(1, p + q):
        s.append(f"\\draw ({n(W * i / (p + q))},-0.08) -- ({n(W * i / (p + q))},0.08);")
    s.append(f"\\draw[<->] (0,0.4) -- ({W},0.4) node[midway, above] {{${L}$ cm}};")
    m = F(tz(s))
    return {"enunciado": enun(f"El punto $P$ divide a $AB$ en la razón $AP:PB={p}:{q}$.", m, ["¿Cuánto mide $AP$?", "¿Cuánto mide $PB$?"]),
            "solucion": sol(f"$\\dfrac{{{p}}}{{{p + q}}}\\cdot{L}={ro(L * p // (p + q))}$ cm", f"${ro(L * q // (p + q))}$ cm"), "dificultad": "M"}


# ================================================================== 04 · Propiedades: perímetro y área
@plantilla("Área de la imagen en la cuadrícula", "Cuenta el área de la figura y de su imagen y compara con la razón.", habilidad="Representar")
def h04_cuadricula(r, F, dif):
    ps = [(x - 4, y - 4) for x, y in r.choice(FORMAS)]
    k = 2
    O = (-5, -5)
    im = homo(ps, O, k)
    if max(max(x, y) for x, y in im) > 6:
        return None
    s = [cuadricula([], 6, ejes=False)] + poli(ps) + poli(im, "img") + [f"\\fill {pt(O)} circle (4pt) node[below left, font=\\small] {{$O$}};"]
    for p_, q_ in zip(ps, im):
        s.append(f"\\draw[aux] {pt(O)} -- {pt(q_)};")
    m = F(tz(s, 0.4))
    A = area(ps)
    return {"enunciado": enun("La figura segmentada es la imagen de la otra por una homotecia de centro $O$ y razón $k=2$.", m,
            ["Calcula el área de cada figura (en cuadritos).", "¿Cuántas veces mayor es el área de la imagen?"]),
            "solucion": sol(f"${ro(str(A).replace('.0', '').replace('.', '{,}'))}$ y ${ro(str(4 * A).replace('.0', '').replace('.', '{,}'))}$", f"${ro(4)}=k^2$ veces"), "dificultad": "M"}


@plantilla("Perímetro y área con la razón", "Usa que el perímetro se multiplica por $|k|$ y el área por $k^2$.", habilidad="Resolver problemas")
def h04_razon(r, F, dif):
    from b7_geo_tri import fig_tri, por_lados
    # triángulos de área entera: el área se calcula (Herón), nunca se elige al azar (error detectado por el docente)
    a, b, c = r.choice([(3, 4, 5), (5, 5, 6), (5, 5, 8), (6, 8, 10), (5, 12, 13)])
    k = r.choice([Q(1, 2), 2, 3, Q(3, 2)])
    P = a + b + c
    sp = Q(P, 2)
    A0 = int(round(float(sp * (sp - a) * (sp - b) * (sp - c)) ** 0.5))
    assert A0 * A0 == sp * (sp - a) * (sp - b) * (sp - c)
    m = F(fig_tri(por_lados(a, b, c), lados={("B", "C"): f"{a}\\text{{ cm}}", ("C", "A"): f"{b}\\text{{ cm}}", ("A", "B"): f"{c}\\text{{ cm}}"}))
    return {"enunciado": enun(f"El triángulo tiene área ${A0}\\text{{ cm}}^2$. Se le aplica una homotecia de razón $k={fr(k)}$.", m, ["¿Cuál es el perímetro de la imagen?", "¿Cuál es su área?"]),
            "solucion": sol(f"${fr(k)}\\cdot{P}={ro(str(float(k * P)).replace('.0', '').replace('.', '{,}'))}$ cm", f"$\\left({fr(k)}\\right)^2\\cdot{A0}={ro(str(float(k * k * A0)).replace('.0', '').replace('.', '{,}'))}\\text{{ cm}}^2$"),
            "dificultad": "M"}


@plantilla("Detecta el error: el área con la razón", "Explica el error sobre el área de la imagen y corrígelo.", actividad="detecta_el_error", habilidad="Argumentar")
def h04_error(r, F, dif):
    a = r.choice([2, 3, 4])
    k = r.choice([2, 3])
    u = 0.35
    s = [f"\\draw[fig] (0,0) rectangle ({n(u * a)},{n(u * a)});", f"\\node[below] at ({n(u * a / 2)},0) {{${a}$ cm}};",
         f"\\draw[img] ({n(u * a + 0.8)},0) rectangle ({n(u * a + 0.8 + u * k * a)},{n(u * k * a)});", f"\\node[below] at ({n(u * a + 0.8 + u * k * a / 2)},0) {{${k * a}$ cm}};"]
    m = F(tz(s))
    nom = r.choice(NOMBRES)
    return {"enunciado": enun(f"El cuadrado segmentado es la imagen del otro con razón $k={k}$. {nom} dice que su área es ${k}$ veces la del original.", m),
            "solucion": f"El área se multiplica por $k^2$: ${a * a}\\text{{ cm}}^2\\to{ro(f'{k * k * a * a}\\text{{ cm}}^2')}$, es decir, ${k * k}$ veces.", "dificultad": "M"}


# ================================================================== 05 · Encontrar el centro y la razón
@plantilla("Encontrar el centro de homotecia", "Une los vértices correspondientes para encontrar el centro y calcula la razón.", habilidad="Representar")
def h05_centro(r, F, dif):
    ps = [(x, y) for x, y in r.choice(FORMAS)]
    O = (r.randint(-5, -3), r.randint(-5, -3))
    k = r.choice([2, 3]) if max(max(x, y) for x, y in r.choice(FORMAS)) <= 2 else 2
    base = [(O[0] + 1 + x, O[1] + 1 + y) for x, y in ps]
    im = homo(base, O, k)
    if max(max(x, y) for x, y in im) > 6:
        return None
    s = [cuadricula([], 6, ejes=True, numeros=True)] + poli(base) + poli(im, "img")
    m = F(tz(s, 0.4))
    return {"enunciado": enun("La figura segmentada es la imagen de la otra por una homotecia.", m, ["Encuentra las coordenadas del centro.", "¿Cuál es la razón?"]),
            "solucion": sol(f"${ro(f'({O[0]},{O[1]})')}$ (donde se cortan las rectas que unen vértices correspondientes)", f"$k={ro(k)}$"), "dificultad": "A"}


@plantilla("Razón negativa", "Determina el signo y el valor de la razón de la homotecia.", habilidad="Argumentar")
def h05_negativa(r, F, dif):
    ps = r.choice(FORMAS)
    O = (0, 0)
    base = [(x + 1, y + 1) for x, y in ps]
    k = r.choice([-1, -2])
    im = homo(base, O, k)
    if min(min(x, y) for x, y in im) < -6:
        return None
    s = [cuadricula([], 6, numeros=True)] + poli(base) + poli(im, "img") + ["\\fill (0,0) circle (4pt) node[above left, font=\\small] {$O$};"]
    for p_, q_ in zip(base, im):
        s.append(f"\\draw[aux] {pt(p_)} -- {pt(q_)};")
    m = F(tz(s, 0.4))
    return {"enunciado": enun("La figura segmentada es la imagen de la otra por una homotecia de centro $O$.", m, ["¿La razón es positiva o negativa? ¿Cómo lo sabes?", "¿Cuál es su valor?"]),
            "solucion": sol(f"{ro('negativa')}: la imagen queda al otro lado de $O$ y dada vuelta", f"$k={ro(k)}$"), "dificultad": "A"}


# ================================================================== 06 · Modelos a escala y problemas
@plantilla("Plano de una casa a escala", "Usa la escala para calcular medidas reales.", actividad="problema_rutinario", habilidad="Resolver problemas")
def h06_plano(r, F, dif):
    esc = r.choice([50, 100, 200])
    a, b, c = r.choice([(6, 4, 3), (8, 5, 4), (7, 4, 3), (5, 3, 2)])
    u = 0.5
    s = [f"\\draw[thick] (0,0) rectangle ({n(u * a)},{n(u * b)});", f"\\draw[thick] ({n(u * c)},0) -- ({n(u * c)},{n(u * b)});",
         f"\\node[font=\\small] at ({n(u * c / 2)},{n(u * b / 2)}) {{Pieza}};", f"\\node[font=\\small] at ({n(u * (a + c) / 2)},{n(u * b / 2)}) {{Living}};",
         f"\\node[below] at ({n(u * c / 2)},0) {{${c}$ cm}};", f"\\node[below] at ({n(u * a / 2)},-0.45) {{${a}$ cm}};", f"\\node[left] at (0,{n(u * b / 2)}) {{${b}$ cm}};",
         f"\\node[font=\\small, anchor=west] at ({n(u * a + 0.2)},{n(u * b)}) {{Escala $1:{esc}$}};"]
    m = F(tz(s))
    real = lambda v: v * esc / 100  # noqa: E731
    D = lambda v: str(v).replace(".0", "").replace(".", "{,}")  # noqa: E731
    return {"enunciado": enun("El plano está dibujado a escala.", m, ["¿Cuáles son las medidas reales de la pieza?", "¿Cuál es el área real del living?"]),
            "solucion": sol(f"${ro(D(real(c)))}$ m por ${ro(D(real(b)))}$ m", f"${D(real(a - c))}\\cdot{D(real(b))}={ro(D(round(real(a - c) * real(b), 2)) + '\\text{ m}^2')}$"), "dificultad": "M"}


@plantilla("Distancia en un mapa", "Usa la barra de escala del mapa para calcular la distancia real.", actividad="problema_rutinario", habilidad="Resolver problemas")
def h06_mapa(r, F, dif):
    km = r.choice([2, 5, 10, 20])
    a, b = r.choice([(4, 3), (3, 4), (8, 6), (6, 8)])
    u = 0.42
    s = [f"\\draw[gray!40, very thin] (0,0) grid[step={u}] ({n(u * 10)},{n(u * 9)});", f"\\fill ({n(u)},{n(u)}) circle (2.5pt) node[below, font=\\small] {{A}};",
         f"\\fill ({n(u * (1 + a))},{n(u * (1 + b))}) circle (2.5pt) node[above, font=\\small] {{B}};",
         f"\\draw[dashed] ({n(u)},{n(u)}) -- ({n(u * (1 + a))},{n(u * (1 + b))});",
         f"\\draw[line width=2pt] ({n(u * 7)},-0.35) -- ({n(u * 8)},-0.35);", f"\\node[right, font=\\small] at ({n(u * 8)},-0.35) {{${km}$ km}};"]
    m = F(tz(s))
    c = 5 if a + b == 7 else 10
    return {"enunciado": enun("En el mapa, el lado de cada cuadrito corresponde a la barra de escala.", m,
            ["¿Cuántos lados de cuadrito mide el segmento AB? (usa Pitágoras con los catetos de la cuadrícula)", "¿Cuál es la distancia real en línea recta?"]),
            "solucion": sol(f"$\\sqrt{{{a}^2+{b}^2}}={ro(c)}$", f"${c}\\cdot{km}={ro(c * km)}$ km"), "dificultad": "M"}


def D2(v):
    return str(round(v, 2)).replace(".0", "").replace(".", "{,}")


@plantilla("La sombra del proyector", "Usa la homotecia con centro en la luz para calcular el tamaño de la sombra.", actividad="problema_rutinario", habilidad="Modelar")
def h06_sombra(r, F, dif):
    d1, d2 = r.choice([(1, 3), (2, 5), (1, 4), (2, 6)])
    h = r.choice([10, 20, 30])
    k = Q(d2, d1)
    u = 4.6 / d2
    H = 0.9
    s = ["\\fill (0,0) circle (3pt) node[left, font=\\small] {luz};", f"\\draw[line width=2pt] ({n(u * d1)},{n(-H / 2)}) -- ({n(u * d1)},{n(H / 2)});",
         f"\\draw[line width=2pt, gray] ({n(u * d2)},{n(-H / 2 * float(k))}) -- ({n(u * d2)},{n(H / 2 * float(k))});",
         f"\\draw[aux] (0,0) -- ({n(u * d2)},{n(H / 2 * float(k))}) (0,0) -- ({n(u * d2)},{n(-H / 2 * float(k))});",
         f"\\draw[<->] (0,{n(-H / 2 * float(k) - 0.3)}) -- ({n(u * d1)},{n(-H / 2 * float(k) - 0.3)}) node[midway, below, font=\\small] {{${d1}$ m}};",
         f"\\draw[<->] (0,{n(-H / 2 * float(k) - 0.85)}) -- ({n(u * d2)},{n(-H / 2 * float(k) - 0.85)}) node[midway, below, font=\\small] {{${d2}$ m}};",
         f"\\node[right, font=\\small] at ({n(u * d1)},{n(H / 2)}) {{${h}$ cm}};", f"\\node[right, font=\\small] at ({n(u * d2)},0) {{pared}};"]
    m = F(tz(s))
    return {"enunciado": enun("Un objeto de la figura proyecta su sombra en la pared. La luz es el centro de una homotecia.", m, ["¿Cuál es la razón de la homotecia?", "¿Cuánto mide la sombra?"]),
            "solucion": sol(f"$k=\\dfrac{{{d2}}}{{{d1}}}={ro(fr(k))}$", f"${fr(k)}\\cdot{h}={ro(str(float(k * h)).replace('.0', '').replace('.', '{,}'))}$ cm"), "dificultad": "M"}


PLANTILLAS = {
    "01": [h01_segmentos, h01_rect, h01_division],
    "04": [h04_cuadricula, h04_razon, h04_error],
    "05": [h05_centro, h05_negativa],
    "06": [h06_plano, h06_mapa, h06_sombra],
}
