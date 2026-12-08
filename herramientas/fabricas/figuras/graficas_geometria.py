"""Arma graficas.json («Construcción de figuras», ver herramientas/graficas.py) de los contenidos de geometría.

Cada tema lleva un ejemplo (pasos de construcción con el dibujo terminado al lado) y una práctica (el estudiante
dibuja en una cuadrícula; el solucionario docente muestra la figura). Dibujos: figuras_geo.py.

Uso (desde la raíz): python3 herramientas/fabricas/figuras/graficas_geometria.py
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figuras_geo import F, cilindro, cono, esfera, fig, piramide, plano, poligono, polic, prisma_rect, prisma_tri, \
    regular, triangulo, vec  # noqa: E402

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
import graficas as GR  # noqa: E402


def T(f):
    return f.tex() if hasattr(f, "tex") else f


def E(enunciado, pasos, figura, comentario=None):
    d = dict(enunciado=enunciado, pasos=pasos, figura=T(figura))
    if comentario:
        d["comentario"] = comentario
    return d


def P(enunciado, figura, alto=6):
    return dict(enunciado=enunciado, figura=T(figura), alto=alto)


REGLA = r"Con la regla, "
DATOS = {}

# ================================================================== 7B · Ángulos, rectas paralelas y polígonos
def angulo(g, lab=None, r=2.2, esc=0.8, nombres=("A", "O", "B")):
    import math
    a, o, b = nombres
    f = F(esc).pt(o, 0, 0).pt(a, r, 0).pt(b, r * math.cos(math.radians(g)), r * math.sin(math.radians(g)))
    f.seg(o, a).seg(o, b).ang(a, o, b, lab or f"${g}^\\circ$")
    return f


DATOS["7B-GEO-ANG"] = {
    "01": (E(r"Dibuja la recta $L$, el rayo $\overrightarrow{OA}$ y el segmento $\overline{PQ}$ de $3$ cm.",
             [r"Recta: traza una línea con la regla y prolóngala con flechas en ambos extremos.",
              r"Rayo: marca el origen $O$, un punto $A$ y traza desde $O$ pasando por $A$, con flecha solo después de $A$.",
              r"Segmento: marca $P$, mide $3$ cm con la regla, marca $Q$ y une los dos puntos (sin flechas)."],
             fig(r"\draw[uc,line width=1.1pt,<->] (0,2)--(4,2) node[right] {$L$};",
                 r"\draw[uc,line width=1.1pt,->] (0,1)--(4,1);\fill (0,1) circle (2pt) node[left] {$O$};\fill (2,1) circle (2pt) node[above] {$A$};",
                 r"\draw[uc,line width=1.1pt] (0,0)--(3,0);\fill (0,0) circle (2pt) node[left] {$P$};\fill (3,0) circle (2pt) node[right] {$Q$};"
                 r"\node[below] at (1.5,0) {\scriptsize $3$ cm};"),
             r"La recta y el rayo no se pueden medir (son infinitos); el segmento sí."),
           P(r"Dibuja dos rayos $\overrightarrow{OA}$ y $\overrightarrow{OB}$ opuestos y un segmento $\overline{MN}$ de $5$ cm.",
             fig(r"\draw[uc,line width=1.1pt,<->] (0,1)--(5,1);\fill (2.5,1) circle (2pt) node[below] {$O$};"
                 r"\node[above] at (0.4,1) {$B$};\node[above] at (4.6,1) {$A$};",
                 r"\draw[uc,line width=1.1pt] (0,0)--(5,0);\fill (0,0) circle (2pt) node[left] {$M$};\fill (5,0) circle (2pt) node[right] {$N$};"),
             alto=4)),
    "02": (E(r"Construye con el transportador el ángulo $\angle AOB$ de $50^\circ$.",
             [r"Dibuja el rayo $\overrightarrow{OA}$ (un lado del ángulo).",
              r"Pon el centro del transportador en $O$ y el $0^\circ$ sobre $\overrightarrow{OA}$.",
              r"Marca un punto $B$ en la graduación $50^\circ$ y traza el rayo $\overrightarrow{OB}$."],
             angulo(50), r"El vértice es $O$ y los lados son los rayos $\overrightarrow{OA}$ y $\overrightarrow{OB}$."),
           P(r"Construye con el transportador un ángulo $\angle POQ$ de $125^\circ$.", angulo(125, nombres=("P", "O", "Q")),
             alto=5)),
    "03": (E(r"Dibuja dos ángulos de $35^\circ\,40'$ y $20^\circ\,30'$ seguidos y muestra que forman $56^\circ\,10'$.",
             [r"Dibuja el primer ángulo de aproximadamente $35^\circ\,40'$ con el transportador.",
              r"Sobre su segundo lado, dibuja el ángulo de $20^\circ\,30'$ (mismo vértice).",
              r"Suma: $35^\circ+20^\circ=55^\circ$ y $40'+30'=70'=1^\circ\,10'$; total $56^\circ\,10'$."],
             F(0.8).pt("O", 0, 0).pt("A", 2.5, 0).pt("B", 2.03, 1.46).pt("C", 1.39, 2.08)
             .seg("O", "A").seg("O", "B", st="gris,thick").seg("O", "C")
             .ang("A", "O", "B", r"\scriptsize$35^\circ40'$", r=0.9).ang("B", "O", "C", r"\scriptsize$20^\circ30'$", r=1.5)),
           P(r"Dibuja dos ángulos seguidos de $42^\circ\,50'$ y $27^\circ\,20'$ y escribe la medida del ángulo total.",
             F(0.8).pt("O", 0, 0).pt("A", 2.5, 0).pt("B", 1.83, 1.70).pt("C", 0.86, 2.35)
             .seg("O", "A").seg("O", "B", st="gris,thick").seg("O", "C")
             .ang("A", "O", "B", r"\scriptsize$42^\circ50'$", r=0.9).ang("B", "O", "C", r"\scriptsize$27^\circ20'$", r=1.5),
             alto=5)),
    "04": (E(r"Dibuja un ángulo agudo, uno recto y uno obtuso.",
             [r"Agudo: un ángulo menor que $90^\circ$, por ejemplo $40^\circ$.",
              r"Recto: usa la escuadra para trazar dos lados perpendiculares ($90^\circ$) y marca el cuadradito.",
              r"Obtuso: un ángulo entre $90^\circ$ y $180^\circ$, por ejemplo $130^\circ$."],
             fig(r"\begin{scope}\draw[uc,line width=1.1pt] (1.6,0)--(0,0)--(40:1.6);\draw[naranjo,thick] (0.5,0) arc (0:40:0.5);"
                 r"\node[below] at (0.8,-0.1) {\scriptsize agudo};\end{scope}",
                 r"\begin{scope}[xshift=2.3cm]\draw[uc,line width=1.1pt] (1.5,0)--(0,0)--(0,1.5);\draw[naranjo,thick] (0.3,0)--(0.3,0.3)--(0,0.3);"
                 r"\node[below] at (0.75,-0.1) {\scriptsize recto};\end{scope}",
                 r"\begin{scope}[xshift=5.6cm]\draw[uc,line width=1.1pt] (1.4,0)--(0,0)--(130:1.5);\draw[naranjo,thick] (0.4,0) arc (0:130:0.4);"
                 r"\node[below] at (0.3,-0.1) {\scriptsize obtuso};\end{scope}", esc=0.75)),
           P(r"Dibuja un ángulo de $75^\circ$ y uno de $160^\circ$ y clasifícalos.",
             fig(r"\draw[uc,line width=1.1pt] (1.6,0)--(0,0)--(75:1.6);\draw[naranjo,thick] (0.5,0) arc (0:75:0.5) node[above right] {\scriptsize$75^\circ$};",
                 r"\begin{scope}[xshift=3.5cm]\draw[uc,line width=1.1pt] (1.6,0)--(0,0)--(160:1.6);\draw[naranjo,thick] (0.4,0) arc (0:160:0.4);"
                 r"\node at (0.2,0.7) {\scriptsize$160^\circ$};\end{scope}"), alto=4)),
    "05": (E(r"Dibuja dos rectas que se cortan en $O$ y marca un par de ángulos opuestos por el vértice y uno adyacente.",
             [r"Traza dos rectas que se corten en un punto $O$.",
              r"Los ángulos \textbf{opuestos por el vértice} están uno frente al otro: márcalos con el mismo color ($\alpha$).",
              r"Un ángulo \textbf{adyacente} a $\alpha$ comparte un lado y juntos forman $180^\circ$: márcalo como $\beta$."],
             fig(r"\draw[uc,line width=1.1pt] (-2,-0.8)--(2,0.8) (-1.4,1.4)--(1.4,-1.4);",
                 r"\draw[naranjo,thick] (21.8:0.6) arc (21.8:-45:0.6);\draw[naranjo,thick] (201.8:0.6) arc (201.8:135:0.6);",
                 r"\node at (-12:0.95) {$\alpha$};\node at (168:0.95) {$\alpha$};\draw[verde,thick] (21.8:0.45) arc (21.8:135:0.45);"
                 r"\node at (78:0.8) {$\beta$};\fill (0,0) circle (1.5pt) node[below left] {$O$};"),
             r"Los opuestos por el vértice miden lo mismo; $\alpha+\beta=180^\circ$."),
           P(r"Dibuja dos rectas que se corten formando un ángulo de $60^\circ$. Escribe la medida de los otros tres ángulos.",
             fig(r"\draw[uc,line width=1.1pt] (-2,0)--(2,0) (240:1.8)--(60:1.8);",
                 r"\node at (30:0.6) {\scriptsize$60^\circ$};\node at (120:0.6) {\scriptsize$120^\circ$};"
                 r"\node at (210:0.6) {\scriptsize$60^\circ$};\node at (300:0.6) {\scriptsize$120^\circ$};"), alto=5)),
    "06": (E(r"Dibuja un ángulo de $35^\circ$ y su complemento.",
             [r"Traza un ángulo recto con la escuadra.",
              r"Dentro de él, con el transportador, traza un rayo a $35^\circ$ de uno de los lados.",
              r"El ángulo que queda es el \textbf{complemento}: $90^\circ-35^\circ=55^\circ$."],
             F(0.8).pt("O", 0, 0).pt("A", 2.4, 0).pt("B", 0, 2.4).pt("C", 1.97, 1.38)
             .seg("O", "A").seg("O", "B").seg("O", "C", st="naranjo,line width=1.1pt").ang("A", "O", "B", recto=True)
             .ang("A", "O", "C", r"\scriptsize$35^\circ$", r=1.0).ang("C", "O", "B", r"\scriptsize$55^\circ$", r=1.4)),
           P(r"Dibuja un ángulo de $70^\circ$ y su suplemento sobre una misma recta.",
             F(0.8).pt("A", -2.4, 0).pt("O", 0, 0).pt("B", 2.4, 0).pt("C", 0.82, 2.26)
             .seg("A", "B").seg("O", "C").ang("B", "O", "C", r"\scriptsize$70^\circ$").ang("C", "O", "A", r"\scriptsize$110^\circ$", r=0.8),
             alto=5)),
    "07": (E(r"Dibuja dos rectas paralelas cortadas por una transversal y marca un par de ángulos alternos internos.",
             [r"Traza una recta $L_1$. Desliza la escuadra sobre la regla para trazar $L_2$ paralela a $L_1$.",
              r"Traza una transversal $T$ que corte a las dos.",
              r"Marca los ángulos \textbf{alternos internos}: entre las paralelas y a distinto lado de $T$. Miden lo mismo."],
             fig(r"\draw[uc,line width=1.1pt] (-0.5,0)--(4.5,0) node[right] {$L_2$} (-0.5,1.8)--(4.5,1.8) node[right] {$L_1$};",
                 r"\draw[tinta,line width=1.1pt] (0.6,-0.8)--(3.4,2.6) node[right] {$T$};",
                 r"\coordinate (P) at (1.26,0);\coordinate (Q) at (2.74,1.8);",
                 r"\draw[naranjo,thick] ($(P)+(0.5,0)$) arc (0:50.6:0.5);\draw[naranjo,thick] ($(Q)+(-0.5,0)$) arc (180:230.6:0.5);",
                 r"\node at ($(P)+(0.75,0.35)$) {$\alpha$};\node at ($(Q)+(-0.75,-0.35)$) {$\alpha$};", esc=0.85),
             r"Si las rectas son paralelas, los alternos internos (y los correspondientes) son iguales."),
           P(r"Dibuja dos paralelas cortadas por una transversal formando un ángulo de $65^\circ$. Marca un par de "
             r"ángulos correspondientes y escribe su medida.",
             fig(r"\draw[uc,line width=1.1pt] (-0.5,0)--(4.5,0) (-0.5,1.8)--(4.5,1.8);\draw[tinta,line width=1.1pt] (0.7,-0.6)--(3,2.4);",
                 r"\node at (1.9,0.3) {\scriptsize$65^\circ$};\node at (3.3,2.1) {\scriptsize$65^\circ$};"), alto=4.5)),
    "08": (E(r"Dibuja un pentágono y marca un ángulo interior y su ángulo exterior.",
             [r"Dibuja cinco puntos y únelos en orden para formar el pentágono $ABCDE$.",
              r"En el vértice $A$ marca el \textbf{ángulo interior}, entre los dos lados.",
              r"Prolonga el lado $\overline{EA}$ más allá de $A$: entre la prolongación y $\overline{AB}$ está el "
              r"\textbf{ángulo exterior}. Interior y exterior suman $180^\circ$."],
             regular(5, r=1.7).pt("X", 1.6, -1.95, rot=False).seg("A", "X", st="gris,dashed")
             .ang("E", "A", "B", r"\scriptsize int", r=0.55).ang("B", "A", "X", r"\scriptsize ext", r=0.7)),
           P(r"Dibuja un hexágono, marca todos sus ángulos exteriores y escribe cuánto suman.",
             regular(6, r=1.6), alto=5.5)),
    "09": (E(r"Haz un esquema del problema: «Dos ángulos adyacentes miden $3x$ y $x+20^\circ$. ¿Cuánto mide cada uno?»",
             [r"Dibuja una recta y un rayo que salga de un punto de ella: quedan dos ángulos adyacentes.",
              r"Rotula cada ángulo con su expresión ($3x$ y $x+20^\circ$).",
              r"Escribe la relación que muestra el dibujo: suman $180^\circ$, así que $4x+20=180$ y $x=40^\circ$."],
             F(0.8).pt("A", -2.4, 0).pt("O", 0, 0).pt("B", 2.4, 0).pt("C", -0.7, 2.3).seg("A", "B").seg("O", "C")
             .ang("B", "O", "C", r"\scriptsize$3x$").ang("C", "O", "A", r"\scriptsize$x+20^\circ$", r=0.8),
             r"Los ángulos miden $120^\circ$ y $60^\circ$."),
           P(r"Haz un esquema y resuelve: «Dos ángulos complementarios miden $2x$ y $x+15^\circ$».",
             F(0.8).pt("O", 0, 0).pt("A", 2.4, 0).pt("B", 0, 2.4).pt("C", 1.7, 1.7).seg("O", "A").seg("O", "B").seg("O", "C")
             .ang("A", "O", "B", recto=True).ang("A", "O", "C", r"\scriptsize$2x$", r=1.0).ang("C", "O", "B", r"\scriptsize$x+15^\circ$", r=1.5),
             alto=5)),
}

# ================================================================== 7B · Triángulos
DATOS["7B-GEO-TRI"] = {
    "01": (E(r"Dibuja el triángulo $ABC$ y rotula sus elementos primarios.",
             [r"Marca tres puntos no alineados $A$, $B$ y $C$ y únelos.",
              r"Nombra cada lado con la letra minúscula del vértice opuesto: $a=\overline{BC}$, $b=\overline{CA}$, $c=\overline{AB}$.",
              r"Marca los ángulos interiores $\alpha$ en $A$, $\beta$ en $B$ y $\gamma$ en $C$."],
             triangulo((0, 0), (4, 0), (1.3, 2.6), lados=("$a$", "$b$", "$c$"), angs=(r"$\alpha$", r"$\beta$", r"$\gamma$"))),
           P(r"Dibuja un triángulo $PQR$ y rotula sus lados $p$, $q$, $r$ y sus ángulos.",
             triangulo((0, 0), (4, 0.5), (2.8, 2.6), nombres="PQR", lados=("$p$", "$q$", "$r$")), alto=5)),
    "02": (E(r"Construye un triángulo isósceles con base de $4$ cm y lados iguales de $3$ cm.",
             [r"Traza la base $\overline{AB}$ de $4$ cm.",
              r"Con el compás abierto en $3$ cm, traza un arco con centro en $A$ y otro con centro en $B$.",
              r"El punto donde se cortan los arcos es $C$; únelo con $A$ y con $B$."],
             triangulo((0, 0), (4, 0), (2, 2.24), lados=(r"\scriptsize$3$ cm", r"\scriptsize$3$ cm", r"\scriptsize$4$ cm"))
             .raw(r"\draw[gris] (2.6,2.0) arc (48:70:3);\draw[gris] (1.4,2.0) arc (132:110:3);"),
             r"Según sus lados es \textbf{isósceles}; sus ángulos son todos agudos, así que también es \textbf{acutángulo}."),
           P(r"Construye un triángulo equilátero de lado $4$ cm con regla y compás.",
             triangulo((0, 0), (4, 0), (2, 3.46), lados=("$4$", "$4$", "$4$")), alto=5.5)),
    "03": (E(r"Dibuja un triángulo con ángulos de $50^\circ$ y $60^\circ$ y marca el ángulo exterior en $C$.",
             [r"Traza la base $\overline{AB}$ y con el transportador dibuja $50^\circ$ en $A$ y $60^\circ$ en $B$.",
              r"Donde se cortan los dos rayos está $C$. El tercer ángulo es $180^\circ-50^\circ-60^\circ=70^\circ$.",
              r"Prolonga $\overline{AC}$ más allá de $C$: el ángulo exterior mide $50^\circ+60^\circ=110^\circ$."],
             triangulo((0, 0), (4, 0), (1.85, 2.21), angs=(r"\scriptsize$50^\circ$", r"\scriptsize$60^\circ$", r"\scriptsize$70^\circ$"))
             .pt("X", 2.6, 3.1, rot=False).seg("C", "X", st="gris,dashed").ang("B", "C", "X", r"\scriptsize$110^\circ$", r=0.5)),
           P(r"Dibuja un triángulo con ángulos de $40^\circ$ y $75^\circ$; calcula el tercero y marca un ángulo exterior.",
             triangulo((0, 0), (4, 0), (2.85, 2.4), angs=(r"\scriptsize$40^\circ$", r"\scriptsize$75^\circ$", r"\scriptsize$65^\circ$")),
             alto=5)),
    "04": (E(r"Dibuja un triángulo isósceles con ángulo del vértice de $40^\circ$ y marca sus ángulos basales.",
             [r"Traza la base $\overline{AB}$.",
              r"Los ángulos basales son iguales: $(180^\circ-40^\circ):2=70^\circ$. Dibuja $70^\circ$ en $A$ y en $B$.",
              r"Los rayos se cortan en $C$. Marca con una rayita los dos lados iguales."],
             triangulo((0, 0), (3, 0), (1.5, 4.12), angs=(r"\scriptsize$70^\circ$", r"\scriptsize$70^\circ$", r"\scriptsize$40^\circ$"))
             .raw(r"\draw[thick] (0.62,2.1)--(0.88,2.0) (2.12,2.1)--(2.38,2.0);")),
           P(r"Dibuja un triángulo isósceles con ángulos basales de $55^\circ$. ¿Cuánto mide el ángulo del vértice?",
             triangulo((0, 0), (3.5, 0), (1.75, 2.5), angs=(r"\scriptsize$55^\circ$", r"\scriptsize$55^\circ$", r"\scriptsize$70^\circ$")),
             alto=5)),
    "05": (E(r"¿Se puede construir un triángulo con lados de $2$, $3$ y $6$ cm? Compruébalo dibujando.",
             [r"Traza el lado mayor, $\overline{AB}$ de $6$ cm.",
              r"Traza un arco de radio $2$ cm con centro en $A$ y otro de radio $3$ cm con centro en $B$.",
              r"Los arcos no se cortan: no hay vértice $C$. Se cumple que $2+3<6$."],
             fig(r"\draw[uc,line width=1.1pt] (0,0)--(6,0);\fill (0,0) circle (2pt) node[below] {$A$};\fill (6,0) circle (2pt) node[below] {$B$};",
                 r"\draw[gris,thick] (2,0) arc (0:80:2);\draw[gris,thick] (3,0) arc (180:100:3);",
                 r"\node[below] at (3,0) {\scriptsize$6$ cm};\node at (1.2,1.3) {\scriptsize$r=2$};\node at (4.4,1.9) {\scriptsize$r=3$};", esc=0.6),
             r"Cada lado debe ser menor que la suma de los otros dos (\textbf{desigualdad triangular})."),
           P(r"Construye, si se puede, un triángulo de lados $3$, $4$ y $5$ cm. ¿Cuál es su ángulo mayor?",
             triangulo((0, 0), (5, 0), (1.8, 2.4), lados=("$4$", "$3$", "$5$"), recto="C"), alto=5)),
    "06": (E(r"Dibuja dos triángulos congruentes por el criterio LAL.",
             [r"Dibuja $\triangle ABC$ con $AB=4$ cm, $\angle A=40^\circ$ y $AC=3$ cm.",
              r"Copia las mismas medidas en otro lugar: $DE=4$ cm, $\angle D=40^\circ$ y $DF=3$ cm.",
              r"Une $B$ con $C$ y $E$ con $F$: los triángulos coinciden al superponerlos, $\triangle ABC\cong\triangle DEF$."],
             fig(triangulo((0, 0), (4, 0), (2.3, 1.93), lados=(None, "$3$", "$4$"), angs=(r"\scriptsize$40^\circ$", None, None), esc=0.55).tex()
                 .replace(r"\begin{tikzpicture}[scale=0.55,font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}"),
                 triangulo((6, 0), (10, 0), (8.3, 1.93), nombres="DEF", lados=(None, "$3$", "$4$"), angs=(r"\scriptsize$40^\circ$", None, None), esc=0.55).tex()
                 .replace(r"\begin{tikzpicture}[scale=0.55,font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}"),
                 esc=0.55)),
           P(r"Dibuja dos triángulos congruentes por el criterio LLL con lados de $3$, $4$ y $4$ cm.",
             triangulo((0, 0), (3, 0), (1.5, 3.71), lados=("$4$", "$4$", "$3$")), alto=5.5)),
    "07": (E(r"Haz un esquema: «En un triángulo, $\alpha=2x$, $\beta=3x$ y $\gamma=4x$. Calcula sus ángulos».",
             [r"Dibuja un triángulo cualquiera y rotula cada ángulo con su expresión.",
              r"Escribe la relación: los ángulos interiores suman $180^\circ$, $9x=180^\circ$.",
              r"Resuelve: $x=20^\circ$, así que miden $40^\circ$, $60^\circ$ y $80^\circ$."],
             triangulo((0, 0), (4, 0), (1.6, 2.5), angs=(r"$2x$", r"$3x$", r"$4x$"))),
           P(r"Haz un esquema y resuelve: «Un ángulo exterior de un triángulo mide $130^\circ$ y uno de los interiores "
             r"no adyacentes mide $50^\circ$».",
             triangulo((0, 0), (4, 0), (1.3, 2.4), angs=(r"\scriptsize$50^\circ$", r"\scriptsize$80^\circ$", None)), alto=5)),
}

# ================================================================== 7B · Elementos secundarios
def tri_base(esc=0.8):
    return triangulo((0, 0), (5, 0), (1.6, 3.2), esc=esc, fill="uc!5")


DATOS["7B-GEO-SEC"] = {
    "01": (E(r"Traza la simetral de $\overline{AB}$ y marca su punto medio $M$.",
             [r"Dibuja $\overline{AB}$ y, con el compás abierto más que la mitad del segmento, traza arcos desde $A$ (arriba y abajo).",
              r"Con la misma abertura, traza arcos desde $B$. Los arcos se cortan en dos puntos.",
              r"La recta que une esos puntos es la \textbf{simetral}: corta a $\overline{AB}$ en su punto medio $M$, en ángulo recto."],
             F(0.8).pt("A", 0, 0).pt("B", 4, 0).pt("M", 2, 0, dir="below right").pt("S", 2, 2, rot=False).seg("A", "B")
             .seg("M", "S", st="naranjo,thick").raw(r"\draw[naranjo,thick] (2,0)--(2,-1.6);\draw[gris] (1.7,1.75) arc (50:62:2.7) (2.3,1.75) arc (130:118:2.7);"
                                                    r"\draw[gris] (1.7,-1.4) arc (-50:-62:2.7) (2.3,-1.4) arc (-130:-118:2.7);")
             .ang("A", "M", "S", recto=True).dot("A", "B", "M")),
           P(r"Dibuja un segmento de $6$ cm y traza su simetral con regla y compás.",
             fig(r"\draw[uc,line width=1.1pt] (0,0)--(6,0);\draw[naranjo,thick] (3,-1.6)--(3,1.6);\draw (3,0) rectangle (3.25,0.25);", esc=0.6), alto=4.5)),
    "02": (E(r"Traza con regla y compás la bisectriz del ángulo $\angle AOB$.",
             [r"Con centro en $O$, traza un arco que corte los dos lados del ángulo en $P$ y $Q$.",
              r"Con centro en $P$ y luego en $Q$, y la misma abertura, traza dos arcos que se corten en $R$.",
              r"La semirrecta $\overrightarrow{OR}$ es la \textbf{bisectriz}: divide el ángulo en dos ángulos iguales."],
             F(0.8).pt("O", 0, 0).pt("A", 3.5, 0).pt("B", 2.47, 2.47).pt("R", 3.4, 1.41, rot="R").seg("O", "A").seg("O", "B")
             .seg("O", "R", st="naranjo,thick").raw(r"\draw[gris] (1.6,-0.25) arc (-9:54:1.6);\draw[gris] (2.4,1.35) arc (100:135:0.9);")
             .ang("A", "O", "R", r"\scriptsize$\theta$", r=1.0).ang("R", "O", "B", r"\scriptsize$\theta$", r=1.2)),
           P(r"Dibuja un ángulo de $80^\circ$ y traza su bisectriz con regla y compás.",
             F(0.8).pt("O", 0, 0).pt("A", 3, 0).pt("B", 0.52, 2.95).pt("R", 2.3, 1.93, rot=False).seg("O", "A").seg("O", "B")
             .seg("O", "R", st="naranjo,thick").ang("A", "O", "R", r"\scriptsize$40^\circ$", r=1.0), alto=5)),
    "03": (E(r"Traza la altura $h_c$ del triángulo $ABC$.",
             [r"Apoya un cateto de la escuadra sobre el lado $\overline{AB}$ (opuesto a $C$).",
              r"Desliza la escuadra hasta que el otro cateto pase por $C$.",
              r"Traza el segmento desde $C$ hasta $\overline{AB}$: es la altura $h_c$, perpendicular a $\overline{AB}$."],
             tri_base().pt("H", 1.6, 0, rot="H", dir="below").seg("C", "H", r"$h_c$", st="naranjo,thick").ang("A", "H", "C", recto=True)),
           P(r"Dibuja un triángulo y traza sus tres alturas. Marca el ortocentro $H$.",
             tri_base().pt("Hc", 1.6, 0, rot=False).seg("C", "Hc", st="naranjo,thick"), alto=5.5)),
    "04": (E(r"Traza las simetrales de un triángulo y la circunferencia circunscrita.",
             [r"Traza la simetral de dos lados del triángulo (como en el tema de construcciones).",
              r"Su punto de corte es el \textbf{circuncentro} $O$ (la tercera simetral también pasa por él).",
              r"Con centro en $O$ y radio $\overline{OA}$, traza la circunferencia: pasa por los tres vértices."],
             tri_base(0.7).pt("O", 2.5, 0.75, dir="below").dot("O").raw(r"\draw[naranjo,thick] (2.5,-0.6)--(2.5,2.4);\draw[naranjo,thick] (0.8,1.6)--(1.9,1.05) (0.8,1.6)--(-0.4,2.2);")
             .raw(r"\draw[verde,thick] (2.5,0.75) circle (2.61);")),
           P(r"Dibuja un triángulo acutángulo, traza dos simetrales y la circunferencia circunscrita.",
             tri_base(0.7).raw(r"\draw[verde,thick] (2.5,0.75) circle (2.61);"), alto=6)),
    "05": (E(r"Traza las bisectrices de un triángulo y la circunferencia inscrita.",
             [r"Traza la bisectriz de dos ángulos del triángulo con regla y compás.",
              r"Su punto de corte es el \textbf{incentro} $I$.",
              r"Traza la perpendicular desde $I$ a un lado: ese es el radio. Con él, dibuja la circunferencia inscrita."],
             tri_base(0.7).pt("I", 1.954, 1.208, dir="above right").dot("I")
             .raw(r"\draw[naranjo,thick] (0,0)--(1.954,1.208) (5,0)--(1.954,1.208);\draw[verde,thick] (1.954,1.208) circle (1.208);")),
           P(r"Dibuja un triángulo, traza sus bisectrices y la circunferencia inscrita.",
             tri_base(0.7).raw(r"\draw[verde,thick] (1.954,1.208) circle (1.208);"), alto=6)),
    "06": (E(r"Traza las transversales de gravedad de un triángulo y marca el baricentro $G$.",
             [r"Marca el punto medio de cada lado (midiendo con la regla o con la simetral).",
              r"Une cada vértice con el punto medio del lado opuesto: son las \textbf{transversales de gravedad}.",
              r"Se cortan en el \textbf{baricentro} $G$, que divide a cada una en la razón $2:1$ desde el vértice."],
             tri_base(0.7).pt("G", 2.2, 1.07, dir="below right").dot("G")
             .raw(r"\draw[naranjo,thick] (0,0)--(3.3,1.6) (5,0)--(0.8,1.6) (1.6,3.2)--(2.5,0);")),
           P(r"Dibuja un triángulo y traza sus tres transversales de gravedad. Marca el baricentro.",
             tri_base(0.7).raw(r"\draw[naranjo,thick] (0,0)--(3.3,1.6) (5,0)--(0.8,1.6) (1.6,3.2)--(2.5,0);"), alto=6)),
    "07": (E(r"Dibuja las tres medianas de un triángulo (el triángulo medial).",
             [r"Marca los puntos medios $M$, $N$ y $P$ de los tres lados.",
              r"Únelos de a dos: cada segmento es una \textbf{mediana}, paralela al lado que no toca.",
              r"Comprueba con la regla que cada mediana mide la mitad del lado paralelo."],
             tri_base(0.7).pt("M", 2.5, 0, dir="below").pt("N", 3.3, 1.6, dir="right").pt("P", 0.8, 1.6, dir="left")
             .poly(["M", "N", "P"], fill="naranjo!15", st="naranjo,thick").dot("M", "N", "P")),
           P(r"Dibuja un triángulo de lados $6$, $5$ y $4$ cm y su triángulo medial. ¿Cuánto miden sus lados?",
             tri_base(0.7).poly(["A", "B", "C"], fill=None), alto=5.5)),
    "08": (E(r"Dibuja un triángulo isósceles y muestra que su altura, bisectriz y transversal desde el vértice coinciden.",
             [r"Dibuja un triángulo isósceles $ABC$ con $AC=BC$.",
              r"Desde $C$, traza la altura (perpendicular a la base).",
              r"Observa que llega al punto medio de $\overline{AB}$ y divide el ángulo en $C$ en dos partes iguales."],
             triangulo((0, 0), (4, 0), (2, 3.2), fill="uc!5").pt("M", 2, 0, dir="below").seg("C", "M", st="naranjo,thick")
             .ang("A", "M", "C", recto=True).ang("A", "C", "M", r"\scriptsize$\theta$", r=0.9).ang("M", "C", "B", r"\scriptsize$\theta$", r=1.1)),
           P(r"Dibuja un triángulo equilátero y traza sus tres alturas. ¿Qué otros elementos coinciden con ellas?",
             triangulo((0, 0), (4, 0), (2, 3.46), fill="uc!5").raw(r"\draw[naranjo,thick] (2,3.46)--(2,0) (0,0)--(3,1.73) (4,0)--(1,1.73);"),
             alto=5.5)),
    "09": (E(r"Tres casas $A$, $B$ y $C$ quieren un pozo a igual distancia de las tres. Ubícalo con un dibujo.",
             [r"Ubica las tres casas como vértices de un triángulo.",
              r"Igual distancia a tres \textbf{puntos}: traza las simetrales de dos lados.",
              r"El pozo va en el circuncentro $O$, donde se cortan."],
             tri_base(0.7).pt("O", 2.5, 0.75, dir="below").dot("O").raw(r"\draw[naranjo,thick] (2.5,-0.4)--(2.5,2.4) (0.8,1.6)--(2.3,0.85);")
             .raw(r"\draw[gris,dashed] (2.5,0.75)--(0,0) (2.5,0.75)--(5,0) (2.5,0.75)--(1.6,3.2);")),
           P(r"Un parque tiene forma triangular. Dibuja dónde poner una fuente que quede a igual distancia de los tres "
             r"bordes (lados).", tri_base(0.7).raw(r"\draw[verde,thick] (1.954,1.208) circle (1.208);\fill (1.954,1.208) circle (2pt);"), alto=6)),
}

# ================================================================== 7B · Área y perímetro
def rect(a, b, et=None, esc=0.6, nombres="ABCD"):
    return poligono([(0, 0), (a, 0), (a, b), (0, b)], nombres, lados=et, esc=esc)


DATOS["7B-GEO-AREA"] = {
    "01": (E(r"Dibuja un paralelogramo $ABCD$ en la cuadrícula.",
             [r"Dibuja el lado $\overline{AB}$ horizontal, de $4$ cuadros.",
              r"Desde $A$ avanza $1$ cuadro a la derecha y $2$ hacia arriba: ahí está $D$.",
              r"Haz el mismo desplazamiento desde $B$ para ubicar $C$ y une los cuatro puntos: los lados opuestos quedan paralelos."],
             poligono([(0, 0), (4, 0), (5, 2), (1, 2)], esc=0.7).raw(r"\draw[gray!25,very thin] (-0.5,-0.5) grid (5.5,2.5);")),
           P(r"Dibuja en la cuadrícula un trapecio y un rombo.",
             fig(polic([(0, 0), (4, 0), (3, 2), (1, 2)]), polic([(6.5, 0), (7.5, 1.5), (6.5, 3), (5.5, 1.5)]), esc=0.7), alto=4.5)),
    "02": (E(r"Dibuja un rectángulo de $5$ cm por $3$ cm y calcula su perímetro.",
             [r"Traza la base de $5$ cm y, con la escuadra, los lados perpendiculares de $3$ cm.",
              r"Une los extremos para cerrar el rectángulo.",
              r"Recorre el borde sumando los lados: $P=5+3+5+3=16$ cm."],
             rect(5, 3, et=("$5$ cm", "$3$ cm", None, None))),
           P(r"Dibuja un cuadrado de lado $4$ cm y un triángulo equilátero de lado $4$ cm. Compara sus perímetros.",
             fig(polic([(0, 0), (4, 0), (4, 4), (0, 4)]), polic([(5.5, 0), (9.5, 0), (7.5, 3.46)]), esc=0.55), alto=4.5)),
    "03": (E(r"Dibuja un rectángulo de $4\times3$ cuadros y cuenta su área en cuadrados unidad.",
             [r"Dibuja el rectángulo siguiendo las líneas de la cuadrícula.",
              r"Cada cuadrado de $1\times1$ es una \textbf{unidad de área}.",
              r"Cuenta: $3$ filas de $4$ cuadrados, $12$ unidades cuadradas."],
             fig(r"\fill[uc!12] (0,0) rectangle (4,3);\draw[gray!60] (0,0) grid (4,3);\draw[uc,line width=1.1pt] (0,0) rectangle (4,3);"
                 r"\node[below] at (2,0) {$4$};\node[left] at (0,1.5) {$3$};", esc=0.7)),
           P(r"Dibuja dos figuras distintas que tengan $10$ cuadrados de área.",
             fig(r"\fill[uc!12] (0,0) rectangle (5,2);\draw[gray!60] (0,0) grid (5,2);",
                 r"\fill[uc!12] (6,0) rectangle (8,4) (8,0) rectangle (9,2);\draw[gray!60] (6,0) grid (8,4) (8,0) grid (9,2);", esc=0.55), alto=4)),
    "04": (E(r"Dibuja un paralelogramo de base $5$ cm y altura $3$ cm y calcula su área.",
             [r"Traza la base de $5$ cm.",
              r"Traza una paralela a la base a $3$ cm de distancia (la altura se mide con la escuadra).",
              r"Marca el lado superior de $5$ cm desplazado y cierra la figura. $A=b\cdot h=15$ cm$^2$."],
             poligono([(0, 0), (5, 0), (6.2, 3), (1.2, 3)], esc=0.6).raw(r"\draw[naranjo,thick,dashed] (1.2,3)--(1.2,0) node[midway,left] {$h=3$};"
                                                                          r"\draw (1.2,0) rectangle (1.45,0.25);\node[below] at (2.5,0) {$b=5$};")),
           P(r"Dibuja un cuadrado de $16$ cm$^2$ de área y un rectángulo de igual área pero de base $8$ cm.",
             fig(polic([(0, 0), (4, 0), (4, 4), (0, 4)]), polic([(5, 0), (13, 0), (13, 2), (5, 2)]), esc=0.45), alto=4)),
    "05": (E(r"Dibuja un triángulo de base $6$ cm y altura $4$ cm y calcula su área.",
             [r"Traza la base de $6$ cm.",
              r"Marca el vértice superior a $4$ cm de la base (usa la escuadra para medir la altura).",
              r"Une el vértice con los extremos. $A=\dfrac{b\cdot h}{2}=\dfrac{6\cdot4}{2}=12$ cm$^2$."],
             triangulo((0, 0), (6, 0), (2, 4), esc=0.55).pt("H", 2, 0, rot=False).seg("C", "H", r"$h=4$", st="naranjo,thick,dashed")
             .ang("A", "H", "C", recto=True).seg("A", "B", r"$b=6$")),
           P(r"Dibuja dos triángulos distintos con base $4$ cm y altura $3$ cm. ¿Tienen la misma área?",
             fig(polic([(0, 0), (4, 0), (1, 3)]), polic([(5, 0), (9, 0), (10, 3)]), esc=0.55), alto=4.5)),
    "06": (E(r"Dibuja un rombo de diagonales $6$ cm y $4$ cm y calcula su área.",
             [r"Traza la diagonal mayor de $6$ cm y marca su punto medio.",
              r"Por el punto medio, traza la otra diagonal de $4$ cm, perpendicular y cortada por la mitad.",
              r"Une los cuatro extremos. $A=\dfrac{D\cdot d}{2}=\dfrac{6\cdot4}{2}=12$ cm$^2$."],
             poligono([(0, 0), (3, -2), (6, 0), (3, 2)], esc=0.55).raw(r"\draw[naranjo,thick,dashed] (0,0)--(6,0) (3,-2)--(3,2);"
                                                                         r"\draw (3,0) rectangle (3.25,0.25);\node[above] at (4.5,0) {\scriptsize$6$};\node[right] at (3,-1) {\scriptsize$4$};")),
           P(r"Dibuja un trapecio de bases $6$ cm y $3$ cm y altura $3$ cm. Calcula su área.",
             poligono([(0, 0), (6, 0), (4.5, 3), (1.5, 3)], esc=0.55), alto=4.5)),
    "07": (E(r"Dibuja un hexágono regular de lado $2$ cm y su apotema.",
             [r"Traza una circunferencia de radio $2$ cm (en el hexágono regular, el lado mide lo mismo que el radio).",
              r"Con el compás en $2$ cm, marca seis puntos seguidos sobre la circunferencia y únelos.",
              r"Desde el centro, traza la perpendicular a un lado: es la \textbf{apotema}. $A=\dfrac{P\cdot a}{2}$."],
             regular(6, r=2, rot=0, esc=0.7, fill="uc!8").pt("O", 0, 0, dir="left").pt("M", 1.5, 0.866, rot=False).seg("O", "M", "$a$", st="naranjo,thick")
             .raw(r"\draw[gris,dashed] (0,0) circle (2);").dot("O")),
           P(r"Dibuja un hexágono regular de lado $3$ cm inscrito en una circunferencia.",
             regular(6, r=2, rot=0, esc=0.7).raw(r"\draw[gris,dashed] (0,0) circle (2);"), alto=5.5)),
    "08": (E(r"Dibuja una figura en forma de L y descomponla en dos rectángulos para calcular su área.",
             [r"Dibuja un rectángulo de $6\times2$ y, encima de su parte izquierda, otro de $2\times3$.",
              r"Traza una línea punteada que separe las dos partes.",
              r"Suma las áreas: $6\cdot2+2\cdot3=12+6=18$ unidades cuadradas."],
             fig(polic([(0, 0), (6, 0), (6, 2), (2, 2), (2, 5), (0, 5)]), r"\draw[naranjo,dashed,thick] (0,2)--(2,2);",
                 r"\node[below] at (3,0) {$6$};\node[right] at (6,1) {$2$};\node[left] at (0,3.5) {$3$};\node[above] at (1,5) {$2$};", esc=0.55)),
           P(r"Dibuja un rectángulo de $8\times5$ con un cuadrado de $2\times2$ recortado en una esquina. Calcula el área.",
             fig(polic([(0, 0), (8, 0), (8, 3), (6, 3), (6, 5), (0, 5)]), esc=0.5), alto=4.5)),
    "09": (E(r"Dibuja dos rectángulos con el mismo perímetro ($12$ cm) y distinta área.",
             [r"Busca dos números que sumen $6$ (la mitad del perímetro): $5$ y $1$, y $3$ y $3$.",
              r"Dibuja un rectángulo de $5\times1$ y un cuadrado de $3\times3$.",
              r"Calcula: el primero tiene área $5$ cm$^2$ y el cuadrado $9$ cm$^2$."],
             fig(polic([(0, 0), (5, 0), (5, 1), (0, 1)]), polic([(6, 0), (9, 0), (9, 3), (6, 3)]),
                 r"\node at (2.5,0.5) {\scriptsize$A=5$};\node at (7.5,1.5) {\scriptsize$A=9$};", esc=0.55),
             r"Igual perímetro no significa igual área: de todos los rectángulos, el cuadrado tiene la mayor."),
           P(r"Dibuja dos rectángulos de área $12$ cm$^2$ con distinto perímetro.",
             fig(polic([(0, 0), (6, 0), (6, 2), (0, 2)]), polic([(7, 0), (10, 0), (10, 4), (7, 4)]), esc=0.5), alto=4)),
    "10": (E(r"Haz un esquema: «Un patio rectangular de $8$ m por $5$ m tiene un pasto cuadrado de $3$ m de lado. "
             r"¿Cuánto mide el área sin pasto?»",
             [r"Dibuja el rectángulo del patio y rotula sus medidas.",
              r"Dibuja dentro el cuadrado de pasto y sombréalo.",
              r"Resta las áreas: $8\cdot5-3\cdot3=40-9=31$ m$^2$."],
             fig(polic([(0, 0), (8, 0), (8, 5), (0, 5)], fill="uc!6"), r"\fill[verde!30] (1,1) rectangle (4,4);\draw[verde,thick] (1,1) rectangle (4,4);",
                 r"\node[below] at (4,0) {$8$ m};\node[right] at (8,2.5) {$5$ m};\node at (2.5,2.5) {\scriptsize pasto $3$ m};", esc=0.5)),
           P(r"Haz un esquema y resuelve: «Una pared de $4$ m por $3$ m tiene una ventana de $1{,}5$ m por $1$ m. ¿Qué área se pinta?»",
             fig(polic([(0, 0), (4, 0), (4, 3), (0, 3)], fill="uc!6"), r"\draw[thick,fill=white] (1.2,1.2) rectangle (2.7,2.2);", esc=0.8), alto=4.5)),
}

# ================================================================== 7B · Círculo y circunferencia
def circulo(r=1.6, esc=0.8, extra=""):
    return fig(rf"\draw[uc,line width=1.1pt,fill=uc!8] (0,0) circle ({r});\fill (0,0) circle (1.5pt) node[below left] {{$O$}};", extra, esc=esc)


DATOS["7B-GEO-CIRC"] = {
    "01": (E(r"Construye con el compás una circunferencia de centro $O$ y radio $2$ cm.",
             [r"Abre el compás en $2$ cm usando la regla.",
              r"Apoya la punta en $O$ y gira el compás sin cambiar la abertura.",
              r"La línea es la \textbf{circunferencia}; la región que encierra (sombreada) es el \textbf{círculo}."],
             circulo(2, 0.7, r"\draw[naranjo,thick] (0,0)--(2,0) node[midway,above] {$r=2$};")),
           P(r"Dibuja dos circunferencias con el mismo centro y radios $1$ cm y $2{,}5$ cm.",
             fig(r"\draw[uc,line width=1.1pt] (0,0) circle (1) (0,0) circle (2.5);\fill (0,0) circle (1.5pt);", esc=0.6), alto=5)),
    "02": (E(r"Dibuja una circunferencia y traza un radio, un diámetro, una cuerda y una tangente.",
             [r"Traza la circunferencia de centro $O$.",
              r"Radio: de $O$ a la circunferencia. Diámetro: una cuerda que pasa por $O$. Cuerda: une dos puntos de la circunferencia.",
              r"Tangente: traza el radio a un punto $T$ y, con la escuadra, la perpendicular en $T$."],
             circulo(1.8, 0.75, r"\draw[naranjo,thick] (0,0)--(60:1.8) node[midway,left] {\scriptsize $r$};"
                                r"\draw[verde,thick] (-1.8,0)--(1.8,0) node[pos=0.8,below] {\scriptsize $d$};"
                                r"\draw[tinta,thick] (200:1.8)--(290:1.8) node[midway,above right] {\scriptsize cuerda};"
                                r"\draw[gris,thick] (1.8,-1.2)--(1.8,1.4);\node[right] at (1.8,0.9) {\scriptsize tangente};")),
           P(r"Dibuja una circunferencia de radio $2$ cm, una cuerda de $3$ cm y la tangente en un punto $P$.",
             circulo(2, 0.7, r"\draw[tinta,thick] (210:2)--(300:2);\draw[gris,thick] (2,-1.3)--(2,1.3);"), alto=5)),
    "03": (E(r"Mide la vuelta de un círculo de diámetro $4$ cm «desenrollándola».",
             [r"Dibuja una circunferencia de diámetro $4$ cm.",
              r"Imagina que la desenrollas sobre una recta: mide un poco más de $3$ diámetros.",
              r"Eso es $\pi\approx3{,}14$: $P=\pi\cdot d\approx3{,}14\cdot4=12{,}56$ cm."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,0) circle (1);\draw[naranjo,thick] (-1,0)--(1,0) node[midway,above] {\scriptsize$d$};",
                 r"\draw[uc,line width=1.1pt] (-1,-1.6)--(5.28,-1.6);\foreach \k in {0,1,2} {\draw[naranjo,thick] (-1+2*\k,-1.45)--(1+2*\k,-1.45);}",
                 r"\node[below] at (2.1,-1.6) {\scriptsize$\pi\cdot d\approx3{,}14\,d$};", esc=0.75)),
           P(r"Dibuja una circunferencia de radio $3$ cm y calcula su longitud (usa $\pi\approx3{,}14$).",
             circulo(1.5, 0.8, r"\draw[naranjo,thick] (0,0)--(1.5,0) node[midway,above] {\scriptsize$3$};"), alto=4.5)),
    "04": (E(r"Dibuja un círculo de radio $2$ cm y calcula su área.",
             [r"Traza el círculo con el compás abierto en $2$ cm y sombréalo.",
              r"Marca el radio.",
              r"$A=\pi r^2\approx3{,}14\cdot2^2=12{,}56$ cm$^2$."],
             circulo(2, 0.7, r"\draw[naranjo,thick] (0,0)--(2,0) node[midway,above] {$2$};")),
           P(r"Dibuja dos círculos, de radio $1$ cm y $2$ cm. ¿Cuántas veces cabe el área del pequeño en el grande?",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,0) circle (1) (3.5,0) circle (2);", esc=0.6), alto=4.5)),
    "05": (E(r"Dibuja un sector circular de $90^\circ$ en un círculo de radio $2$ cm.",
             [r"Traza el círculo y un radio $\overline{OA}$.",
              r"Con el transportador, marca $90^\circ$ desde $\overline{OA}$ y traza el radio $\overline{OB}$.",
              r"La región entre los radios es el \textbf{sector}; su borde curvo es el \textbf{arco} $\widehat{AB}$."],
             fig(r"\draw[uc,line width=1pt] (0,0) circle (2);\fill[naranjo!30] (0,0)--(2,0) arc (0:90:2)--cycle;",
                 r"\draw[naranjo,line width=1.2pt] (0,0)--(2,0) arc (0:90:2)--cycle;\node[right] at (2,0) {$A$};\node[above] at (0,2) {$B$};"
                 r"\draw (0.3,0)--(0.3,0.3)--(0,0.3);\fill (0,0) circle (1.5pt) node[below left] {$O$};", esc=0.7),
             r"Es la cuarta parte del círculo: $A=\dfrac{90}{360}\pi r^2=\pi$ cm$^2$."),
           P(r"Dibuja un sector de $120^\circ$ en un círculo de radio $2$ cm y sombréalo.",
             fig(r"\draw[uc,line width=1pt] (0,0) circle (2);\fill[naranjo!30] (0,0)--(2,0) arc (0:120:2)--cycle;", esc=0.7), alto=4.5)),
    "06": (E(r"Dibuja una corona circular entre radios de $1$ cm y $2$ cm.",
             [r"Con el mismo centro, traza circunferencias de radio $2$ cm y $1$ cm.",
              r"Sombrea la región entre ellas: es la \textbf{corona}.",
              r"$A=\pi(2^2-1^2)=3\pi$ cm$^2$."],
             fig(r"\fill[uc!25,even odd rule] (0,0) circle (2) (0,0) circle (1);\draw[uc,line width=1.1pt] (0,0) circle (2) (0,0) circle (1);",
                 r"\draw[naranjo,thick] (0,0)--(1,0) node[midway,above] {\scriptsize$1$};\draw[verde,thick] (0,0)--(-2,0) node[pos=0.75,above] {\scriptsize$2$};", esc=0.7)),
           P(r"Dibuja un segmento circular: un círculo, una cuerda y la región entre la cuerda y el arco menor.",
             fig(r"\draw[uc,line width=1pt] (0,0) circle (2);\fill[naranjo!30] (30:2) arc (30:150:2)--cycle;\draw[naranjo,thick] (30:2)--(150:2);", esc=0.7),
             alto=4.5)),
    "07": (E(r"Dibuja un cuadrado de lado $4$ cm con un círculo inscrito y sombrea la región fuera del círculo.",
             [r"Dibuja el cuadrado y traza sus diagonales para hallar el centro.",
              r"Con centro allí y radio $2$ cm (la mitad del lado), traza el círculo.",
              r"Sombrea las esquinas: $A=4^2-\pi\cdot2^2=16-4\pi\approx3{,}44$ cm$^2$."],
             fig(r"\fill[naranjo!30,even odd rule] (0,0) rectangle (4,4) (2,2) circle (2);\draw[uc,line width=1.1pt] (0,0) rectangle (4,4) (2,2) circle (2);",
                 r"\node[below] at (2,0) {$4$};", esc=0.6)),
           P(r"Dibuja un círculo de radio $2$ cm con un cuadrado inscrito y sombrea la región entre ellos.",
             fig(r"\fill[naranjo!30,even odd rule] (0,0) circle (2) (45:2)--(135:2)--(225:2)--(315:2)--cycle;"
                 r"\draw[uc,line width=1.1pt] (0,0) circle (2) (45:2)--(135:2)--(225:2)--(315:2)--cycle;", esc=0.7), alto=4.5)),
    "08": (E(r"Haz un esquema: «Una rueda de radio $30$ cm da $10$ vueltas. ¿Cuánto avanza?»",
             [r"Dibuja la rueda y su radio.",
              r"Dibuja una recta debajo: una vuelta recorre la longitud de la circunferencia, $2\pi r\approx188{,}4$ cm.",
              r"Diez vueltas: $\approx1\,884$ cm $\approx18{,}8$ m."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,1) circle (1);\draw[naranjo,thick] (0,1)--(1,1) node[midway,above] {\scriptsize$30$};",
                 r"\draw[thick] (-1.5,0)--(6,0);\draw[gris,dashed,->] (0,-0.3)--(5.5,-0.3) node[midway,below] {\scriptsize $1$ vuelta $=2\pi r$};", esc=0.7)),
           P(r"Haz un esquema y resuelve: «Una piscina circular de $4$ m de diámetro tiene alrededor un pasillo de $1$ m. "
             r"¿Cuál es el área del pasillo?»",
             fig(r"\fill[uc!25,even odd rule] (0,0) circle (3) (0,0) circle (2);\draw[uc,line width=1.1pt] (0,0) circle (3) (0,0) circle (2);", esc=0.55),
             alto=4.5)),
}

# ================================================================== 7B · Plano cartesiano y vectores
DATOS["7B-GEO-CART"] = {
    "01": (E(r"Ubica los pares ordenados $(3,2)$ y $(2,3)$ en el plano y compáralos.",
             [r"Dibuja los ejes: el $X$ horizontal y el $Y$ vertical, con la misma escala.",
              r"Para $(3,2)$: avanza $3$ en el eje $X$ y sube $2$. Para $(2,3)$: avanza $2$ y sube $3$.",
              r"Marca cada punto: no son el mismo, el orden importa."],
             plano([-1, 5], [-1, 5], [(3, 2, "$(3,2)$", "right"), (2, 3, "$(2,3)$", "above")],
                   r"\draw[naranjo,dashed] (3,0)--(3,2)--(0,2);")),
           P(r"Ubica en el plano los puntos $(4,1)$, $(1,4)$, $(0,3)$ y $(2,0)$.",
             plano([-1, 5], [-1, 5], [(4, 1, "", ""), (1, 4, "", ""), (0, 3, "", ""), (2, 0, "", "")]), alto=5)),
    "02": (E(r"Ubica $A(2,3)$, $B(-3,2)$, $C(-2,-3)$ y $D(3,-1)$ y di en qué cuadrante está cada uno.",
             [r"Dibuja los ejes con números negativos a la izquierda y abajo.",
              r"Ubica cada punto avanzando primero en $X$ (derecha si es positivo, izquierda si es negativo) y luego en $Y$.",
              r"Los cuadrantes se numeran I, II, III, IV en sentido antihorario desde arriba a la derecha."],
             plano([-4, 4], [-4, 4], [(2, 3, "$A$", "right"), (-3, 2, "$B$", "left"), (-2, -3, "$C$", "left"), (3, -1, "$D$", "right")],
                   r"\node[gris] at (3,3.3) {\scriptsize I};\node[gris] at (-3,3.3) {\scriptsize II};\node[gris] at (-3,-3.3) {\scriptsize III};"
                   r"\node[gris] at (3,-3.3) {\scriptsize IV};")),
           P(r"Ubica $P(-4,1)$, $Q(0,-2)$, $R(3,3)$ y $S(-1,-4)$ y escribe su cuadrante o eje.",
             plano([-5, 4], [-5, 4], [(-4, 1, "$P$", "left"), (0, -2, "$Q$", "right"), (3, 3, "$R$", "right"), (-1, -4, "$S$", "left")]), alto=5.5)),
    "03": (E(r"Dibuja el punto $P(3,2)$ y sus simétricos respecto del eje $X$, del eje $Y$ y del origen.",
             [r"Ubica $P(3,2)$.",
              r"Respecto del eje $X$ cambia el signo de $y$: $(3,-2)$. Respecto del eje $Y$ cambia el de $x$: $(-3,2)$.",
              r"Respecto del origen cambian los dos: $(-3,-2)$."],
             plano([-4, 4], [-3, 3], [(3, 2, "$P$", "right"), (3, -2, "$P_X$", "right"), (-3, 2, "$P_Y$", "left"), (-3, -2, "$P_O$", "left")],
                   r"\draw[gris,dashed] (3,2)--(3,-2) (3,2)--(-3,2) (3,2)--(-3,-2);")),
           P(r"Dibuja $Q(-2,3)$ y sus simétricos respecto de ambos ejes y del origen.",
             plano([-4, 4], [-4, 4], [(-2, 3, "$Q$", "left"), (-2, -3, "", ""), (2, 3, "", ""), (2, -3, "", "")]), alto=5.5)),
    "04": (E(r"Dibuja el vector $\vec v=(4,2)$ desde el origen y desde el punto $(-3,-1)$.",
             [r"Desde el origen, avanza $4$ en $X$ y sube $2$ en $Y$: ahí va la punta de la flecha.",
              r"Desde $(-3,-1)$ haz el mismo desplazamiento: llegas a $(1,1)$.",
              r"Las dos flechas son el mismo vector: igual largo, dirección y sentido."],
             plano([-4, 5], [-2, 3], [], vec(0, 0, 4, 2, r"$\vec v$") + vec(-3, -1, 1, 1, r"$\vec v$", pos="midway,above left"))),
           P(r"Dibuja los vectores $\vec u=(3,-2)$ y $\vec w=(-1,4)$ desde el origen.",
             plano([-3, 4], [-3, 5], [], vec(0, 0, 3, -2, r"$\vec u$", pos="midway,below") + vec(0, 0, -1, 4, r"$\vec w$", "naranjo", "midway,left")), alto=5.5)),
    "05": (E(r"Dibuja el triángulo de vértices $A(1,1)$, $B(5,1)$ y $C(3,4)$ y calcula su área.",
             [r"Ubica los tres vértices en el plano.",
              r"Únelos en orden con la regla.",
              r"La base $\overline{AB}$ mide $4$ y la altura (de $C$ a la base) $3$: $A=\dfrac{4\cdot3}{2}=6$."],
             plano([-1, 6], [-1, 5], [(1, 1, "$A$", "left"), (5, 1, "$B$", "right"), (3, 4, "$C$", "above")],
                   polic([(1, 1), (5, 1), (3, 4)]) + r"\draw[naranjo,dashed] (3,4)--(3,1);")),
           P(r"Dibuja el rectángulo de vértices $(-2,-1)$, $(3,-1)$, $(3,2)$ y $(-2,2)$ y calcula su perímetro y área.",
             plano([-3, 4], [-2, 3], [], polic([(-2, -1), (3, -1), (3, 2), (-2, 2)])), alto=5)),
    "06": (E(r"Haz un esquema: «Un robot parte de $(0,0)$, avanza $3$ a la derecha y $4$ hacia arriba. ¿A qué distancia "
             r"en línea recta queda?»",
             [r"Dibuja el recorrido en el plano con dos flechas.",
              r"Une el inicio con el final: se forma un triángulo rectángulo de catetos $3$ y $4$.",
              r"La distancia es la hipotenusa: $5$."],
             plano([-1, 5], [-1, 5], [], vec(0, 0, 3, 0, "$3$", pos="midway,below") + vec(3, 0, 3, 4, "$4$", pos="midway,right")
                   + r"\draw[naranjo,thick,dashed] (0,0)--(3,4) node[midway,above left] {$5$};")),
           P(r"Un barco parte de $(1,-2)$ y se desplaza según el vector $(-3,5)$. Dibuja el recorrido y el punto de llegada.",
             plano([-3, 3], [-3, 4], [(1, -2, "", ""), (-2, 3, "", "")], vec(1, -2, -2, 3)), alto=5.5)),
}

# ================================================================== 8B · Prismas y cilindros
DATOS["8B-GEO-PRIS"] = {
    "01": (E(r"Dibuja un prisma de base rectangular en perspectiva y cuenta sus caras, aristas y vértices.",
             [r"Dibuja un rectángulo (la cara de adelante).",
              r"Desde cada vértice, traza segmentos iguales y paralelos en diagonal hacia atrás.",
              r"Une los extremos: las aristas que no se ven van \textbf{punteadas}. $C+V-A=6+8-12=2$ (Euler)."],
             prisma_rect(4, 2.5, 3)),
           P(r"Dibuja un prisma de base triangular en perspectiva y comprueba la fórmula de Euler.", prisma_tri(3, 2.5, 3), alto=5)),
    "02": (E(r"Dibuja la red de un cubo de arista $2$ cm.",
             [r"Dibuja una tira de cuatro cuadrados de $2$ cm en fila (las caras laterales).",
              r"Agrega un cuadrado arriba y otro abajo de uno de ellos (tapa y base).",
              r"Al doblar por las líneas, se arma el cubo. Área total $=6\cdot2^2=24$ cm$^2$."],
             fig(r"\fill[uc!8] (0,1) rectangle (4,2) (1,0) rectangle (2,3);\draw[uc,line width=1.1pt] (0,1) grid (4,2) (1,0) grid (2,3);", esc=0.9)),
           P(r"Dibuja la red de un prisma rectangular de $3\times2\times1$ cm.",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,1) rectangle (3,3) (3,1) rectangle (4,3) (4,1) rectangle (7,3) (7,1) rectangle (8,3)"
                 r" (0,0) rectangle (3,1) (0,3) rectangle (3,4);", esc=0.6), alto=4.5)),
    "03": (E(r"Arma con cubitos un prisma de $3\times2\times2$ y cuenta su volumen.",
             [r"Dibuja la capa de abajo: $3\times2=6$ cubitos.",
              r"Dibuja una segunda capa igual encima.",
              r"Cuenta: $2$ capas de $6$, $12$ cubos unidad. $V=3\cdot2\cdot2=12$."],
             fig(r"\foreach \x in {0,1,2} \foreach \y in {0,1} {\draw[uc,fill=uc!12] (\x,\y) rectangle ++(1,1);}",
                 r"\foreach \y in {0,1} \foreach \z in {0,1} {\draw[uc,fill=uc!22] (3+0.55*\z,\y+0.35*\z)--++(0.55,0.35)--++(0,1)--++(-0.55,-0.35)--cycle;}",
                 r"\foreach \x in {0,1,2} \foreach \z in {0,1} {\draw[uc,fill=uc!5] (\x+0.55*\z,2+0.35*\z)--++(1,0)--++(0.55,0.35)--++(-1,0)--cycle;}",
                 esc=0.7)),
           P(r"Dibuja con cubitos un prisma de volumen $8$ unidades cúbicas que no sea un cubo.",
             prisma_rect(4, 1, 2, ("$4$", "$1$", "$2$")), alto=4.5)),
    "04": (E(r"Dibuja un paralelepípedo de $5\times3\times2$ cm y calcula su volumen.",
             [r"Dibuja la cara frontal de $5\times3$.",
              r"Traza las aristas de profundidad ($2$ cm, en diagonal y más cortas por la perspectiva).",
              r"Cierra la figura con las aristas ocultas punteadas. $V=5\cdot3\cdot2=30$ cm$^3$."],
             prisma_rect(5, 3, 2, ("$5$", "$3$", "$2$"))),
           P(r"Dibuja un cubo de arista $3$ cm en perspectiva y calcula su volumen.", prisma_rect(3, 3, 3, ("$3$", "$3$", "$3$")), alto=5)),
    "05": (E(r"Dibuja un prisma triangular cuya base es un triángulo de base $4$ y altura $3$, con largo $6$.",
             [r"Dibuja la base triangular de frente con su altura.",
              r"Desde cada vértice, traza aristas paralelas hacia atrás (largo del prisma).",
              r"Une los extremos. $V=\text{área basal}\cdot h=\dfrac{4\cdot3}{2}\cdot6=36$."],
             prisma_tri(4, 3, 4, ("$4$", "$3$", "$6$"))),
           P(r"Dibuja un prisma de base triangular equilátera de lado $3$ y largo $5$.", prisma_tri(3, 2.6, 3), alto=5)),
    "06": (E(r"Dibuja un cilindro de radio $2$ y altura $4$.",
             [r"Dibuja una elipse para la tapa (un círculo visto en perspectiva).",
              r"Baja dos segmentos verticales de largo $4$ desde los extremos de la elipse.",
              r"Dibuja la base: la mitad de adelante continua y la de atrás punteada. $V=\pi r^2h=16\pi$."],
             cilindro(2, 4, ("$2$", "$4$"))),
           P(r"Dibuja un cilindro de radio $1$ y altura $3$ y su red (dos círculos y un rectángulo).",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,0) rectangle (6.28,3) (3.14,4) circle (1) (3.14,-1) circle (1);", esc=0.5), alto=5)),
    "07": (E(r"Dibuja un cuerpo formado por un cubo de arista $2$ con un cilindro encima.",
             [r"Dibuja el cubo en perspectiva.",
              r"Sobre la cara superior, dibuja la base del cilindro (una elipse).",
              r"Sube las líneas del cilindro y dibuja su tapa. El volumen es la suma de los dos volúmenes."],
             fig(prisma_rect(2, 2, 2).replace(r"\begin{tikzpicture}[scale=0.6,font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}"),
                 r"\begin{scope}[shift={(1.55,2.35)}]\draw[uc,line width=1.1pt,fill=naranjo!15] (-0.7,0)--(-0.7,1.6) arc (180:360:0.7 and 0.25)--(0.7,0) arc (0:-180:0.7 and 0.25);"
                 r"\draw[uc,line width=1.1pt,fill=naranjo!8] (0,1.6) ellipse (0.7 and 0.25);\end{scope}", esc=0.6)),
           P(r"Dibuja un cuerpo formado por dos paralelepípedos, uno sobre otro, de distinto tamaño.",
             prisma_rect(4, 1.5, 2), alto=5)),
    "08": (E(r"Haz un esquema: «Un estanque de $2$ m por $1{,}5$ m por $1$ m, ¿cuántos litros caben?»",
             [r"Dibuja el estanque como un paralelepípedo y rotula sus medidas.",
              r"Calcula el volumen: $2\cdot1{,}5\cdot1=3$ m$^3$.",
              r"Como $1$ m$^3=1\,000$ L, caben $3\,000$ L."],
             prisma_rect(4, 2, 3, ("$2$ m", "$1$ m", "$1{,}5$ m"))),
           P(r"Haz un esquema y resuelve: «Una lata cilíndrica tiene $8$ cm de diámetro y $12$ cm de alto. ¿Cuál es su volumen?»",
             cilindro(1.5, 3.5, ("$4$", "$12$")), alto=5)),
}

# ================================================================== 8B · Pitágoras
def rectangulo_tri(a, b, labs=("$a$", "$b$", "$c$"), esc=0.7):
    return triangulo((0, 0), (a, 0), (0, b), nombres="ABC", lados=(labs[0], labs[1], labs[2]), recto="A", esc=esc)


DATOS["8B-GEO-PIT"] = {
    "01": (E(r"Dibuja un triángulo rectángulo de catetos $3$ y $4$ con un cuadrado sobre cada lado.",
             [r"Dibuja los catetos de $3$ y $4$ cuadros formando un ángulo recto y une sus extremos (hipotenusa).",
              r"Sobre cada cateto dibuja un cuadrado: tienen $9$ y $16$ cuadros.",
              r"Sobre la hipotenusa dibuja otro cuadrado: tiene $25=9+16$. Es el \textbf{teorema de Pitágoras}."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!10] (0,0)--(4,0)--(0,3)--cycle;",
                 r"\draw[naranjo,thick,fill=naranjo!10] (0,0)--(4,0)--(4,-4)--(0,-4)--cycle;\node at (2,-2) {$16$};",
                 r"\draw[verde,thick,fill=verde!10] (0,0)--(0,3)--(-3,3)--(-3,0)--cycle;\node at (-1.5,1.5) {$9$};",
                 r"\draw[tinta,thick,fill=gray!10] (4,0)--(0,3)--(3,7)--(7,4)--cycle;\node at (3.5,3.5) {$25$};", esc=0.42)),
           P(r"Dibuja en la cuadrícula un triángulo rectángulo de catetos $6$ y $8$ cuadros y comprueba el teorema.",
             rectangulo_tri(4, 3, ("$10$", "$6$", "$8$")), alto=5)),
    "02": (E(r"Dibuja un triángulo rectángulo de catetos $5$ cm y $12$ cm y calcula su hipotenusa.",
             [r"Dibuja un cateto, y con la escuadra el otro, perpendicular.",
              r"Une los extremos libres: es la hipotenusa $c$.",
              r"$c^2=5^2+12^2=169$, así que $c=13$ cm (compruébalo midiendo)."],
             rectangulo_tri(4.8, 2, ("$c$", "$5$", "$12$"))),
           P(r"Dibuja un triángulo rectángulo de catetos $9$ y $12$ cm. Calcula y mide la hipotenusa.",
             rectangulo_tri(4, 3, ("$c$", "$9$", "$12$")), alto=5)),
    "03": (E(r"Dibuja un triángulo rectángulo con hipotenusa $10$ y un cateto $6$ y calcula el otro cateto.",
             [r"Dibuja el cateto conocido de $6$ y, perpendicular, una recta para el otro cateto.",
              r"Con el compás abierto en $10$ y centro en el extremo del cateto, corta la recta: ahí termina la hipotenusa.",
              r"$b^2=10^2-6^2=64$, $b=8$."],
             rectangulo_tri(4, 3, ("$10$", "$6$", "$b$"))),
           P(r"Dibuja un triángulo rectángulo de hipotenusa $17$ y cateto $8$ (a escala) y calcula el otro cateto.",
             rectangulo_tri(4.5, 2.4, ("$17$", "$8$", "$15$")), alto=4.5)),
    "04": (E(r"Construye un triángulo de lados $6$, $8$ y $10$ y comprueba que es rectángulo.",
             [r"Dibuja el lado de $10$ y traza arcos de radio $6$ y $8$ desde sus extremos.",
              r"Une los extremos con el punto de corte.",
              r"Como $6^2+8^2=100=10^2$, el triángulo es rectángulo (recíproco). Compruébalo con la escuadra."],
             triangulo((0, 0), (5, 0), (1.8, 2.4), lados=("$8$", "$6$", "$10$"), recto="C", esc=0.75)),
           P(r"Construye un triángulo de lados $5$, $6$ y $8$ cm. ¿Es rectángulo? Compruébalo.",
             triangulo((0, 0), (4, 0), (0.78, 1.95), lados=("$6$", "$5$", "$8$"), esc=0.75), alto=5)),
    "05": (E(r"Dibuja un triángulo equilátero de lado $4$ y calcula su altura.",
             [r"Construye el equilátero con regla y compás.",
              r"Traza la altura: cae en el punto medio de la base y forma dos triángulos rectángulos.",
              r"$h^2=4^2-2^2=12$, $h=2\sqrt3\approx3{,}46$."],
             triangulo((0, 0), (4, 0), (2, 3.46), esc=0.7, fill="uc!6").pt("M", 2, 0, dir="below").seg("C", "M", "$h$", st="naranjo,thick")
             .ang("A", "M", "C", recto=True).seg("A", "M", "$2$", st="uc,thick").seg("A", "C", "$4$", st="uc,line width=1.1pt")),
           P(r"Dibuja un cuadrado de lado $3$ y su diagonal. Calcula la diagonal.",
             poligono([(0, 0), (3, 0), (3, 3), (0, 3)], esc=0.8).seg("A", "C", "$d$", st="naranjo,thick"), alto=4.5)),
    "06": (E(r"Dibuja un rectángulo de $8\times6$ y calcula su diagonal.",
             [r"Dibuja el rectángulo.",
              r"Traza la diagonal: divide al rectángulo en dos triángulos rectángulos.",
              r"$d^2=8^2+6^2=100$, $d=10$."],
             poligono([(0, 0), (4, 0), (4, 3), (0, 3)], lados=("$8$", "$6$", None, None), esc=0.8).seg("A", "C", "$d$", st="naranjo,thick")),
           P(r"Dibuja un cubo de arista $2$ y la diagonal de una de sus caras. Calcula su medida.",
             prisma_rect(2.5, 2.5, 2.5), alto=4.5)),
    "07": (E(r"Haz un esquema: «Una escalera de $5$ m se apoya en una pared con su pie a $3$ m. ¿A qué altura llega?»",
             [r"Dibuja la pared (vertical) y el suelo (horizontal): forman un ángulo recto.",
              r"Dibuja la escalera como la hipotenusa y rotula $5$ y $3$.",
              r"$h^2=5^2-3^2=16$, la escalera llega a $4$ m."],
             fig(r"\draw[gris,line width=2pt] (0,0)--(0,4.6);\draw[gris,line width=2pt] (-0.4,0)--(3.6,0);",
                 r"\draw[naranjo,line width=1.4pt] (3,0)--(0,4) node[midway,above right] {$5$ m};\node[below] at (1.5,0) {$3$ m};"
                 r"\node[left] at (0,2) {$h$};\draw (0,0) rectangle (0.3,0.3);", esc=0.7)),
           P(r"Haz un esquema y resuelve: «Un poste de $12$ m se sujeta con un cable atado a $5$ m de su base. ¿Cuánto mide el cable?»",
             rectangulo_tri(2.5, 4, ("$13$", "$12$", "$5$")), alto=5)),
}

# ================================================================== 8B · Isometrías
def plano_fig(xr, yr, *polys, extra=""):
    return plano(xr, yr, [], "".join(polys) + extra)


TRI = [(1, 1), (3, 1), (1, 3)]


def mover(ps, f):
    return [f(x, y) for x, y in ps]


DATOS["8B-GEO-ISO"] = {
    "01": (E(r"Dibuja un triángulo y una copia trasladada: comprueba que conserva forma, tamaño y orientación.",
             [r"Dibuja el triángulo $ABC$ en la cuadrícula.",
              r"Mueve cada vértice la misma cantidad de cuadros en la misma dirección.",
              r"Une los nuevos vértices: la figura es \textbf{congruente} y mantiene la orientación."],
             plano_fig([-1, 8], [-1, 5], polic(TRI), polic(mover(TRI, lambda x, y: (x + 4, y + 1)), "naranjo", "naranjo!15"))),
           P(r"Dibuja un cuadrilátero y su imagen al trasladarlo $3$ unidades a la izquierda.",
             plano_fig([-4, 5], [-1, 4], polic([(1, 0), (3, 0), (4, 2), (1, 3)]), polic([(-2, 0), (0, 0), (1, 2), (-2, 3)], "naranjo", "naranjo!15")),
             alto=5)),
    "02": (E(r"Traslada el triángulo $A(1,1)$, $B(3,1)$, $C(1,3)$ según el vector $\vec v=(4,-1)$.",
             [r"Dibuja el triángulo y el vector $\vec v$.",
              r"Suma $\vec v$ a cada vértice: $A'(5,0)$, $B'(7,0)$, $C'(5,2)$.",
              r"Une los vértices imagen."],
             plano_fig([-1, 8], [-2, 4], polic(TRI), polic(mover(TRI, lambda x, y: (x + 4, y - 1)), "naranjo", "naranjo!15"),
                       extra=vec(1, 3, 5, 2, r"$\vec v$", "verde"))),
           P(r"Traslada el cuadrado de vértices $(0,0)$, $(2,0)$, $(2,2)$, $(0,2)$ según $\vec v=(-3,2)$.",
             plano_fig([-4, 3], [-1, 5], polic([(0, 0), (2, 0), (2, 2), (0, 2)]), polic([(-3, 2), (-1, 2), (-1, 4), (-3, 4)], "naranjo", "naranjo!15")),
             alto=5.5)),
    "03": (E(r"Refleja el triángulo $A(1,1)$, $B(3,1)$, $C(1,3)$ respecto del eje $Y$.",
             [r"Desde cada vértice, mide la distancia perpendicular al eje $Y$.",
              r"Marca el punto a la misma distancia al otro lado: $A'(-1,1)$, $B'(-3,1)$, $C'(-1,3)$.",
              r"Une los puntos: la imagen está «dada vuelta» (cambia la orientación)."],
             plano_fig([-4, 4], [-1, 4], polic(TRI), polic(mover(TRI, lambda x, y: (-x, y)), "naranjo", "naranjo!15"))),
           P(r"Refleja el triángulo $(1,1)$, $(4,1)$, $(2,3)$ respecto del eje $X$.",
             plano_fig([-1, 5], [-4, 4], polic([(1, 1), (4, 1), (2, 3)]), polic([(1, -1), (4, -1), (2, -3)], "naranjo", "naranjo!15")), alto=5.5)),
    "04": (E(r"Aplica al triángulo $A(1,1)$, $B(3,1)$, $C(1,3)$ una simetría central de centro $O(0,0)$.",
             [r"Une cada vértice con el centro $O$ y prolonga la misma distancia al otro lado.",
              r"Obtienes $A'(-1,-1)$, $B'(-3,-1)$, $C'(-1,-3)$: se cambian los dos signos.",
              r"Une los puntos: es un giro de $180^\circ$."],
             plano_fig([-4, 4], [-4, 4], polic(TRI), polic(mover(TRI, lambda x, y: (-x, -y)), "naranjo", "naranjo!15"),
                       extra=r"\draw[gris,dashed] (1,3)--(-1,-3) (3,1)--(-3,-1);")),
           P(r"Aplica una simetría central de centro $(0,0)$ al segmento de extremos $(2,1)$ y $(4,3)$.",
             plano_fig([-5, 5], [-4, 4], r"\draw[uc,line width=1.2pt] (2,1)--(4,3);\draw[naranjo,line width=1.2pt] (-2,-1)--(-4,-3);"), alto=5.5)),
    "05": (E(r"Rota el triángulo $A(1,1)$, $B(3,1)$, $C(1,3)$ en $90^\circ$ antihorario con centro en el origen.",
             [r"Cada punto $(x,y)$ pasa a $(-y,x)$.",
              r"$A'(-1,1)$, $B'(-1,3)$, $C'(-3,1)$.",
              r"Une los vértices y comprueba con el transportador que $\angle AOA'=90^\circ$."],
             plano_fig([-4, 4], [-1, 4], polic(TRI), polic(mover(TRI, lambda x, y: (-y, x)), "naranjo", "naranjo!15"),
                       extra=r"\draw[gris,dashed] (1,1)--(0,0)--(-1,1);")),
           P(r"Rota el segmento de $(1,0)$ a $(3,2)$ en $180^\circ$ con centro en el origen.",
             plano_fig([-4, 4], [-3, 3], r"\draw[uc,line width=1.2pt] (1,0)--(3,2);\draw[naranjo,line width=1.2pt] (-1,0)--(-3,-2);"), alto=5)),
    "06": (E(r"Refleja el triángulo respecto del eje $Y$ y luego trasládalo según $(0,-4)$.",
             [r"Primero la reflexión: $A'(-1,1)$, $B'(-3,1)$, $C'(-1,3)$.",
              r"Después la traslación de la imagen: $A''(-1,-3)$, $B''(-3,-3)$, $C''(-1,-1)$.",
              r"Dibuja las tres figuras: la composición se aplica en orden."],
             plano_fig([-4, 4], [-4, 4], polic(TRI), polic(mover(TRI, lambda x, y: (-x, y)), "gris", "gray!15"),
                       polic(mover(TRI, lambda x, y: (-x, y - 4)), "naranjo", "naranjo!15"))),
           P(r"Traslada el triángulo $(1,1)$, $(3,1)$, $(1,3)$ según $(2,0)$ y luego refléjalo respecto del eje $X$.",
             plano_fig([-1, 6], [-4, 4], polic(TRI), polic([(3, -1), (5, -1), (3, -3)], "naranjo", "naranjo!15")), alto=5.5)),
    "07": (E(r"Dibuja los ejes de simetría de un rectángulo y de un cuadrado.",
             [r"Dibuja las dos figuras.",
              r"Un eje de simetría divide la figura en dos partes que coinciden al doblar.",
              r"El rectángulo tiene $2$ ejes; el cuadrado, $4$ (también las diagonales)."],
             fig(polic([(0, 0), (4, 0), (4, 2), (0, 2)]), r"\draw[naranjo,dashed,thick] (2,-0.4)--(2,2.4) (-0.4,1)--(4.4,1);",
                 polic([(5.5, 0), (7.5, 0), (7.5, 2), (5.5, 2)]),
                 r"\draw[naranjo,dashed,thick] (6.5,-0.4)--(6.5,2.4) (5.1,1)--(7.9,1) (5.2,-0.3)--(7.8,2.3) (5.2,2.3)--(7.8,-0.3);", esc=0.65)),
           P(r"Dibuja un triángulo equilátero y un hexágono regular con todos sus ejes de simetría.",
             regular(6, r=1.6), alto=5)),
    "08": (E(r"Haz un esquema: un logo se forma reflejando una «L» respecto de una recta vertical.",
             [r"Dibuja la figura original en la cuadrícula.",
              r"Dibuja la recta de reflexión.",
              r"Refleja cada vértice a la misma distancia del otro lado y une."],
             plano_fig([-4, 4], [-1, 4], polic([(1, 0), (3, 0), (3, 1), (2, 1), (2, 3), (1, 3)]),
                       polic([(-1, 0), (-3, 0), (-3, 1), (-2, 1), (-2, 3), (-1, 3)], "naranjo", "naranjo!15"),
                       extra=r"\draw[verde,thick,dashed] (0,-1)--(0,4);")),
           P(r"Diseña un patrón trasladando un cuadrado tres veces según el vector $(2,1)$.",
             plano_fig([-1, 8], [-1, 5], *[polic([(2 * k, k), (2 * k + 1, k), (2 * k + 1, k + 1), (2 * k, k + 1)]) for k in range(4)]), alto=5)),
}

# ================================================================== 1M · Pirámide y cono
DATOS["1M-GEO-CONO"] = {
    "01": (E(r"Dibuja una pirámide de base cuadrada y señala su altura y su apotema.",
             [r"Dibuja la base cuadrada en perspectiva (un paralelogramo), con las aristas de atrás punteadas.",
              r"Marca el vértice (cúspide) sobre el centro de la base y únelo con los cuatro vértices de la base.",
              r"La \textbf{altura} va del vértice al centro de la base; la \textbf{apotema}, del vértice al punto medio de una arista basal."],
             piramide(3, 3.5, ("", "$h$", "$ap$"))),
           P(r"Dibuja una pirámide de base triangular y cuenta sus caras, aristas y vértices.",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,0)--(3,0)--(1.6,3)--cycle;\draw[uc,line width=1.1pt,fill=uc!14] (3,0)--(2.2,0.9)--(1.6,3)--cycle;"
                 r"\draw[uc,dashed] (0,0)--(2.2,0.9);", esc=0.7), alto=5)),
    "02": (E(r"Dibuja una pirámide de base cuadrada de lado $6$ y altura $4$; calcula su volumen.",
             [r"Dibuja la pirámide y rotula el lado de la base y la altura.",
              r"Área basal: $6^2=36$.",
              r"$V=\dfrac{A_b\cdot h}{3}=\dfrac{36\cdot4}{3}=48$."],
             piramide(3, 3, ("$6$", "$4$", ""))),
           P(r"Dibuja una pirámide de base cuadrada de lado $4$ y apotema $5$ y calcula su área total.", piramide(3, 3, ("$4$", "", "$5$")), alto=5)),
    "03": (E(r"Dibuja un cono y su red.",
             [r"Dibuja la base como una elipse (con la mitad de atrás punteada) y el vértice arriba.",
              r"Une el vértice con los extremos de la elipse: son generatrices.",
              r"La red es un círculo (la base) y un sector circular (el manto) cuyo radio es la generatriz $g$."],
             fig(cono(1.2, 3, ("$r$", "$h$", "$g$")).replace(r"\begin{tikzpicture}[scale=0.6,font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}"),
                 r"\begin{scope}[xshift=4cm,yshift=1cm]\draw[uc,line width=1.1pt,fill=uc!8] (0,0)--(2.5,0) arc (0:130:2.5)--cycle;"
                 r"\draw[uc,line width=1.1pt,fill=uc!8] (-0.6,-1.2) circle (0.8);\end{scope}", esc=0.6)),
           P(r"Dibuja un cono de radio $5$ y altura $12$. ¿Cuánto mide su generatriz?", cono(1.2, 2.9, ("$5$", "$12$", "$g$")), alto=5)),
    "04": (E(r"Dibuja un cono de radio $3$ y generatriz $5$ y calcula su área total.",
             [r"Dibuja el cono y rotula $r=3$ y $g=5$.",
              r"Manto: $\pi r g=15\pi$. Base: $\pi r^2=9\pi$.",
              r"Área total: $24\pi\approx75{,}4$."],
             cono(1.5, 2.6, ("$3$", "", "$5$"))),
           P(r"Dibuja un cono de radio $9$ y altura $12$; calcula su generatriz y su área lateral.", cono(1.5, 2.0, ("$9$", "$12$", "$g$")), alto=5)),
    "05": (E(r"Dibuja un cono y un cilindro de igual base y altura y compara sus volúmenes.",
             [r"Dibuja un cilindro de radio $r$ y altura $h$.",
              r"Dibuja dentro un cono con la misma base y el vértice en el centro de la tapa.",
              r"El cono cabe $3$ veces en el cilindro: $V=\dfrac{\pi r^2h}{3}$."],
             fig(r"\draw[uc,thick] (-1.2,0)--(-1.2,3) (1.2,0)--(1.2,3);\draw[uc,thick] (0,3) ellipse (1.2 and 0.4);",
                 r"\draw[uc,thick] (-1.2,0) arc (180:360:1.2 and 0.4);\draw[uc,dashed] (1.2,0) arc (0:180:1.2 and 0.4);",
                 r"\fill[naranjo!25] (-1.2,0)--(0,3)--(1.2,0) arc (0:-180:1.2 and 0.4);\draw[naranjo,line width=1.1pt] (-1.2,0)--(0,3)--(1.2,0);", esc=0.75)),
           P(r"Dibuja un cono de radio $3$ y altura $7$ y calcula su volumen.", cono(1.3, 3, ("$3$", "$7$", "")), alto=5)),
    "06": (E(r"Dibuja un cuerpo formado por un cilindro con un cono encima (un lápiz).",
             [r"Dibuja el cilindro.",
              r"Sobre la tapa, con el mismo radio, dibuja el cono.",
              r"El volumen total es la suma: $V=\pi r^2h_1+\dfrac{\pi r^2h_2}{3}$."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (-0.8,0)--(-0.8,3) arc (180:360:0.8 and 0.25)--(0.8,0) arc (0:-180:0.8 and 0.25);",
                 r"\draw[uc,dashed] (0.8,0) arc (0:180:0.8 and 0.25);",
                 r"\draw[naranjo,line width=1.1pt,fill=naranjo!15] (-0.8,3)--(0,4.5)--(0.8,3) arc (0:-180:0.8 and 0.25);", esc=0.7)),
           P(r"Dibuja un helado: un cono de radio $3$ y altura $10$ con media esfera encima.",
             fig(r"\draw[naranjo,line width=1.1pt,fill=naranjo!15] (-1,2.5)--(0,0)--(1,2.5);\draw[uc,line width=1.1pt,fill=uc!10] (-1,2.5) arc (180:0:1);", esc=0.8), alto=5)),
}

# ================================================================== 1M · Homotecia
def homo(k, A=((1, 1), (2, 1), (1, 2)), xr=(-1, 6), yr=(-1, 6), centro=(0, 0)):
    cx, cy = centro
    img = [(cx + k * (x - cx), cy + k * (y - cy)) for x, y in A]
    ext = "".join(rf"\draw[gris,dashed] ({cx},{cy})--({x},{y});" for x, y in img)
    return plano(list(xr), list(yr), [(cx, cy, "$O$", "below left")], ext + polic(A) + polic(img, "naranjo", "naranjo!15"))


DATOS["1M-GEO-HOM"] = {
    "01": (E(r"Dibuja dos rectángulos proporcionales: $2\times1$ y $6\times3$.",
             [r"Dibuja el rectángulo de $2\times1$.",
              r"Multiplica cada medida por $3$ y dibuja el de $6\times3$.",
              r"Las razones son iguales: $\dfrac{6}{2}=\dfrac{3}{1}=3$."],
             fig(polic([(0, 0), (2, 0), (2, 1), (0, 1)]), polic([(3, 0), (9, 0), (9, 3), (3, 3)], "naranjo", "naranjo!15"),
                 r"\node[below] at (1,0) {\scriptsize$2$};\node[below] at (6,0) {\scriptsize$6$};", esc=0.55)),
           P(r"Dibuja un rectángulo de $3\times2$ y otro proporcional a él con razón $2$.",
             fig(polic([(0, 0), (3, 0), (3, 2), (0, 2)]), polic([(4, 0), (10, 0), (10, 4), (4, 4)], "naranjo", "naranjo!15"), esc=0.5), alto=4.5)),
    "02": (E(r"Aplica una homotecia de centro $O$ y razón $k=2$ al triángulo $ABC$.",
             [r"Traza rayos desde $O$ que pasen por cada vértice.",
              r"Sobre cada rayo, mide el doble de la distancia: $OA'=2\cdot OA$, etc.",
              r"Une $A'$, $B'$ y $C'$: la figura es semejante, con lados el doble de largos."],
             homo(2)),
           P(r"Aplica una homotecia de centro $O(0,0)$ y razón $k=3$ al segmento de $(1,0)$ a $(1,1)$.",
             homo(3, A=((1, 0), (2, 0), (2, 1), (1, 1)), xr=(-1, 7), yr=(-1, 4)), alto=5)),
    "03": (E(r"Aplica la homotecia de centro $(0,0)$ y razón $\dfrac{1}{2}$ al triángulo $(2,2)$, $(6,2)$, $(2,4)$.",
             [r"Multiplica cada coordenada por $\dfrac{1}{2}$: $(1,1)$, $(3,1)$, $(1,2)$.",
              r"Ubica los puntos imagen.",
              r"Únelos: la imagen es la mitad y está entre $O$ y la figura original."],
             homo(0.5, A=((2, 2), (6, 2), (2, 4)), xr=(-1, 7), yr=(-1, 5))),
           P(r"Aplica la homotecia de centro $(0,0)$ y razón $-1$ al triángulo $(1,1)$, $(3,1)$, $(1,2)$.",
             homo(-1, xr=(-4, 4), yr=(-3, 3)), alto=5)),
    "04": (E(r"Dibuja un cuadrado de lado $1$ y su homotético de razón $3$. Compara perímetros y áreas.",
             [r"Dibuja ambos cuadrados con el mismo centro de homotecia en una esquina.",
              r"El perímetro se multiplica por $k=3$: de $4$ pasa a $12$.",
              r"El área se multiplica por $k^2=9$: cuenta los $9$ cuadraditos."],
             fig(r"\fill[naranjo!12] (0,0) rectangle (3,3);\draw[gray!50] (0,0) grid (3,3);\draw[naranjo,line width=1.1pt] (0,0) rectangle (3,3);",
                 r"\fill[uc!30] (0,0) rectangle (1,1);\draw[uc,line width=1.1pt] (0,0) rectangle (1,1);", esc=0.8)),
           P(r"Dibuja un triángulo y su homotético de razón $2$. ¿Cuántas veces cabe el pequeño en el grande?",
             homo(2), alto=5)),
    "05": (E(r"Encuentra el centro de homotecia entre dos triángulos homotéticos.",
             [r"Une cada vértice con su imagen ($A$ con $A'$, $B$ con $B'$...) con una recta.",
              r"Las rectas se cortan en un punto: el \textbf{centro} $O$.",
              r"La razón es $k=\dfrac{OA'}{OA}$, midiendo con la regla."],
             homo(2, A=((2, 1), (3, 1), (2, 2)), xr=(-1, 7), yr=(-1, 5), centro=(1, 0))),
           P(r"Dibuja dos segmentos paralelos de $2$ y $4$ cm y encuentra un centro de homotecia entre ellos.",
             homo(2, A=((1, 1), (2, 1)), xr=(-1, 5), yr=(-1, 3)), alto=4.5)),
    "06": (E(r"Dibuja a escala $1:100$ una pieza de $4$ m por $3$ m.",
             [r"Escala $1:100$: $1$ cm del dibujo son $100$ cm $=1$ m reales.",
              r"La pieza mide $4$ cm por $3$ cm en el dibujo.",
              r"Dibuja el rectángulo y escribe la escala."],
             fig(polic([(0, 0), (4, 0), (4, 3), (0, 3)]), r"\node[below] at (2,0) {\scriptsize$4$ cm $\to4$ m};\node[left] at (0,1.5) {\scriptsize$3$ cm};"
                 r"\node at (2,1.5) {\scriptsize escala $1:100$};", esc=0.8)),
           P(r"Dibuja a escala $1:50$ una mesa de $1{,}5$ m por $1$ m.",
             fig(polic([(0, 0), (3, 0), (3, 2), (0, 2)]), r"\node[below] at (1.5,0) {\scriptsize$3$ cm};", esc=0.8), alto=4)),
}

# ================================================================== 1M · Semejanza
def par_tri(k=1.5, angs=True, esc=0.6):
    a = triangulo((0, 0), (3, 0), (1, 2), esc=esc, angs=(r"\scriptsize$\alpha$", r"\scriptsize$\beta$", None) if angs else (None,) * 3)
    t = a.tex().replace(rf"\begin{{tikzpicture}}[scale={esc},font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}")
    b = triangulo((4.8, 0), (4.8 + 3 * k, 0), (4.8 + k, 2 * k), nombres="DEF", esc=esc, fill="naranjo!12",
                  angs=(r"\scriptsize$\alpha$", r"\scriptsize$\beta$", None) if angs else (None,) * 3)
    t2 = b.tex().replace(rf"\begin{{tikzpicture}}[scale={esc},font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}")
    return fig(t, t2, esc=esc)


DATOS["1M-GEO-SEM"] = {
    "01": (E(r"Dibuja dos triángulos semejantes con razón $\dfrac{3}{2}$.",
             [r"Dibuja $\triangle ABC$.",
              r"Copia sus ángulos y multiplica cada lado por $1{,}5$ para dibujar $\triangle DEF$.",
              r"Los ángulos correspondientes son iguales y los lados proporcionales: $\triangle ABC\sim\triangle DEF$."],
             par_tri()),
           P(r"Dibuja un rectángulo de $2\times3$ y otro semejante de razón $2$.",
             fig(polic([(0, 0), (3, 0), (3, 2), (0, 2)]), polic([(4, 0), (10, 0), (10, 4), (4, 4)], "naranjo", "naranjo!15"), esc=0.5), alto=4.5)),
    "02": (E(r"Dibuja dos cuadrados de lados $2$ y $4$ y compara sus áreas.",
             [r"Dibuja los dos cuadrados.",
              r"La razón entre lados es $k=2$; entre perímetros también es $2$.",
              r"Divide el grande en cuadrados del tamaño del pequeño: caben $4=k^2$."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!12] (0,0) rectangle (2,2);",
                 r"\draw[naranjo,line width=1.1pt,fill=naranjo!12] (3,0) rectangle (7,4);\draw[naranjo,dashed] (5,0)--(5,4) (3,2)--(7,2);", esc=0.6)),
           P(r"Dibuja dos triángulos semejantes de razón $3$ y muestra cuántas veces cabe el pequeño en el grande.", par_tri(3, False, 0.45), alto=5)),
    "03": (E(r"Dibuja dos triángulos semejantes por el criterio AA.",
             [r"Dibuja $\triangle ABC$ con ángulos de $50^\circ$ y $60^\circ$.",
              r"Dibuja otro triángulo de distinto tamaño con los mismos dos ángulos.",
              r"El tercer ángulo también coincide ($70^\circ$): los triángulos son semejantes."],
             par_tri(1.6)),
           P(r"Dibuja dos triángulos con lados $3$, $4$, $5$ y $6$, $8$, $10$. ¿Son semejantes? ¿Por qué criterio?",
             par_tri(2, False, 0.45), alto=5)),
    "04": (E(r"Dibuja un triángulo y una paralela a un lado: muestra el triángulo semejante que se forma.",
             [r"Dibuja $\triangle ABC$.",
              r"Traza una recta paralela a $\overline{AB}$ que corte los otros lados en $D$ y $E$.",
              r"$\triangle DEC\sim\triangle ABC$, porque tienen los mismos ángulos (correspondientes)."],
             triangulo((0, 0), (5, 0), (2, 3.5), esc=0.7).pt("D", 1.2, 2.1, dir="left").pt("E", 3.8, 2.1, rot=False).seg("D", "E", st="naranjo,thick")
             .pt("Ee", 3.8, 2.1, rot="E", dir="right")),
           P(r"Dibuja un triángulo rectángulo y la altura a la hipotenusa. Señala los tres triángulos semejantes.",
             triangulo((0, 0), (5, 0), (1.8, 2.4), recto="C", esc=0.7).pt("H", 1.8, 0, dir="below").seg("C", "H", st="naranjo,thick"), alto=5)),
    "05": (E(r"Divide un segmento $\overline{AB}$ de $7$ cm en $3$ partes iguales usando el teorema de Tales.",
             [r"Desde $A$ traza una semirrecta auxiliar y marca en ella $3$ segmentos iguales con el compás.",
              r"Une la última marca con $B$.",
              r"Por las otras marcas traza paralelas a ese segmento: cortan $\overline{AB}$ en partes iguales."],
             fig(r"\draw[uc,line width=1.1pt] (0,0)--(6,0);\fill (0,0) circle (1.5pt) node[below] {$A$};\fill (6,0) circle (1.5pt) node[below] {$B$};",
                 r"\draw[gris] (0,0)--(5,2.5);\foreach \k in {1,2,3} {\fill ({1.5*\k},{0.75*\k}) circle (1.5pt);}",
                 r"\draw[naranjo,thick] (4.5,2.25)--(6,0) (3,1.5)--(4,0) (1.5,0.75)--(2,0);", esc=0.75)),
           P(r"Divide un segmento de $8$ cm en la razón $2:3$ usando el teorema de Tales.",
             fig(r"\draw[uc,line width=1.1pt] (0,0)--(6,0);\draw[gris] (0,0)--(5,2.5);\draw[naranjo,thick] (5,2.5)--(6,0) (2,1)--(2.4,0);", esc=0.75), alto=4)),
    "06": (E(r"Dibuja un triángulo rectángulo, la altura a la hipotenusa y rotula las proyecciones $p$ y $q$.",
             [r"Dibuja el triángulo rectángulo en $C$.",
              r"Traza la altura $h_c$ desde $C$ a la hipotenusa: cae en $H$.",
              r"La hipotenusa queda dividida en $p$ y $q$. Euclides: $h_c^2=p\cdot q$."],
             triangulo((0, 0), (5, 0), (1.8, 2.4), recto="C", esc=0.75, fill="uc!6").pt("H", 1.8, 0, dir="below")
             .seg("C", "H", "$h$", st="naranjo,thick").ang("A", "H", "C", recto=True)
             .raw(r"\node[below] at (0.9,-0.35) {$p$};\node[below] at (3.4,-0.35) {$q$};")),
           P(r"Dibuja un triángulo rectángulo con proyecciones $p=4$ y $q=9$. Calcula la altura.",
             triangulo((0, 0), (6.5, 0), (2, 3), recto="C", esc=0.6), alto=5)),
    "07": (E(r"Haz un esquema: «Un poste proyecta una sombra de $6$ m cuando una persona de $1{,}6$ m proyecta $1{,}2$ m».",
             [r"Dibuja el poste y su sombra, y al lado la persona y su sombra.",
              r"Los rayos del sol son paralelos: los triángulos son semejantes.",
              r"$\dfrac{h}{6}=\dfrac{1{,}6}{1{,}2}$, así que $h=8$ m."],
             fig(r"\draw[gris,thick] (-0.3,0)--(7.5,0);\draw[uc,line width=2pt] (0,0)--(0,4) node[midway,left] {$h$};",
                 r"\draw[naranjo,dashed,thick] (0,4)--(3,0);\node[below] at (1.5,0) {$6$ m};",
                 r"\draw[uc,line width=2pt] (5,0)--(5,1.07) node[midway,left] {\scriptsize$1{,}6$};\draw[naranjo,dashed,thick] (5,1.07)--(5.8,0);"
                 r"\node[below] at (5.4,0) {\scriptsize$1{,}2$};", esc=0.6)),
           P(r"Haz un esquema y resuelve: «Un árbol da una sombra de $10$ m y un palo de $2$ m da una de $2{,}5$ m».",
             fig(r"\draw[gris,thick] (-0.3,0)--(8,0);\draw[verde,line width=2pt] (0,0)--(0,4);\draw[naranjo,dashed] (0,4)--(5,0);"
                 r"\draw[uc,line width=2pt] (6.5,0)--(6.5,1);\draw[naranjo,dashed] (6.5,1)--(7.75,0);", esc=0.6), alto=4.5)),
}

# ================================================================== 2M · Esfera
DATOS["2M-GEO-ESF"] = {
    "01": (E(r"Dibuja una esfera y señala su centro, radio, diámetro y un círculo máximo.",
             [r"Traza una circunferencia (el contorno de la esfera).",
              r"Dibuja el ecuador como una elipse: la mitad de adelante continua y la de atrás punteada (círculo máximo).",
              r"Marca el centro $O$, un radio $r$ y un diámetro."],
             esfera(2, "$r$")),
           P(r"Dibuja una esfera de radio $3$ cm y un círculo menor (un plano que no pasa por el centro).",
             fig(esfera(2).replace(r"\begin{tikzpicture}[scale=0.6,font=\small,line join=round,line cap=round]", r"\begin{scope}").replace(r"\end{tikzpicture}", r"\end{scope}"),
                 r"\draw[naranjo,thick] (-1.5,1.3) arc (180:360:1.5 and 0.4);", esc=0.6), alto=5)),
    "02": (E(r"Dibuja una esfera de radio $3$ y calcula su área.",
             [r"Dibuja la esfera y su radio.",
              r"El área es $4$ veces la de su círculo máximo: $A=4\pi r^2$.",
              r"$A=4\pi\cdot9=36\pi\approx113{,}1$."],
             esfera(2, "$3$")),
           P(r"Dibuja una semiesfera de radio $2$ y calcula su área total (casquete más círculo).",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (-2,0) arc (180:0:2) arc (0:-180:2 and 0.6);\draw[uc,line width=1.1pt] (2,0) arc (0:180:2 and 0.6);", esc=0.6),
             alto=4.5)),
    "03": (E(r"Dibuja una esfera dentro de un cilindro que la contiene justo (teorema de Arquímedes).",
             [r"Dibuja un cilindro de radio $r$ y altura $2r$.",
              r"Dibuja la esfera tocando las tapas y el manto.",
              r"Arquímedes: $V_{\text{esfera}}=\dfrac{2}{3}V_{\text{cilindro}}=\dfrac{4}{3}\pi r^3$."],
             fig(r"\draw[uc,thick] (-1.5,-1.5)--(-1.5,1.5) (1.5,-1.5)--(1.5,1.5);\draw[uc,thick] (0,1.5) ellipse (1.5 and 0.4);",
                 r"\draw[uc,thick] (-1.5,-1.5) arc (180:360:1.5 and 0.4);\draw[uc,dashed] (1.5,-1.5) arc (0:180:1.5 and 0.4);",
                 r"\draw[naranjo,line width=1.1pt,fill=naranjo!15] (0,0) circle (1.5);\draw[naranjo] (-1.5,0) arc (180:360:1.5 and 0.4);", esc=0.75)),
           P(r"Dibuja una esfera de radio $3$ y calcula su volumen.", esfera(1.8, "$3$"), alto=4.5)),
    "04": (E(r"Dibuja dos esferas de radios $1$ y $2$ y compara sus volúmenes.",
             [r"Dibuja las dos esferas.",
              r"La razón de semejanza es $k=2$.",
              r"Los volúmenes están en razón $k^3=8$: la grande tiene $8$ veces el volumen."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!10] (0,0) circle (1);\draw[naranjo,line width=1.1pt,fill=naranjo!10] (3.5,0.5) circle (2);", esc=0.6)),
           P(r"Dibuja dos cubos semejantes de aristas $1$ y $3$ y compara sus volúmenes.", prisma_rect(3, 3, 3), alto=4.5)),
    "05": (E(r"Dibuja una cápsula: un cilindro con una semiesfera en cada extremo.",
             [r"Dibuja el cilindro acostado (rectángulo).",
              r"En cada extremo, dibuja media circunferencia del mismo radio.",
              r"Volumen: cilindro más una esfera completa (las dos mitades)."],
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (0,-1)--(4,-1) arc (-90:90:1)--(0,1) arc (90:270:1);"
                 r"\draw[uc,dashed] (0,-1)--(0,1) (4,-1)--(4,1);", esc=0.7)),
           P(r"Dibuja un silo: un cilindro de radio $2$ y altura $6$ con media esfera encima.",
             fig(r"\draw[uc,line width=1.1pt,fill=uc!8] (-1,0)--(-1,3) arc (180:0:1)--(1,0)--cycle;", esc=0.8), alto=5)),
}

# ================================================================== 2M · Trigonometría
def tri_rect(a=4, b=3, labs=None, ang="A", esc=0.75):
    f = triangulo((0, 0), (a, 0), (a, b), recto="B", esc=esc, lados=labs or (None, None, None))
    if ang:
        f.ang("B", "A", "C", r"$\alpha$")
    return f


DATOS["2M-GEO-TRIG"] = {
    "01": (E(r"Dibuja un triángulo rectángulo y rotula, respecto de $\alpha$, el cateto opuesto, el adyacente y la hipotenusa.",
             [r"Dibuja el triángulo rectángulo en $B$ y marca el ángulo agudo $\alpha$ en $A$.",
              r"La \textbf{hipotenusa} está frente al ángulo recto.",
              r"El cateto \textbf{opuesto} está frente a $\alpha$; el \textbf{adyacente} lo forma junto a la hipotenusa."],
             tri_rect(labs=(r"\scriptsize op.", r"\scriptsize hip.", r"\scriptsize ady."))),
           P(r"Dibuja un triángulo rectángulo y rotula los catetos opuesto y adyacente respecto del otro ángulo agudo.",
             tri_rect(), alto=4.5)),
    "02": (E(r"Dibuja un triángulo rectángulo de catetos $3$ y $4$ y calcula $\operatorname{sen}\alpha$, $\cos\alpha$ y $\tan\alpha$.",
             [r"Dibuja los catetos de $4$ (adyacente) y $3$ (opuesto) y la hipotenusa: $5$.",
              r"$\operatorname{sen}\alpha=\dfrac{3}{5}$, $\cos\alpha=\dfrac{4}{5}$, $\tan\alpha=\dfrac{3}{4}$.",
              r"Mide $\alpha$ con el transportador: unos $37^\circ$."],
             tri_rect(labs=("$3$", "$5$", "$4$"))),
           P(r"Dibuja un triángulo rectángulo de catetos $5$ y $12$ y calcula las razones del ángulo menor.", tri_rect(4.8, 2), alto=4.5)),
    "03": (E(r"Dibuja la mitad de un triángulo equilátero de lado $2$ para obtener las razones de $30^\circ$ y $60^\circ$.",
             [r"Dibuja un equilátero de lado $2$ y traza su altura: queda un triángulo rectángulo.",
              r"Sus lados miden $1$, $\sqrt3$ y $2$; sus ángulos $30^\circ$, $60^\circ$ y $90^\circ$.",
              r"$\operatorname{sen}30^\circ=\dfrac{1}{2}$, $\cos30^\circ=\dfrac{\sqrt3}{2}$."],
             triangulo((0, 0), (2, 0), (2, 3.46), recto="B", lados=(r"$\sqrt3$", "$2$", "$1$"), angs=(r"\scriptsize$60^\circ$", None, r"\scriptsize$30^\circ$"), esc=0.8)),
           P(r"Dibuja la mitad de un cuadrado de lado $1$ (cortado por la diagonal) y obtén las razones de $45^\circ$.",
             triangulo((0, 0), (3, 0), (3, 3), recto="B", lados=("$1$", r"$\sqrt2$", "$1$"), esc=0.8), alto=4.5)),
    "04": (E(r"Dibuja un triángulo rectángulo con $\alpha=30^\circ$ e hipotenusa $10$; calcula el cateto opuesto.",
             [r"Dibuja el triángulo y rotula los datos.",
              r"El cateto opuesto se relaciona con la hipotenusa por el seno.",
              r"$x=10\cdot\operatorname{sen}30^\circ=5$."],
             triangulo((0, 0), (4.33, 0), (4.33, 2.5), recto="B", lados=("$x$", "$10$", None), angs=(r"\scriptsize$30^\circ$", None, None), esc=0.8)),
           P(r"Dibuja un triángulo rectángulo con $\alpha=40^\circ$ y cateto adyacente $8$. Calcula el opuesto.",
             tri_rect(4, 3.36), alto=4.5)),
    "05": (E(r"Dibuja un triángulo rectángulo de catetos $5$ y $5$ y calcula su ángulo $\alpha$.",
             [r"Dibuja los catetos iguales y la hipotenusa.",
              r"$\tan\alpha=\dfrac{5}{5}=1$.",
              r"$\alpha=\tan^{-1}(1)=45^\circ$. Compruébalo con el transportador."],
             tri_rect(3, 3, labs=("$5$", None, "$5$"))),
           P(r"Dibuja un triángulo rectángulo de catetos $2$ y $5$ y calcula sus ángulos agudos.", tri_rect(4, 1.6), alto=4)),
    "06": (E(r"Dibuja un triángulo rectángulo de hipotenusa $1$ y comprueba que $\operatorname{sen}^2\alpha+\cos^2\alpha=1$.",
             [r"Dibuja el triángulo con hipotenusa $1$.",
              r"Los catetos miden $\operatorname{sen}\alpha$ (opuesto) y $\cos\alpha$ (adyacente).",
              r"Por Pitágoras, $\operatorname{sen}^2\alpha+\cos^2\alpha=1^2$."],
             tri_rect(3.2, 2.4, labs=(r"$\operatorname{sen}\alpha$", "$1$", r"$\cos\alpha$"))),
           P(r"Dibuja un triángulo rectángulo y muestra que $\tan\alpha=\dfrac{\operatorname{sen}\alpha}{\cos\alpha}$.", tri_rect(), alto=4.5)),
    "07": (E(r"Haz un esquema: «Desde $20$ m de un edificio se ve su techo con un ángulo de elevación de $35^\circ$».",
             [r"Dibuja el suelo, el edificio vertical y la línea de visión.",
              r"El ángulo de elevación se mide desde la horizontal hacia arriba.",
              r"$h=20\cdot\tan35^\circ\approx14$ m."],
             fig(r"\draw[gris,thick] (-0.5,0)--(5,0);\draw[uc,line width=2pt] (4,0)--(4,2.8) node[midway,right] {$h$};",
                 r"\draw[naranjo,thick,dashed] (0,0)--(4,2.8);\draw[naranjo] (0.9,0) arc (0:35:0.9) node[midway,right] {\scriptsize$35^\circ$};"
                 r"\node[below] at (2,0) {$20$ m};\draw (4,0) rectangle (3.75,0.25);", esc=0.75)),
           P(r"Haz un esquema y resuelve: «Desde un faro de $30$ m se ve un bote con ángulo de depresión de $20^\circ$».",
             fig(r"\draw[gris,thick] (-0.5,0)--(6,0);\draw[uc,line width=2pt] (0,0)--(0,2.5);\draw[gris,dashed] (0,2.5)--(5,2.5);"
                 r"\draw[naranjo,thick,dashed] (0,2.5)--(5,0);", esc=0.75), alto=4.5)),
}

# ================================================================== 2M · Vectores
DATOS["2M-GEO-VEC"] = {
    "01": (E(r"Dibuja la fuerza de $4$ N hacia el este y otra de $3$ N hacia el norte.",
             [r"Elige una escala: $1$ cuadro $=1$ N.",
              r"Dibuja una flecha de $4$ cuadros hacia la derecha y otra de $3$ hacia arriba.",
              r"Una magnitud \textbf{vectorial} necesita módulo, dirección y sentido; una escalar, solo un número."],
             plano([-1, 5], [-1, 4], [], vec(0, 0, 4, 0, r"\scriptsize$4$ N", pos="midway,below") + vec(0, 0, 0, 3, r"\scriptsize$3$ N", "naranjo", "midway,left"))),
           P(r"Dibuja una velocidad de $5$ m/s hacia el noreste ($45^\circ$).", plano([-1, 5], [-1, 5], [], vec(0, 0, 3.5, 3.5)), alto=5)),
    "02": (E(r"Dibuja el vector $\overrightarrow{AB}$ con $A(1,1)$ y $B(4,5)$ y calcula su módulo.",
             [r"Ubica $A$ y $B$ y dibuja la flecha de $A$ a $B$.",
              r"Componentes: $(4-1,\,5-1)=(3,4)$.",
              r"Módulo: $\sqrt{3^2+4^2}=5$."],
             plano([-1, 5], [-1, 6], [(1, 1, "$A$", "left"), (4, 5, "$B$", "right")], vec(1, 1, 4, 5)
                   + r"\draw[naranjo,dashed] (1,1)--(4,1)--(4,5);")),
           P(r"Dibuja el vector de $P(-2,3)$ a $Q(4,-5)$ y calcula su módulo.", plano([-3, 5], [-6, 4], [], vec(-2, 3, 4, -5)), alto=5.5)),
    "03": (E(r"Suma gráficamente $\vec u=(3,1)$ y $\vec v=(1,3)$.",
             [r"Dibuja $\vec u$ desde el origen.",
              r"Desde la punta de $\vec u$, dibuja $\vec v$ (método del triángulo).",
              r"La suma va del origen a la punta de $\vec v$: $\vec u+\vec v=(4,4)$."],
             plano([-1, 5], [-1, 5], [], vec(0, 0, 3, 1, r"$\vec u$", pos="midway,below") + vec(3, 1, 4, 4, r"$\vec v$", "naranjo", "midway,right")
                   + vec(0, 0, 4, 4, r"$\vec u+\vec v$", "verde", "midway,above left"))),
           P(r"Suma gráficamente $\vec a=(2,-1)$ y $\vec b=(-1,3)$ con el método del paralelogramo.",
             plano([-2, 3], [-2, 3], [], vec(0, 0, 2, -1) + vec(0, 0, -1, 3, "", "naranjo") + vec(0, 0, 1, 2, "", "verde")), alto=5)),
    "04": (E(r"Dibuja $\vec u-\vec v$ con $\vec u=(4,1)$ y $\vec v=(1,3)$.",
             [r"Dibuja $\vec u$ y $\vec v$ desde el origen.",
              r"Restar es sumar el opuesto: dibuja $-\vec v=(-1,-3)$ desde la punta de $\vec u$.",
              r"El resultado: $\vec u-\vec v=(3,-2)$ (también va de la punta de $\vec v$ a la de $\vec u$)."],
             plano([-1, 5], [-3, 4], [], vec(0, 0, 4, 1, r"$\vec u$", pos="midway,above") + vec(0, 0, 1, 3, r"$\vec v$", "gris", "midway,left")
                   + vec(4, 1, 3, -2, r"$-\vec v$", "naranjo", "midway,right") + vec(0, 0, 3, -2, r"$\vec u-\vec v$", "verde", "midway,below left"))),
           P(r"Dibuja $\vec a-\vec b$ con $\vec a=(2,3)$ y $\vec b=(3,-1)$.", plano([-2, 4], [-2, 5], [], vec(0, 0, 2, 3) + vec(0, 0, 3, -1, "", "naranjo")), alto=5)),
    "05": (E(r"Dibuja $\vec v=(2,1)$, $2\vec v$ y $-\vec v$.",
             [r"Dibuja $\vec v$ desde el origen.",
              r"$2\vec v=(4,2)$: misma dirección y sentido, el doble de largo.",
              r"$-\vec v=(-2,-1)$: misma dirección, sentido contrario. Todos son paralelos."],
             plano([-3, 5], [-2, 3], [], vec(0, 0, 4, 2, r"$2\vec v$", "naranjo", "pos=0.8,above") + vec(0, 0, 2, 1, r"$\vec v$", pos="midway,below right")
                   + vec(0, 0, -2, -1, r"$-\vec v$", "verde", "midway,above left"))),
           P(r"Dibuja $\vec u=(1,-2)$, $3\vec u$ y $-\dfrac{1}{2}\vec u$.", plano([-2, 4], [-7, 2], [], vec(0, 0, 3, -6, "", "naranjo") + vec(0, 0, 1, -2)), alto=6)),
    "06": (E(r"Dibuja $\vec v=(3,4)$ y su vector unitario.",
             [r"Dibuja $\vec v$; su módulo es $5$.",
              r"El unitario tiene la misma dirección y largo $1$: $\hat v=\dfrac{\vec v}{5}=\left(\dfrac{3}{5},\dfrac{4}{5}\right)$.",
              r"Dibújalo sobre $\vec v$ y comprueba que mide $1$ con la escala del plano."],
             plano([-1, 4], [-1, 5], [], vec(0, 0, 3, 4, r"$\vec v$", pos="midway,right") + vec(0, 0, 0.6, 0.8, r"$\hat v$", "naranjo", "midway,left")
                   + r"\draw[gris,dashed] (0,0) circle (1);")),
           P(r"Dibuja $\vec w=(8,-6)$ y su vector unitario.", plano([-1, 9], [-7, 2], [], vec(0, 0, 8, -6) + vec(0, 0, 0.8, -0.6, "", "naranjo")), alto=6)),
    "07": (E(r"Escribe $\vec w=(5,4)$ como combinación lineal de $\vec a=(1,0)$ y $\vec b=(1,2)$ con un dibujo.",
             [r"Dibuja $\vec a$, $\vec b$ y $\vec w$.",
              r"Busca $s$ y $t$ con $s\vec a+t\vec b=\vec w$: $t=2$ (por la segunda componente) y $s=3$.",
              r"Dibuja $3\vec a$ y luego $2\vec b$ desde su punta: llegas a $\vec w$."],
             plano([-1, 6], [-1, 5], [], vec(0, 0, 3, 0, r"$3\vec a$", pos="midway,below") + vec(3, 0, 5, 4, r"$2\vec b$", "naranjo", "midway,right")
                   + vec(0, 0, 5, 4, r"$\vec w$", "verde", "midway,above left"))),
           P(r"Dibuja $\vec w=(1,5)$ como combinación lineal de $\vec a=(1,1)$ y $\vec b=(0,1)$.",
             plano([-1, 3], [-1, 6], [], vec(0, 0, 1, 1) + vec(1, 1, 1, 5, "", "naranjo") + vec(0, 0, 1, 5, "", "verde")), alto=5.5)),
    "08": (E(r"Haz un esquema: «Un avión vuela a $(4,0)$ y el viento lo empuja $(0,3)$. ¿Cuál es su velocidad real?»",
             [r"Dibuja la velocidad del avión y desde su punta la del viento.",
              r"La velocidad real es la suma: $(4,3)$.",
              r"Su módulo: $\sqrt{4^2+3^2}=5$."],
             plano([-1, 5], [-1, 4], [], vec(0, 0, 4, 0, r"\scriptsize avión", pos="midway,below") + vec(4, 0, 4, 3, r"\scriptsize viento", "naranjo", "midway,right")
                   + vec(0, 0, 4, 3, r"\scriptsize real", "verde", "midway,above left"))),
           P(r"Haz un esquema: «Un bote cruza un río a $(0,3)$ y la corriente lo arrastra $(2,0)$». ¿Hacia dónde va?",
             plano([-1, 3], [-1, 4], [], vec(0, 0, 0, 3) + vec(0, 3, 2, 3, "", "naranjo") + vec(0, 0, 2, 3, "", "verde")), alto=5)),
}

# ================================================================== 3M · Circunferencia
def circ_o(r=2, esc=0.7):
    return F(esc).pt("O", 0, 0, dir="below left").circ("O", r).dot("O")


def en_c(f, n, g, r=2, dir=None):
    import math
    return f.pt(n, r * math.cos(math.radians(g)), r * math.sin(math.radians(g)), dir=dir)


DATOS["3M-GEO-CIRC"] = {
    "01": (E(r"Dibuja una circunferencia, una cuerda $\overline{AB}$ y la perpendicular desde el centro a la cuerda.",
             [r"Traza la circunferencia de centro $O$ y una cuerda $\overline{AB}$.",
              r"Con la escuadra, traza la perpendicular desde $O$ a la cuerda.",
              r"Comprueba que la corta en su punto medio $M$."],
             en_c(en_c(circ_o(), "A", 210), "B", 330).pt("M", 0, -1, dir="below").seg("A", "B").seg("O", "M", st="naranjo,thick")
             .ang("B", "M", "O", recto=True)),
           P(r"Dibuja una circunferencia y dos cuerdas iguales. Traza la distancia de cada una al centro.",
             en_c(en_c(en_c(en_c(circ_o(), "A", 200), "B", 290), "C", 20), "D", 110).seg("A", "B").seg("C", "D"), alto=5)),
    "02": (E(r"Dibuja un ángulo del centro y un ángulo inscrito que subtiendan el mismo arco.",
             [r"Marca $A$ y $B$ en la circunferencia y traza el ángulo del centro $\angle AOB$.",
              r"Marca $C$ en el arco mayor y traza el ángulo inscrito $\angle ACB$.",
              r"Mide: el inscrito es la mitad del ángulo del centro."],
             en_c(en_c(en_c(circ_o(), "A", 330), "B", 30), "C", 180).seg("O", "A").seg("O", "B").seg("C", "A", st="naranjo,thick").seg("C", "B", st="naranjo,thick")
             .ang("A", "O", "B", r"\scriptsize$60^\circ$", r=0.5).ang("A", "C", "B", r"\scriptsize$30^\circ$", r=1.0)),
           P(r"Dibuja tres ángulos inscritos que subtiendan el mismo arco. ¿Cómo son sus medidas?",
             en_c(en_c(en_c(en_c(circ_o(), "A", 320), "B", 40), "C", 150), "D", 210).seg("C", "A").seg("C", "B").seg("D", "A").seg("D", "B"), alto=5)),
    "03": (E(r"Dibuja un ángulo semiinscrito: entre una tangente y una cuerda.",
             [r"Marca $A$ en la circunferencia y traza el radio $\overline{OA}$.",
              r"Traza la tangente en $A$ (perpendicular al radio) y una cuerda $\overline{AB}$.",
              r"El ángulo entre la tangente y la cuerda mide la mitad del arco $\widehat{AB}$."],
             en_c(en_c(circ_o(), "A", 270, dir="below"), "B", 30).pt("T", 2.5, -2, rot=False).pt("S", -2.5, -2, rot=False)
             .seg("S", "T", st="gris,thick").seg("A", "B", st="naranjo,thick").seg("O", "A", st="uc,dashed").ang("T", "A", "B", r"\scriptsize$\alpha$", r=0.7)),
           P(r"Dibuja dos cuerdas que se cortan dentro de la circunferencia y marca el ángulo interior.",
             en_c(en_c(en_c(en_c(circ_o(), "A", 160), "B", 340), "C", 60), "D", 250).seg("A", "B").seg("C", "D"), alto=5)),
    "04": (E(r"Dibuja un cuadrilátero inscrito en una circunferencia y comprueba que sus ángulos opuestos suman $180^\circ$.",
             [r"Marca cuatro puntos sobre la circunferencia, en orden.",
              r"Únelos para formar $ABCD$.",
              r"Mide $\angle A$ y $\angle C$ con el transportador: suman $180^\circ$."],
             en_c(en_c(en_c(en_c(circ_o(), "A", 200), "B", 300), "C", 30), "D", 120).poly(["A", "B", "C", "D"])
             .ang("D", "A", "B", r"\scriptsize$\alpha$", r=0.5).ang("B", "C", "D", r"\scriptsize$\gamma$", r=0.5)),
           P(r"Dibuja un rectángulo inscrito en una circunferencia. ¿Por dónde pasan sus diagonales?",
             en_c(en_c(en_c(en_c(circ_o(), "A", 210), "B", 330), "C", 30), "D", 150).poly(["A", "B", "C", "D"]).seg("A", "C", st="naranjo").seg("B", "D", st="naranjo"),
             alto=5)),
    "05": (E(r"Dibuja dos cuerdas que se cortan en $P$ y rotula sus segmentos.",
             [r"Traza dos cuerdas $\overline{AB}$ y $\overline{CD}$ que se corten en $P$.",
              r"Rotula los cuatro segmentos.",
              r"Se cumple $PA\cdot PB=PC\cdot PD$ (compruébalo midiendo)."],
             en_c(en_c(en_c(en_c(circ_o(), "A", 160), "B", 350), "C", 70), "D", 250).pt("P", 0.12, -0.36, dir="below right")
             .seg("A", "B").seg("C", "D", st="naranjo,line width=1.1pt").dot("P")),
           P(r"Dibuja una secante y una tangente trazadas desde un punto exterior $P$.",
             en_c(circ_o(), "T", 90).pt("P", 4, 2, rot="P").seg("P", "T", st="naranjo,thick").pt("Q", -1.6, -1.2, rot=False).seg("P", "Q"), alto=5)),
    "06": (E(r"Haz un esquema: «Una rueda de radio $5$ cm tiene una cuerda de $8$ cm. ¿A qué distancia del centro está?»",
             [r"Dibuja la circunferencia, la cuerda y el radio a un extremo.",
              r"Traza la perpendicular del centro a la cuerda: la divide en dos de $4$ cm.",
              r"Pitágoras: $d=\sqrt{5^2-4^2}=3$ cm."],
             en_c(en_c(circ_o(), "A", 216.87), "B", 323.13).pt("M", 0, -1.2, dir="below").seg("A", "B").seg("O", "M", "$d$", st="naranjo,thick")
             .seg("O", "B", "$5$", st="uc,thick").ang("B", "M", "O", recto=True)),
           P(r"Haz un esquema y resuelve: «Un túnel semicircular de $10$ m de ancho, ¿qué altura tiene a $3$ m del centro?»",
             fig(r"\draw[uc,line width=1.1pt] (-2.5,0) arc (180:0:2.5)--cycle;\draw[naranjo,thick] (1.5,0)--(1.5,2);", esc=0.75), alto=4.5)),
}

# ================================================================== 4M · Geometría analítica
DATOS["4M-GEO-ANAL"] = {
    "01": (E(r"Dibuja $A(-1,1)$ y $B(3,4)$ y calcula su distancia con un triángulo rectángulo.",
             [r"Ubica los puntos y únelos.",
              r"Dibuja el triángulo rectángulo con catetos paralelos a los ejes: miden $4$ y $3$.",
              r"$d=\sqrt{4^2+3^2}=5$."],
             plano([-2, 4], [-1, 5], [(-1, 1, "$A$", "left"), (3, 4, "$B$", "right")],
                   r"\draw[uc,line width=1.2pt] (-1,1)--(3,4);\draw[naranjo,dashed] (-1,1)--(3,1) node[midway,below] {\scriptsize$4$}--(3,4) node[midway,right] {\scriptsize$3$};")),
           P(r"Dibuja $P(2,-3)$ y $Q(-4,5)$ y calcula su distancia.", plano([-5, 3], [-4, 6], [(2, -3, "$P$", "right"), (-4, 5, "$Q$", "left")],
                                                                          r"\draw[uc,line width=1.2pt] (2,-3)--(-4,5);"), alto=6)),
    "02": (E(r"Dibuja el segmento de $A(-2,1)$ a $B(4,5)$ y su punto medio.",
             [r"Ubica $A$ y $B$ y únelos.",
              r"Promedia las coordenadas: $M=\left(\dfrac{-2+4}{2},\dfrac{1+5}{2}\right)=(1,3)$.",
              r"Ubica $M$ y comprueba con la regla que está a la mitad."],
             plano([-3, 5], [-1, 6], [(-2, 1, "$A$", "left"), (4, 5, "$B$", "right"), (1, 3, "$M$", "above left")], r"\draw[uc,line width=1.2pt] (-2,1)--(4,5);")),
           P(r"Dibuja el segmento de $(-3,-2)$ a $(5,4)$ y ubica su punto medio.", plano([-4, 6], [-3, 5], [(1, 1, "", "")], r"\draw[uc,line width=1.2pt] (-3,-2)--(5,4);"), alto=5.5)),
    "03": (E(r"Dibuja el triángulo $A(0,0)$, $B(4,0)$, $C(4,3)$ y calcula su perímetro y área.",
             [r"Ubica los vértices y únelos.",
              r"Lados: $AB=4$, $BC=3$ y $AC=5$ (distancia). Perímetro $12$.",
              r"Es rectángulo en $B$: área $\dfrac{4\cdot3}{2}=6$."],
             plano([-1, 5], [-1, 4], [(0, 0, "$A$", "below left"), (4, 0, "$B$", "below right"), (4, 3, "$C$", "right")], polic([(0, 0), (4, 0), (4, 3)]))),
           P(r"Dibuja el cuadrilátero $(1,1)$, $(5,1)$, $(6,4)$, $(2,4)$ y calcula su área.",
             plano([-1, 7], [-1, 5], [], polic([(1, 1), (5, 1), (6, 4), (2, 4)])), alto=5)),
    "04": (E(r"Dibuja la circunferencia $(x-1)^2+(y-2)^2=9$.",
             [r"Lee el centro $(1,2)$ y el radio $\sqrt9=3$.",
              r"Ubica el centro y marca cuatro puntos a distancia $3$: $(4,2)$, $(-2,2)$, $(1,5)$, $(1,-1)$.",
              r"Con el compás abierto en $3$, traza la circunferencia por esos puntos."],
             plano([-3, 5], [-2, 6], [(1, 2, "$C$", "below right"), (4, 2, "", ""), (-2, 2, "", ""), (1, 5, "", ""), (1, -1, "", "")],
                   r"\draw[uc,line width=1.2pt] (1,2) circle (3);")),
           P(r"Dibuja la circunferencia $x^2+(y+1)^2=4$.", plano([-3, 3], [-4, 2], [(0, -1, "", "")], r"\draw[uc,line width=1.2pt] (0,-1) circle (2);"), alto=5.5)),
    "05": (E(r"Haz un esquema: «Una antena en $(2,3)$ cubre $4$ km. ¿Una casa en $(5,6)$ tiene señal?»",
             [r"Dibuja la antena y la circunferencia de radio $4$ (zona cubierta).",
              r"Ubica la casa.",
              r"$d=\sqrt{3^2+3^2}\approx4{,}24>4$: queda fuera, no tiene señal."],
             plano([-3, 7], [-2, 8], [(2, 3, r"\scriptsize antena", "below"), (5, 6, r"\scriptsize casa", "right")],
                   r"\draw[uc,line width=1.1pt,fill=uc!8] (2,3) circle (4);\draw[naranjo,dashed] (2,3)--(5,6);", u=0.38)),
           P(r"Haz un esquema: «Un parque tiene vértices $(0,0)$, $(6,0)$, $(6,4)$ y $(0,4)$ (en hm). ¿Cuánto mide el sendero "
             r"diagonal?»", plano([-1, 7], [-1, 5], [], polic([(0, 0), (6, 0), (6, 4), (0, 4)]) + r"\draw[naranjo,thick] (0,0)--(6,4);"), alto=5)),
}


def carpeta(cod):
    for c in json.load(open(os.path.join(RAIZ, "curriculo", "geometria.json"), encoding="utf-8"))["contenidos"]:
        if c["id"] == cod:
            return c["carpeta"], [s["id"] for s in c["subtemas"]]
    raise KeyError(cod)


RESPUESTAS = {  # respuesta escrita de cada práctica que pide calcular o responder (solucionario; pedido del docente, 08-12-2026)
    '1M-GEO-SEM-01': r'un rectángulo de $4\times6$',
    '1M-GEO-SEM-02': r'el pequeño cabe $3^2=9$ veces en el grande',
    '1M-GEO-SEM-03': r'sí, por el criterio LLL: $\dfrac{6}{3}=\dfrac{8}{4}=\dfrac{10}{5}=2$',
    '1M-GEO-SEM-04': r'el triángulo grande y los dos que forma la altura: los tres son semejantes por el criterio AA',
    '1M-GEO-SEM-05': r'$\dfrac{2}{5}\cdot8=3{,}2$ cm y $4{,}8$ cm',
    '2M-GEO-VEC-08': r'va en la dirección de $(2,3)$, con rapidez $\sqrt{13}\approx3{,}6$',
    '3M-GEO-CIRC-02': r'miden lo mismo (la mitad del ángulo del centro que subtiende el arco)',
    '3M-GEO-CIRC-04': r'por el centro de la circunferencia: son diámetros',
    '7B-GEO-AREA-05': r'sí: ambos tienen área $\dfrac{4\cdot3}{2}=6$ cm$^2$',
    '7B-GEO-SEC-08': r'las transversales de gravedad, las bisectrices y las simetrales',
    '8B-GEO-PIT-04': r'no: $5^2+6^2=61\ne64=8^2$ (es obtusángulo)',
    '1M-GEO-CONO-02': r'$4^2+4\cdot\dfrac{4\cdot5}{2}=16+40=56$',
    '1M-GEO-CONO-03': r'$g=\sqrt{5^2+12^2}=13$',
    '1M-GEO-CONO-04': r'$g=\sqrt{9^2+12^2}=15$; área lateral $\pi\cdot9\cdot15=135\pi\approx423{,}9$',
    '1M-GEO-CONO-05': r'$V=\dfrac{\pi\cdot3^2\cdot7}{3}=21\pi\approx65{,}9$',
    '1M-GEO-HOM-04': r'el área del homotético es $2^2=4$ veces la original: el pequeño cabe $4$ veces',
    '1M-GEO-SEM-06': r'$h=\sqrt{4\cdot9}=6$',
    '1M-GEO-SEM-07': r'$\dfrac{x}{10}=\dfrac{2}{2{,}5}$: el árbol mide $8$ m',
    '2M-GEO-ESF-02': r'$2\pi\cdot2^2+\pi\cdot2^2=8\pi+4\pi=12\pi\approx37{,}7$',
    '2M-GEO-ESF-03': r'$V=\dfrac{4}{3}\pi\cdot3^3=36\pi\approx113{,}1$',
    '2M-GEO-ESF-04': r'$1^3=1$ y $3^3=27$: el volumen del grande es $27$ veces el del pequeño',
    '2M-GEO-TRIG-02': r'hipotenusa $13$; $\operatorname{sen}\alpha=\dfrac{5}{13}$, $\cos\alpha=\dfrac{12}{13}$, $\tan\alpha=\dfrac{5}{12}$',
    '2M-GEO-TRIG-04': r'opuesto $=8\tan40^\circ\approx6{,}71$',
    '2M-GEO-TRIG-05': r'$\tan\alpha=\dfrac{2}{5}$: $\alpha\approx21{,}8^\circ$ y $\beta\approx68{,}2^\circ$',
    '2M-GEO-TRIG-07': r'$d=\dfrac{30}{\tan20^\circ}\approx82{,}4$ m',
    '2M-GEO-VEC-02': r'$\overrightarrow{PQ}=(6,-8)$, módulo $10$',
    '3M-GEO-CIRC-06': r'radio $5$: $h=\sqrt{5^2-3^2}=4$ m',
    '4M-GEO-ANAL-01': r'$d=\sqrt{(-6)^2+8^2}=10$',
    '4M-GEO-ANAL-03': r'es un paralelogramo de base $4$ y altura $3$: área $12$',
    '4M-GEO-ANAL-05': r'$\sqrt{6^2+4^2}=\sqrt{52}\approx7{,}21$ hm',
    '7B-GEO-ANG-09': r'$2x+x+15^\circ=90^\circ$: $x=25^\circ$; los ángulos miden $50^\circ$ y $40^\circ$',
    '7B-GEO-AREA-06': r'$\dfrac{(6+3)\cdot3}{2}=13{,}5$ cm$^2$',
    '7B-GEO-AREA-08': r'$8\cdot5-2\cdot2=36$',
    '7B-GEO-AREA-10': r'$4\cdot3-1{,}5\cdot1=10{,}5$ m$^2$',
    '7B-GEO-CART-05': r'lados $5$ y $3$: perímetro $16$, área $15$',
    '7B-GEO-CIRC-03': r'$2\cdot3{,}14\cdot3=18{,}84$ cm',
    '7B-GEO-CIRC-04': r'$\pi\cdot2^2=4\cdot\pi\cdot1^2$: cabe $4$ veces',
    '7B-GEO-CIRC-08': r'$3{,}14\cdot3^2-3{,}14\cdot2^2=15{,}7$ m$^2$',
    '7B-GEO-SEC-07': r'la mitad de cada lado: $3$, $2{,}5$ y $2$ cm',
    '7B-GEO-TRI-03': r'$180^\circ-40^\circ-75^\circ=65^\circ$',
    '7B-GEO-TRI-04': r'$180^\circ-2\cdot55^\circ=70^\circ$',
    '7B-GEO-TRI-05': r'sí se puede ($3+4>5$); como $3^2+4^2=5^2$, el ángulo mayor mide $90^\circ$',
    '7B-GEO-TRI-07': r'el otro interior no adyacente mide $130^\circ-50^\circ=80^\circ$ y el adyacente $50^\circ$',
    '8B-GEO-PIT-02': r'$\sqrt{9^2+12^2}=15$ cm',
    '8B-GEO-PIT-03': r'$\sqrt{17^2-8^2}=15$',
    '8B-GEO-PIT-05': r'$3\sqrt2\approx4{,}24$',
    '8B-GEO-PIT-06': r'$2\sqrt2\approx2{,}83$',
    '8B-GEO-PIT-07': r'$\sqrt{12^2+5^2}=13$ m',
    '8B-GEO-PRIS-04': r'$3^3=27$ cm$^3$',
    '8B-GEO-PRIS-08': r'$\pi\cdot4^2\cdot12=192\pi\approx603$ cm$^3$',
}


def main():
    total = 0
    for cod, temas in DATOS.items():
        car, subs = carpeta(cod)
        bloques = []
        for n, (ej, pr) in sorted(temas.items()):
            if f"{cod}-{n}" in RESPUESTAS:
                pr = dict(pr, comentario=r"\par\smallskip\textbf{Respuesta:} " + RESPUESTAS[f"{cod}-{n}"] + ".")
            b = {"subtema": f"{cod}-{n}", "ejemplo": ej, "practica": pr}
            assert b["subtema"] in subs, b["subtema"]
            errs = GR.revisar(b)
            assert not errs, (cod, n, errs)
            bloques.append(b)
        falta = set(subs) - {b["subtema"] for b in bloques}
        ruta = os.path.join(RAIZ, car, "graficas.json")
        if falta:  # otra fábrica arma esos temas (4M-GEO-ANAL-06: nuevo_4m_recta.py): se conservan los suyos
            previos = json.load(open(ruta, encoding="utf-8"))["bloques"] if os.path.exists(ruta) else []
            ajenos = [b for b in previos if b["subtema"] in falta]
            assert {b["subtema"] for b in ajenos} == falta, (cod, falta)
            bloques = sorted(bloques + ajenos, key=lambda b: b["subtema"])
        json.dump({"contenido": cod, "nota": "Construcción de figuras (herramientas/graficas.py). Generado por "
                   "herramientas/fabricas/figuras/graficas_geometria.py: editar allí.", "bloques": bloques},
                  open(ruta, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        total += len(bloques)
        print(f"{cod}: {len(bloques)} temas -> {os.path.relpath(ruta, RAIZ)}")
    print(f"{total} temas con construcción de figuras")


if __name__ == "__main__":
    main()
