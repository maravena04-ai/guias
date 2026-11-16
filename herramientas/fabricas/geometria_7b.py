"""Geometría 7.º básico · Ángulos, rectas paralelas y polígonos (OA 10).

Fuente: ficha del docente "Guía N.º 1: Ángulos" (01_angulos.tex, Liceo Bicentenario de Temuco); los ángulos de
polígonos de 04_area_perimetro.tex van aquí. Catálogo = subtemas 7B-GEO-ANG-01 a 09 de curriculo/geometria.json.
Estándar de figuras: docs/GEOMETRIA.md (las medidas van en el enunciado; la figura lleva nombres y la incógnita x).
Cada figura se calcula con los mismos datos del ejercicio, así que dibujo, enunciado y solución coinciden.
Uso (desde la raíz):  python3 herramientas/fabricas/geometria_7b.py  y luego  python3 herramientas/figuras_svg.py"""
import json
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido, RAIZ  # noqa: E402
from geo import G, Gd, g, Fig, Figuras, paralelas, theta_para, rayos, zigzag, triangulo, poligono, transportador  # noqa: E402

COD = "7B-GEO-ANG"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def rg(v):
    """Respuesta en rojo: $\\ro{58^\\circ}$."""
    return f"$\\ro{{{G(v)}}}$"


def registrar_catalogo(cod, cambios):
    ruta = os.path.join(RAIZ, "curriculo", "geometria.json")
    cat = json.load(open(ruta, encoding="utf-8"))
    for c in cat["contenidos"]:
        if c["id"] == cod:
            c.update(cambios)
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(cat, f, ensure_ascii=False, indent=1)
        f.write("\n")


