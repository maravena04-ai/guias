"""Geometría 7.º básico · Triángulos: clasificación, ángulos y congruencia.

Fuente: ficha del docente "Ficha de trabajo N.º 2: Triángulos y sus características" (02_triangulos.tex). El teorema
de Pitágoras de esa ficha va a 8B-GEO-PIT. La congruencia queda como ampliación (no está en la progresión).
Uso (desde la raíz):  python3 herramientas/fabricas/geo_7b_tri.py  y luego  python3 herramientas/figuras_svg.py"""
import os
import sys
from fractions import Fraction as Q

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import Contenido  # noqa: E402
from geo import G, Figuras, triangulo, pareja  # noqa: E402
from geometria_7b import rg, registrar_catalogo  # noqa: E402

COD = "7B-GEO-TRI"
S = lambda k: f"{COD}-{k:02d}"  # noqa: E731
R = lambda t: f"\\ro{{{t}}}"  # noqa: E731


def por_angulos(a, b, c):
    m = max(a, b, c)
    return "acutángulo" if m < 90 else "rectángulo" if m == 90 else "obtusángulo"


def por_lados_ang(a, b, c):
    """Por lados a partir de los ángulos (a ángulos iguales se oponen lados iguales)."""
    n = len({a, b, c})
    return "equilátero" if n == 1 else "isósceles" if n == 2 else "escaleno"


