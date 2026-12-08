"""geo_comun.py · Dibujos de geometría para las plantillas de figuras_ejercicios.py (estilo geo de modopaes.sty).

Las figuras respetan las medidas del enunciado y se leen en blanco y negro (regla 31): las zonas se distinguen por
rótulo o trama, no solo por color."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from geo_dibujo import angulo, coord, n, polar, pt, rot, rot_dir, tz, vertices  # noqa: F401


def gms(g, m=0):
    """Ángulo en grados y minutos para LaTeX: 35°20'."""
    return f"{g}^\\circ" + (f"\\,{m}'" if m else "")


def rayos(angs, r=2.4, nombres=None, textos=None, radios=None):
    """Rayos desde O con los ángulos dados (grados, en orden); textos[i] rotula el ángulo entre el rayo i y el i+1."""
    nombres = nombres or [chr(65 + i) for i in range(len(angs))]
    P = {"O": (0.0, 0.0)}
    for k, a in zip(nombres, angs):
        P[k] = polar(a, r)
    s = [coord(**P)]
    for k in nombres:
        s.append(f"\\draw (O) -- ({k});")
        s.append(rot(k, P[k], P["O"], 0.3))
    s.append("\\fill (O) circle (1.3pt);" + rot("O", (0, 0), polar((angs[0] + angs[-1]) / 2, 1), 0.32))
    for i, t in enumerate(textos or []):
        if t:
            rad = (radios or [None] * len(angs))[i] or f"{7 + 3 * (i % 2)}mm"
            s.append(angulo(nombres[i], "O", nombres[i + 1], P, t, radio=rad))
    return s


def rect_cotas(x0, y0, a, b, ta=None, tb=None, estilo="fig"):
    """Rectángulo a x b con sus medidas escritas afuera."""
    s = [f"\\draw[{estilo}] ({n(x0)},{n(y0)}) rectangle ({n(x0 + a)},{n(y0 + b)});"]
    if ta is not None:
        s.append(f"\\node[below] at ({n(x0 + a / 2)},{n(y0)}) {{${ta}$}};")
    if tb is not None:
        s.append(f"\\node[right] at ({n(x0 + a)},{n(y0 + b / 2)}) {{${tb}$}};")
    return s


def cota(p, q, texto, lado=1, d=0.3):
    """Medida de un segmento pq escrita a un costado (lado=1 izquierda del recorrido p->q, -1 derecha)."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    m = ((p[0] + q[0]) / 2 - lado * d * dy / L, (p[1] + q[1]) / 2 + lado * d * dx / L)
    return f"\\node[inner sep=1pt] at {pt(m)} {{${texto}$}};"


def cuadricula(w, h, paso=0.5):
    return f"\\draw[gray!35, very thin] (0,0) grid[step={n(paso)}] ({n(w * paso)},{n(h * paso)});"


def celdas(cs, paso=0.5, x0=0.0, estilo="fig"):
    """Figura formada por cuadraditos (lista de (col, fila)) sobre una cuadrícula."""
    return [f"\\draw[{estilo}] ({n(x0 + c * paso)},{n(f * paso)}) rectangle ++({n(paso)},{n(paso)});" for c, f in cs]


def reloj(h, m, r=1.2):
    s = [f"\\draw[thick] (0,0) circle ({n(r)});"]
    for k in range(12):
        a = 90 - 30 * k
        s.append(f"\\draw {pt(polar(a, r * 0.88))} -- {pt(polar(a, r))};")
        s.append(f"\\node[font=\\scriptsize] at {pt(polar(a, r * 0.72))} {{{12 if k == 0 else k}}};")
    am = 90 - 6 * m
    ah = 90 - 30 * (h % 12) - 0.5 * m
    s.append(f"\\draw[line width=1.6pt] (0,0) -- {pt(polar(ah, r * 0.5))};")
    s.append(f"\\draw[line width=0.9pt] (0,0) -- {pt(polar(am, r * 0.8))};")
    s.append("\\fill (0,0) circle (1.6pt);")
    return s


def paneles_tz(cuerpos, titulos=None, dx=3.4, dy=3.2, por_fila=4, y_tit=1.6):
    """Varios dibujos en fila, cada uno desplazado y con su título (I, II, ...) arriba."""
    titulos = titulos or ["I", "II", "III", "IV", "V", "VI"]
    s = []
    for i, c in enumerate(cuerpos):
        x, y = dx * (i % por_fila), -dy * (i // por_fila)
        s.append(f"\\begin{{scope}}[shift={{({n(x)},{n(y)})}}]")
        s += c if isinstance(c, list) else [c]
        s.append(f"\\node[font=\\bfseries] at (0,{n(y_tit)}) {{{titulos[i]}}};")
        s.append("\\end{scope}")
    return s