def angulos():
    K = Contenido(COD, "contenido/geometria/7B/ang", "Ángulos, rectas paralelas y polígonos",
                  "Ángulos y polígonos (OA 10)",
                  "Rectas, rayos y segmentos; medida, clasificación y propiedades de los ángulos; ángulos entre paralelas y en polígonos",
                  "OA 10")
    F = Figuras(COD)

    # ================================================================== 1. Rectas, rayos y segmentos
    L = [("B", "La recta que pasa por $P$ y $Q$.", f"${R('\\overleftrightarrow{PQ}')}$"),
         ("B", "El rayo de origen $M$ que pasa por $N$.", f"${R('\\overrightarrow{MN}')}$"),
         ("B", "El segmento de extremos $R$ y $S$.", f"${R('\\overline{RS}')}$"),
         ("B", "El rayo de origen $B$ que pasa por $A$.", f"${R('\\overrightarrow{BA}')}$"),
         ("B", "La recta que pasa por $C$ y $D$.", f"${R('\\overleftrightarrow{CD}')}$"),
         ("B", "El segmento de extremos $E$ y $F$.", f"${R('\\overline{EF}')}$")]
    K.seccion("Notación de rectas, rayos y segmentos", S(1), "representacion",
              "Escribe con símbolos cada objeto geométrico.", L, cols=2, cols_sol=3, hab="Representar")
    fila = "Los puntos $A$, $B$, $C$ y $D$ están sobre una recta, en ese orden. "
    L = [("M", fila + "¿Son el mismo rayo $\\overrightarrow{BC}$ y $\\overrightarrow{BD}$?",
          R("Sí") + ": tienen el mismo origen $B$ y apuntan hacia el mismo lado."),
         ("M", fila + "¿Son el mismo rayo $\\overrightarrow{BA}$ y $\\overrightarrow{BC}$?",
          R("No") + ": tienen el mismo origen pero apuntan en sentidos contrarios; son rayos opuestos."),
         ("M", fila + "¿Son el mismo rayo $\\overrightarrow{AC}$ y $\\overrightarrow{CA}$?",
          R("No") + ": tienen distinto origen y sentidos contrarios."),
         ("M", fila + "¿Cuál es la intersección de los rayos $\\overrightarrow{BA}$ y $\\overrightarrow{BC}$?",
          "El punto " + R("$B$") + "."),
         ("M", fila + "¿Cuál es la intersección de los segmentos $\\overline{AC}$ y $\\overline{BD}$?",
          "El segmento $" + R("\\overline{BC}") + "$."),
         ("M", fila + "¿Qué figura forman juntos los rayos $\\overrightarrow{BA}$ y $\\overrightarrow{BC}$?",
          "La recta $" + R("\\overleftrightarrow{AD}") + "$ (son rayos opuestos)."),
         ("M", fila + "¿Cuántos segmentos distintos determinan estos cuatro puntos? Nómbralos.",
          R("$6$") + ": $\\overline{AB}$, $\\overline{AC}$, $\\overline{AD}$, $\\overline{BC}$, $\\overline{BD}$, $\\overline{CD}$.")]
    K.seccion("Puntos sobre una recta", S(1), "practica",
              "Responde a partir de la ubicación de los puntos sobre la recta.", L, cols=1, cols_sol=1, hab="Argumentar")
    L = []
    for nn_ in (5, 6):
        L.append(("A", f"Sobre una recta se marcan ${nn_}$ puntos. ¿Cuántos segmentos distintos quedan determinados?",
                  f"${R(nn_ * (nn_ - 1) // 2)}$ segmentos: cada punto se une con los otros ${nn_ - 1}$ y cada segmento se cuenta dos veces, "
                  f"$\\dfrac{{{nn_}\\cdot{nn_ - 1}}}{{2}}={nn_ * (nn_ - 1) // 2}$."))
    L.append(("A", "Sobre una recta se marcan $4$ puntos. ¿Cuántos rayos distintos tienen su origen en uno de ellos y pasan por otro de los puntos?",
              f"${R(6)}$: los puntos de los extremos dan un rayo cada uno y cada punto interior da dos rayos opuestos ($1+2+2+1=6$)."))
    L.append(("A", "Se marcan $4$ puntos en un plano, sin que haya tres en una misma recta. ¿Cuántas rectas distintas pasan por dos de ellos?",
              f"${R(6)}$ rectas: $\\dfrac{{4\\cdot3}}{{2}}=6$."))
    K.seccion("Contar segmentos, rayos y rectas", S(1), "problema_no_rutinario",
              "Resuelve y explica cómo contaste.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 2. El ángulo y su medida
    L = []
    for a1, a2, d in ((0, 40, "B"), (0, 70, "B"), (0, 120, "B"), (0, 150, "B"), (15, 80, "M"), (30, 145, "M"), (50, 170, "M")):
        L.append((d, F.m(transportador(a1, a2)), rg(a2 - a1) + ("" if a1 == 0 else f" (se restan las lecturas: ${a2}^\\circ-{a1}^\\circ$)")))
    K.seccion("Leer el transportador", S(2), "representacion",
              "Lee en el transportador la medida del ángulo formado por los dos rayos.", L, cols=2, cols_sol=4, hab="Representar")
    L = []
    for v, p, q_, d_ in (("O", "A", "B", 55), ("Q", "P", "R", 110)):
        f = Fig(0.75)
        f.pt(v, 0, 0, v, "below left")
        f.polar(p, v, 0, 2.4, p, "below")
        f.polar(q_, v, d_, 2.4, q_, "above left" if d_ < 90 else "above")
        f.draw(f"\\draw ({p}) -- ({v}) -- ({q_});")
        f.arco(v, p, q_)
        L.append(("B", "Nombra de tres formas el ángulo de la figura.\\\\" + F.m(f.tex()),
                  f"$\\ro{{\\angle {p}{v}{q_}}}$, $\\ro{{\\angle {q_}{v}{p}}}$ y $\\ro{{\\angle {v}}}$ (el vértice va al centro)."))
    for a, d in ((64, "M"), (Q(125), "M"), (Q(87), "M")):
        L.append((d, f"¿Cuánto mide cada uno de los ángulos que forma la bisectriz de un ángulo de ${G(a)}$?", rg(Q(a) / 2)))
    L.append(("M", "$\\overrightarrow{OC}$ es la bisectriz de $\\angle AOB$ y $\\angle AOC=38^\\circ$. ¿Cuánto mide $\\angle AOB$?",
              "$\\angle AOB=2\\cdot38^\\circ=" + R("76^\\circ") + "$"))
    L.append(("A", "¿Cuánto mide cada uno de los ángulos que forma la bisectriz de un ángulo de $75^\\circ 36'$?",
              f"$75^\\circ 36'\\div2=" + R(G(Q(75 * 60 + 36, 120))) + "$"))
    L.append(("A", "La bisectriz de un ángulo forma con uno de sus lados un ángulo de $47^\\circ 15'$. ¿Cuánto mide el ángulo?",
              "$2\\cdot47^\\circ 15'=" + R("94^\\circ 30'") + "$"))
    f = rayos([0, 35, 70], [(0, 1, "\\alpha"), (1, 2, "\\beta")], nombres=["A", "M", "B"])
    L.append(("A", "$\\overrightarrow{OM}$ es la bisectriz de $\\angle AOB$, con $\\alpha=2x+5^\\circ$ y $\\beta=3x-10^\\circ$. Calcula $x$ y la medida de $\\angle AOB$."
              "\\\\" + F.m(f), "$2x+5^\\circ=3x-10^\\circ\\Rightarrow x=" + R("15^\\circ") + "$; cada parte mide $35^\\circ$ y $\\angle AOB=" + R("70^\\circ") + "$."))
    L.append(("A", "$\\overrightarrow{OM}$ es la bisectriz de $\\angle AOB$ y $\\overrightarrow{ON}$ es la bisectriz de $\\angle MOB$. Si $\\angle AOB=96^\\circ$, ¿cuánto mide $\\angle AON$?",
              "$\\angle AOM=48^\\circ$ y $\\angle MON=24^\\circ$, luego $\\angle AON=" + R("72^\\circ") + "$."))
    K.seccion("Notación y bisectriz", S(2), "practica",
              "Responde usando la notación de ángulos y la definición de bisectriz.", L, cols=1, cols_sol=2, hab="Resolver problemas")

    # ================================================================== 3. Sistema sexagesimal
    def mins(gr, mi=0):
        return gr * 60 + mi

    def M(m):
        return G(Q(m, 60))

    L = []
    for d, val in (("B", Q(91, 2)), ("B", Q(105, 2)), ("M", Q(271, 10))):  # a decimal
        gr, mi = int(val), int((val - int(val)) * 60)
        L.append((d, f"Escribe $" + M(mins(gr, mi)) + "$ en grados decimales.", f"${R(Gd(val))}$"))
    for d, val in (("B", Q(25, 2)), ("M", Q(92, 5)), ("M", Q(109, 4)), ("A", Q(747, 20))):  # a grados y minutos
        L.append((d, f"Escribe ${Gd(val)}$ en grados y minutos.", f"$" + R(G(val)) + "$"))
    K.seccion("Grados, minutos y grados decimales", S(3), "practica",
              "Transforma cada medida como se indica. Recuerda que $1^\\circ=60'$.", L, cols=2, cols_sol=4, hab="Representar")
    L = []
    ops = [("B", "+", (12, 10), (20, 25)), ("B", "+", (25, 20), (40, 30)), ("B", "-", (58, 40), (23, 15)), ("B", "-", (120, 45), (80, 20)),
           ("M", "+", (33, 15), (41, 50)), ("M", "+", (47, 38), (28, 47)), ("M", "-", (180, 0), (72, 38)), ("M", "-", (90, 0), (37, 24)),
           ("M", "-", (100, 10), (45, 35))]
    for d, op, u, v in ops:
        a, b = mins(*u), mins(*v)
        r = a + b if op == "+" else a - b
        L.append((d, f"${M(a)}{op}{M(b)}$", f"${R(M(r))}$"))
    for d, k, u in (("M", 4, (22, 45)), ("A", 3, (37, 25))):
        a = mins(*u)
        L.append((d, f"$" + str(k) + "\\cdot(" + M(a) + ")$", f"${R(M(k * a))}$"))
    for d, k, u in (("A", 2, (100, 50)), ("A", 4, (95, 0)), ("A", 2, (125, 0))):
        a = mins(*u)
        L.append((d, f"$({M(a)})\\div{k}$", f"${R(M(Q(a, k)))}$"))
    L.append(("A", "$15^\\circ 20'+3\\cdot(10^\\circ 50')$", "$15^\\circ 20'+32^\\circ 30'=" + R("47^\\circ 50'") + "$"))
    K.seccion("Operaciones en el sistema sexagesimal", S(3), "practica",
              "Calcula. Si los minutos llegan a $60$, cámbialos por $1^\\circ$; si faltan minutos, pide prestado $1^\\circ=60'$.",
              L, cols=3, cols_sol=3, hab="Resolver problemas")

    # ================================================================== 4. Clasificación según la medida
    def clase(v):
        v = Q(v)
        return ("nulo" if v == 0 else "agudo" if v < 90 else "recto" if v == 90 else "obtuso" if v < 180 else
                "extendido" if v == 180 else "cóncavo" if v < 360 else "completo")
    L = [(d, f"${G(v)}$", R(clase(v))) for d, v in
         (("B", 72), ("B", 90), ("B", 135), ("B", 180), ("B", 0), ("B", 360),
          ("M", 179), ("M", 181), ("M", Q(5710, 60)), ("M", 305), ("M", Q(5399, 60)), ("M", Q(5401, 60)))]
    K.seccion("Clasificar ángulos según su medida", S(4), "practica",
              "Clasifica cada ángulo según su medida: nulo, agudo, recto, obtuso, extendido, cóncavo o completo.",
              L, cols=3, cols_sol=3, hab="Representar")
    L = [("A", "Si $\\alpha$ es un ángulo agudo, ¿qué tipo de ángulo puede ser $2\\alpha$?",
          R("Agudo, recto u obtuso") + ": como $0^\\circ<\\alpha<90^\\circ$, se tiene $0^\\circ<2\\alpha<180^\\circ$. Por ejemplo, $2\\cdot30^\\circ=60^\\circ$, $2\\cdot45^\\circ=90^\\circ$ y $2\\cdot60^\\circ=120^\\circ$."),
         ("A", "Si $\\alpha$ es un ángulo obtuso, ¿qué tipo de ángulo es $\\dfrac{\\alpha}{2}$?",
          R("Agudo") + ": si $90^\\circ<\\alpha<180^\\circ$, entonces $45^\\circ<\\dfrac{\\alpha}{2}<90^\\circ$."),
         ("A", "Si $\\alpha$ es un ángulo agudo, ¿qué tipo de ángulo es $180^\\circ-\\alpha$?",
          R("Obtuso") + ": si $0^\\circ<\\alpha<90^\\circ$, entonces $90^\\circ<180^\\circ-\\alpha<180^\\circ$."),
         ("A", "Si $\\alpha$ es un ángulo cóncavo, ¿qué tipo de ángulo es $360^\\circ-\\alpha$?",
          R("Convexo") + " (agudo, recto u obtuso): si $180^\\circ<\\alpha<360^\\circ$, entonces $0^\\circ<360^\\circ-\\alpha<180^\\circ$.")]
    K.seccion("Razonar con la clasificación", S(4), "desafio",
              "Responde y justifica con desigualdades.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 5. Consecutivos, adyacentes y opuestos por el vértice
    L = []
    for a in (63, 118, 41):
        f = rayos([0, a, 180], [(0, 1, "\\alpha"), (1, 2, "x")])
        L.append(("B", f"$\\alpha$ y $x$ son adyacentes. Si $\\alpha={G(a)}$, calcula $x$.\\\\" + F.m(f),
                  f"$x=180^\\circ-{G(a)}=" + R(G(180 - a)) + "$"))
    for a in (48, 125):
        f = rayos([-20, a - 20, 160, 180 + a - 20], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "\\gamma"), (3, 0, "\\delta")])
        L.append(("B", f"Dos rectas se cortan en $O$. Si $\\alpha={G(a)}$, calcula $\\beta$, $\\gamma$ y $\\delta$.\\\\" + F.m(f),
                  f"$\\gamma=\\alpha=" + R(G(a)) + "$ (opuestos por el vértice) y $\\beta=\\delta=180^\\circ-" + G(a) + "=" + R(G(180 - a)) + "$."))
    f = rayos([0, 35, 85], [(0, 1, "\\alpha"), (1, 2, "\\beta")], nombres=["A", "B", "C"])
    L.append(("B", "$\\angle AOB$ y $\\angle BOC$ son consecutivos, con $\\alpha=35^\\circ$ y $\\beta=50^\\circ$. ¿Cuánto mide $\\angle AOC$?\\\\" + F.m(f),
              "$\\angle AOC=35^\\circ+50^\\circ=" + R("85^\\circ") + "$"))
    K.seccion("Adyacentes y opuestos por el vértice", S(5), "practica",
              "Calcula los ángulos pedidos. Recuerda: los adyacentes suman $180^\\circ$ y los opuestos por el vértice son iguales.",
              L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = []
    for (ea, eb, a, b, xs) in (("2x+15^\\circ", "4x-15^\\circ", 75, 105, 30), ("3x", "x+20^\\circ", 120, 60, 40)):
        f = rayos([0, a, 180], [(0, 1, "\\alpha"), (1, 2, "\\beta")])
        L.append(("M", f"$\\alpha$ y $\\beta$ son adyacentes, con $\\alpha={ea}$ y $\\beta={eb}$. Calcula $x$ y la medida de cada ángulo.\\\\" + F.m(f),
                  f"${ea}+{eb}=180^\\circ\\Rightarrow x=" + R(G(xs)) + "$; $\\alpha=" + R(G(a)) + "$ y $\\beta=" + R(G(b)) + "$."))
    for (ea, eb, v, xs) in (("5x-12^\\circ", "2x+27^\\circ", 53, 13), ("7x-20^\\circ", "4x+25^\\circ", 85, 15)):
        f = rayos([-20, v - 20, 160, 180 + v - 20], [(0, 1, "\\alpha"), (2, 3, "\\gamma")])
        L.append(("M", f"$\\alpha$ y $\\gamma$ son opuestos por el vértice, con $\\alpha={ea}$ y $\\gamma={eb}$. Calcula $x$ y la medida de $\\alpha$.\\\\" + F.m(f),
                  f"${ea}={eb}\\Rightarrow x=" + R(G(xs)) + "$; $\\alpha=\\gamma=" + R(G(v)) + "$."))
    f = rayos([0, 80, 200], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 0, "\\gamma")])
    L.append(("M", "Los ángulos $\\alpha=2x$, $\\beta=3x$ y $\\gamma=4x$ están alrededor de un punto. Calcula cada ángulo.\\\\" + F.m(f),
              "$9x=360^\\circ\\Rightarrow x=40^\\circ$: $\\alpha=" + R("80^\\circ") + "$, $\\beta=" + R("120^\\circ") + "$ y $\\gamma=" + R("160^\\circ") + "$."))
    f = rayos([0, 40, 100, 180], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "\\gamma")])
    L.append(("M", "Sobre una recta, a un mismo lado, hay tres ángulos consecutivos: $\\alpha=x$, $\\beta=x+20^\\circ$ y $\\gamma=2x$. Calcula cada ángulo.\\\\" + F.m(f),
              "$4x+20^\\circ=180^\\circ\\Rightarrow x=40^\\circ$: $\\alpha=" + R("40^\\circ") + "$, $\\beta=" + R("60^\\circ") + "$ y $\\gamma=" + R("80^\\circ") + "$."))
    L.append(("M", "Dos ángulos adyacentes están en la razón $4:5$. ¿Cuánto mide cada uno?",
              "$4k+5k=180^\\circ\\Rightarrow k=20^\\circ$: " + R("$80^\\circ$ y $100^\\circ$") + "."))
    f = rayos([20, 90, 200, 270], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "\\gamma"), (3, 0, "\\delta")])
    L.append(("A", "Dos rectas se cortan en $O$, con $\\alpha=3x+10^\\circ$ y $\\gamma=5x-30^\\circ$. Calcula $x$ y los cuatro ángulos.\\\\" + F.m(f),
              "$3x+10^\\circ=5x-30^\\circ\\Rightarrow x=" + R("20^\\circ") + "$; $\\alpha=\\gamma=" + R("70^\\circ") + "$ y $\\beta=\\delta=" + R("110^\\circ") + "$."))
    L.append(("A", "Dos ángulos opuestos por el vértice suman $130^\\circ$. Calcula los cuatro ángulos que forman las dos rectas.",
              "Cada uno mide $65^\\circ$ y los otros dos miden $180^\\circ-65^\\circ=115^\\circ$: " + R("$65^\\circ$, $115^\\circ$, $65^\\circ$ y $115^\\circ$") + "."))
    f = rayos([0, 50, 120, 180, 230, 300], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "x")])
    L.append(("A", "Tres rectas se cortan en $O$. Si $\\alpha=50^\\circ$ y $\\beta=70^\\circ$, calcula $x$.\\\\" + F.m(f),
              "$\\alpha$, $\\beta$ y $x$ están sobre una recta, a un mismo lado: $x=180^\\circ-50^\\circ-70^\\circ=" + R("60^\\circ") + "$."))
    L.append(("A", "Demuestra que las bisectrices de dos ángulos adyacentes son perpendiculares.",
              "Si los adyacentes miden $\\alpha$ y $\\beta$, las bisectrices forman $\\dfrac{\\alpha}{2}+\\dfrac{\\beta}{2}=\\dfrac{\\alpha+\\beta}{2}=\\dfrac{180^\\circ}{2}=" + R("90^\\circ") + "$."))
    K.seccion("Plantear y resolver con ángulos según su posición", S(5), "problema_rutinario",
              "Identifica la relación entre los ángulos, plantea una ecuación y calcula cada ángulo. Comprueba.",
              L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 6. Complementarios, suplementarios y conjugados
    L = []
    for d, tipo, v in (("B", "C", 18), ("B", "C", 63), ("B", "C", 89), ("B", "S", 120), ("B", "S", 45), ("B", "J", 120),
                       ("M", "C", Q(1960, 60)), ("M", "S", Q(1960, 60)), ("M", "J", Q(1960, 60)), ("M", "C", 100)):
        nom = {"C": "complemento", "S": "suplemento", "J": "conjugado"}[tipo]
        tot = {"C": 90, "S": 180, "J": 360}[tipo]
        r = tot - Q(v)
        sol = R("no tiene") + f" (sería ${tot}^\\circ-{G(v)}<0$)" if r <= 0 else f"${tot}^\\circ-{G(v)}=" + R(G(r)) + "$"
        L.append((d, f"El {nom} de ${G(v)}$", sol))
    L.append(("M", "El complemento del suplemento de $140^\\circ$", "$S(140^\\circ)=40^\\circ$ y $C(40^\\circ)=" + R("50^\\circ") + "$"))
    L.append(("M", "El suplemento del complemento de $25^\\circ$", "$C(25^\\circ)=65^\\circ$ y $S(65^\\circ)=" + R("115^\\circ") + "$"))
    K.seccion("Complemento, suplemento y conjugado", S(6), "practica",
              "Calcula. Si el ángulo no existe, escribe «no tiene».", L, cols=2, cols_sol=2, hab="Resolver problemas")
    L = []
    f = rayos([0, 40, 90, 150, 180], [(0, 1, ""), (2, 3, "")], nombres=list("ABCDE"), rectos=[(0, 2)])
    L.append(("M", "En la figura, $A$, $O$ y $E$ están en una recta, $\\angle AOB=40^\\circ$, $\\overrightarrow{OC}\\perp\\overrightarrow{OA}$ y $\\angle COD=60^\\circ$. "
              "Calcula $\\angle BOC$, $\\angle BOD$ y $\\angle DOE$.\\\\" + F.m(f),
              "$\\angle BOC=90^\\circ-40^\\circ=" + R("50^\\circ") + "$, $\\angle BOD=50^\\circ+60^\\circ=" + R("110^\\circ") + "$ y $\\angle DOE=180^\\circ-150^\\circ=" + R("30^\\circ") + "$."))
    probs = [("M", "Dos ángulos complementarios están en la razón $2:7$.", "$2k+7k=90^\\circ\\Rightarrow k=10^\\circ$: " + R("$20^\\circ$ y $70^\\circ$")),
             ("M", "Dos ángulos suplementarios se diferencian en $36^\\circ$.", "$x+(x+36^\\circ)=180^\\circ\\Rightarrow x=72^\\circ$: " + R("$72^\\circ$ y $108^\\circ$")),
             ("M", "Dos ángulos complementarios son iguales.", "$2x=90^\\circ$: " + R("$45^\\circ$ cada uno")),
             ("A", "Un ángulo mide $24^\\circ$ más que su complemento.", "$\\alpha=(90^\\circ-\\alpha)+24^\\circ\\Rightarrow\\alpha=" + R("57^\\circ") + "$ (su complemento mide $33^\\circ$)"),
             ("A", "Un ángulo es el cuádruple de su suplemento.", "$\\alpha=4(180^\\circ-\\alpha)\\Rightarrow\\alpha=" + R("144^\\circ") + "$ (su suplemento mide $36^\\circ$)"),
             ("A", "El complemento de un ángulo es la cuarta parte de su suplemento.", "$90^\\circ-\\alpha=\\dfrac{180^\\circ-\\alpha}{4}\\Rightarrow\\alpha=" + R("60^\\circ") + "$"),
             ("A", "El suplemento de un ángulo es el triple de su complemento.", "$180^\\circ-\\alpha=3(90^\\circ-\\alpha)\\Rightarrow\\alpha=" + R("45^\\circ") + "$"),
             ("A", "El suplemento del complemento de un ángulo es igual al triple del ángulo.", "$180^\\circ-(90^\\circ-\\alpha)=3\\alpha\\Rightarrow\\alpha=" + R("45^\\circ") + "$")]
    L += [(d, e + " Calcula la medida de los ángulos.", s + ".") for d, e, s in probs]
    K.seccion("Problemas con complementos y suplementos", S(6), "problema_rutinario",
              "Plantea una ecuación y calcula la medida de los ángulos. Recuerda comprobar.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 7. Ángulos entre paralelas
    ocho_tikz = paralelas(58, numeros=True, scale=0.65)
    ocho = F.m(ocho_tikz)
    L = []
    casos = [("M", 70, 1, 7, "alternos externos", "x=\\alpha"), ("M", 65, 3, 5, "alternos internos", "x=\\alpha"),
             ("M", 112, 2, 6, "correspondientes", "x=\\alpha"), ("M", 75, 4, 5, "colaterales internos", "x=180^\\circ-\\alpha"),
             ("M", 128, 2, 7, "colaterales externos", "x=180^\\circ-\\alpha")]
    for d, a, pa, px, nom, rel in casos:
        x = a if "180" not in rel else 180 - a
        f = paralelas(theta_para(a, pa), {pa: "\\alpha", px: "x"})
        L.append((d, f"$L_1\\parallel L_2$ y $\\alpha={G(a)}$. Calcula $x$ y nombra la propiedad.\\\\" + F.m(f),
                  f"Son {nom}: ${rel}=" + R(G(x)) + "$."))
    for d, a, b in (("M", 32, 48), ("M", 40, 35)):
        f = zigzag(a, b)
        L.append((d, f"$L_1\\parallel L_2$, $\\alpha={G(a)}$ y $\\beta={G(b)}$. Calcula $x$.\\\\" + F.m(f),
                  f"Por $P$ se traza una paralela a $L_1$: $x=\\alpha+\\beta=" + R(G(a + b)) + "$."))
    f = triangulo(65, 55, ("\\alpha", "\\beta", "x"), paralela=True)
    L.append(("M", "$L_1\\parallel L_2$, $\\alpha=65^\\circ$ y $\\beta=55^\\circ$. Calcula $x$.\\\\" + F.m(f),
              "Los ángulos que forman $\\overline{CA}$ y $\\overline{CB}$ con $L_1$ son alternos internos con $\\alpha$ y $\\beta$, y junto con $x$ suman $180^\\circ$: $x=" + R("60^\\circ") + "$."))
    K.seccion("Calcular ángulos entre paralelas", S(7), "practica",
              "En cada figura, calcula $x$ y nombra la propiedad que usas.", L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = []
    for d, a, b, nom in (("B", 1, 5, "correspondientes"), ("B", 3, 5, "alternos internos"), ("B", 1, 7, "alternos externos"),
                         ("B", 4, 5, "colaterales internos"), ("B", 2, 7, "colaterales externos")):
        L.append((d, f"¿Qué nombre recibe el par de ángulos ${a}$ y ${b}$?\\\\" + ocho, R(nom.capitalize()) + "."))
    L.append(("B", "Si $\\angle1=58^\\circ$, calcula los otros siete ángulos.\\\\" + ocho,
              "$\\angle3=\\angle5=\\angle7=" + R("58^\\circ") + "$ y $\\angle2=\\angle4=\\angle6=\\angle8=" + R("122^\\circ") + "$."))
    K.seccion("Pares de ángulos entre paralelas", S(7), "representacion",
              "En la figura, $L_1\\parallel L_2$ y $T$ es una transversal. Responde.", L, cols=1, cols_sol=1, hab="Representar")
    L = []
    eqs = [("A", 2, 6, "3x+15^\\circ", "x+75^\\circ", "correspondientes", lambda X: 3 * X + 15, lambda X: X + 75, "=", 30),
           ("A", 1, 7, "5x-30^\\circ", "3x+14^\\circ", "alternos externos", lambda X: 5 * X - 30, lambda X: 3 * X + 14, "=", 22),
           ("A", 1, 8, "2x+40^\\circ", "3x-10^\\circ", "colaterales externos", lambda X: 2 * X + 40, lambda X: 3 * X - 10, "+", 30),
           ("A", 1, 5, "\\dfrac{x}{2}+30^\\circ", "x-10^\\circ", "correspondientes", lambda X: Q(X, 2) + 30, lambda X: X - 10, "=", 80)]
    for d, pa, pb, ea, eb, nom, fa, fb, rel, xs in eqs:
        va, vb = fa(xs), fb(xs)
        assert (va == vb) if rel == "=" else (va + vb == 180)
        f = paralelas(theta_para(va, pa), {pa: "\\alpha", pb: "\\beta"})
        plant = f"{ea}={eb}" if rel == "=" else f"({ea})+({eb})=180^\\circ"
        res = f"$\\alpha=\\beta=" + R(G(va)) + "$" if rel == "=" else f"$\\alpha=" + R(G(va)) + "$ y $\\beta=" + R(G(vb)) + "$"
        L.append((d, f"$L_1\\parallel L_2$, $\\alpha={ea}$ y $\\beta={eb}$. Calcula $x$ y la medida de los ángulos.\\\\" + F.m(f),
                  f"Son {nom}: ${plant}\\Rightarrow x=" + R(G(xs)) + "$; " + res + "."))
    L.append(("A", "$L_1\\parallel L_2$. Dos ángulos colaterales internos están en la razón $4:5$. Calcula su medida.",
              "Son suplementarios: $4k+5k=180^\\circ\\Rightarrow k=20^\\circ$: " + R("$80^\\circ$ y $100^\\circ$") + "."))
    f = zigzag(55, 55, "izq", ("x", "x", "\\alpha"))
    L.append(("A", "$L_1\\parallel L_2$ y $\\alpha=110^\\circ$. Los ángulos en $A$ y en $B$ miden $x$. Calcula $x$.\\\\" + F.m(f),
              "Por la propiedad del zigzag, $x+x=110^\\circ\\Rightarrow x=" + R("55^\\circ") + "$."))
    K.seccion("Ecuaciones con ángulos entre paralelas", S(7), "problema_rutinario",
              "Identifica el par de ángulos, plantea una ecuación y calcula los ángulos.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 8. Polígonos
    L = []
    for d, nom, n_ in (("B", "un hexágono", 6), ("B", "un octógono", 8), ("B", "un decágono", 10), ("M", "un heptágono", 7), ("M", "un polígono de $20$ lados", 20)):
        L.append((d, f"La suma de los ángulos interiores de {nom}.", f"$180^\\circ\\cdot({n_}-2)=" + R(G(180 * (n_ - 2))) + "$"))
    for d, n_ in (("B", 5), ("B", 10), ("M", 9), ("M", 12), ("A", 18)):
        i_, e_ = Q(180 * (n_ - 2), n_), Q(360, n_)
        L.append((d, f"El ángulo interior y el ángulo exterior de un polígono regular de ${n_}$ lados.",
                  f"Interior $\\dfrac{{180^\\circ\\cdot{n_ - 2}}}{{{n_}}}=" + R(G(i_)) + "$; exterior $\\dfrac{360^\\circ}{" + str(n_) + "}=" + R(G(e_)) + "$"))
    K.seccion("Suma de ángulos y polígonos regulares", S(8), "practica",
              "Calcula usando $S_i=180^\\circ(n-2)$, y en un polígono regular, $\\dfrac{180^\\circ(n-2)}{n}$ y $\\dfrac{360^\\circ}{n}$.",
              L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = []
    for d, s in (("M", 1260), ("M", 1980)):
        L.append((d, f"¿Cuántos lados tiene el polígono cuyos ángulos interiores suman ${G(s)}$?",
                  f"$180^\\circ(n-2)={G(s)}\\Rightarrow n-2={s // 180}\\Rightarrow n=" + R(s // 180 + 2) + "$"))
    L.append(("M", "¿Cuántos lados tiene un polígono regular cuyo ángulo exterior mide $20^\\circ$?", "$n=\\dfrac{360^\\circ}{20^\\circ}=" + R(18) + "$"))
    L.append(("M", "¿Cuántos lados tiene un polígono regular cuyo ángulo interior mide $156^\\circ$?", "Exterior $24^\\circ$: $n=\\dfrac{360^\\circ}{24^\\circ}=" + R(15) + "$"))
    L.append(("M", "¿Cuántas diagonales tiene un octógono?", "$\\dfrac{8\\cdot(8-3)}{2}=" + R(20) + "$"))
    f = triangulo(52, 63, ("\\alpha", "\\beta", None), exterior="B", nombre_ext="x")
    L.append(("B", "En el $\\triangle ABC$, $\\alpha=52^\\circ$ y $\\beta=63^\\circ$. Calcula $\\angle C$ y el ángulo exterior $x$.\\\\" + F.m(f),
              "$\\angle C=180^\\circ-52^\\circ-63^\\circ=" + R("65^\\circ") + "$ y $x=180^\\circ-63^\\circ=" + R("117^\\circ") + "$."))
    f = triangulo(47, 68, ("\\alpha", "\\beta", None), exterior="C", nombre_ext="x")
    L.append(("M", "En el $\\triangle ABC$, $\\alpha=47^\\circ$ y $\\beta=68^\\circ$. Calcula el ángulo exterior $x$ en $C$.\\\\" + F.m(f),
              "El ángulo exterior es la suma de los interiores no adyacentes: $x=47^\\circ+68^\\circ=" + R("115^\\circ") + "$."))
    f = poligono([80, 95, 110, 75], ["\\alpha", "\\beta", "\\gamma", "x"])
    L.append(("M", "En el cuadrilátero, $\\alpha=80^\\circ$, $\\beta=95^\\circ$ y $\\gamma=110^\\circ$. Calcula $x$.\\\\" + F.m(f),
              "$x=360^\\circ-80^\\circ-95^\\circ-110^\\circ=" + R("75^\\circ") + "$"))
    K.seccion("Polígonos: lados, diagonales y ángulos", S(8), "practica",
              "Resuelve usando las propiedades de los ángulos de un polígono.", L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = []
    f = poligono([36, 72, 108, 144], ["x", "2x", "3x", "4x"])
    L.append(("A", "Los ángulos interiores de un cuadrilátero miden $x$, $2x$, $3x$ y $4x$. Calcula cada ángulo.\\\\" + F.m(f),
              "$10x=360^\\circ\\Rightarrow x=36^\\circ$: " + R("$36^\\circ$, $72^\\circ$, $108^\\circ$ y $144^\\circ$") + "."))
    f = poligono([88, 98, 108, 118, 128], ["\\alpha", "\\beta", "\\gamma", "\\delta", None])
    L.append(("A", "Los ángulos interiores de un pentágono miden $\\alpha=x$, $\\beta=x+10^\\circ$, $\\gamma=x+20^\\circ$, $\\delta=x+30^\\circ$ y el quinto $x+40^\\circ$. Calcula cada ángulo.\\\\" + F.m(f),
              "$5x+100^\\circ=540^\\circ\\Rightarrow x=88^\\circ$: " + R("$88^\\circ$, $98^\\circ$, $108^\\circ$, $118^\\circ$ y $128^\\circ$") + "."))
    L.append(("A", "Cinco de los ángulos exteriores de un hexágono miden $50^\\circ$, $60^\\circ$, $70^\\circ$, $80^\\circ$ y $40^\\circ$. ¿Cuánto mide el sexto?",
              "Los exteriores suman $360^\\circ$: $360^\\circ-300^\\circ=" + R("60^\\circ") + "$."))
    L.append(("A", "¿Existe un polígono regular cuyo ángulo interior mida $100^\\circ$? Justifica.",
              R("No") + ": su exterior mediría $80^\\circ$ y $\\dfrac{360^\\circ}{80^\\circ}=4{,}5$ no es un número natural."))
    L.append(("A", "¿Existe un polígono regular cuyo ángulo interior mida $150^\\circ$? Justifica.",
              R("Sí") + ": su exterior mide $30^\\circ$ y $\\dfrac{360^\\circ}{30^\\circ}=12$; es el dodecágono regular."))
    L.append(("A", "En un polígono regular, el ángulo interior es el cuádruple del ángulo exterior. ¿Cuántos lados tiene?",
              "$e+4e=180^\\circ\\Rightarrow e=36^\\circ$ y $n=\\dfrac{360^\\circ}{36^\\circ}=" + R(10) + "$."))
    K.seccion("Problemas con ángulos de polígonos", S(8), "problema_rutinario",
              "Plantea una ecuación o usa las propiedades de los polígonos. Justifica tu respuesta.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 9. Problemas de integración
    def reloj(h, m):
        a = abs(Q(30 * h) + Q(m, 2) - 6 * m) % 360
        return min(a, 360 - a)
    L = []
    for d, h, m in (("B", 3, 0), ("B", 6, 0), ("B", 4, 0), ("B", 2, 0), ("M", 3, 30), ("M", 9, 30), ("A", 2, 20), ("A", 10, 10)):
        a = reloj(h, m)
        L.append((d, f"¿Qué ángulo forman las manecillas de un reloj a las {h}:{m:02d}?",
                  ("Cada hora corresponde a $30^\\circ$: " if m == 0 else f"La hora avanza $0{{,}}5^\\circ$ por minuto y el minutero $6^\\circ$ por minuto: ") + rg(a) + "."))
    K.seccion("El reloj", S(9), "problema_rutinario",
              "Resuelve. Cada hora del reloj corresponde a $30^\\circ$ y la manecilla de la hora avanza $0{,}5^\\circ$ por minuto.",
              L, cols=1, cols_sol=1, hab="Modelar")
    L = [("B", "Una escalera apoyada en una pared vertical forma con el suelo un ángulo de $68^\\circ$. ¿Qué ángulo forma con la pared?",
          "La pared y el suelo forman $90^\\circ$, así que los otros dos ángulos son complementarios: " + rg(22) + "."),
         ("M", "Una rampa forma con el suelo un ángulo de $12^\\circ$. ¿Qué ángulo forma con una pared vertical que está al final de la rampa?",
          "Son complementarios: " + rg(78) + "."),
         ("M", "¿Cuántos grados gira el minutero de un reloj en $25$ minutos?", "$25\\cdot6^\\circ=" + R("150^\\circ") + "$."),
         ("M", "Un rayo de luz se refleja en un espejo formando el mismo ángulo al llegar y al salir. Si el rayo incidente forma $35^\\circ$ con el espejo, ¿qué ángulo forman el rayo incidente y el reflejado?",
          "$180^\\circ-2\\cdot35^\\circ=" + R("110^\\circ") + "$."),
         ("M", "Dos calles paralelas son cortadas por una avenida que forma con una de ellas un ángulo de $57^\\circ$. Determina los ocho ángulos que se forman.",
          "Cuatro ángulos de " + rg(57) + " y cuatro de " + rg(123) + " (correspondientes, alternos y opuestos por el vértice)."),
         ("A", "Para cubrir un piso sin dejar huecos, los ángulos de las baldosas alrededor de cada vértice deben sumar $360^\\circ$. ¿Con cuáles polígonos regulares de un solo tipo se puede cubrir un piso: triángulos equiláteros, cuadrados, pentágonos o hexágonos?",
          R("Triángulos, cuadrados y hexágonos") + " ($6\\cdot60^\\circ$, $4\\cdot90^\\circ$ y $3\\cdot120^\\circ$). Los pentágonos no: $\\dfrac{360^\\circ}{108^\\circ}$ no es entero."),
         ("A", "Las manecillas de un reloj forman un ángulo recto a las 3:00. ¿A qué otra hora exacta (en punto) forman un ángulo recto?",
          "A las " + R("9:00") + ": la diferencia es de $3$ horas, $3\\cdot30^\\circ=90^\\circ$."),
         ("B", "Un ángulo y su complemento son iguales. ¿Cuánto mide el ángulo?", rg(45) + ", porque $2\\alpha=90^\\circ$."),
         ("B", "En un triángulo rectángulo, uno de los ángulos agudos mide $35^\\circ$. ¿Cuánto mide el otro ángulo agudo?",
          "Los ángulos agudos de un triángulo rectángulo son complementarios: " + rg(55) + "."),
         ("B", "Un ángulo extendido se divide en dos ángulos iguales. ¿Cuánto mide cada uno y cómo es el rayo que lo divide respecto de la recta?",
          "Cada uno mide " + rg(90) + ": el rayo es " + R("perpendicular") + " a la recta.")]
    K.seccion("Problemas de integración", S(9), "problema_no_rutinario",
              "Resuelve justificando cada paso con la propiedad que usas.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== Teoría
    fig_obj = (r"""\begin{tikzpicture}[geo, scale=0.7]
  \draw[-{Latex[length=2mm]}] (0,0) -- (2.8,0); \fill (0,0) circle (1.3pt) node[below] {$O$}; \fill (1.8,0) circle (1.3pt) node[below] {$A$};
  \node at (1.4,-1) {rayo $\overrightarrow{OA}$};
  \begin{scope}[xshift=3.8cm]
    \draw (0,0) -- (2.4,0); \fill (0,0) circle (1.3pt) node[below] {$A$}; \fill (2.4,0) circle (1.3pt) node[below] {$B$};
    \node at (1.2,-1) {segmento $\overline{AB}$};
  \end{scope}
  \begin{scope}[xshift=7.4cm]
    \draw[{Latex[length=2mm]}-{Latex[length=2mm]}] (-0.3,0) -- (2.7,0); \fill (0.4,0) circle (1.3pt) node[below] {$A$}; \fill (2,0) circle (1.3pt) node[below] {$B$};
    \node at (1.2,-1) {recta $\overleftrightarrow{AB}$};
  \end{scope}
\end{tikzpicture}""")
    fig_rectas = (r"""\begin{tikzpicture}[geo, scale=0.7]
  \draw[paralela=0.9] (0,0.9) -- (2.6,0.9) node[right] {$L_1$}; \draw[paralela=0.9] (0,0) -- (2.6,0) node[right] {$L_2$};
  \node at (1.3,-0.8) {paralelas};
  \begin{scope}[xshift=4.2cm]
    \draw (0,-0.2) -- (2.4,1.0); \draw (0.4,1.1) -- (2,-0.3); \node at (1.2,-0.8) {secantes};
  \end{scope}
  \begin{scope}[xshift=8cm]
    \coordinate (O) at (1.2,0.2); \coordinate (A) at (2.5,0.2); \coordinate (B) at (1.2,1.2);
    \draw (-0.1,0.2) -- (A); \draw (1.2,-0.3) -- (B); \recto{A}{O}{B} \node at (1.2,-0.8) {perpendiculares};
  \end{scope}
\end{tikzpicture}""")
    f = Fig(0.8)
    f.pt("O", 0, 0, "O", "below left")
    f.polar("A", "O", 0, 2.8, "A", "below")
    f.polar("B", "O", 42, 2.8, "B", "above left")
    f.draw("\\draw (A) -- (O) -- (B);")
    f.arco("O", "A", "B", "\\alpha")
    fig_ang = f.tex()
    clas = []
    for a, nom in ((50, "agudo"), (90, "recto"), (135, "obtuso"), (180, "extendido")):
        h = Fig(0.6)
        h.pt("O", 0, 0)
        h.polar("A", "O", 0, 1.8)
        h.polar("B", "O", a, 1.8)
        h.draw("\\draw (A) -- (O) -- (B);")
        h.arco("O", "A", "B", "", r=5, recto=(a == 90))
        h.texto(0, -0.55, nom)
        clas.append(h.tex())
    h = Fig(0.6)
    h.pt("O", 0, 0)
    h.polar("A", "O", 0, 1.8)
    h.polar("B", "O", 60, 1.8)
    h.draw("\\draw (A) -- (O) -- (B);")
    h.arco_reflejo("O", "A", "B", "", r=4)
    h.texto(0, -0.9, "cóncavo")
    clas.append(h.tex())
    fig_pos = (rayos([0, 55, 180], [(0, 1, "\\alpha"), (1, 2, "\\beta")]))
    fig_opv = (rayos([-20, 35, 160, 215], [(0, 1, "\\alpha"), (1, 2, "\\beta"), (2, 3, "\\alpha'"), (3, 0, "\\beta'")]))
    fig_zz = zigzag(35, 40)
    f = Fig(0.8)
    for k, (x_, y_) in enumerate([(0, 0), (4, 0), (4.8, 2.2), (2.2, 3.4), (-0.4, 2)]):
        f.pt("ABCDE"[k], x_, y_, "ABCDE"[k], ["below left", "below", "right", "above", "left"][k])
    f.pt("X", 5.3, 0)
    f.draw("\\draw (A) -- (B) -- (C) -- (D) -- (E) -- cycle; \\draw (B) -- (X);")
    f.arco("B", "C", "A", "i")
    f.arco("B", "X", "C", "e")
    fig_pol = f.tex()
    fig_tri = (triangulo(55, 60, ("\\alpha", "\\beta", "\\gamma"), exterior="C", nombre_ext="\\gamma'"))

    K.bloque(S(1), "Rectas, rayos y segmentos",
             "En geometría, el \\textbf{punto}, la \\textbf{recta} y el \\textbf{plano} se aceptan sin definir. Un \\textbf{rayo} $\\overrightarrow{OA}$ tiene origen $O$ y no tiene fin; un \\textbf{segmento} $\\overline{AB}$ tiene dos extremos. Dos rectas de un plano pueden ser \\textbf{paralelas} (sin puntos en común), \\textbf{secantes} (un punto en común) o \\textbf{perpendiculares} (secantes que forman cuatro ángulos rectos).",
             definicion="\\overleftrightarrow{AB}:\\ \\text{recta}\\qquad\\overrightarrow{AB}:\\ \\text{rayo de origen }A\\qquad\\overline{AB}:\\ \\text{segmento}",
             ejemplos=[("Sobre una recta están, en ese orden, $A$, $B$ y $C$. ¿Son iguales $\\overrightarrow{AB}$ y $\\overrightarrow{AC}$?",
                        "Sí: tienen el mismo origen $A$ y apuntan hacia el mismo lado."),
                       ("Con los mismos puntos, ¿son iguales $\\overrightarrow{BA}$ y $\\overrightarrow{BC}$?",
                        "No: tienen el mismo origen pero sentidos contrarios. Son \\textbf{rayos opuestos} y juntos forman la recta.")],
             importante=["En $\\overrightarrow{AB}$ la primera letra es el origen: $\\overrightarrow{AB}$ y $\\overrightarrow{BA}$ son rayos distintos."],
             ilustracion=F.fila([fig_obj, fig_rectas]), n_ej=6, cols=2)
    K.bloque(S(2), "El ángulo y su medida",
             "Un \\textbf{ángulo} es la figura formada por dos rayos con el mismo origen: los rayos son sus \\textbf{lados} y el origen es el \\textbf{vértice}. Se nombra $\\angle AOB$ (el vértice va al centro), $\\angle O$ o con una letra griega. Se mide en \\textbf{grados} con el transportador: el centro va sobre el vértice, el $0^\\circ$ sobre un lado y se lee donde pasa el otro lado. La \\textbf{bisectriz} es el rayo que divide al ángulo en dos ángulos congruentes.",
             definicion="1\\text{ vuelta}=360^\\circ",
             ejemplos=[("Si $\\overrightarrow{OC}$ es la bisectriz de $\\angle AOB=70^\\circ$, ¿cuánto mide $\\angle AOC$?", "$70^\\circ\\div2=\\ro{35^\\circ}$."),
                       ("Un lado de un ángulo pasa por el $20^\\circ$ del transportador y el otro por el $85^\\circ$. ¿Cuánto mide?", "$85^\\circ-20^\\circ=\\ro{65^\\circ}$.")],
             observacion=["La medida de un ángulo no depende del largo de sus lados."],
             ilustracion=F.fila([fig_ang]), n_ej=4, cols=2)
    K.bloque(S(3), "Operaciones en el sistema sexagesimal",
             "Cada grado tiene $60$ \\textbf{minutos} y cada minuto, $60$ \\textbf{segundos}. Para sumar se suman grados con grados y minutos con minutos; si los minutos llegan a $60$, se cambian $60'$ por $1^\\circ$. Para restar, si faltan minutos, se pide prestado $1^\\circ=60'$.",
             definicion="1^\\circ=60'\\qquad 1'=60''",
             ejemplos=[("$90^\\circ-37^\\circ 24'$:", "Se escribe $90^\\circ=89^\\circ 60'$: $89^\\circ 60'-37^\\circ 24'=\\ro{52^\\circ 36'}$."),
                       ("$45^\\circ 30'$ en grados decimales:", "$45^\\circ+\\left(\\dfrac{30}{60}\\right)^\\circ=\\ro{45{,}5^\\circ}$."),
                       ("$3\\cdot(25^\\circ 40')$:", "$75^\\circ 120'=\\ro{77^\\circ}$.")],
             n_ej=6, cols=3)
    K.bloque(S(4), "Clasificación de ángulos según su medida",
             "Según su medida, un ángulo $\\alpha$ es \\textbf{nulo} ($0^\\circ$), \\textbf{agudo} (entre $0^\\circ$ y $90^\\circ$), \\textbf{recto} ($90^\\circ$), \\textbf{obtuso} (entre $90^\\circ$ y $180^\\circ$), \\textbf{extendido} ($180^\\circ$), \\textbf{cóncavo} (entre $180^\\circ$ y $360^\\circ$) o \\textbf{completo} ($360^\\circ$). Los agudos, rectos y obtusos se llaman \\textbf{convexos}.",
             definicion="0^\\circ<\\text{agudo}<90^\\circ<\\text{obtuso}<180^\\circ<\\text{cóncavo}<360^\\circ",
             ejemplos=[("$95^\\circ 10'$:", "Está entre $90^\\circ$ y $180^\\circ$: \\ro{obtuso}."),
                       ("$305^\\circ$:", "Está entre $180^\\circ$ y $360^\\circ$: \\ro{cóncavo}.")],
             ilustracion=F.fila(clas), n_ej=6, cols=3)
    K.bloque(S(5), "Ángulos consecutivos, adyacentes y opuestos por el vértice",
             "Dos ángulos son \\textbf{consecutivos} si tienen el mismo vértice y un lado común. Son \\textbf{adyacentes} si además sus otros lados forman una recta; por eso suman $180^\\circ$. Dos ángulos son \\textbf{opuestos por el vértice} si los lados de uno son las prolongaciones de los lados del otro; se forman al cortarse dos rectas y son congruentes.",
             definicion="\\text{adyacentes: }\\alpha+\\beta=180^\\circ\\qquad\\text{opuestos por el vértice: }\\alpha=\\alpha'",
             ejemplos=[("Dos ángulos adyacentes miden $2x+15^\\circ$ y $4x-15^\\circ$.", "$6x=180^\\circ$, $x=30^\\circ$: miden $\\ro{75^\\circ}$ y $\\ro{105^\\circ}$."),
                       ("Dos ángulos opuestos por el vértice miden $5x-12^\\circ$ y $2x+27^\\circ$.", "$3x=39^\\circ$, $x=13^\\circ$: cada uno mide $\\ro{53^\\circ}$.")],
             importante=["Los ángulos alrededor de un punto suman $360^\\circ$, y los ángulos sobre una recta, a un mismo lado, suman $180^\\circ$."],
             ilustracion=F.fila([fig_pos, fig_opv]), n_ej=4, cols=2)
    K.bloque(S(6), "Ángulos complementarios, suplementarios y conjugados",
             "Dos ángulos son \\textbf{complementarios} si suman $90^\\circ$, \\textbf{suplementarios} si suman $180^\\circ$ y \\textbf{conjugados} si suman $360^\\circ$. No necesitan estar juntos: basta que sus medidas sumen eso.",
             definicion="C(\\alpha)=90^\\circ-\\alpha\\qquad S(\\alpha)=180^\\circ-\\alpha",
             ejemplos=[("El complemento del suplemento de $130^\\circ$.", "$S(130^\\circ)=50^\\circ$ y $C(50^\\circ)=\\ro{40^\\circ}$."),
                       ("Dos ángulos suplementarios están en la razón $2:7$.", "$9k=180^\\circ$, $k=20^\\circ$: miden $\\ro{40^\\circ}$ y $\\ro{140^\\circ}$.")],
             observacion=["Solo los ángulos agudos tienen complemento, y solo los convexos tienen suplemento."],
             n_ej=6, cols=2)
    K.bloque(S(7), "Ángulos entre rectas paralelas y una transversal",
             "Una \\textbf{transversal} $T$ que corta a dos rectas forma ocho ángulos. Son \\textbf{correspondientes} los que ocupan la misma posición en cada intersección; \\textbf{alternos} los que están a distinto lado de $T$ (internos si están entre las rectas, externos si están fuera); y \\textbf{colaterales} los que están al mismo lado de $T$. Si $L_1\\parallel L_2$, los correspondientes y los alternos son congruentes, y los colaterales son suplementarios.",
             recuadro={"titulo": "Si $L_1\\parallel L_2$:", "contenido": "\\text{correspondientes y alternos: iguales}\\qquad\\text{colaterales: suman }180^\\circ"},
             ejemplos=[("$L_1\\parallel L_2$, $\\angle2=3x+15^\\circ$ y $\\angle6=x+75^\\circ$.", "Son correspondientes: $2x=60^\\circ$, $x=30^\\circ$ y cada uno mide $\\ro{105^\\circ}$."),
                       ("$L_1\\parallel L_2$ y dos colaterales internos miden $3x+15^\\circ$ y $2x+15^\\circ$.", "Suman $180^\\circ$: $5x=150^\\circ$, $x=30^\\circ$; miden $\\ro{105^\\circ}$ y $\\ro{75^\\circ}$.")],
             importante=["Propiedad del zigzag: si $P$ está entre dos paralelas, el ángulo en $P$ es la suma de los ángulos que $\\overline{PA}$ y $\\overline{PB}$ forman con las paralelas."],
             ilustracion=F.fila([ocho_tikz, fig_zz]), n_ej=4, cols=2)
    K.bloque(S(8), "Ángulos interiores y exteriores de polígonos",
             "En cada vértice de un polígono, el \\textbf{ángulo interior} lo forman los dos lados y el \\textbf{ángulo exterior}, un lado y la prolongación del otro; por eso suman $180^\\circ$. En un triángulo los interiores suman $180^\\circ$ y cada ángulo exterior es igual a la suma de los dos interiores no adyacentes. Un polígono de $n$ lados se divide desde un vértice en $n-2$ triángulos.",
             definicion="S_i=180^\\circ(n-2)\\qquad S_e=360^\\circ\\qquad\\text{diagonales: }\\dfrac{n(n-3)}{2}",
             ejemplos=[("Suma de los ángulos interiores de un heptágono.", "$180^\\circ\\cdot5=\\ro{900^\\circ}$."),
                       ("El ángulo exterior de un polígono regular mide $24^\\circ$. ¿Cuántos lados tiene?", "$n=\\dfrac{360^\\circ}{24^\\circ}=\\ro{15}$.")],
             importante=["En un polígono regular de $n$ lados, el ángulo interior mide $\\dfrac{180^\\circ(n-2)}{n}$ y el exterior, $\\dfrac{360^\\circ}{n}$."],
             ilustracion=F.fila([fig_pol, fig_tri]), n_ej=4, cols=1)
    K.bloque(S(9), "Problemas de integración",
             "Para resolver un problema con ángulos: \\textbf{1)} identifica la relación entre los ángulos (¿suman $90^\\circ$, $180^\\circ$ o $360^\\circ$, o son iguales?); \\textbf{2)} plantea la ecuación y resuélvela; \\textbf{3)} calcula cada ángulo, no basta con $x$; \\textbf{4)} comprueba.",
             ejemplos=[("¿Qué ángulo forman las manecillas a las 4:00?", "Cada hora son $30^\\circ$: $4\\cdot30^\\circ=\\ro{120^\\circ}$."),
                       ("Una escalera forma $68^\\circ$ con el suelo. ¿Qué ángulo forma con la pared vertical?", "Son complementarios: $\\ro{22^\\circ}$.")],
             definicion="\\text{complementarios: }90^\\circ\\qquad\\text{suplementarios: }180^\\circ\\qquad\\text{alrededor de un punto: }360^\\circ",
             n_ej=4, cols=1)

    # ================================================================== Ítems
    items(K, F, ocho)

    ficha = {"numero": 1, "titulo": "Ángulos, rectas paralelas y polígonos",
             "oa": {"numero": "10", "texto": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos."},
             "objetivo": "Medir, clasificar y relacionar ángulos, y usar los ángulos entre rectas paralelas para descubrir las relaciones entre los ángulos de los polígonos.",
             "indicadores": ["Usan la notación de rectas, rayos, segmentos y ángulos.",
                             "Miden ángulos con transportador y operan en el sistema sexagesimal.",
                             "Clasifican ángulos según su medida, su posición y la suma de sus medidas.",
                             "Calculan ángulos entre rectas paralelas cortadas por una transversal.",
                             "Calculan la suma de los ángulos interiores y exteriores de un polígono y los ángulos de polígonos regulares.",
                             "Resuelven problemas planteando ecuaciones con ángulos."],
             "definicion": "Un \\textbf{ángulo} es la figura formada por dos rayos con el mismo origen, llamado vértice; su medida es la abertura entre los lados.",
             "ejemplo": "Si $L_1\\parallel L_2$, los ángulos alternos internos son iguales.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 10",
                             "oa_oficial": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos.",
                             "oa_resumen": "Ángulos, ángulos entre paralelas y ángulos de polígonos.",
                             "oa_nota": "Borrador: OA tomado de la ficha del docente (OA 10, 7° básico); falta contrastarlo con curriculumnacional.cl."})


def items(K, F, ocho):
    s = S
    # 1
    K.sm(s(1), "B", "¿Cuál es el símbolo del rayo de origen $P$ que pasa por $Q$?", "$\\overrightarrow{PQ}$",
         [("$\\overrightarrow{QP}$", "invierte el origen"), ("$\\overline{PQ}$", "confunde rayo con segmento"), ("$\\overleftrightarrow{PQ}$", "confunde rayo con recta")], hab="Representar")
    K.sm(s(1), "M", "Sobre una recta están, en ese orden, $A$, $B$, $C$ y $D$. ¿Cuál es la intersección de $\\overrightarrow{CA}$ y $\\overrightarrow{BD}$?", "$\\overline{BC}$",
         [("$\\overline{AD}$", "une los rayos en vez de intersecarlos"), ("el punto $B$", "solo mira el origen de un rayo"), ("$\\overrightarrow{BD}$", "olvida que $\\overrightarrow{CA}$ termina en $C$ hacia la derecha")], hab="Representar")
    K.sm(s(1), "A", "¿Cuántos segmentos distintos determinan $5$ puntos marcados sobre una recta?", "$10$",
         [("$5$", "cuenta los puntos"), ("$20$", "cuenta cada segmento dos veces"), ("$4$", "cuenta solo los segmentos consecutivos")], hab="Resolver problemas")
    K.vf(s(1), "B", "Un rayo tiene dos extremos.", False, "Tiene un solo extremo, su origen.")
    K.vf(s(1), "B", "Dos rectas perpendiculares siempre son secantes.", True, "Se cortan en un punto formando cuatro ángulos rectos.")
    # 2
    K.sm(s(2), "B", "¿Qué medida marca el transportador?\\\\" + F.m(transportador(0, 130)), "$130^\\circ$",
         [("$50^\\circ$", "lee la escala desde el otro lado"), ("$120^\\circ$", "lee la marca rotulada anterior"), ("$140^\\circ$", "lee la marca rotulada siguiente")], hab="Representar")
    K.sm(s(2), "M", "La bisectriz de un ángulo de $125^\\circ$ forma dos ángulos de:", "$62^\\circ 30'$",
         [("$62{,}3^\\circ$", "escribe los minutos como decimales"), ("$62^\\circ 50'$", "toma $0{,}5^\\circ$ como $50'$"), ("$250^\\circ$", "multiplica en vez de dividir")], hab="Resolver problemas")
    K.sm(s(2), "B", "En $\\angle PQR$, el vértice es:", "$Q$",
         [("$P$", "toma la primera letra"), ("$R$", "toma la última letra"), ("$\\overline{PR}$", "confunde vértice con lado")], hab="Representar")
    K.vf(s(2), "B", "Si se prolongan los lados de un ángulo, su medida aumenta.", False, "La medida no depende del largo de los lados.")
    K.vf(s(2), "M", "Un ángulo de $1^\\circ$ es la $360$-ava parte de una vuelta completa.", True, "$1\\text{ vuelta}=360^\\circ$.")
    # 3
    K.sm(s(3), "B", "$45^\\circ 30'$ en grados decimales es:", "$45{,}5^\\circ$",
         [("$45{,}3^\\circ$", "escribe los minutos como décimas"), ("$45{,}30^\\circ$", "copia los minutos como decimales"), ("$46^\\circ$", "redondea")], hab="Representar")
    K.sm(s(3), "M", "$90^\\circ-37^\\circ 24'$ es igual a:", "$52^\\circ 36'$",
         [("$53^\\circ 76'$", "pide prestado $100'$"), ("$53^\\circ 36'$", "no descuenta el grado prestado"), ("$52^\\circ 76'$", "resta $24$ de $100$")], hab="Resolver problemas")
    K.sm(s(3), "M", "$33^\\circ 15'+41^\\circ 50'$ es igual a:", "$75^\\circ 5'$",
         [("$74^\\circ 65'$", "no convierte $60'$ en $1^\\circ$"), ("$75^\\circ 65'$", "suma el grado y deja los minutos"), ("$74^\\circ 5'$", "olvida sumar el grado")], hab="Resolver problemas")
    K.vf(s(3), "B", "$18{,}4^\\circ=18^\\circ 40'$.", False, "$0{,}4\\cdot60'=24'$, así que $18{,}4^\\circ=18^\\circ 24'$.")
    K.vf(s(3), "M", "$4\\cdot(22^\\circ 45')=91^\\circ$.", True, "$88^\\circ 180'=88^\\circ+3^\\circ=91^\\circ$.")
    # 4
    K.sm(s(4), "B", "Un ángulo de $181^\\circ$ es:", "cóncavo",
         [("obtuso", "olvida que el obtuso es menor que $180^\\circ$"), ("extendido", "lo confunde con $180^\\circ$"), ("completo", "lo confunde con $360^\\circ$")], hab="Representar")
    K.sm(s(4), "M", "Si $\\alpha$ es obtuso, entonces $\\dfrac{\\alpha}{2}$ es:", "agudo",
         [("obtuso", "cree que la mitad conserva el tipo"), ("recto", "toma solo $\\alpha=180^\\circ$"), ("cóncavo", "duplica en vez de dividir")], hab="Argumentar")
    K.vf(s(4), "B", "Todo ángulo convexo es agudo.", False, "Los rectos y los obtusos también son convexos.")
    K.vf(s(4), "M", "La suma de dos ángulos agudos puede ser un ángulo obtuso.", True, "Por ejemplo, $60^\\circ+70^\\circ=130^\\circ$.")
    # 5
    K.sm(s(5), "B", "Dos ángulos adyacentes miden $\\alpha$ y $63^\\circ$. ¿Cuánto mide $\\alpha$?", "$117^\\circ$",
         [("$27^\\circ$", "usa $90^\\circ$ en vez de $180^\\circ$"), ("$63^\\circ$", "cree que los adyacentes son iguales"), ("$297^\\circ$", "usa $360^\\circ$")], hab="Resolver problemas")
    K.sm(s(5), "M", "Dos ángulos opuestos por el vértice miden $7x-20^\\circ$ y $4x+25^\\circ$. Cada uno mide:", "$85^\\circ$",
         [("$15^\\circ$", "responde el valor de $x$"), ("$95^\\circ$", "calcula el suplemento"), ("$45^\\circ$", "suma $20$ y $25$")], hab="Resolver problemas")
    K.sm(s(5), "A", "Tres ángulos sobre una recta, a un mismo lado, miden $x$, $x+20^\\circ$ y $2x$. El mayor mide:", "$80^\\circ$",
         [("$40^\\circ$", "responde el valor de $x$"), ("$60^\\circ$", "calcula el ángulo del medio"), ("$170^\\circ$", "usa $360^\\circ$ en vez de $180^\\circ$")], hab="Modelar")
    K.vf(s(5), "B", "Los ángulos opuestos por el vértice son congruentes.", True, "Ambos son suplementarios del mismo ángulo adyacente.")
    K.vf(s(5), "M", "Dos ángulos consecutivos siempre suman $180^\\circ$.", False, "Solo si son adyacentes (sus lados no comunes forman una recta).")
    # 6
    K.sm(s(6), "B", "El complemento de $63^\\circ$ es:", "$27^\\circ$",
         [("$117^\\circ$", "calcula el suplemento"), ("$297^\\circ$", "calcula el conjugado"), ("$37^\\circ$", "resta mal")], hab="Resolver problemas")
    K.sm(s(6), "M", "El complemento del suplemento de $140^\\circ$ es:", "$50^\\circ$",
         [("$40^\\circ$", "se queda en el suplemento"), ("$130^\\circ$", "calcula el suplemento del complemento"), ("no existe", "cree que $140^\\circ$ debe tener complemento")], hab="Resolver problemas")
    K.sm(s(6), "A", "El suplemento de un ángulo es el triple de su complemento. El ángulo mide:", "$45^\\circ$",
         [("$135^\\circ$", "responde el suplemento"), ("$67^\\circ 30'$", "plantea $180^\\circ-\\alpha=3\\alpha-90^\\circ$"), ("$22^\\circ 30'$", "plantea $180^\\circ-\\alpha=3\\alpha+90^\\circ$")], hab="Modelar")
    K.vf(s(6), "B", "Un ángulo de $100^\\circ$ tiene complemento.", False, "Sería $90^\\circ-100^\\circ<0$.")
    K.vf(s(6), "M", "Dos ángulos suplementarios no necesitan estar juntos.", True, "Basta que sus medidas sumen $180^\\circ$.")
    # 7
    K.sm(s(7), "B", "En la figura, $L_1\\parallel L_2$. Los ángulos $3$ y $5$ son:\\\\" + ocho, "alternos internos",
         [("correspondientes", "confunde la posición"), ("colaterales internos", "no mira el lado de $T$"), ("alternos externos", "no mira si están entre las rectas")], hab="Representar")
    f = paralelas(theta_para(75, 4), {4: "\\alpha", 5: "x"})
    K.sm(s(7), "M", "$L_1\\parallel L_2$ y $\\alpha=75^\\circ$. ¿Cuánto mide $x$?\\\\" + F.m(f), "$105^\\circ$",
         [("$75^\\circ$", "los cree alternos (iguales)"), ("$15^\\circ$", "usa $90^\\circ$"), ("$285^\\circ$", "usa $360^\\circ$")], hab="Resolver problemas")
    K.sm(s(7), "M", "$L_1\\parallel L_2$, $\\alpha=32^\\circ$ y $\\beta=48^\\circ$. ¿Cuánto mide $x$?\\\\" + F.m(zigzag(32, 48)), "$80^\\circ$",
         [("$100^\\circ$", "calcula $180^\\circ-\\alpha-\\beta$"), ("$16^\\circ$", "resta los ángulos"), ("$40^\\circ$", "promedia los ángulos")], hab="Resolver problemas")
    f = paralelas(theta_para(80, 1), {1: "\\alpha", 7: "\\beta"})
    K.sm(s(7), "A", "$L_1\\parallel L_2$, $\\alpha=5x-30^\\circ$ y $\\beta=3x+14^\\circ$. ¿Cuánto mide $\\alpha$?\\\\" + F.m(f), "$80^\\circ$",
         [("$22^\\circ$", "responde el valor de $x$"), ("$100^\\circ$", "los cree suplementarios"), ("$40^\\circ$", "divide por $2$")], hab="Modelar")
    K.vf(s(7), "B", "Si $L_1\\parallel L_2$, los ángulos colaterales internos son congruentes.", False, "Son suplementarios: suman $180^\\circ$.")
    K.vf(s(7), "M", "Si dos rectas cortadas por una transversal forman ángulos correspondientes congruentes, las rectas son paralelas.", True, "Es el recíproco del teorema de los ángulos correspondientes.")
    K.vf(s(7), "A", "Si $L_1$ y $L_2$ no son paralelas, los ángulos alternos internos son congruentes.", False, "Solo son congruentes cuando las rectas son paralelas.")
    # 8
    K.sm(s(8), "B", "La suma de los ángulos interiores de un hexágono es:", "$720^\\circ$",
         [("$1080^\\circ$", "usa $180^\\circ\\cdot n$"), ("$360^\\circ$", "confunde con la suma de los exteriores"), ("$900^\\circ$", "usa $n-1$")], hab="Resolver problemas")
    K.sm(s(8), "M", "El ángulo interior de un pentágono regular mide:", "$108^\\circ$",
         [("$72^\\circ$", "calcula el exterior"), ("$540^\\circ$", "da la suma de los interiores"), ("$120^\\circ$", "lo confunde con el hexágono")], hab="Resolver problemas")
    K.sm(s(8), "M", "Un polígono regular tiene ángulos exteriores de $24^\\circ$. ¿Cuántos lados tiene?", "$15$",
         [("$12$", "divide $288^\\circ$ por $24^\\circ$"), ("$7{,}5$", "divide $180^\\circ$ por $24^\\circ$"), ("$156$", "calcula el ángulo interior")], hab="Resolver problemas")
    K.sm(s(8), "A", "Los ángulos interiores de un cuadrilátero miden $x$, $2x$, $3x$ y $4x$. El mayor mide:", "$144^\\circ$",
         [("$36^\\circ$", "responde el valor de $x$"), ("$72^\\circ$", "usa $180^\\circ$ como suma"), ("$160^\\circ$", "usa $400^\\circ$")], hab="Modelar")
    K.vf(s(8), "B", "Los ángulos exteriores de cualquier polígono convexo suman $360^\\circ$.", True, "$180^\\circ n-180^\\circ(n-2)=360^\\circ$.")
    K.vf(s(8), "M", "Existe un polígono regular cuyo ángulo interior mide $130^\\circ$.", False, "Su exterior mediría $50^\\circ$ y $\\dfrac{360^\\circ}{50^\\circ}=7{,}2$ no es natural.")
    K.vf(s(8), "M", "Un ángulo exterior de un triángulo es igual a la suma de los dos interiores no adyacentes.", True, "$\\gamma'=180^\\circ-\\gamma=\\alpha+\\beta$.")
    # 9
    K.sm(s(9), "B", "¿Qué ángulo forman las manecillas de un reloj a las 4:00?", "$120^\\circ$",
         [("$4^\\circ$", "toma la hora como grados"), ("$240^\\circ$", "mide el ángulo cóncavo"), ("$90^\\circ$", "lo confunde con las 3:00")], hab="Modelar")
    K.sm(s(9), "M", "¿Qué ángulo forman las manecillas de un reloj a las 3:30?", "$75^\\circ$",
         [("$90^\\circ$", "no mueve la manecilla de la hora"), ("$105^\\circ$", "mueve la hora hacia atrás"), ("$60^\\circ$", "cuenta solo $2$ horas")], hab="Modelar")
    K.sm(s(9), "A", "Un rayo de luz forma $35^\\circ$ con un espejo al llegar y al salir. ¿Qué ángulo forman el rayo incidente y el reflejado?", "$110^\\circ$",
         [("$70^\\circ$", "suma los dos ángulos con el espejo"), ("$145^\\circ$", "resta un solo ángulo"), ("$55^\\circ$", "calcula el complemento")], hab="Modelar")
    K.vf(s(9), "M", "Se puede cubrir un piso sin huecos solo con pentágonos regulares.", False, "$\\dfrac{360^\\circ}{108^\\circ}$ no es entero.")
    # términos pareados
    K.tp(s(4), "B", "Relaciona cada medida con la clasificación del ángulo.",
         [("$35^\\circ$", "agudo"), ("$90^\\circ$", "recto"), ("$150^\\circ$", "obtuso"), ("$250^\\circ$", "cóncavo")], ["extendido"])
    K.tp(s(6), "B", "Relaciona cada expresión con su valor.",
         [("$C(40^\\circ)$", "$50^\\circ$"), ("$S(40^\\circ)$", "$140^\\circ$"), ("conjugado de $40^\\circ$", "$320^\\circ$"), ("$C(S(150^\\circ))$", "$60^\\circ$")], ["$40^\\circ$"])
    K.tp(s(7), "M", "Relaciona cada par de ángulos (con $L_1\\parallel L_2$) con su relación.",
         [("correspondientes", "congruentes (forma F)"), ("alternos internos", "congruentes (forma Z)"), ("colaterales internos", "suplementarios (forma C)"), ("opuestos por el vértice", "congruentes, en una misma intersección")], ["complementarios"])
    K.tp(s(8), "M", "Relaciona cada polígono regular con su ángulo interior.",
         [("triángulo equilátero", "$60^\\circ$"), ("cuadrado", "$90^\\circ$"), ("hexágono", "$120^\\circ$"), ("octógono", "$135^\\circ$")], ["$108^\\circ$"])
    K.tp(s(8), "A", "Relaciona cada número de lados con la suma de los ángulos interiores.",
         [("$5$", "$540^\\circ$"), ("$7$", "$900^\\circ$"), ("$9$", "$1260^\\circ$"), ("$12$", "$1800^\\circ$")], ["$1080^\\circ$"])


if __name__ == "__main__":
    angulos()