def triangulos():
    K = Contenido(COD, "contenido/geometria/7B/tri", "Triángulos", "Triángulos (OA 10)",
                  "Elementos, clasificación, ángulos interiores y exteriores, isósceles y equilátero, desigualdad triangular y congruencia",
                  "OA 10")
    F = Figuras(COD)

    # ================================================================== 1. Elementos y notación
    L = [("B", "En el $\\triangle ABC$, ¿cuál es el lado opuesto al vértice $A$? ¿Con qué letra se denota?", "$" + R("\\overline{BC}") + "$, se denota $" + R("a") + "$."),
         ("B", "En el $\\triangle ABC$, ¿cuál es el lado opuesto al vértice $B$? ¿Con qué letra se denota?", "$" + R("\\overline{CA}") + "$, se denota $" + R("b") + "$."),
         ("B", "En el $\\triangle ABC$, ¿qué ángulo es opuesto al lado $\\overline{AB}$?", "$" + R("\\angle C=\\gamma") + "$"),
         ("B", "En el $\\triangle ABC$, ¿qué lados forman el ángulo $\\angle B$?", "$" + R("\\overline{AB}") + "$ y $" + R("\\overline{BC}") + "$"),
         ("B", "En el $\\triangle PQR$, ¿qué ángulo está comprendido entre $\\overline{PQ}$ y $\\overline{QR}$?", "$" + R("\\angle PQR") + "$ (se juntan en $Q$)."),
         ("B", "En el $\\triangle PQR$, ¿con qué letra minúscula se denota el lado $\\overline{PR}$?", "$" + R("q") + "$ (es el lado opuesto a $Q$).")]
    K.seccion("Elementos primarios y notación", S(1), "representacion",
              "Responde usando la notación del triángulo: cada lado se nombra con la minúscula del vértice opuesto.", L, cols=1, cols_sol=2, hab="Representar")
    L = [("M", "Los lados de un triángulo miden $7$ cm, $9$ cm y $12$ cm. Calcula su perímetro y su semiperímetro.",
          "$P=" + R("28") + "$ cm y $s=" + R("14") + "$ cm."),
         ("M", "Los lados de un triángulo miden $13$ cm, $8$ cm y $15$ cm. Calcula su perímetro y su semiperímetro.",
          "$P=" + R("36") + "$ cm y $s=" + R("18") + "$ cm.")]
    L += [("M", "Un triángulo isósceles tiene lados iguales de $8$ cm y base de $5$ cm. Calcula su perímetro.", "$8+8+5=" + R("21") + "$ cm"),
          ("M", "El perímetro de un triángulo equilátero es $27$ cm. ¿Cuánto mide cada lado?", "$27\\div3=" + R("9") + "$ cm"),
          ("M", "El perímetro de un triángulo es $30$ cm, $a=8$ cm y $b=10$ cm. Calcula $c$.", "$c=30-8-10=" + R("12") + "$ cm"),
          ("A", "El perímetro de un triángulo es $48$ cm y sus lados están en la razón $3:4:5$. Calcula cada lado.", "$12k=48\\Rightarrow k=4$: " + R("$12$, $16$ y $20$ cm") + "."),
          ("A", "Un triángulo isósceles tiene $34$ cm de perímetro y su base mide $10$ cm. ¿Cuánto mide cada uno de los lados iguales?", "$(34-10)\\div2=" + R("12") + "$ cm"),
          ("A", "Los lados de un triángulo miden $x$, $x+3$ y $2x$, y su perímetro es $39$ cm. Calcula cada lado.", "$4x+3=39\\Rightarrow x=9$: " + R("$9$, $12$ y $18$ cm") + "."),
          ("A", "Un triángulo equilátero tiene el mismo perímetro que un cuadrado de lado $6$ cm. ¿Cuánto mide el lado del triángulo?", "$4\\cdot6=24$ y $24\\div3=" + R("8") + "$ cm")]
    K.seccion("Perímetro y semiperímetro", S(1), "practica",
              "Calcula. El perímetro es $P=a+b+c$ y el semiperímetro es $s=\\dfrac{P}{2}$.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== 2. Clasificación
    L = []
    for t in ((40, 55, 85), (90, 45, 45), (35, 35, 110)):
        L.append(("B", f"Clasifica según sus ángulos el triángulo de ángulos ${G(t[0])}$, ${G(t[1])}$ y ${G(t[2])}$.", R(por_angulos(*t).capitalize()) + f": su ángulo mayor mide ${G(max(t))}$."))
    for t, n in (((5, 5, 5), "equilátero"), ((4, 4, 6), "isósceles"), ((3, 5, 7), "escaleno")):
        L.append(("B", f"Clasifica según sus lados el triángulo de lados ${t[0]}$, ${t[1]}$ y ${t[2]}$ cm.", R(n.capitalize()) + "."))
    for a, b in ((40, 55), (90, 45), (60, 60), (25, 38), (70, 40), (30, 60)):
        c = 180 - a - b
        L.append(("M", f"En un triángulo, $\\alpha={G(a)}$ y $\\beta={G(b)}$. Calcula $\\gamma$ y clasifica el triángulo según sus ángulos y según sus lados.",
                  f"$\\gamma=" + R(G(c)) + "$: " + R(f"{por_angulos(a, b, c)} {por_lados_ang(a, b, c)}") + "."))
    K.seccion("Clasificar triángulos", S(2), "practica",
              "Clasifica cada triángulo. Por sus ángulos basta mirar el ángulo mayor; por sus lados, a ángulos iguales se oponen lados iguales.",
              L, cols=1, cols_sol=1, hab="Representar")
    L = [("A", "¿Existe un triángulo obtusángulo equilátero? Justifica.", R("No") + ": los ángulos de un equilátero miden $60^\\circ$, que es agudo."),
         ("A", "¿Existe un triángulo rectángulo con dos ángulos rectos? Justifica.", R("No") + ": los otros dos sumarían $180^\\circ$ y el tercero mediría $0^\\circ$."),
         ("A", "¿Existe un triángulo rectángulo equilátero? Justifica.", R("No") + ": un equilátero tiene tres ángulos de $60^\\circ$."),
         ("A", "¿Existe un triángulo obtusángulo isósceles? Justifica.", R("Sí") + ": por ejemplo, de ángulos $30^\\circ$, $30^\\circ$ y $120^\\circ$."),
         ("M", "¿Existe un triángulo rectángulo isósceles? Justifica.", R("Sí") + ": sus ángulos miden $45^\\circ$, $45^\\circ$ y $90^\\circ$."),
         ("M", "¿Existe un triángulo acutángulo escaleno? Justifica.", R("Sí") + ": por ejemplo, de ángulos $50^\\circ$, $60^\\circ$ y $70^\\circ$.")]
    K.seccion("¿Existe el triángulo?", S(2), "desafio",
              "Decide si existe un triángulo con las dos características. Si existe, da un ejemplo de sus ángulos; si no, explica por qué.",
              L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 3. Ángulos interiores y exteriores
    L = []
    for a, b in ((48, 67), (70, 45), (35, 105)):
        f = triangulo(a, b, ("\\alpha", "\\beta", "x"))
        L.append(("B", f"En el $\\triangle ABC$, $\\alpha={G(a)}$ y $\\beta={G(b)}$. Calcula $x$.\\\\" + F.m(f),
                  f"$x=180^\\circ-{G(a)}-{G(b)}=" + R(G(180 - a - b)) + "$"))
    for a, b in ((52, 52), (40, 75)):
        f = triangulo(a, b, ("\\alpha", "y", "x"), exterior="B", nombre_ext="\\beta'")
        L.append(("B", f"En el $\\triangle ABC$, $\\alpha={G(a)}$ y el ángulo exterior en $B$ mide $\\beta'={G(180 - b)}$. Calcula $x$ e $y$.\\\\" + F.m(f),
                  f"$y=180^\\circ-{G(180 - b)}=" + R(G(b)) + "$ y, por el ángulo exterior, $x={G(180 - b)}-{G(a)}=" + R(G(180 - a - b)) + "$."))
    K.seccion("Calcular ángulos en la figura", S(3), "practica",
              "Usa que los ángulos interiores suman $180^\\circ$ y que el ángulo exterior es la suma de los interiores no adyacentes.",
              L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = []
    f = triangulo(47, 68, ("\\alpha", "x", None), exterior="C", nombre_ext="\\gamma'")
    L.append(("M", "En el $\\triangle ABC$, $\\alpha=47^\\circ$ y $\\gamma'=115^\\circ$. Calcula $x$.\\\\" + F.m(f),
              "$\\gamma'=\\alpha+x\\Rightarrow x=115^\\circ-47^\\circ=" + R("68^\\circ") + "$"))
    L += [("M", "Los ángulos interiores de un triángulo miden $x+10^\\circ$, $2x-5^\\circ$ y $3x+25^\\circ$. Calcula cada ángulo.",
           "$6x+30^\\circ=180^\\circ\\Rightarrow x=25^\\circ$: " + R("$35^\\circ$, $45^\\circ$ y $100^\\circ$") + "."),
          ("M", "Los ángulos interiores de un triángulo están en la razón $2:3:4$. Calcula cada ángulo.", "$9k=180^\\circ\\Rightarrow k=20^\\circ$: " + R("$40^\\circ$, $60^\\circ$ y $80^\\circ$") + "."),
          ("M", "Los ángulos de un triángulo miden $x$, $2x$ y $3x$. Calcula cada ángulo y clasifica el triángulo.",
           "$6x=180^\\circ\\Rightarrow x=30^\\circ$: $30^\\circ$, $60^\\circ$ y $90^\\circ$; es " + R("rectángulo escaleno") + "."),
          ("M", "Los ángulos exteriores de un triángulo están en la razón $3:4:5$. Calcula los ángulos interiores.",
           "$12k=360^\\circ\\Rightarrow k=30^\\circ$: exteriores $90^\\circ$, $120^\\circ$ y $150^\\circ$; interiores " + R("$90^\\circ$, $60^\\circ$ y $30^\\circ$") + "."),
          ("M", "Un ángulo exterior de un triángulo mide $140^\\circ$ y uno de los interiores no adyacentes mide $65^\\circ$. Calcula los ángulos interiores.",
           "El otro no adyacente mide $140^\\circ-65^\\circ=" + R("75^\\circ") + "$ y el adyacente, $" + R("40^\\circ") + "$; con el de $" + R("65^\\circ") + "$."),
          ("A", "Un ángulo exterior mide $132^\\circ$ y los interiores no adyacentes están en la razón $5:6$. Calcula los tres ángulos interiores.",
           "$11k=132^\\circ\\Rightarrow k=12^\\circ$: " + R("$60^\\circ$, $72^\\circ$ y $48^\\circ$") + "."),
          ("A", "En un triángulo rectángulo, un ángulo agudo mide $8^\\circ$ más que el triple del otro. Calcula los ángulos agudos.",
           "$x+3x+8^\\circ=90^\\circ\\Rightarrow x=20^\\circ 30'$: " + R("$20^\\circ 30'$ y $69^\\circ 30'$") + "."),
          ("A", "En un triángulo, un ángulo mide el doble de otro y el tercero mide $30^\\circ$ más que el menor. Calcula los tres ángulos.",
           "$x+2x+x+30^\\circ=180^\\circ\\Rightarrow x=37^\\circ 30'$: " + R("$37^\\circ 30'$, $75^\\circ$ y $67^\\circ 30'$") + "."),
          ("A", "Las bisectrices de los ángulos $A$ y $B$ de un triángulo se cortan formando un ángulo de $125^\\circ$. Si $\\alpha=70^\\circ$, calcula $\\beta$ y $\\gamma$.",
           "$\\dfrac{\\alpha}{2}+\\dfrac{\\beta}{2}=180^\\circ-125^\\circ=55^\\circ\\Rightarrow\\beta=" + R("40^\\circ") + "$ y $\\gamma=" + R("70^\\circ") + "$."),
          ("A", "Demuestra que los tres ángulos exteriores de un triángulo (uno en cada vértice) suman $360^\\circ$.",
           "$\\alpha'+\\beta'+\\gamma'=(\\beta+\\gamma)+(\\alpha+\\gamma)+(\\alpha+\\beta)=2\\cdot180^\\circ=" + R("360^\\circ") + "$.")]
    K.seccion("Ecuaciones con los ángulos de un triángulo", S(3), "problema_rutinario",
              "Plantea una ecuación con la suma de los ángulos interiores o con el ángulo exterior, y calcula cada ángulo.",
              L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 4. Isósceles y equilátero
    L = []
    for b_ in (38, 50):
        f = triangulo(b_, b_, ("\\alpha", "\\beta", "x"), marcas={"CA": "l1", "BC": "l1"})
        L.append(("B", f"El $\\triangle ABC$ es isósceles con $\\overline{{AC}}=\\overline{{BC}}$ y $\\alpha={G(b_)}$. Calcula $\\beta$ y $x$.\\\\" + F.m(f),
                  f"Los ángulos basales son iguales: $\\beta=" + R(G(b_)) + "$ y $x=180^\\circ-2\\cdot" + G(b_) + "=" + R(G(180 - 2 * b_)) + "$."))
    f = triangulo(70, 70, ("x", "x", "\\gamma"), marcas={"CA": "l1", "BC": "l1"})
    L.append(("B", "El $\\triangle ABC$ es isósceles con $\\overline{AC}=\\overline{BC}$ y $\\gamma=40^\\circ$. Calcula $x$.\\\\" + F.m(f),
              "$x=\\dfrac{180^\\circ-40^\\circ}{2}=" + R("70^\\circ") + "$"))
    L += [("B", "¿Cuánto mide cada ángulo de un triángulo equilátero?", rg(60) + ", porque $3x=180^\\circ$."),
          ("B", "¿Cuánto miden los ángulos agudos de un triángulo rectángulo isósceles?", rg(45) + " cada uno: $\\dfrac{90^\\circ}{2}$.")]
    K.seccion("Ángulos del isósceles y del equilátero", S(4), "practica",
              "Recuerda: en un triángulo isósceles los ángulos basales son congruentes.", L, cols=1, cols_sol=1, hab="Resolver problemas")
    L = [("M", "En un triángulo isósceles, el ángulo del vértice mide el doble de cada ángulo basal. Calcula los ángulos.",
          "$b+b+2b=180^\\circ\\Rightarrow b=45^\\circ$: " + R("$45^\\circ$, $45^\\circ$ y $90^\\circ$") + "."),
         ("M", "En un triángulo isósceles, el ángulo del vértice mide $30^\\circ$ menos que cada ángulo basal. Calcula los ángulos.",
          "$3b-30^\\circ=180^\\circ\\Rightarrow b=70^\\circ$: " + R("$70^\\circ$, $70^\\circ$ y $40^\\circ$") + "."),
         ("M", "Un triángulo isósceles tiene un ángulo de $100^\\circ$. ¿Cuánto miden los otros dos?",
          "El de $100^\\circ$ debe ser el del vértice (dos ángulos de $100^\\circ$ sumarían más de $180^\\circ$): " + R("$40^\\circ$ y $40^\\circ$") + "."),
         ("M", "En un triángulo isósceles, el ángulo exterior en un vértice de la base mide $115^\\circ$. Calcula los ángulos interiores.",
          "Cada basal mide $65^\\circ$ y el del vértice, $50^\\circ$: " + R("$65^\\circ$, $65^\\circ$ y $50^\\circ$") + "."),
         ("M", "En un triángulo isósceles, el ángulo exterior en el vértice opuesto a la base mide $100^\\circ$. Calcula los ángulos interiores.",
          "El exterior es la suma de los dos basales: cada uno mide $50^\\circ$, y el del vértice, $80^\\circ$: " + R("$50^\\circ$, $50^\\circ$ y $80^\\circ$") + "."),
         ("A", "Un triángulo isósceles tiene un ángulo de $70^\\circ$. ¿Cuánto pueden medir los otros dos? Encuentra todas las posibilidades.",
          R("$70^\\circ$ y $40^\\circ$") + " (si el de $70^\\circ$ es basal) o " + R("$55^\\circ$ y $55^\\circ$") + " (si es el del vértice)."),
         ("A", "En el $\\triangle ABC$, $\\overline{AC}=\\overline{BC}$, $\\gamma=x+20^\\circ$ y el ángulo exterior en $A$ mide $3x+5^\\circ$. Calcula $x$ y los ángulos interiores.",
          "Cada basal mide $\\dfrac{180^\\circ-\\gamma}{2}$ y el exterior en $A$ es $180^\\circ$ menos el basal: $90^\\circ+\\dfrac{x+20^\\circ}{2}=3x+5^\\circ\\Rightarrow x=" + R("38^\\circ") + "$; $\\gamma=" + R("58^\\circ") + "$ y los basales miden $" + R("61^\\circ") + "$."),
         ("A", "El $\\triangle ABC$ es equilátero y se prolonga $\\overline{AB}$ hasta $D$, de modo que $\\overline{BD}=\\overline{BC}$. Calcula $\\angle BDC$.",
          "$\\angle CBD=120^\\circ$ (exterior del equilátero) y el $\\triangle BCD$ es isósceles: $\\angle BDC=\\dfrac{180^\\circ-120^\\circ}{2}=" + R("30^\\circ") + "$."),
         ("A", "Demuestra que en un triángulo rectángulo isósceles los ángulos agudos miden $45^\\circ$.",
          "Los ángulos agudos son iguales (basales) y complementarios: $2x=90^\\circ\\Rightarrow x=" + R("45^\\circ") + "$.")]
    K.seccion("Problemas con triángulos isósceles", S(4), "problema_rutinario",
              "Plantea una ecuación usando que los ángulos basales son iguales y calcula los ángulos.", L, cols=1, cols_sol=1, hab="Modelar")

    # ================================================================== 5. Desigualdad triangular y lados-ángulos
    L = []
    for d, t in (("B", (3, 4, 5)), ("B", (2, 6, 9)), ("B", (5, 5, 10)), ("B", (6, 6, 6)), ("B", (4, 7, 12)), ("M", (5, 7, 9)), ("M", (4, 4, 7))):
        a, b, c = sorted(t)
        ok = a + b > c
        L.append((d, f"$" + "$, $".join(map(str, t)) + "$",
                  (R("Sí") + f": ${a}+{b}={a + b}>{c}$") if ok else (R("No") + f": ${a}+{b}={a + b}" + ("=" if a + b == c else "<") + f"{c}$")))
    K.seccion("¿Se forma el triángulo?", S(5), "practica",
              "Decide si con las tres medidas se puede construir un triángulo: la mayor debe ser menor que la suma de las otras dos.",
              L, cols=2, cols_sol=2, hab="Argumentar")
    L = [("M", "Dos lados de un triángulo miden $5$ y $9$. ¿Entre qué valores está el tercer lado $x$?", "$9-5<x<9+5$: " + R("$4<x<14$") + "."),
         ("M", "Dos lados de un triángulo miden $6$ cm y $10$ cm. Si el tercer lado mide un número entero de centímetros, ¿cuántos valores puede tomar?",
          "$4<x<16$: los enteros $5,6,\\dots,15$, es decir, " + R("$11$ valores") + "."),
         ("M", "En un triángulo, $\\alpha=70^\\circ$ y $\\beta=45^\\circ$. Ordena los lados de menor a mayor.", "$\\gamma=65^\\circ$; a mayor ángulo, mayor lado: " + R("$b<c<a$") + "."),
         ("M", "En un triángulo, $\\alpha=30^\\circ$ y $\\gamma=100^\\circ$. Ordena los lados de menor a mayor.", "$\\beta=50^\\circ$: " + R("$a<b<c$") + "."),
         ("M", "Los lados de un triángulo miden $a=5$, $b=8$ y $c=6$. Ordena sus ángulos de menor a mayor.", "A menor lado, menor ángulo: " + R("$\\alpha<\\gamma<\\beta$") + "."),
         ("A", "Dos lados de un triángulo miden $7$ cm y $11$ cm, y el tercero mide un número entero de centímetros. ¿Cuántos triángulos distintos son posibles y cuál es el mayor perímetro?",
          "$4<x<18$: " + R("$13$ triángulos") + "; el mayor perímetro es $7+11+17=" + R("35") + "$ cm."),
         ("A", "Un triángulo isósceles tiene dos lados que miden $4$ cm y $9$ cm. ¿Cuánto mide el tercer lado y cuál es su perímetro?",
          "Con $4$, $4$ y $9$ no se forma ($4+4<9$), así que el tercero mide " + R("$9$ cm") + " y $P=" + R("22") + "$ cm."),
         ("A", "Los lados de un triángulo miden números enteros de centímetros y su perímetro es $20$ cm. ¿Cuánto puede medir, como máximo, el lado mayor?",
          "El lado mayor debe ser menor que la mitad del perímetro ($c<a+b=20-c$, así $c<10$): " + R("$9$ cm") + "."),
         ("A", "Los lados de un triángulo miden $x$, $x+2$ y $10$ cm, con $10$ el lado mayor. ¿Qué valores puede tomar $x$?",
          "$x+(x+2)>10\\Rightarrow x>4$, y $x+2\\le10$: " + R("$4<x\\le8$") + ".")]
    K.seccion("Desigualdad triangular y relación entre lados y ángulos", S(5), "problema_rutinario",
              "Usa la desigualdad triangular y que a mayor ángulo se opone mayor lado.", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 6. Congruencia (ampliación)
    L = []
    for c, nom in (("LAL", "LAL"), ("ALA", "ALA"), ("LLL", "LLL"), ("LLA", "LLA$>$")):
        L.append(("B", "¿Qué criterio permite asegurar que $\\triangle ABC\\cong\\triangle DEF$?\\\\" + F.m(pareja(c)),
                  "Criterio " + R(nom) + "."))
    L.append(("B", "Si $\\triangle ABC\\cong\\triangle DEF$, ¿qué lado corresponde a $\\overline{BC}$ y qué ángulo corresponde a $\\angle A$?",
              "$" + R("\\overline{EF}") + "$ y $" + R("\\angle D") + "$ (el orden de las letras indica la correspondencia)."))
    K.seccion("Criterios de congruencia", S(6), "representacion",
              "Observa las marcas: las rayitas indican lados iguales y los arcos, ángulos iguales.", L, cols=1, cols_sol=2, hab="Representar")
    L = [("M", "Si $\\triangle PQR\\cong\\triangle XYZ$, $\\overline{PQ}=7$ cm y $\\angle R=40^\\circ$, ¿qué medidas del $\\triangle XYZ$ se conocen?",
          "$\\overline{XY}=" + R("7") + "$ cm y $\\angle Z=" + R("40^\\circ") + "$."),
         ("M", "¿Son congruentes dos triángulos si tienen sus tres ángulos iguales?\\\\" + F.m(pareja("AAA")),
          R("No necesariamente") + ": AAA no es criterio; pueden tener distinto tamaño (son semejantes)."),
         ("M", "Dos triángulos tienen dos ángulos iguales ($50^\\circ$ y $60^\\circ$) y el lado opuesto al de $50^\\circ$ igual. ¿Son congruentes?",
          R("Sí") + ": el tercer ángulo también es igual ($70^\\circ$), así que se aplica " + R("ALA") + " con el lado y sus dos ángulos adyacentes."),
         ("M", "Dos triángulos tienen lados $5$, $7$ y $9$ cm, y $9$, $5$ y $7$ cm. ¿Son congruentes? ¿Por qué criterio?",
          R("Sí") + ", por " + R("LLL") + ": los tres lados son iguales, aunque estén en otro orden."),
         ("M", "Si $\\triangle ABC\\cong\\triangle DEF$, $\\angle A=35^\\circ$ y $\\angle E=80^\\circ$, ¿cuánto mide $\\angle F$?",
          "$\\angle D=35^\\circ$, así que $\\angle F=180^\\circ-35^\\circ-80^\\circ=" + R("65^\\circ") + "$."),
         ("A", "En el $\\triangle ABC$ isósceles, $\\overline{AC}=\\overline{BC}$ y $M$ es el punto medio de $\\overline{AB}$. Demuestra que $\\triangle AMC\\cong\\triangle BMC$.",
          "$\\overline{AC}=\\overline{BC}$, $\\overline{AM}=\\overline{MB}$ y $\\overline{CM}$ es común: por " + R("LLL") + ". Por eso $\\angle A=\\angle B$."),
         ("A", "Demuestra que la diagonal $\\overline{AC}$ de un paralelogramo $ABCD$ lo divide en dos triángulos congruentes.",
          "$\\overline{AB}=\\overline{CD}$, $\\overline{BC}=\\overline{DA}$ y $\\overline{AC}$ es común: $\\triangle ABC\\cong\\triangle CDA$ por " + R("LLL") + "."),
         ("A", "En el $\\triangle ABC$, $\\overline{AC}=\\overline{BC}$ y $\\overline{CD}$ es la bisectriz de $\\angle C$, con $D$ en $\\overline{AB}$. Demuestra que $D$ es el punto medio de $\\overline{AB}$.",
          "$\\overline{AC}=\\overline{BC}$, $\\angle ACD=\\angle BCD$ y $\\overline{CD}$ común: $\\triangle ACD\\cong\\triangle BCD$ por " + R("LAL") + ", luego $\\overline{AD}=\\overline{DB}$."),
         ("A", "Dos triángulos tienen dos lados de $5$ cm y $7$ cm, y un ángulo de $40^\\circ$ opuesto al lado de $5$ cm. ¿Son necesariamente congruentes?",
          R("No") + ": el ángulo igual está opuesto al lado menor, y el criterio LLA exige que esté opuesto al mayor.")]
    K.seccion("Aplicar la congruencia", S(6), "problema_no_rutinario",
              "Justifica cada respuesta con un criterio de congruencia (LAL, ALA, LLL o LLA$>$).", L, cols=1, cols_sol=1, hab="Argumentar")

    # ================================================================== 7. Problemas
    L = [("B", "La cercha de un techo es un triángulo isósceles cuyo ángulo superior mide $120^\\circ$. ¿Qué ángulo forma cada viga inclinada con la viga horizontal?",
          "$\\dfrac{180^\\circ-120^\\circ}{2}=" + R("30^\\circ") + "$."),
         ("B", "Un terreno triangular tiene lados de $12$ m, $15$ m y $20$ m. ¿Cuántos metros de cerca se necesitan para rodearlo?", "$12+15+20=" + R("47") + "$ m."),
         ("B", "La distancia entre dos pueblos $A$ y $B$ es de $8$ km y entre $B$ y $C$ es de $5$ km. ¿Puede la distancia entre $A$ y $C$ ser de $15$ km si no están en línea recta?",
          R("No") + ": debe ser menor que $8+5=13$ km."),
         ("B", "Una señal de tránsito tiene forma de triángulo equilátero y su borde mide $2{,}7$ m en total. ¿Cuánto mide cada lado?", "$2{,}7\\div3=" + R("0{,}9") + "$ m."),
         ("M", "En un triángulo rectángulo, un ángulo agudo mide el cuádruple del otro. ¿Cuánto mide cada uno?", "$5x=90^\\circ$: " + R("$18^\\circ$ y $72^\\circ$") + "."),
         ("M", "Un carpintero corta una pieza con forma de triángulo isósceles cuyo ángulo del vértice mide $36^\\circ$. ¿Cuánto mide cada ángulo de la base?", "$\\dfrac{180^\\circ-36^\\circ}{2}=" + R("72^\\circ") + "$."),
         ("M", "Tres ciudades forman un triángulo con $\\angle A=58^\\circ$ y $\\angle B=47^\\circ$. ¿Entre cuáles dos ciudades hay mayor distancia?",
          "$\\angle C=75^\\circ$ es el mayor, así que el lado mayor es el opuesto: entre " + R("$A$ y $B$") + "."),
         ("M", "Se tienen varillas de $5$ cm y $8$ cm, y una tercera de largo entero. ¿Cuántos largos distintos permiten armar un triángulo?",
          "$3<x<13$: " + R("$9$ largos") + " ($4$ a $12$ cm)."),
         ("A", "Demuestra que la suma de los ángulos interiores de un cuadrilátero es $360^\\circ$.",
          "Una diagonal lo divide en dos triángulos, cuyos ángulos forman los del cuadrilátero: $2\\cdot180^\\circ=" + R("360^\\circ") + "$."),
         ("A", "En un triángulo, $\\alpha$ mide $10^\\circ$ más que $\\beta$, y $\\gamma$ es el doble de $\\beta$. Calcula los tres ángulos.",
          "$4\\beta+10^\\circ=180^\\circ\\Rightarrow\\beta=42^\\circ 30'$: " + R("$\\alpha=52^\\circ 30'$, $\\beta=42^\\circ 30'$ y $\\gamma=85^\\circ$") + "."),
         ("A", "Un triángulo tiene lados enteros, uno de $3$ cm y otro de $8$ cm, y es isósceles. ¿Cuál es su perímetro?",
          "El tercer lado debe ser $8$ ($3+3<8$): $P=3+8+8=" + R("19") + "$ cm."),
         ("A", "Desde un punto se ven dos árboles separados por $40$ m. Las distancias del punto a los árboles son $25$ m y $x$ m. ¿Qué valores puede tener $x$?",
          "Si los tres puntos no están alineados: " + R("$15<x<65$") + ".")]
    K.seccion("Problemas con triángulos", S(7), "problema_no_rutinario",
              "Resuelve justificando con la propiedad que usas.", L, cols=1, cols_sol=1, hab="Resolver problemas")

    # ================================================================== Teoría
    f_elem = triangulo(55, 62, ("\\alpha", "\\beta", "\\gamma"), exterior="B", nombre_ext="\\beta'", lados={"AB": "c", "BC": "a", "CA": "b"})
    clas = [triangulo(60, 60, (None, None, None), marcas={"AB": "l1", "BC": "l1", "CA": "l1"}, base=2.4, scale=0.5),
            triangulo(68, 68, (None, None, None), marcas={"BC": "l1", "CA": "l1"}, base=2.0, scale=0.5),
            triangulo(42, 64, (None, None, None), marcas={"AB": "l1", "BC": "l2", "CA": "l3"}, base=2.8, scale=0.5),
            triangulo(90, 37, (None, None, None), recto="A", base=2.6, scale=0.5),
            triangulo(112, 25, ("", None, None), base=2.8, scale=0.5)]
    f_suma = triangulo(55, 60, ("\\alpha", "\\beta", "\\gamma"), paralela=True)
    f_iso = triangulo(65, 65, ("\\alpha", "\\beta", "\\gamma"), marcas={"CA": "l1", "BC": "l1"})
    K.bloque(S(1), "Elementos primarios y notación",
             "Tres puntos $A$, $B$ y $C$ no colineales determinan el \\textbf{triángulo} $\\triangle ABC$. Sus \\textbf{elementos primarios} son los vértices, los lados y los ángulos. Cada lado se nombra con la minúscula del vértice opuesto: $a=\\overline{BC}$, $b=\\overline{CA}$, $c=\\overline{AB}$. El ángulo exterior lo forman un lado y la prolongación del lado contiguo.",
             definicion="P=a+b+c\\qquad s=\\dfrac{a+b+c}{2}",
             ejemplos=[("En el $\\triangle PQR$, ¿cuál es el lado opuesto a $Q$?", "Es el que no toca a $Q$: $\\ro{\\overline{PR}}$, denotado $q$."),
                       ("¿Qué ángulo está comprendido entre $\\overline{PQ}$ y $\\overline{QR}$?", "Se juntan en $Q$: $\\ro{\\angle PQR}$.")],
             observacion=["El lado $a$ es opuesto al ángulo $\\alpha$, y los lados $b$ y $c$ forman el ángulo $\\alpha$."],
             ilustracion=F.fila([f_elem]), n_ej=6, cols=1)
    K.bloque(S(2), "Clasificación según lados y ángulos",
             "Según sus lados, un triángulo es \\textbf{equilátero} (tres lados iguales), \\textbf{isósceles} (al menos dos iguales) o \\textbf{escaleno} (tres distintos). Según sus ángulos es \\textbf{acutángulo} (tres agudos), \\textbf{rectángulo} (un ángulo recto: sus lados son los \\textbf{catetos} y el opuesto, la \\textbf{hipotenusa}) u \\textbf{obtusángulo} (un ángulo obtuso). Para clasificar por ángulos basta mirar el ángulo mayor.",
             ejemplos=[("Ángulos $35^\\circ$, $35^\\circ$ y $110^\\circ$.", "El mayor es obtuso y hay dos ángulos iguales: \\ro{obtusángulo isósceles}."),
                       ("Ángulos $30^\\circ$, $60^\\circ$ y $90^\\circ$.", "Tiene un ángulo recto y tres ángulos distintos: \\ro{rectángulo escaleno}.")],
             recuadro={"titulo": "Todo triángulo tiene dos nombres:", "contenido": "\\text{por sus lados y por sus ángulos}"},
             ilustracion=F.fila(clas), n_ej=6, cols=1)
    K.bloque(S(3), "Ángulos interiores y exteriores del triángulo",
             "Al trazar por $C$ una paralela a $\\overline{AB}$, los ángulos alternos internos muestran que $\\alpha$, $\\gamma$ y $\\beta$ forman un ángulo extendido. Cada ángulo exterior es adyacente a un interior, por lo que mide la suma de los otros dos interiores.",
             definicion="\\alpha+\\beta+\\gamma=180^\\circ\\qquad\\gamma'=\\alpha+\\beta\\qquad\\alpha'+\\beta'+\\gamma'=360^\\circ",
             ejemplos=[("$\\alpha=48^\\circ$ y $\\beta=67^\\circ$.", "$\\gamma=\\ro{65^\\circ}$ y $\\gamma'=48^\\circ+67^\\circ=\\ro{115^\\circ}$."),
                       ("Los ángulos miden $x$, $2x$ y $3x$.", "$6x=180^\\circ$, $x=30^\\circ$: $\\ro{30^\\circ}$, $\\ro{60^\\circ}$ y $\\ro{90^\\circ}$.")],
             importante=["Un triángulo tiene a lo más un ángulo recto u obtuso; en un triángulo rectángulo, los ángulos agudos son complementarios."],
             ilustracion=F.fila([f_suma]), n_ej=5, cols=1)
    K.bloque(S(4), "Triángulo isósceles y equilátero",
             "En un triángulo isósceles, los ángulos opuestos a los lados iguales (\\textbf{ángulos basales}) son iguales, y si un triángulo tiene dos ángulos iguales, es isósceles. Un triángulo es equilátero si y solo si sus tres ángulos miden $60^\\circ$.",
             definicion="\\text{basal}=\\dfrac{180^\\circ-\\gamma}{2}\\quad(\\gamma:\\text{ ángulo del vértice})",
             ejemplos=[("Un ángulo basal mide $38^\\circ$.", "El otro basal mide $38^\\circ$ y el del vértice, $180^\\circ-76^\\circ=\\ro{104^\\circ}$."),
                       ("El ángulo del vértice mide $40^\\circ$.", "Cada basal mide $\\dfrac{140^\\circ}{2}=\\ro{70^\\circ}$.")],
             ilustracion=F.fila([f_iso]), n_ej=5, cols=1)
    K.bloque(S(5), "Desigualdad triangular y relación entre lados y ángulos",
             "El camino más corto entre dos puntos es el segmento que los une: por eso cada lado es menor que la suma de los otros dos. Tres medidas forman un triángulo si y solo si la mayor es menor que la suma de las otras dos. Además, a mayor lado se opone mayor ángulo.",
             definicion="|b-c|<a<b+c\\qquad a>b\\Leftrightarrow\\alpha>\\beta",
             ejemplos=[("¿Existe un triángulo de lados $4$, $7$ y $12$?", "$4+7=11<12$: \\ro{no existe}."),
                       ("Dos lados miden $5$ y $9$. ¿Entre qué valores está el tercero?", "$\\ro{4<x<14}$.")],
             n_ej=6, cols=2)
    K.bloque(S(6), "Congruencia de triángulos",
             "Dos triángulos son \\textbf{congruentes} ($\\triangle ABC\\cong\\triangle DEF$) si sus lados y ángulos correspondientes son iguales; el orden de las letras indica la correspondencia. Basta comprobar un \\textbf{criterio}: LAL (dos lados y el ángulo comprendido), ALA (dos ángulos y el lado comprendido), LLL (los tres lados) o LLA$>$ (dos lados y el ángulo opuesto al mayor).",
             recuadro={"titulo": "Criterios de congruencia:", "contenido": "\\text{LAL}\\qquad\\text{ALA}\\qquad\\text{LLL}\\qquad\\text{LLA}>"},
             ejemplos=[("Si $\\triangle ABC\\cong\\triangle DEF$, ¿qué lado corresponde a $\\overline{AB}$?", "$\\ro{\\overline{DE}}$."),
                       ("Dos triángulos tienen los tres ángulos iguales. ¿Son congruentes?", "\\ro{No necesariamente}: AAA no es criterio.")],
             ilustracion=F.fila([pareja("LAL")]), n_ej=4, cols=1)
    K.bloque(S(7), "Problemas",
             "Para resolver un problema con triángulos: identifica qué relación usar (suma de ángulos, ángulo exterior, isósceles o desigualdad triangular), plantea la ecuación o la desigualdad, resuelve y comprueba.",
             definicion="\\alpha+\\beta+\\gamma=180^\\circ\\qquad c<a+b",
             ejemplos=[("Una cercha isósceles tiene un ángulo superior de $120^\\circ$.", "Cada ángulo de la base mide $\\ro{30^\\circ}$."),
                       ("Varillas de $5$ y $8$ cm y una tercera de largo entero.", "$3<x<13$: \\ro{9 largos} posibles.")],
             n_ej=4, cols=1)

    # ================================================================== Ítems
    s = S
    K.sm(s(1), "B", "En el $\\triangle ABC$, el lado opuesto al vértice $C$ es:", "$\\overline{AB}$",
         [("$\\overline{BC}$", "toma un lado que pasa por $C$"), ("$\\overline{CA}$", "toma un lado que pasa por $C$"), ("$\\gamma$", "confunde lado con ángulo")], hab="Representar")
    K.sm(s(1), "M", "Un triángulo isósceles tiene $34$ cm de perímetro y base de $10$ cm. Cada lado igual mide:", "$12$ cm",
         [("$24$ cm", "no divide por $2$"), ("$8$ cm", "divide $24$ por $3$"), ("$17$ cm", "divide el perímetro por $2$")], hab="Resolver problemas")
    K.vf(s(1), "B", "En el $\\triangle ABC$, el lado $a$ es $\\overline{BC}$.", True, "Cada lado se nombra con la minúscula del vértice opuesto.")
    K.sm(s(2), "B", "Un triángulo de ángulos $25^\\circ$, $38^\\circ$ y $117^\\circ$ es:", "obtusángulo escaleno",
         [("acutángulo escaleno", "no mira el ángulo mayor"), ("obtusángulo isósceles", "cree que tiene dos ángulos iguales"), ("rectángulo escaleno", "confunde obtuso con recto")], hab="Representar")
    K.sm(s(2), "M", "¿Cuál de estos triángulos NO existe?", "rectángulo equilátero",
         [("rectángulo isósceles", "olvida el de $45^\\circ$, $45^\\circ$ y $90^\\circ$"), ("obtusángulo isósceles", "olvida el de $30^\\circ$, $30^\\circ$ y $120^\\circ$"), ("acutángulo escaleno", "cree que los acutángulos son equiláteros")], hab="Argumentar")
    K.vf(s(2), "B", "Todo triángulo equilátero es isósceles.", True, "Tiene al menos dos lados iguales.")
    K.vf(s(2), "M", "En un triángulo rectángulo, la hipotenusa es el lado mayor.", True, "Se opone al ángulo mayor, el recto.")
    K.sm(s(3), "B", "Si $\\alpha=48^\\circ$ y $\\beta=67^\\circ$, entonces $\\gamma$ mide:", "$65^\\circ$",
         [("$115^\\circ$", "calcula el ángulo exterior"), ("$245^\\circ$", "resta de $360^\\circ$"), ("$19^\\circ$", "resta los dos ángulos")], hab="Resolver problemas")
    K.sm(s(3), "M", "Los ángulos exteriores de un triángulo están en la razón $3:4:5$. El menor ángulo interior mide:", "$30^\\circ$",
         [("$90^\\circ$", "da el menor exterior"), ("$45^\\circ$", "reparte $180^\\circ$"), ("$75^\\circ$", "reparte $180^\\circ$ y toma el mayor")], hab="Modelar")
    K.sm(s(3), "A", "Un ángulo exterior mide $132^\\circ$ y los interiores no adyacentes están en la razón $5:6$. El interior adyacente mide:", "$48^\\circ$",
         [("$60^\\circ$", "da el menor no adyacente"), ("$72^\\circ$", "da el mayor no adyacente"), ("$132^\\circ$", "cree que es igual al exterior")], hab="Modelar")
    K.vf(s(3), "B", "Un triángulo puede tener dos ángulos obtusos.", False, "Sumarían más de $180^\\circ$.")
    K.vf(s(3), "M", "Un ángulo exterior de un triángulo puede ser agudo.", True, "Si el interior adyacente es obtuso, el exterior es agudo.")
    K.vf(s(3), "M", "Los ángulos exteriores de un triángulo suman $180^\\circ$.", False, "Suman $360^\\circ$.")
    K.sm(s(4), "B", "En un triángulo isósceles, un ángulo basal mide $38^\\circ$. El ángulo del vértice mide:", "$104^\\circ$",
         [("$38^\\circ$", "cree que los tres son iguales"), ("$71^\\circ$", "toma $38^\\circ$ como ángulo del vértice"), ("$142^\\circ$", "resta un solo basal")], hab="Resolver problemas")
    K.sm(s(4), "M", "En un triángulo isósceles, el ángulo del vértice mide el doble de cada basal. El triángulo es:", "rectángulo",
         [("equilátero", "cree que todos miden $60^\\circ$"), ("obtusángulo", "cree que el doble siempre es obtuso"), ("acutángulo", "no calcula los ángulos")], hab="Modelar")
    K.sm(s(4), "A", "Un triángulo isósceles tiene un ángulo de $70^\\circ$. ¿Cuál par puede corresponder a los otros dos ángulos?", "$55^\\circ$ y $55^\\circ$",
         [("$70^\\circ$ y $70^\\circ$", "suma más de $180^\\circ$"), ("$35^\\circ$ y $75^\\circ$", "no son iguales ni hay otro de $70^\\circ$"), ("$60^\\circ$ y $50^\\circ$", "olvida que debe haber dos ángulos iguales")], hab="Argumentar")
    K.vf(s(4), "B", "Si un triángulo tiene dos ángulos iguales, es isósceles.", True, "Es el recíproco del teorema del isósceles.")
    K.sm(s(5), "B", "¿Con cuál terna de medidas se puede construir un triángulo?", "$5$, $7$ y $9$",
         [("$2$, $6$ y $9$", "no compara con la suma de los menores"), ("$5$, $5$ y $10$", "acepta la igualdad"), ("$4$, $7$ y $12$", "no compara con la suma de los menores")], hab="Argumentar")
    K.sm(s(5), "M", "Dos lados de un triángulo miden $6$ y $10$. El tercero puede medir:", "$12$",
         [("$4$", "acepta la diferencia exacta"), ("$16$", "acepta la suma exacta"), ("$18$", "supera la suma")], hab="Resolver problemas")
    K.sm(s(5), "A", "En un triángulo, $\\alpha=30^\\circ$ y $\\gamma=100^\\circ$. El orden de los lados de menor a mayor es:", "$a<b<c$",
         [("$c<b<a$", "invierte la relación"), ("$a<c<b$", "no calcula $\\beta$"), ("$b<a<c$", "ordena las letras al azar")], hab="Argumentar")
    K.vf(s(5), "B", "Con tres segmentos cualesquiera siempre se forma un triángulo.", False, "La mayor medida debe ser menor que la suma de las otras dos.")
    K.vf(s(5), "M", "En todo triángulo, al mayor ángulo se opone el mayor lado.", True, "Es la relación entre lados y ángulos.")
    K.sm(s(6), "B", "¿Qué criterio de congruencia muestra la figura?\\\\" + F.m(pareja("ALA")), "ALA",
         [("LAL", "confunde lados con ángulos"), ("LLL", "no mira los arcos"), ("AAA", "cree que bastan los ángulos")], hab="Representar")
    K.sm(s(6), "M", "Si $\\triangle ABC\\cong\\triangle DEF$, el ángulo que corresponde a $\\angle B$ es:", "$\\angle E$",
         [("$\\angle D$", "no respeta el orden"), ("$\\angle F$", "no respeta el orden"), ("$\\angle B$", "no cambia de triángulo")], hab="Representar")
    K.vf(s(6), "M", "Dos triángulos con los tres ángulos iguales son congruentes.", False, "Pueden tener distinto tamaño: AAA no es criterio.")
    K.vf(s(6), "A", "Si dos triángulos tienen dos lados iguales y el ángulo opuesto al menor de ellos igual, son congruentes.", False, "LLA solo sirve con el ángulo opuesto al lado mayor.")
    K.sm(s(7), "M", "En un triángulo rectángulo, un ángulo agudo mide el cuádruple del otro. El menor mide:", "$18^\\circ$",
         [("$36^\\circ$", "reparte $180^\\circ$"), ("$22^\\circ 30'$", "divide $90^\\circ$ por $4$"), ("$72^\\circ$", "da el mayor")], hab="Modelar")
    K.sm(s(7), "A", "Con varillas de $5$ y $8$ cm y una tercera de largo entero, ¿cuántos triángulos distintos se pueden armar?", "$9$",
         [("$10$", "incluye el $3$ o el $13$"), ("$11$", "incluye ambos extremos"), ("$13$", "toma la suma como cantidad")], hab="Resolver problemas")
    K.vf(s(7), "B", "En un triángulo rectángulo, los ángulos agudos son complementarios.", True, "Suman $180^\\circ-90^\\circ=90^\\circ$.")
    K.tp(s(2), "B", "Relaciona cada terna de ángulos con la clasificación del triángulo.",
         [("$60^\\circ$, $60^\\circ$, $60^\\circ$", "acutángulo equilátero"), ("$90^\\circ$, $45^\\circ$, $45^\\circ$", "rectángulo isósceles"),
          ("$30^\\circ$, $30^\\circ$, $120^\\circ$", "obtusángulo isósceles"), ("$50^\\circ$, $60^\\circ$, $70^\\circ$", "acutángulo escaleno")], ["rectángulo equilátero"])
    K.tp(s(6), "M", "Relaciona cada criterio con lo que exige.",
         [("LAL", "dos lados y el ángulo comprendido"), ("ALA", "dos ángulos y el lado comprendido"), ("LLL", "los tres lados"),
          ("LLA$>$", "dos lados y el ángulo opuesto al mayor")], ["los tres ángulos"])
    K.tp(s(3), "M", "Relaciona cada dato con el ángulo que falta.",
         [("$\\alpha=50^\\circ$, $\\beta=60^\\circ$: $\\gamma$", "$70^\\circ$"), ("$\\alpha=50^\\circ$, $\\beta=60^\\circ$: $\\gamma'$", "$110^\\circ$"),
          ("$\\alpha'=110^\\circ$, $\\beta=30^\\circ$: $\\gamma$", "$80^\\circ$"), ("$\\gamma'=150^\\circ$, $\\alpha=90^\\circ$: $\\beta$", "$60^\\circ$")], ["$30^\\circ$"])

    ficha = {"numero": 2, "titulo": "Triángulos",
             "oa": {"numero": "10", "texto": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos."},
             "objetivo": "Reconocer los elementos de un triángulo, clasificarlo, aplicar los teoremas de sus ángulos, la desigualdad triangular y los criterios de congruencia.",
             "indicadores": ["Nombran los elementos primarios de un triángulo con la notación correcta.",
                             "Clasifican triángulos según sus lados y según sus ángulos.",
                             "Calculan ángulos interiores y exteriores de un triángulo.",
                             "Usan las propiedades del triángulo isósceles y del equilátero.",
                             "Aplican la desigualdad triangular y la relación entre lados y ángulos.",
                             "Reconocen los criterios de congruencia de triángulos (ampliación)."],
             "definicion": "Un \\textbf{triángulo} es el polígono formado por tres puntos no colineales y los segmentos que los unen.",
             "ejemplo": "Si $\\alpha=48^\\circ$ y $\\beta=67^\\circ$, entonces $\\gamma=65^\\circ$.", "figuras": []}
    K.escribir(ficha)
    F.escribir()
    registrar_catalogo(COD, {"estado": "migrado", "oa_numero": "OA 10",
                             "oa_oficial": "Descubrir relaciones que involucran ángulos exteriores o interiores de diferentes polígonos.",
                             "oa_resumen": "Triángulos: clasificación, ángulos, desigualdad triangular y congruencia (ampliación).",
                             "oa_nota": "Borrador: OA de la ficha del docente; falta contrastarlo con curriculumnacional.cl. La congruencia es ampliación."})


if __name__ == "__main__":
    triangulos()
