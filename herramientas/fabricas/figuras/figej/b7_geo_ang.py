"""7B-GEO-ANG · Ángulos: ejercicios con figura en sistema sexagesimal, clasificación y ángulos complementarios o suplementarios."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from comun import NOMBRES, enun, plantilla, ro, sol
from geo_comun import angulo, coord, gms, paneles_tz, polar, rayos, reloj, rot, tz


def a_min(g, m):
    return 60 * g + m


def de_min(t):
    return divmod(t, 60)


# ================================================================== 03 · Operaciones en el sistema sexagesimal
@plantilla("Sumar ángulos en grados y minutos", "Suma los ángulos de la figura en grados y minutos.", habilidad="Resolver problemas")
def g03_suma(r, F, dif):
    g1, m1 = r.randint(20, 60), r.choice(range(10, 60, 5))
    g2, m2 = r.randint(20, 60), r.choice(range(10, 60, 5))
    t = a_min(g1, m1) + a_min(g2, m2)
    if t >= 170 * 60:
        return None
    a1 = (g1 + m1 / 60)
    m = F(tz(rayos([0, a1, a1 + g2 + m2 / 60], textos=[gms(g1, m1), gms(g2, m2)], radios=["9mm", "12mm"])))
    G, M = de_min(t)
    return {"enunciado": enun("Calcula la medida del ángulo $AOC$.", m),
            "solucion": f"${gms(g1, m1)}+{gms(g2, m2)}={gms(g1 + g2, m1 + m2)}={ro(gms(G, M))}$" if m1 + m2 >= 60 else f"${gms(g1, m1)}+{gms(g2, m2)}={ro(gms(G, M))}$",
            "dificultad": "B" if m1 + m2 < 60 else "M"}


@plantilla("Restar ángulos en grados y minutos", "Encuentra el ángulo que falta restando en grados y minutos.", actividad="numero_que_falta", habilidad="Resolver problemas")
def g03_resta(r, F, dif):
    tot = r.choice([90, 180])
    g1, m1 = r.randint(25, tot - 25), r.choice(range(5, 60, 5))
    resto = a_min(tot, 0) - a_min(g1, m1)
    G, M = de_min(resto)
    a1 = g1 + m1 / 60
    s = rayos([0, a1, tot], textos=[gms(g1, m1), "x"], radios=["9mm", "12mm"])
    if tot == 90:
        texto = "El ángulo $AOC$ es recto."
    else:
        texto = "Los puntos $A$, $O$ y $C$ están alineados."
    m = F(tz(s))
    return {"enunciado": enun(f"{texto} ¿Cuánto mide $x$?", m),
            "solucion": f"$x={tot}^\\circ-{gms(g1, m1)}={gms(tot - 1, 60)}-{gms(g1, m1)}={ro(gms(G, M))}$", "dificultad": "M"}


@plantilla("Tercer ángulo en grados y minutos", "Calcula el ángulo que falta del triángulo en grados y minutos.", habilidad="Resolver problemas")
def g03_triangulo(r, F, dif):
    from b7_geo_tri import fig_tri, por_angulos
    g1, m1 = r.randint(35, 70), r.choice(range(10, 60, 5))
    g2, m2 = r.randint(35, 70), r.choice(range(10, 60, 5))
    t = 180 * 60 - a_min(g1, m1) - a_min(g2, m2)
    if t < 25 * 60:
        return None
    G, M = de_min(t)
    m = F(fig_tri(por_angulos(g1 + m1 / 60, g2 + m2 / 60), angs={"A": gms(g1, m1), "B": gms(g2, m2), "C": "\\gamma"}))
    return {"enunciado": enun("Calcula la medida de $\\gamma$.", m),
            "solucion": f"$\\gamma=180^\\circ-({gms(g1, m1)}+{gms(g2, m2)})={ro(gms(G, M))}$", "dificultad": "M"}


# ================================================================== 04 · Clasificación de ángulos
def un_ang(a):
    P = {"O": (0.0, 0.0), "A": (1.3, 0.0), "B": polar(a, 1.3)}
    s = [coord(**P), "\\draw (A) -- (O) -- (B);"]
    if a == 90:
        s.append("\\recto{A}{O}{B};")
    elif a < 180:
        s.append(angulo("A", "O", "B", P, "", radio="4mm"))
    else:
        s.append("\\draw[thin] (0.35,0) arc[start angle=0, end angle=180, radius=0.35];")
    return s


@plantilla("Clasificar ángulos dibujados", "Clasifica cada ángulo según su medida.", habilidad="Representar")
def g04_clasificar(r, F, dif):
    tipos = [("agudo", r.choice([30, 40, 55, 70])), ("recto", 90), ("obtuso", r.choice([110, 125, 140, 160])), ("extendido", 180)]
    r.shuffle(tipos)
    m = F(tz(paneles_tz([un_ang(a) for _, a in tipos], dx=3.2, y_tit=1.7)))
    return {"enunciado": enun("Clasifica los ángulos I, II, III y IV en agudo, recto, obtuso o extendido.", m),
            "solucion": ", ".join(f"{t}: {ro(c)}" for t, (c, _) in zip(["I", "II", "III", "IV"], tipos)), "dificultad": "B"}


@plantilla("Ángulo entre los punteros del reloj", "Calcula el ángulo entre los punteros y clasifícalo.", habilidad="Resolver problemas")
def g04_reloj(r, F, dif):
    h = r.choice([1, 2, 3, 4, 5, 7, 8, 9, 10, 11])
    m = F(tz(reloj(h, 0)))
    a = 30 * min(h, 12 - h)
    tipo = "agudo" if a < 90 else ("recto" if a == 90 else "obtuso")
    return {"enunciado": enun(f"El reloj marca las ${h}{{:}}00$.", m, ["¿Qué ángulo (el menor) forman los punteros?", "¿Cómo se clasifica?"]),
            "solucion": sol(f"${min(h, 12 - h)}\\cdot30^\\circ={ro(f'{a}^\\circ')}$", ro(tipo)), "dificultad": "B" if dif == "B" else "M"}


# ================================================================== 06 · Complementarios, suplementarios y conjugados
@plantilla("Ángulos en una recta y en un ángulo recto", "Usa que los ángulos son complementarios o suplementarios para encontrar $x$.", habilidad="Resolver problemas")
def g06_x(r, F, dif):
    tipo = r.choice(["comp", "sup"])
    if tipo == "comp":
        a = r.randint(20, 70)
        P = {"O": (0, 0), "A": (2.4, 0), "B": polar(a, 2.4), "C": (0, 2.4)}
        s = [coord(**P), "\\draw (A) -- (O) -- (C); \\draw (O) -- (B);",
             angulo("A", "O", "B", P, f"{a}^\\circ", radio="9mm"), angulo("B", "O", "C", P, "x", radio="12mm")]
        s.append("\\draw[thin] (0.22,0) -- (0.22,0.22) -- (0,0.22);")
        res, txt = 90 - a, "Los ángulos forman un ángulo recto."
    else:
        a = r.randint(30, 150)
        P = {"O": (0, 0), "A": (2.4, 0), "B": polar(a, 2.4), "C": (-2.4, 0)}
        s = [coord(**P), "\\draw (A) -- (C); \\draw (O) -- (B);", angulo("A", "O", "B", P, f"{a}^\\circ", radio="8mm"), angulo("B", "O", "C", P, "x", radio="11mm")]
        res, txt = 180 - a, "Los puntos $A$, $O$ y $C$ están alineados."
    s += [rot("A", P["A"], P["O"]), rot("C", P["C"], P["O"]), rot("O", (0, 0), (0.3, 1))]
    m = F(tz(s))
    return {"enunciado": enun(f"{txt} ¿Cuánto mide $x$? ¿Cómo se llaman estos ángulos?", m),
            "solucion": f"$x={'90' if tipo == 'comp' else '180'}^\\circ-{a}^\\circ={ro(f'{res}^\\circ')}$; son {ro('complementarios' if tipo == 'comp' else 'suplementarios')}.",
            "dificultad": "B"}


@plantilla("Ecuación con ángulos suplementarios", "Plantea una ecuación con los ángulos de la figura y encuentra $x$.", habilidad="Resolver problemas")
def g06_ecuacion(r, F, dif):
    for _ in range(100):
        x = r.randint(10, 40)
        p, q = r.choice([(2, 1), (3, 1), (2, 3), (1, 1), (3, 2)])
        a, b = r.randint(0, 30), None
        b = 180 - (p * x + a) - q * x
        if 10 <= b <= 60 and 20 < p * x + a < 160:
            break
    else:
        return None
    ang1 = p * x + a
    P = {"O": (0, 0), "A": (2.6, 0), "B": polar(ang1, 2.6), "C": (-2.6, 0)}
    t1 = f"({p if p > 1 else ''}x+{a})^\\circ" if a else f"{p if p > 1 else ''}x^\\circ"
    t2 = f"({q if q > 1 else ''}x+{b})^\\circ"
    m = F(tz([coord(**P), "\\draw (A) -- (C); \\draw (O) -- (B);", angulo("A", "O", "B", P, t1, radio="9mm"), angulo("B", "O", "C", P, t2, radio="12mm"),
                rot("A", P["A"], P["O"]), rot("C", P["C"], P["O"]), "\\node[below] at (0,0) {$O$};"]))
    return {"enunciado": enun("$A$, $O$ y $C$ están alineados. Encuentra $x$ y la medida de cada ángulo.", m),
            "solucion": f"${p + q}x+{a + b}=180\\Rightarrow x={ro(x)}$; los ángulos miden ${ro(f'{ang1}^\\circ')}$ y ${ro(f'{180 - ang1}^\\circ')}$.", "dificultad": "M"}


PLANTILLAS = {
    "03": [g03_suma, g03_resta, g03_triangulo],
    "04": [g04_clasificar, g04_reloj],
    "06": [g06_x, g06_ecuacion],
}
