"""Geometría (3): preguntas nuevas de alternativas, escritas a partir del material de referencia que entregó marcelo
(Material N° 13 «Ángulos y triángulos», MA-14 «Ángulos en la circunferencia» y Material N° 32 «Geometría
proporcional I»). Los problemas son nuevos: del material se tomó solo el tipo de pregunta.

Las figuras se construyen con las medidas del enunciado (los puntos de una circunferencia se ubican según sus arcos)
y llevan solo nombres, marcas y la incógnita.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import math

from evaluaciones_docente_datos import AR, MO, RE, RP, Q, fig, afirm, combo
from geo_dibujo import angulo, centro, coord, n, polar, poligono, pt, punto, recto, rot, tz, vertices

ANG, TRI, CIRC, SEM = "7B-GEO-ANG", "7B-GEO-TRI", "3M-GEO-CIRC", "1M-GEO-SEM"
FA = "Pregunta nueva, inspirada en «Ángulos y triángulos» (Material N° 13)"
FB = "Pregunta nueva, inspirada en «Ángulos en la circunferencia» (Material MA-14)"
FC = "Pregunta nueva, inspirada en «Geometría proporcional I» (Material N° 32)"


def tri_angulos(a, b, base=4.0):
    """Triángulo ABC con AB=base, ángulo a en A y b en B (en grados)."""
    c = 180 - a - b
    AC = base * math.sin(math.radians(b)) / math.sin(math.radians(c))
    return dict(A=(0, 0), B=(base, 0), C=polar(a, AC))


# =====================================================================================================================
# Ángulos y triángulos (7° básico)
# =====================================================================================================================
def f_lineal():
    P = dict(A=(-2.4, 0), B=(2.4, 0), O=(0, 0), C=polar(100, 2.1))
    return tz([coord(**P), "\\draw (A) -- (B); \\draw (O) -- (C);", punto(P["O"]),
               rot("A", P["A"], (0, 0), 0.3), rot("B", P["B"], (0, 0), 0.3), "\\node[inner sep=1pt] at (0,-0.3) {$O$};",
               rot("C", P["C"], (0, 0), 0.3)], 0.85)


def f_paralelas():
    Qp = (0, 0)
    P = polar(70, 2.2 / math.sin(math.radians(70)))
    pts = dict(Q=Qp, P=P, R1=(P[0] - 2.2, P[1]), R2=(P[0] + 1.8, P[1]), S1=(-1.8, 0), S2=(2.6, 0),
               T1=polar(250, 0.9), T2=polar(70, 0.9, P))
    return tz([coord(**pts), "\\draw (R1) -- (R2) (S1) -- (S2) (T1) -- (T2);",
               angulo("R1", "P", "Q", pts, r"\alpha", radio="6mm"), angulo("S2", "Q", "P", pts, r"\beta", radio="6mm"),
               f"\\node[inner sep=1pt] at ({n(P[0] + 2.15)},{n(P[1])}) {{$L_1$}};", "\\node[inner sep=1pt] at (2.95,0) {$L_2$};",
               f"\\node[inner sep=1pt] at ({n(P[0] - 0.35)},{n(P[1] + 0.3)}) {{$P$}};", "\\node[inner sep=1pt] at (0.38,-0.3) {$Q$};"], 0.85)


def f_zigzag():
    P = (3.0, 1.0)
    A = (P[0] - 1 / math.tan(math.radians(35)), 2.0)
    B = (P[0] - 1 / math.tan(math.radians(50)), 0.0)
    pts = dict(P=P, A=A, B=B, A1=(-0.3, 2), A2=(4.6, 2), B1=(-0.3, 0), B2=(4.6, 0))
    return tz([coord(**pts), "\\draw (A1) -- (A2) (B1) -- (B2); \\draw (A) -- (P) -- (B);",
               angulo("P", "A", "A2", pts, r"\alpha", radio="7mm"), angulo("B2", "B", "P", pts, r"\beta", radio="7mm"),
               angulo("A", "P", "B", pts, "x", radio="4mm"), "\\node[inner sep=1pt] at (5,2) {$L_1$};",
               "\\node[inner sep=1pt] at (5,0) {$L_2$};", rot("A", A, (A[0], 0), 0.3), rot("B", B, (B[0], 2), 0.3),
               "\\node[inner sep=1pt] at (3.3,1) {$P$};"], 0.85)


def f_tri(a, b, base=4.0, arcos=(), extra=(), ext=False, s=0.8):
    P = tri_angulos(a, b, base)
    if ext:
        C = P["C"]
        d = (C[0] - base, C[1] - 0)
        L = math.hypot(*d)
        P["D"] = (C[0] + 1.2 * d[0] / L, C[1] + 1.2 * d[1] / L)
    out = [coord(**P), poligono("ABC")]
    if ext:
        out.append("\\draw (C) -- (D);")
        out.append(rot("D", P["D"], P["C"], 0.3))
    out += [angulo(*t[:3], P, t[3], radio=t[4] if len(t) > 4 else None) for t in arcos]
    out += list(extra)
    if ext:
        out.append(vertices({k: P[k] for k in "AB"}, 0.3, centro(*(P[k] for k in "ABC"))))
        out.append(f"\\node[inner sep=1pt] at {pt((P['C'][0] - 0.38, P['C'][1]))} {{$C$}};")
    else:
        out.append(vertices({k: P[k] for k in "ABC"}, 0.3))
    return tz(out, s)


def f_isosceles():
    P = tri_angulos(70, 70, 3.0)
    return tz([coord(**P), "\\draw (A) -- (B); \\draw[l1] (A) -- (C); \\draw[l1] (B) -- (C);",
               angulo("B", "A", "C", P, "x", radio="5mm"), vertices(P, 0.3)], 0.85)


def f_aureo():
    P = tri_angulos(72, 72, 2.4)
    B, C = P["B"], P["C"]
    # D en AC con BD bisectriz del ángulo B: AD/DC = AB/BC; aquí el vértice del ángulo de 36° es C
    P = dict(A=P["A"], B=B, C=C)
    t = 2.4 / (2.4 + math.dist(B, C))  # D sobre BC desde B? se usa la bisectriz desde A hacia BC
    D = (B[0] + (C[0] - B[0]) * t, B[1] + (C[1] - B[1]) * t)
    P["D"] = D
    return tz([coord(**P), "\\draw (A) -- (B); \\draw[l1] (A) -- (C); \\draw[l1] (B) -- (C); \\draw (A) -- (D);",
               angulo("A", "D", "B", P, "x", radio="4mm"), vertices({k: P[k] for k in "ABC"}, 0.3, (1.2, 1.2)),
               rot("D", D, (0.6, 1.0), 0.3)], 0.85)


def f_bisectrices():
    P = tri_angulos(60, 50, 4.0)
    A, B, C = P["A"], P["B"], P["C"]
    a, b, c = math.dist(B, C), math.dist(A, C), math.dist(A, B)
    I = ((a * A[0] + b * B[0] + c * C[0]) / (a + b + c), (a * A[1] + b * B[1] + c * C[1]) / (a + b + c))
    P["I"] = I
    return tz([coord(**P), poligono("ABC"), "\\draw (A) -- (I) -- (B);", punto(I),
               angulo("A", "I", "B", P, "x", radio="3.5mm"), vertices({k: P[k] for k in "ABC"}, 0.3),
               f"\\node[inner sep=1pt] at ({n(I[0])},{n(I[1] + 0.3)}) {{$I$}};"], 0.85)


Q(ANG, "06", "B", RP, r"El complemento de un ángulo mide el doble del ángulo. ¿Cuánto mide el ángulo?",
  [r"$30^\circ$", r"$45^\circ$", r"$60^\circ$", r"$15^\circ$"], 0,
  ["", "supone que el ángulo y su complemento son iguales", "da el complemento", "divide por $6$"], FA,
  v=["30", "45", "60", "15"], ans="90/3")
Q(ANG, "06", "M", MO, r"El suplemento de un ángulo excede en $40^\circ$ al triple de su complemento. ¿Cuánto mide el ángulo?",
  [r"$65^\circ$", r"$25^\circ$", r"$55^\circ$", r"$45^\circ$"], 0,
  ["", "da el complemento", "plantea $180-x=3(90-x)-40$", "supone que el ángulo es la mitad de un recto"], FA,
  v=["65", "25", "55", "45"], ans="(270+40-180)/2")
Q(ANG, "05", "B", RP, r"En la figura, los puntos $A$, $O$ y $B$ están alineados, $\angle AOC=2x+20^\circ$ y "
  r"$\angle COB=3x+10^\circ$. ¿Cuánto mide $\angle COB$?" + fig(ANG, f_lineal()),
  [r"$100^\circ$", r"$30^\circ$", r"$80^\circ$", r"$110^\circ$"], 0,
  ["", "da el valor de $x$", "da $\\angle AOC$", "suma mal los términos"], FA, v=["100", "30", "80", "110"], ans="3*30+10")
Q(ANG, "05", "M", RP, r"Dos rectas se cortan en un punto formando cuatro ángulos. Dos ángulos opuestos por el vértice miden "
  r"$3x-20^\circ$ y $x+40^\circ$. ¿Cuánto mide cada uno de los otros dos ángulos?",
  [r"$110^\circ$", r"$70^\circ$", r"$30^\circ$", r"$140^\circ$"], 0,
  ["", "da la medida de los ángulos opuestos", "da el valor de $x$", "duplica el ángulo opuesto"], FA,
  v=["110", "70", "30", "140"], ans="180-(30+40)")
Q(ANG, "07", "M", RP, r"En la figura, $L_1\parallel L_2$ y la recta $PQ$ es transversal a ambas. Si $\alpha=4x-10^\circ$ y "
  r"$\beta=2x+30^\circ$, ¿cuánto mide $\alpha$?" + fig(ANG, f_paralelas()),
  [r"$70^\circ$", r"$20^\circ$", r"$110^\circ$", r"$50^\circ$"], 0,
  ["", "da el valor de $x$", "plantea que son suplementarios", "reemplaza mal"], FA,
  v=["70", "20", "110", "50"], ans="4*20-10")
Q(ANG, "07", "A", RP, r"En la figura, $L_1\parallel L_2$, $\alpha=35^\circ$ y $\beta=50^\circ$. ¿Cuánto mide el ángulo $x$?"
  + fig(ANG, f_zigzag()), [r"$85^\circ$", r"$15^\circ$", r"$95^\circ$", r"$75^\circ$"], 0,
  ["", "resta los ángulos", "da el suplemento", "resta $180-85-20$ mal"], FA, v=["85", "15", "95", "75"], ans="35+50")
Q(ANG, "06", "M", RP, r"Dos ángulos son suplementarios y sus medidas están en la razón $4:5$. ¿Cuánto mide el menor?",
  [r"$80^\circ$", r"$100^\circ$", r"$40^\circ$", r"$72^\circ$"], 0,
  ["", "da el mayor", "usa ángulos complementarios", "divide $360$ en $5$ partes"], FA, v=["80", "100", "40", "72"], ans="180*4/9")
Q(ANG, "08", "M", RP, r"¿Cuánto mide cada ángulo interior de un octágono regular?",
  [r"$135^\circ$", r"$45^\circ$", r"$120^\circ$", r"$144^\circ$"], 0,
  ["", "da el ángulo exterior", "confunde con el hexágono", "confunde con el decágono"], FA,
  v=["135", "45", "120", "144"], ans="180*(8-2)/8")
Q(ANG, "08", "A", RP, r"Cada ángulo exterior de un polígono regular mide $24^\circ$. ¿Cuántos lados tiene el polígono?",
  ["$15$", "$24$", "$12$", "$18$"], 0, ["", "repite el ángulo", "divide $360$ por $30$", "divide $360$ por $20$"], FA,
  v=["15", "24", "12", "18"], ans="360/24")
Q(ANG, "04", "B", RP, r"¿Cuánto mide la mitad del suplemento de un ángulo de $70^\circ$?",
  [r"$55^\circ$", r"$10^\circ$", r"$35^\circ$", r"$145^\circ$"], 0,
  ["", "usa el complemento", "da la mitad del ángulo", "suma la mitad al ángulo"], FA, v=["55", "10", "35", "145"], ans="(180-70)/2")
Q(TRI, "03", "B", RP, r"En el triángulo $ABC$, los ángulos interiores miden $\angle A=x$, $\angle B=2x$ y $\angle C=3x$. ¿Cuánto "
  r"mide el mayor ángulo del triángulo?" + fig(TRI, f_tri(30, 60, 4.0, arcos=[("B", "A", "C", "x", "6mm")])),
  [r"$90^\circ$", r"$30^\circ$", r"$60^\circ$", r"$120^\circ$"], 0,
  ["", "da el valor de $x$", "da $\\angle B$", "usa $360^\\circ$ para la suma"], FA, v=["90", "30", "60", "120"], ans="3*180/6")
Q(TRI, "03", "M", RP, r"En la figura, $D$ está en la prolongación del lado $\overline{BC}$. Si $\angle ACD=130^\circ$ y "
  r"$\angle BAC=55^\circ$, ¿cuánto mide $\angle ABC$?" + fig(TRI, f_tri(55, 75, 3.6, ext=True,
                                                                         arcos=[("C", "B", "A", "x", "5mm")])),
  [r"$75^\circ$", r"$50^\circ$", r"$55^\circ$", r"$125^\circ$"], 0,
  ["", "da $\\angle ACB$", "cree que $\\angle B=\\angle A$", "suma mal"], FA, v=["75", "50", "55", "125"], ans="130-55")
Q(TRI, "04", "M", RP, r"En el triángulo isósceles de la figura, $AC=BC$ y $\angle ACB=40^\circ$. ¿Cuánto mide el ángulo $x$?"
  + fig(TRI, f_isosceles()), [r"$70^\circ$", r"$40^\circ$", r"$140^\circ$", r"$50^\circ$"], 0,
  ["", "copia el ángulo del vértice", "olvida dividir por $2$", "usa el complemento de $40^\\circ$"], FA,
  v=["70", "40", "140", "50"], ans="(180-40)/2")
Q(TRI, "04", "A", RP, r"En el triángulo $ABC$ de la figura, $AC=BC$ y $\angle ACB=36^\circ$. El segmento $\overline{AD}$ es "
  r"bisectriz del ángulo $\angle CAB$. ¿Cuánto mide el ángulo $x=\angle ADB$?" + fig(TRI, f_aureo()),
  [r"$72^\circ$", r"$36^\circ$", r"$108^\circ$", r"$54^\circ$"], 0,
  ["", "copia el ángulo del vértice", "calcula $\\angle ADC$", "divide $108$ por $2$"], FA,
  v=["72", "36", "108", "54"], ans="180-72-36")
Q(TRI, "05", "B", AR, r"¿Con cuál de los siguientes tríos de medidas, en centímetros, es posible construir un triángulo?",
  [r"$3$, $4$ y $8$", r"$5$, $5$ y $10$", r"$4$, $6$ y $9$", r"$2$, $3$ y $6$"], 2,
  ["$3+4<8$", "$5+5=10$: los puntos quedan alineados", "", "$2+3<6$"], FA,
  ok=4 + 6 > 9 and not 3 + 4 > 8 and not 5 + 5 > 10 and not 2 + 3 > 6)
Q(TRI, "05", "M", AR, r"Dos lados de un triángulo miden $5$ cm y $9$ cm. Si el tercer lado mide un número entero de centímetros, "
  r"¿cuántos valores distintos puede tomar?", ["$9$", "$8$", "$10$", "$13$"], 0,
  ["", "excluye un extremo de más", "incluye $4$ o $14$", "cuenta desde $1$"], FA,
  v=["9", "8", "10", "13"], ans="13-5+1")
Q(TRI, "02", "M", RE, r"Los ángulos interiores de un triángulo están en la razón $2:3:7$. ¿Cómo se clasifica el triángulo según "
  r"sus ángulos?", ["Obtusángulo", "Acutángulo", "Rectángulo", "Equiángulo"], 0,
  ["", "el mayor ángulo mide $105^\\circ$", "ningún ángulo mide $90^\\circ$", "los ángulos son distintos"], FA,
  ok=180 * 7 / 12 > 90)
Q(TRI, "03", "A", RP, r"En el triángulo $ABC$, las bisectrices de los ángulos $A$ y $B$ se cortan en el punto $I$. Si "
  r"$\angle ACB=70^\circ$, ¿cuánto mide el ángulo $x=\angle AIB$?" + fig(TRI, f_bisectrices()),
  [r"$125^\circ$", r"$110^\circ$", r"$140^\circ$", r"$55^\circ$"], 0,
  ["", "da $\\angle A+\\angle B$", "suma $70^\\circ$ a $70^\\circ$", "da la mitad de $\\angle A+\\angle B$"], FA,
  v=["125", "110", "140", "55"], ans="180-(180-70)/2")
Q(TRI, "07", "M", RP, r"En un triángulo rectángulo, los ángulos agudos se diferencian en $20^\circ$. ¿Cuánto mide el mayor de "
  r"ellos?", [r"$55^\circ$", r"$35^\circ$", r"$80^\circ$", r"$70^\circ$"], 0,
  ["", "da el menor", "usa $180^\\circ$ para los agudos", "suma $20^\\circ$ a la mitad de $100$"], FA,
  v=["55", "35", "80", "70"], ans="(90+20)/2")


# =====================================================================================================================
# Ángulos en la circunferencia (3° medio). R = 1.6 y puntos según sus ángulos polares.
# =====================================================================================================================
R = 1.6


def circ(angs, cuerpo, centro=True, s=0.85, rotulos=None):
    pts = {k: polar(a, R) for k, a in angs.items()}
    if centro:
        pts["O"] = (0, 0)
    out = [coord(**pts), f"\\draw (0,0) circle ({R});"]
    if centro:
        out.append("\\fill (O) circle (1.2pt);")
    out += cuerpo(pts)
    for k, a in angs.items():
        if not rotulos or k in rotulos:
            out.append(rot(k, pts[k], (0, 0), 0.3))
    return tz(out, s)


Q(CIRC, "02", "B", RP, r"En la circunferencia de centro $O$, $\angle AOB=80^\circ$. ¿Cuánto mide el ángulo inscrito $x$?"
  + fig(CIRC, circ(dict(A=230, B=310, C=90), lambda p: ["\\draw (A) -- (O) -- (B) (A) -- (C) -- (B);",
                                                         angulo("A", "C", "B", p, "x", radio="5mm"),
                                                         "\\node[inner sep=1pt] at (0,-0.32) {$O$};"])),
  [r"$40^\circ$", r"$80^\circ$", r"$160^\circ$", r"$20^\circ$"], 0,
  ["", "iguala inscrito y central", "duplica en vez de dividir", "divide por $4$"], FB, v=["40", "80", "160", "20"], ans="80/2")
Q(CIRC, "02", "B", RP, r"En la circunferencia de centro $O$, el ángulo inscrito $\angle ACB$ mide $35^\circ$. ¿Cuánto mide el ángulo "
  r"del centro $x=\angle AOB$?" + fig(CIRC, circ(dict(A=235, B=305, C=100), lambda p: [
      "\\draw (A) -- (O) -- (B) (A) -- (C) -- (B);", angulo("A", "O", "B", p, "x", radio="4mm"),
      "\\node[inner sep=1pt] at (0.05,0.3) {$O$};"])),
  [r"$70^\circ$", r"$35^\circ$", r"$17{,}5^\circ$", r"$145^\circ$"], 0,
  ["", "iguala central e inscrito", "divide en vez de multiplicar", "resta de $180^\\circ$"], FB,
  v=["70", "35", "17.5", "145"], ans="2*35")
Q(CIRC, "02", "M", RP, r"En la circunferencia de centro $O$, $\overline{AB}$ es diámetro y $C$ es un punto de la circunferencia. "
  r"Si $\angle CAB=28^\circ$, ¿cuánto mide el ángulo $x=\angle CBA$?" + fig(CIRC, circ(dict(A=180, B=0, C=56), lambda p: [
      "\\draw (A) -- (B) (A) -- (C) -- (B);", recto("A", "C", "B"), angulo("A", "B", "C", p, "x", radio="5mm"),
      "\\node[inner sep=1pt] at (0,-0.28) {$O$};"])),
  [r"$62^\circ$", r"$28^\circ$", r"$90^\circ$", r"$56^\circ$"], 0,
  ["", "cree que el triángulo es isósceles", "da el ángulo en $C$", "duplica el ángulo dado"], FB,
  v=["62", "28", "90", "56"], ans="90-28")
Q(CIRC, "02", "M", RP, r"En la circunferencia, los ángulos inscritos $\angle ACB$ y $\angle ADB$ subtienden el mismo arco "
  r"$AB$. Si $\angle ACB=3x-10^\circ$ y $\angle ADB=x+30^\circ$, ¿cuánto mide $\angle ACB$?"
  + fig(CIRC, circ(dict(A=220, B=320, C=65, D=125), lambda p: ["\\draw (A) -- (C) -- (B) (A) -- (D) -- (B);"], centro=False)),
  [r"$50^\circ$", r"$20^\circ$", r"$100^\circ$", r"$65^\circ$"], 0,
  ["", "da el valor de $x$", "da el arco $AB$", "plantea que suman $180^\\circ$ y reemplaza"], FB,
  v=["50", "20", "100", "65"], ans="3*20-10")
Q(CIRC, "02", "M", RP, r"En la circunferencia de centro $O$, $\angle OAB=25^\circ$. ¿Cuánto mide el ángulo inscrito $x$?"
  + fig(CIRC, circ(dict(A=205, B=335, C=90), lambda p: ["\\draw (A) -- (O) -- (B) -- (A) (A) -- (C) -- (B);",
                                                         angulo("A", "C", "B", p, "x", radio="5mm"),
                                                         "\\node[inner sep=1pt] at (0,-0.32) {$O$};"])),
  [r"$65^\circ$", r"$130^\circ$", r"$50^\circ$", r"$25^\circ$"], 0,
  ["", "da el ángulo del centro", "duplica el ángulo dado", "copia el ángulo dado"], FB,
  v=["65", "130", "50", "25"], ans="(180-2*25)/2")


def f_semiinscrito():
    def c(p):
        p.update(T1=(-2.2, -R), T2=(2.4, -R))
        return [coord(T1=p["T1"], T2=p["T2"]), "\\draw (T1) -- (T2); \\draw (A) -- (B);",
                angulo("T2", "A", "B", p, "x", radio="5mm"), "\\node[inner sep=1pt] at (0,0.3) {$O$};",
                "\\node[inner sep=1pt] at (2.6,-1.35) {$L$};"]
    return circ(dict(A=270, B=20), c)


Q(CIRC, "03", "M", RP, r"En la figura, la recta $L$ es tangente a la circunferencia de centro $O$ en el punto $A$, y el arco "
  r"$AB$ comprendido por el ángulo $x$ mide $110^\circ$. ¿Cuánto mide el ángulo semiinscrito $x$?"
  + fig(CIRC, f_semiinscrito()), [r"$55^\circ$", r"$110^\circ$", r"$35^\circ$", r"$70^\circ$"], 0,
  ["", "iguala el ángulo al arco", "resta de $90^\\circ$", "resta de $180^\\circ$"], FB, v=["55", "110", "35", "70"], ans="110/2")


def interseccion(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    d = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / d
    return (x1 + t * (x2 - x1), y1 + t * (y2 - y1))


def f_interior():
    def c(p):
        p["P"] = interseccion(p["A"], p["C"], p["B"], p["D"])
        return [coord(P=p["P"]), "\\draw (A) -- (C) (B) -- (D);", angulo("A", "P", "B", p, "x", radio="4mm"),
                f"\\node[inner sep=1pt] at {pt((p['P'][0] + 0.08, p['P'][1] + 0.4))} {{$P$}};"]
    return circ(dict(A=145, B=215, C=300, D=350), c, centro=False)


Q(CIRC, "03", "M", RP, r"En la circunferencia, las cuerdas $\overline{AC}$ y $\overline{BD}$ se cortan en $P$. Si los "
  r"arcos $AB$ y $CD$ miden $70^\circ$ y $50^\circ$, respectivamente, ¿cuánto mide el ángulo $x=\angle APB$?" + fig(CIRC, f_interior()),
  [r"$60^\circ$", r"$120^\circ$", r"$10^\circ$", r"$35^\circ$"], 0,
  ["", "suma los arcos sin dividir", "resta los arcos y divide", "usa solo el arco $AB$"], FB,
  v=["60", "120", "10", "35"], ans="(70+50)/2")


def f_exterior():
    A, C, B, D = polar(130, R), polar(15, R), polar(230, R), polar(-15, R)
    P = interseccion(A, C, B, D)
    pts = dict(A=A, B=B, C=C, D=D, P=P)
    return tz([coord(**pts), f"\\draw (0,0) circle ({R});", "\\draw (A) -- (P) (B) -- (P);",
               angulo("A", "P", "B", pts, "x", radio="3.5mm"), *[rot(k, pts[k], (0, 0), 0.3) for k in "AB"],
               f"\\node[inner sep=1pt] at {pt((C[0] - 0.4, C[1] - 0.14))} {{$C$}};",
               f"\\node[inner sep=1pt] at {pt((D[0] - 0.4, D[1] + 0.14))} {{$D$}};",
               f"\\node[inner sep=1pt] at {pt((P[0] + 0.3, P[1]))} {{$P$}};"], 0.8)


Q(CIRC, "03", "A", RP, r"Desde un punto $P$ exterior a la circunferencia se trazan dos secantes, que la cortan en $C$ y $A$, y en "
  r"$D$ y $B$. Si los arcos $AB$ y $CD$ miden $100^\circ$ y $30^\circ$, respectivamente, ¿cuánto mide el ángulo $x=\angle APB$?"
  + fig(CIRC, f_exterior()), [r"$35^\circ$", r"$65^\circ$", r"$70^\circ$", r"$130^\circ$"], 0,
  ["", "suma los arcos y divide", "resta sin dividir", "suma los arcos"], FB, v=["35", "65", "70", "130"], ans="(100-30)/2")


def f_tangentes():
    A, B = polar(60, R), polar(-60, R)
    P = (2 * R, 0)
    pts = dict(A=A, B=B, P=P, O=(0, 0))
    return tz([coord(**pts), f"\\draw (0,0) circle ({R});", "\\fill (O) circle (1.2pt);", "\\draw (A) -- (P) -- (B);",
               "\\draw[aux] (A) -- (O) -- (B);", recto("O", "A", "P"), recto("P", "B", "O"),
               angulo("A", "P", "B", pts, "x", radio="6mm"), rot("A", A, (0, 0), 0.3), rot("B", B, (0, 0), 0.3),
               "\\node[inner sep=1pt] at (-0.3,0) {$O$};", f"\\node[inner sep=1pt] at ({n(2 * R + 0.3)},0) {{$P$}};"], 0.75)


Q(CIRC, "03", "A", RP, r"Desde el punto $P$ se trazan las tangentes $\overline{PA}$ y $\overline{PB}$ a la circunferencia de centro "
  r"$O$. Si el arco menor $AB$ mide $120^\circ$, ¿cuánto mide el ángulo $x=\angle APB$?" + fig(CIRC, f_tangentes()),
  [r"$60^\circ$", r"$120^\circ$", r"$30^\circ$", r"$240^\circ$"], 0,
  ["", "iguala el ángulo al arco", "divide el arco por $4$", "da el arco mayor"], FB, v=["60", "120", "30", "240"], ans="(240-120)/2")
Q(CIRC, "04", "M", RP, r"El cuadrilátero $ABCD$ está inscrito en una circunferencia. Si $\angle DAB=4x$ y $\angle BCD=2x+30^\circ$, "
  r"¿cuánto mide $\angle DAB$?" + fig(CIRC, circ(dict(A=170, B=250, C=10, D=90), lambda p: ["\\draw (A) -- (B) -- (C) -- (D) -- cycle;"],
                                                centro=False)),
  [r"$100^\circ$", r"$80^\circ$", r"$25^\circ$", r"$120^\circ$"], 0,
  ["", "da $\\angle BCD$", "da el valor de $x$", "iguala los ángulos opuestos"], FB,
  v=["100", "80", "25", "120"], ans="4*25")
Q(CIRC, "04", "B", RP, r"En un cuadrilátero $ABCD$ inscrito en una circunferencia, $\angle ABC=110^\circ$. ¿Cuánto mide "
  r"$\angle CDA$?", [r"$70^\circ$", r"$110^\circ$", r"$90^\circ$", r"$55^\circ$"], 0,
  ["", "iguala los ángulos opuestos", "supone un rectángulo", "divide por $2$"], FB, v=["70", "110", "90", "55"], ans="180-110")
Q(CIRC, "02", "A", RP, r"Tres puntos dividen una circunferencia en arcos cuyas medidas están en la razón $2:3:4$. ¿Cuánto mide el "
  r"mayor ángulo del triángulo que tiene esos puntos como vértices?", [r"$80^\circ$", r"$160^\circ$", r"$120^\circ$", r"$40^\circ$"], 0,
  ["", "da el arco mayor", "da el arco del medio", "da el menor ángulo"], FB, v=["80", "160", "120", "40"], ans="360*4/9/2")
Q(CIRC, "01", "B", AR, r"Considera las siguientes afirmaciones sobre ángulos en una circunferencia:" + afirm(
    "Todo ángulo inscrito en una semicircunferencia es recto.",
    "Un ángulo inscrito mide el doble del ángulo del centro que subtiende el mismo arco.",
    "Los ángulos inscritos que subtienden el mismo arco son iguales.") + r"\newline ¿Cuál(es) es (son) verdadera(s)?",
  ["Solo I", "Solo II", "Solo I y III", "I, II y III"],
  combo([True, False, True], ["Solo I", "Solo II", "Solo I y III", "I, II y III"]),
  ["III también es verdadera", "II es falsa: el inscrito mide la mitad", "", "II es falsa"], FB, fijo=True, manual=True)


def f_centro_interior():
    def c(p):
        return ["\\draw (A) -- (B) -- (C) -- cycle; \\draw (O) -- (A) (O) -- (B) (O) -- (C);",
                angulo("B", "O", "C", p, "x", radio="3.5mm"), "\\node[inner sep=1pt] at (0.32,0.12) {$O$};"]
    return circ(dict(A=90, B=230, C=330), c)


Q(CIRC, "06", "A", RP, r"El triángulo $ABC$ está inscrito en la circunferencia de centro $O$. Si $\angle OAB=20^\circ$ y "
  r"$\angle OAC=30^\circ$, ¿cuánto mide el ángulo $x=\angle BOC$?" + fig(CIRC, f_centro_interior()),
  [r"$100^\circ$", r"$50^\circ$", r"$130^\circ$", r"$80^\circ$"], 0,
  ["", "da $\\angle BAC$", "resta de $180^\\circ$", "suma mal"], FB, v=["100", "50", "130", "80"], ans="2*(20+30)")
Q(CIRC, "06", "M", RP, r"Un pentágono regular $ABCDE$ está inscrito en una circunferencia. ¿Cuánto mide el ángulo $\angle ACB$?",
  [r"$36^\circ$", r"$72^\circ$", r"$108^\circ$", r"$54^\circ$"], 0,
  ["", "da el arco $AB$", "da el ángulo interior", "da la mitad del ángulo interior"], FB,
  v=["36", "72", "108", "54"], ans="360/5/2")


# =====================================================================================================================
# Geometría proporcional (1° medio)
# =====================================================================================================================
def f_tales():
    ys = (0, 3, 5)
    out = [f"\\draw (-0.6,{y}) -- (6.2,{y});" for y in ys]
    out += ["\\draw (0.6,-0.6) -- (1.8,5.6);", "\\draw (5.4,-0.6) -- (3.3,5.6);"]
    pts = {}
    for y, (a, b) in zip(ys, (("C", "F"), ("B", "E"), ("A", "D"))):
        x1 = 0.6 + (y + 0.6) * 1.2 / 6.2
        x2 = 5.4 - (y + 0.6) * 2.1 / 6.2
        pts[a], pts[b] = (x1, y), (x2, y)
    out += [punto(p) for p in pts.values()]
    out += [f"\\node[inner sep=1pt] at {pt((p[0] - 0.55, p[1] + 0.4))} {{${k}$}};" for k, p in pts.items() if k in "ABC"]
    out += [f"\\node[inner sep=1pt] at {pt((p[0] + 0.55, p[1] + 0.4))} {{${k}$}};" for k, p in pts.items() if k in "DEF"]
    out += ["\\node[inner sep=1pt] at (6.6,5) {$L_1$};", "\\node[inner sep=1pt] at (6.6,3) {$L_2$};",
            "\\node[inner sep=1pt] at (6.6,0) {$L_3$};"]
    return tz(out, 0.5)


def f_paralela_base():
    P = dict(A=(1.6, 3.4), B=(0, 0), C=(4.2, 0))
    t = 0.6
    P["D"] = (P["A"][0] + t * (P["B"][0] - P["A"][0]), P["A"][1] + t * (P["B"][1] - P["A"][1]))
    P["E"] = (P["A"][0] + t * (P["C"][0] - P["A"][0]), P["A"][1] + t * (P["C"][1] - P["A"][1]))
    return tz([coord(**P), poligono("ABC"), "\\draw (D) -- (E);", vertices({k: P[k] for k in "ABC"}, 0.3),
               rot("D", P["D"], P["E"], 0.32), rot("E", P["E"], P["D"], 0.32)], 0.8)


def f_euclides():
    P = dict(A=(0, 0), B=(13, 0), D=(4, 0), C=(4, 6))
    return tz([coord(**P), poligono("ABC"), "\\draw[aux] (C) -- (D);", recto("A", "C", "B"), recto("C", "D", "B"),
               vertices({k: P[k] for k in "ABC"}, 0.9, (6, 2)), "\\node[inner sep=1pt] at (4,-0.9) {$D$};"], 0.32)


def f_antiparalela():
    P = dict(A=(0, 0), B=(12, 0), D=(4, 0), C=polar(50, 8), E=polar(50, 6))
    return tz([coord(**P), poligono("ABC"), "\\draw (D) -- (E);", angulo("E", "D", "A", P, "", "angf", "3.5mm"),
               angulo("A", "C", "B", P, "", "angf", "3.5mm"), vertices({k: P[k] for k in "ABC"}, 0.9),
               rot("D", P["D"], (4, 3), 0.9), rot("E", P["E"], (7, 0), 0.9)], 0.32)


def f_espejo():
    return tz(["\\draw (-0.5,0) -- (14.6,0);", "\\draw[very thick] (0,0) -- (0,1.5);", "\\fill (0,1.5) circle (2.5pt);",
               "\\filldraw[fill=gray!20] (14,0) rectangle (14.6,9);", "\\draw[thick, naranjo] (0,1.5) -- (2,0) -- (14,9);",
               "\\draw[very thick, azul] (1.5,0) -- (2.5,0);", "\\node[inner sep=1pt] at (2,-0.75) {\\small espejo};",
               "\\node[inner sep=1pt] at (0,2.4) {\\small persona};", "\\node[inner sep=1pt] at (14.3,-0.75) {\\small edificio};"], 0.3)


def f_trapecio_diag():
    P = dict(A=(0, 0), B=(6, 0), C=(4.2, 2.4), D=(2.2, 2.4))
    P["P"] = interseccion(P["A"], P["C"], P["B"], P["D"])
    return tz([coord(**P), poligono("ABCD"), "\\draw (A) -- (C) (B) -- (D);", punto(P["P"]),
               vertices({k: P[k] for k in "ABCD"}, 0.3), f"\\node[inner sep=1pt] at {pt((P['P'][0], P['P'][1] - 0.42))} {{$P$}};"], 0.8)


Q(SEM, "05", "B", RP, r"En la figura, $L_1\parallel L_2\parallel L_3$. Si $AB=4$, $BC=6$ y $DE=6$, ¿cuánto mide $EF$?"
  + fig(SEM, f_tales()), ["$9$", "$4$", "$8$", "$12$"], 0,
  ["", "invierte la proporción", "suma la diferencia de $2$", "duplica $DE$"], FC, v=["9", "4", "8", "12"], ans="6*6/4")
Q(SEM, "05", "M", RP, r"En el triángulo $ABC$, $\overline{DE}\parallel\overline{BC}$. Si $AD=6$, $DB=4$ y $AE=9$, ¿cuánto mide $EC$?"
  + fig(SEM, f_paralela_base()), ["$6$", "$4$", "$13{,}5$", "$15$"], 0,
  ["", "copia $DB$", "invierte la proporción", "da el lado $AC$"], FC, v=["6", "4", "13.5", "15"], ans="9*4/6")
Q(SEM, "05", "M", RP, r"En un triángulo $ABC$, el segmento $\overline{DE}$ es paralelo a $\overline{BC}$, con $D$ en $\overline{AB}$ "
  r"y $E$ en $\overline{AC}$. Si $AD=4$, $AB=10$ y $DE=6$, ¿cuánto mide $BC$?", ["$15$", "$12$", "$2{,}4$", "$9$"], 0,
  ["", "suma $6$ a $DE$", "invierte la proporción", "usa $DB=6$ en vez de $AB$"], FC, v=["15", "12", "2.4", "9"], ans="6*10/4")
Q(SEM, "06", "B", RP, r"En el triángulo $ABC$, rectángulo en $C$, $\overline{CD}$ es la altura sobre la hipotenusa. Si $AD=4$ y "
  r"$DB=9$, ¿cuánto mide $CD$?" + fig(SEM, f_euclides()), ["$6$", "$13$", "$36$", "$6{,}5$"], 0,
  ["", "suma las proyecciones", "olvida la raíz", "promedia las proyecciones"], FC, v=["6", "13", "36", "6.5"], ans="sqrt(4*9)")
Q(SEM, "06", "M", RP, r"En un triángulo $ABC$ rectángulo en $C$, la altura $\overline{CD}$ divide la hipotenusa en $AD=4$ y $DB=9$. "
  r"¿Cuánto mide el cateto $AC$?", [r"$2\sqrt{13}$", "$6$", r"$\sqrt{13}$", r"$3\sqrt{13}$"], 0,
  ["", "da la altura", "olvida multiplicar por $AD$", "usa la otra proyección"], FC,
  v=["2*sqrt(13)", "6", "sqrt(13)", "3*sqrt(13)"], ans="sqrt(4*13)")
Q(SEM, "06", "M", RP, r"Los catetos de un triángulo rectángulo miden $6$ cm y $8$ cm. ¿Cuánto mide la altura trazada sobre la "
  r"hipotenusa?", ["$4{,}8$ cm", "$5$ cm", "$7$ cm", "$24$ cm"], 0,
  ["", "da la mitad de la hipotenusa", "promedia los catetos", "da el área"], FC, v=["4.8", "5", "7", "24"], ans="6*8/10")
Q(SEM, "06", "A", RP, r"En un triángulo rectángulo, la hipotenusa mide $25$ cm y una de las proyecciones de los catetos sobre ella "
  r"mide $9$ cm. ¿Cuánto mide la altura sobre la hipotenusa?", ["$12$ cm", "$15$ cm", "$20$ cm", "$16$ cm"], 0,
  ["", "da el cateto menor", "da el cateto mayor", "da la otra proyección"], FC, v=["12", "15", "20", "16"], ans="sqrt(9*16)")
Q(SEM, "04", "A", RP, r"En el triángulo $ABC$, $D$ está en $\overline{AB}$ y $E$ en $\overline{AC}$, de modo que "
  r"$\angle ADE=\angle ACB$ (ángulos marcados). Si $AD=4$, $AE=6$ y $AC=8$, ¿cuánto mide $AB$?" + fig(SEM, f_antiparalela()),
  ["$12$", r"$\dfrac{16}{3}$", "$10$", "$6$"], 0,
  ["", "supone $\\overline{DE}\\parallel\\overline{BC}$", "suma $2$ a cada lado", "copia $AE$"], FC,
  v=["12", "16/3", "10", "6"], ans="6*8/4")
Q(SEM, "07", "M", MO, r"Para medir la altura de un edificio, una persona pone un espejo en el suelo a $12$ m del edificio y se aleja "
  r"$2$ m del espejo, hasta ver en él la parte más alta del edificio. Si sus ojos están a $1{,}5$ m del suelo, ¿cuál es la "
  r"altura del edificio?" + fig(SEM, f_espejo()), ["$9$ m", "$8$ m", "$16$ m", "$18$ m"], 0,
  ["", "divide mal", "multiplica $12\\cdot 2\\cdot\\frac{2}{3}$", "multiplica $12\\cdot1{,}5$"], FC,
  v=["9", "8", "16", "18"], ans="1.5*12/2")
Q(SEM, "02", "M", RP, r"Dos triángulos semejantes tienen razón de semejanza $2:5$. Si el área del menor es $12$ cm$^2$, ¿cuál es el "
  r"área del mayor?", ["$75$ cm$^2$", "$30$ cm$^2$", "$60$ cm$^2$", "$300$ cm$^2$"], 0,
  ["", "usa la razón sin elevar", "multiplica por $5$", "multiplica por $25$"], FC, v=["75", "30", "60", "300"], ans="12*(5/2)**2")
Q(SEM, "02", "A", RP, r"Dos cubos tienen aristas en la razón $1:3$. Si el volumen del menor es $8$ cm$^3$, ¿cuál es el volumen del "
  r"mayor?", ["$216$ cm$^3$", "$24$ cm$^3$", "$72$ cm$^3$", "$648$ cm$^3$"], 0,
  ["", "usa la razón sin elevar", "eleva al cuadrado", "eleva a la cuarta"], FC, v=["216", "24", "72", "648"], ans="8*27")
Q(SEM, "05", "M", RP, r"Un segmento $\overline{AB}$ de $20$ cm se divide interiormente en la razón $2:3$. ¿Cuánto mide el trozo mayor?",
  ["$12$ cm", "$8$ cm", "$10$ cm", r"$13{,}\overline{3}$ cm"], 0,
  ["", "da el trozo menor", "divide en partes iguales", "calcula $20\\cdot\\frac23$"], FC,
  v=["12", "8", "10", "40/3"], ans="20*3/5")
Q(SEM, "01", "B", AR, r"¿Cuál de los siguientes pares de figuras son siempre semejantes?",
  ["Dos triángulos equiláteros", "Dos triángulos isósceles", "Dos triángulos rectángulos", "Dos rombos"], 0,
  ["", "sus ángulos pueden ser distintos", "sus ángulos agudos pueden ser distintos", "sus ángulos pueden ser distintos"], FC,
  manual=True)
Q(SEM, "03", "A", RP, r"En el trapecio $ABCD$, $\overline{AB}\parallel\overline{DC}$, $AB=12$ y $DC=4$. Las diagonales se cortan en "
  r"$P$. Si $AP=9$, ¿cuánto mide $PC$?" + fig(SEM, f_trapecio_diag()), ["$3$", "$27$", "$6$", "$4$"], 0,
  ["", "invierte la razón", "resta $3$", "copia $DC$"], FC, v=["3", "27", "6", "4"], ans="9*4/12")
Q(SEM, "07", "B", MO, r"A cierta hora, un poste de $4$ m proyecta una sombra de $6$ m y, al mismo tiempo, un edificio proyecta una "
  r"sombra de $21$ m. ¿Cuál es la altura del edificio?", ["$14$ m", "$19$ m", r"$31{,}5$ m", "$15$ m"], 0,
  ["", "resta la diferencia de $2$ m", "invierte la razón", "redondea mal"], FC, v=["14", "19", "31.5", "15"], ans="4*21/6")
Q(SEM, "06", "M", RP, r"En un triángulo rectángulo, la altura sobre la hipotenusa mide $12$ cm y una de las proyecciones mide $8$ cm. "
  r"¿Cuánto mide la hipotenusa?", ["$26$ cm", "$18$ cm", "$20$ cm", "$30$ cm"], 0,
  ["", "da la otra proyección", "suma altura y proyección", "suma mal"], FC, v=["26", "18", "20", "30"], ans="8+144/8")
