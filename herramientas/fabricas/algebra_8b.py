"""Álgebra 8.º básico · Ecuaciones de primer grado (OA 8), Inecuaciones (OA 9), Relaciones y funciones (OA 7) y
Función afín, lineal y constante (OA 10).

Fuente: fichas del docente (Liceo Bicentenario de Temuco). Catálogo = subtemas de la ficha.
Las soluciones se calculan con sympy. Uso (desde la raíz):  python3 herramientas/fabricas/algebra_8b.py"""
import os
import random
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, FR, P, R, registrar, entrada, distintos, TX, SY, x, y, a, b, c, d, m, t  # noqa: E402
from mp import num  # noqa: E402

X = x


def sol_txt(e, v=x):
    s_ = sp.solve(SY(e), v)
    assert len(s_) == 1, (e, s_)
    return s_[0]


# ====================================================================================== ECUACIONES
def ecuaciones():
    cod = "8B-ALG-ECU"
    subs = ["Ecuaciones con coeficientes enteros", "Ecuaciones con paréntesis", "Ecuaciones con coeficientes fraccionarios",
            "Ecuaciones literales y fórmulas", "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/8B/ecuaciones", "Ecuaciones de primer grado", "Ecuaciones de primer grado (OA 8)",
                  "Ecuaciones con coeficientes enteros, fraccionarios y literales, y problemas", "OA 8")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    rr = random.Random(81)

    # 1. coeficientes enteros -------------------------------------------------------
    l1, vistos = [], set()
    while len(l1) < 22:
        aa, x0, bb = rr.choice([2, 3, 4, 5, 6, 7, 8, 9]), rr.randint(-6, 9), rr.randint(-12, 15)
        if bb == 0 or (aa, x0, bb) in vistos:
            continue
        vistos.add((aa, x0, bb))
        e = f"{P(aa * x + bb)}={aa * x0 + bb}"
        l1.append(("B", f"${e}$", f"$x=\\ro{{{x0}}}$"))
    l1 += [("B", "$3x+5=11$", "$x=\\ro{2}$"), ("B", "$2x-7=13$", "$x=\\ro{10}$"), ("B", "$6x-8=22$", "$x=\\ro{5}$"), ("B", "$-x+4=15$", "$x=\\ro{-11}$")]
    while len(l1) < 40:
        aa, cc, x0, bb = rr.randint(2, 9), rr.randint(-5, 9), rr.randint(-7, 8), rr.randint(-15, 15)
        if aa == cc or cc == 0:
            continue
        dd = (aa - cc) * x0 + bb
        l1.append(("M", f"${P(aa * x + bb)}={P(cc * x + dd)}$", f"$x=\\ro{{{x0}}}$"))
    l1 += [("M", "$x+5=2x+17$", "$x=\\ro{-12}$"), ("M", "$5x-9=3x-21$", "$x=\\ro{-6}$")]
    for e in ["7x-3+2x=5x+13-x", "12-4x+x=3x-18+2x", "9x-(4)+x=6x+20"]:
        l1.append(("A", f"${e.replace('(4)', '4')}$", f"$x=\\ro{{{R(sol_txt(e))}}}$"))
    K.seccion("Ecuaciones con coeficientes enteros", S(1), "practica", "Resuelve cada ecuación y comprueba la solución.", l1, hab="Resolver problemas")

    # 2. paréntesis -------------------------------------------------------------------
    par = ["2(x-3)=x-5", "-3(x-8)=2(x+7)", "2(x-3)=-(x-9)", "3(2x-1)-5(x-4)=2(x+7)+x", "-(6-x)-3(2-x)=4(12-x)+x+4",
           "-2(4x+5)-3(8-x)=-3(1+x)+4x", "5(2+x)-2(x+1)=7(x-5)+(4x-9)", "8(x-2)-5(x+1)=-3(x-12)-2(x-13)",
           "-(6x-15)-12(9-5x)=-12(10+3x)+7x", "-10(x-8)-4(3-3x)=5(x-5)-9(2x-3)"]
    l2 = [("M" if i < 3 else "A", f"${TX(e)}$", f"$x=\\ro{{{R(sol_txt(e))}}}$") for i, e in enumerate(par)]
    gen = []
    while len(gen) < 14:
        k1, k2, h1, h2, x0 = rr.choice([2, 3, 4, 5, -2, -3]), rr.choice([2, 3, 4, -2]), rr.randint(-6, 6), rr.randint(-6, 6), rr.randint(-5, 7)
        if 0 in (h1, h2) or k1 == k2:
            continue
        izq = k1 * (x + h1)
        dd = sp.expand(izq.subs(x, x0)) - k2 * (x0 + h2)
        txt = f"{k1}({P(x + h1)})={k2}({P(x + h2)}){'+' if dd >= 0 else ''}{dd}" if dd else f"{k1}({P(x + h1)})={k2}({P(x + h2)})"
        assert sol_txt(txt) == x0
        gen.append(("M", f"${TX(txt)}$", f"$x=\\ro{{{x0}}}$"))
    K.seccion("Ecuaciones con paréntesis", S(2), "practica", "Elimina los paréntesis, reduce y resuelve.", gen + l2, cols=2, cols_sol=2, hab="Resolver problemas")

    # 3. fraccionarias ----------------------------------------------------------------
    fr = ["{4x}/{5}+1=9", "{5x}/{3}-{1}/{6}=0", "{5x}/{7}-{x}/{2}=1", "{1-x}/{2}={1}/{6}", "{x}/{6}-{x}/{5}=3-{x}/{5}",
          "{2}/{9}-{x-2}/{3}=0", "{2x}/{7}-{1}/{3}={3}/{6}", "{3}/{4}-{x}/{6}=1-{x}/{2}", "{x+4}/{5}+{1}/{2}={x}/{4}",
          "{2x-3}/{4}-{x-3}/{8}={1-x}/{2}", "{5x-2}/{2}={4-x}/{3}", "{2(x-3)}/{3}-{x-4}/{6}=x-5",
          "{5(x+4)}/{2}-{1-2x}/{8}={2(3-x)}/{4}-{3x}/{4}", "{1-2x}/{7}-{2x+5}/{3}={1}/{2}-x", "{3(x-5)}/{2}-{5}/{6}={2-3x}/{4}",
          "{2x}/{5}-{x-1}/{4}-{x+1}/{2}={x-1}/{3}", "{3(x-5)}/{5}+{2(1-x)}/{2}={x-4}/{3}"]
    l3 = [("M" if i < 9 else "A", f"${TX(e)}$", f"$x=\\ro{{{R(sol_txt(e))}}}$") for i, e in enumerate(fr)]
    gen3 = []
    for den, x0, h in [(2, 6, 4), (3, 9, -2), (4, -8, 5), (5, 10, -3), (3, -6, 7), (2, -4, 1), (6, 12, -5), (4, 2, 3)]:
        rhs = sp.Rational(x0, den) + h
        rs = str(rhs) if rhs.q == 1 else f"{{{rhs.p}}}/{{{rhs.q}}}"
        e = f"{{x}}/{{{den}}}{'+' if h > 0 else ''}{h}={rs}"
        assert sol_txt(e) == x0
        gen3.append(("B", f"${TX(e)}$", f"$x=\\ro{{{x0}}}$"))
    K.seccion("Ecuaciones con coeficientes fraccionarios", S(3), "practica",
              "Multiplica por el m.c.m. de los denominadores, resuelve y comprueba.", gen3 + l3, cols=2, cols_sol=2, hab="Resolver problemas")

    # 4. literales y fórmulas ---------------------------------------------------------
    lit = [("M", "x+b=2a-c", x), ("M", "x+b=2a-c", a), ("M", "3x-b=2a-3c", b), ("M", "3x-b=2a-3c", c), ("M", "ab-3x=3c-1", x),
           ("M", "ab-3x=3c-1", c), ("A", "4a(x+c)=2-b", a), ("A", "4a(x+c)=2-b", b), ("A", "2(x-b)=3(a-b)", x), ("A", "2(x-b)=3(a-b)", b),
           ("A", "-5(2x-a)=3(2a+5x)-3c", a), ("A", "-5(2x-a)=3(2a+5x)-3c", c), ("A", "{3x-2}/{6}={4a}/{3}-{a+1}/{2}", x),
           ("A", "{3x-2}/{6}={4a}/{3}-{a+1}/{2}", a), ("M", "ax+b=0", x), ("M", "ax+b=0", a)]
    l4 = []
    for d_, e, v in lit:
        s0 = sp.solve(SY(e), v)[0]
        l4.append((d_, f"Despeja ${v}$ en ${TX(e)}$.", f"${v}=\\ro{{{FR(s0)}}}$"))
    form = [("B", "En $F=m\\cdot a$ (segunda ley de Newton), despeja la masa $m$.", "$m=\\ro{\\dfrac{F}{a}}$"),
            ("B", "En $F=m\\cdot a$, despeja la aceleración $a$.", "$a=\\ro{\\dfrac{F}{m}}$"),
            ("B", "En $v=\\dfrac{d}{t}$, despeja la distancia $d$.", "$d=\\ro{v\\cdot t}$"),
            ("M", "En $v=\\dfrac{d}{t}$, despeja el tiempo $t$.", "$t=\\ro{\\dfrac{d}{v}}$"),
            ("M", "En $P=2a+2b$ (perímetro de un rectángulo), despeja $b$.", "$b=\\ro{\\dfrac{P-2a}{2}}$"),
            ("M", "En $A=\\dfrac{b\\cdot h}{2}$ (área de un triángulo), despeja $h$.", "$h=\\ro{\\dfrac{2A}{b}}$"),
            ("A", "En $F=\\dfrac{G\\cdot m_1\\cdot m_2}{r^2}$ (gravitación universal), despeja $m_1$.", "$m_1=\\ro{\\dfrac{F\\cdot r^2}{G\\cdot m_2}}$"),
            ("A", "En $F=\\dfrac{G\\cdot m_1\\cdot m_2}{r^2}$, despeja $G$.", "$G=\\ro{\\dfrac{F\\cdot r^2}{m_1\\cdot m_2}}$"),
            ("A", "En $F=\\dfrac{G\\cdot m_1\\cdot m_2}{r^2}$, despeja $r^2$.", "$r^2=\\ro{\\dfrac{G\\cdot m_1\\cdot m_2}{F}}$"),
            ("A", "En $C=\\dfrac{5}{9}(F-32)$ (grados Celsius y Fahrenheit), despeja $F$.", "$F=\\ro{\\dfrac{9}{5}C+32}$")]
    K.seccion("Ecuaciones literales y fórmulas", S(4), "practica", "Despeja la letra indicada (las demás letras se tratan como constantes).",
              l4 + form, cols=1, cols_sol=2, hab="Representar")

    # 5. problemas --------------------------------------------------------------------
    pr = [("B", "El doble de un número aumentado en $5$ es igual a $35$. ¿Cuál es el número?", "$2x+5=35\\Rightarrow x=\\ro{15}$."),
          ("B", "La suma de tres números consecutivos es $63$. ¿Cuáles son?", "$3x+3=63$: \\ro{$20$, $21$ y $22$}."),
          ("B", "Halla tres números consecutivos cuya suma sea $219$.", "\\ro{$72$, $73$ y $74$}."),
          ("B", "Si al triple de un número se le restan $8$, se obtiene $40$. ¿Cuál es el número?", "$3x-8=40\\Rightarrow x=\\ro{16}$."),
          ("M", "Carmen tiene $16$ años y sus hermanos $2$ y $3$. ¿Cuántos años deben pasar para que el doble de la suma de las edades de los hermanos sea igual a la edad de Carmen?", "$2(5+2t)=16+t\\Rightarrow t=\\ro{2}$ años."),
          ("M", "Hace $5$ años la edad de Ernesto era el triple de la de su primo Juan, que hoy tiene $15$. ¿Cuántos años deben pasar para que Juan tenga la edad actual de Ernesto?", "Ernesto tiene $3\\cdot10+5=35$: faltan $\\ro{20}$ años."),
          ("A", "Ester tiene el triple de dinero que Ana y la mitad que Héctor. Héctor les da $25$ euros a cada una y Ester queda con lo mismo que Héctor. ¿Cuánto tenía cada uno al principio?", "$3a+25=6a-50\\Rightarrow a=25$: Ana \\ro{$25$}, Ester \\ro{$75$} y Héctor \\ro{$150$} euros."),
          ("A", "Marta y Carla tienen $27$ y $11$ años. ¿Cuántos años deben pasar para que una tenga el doble de edad que la otra?", "$27+t=2(11+t)\\Rightarrow t=\\ro{5}$ años."),
          ("M", "El perímetro de un rectángulo es $56$ cm y el largo mide $4$ cm más que el ancho. ¿Cuánto mide cada lado?", "$2x+2(x+4)=56$: \\ro{$12$ y $16$ cm}."),
          ("M", "Un número más su mitad es $45$. ¿Cuál es el número?", "$x+\\dfrac{x}{2}=45\\Rightarrow x=\\ro{30}$."),
          ("M", "Pedro gastó la tercera parte de su dinero y le quedan $\\$12{.}000$. ¿Cuánto tenía?", "$\\dfrac{2}{3}x=12{.}000\\Rightarrow\\ro{\\$18{.}000}$."),
          ("M", "Un taxi cobra $\\$800$ de bajada de bandera y $\\$500$ por km. Si un viaje costó $\\$6{.}300$, ¿cuántos km recorrió?", "$800+500k=6{.}300\\Rightarrow\\ro{11}$ km."),
          ("A", "La suma de dos números es $48$ y uno es el triple del otro disminuido en $4$. ¿Cuáles son?", "$x+(3x-4)=48$: \\ro{$13$ y $35$}."),
          ("A", "Los ángulos de un triángulo miden $x$, $2x$ y $3x-12$ grados. ¿Cuánto mide cada uno?", "$6x-12=180\\Rightarrow x=32$: \\ro{$32^\\circ$, $64^\\circ$ y $84^\\circ$}."),
          ("A", "Un padre tiene $40$ años y su hijo $10$. ¿Hace cuántos años la edad del padre era $7$ veces la del hijo?", "$40-t=7(10-t)\\Rightarrow t=\\ro{5}$ años."),
          ("A", "Entre dos cursos hay $70$ estudiantes. Si $5$ pasan del primero al segundo, ambos quedan iguales. ¿Cuántos tiene cada curso?", "\\ro{$40$ y $30$}.")]
    K.seccion("Problemas con ecuaciones", S(5), "problema_rutinario", "Plantea una ecuación, resuélvela y responde.", pr, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Al resolver $3x+6=0$, Lucas escribió $3x=6$ y $x=2$.", "Al pasar el $6$ cambia de signo: $3x=-6$, \\ro{$x=-2$}."),
           ("M", "Al resolver $-4x=12$, Ana escribió $x=3$.", "Se divide por $-4$: \\ro{$x=-3$}."),
           ("M", "Al resolver $2(x-3)=10$, Pablo escribió $2x-3=10$.", "Se multiplica cada término: $2x-6=10$, \\ro{$x=8$}."),
           ("A", "En la ficha: $18(x-5)+30(1-x)=10(x-4)$ se redujo a $48x-60=10x-40$.", "$18x-30x=-12x$: queda $-12x-60=10x-40$, $-22x=20$, \\ro{$x=-\\dfrac{10}{11}$}."),
           ("A", "Al resolver $\\dfrac{x}{2}+\\dfrac{x}{3}=5$, Sofía multiplicó por $6$ y escribió $3x+2x=5$.", "También se multiplica el lado derecho: $5x=30$, \\ro{$x=6$}."),
           ("A", "Al despejar $a$ en $ax+b=0$, Tomás escribió $x=-\\dfrac{b}{x}$.", "Se despeja $a$, no $x$: \\ro{$a=-\\dfrac{b}{x}$}.")]
    K.seccion("Detecta y corrige el error", S(2), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    # ---------------------------------------------------------------- teoría
    K.bloque(S(1), "Ecuaciones con coeficientes enteros",
             "Una \\textbf{ecuación de primer grado} (o lineal) puede escribirse como $ax+b=0$, con $a\\ne0$. Para resolverla se \\textbf{aísla el término con la variable} sumando o restando el mismo número en ambos lados, y luego se \\textbf{despeja} dividiendo por el coeficiente. Al final se \\textbf{comprueba} reemplazando la solución en la ecuación original.",
             "ax+b=0\\ \\Rightarrow\\ ax=-b\\ \\Rightarrow\\ x=-\\dfrac{b}{a}",
             [("$3x+6=0$", "Restamos $6$: $3x=-6$. Dividimos por $3$: $x=\\ro{-2}$. Comprobación: $3\\cdot(-2)+6=0$ \\checkmark."),
              ("$5x-9=3x-21$", "$5x-3x=-21+9\\Rightarrow2x=-12\\Rightarrow x=\\ro{-6}$.")], n_ej=10)
    K.bloque(S(2), "Ecuaciones con paréntesis",
             "Si la ecuación tiene paréntesis, primero se eliminan multiplicando (propiedad distributiva y regla de los signos), luego se reducen términos semejantes y se resuelve como antes.",
             "", [("$-3(x-8)=2(x+7)$", "$-3x+24=2x+14\\Rightarrow-5x=-10\\Rightarrow x=\\ro{2}$.")], n_ej=8)
    K.bloque(S(3), "Ecuaciones con coeficientes fraccionarios",
             "Para eliminar los denominadores se multiplica \\textbf{toda} la ecuación por el m.c.m. de los denominadores. Queda una ecuación con coeficientes enteros.",
             "", [("$\\dfrac{2}{3}x+\\dfrac{5}{2}=0$", "m.c.m.$(3,2)=6$: $4x+15=0\\Rightarrow x=\\ro{-\\dfrac{15}{4}}$. Comprobación: $\\dfrac{2}{3}\\cdot\\left(-\\dfrac{15}{4}\\right)+\\dfrac{5}{2}=-\\dfrac{5}{2}+\\dfrac{5}{2}=0$ \\checkmark."),
                  ("$\\dfrac{3(x-5)}{5}+\\dfrac{2(1-x)}{2}=\\dfrac{x-4}{3}$", "m.c.m. $30$: $18(x-5)+30(1-x)=10(x-4)$, es decir, $18x-90+30-30x=10x-40$. Queda $-12x-60=10x-40$, $-22x=20$ y $x=\\ro{-\\dfrac{10}{11}}$.")],
             importante=["Al multiplicar por el m.c.m., cada término se multiplica, también los que no tienen denominador."], n_ej=8)
    K.bloque(S(4), "Ecuaciones literales y fórmulas",
             "Una \\textbf{ecuación literal} tiene letras que representan constantes, además de la incógnita. Se resuelve igual que una ecuación numérica: se \\textbf{despeja} la letra pedida y las demás se tratan como números. Así se despejan las fórmulas de las ciencias.",
             "", [("Despeja $a$, $b$ y $x$ en $ax+b=0$.", "$a=\\ro{-\\dfrac{b}{x}}$; $b=\\ro{-ax}$; $x=\\ro{-\\dfrac{b}{a}}$."),
                  ("En $F=m\\cdot a$, despeja $m$.", "$m=\\ro{\\dfrac{F}{a}}$.")], n_ej=8, cols=1)
    K.bloque(S(5), "Resolución de problemas", "",
             problemas=("El doble de un número aumentado en $5$ es igual a $35$. ¿Cuál es el número?",
                        ["Se pide un número: lo llamamos $x$.", "«El doble de un número aumentado en $5$»: $2x+5$; «es igual a $35$»: $=35$.",
                         "$2x+5=35\\Rightarrow2x=30\\Rightarrow x=15$.", "$2\\cdot15+5=35$ \\checkmark. El número es \\ro{$15$}."]), n_ej=6)

    # ---------------------------------------------------------------- ítems
    def sm_ecu(sub, d, e, hab="Resolver problemas", extra=()):
        s0 = sol_txt(e)
        ok = f"${R(s0)}$"
        cands = [(f"${R(-s0)}$", "error de signo al trasponer")] + list(extra) + \
                [(f"${R(s0 + 1)}$", "error al reducir"), (f"${R(s0 * 2)}$", "no divide por el coeficiente"), (f"${R(s0 - 2)}$", "error al reducir términos"),
                 (f"${R(s0 + 3)}$", "error al eliminar paréntesis"), (f"${R(-s0 + 1)}$", "error de signo y de reducción"), (f"${R(3 * s0 + 1)}$", "error al despejar")]
        K.sm(sub, d, f"La solución de ${TX(e)}$ es:", ok, distintos(ok, cands), hab=hab)
    for d_, e, ex in [("B", "3x+5=11", [("$\\dfrac{16}{3}$", "suma $5$ en vez de restar")]), ("B", "2x-7=13", [("$3$", "resta $7$ en vez de sumar")]),
                      ("B", "-x+4=15", [("$11$", "olvida el signo de $-x$")]), ("B", "5x=-20", [("$-15$", "resta $5$")]),
                      ("M", "5x-9=3x-21", [("$-\\dfrac{15}{4}$", "suma $3x$")]), ("M", "x+5=2x+17", [("$12$", "error de signo")]),
                      ("M", "7x-3=4x+9", [("$\\dfrac{6}{11}$", "suma $4x$")]), ("B", "4x-1=19", [("$\\dfrac{9}{2}$", "resta $1$")]),
                      ("B", "x+12=5", [("$17$", "suma $12$")]), ("M", "9-2x=x+3", [("$-2$", "error de signo")]), ("B", "6x+2=-10", [("$-\\dfrac{4}{3}$", "resta mal")])]:
        sm_ecu(S(1), d_, e, extra=ex)
    for d_, e in [("M", "2(x-3)=x-5"), ("M", "-3(x-8)=2(x+7)"), ("M", "2(x-3)=-(x-9)"), ("A", "3(2x-1)-5(x-4)=2(x+7)+x"), ("A", "8(x-2)-5(x+1)=-3(x-12)-2(x-13)"),
                  ("A", "-2(4x+5)-3(8-x)=-3(1+x)+4x")]:
        sm_ecu(S(2), d_, e)
    for d_, e in [("B", "{x}/{3}=4"), ("M", "{4x}/{5}+1=9"), ("M", "{1-x}/{2}={1}/{6}"), ("M", "{x}/{2}+{x}/{3}=5"), ("A", "{5x-2}/{2}={4-x}/{3}"),
                  ("A", "{3(x-5)}/{5}+{2(1-x)}/{2}={x-4}/{3}")]:
        sm_ecu(S(3), d_, e)
    lits = [("B", "En $F=m\\cdot a$, al despejar $a$ se obtiene:", "$a=\\dfrac{F}{m}$", [("$a=F\\cdot m$", "multiplica en vez de dividir"), ("$a=\\dfrac{m}{F}$", "invierte"), ("$a=F-m$", "resta")]),
            ("M", "En $ax+b=0$, al despejar $x$ se obtiene:", "$x=-\\dfrac{b}{a}$", [("$x=\\dfrac{b}{a}$", "olvida el signo"), ("$x=-\\dfrac{a}{b}$", "invierte"), ("$x=-b-a$", "resta $a$")]),
            ("M", "En $x+b=2a-c$, al despejar $a$ se obtiene:", "$a=\\dfrac{x+b+c}{2}$", [("$a=\\dfrac{x+b-c}{2}$", "error de signo en $c$"), ("$a=2(x+b+c)$", "multiplica por $2$"), ("$a=x+b+c-2$", "resta $2$")]),
            ("M", "En $v=\\dfrac{d}{t}$, al despejar $t$ se obtiene:", "$t=\\dfrac{d}{v}$", [("$t=d\\cdot v$", "multiplica"), ("$t=\\dfrac{v}{d}$", "invierte"), ("$t=d-v$", "resta")]),
            ("A", "En $C=\\dfrac{5}{9}(F-32)$, al despejar $F$ se obtiene:", "$F=\\dfrac{9}{5}C+32$", [("$F=\\dfrac{5}{9}C+32$", "no invierte la fracción"), ("$F=\\dfrac{9}{5}C-32$", "error de signo"), ("$F=\\dfrac{9}{5}(C+32)$", "suma $32$ antes de multiplicar")]),
            ("A", "En $P=2a+2b$, al despejar $b$ se obtiene:", "$b=\\dfrac{P-2a}{2}$", [("$b=\\dfrac{P}{2}-2a$", "divide solo $P$"), ("$b=P-a$", "simplifica mal"), ("$b=\\dfrac{P+2a}{2}$", "error de signo")])]
    for d_, e, ok, ds in lits:
        K.sm(S(4), d_, e, ok, ds, hab="Representar")
    pr_ = [("B", "El doble de un número aumentado en $5$ es $35$. El número es:", "$15$", [("$20$", "suma $5$"), ("$17{,}5$", "olvida el $5$"), ("$60$", "multiplica")]),
           ("M", "La suma de tres números consecutivos es $63$. El mayor es:", "$22$", [("$21$", "da el del medio"), ("$20$", "da el menor"), ("$23$", "suma uno de más")]),
           ("M", "Un número más su mitad es $45$. El número es:", "$30$", [("$22{,}5$", "divide por $2$"), ("$90$", "multiplica por $2$"), ("$15$", "divide por $3$")]),
           ("M", "Un taxi cobra $\\$800$ fijos y $\\$500$ por km. Un viaje de $\\$6{.}300$ fue de:", "$11$ km", [("$12{,}6$ km", "olvida el cobro fijo"), ("$14{,}2$ km", "suma el cobro fijo"), ("$5{.}500$ km", "no divide")]),
           ("A", "Marta y Carla tienen $27$ y $11$ años. Una tendrá el doble de la otra dentro de:", "$5$ años", [("$16$ años", "resta las edades"), ("$2$ años", "error al plantear"), ("$8$ años", "divide la diferencia por $2$")]),
           ("A", "Los ángulos de un triángulo miden $x$, $2x$ y $3x-12$ grados. El mayor mide:", "$84^\\circ$", [("$96^\\circ$", "usa $3x$"), ("$64^\\circ$", "da el del medio"), ("$32^\\circ$", "da $x$")]),
           ("A", "Ester tiene el triple que Ana y la mitad que Héctor; Héctor da $25$ euros a cada una y Ester queda igual que Héctor. Héctor tenía:", "$150$ euros", [("$75$ euros", "da lo de Ester"), ("$25$ euros", "da lo de Ana"), ("$100$ euros", "resta $50$")])]
    for d_, e, ok, ds in pr_:
        K.sm(S(5), d_, e, ok, ds, hab="Modelar")
    vf = [(S(1), "B", "$x=4$ es solución de $3x-2=10$.", True, "$3\\cdot4-2=10$."),
          (S(1), "B", "Si $-2x=8$, entonces $x=4$.", False, "$x=-4$."),
          (S(1), "M", "La ecuación $2x+3=2x+5$ no tiene solución.", True, "Se obtiene $3=5$."),
          (S(1), "M", "La ecuación $3(x+1)=3x+3$ tiene infinitas soluciones.", True, "Ambos lados son iguales para todo $x$."),
          (S(2), "B", "$-(x-4)=-x+4$.", True, "El menos cambia todos los signos."),
          (S(2), "M", "La solución de $2(x-3)=x-5$ es $x=1$.", True, "$2x-6=x-5$."),
          (S(2), "A", "La solución de $3(2x-1)-5(x-4)=2(x+7)+x$ es $x=1$.", False, "Es $x=\\dfrac{3}{2}$."),
          (S(3), "B", "Para resolver $\\dfrac{x}{2}+\\dfrac{x}{3}=5$ conviene multiplicar por $6$.", True, "Es el m.c.m. de $2$ y $3$."),
          (S(3), "M", "Al multiplicar $\\dfrac{x}{4}+1=3$ por $4$ se obtiene $x+1=12$.", False, "Se obtiene $x+4=12$."),
          (S(3), "A", "La solución de $\\dfrac{3(x-5)}{5}+\\dfrac{2(1-x)}{2}=\\dfrac{x-4}{3}$ es $x=\\dfrac{10}{17}$.", False, "Es $x=-\\dfrac{10}{11}$."),
          (S(4), "M", "Al despejar $t$ en $d=v\\cdot t$ se obtiene $t=\\dfrac{d}{v}$.", True, "Se divide por $v$."),
          (S(4), "M", "Al despejar $b$ en $ax+b=0$ se obtiene $b=ax$.", False, "$b=-ax$."),
          (S(4), "A", "En $F=\\dfrac{Gm_1m_2}{r^2}$, $m_1=\\dfrac{Fr^2}{Gm_2}$.", True, "Se multiplica por $r^2$ y se divide por $Gm_2$."),
          (S(5), "B", "Tres números consecutivos se pueden escribir $x$, $x+1$ y $x+2$.", True, "Cada uno es el sucesor del anterior."),
          (S(5), "M", "Si el doble de un número disminuido en $3$ es $11$, el número es $4$.", False, "$2x-3=11\\Rightarrow x=7$."),
          (S(5), "A", "En dos años más, la edad de una persona de $x$ años se escribe $2x$.", False, "Se escribe $x+2$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(1), "B", "Relaciona cada ecuación con su solución.", [("$x+7=3$", "$-4$"), ("$2x=10$", "$5$"), ("$3x-1=8$", "$3$"), ("$-x=1$", "$-1$")], ["$4$"])
    K.tp(S(3), "M", "Relaciona cada ecuación con el número por el que conviene multiplicarla.",
         [("$\\dfrac{x}{2}+\\dfrac{x}{3}=1$", "$6$"), ("$\\dfrac{x}{4}-\\dfrac{1}{6}=2$", "$12$"), ("$\\dfrac{x}{5}=\\dfrac{3}{10}$", "$10$"), ("$\\dfrac{2x}{9}-\\dfrac{1}{3}=0$", "$9$")], ["$15$"])
    K.tp(S(4), "M", "Relaciona cada fórmula con el despeje de la letra indicada.",
         [("$F=ma$; $m$", "$\\dfrac{F}{a}$"), ("$d=vt$; $v$", "$\\dfrac{d}{t}$"), ("$A=\\dfrac{bh}{2}$; $h$", "$\\dfrac{2A}{b}$"), ("$P=4\\ell$; $\\ell$", "$\\dfrac{P}{4}$")], ["$\\dfrac{A}{2b}$"])
    K.tp(S(5), "M", "Relaciona cada enunciado con su ecuación.",
         [("El doble de un número es $10$", "$2x=10$"), ("Un número aumentado en $2$ es $10$", "$x+2=10$"),
          ("La mitad de un número es $10$", "$\\dfrac{x}{2}=10$"), ("El sucesor de un número es $10$", "$x+1=10$")], ["$x^2=10$"])

    ficha = {"numero": 1, "titulo": "Ecuaciones de primer grado",
             "oa": {"numero": "8", "texto": "Modelar situaciones de la vida diaria y de otras asignaturas, usando ecuaciones lineales de la forma $ax=b$; $\\dfrac{x}{a}=b$, $a\\ne0$; $ax+b=c$; $\\dfrac{x}{a}+b=c$; $ax=b+cx$; $a(x+b)=c$; $ax+b=cx+d$ ($a,b,c,d,e\\in\\mathbb{Q}$)."},
             "objetivo": "Resolver ecuaciones de primer grado con coeficientes enteros, fraccionarios y literales, aplicando las propiedades de la igualdad, y usarlas para resolver problemas.",
             "indicadores": ["Resuelven ecuaciones de primer grado con coeficientes enteros y comprueban la solución.",
                             "Resuelven ecuaciones con paréntesis.", "Resuelven ecuaciones con coeficientes fraccionarios usando el m.c.m.",
                             "Despejan una letra en ecuaciones literales y fórmulas.", "Resuelven problemas planteando ecuaciones."],
             "definicion": "Una \\textbf{ecuación de primer grado} es una igualdad que puede escribirse como $ax+b=0$, con $a\\ne0$; su solución es $x=-\\dfrac{b}{a}$.",
             "ejemplo": "$3x+6=0\\Rightarrow x=-2$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "8B", "ecuaciones_e_inecuaciones_lineales", "P", "Ecuaciones de primer grado", "OA 8",
                      "Modelar situaciones de la vida diaria y de otras asignaturas, usando ecuaciones lineales de la forma: ax = b; x/a = b, a ≠ 0; ax + b = c; x/a + b = c; ax = b + cx; a(x + b) = c; ax + b = cx + d (a, b, c, d, e ∈ ℚ).",
                      "Ecuaciones de primer grado y problemas.", K.carpeta, subs))


if __name__ == "__main__":
    ecuaciones()
