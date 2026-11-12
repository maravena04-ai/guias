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



# ====================================================================================== INECUACIONES
OPS = ["<=", ">=", "<", ">"]
TEXOP = {"<=": "\\le ", ">=": "\\ge ", "<": "<", ">": ">"}


def ineq(txt):
    """'3x-4<=9' -> (latex, solución en notación de desigualdad, intervalo)."""
    op = next(o for o in OPS if o in txt)
    l_, r_ = txt.split(op)
    e = sp.expand(SY(l_ + "=" + r_))
    k_ = e.coeff(x)
    r0 = sp.solve(e, x)[0]
    if k_ < 0:
        op = {"<=": ">=", ">=": "<=", "<": ">", ">": "<"}[op]
    lat = TX(l_) + TEXOP[next(o for o in OPS if o in txt)] + TX(r_)
    des = f"x{TEXOP[op]}{R(r0)}"
    if op in ("<", "<="):
        iv = f"\\left]-\\infty,\\,{R(r0)}\\right{'[' if op == '<' else ']'}"
    else:
        iv = f"\\left{'[' if op == '>=' else ']'}{R(r0)},\\,+\\infty\\right["
    return lat, des, iv, r0, op


def inecuaciones():
    cod = "8B-ALG-INEC"
    subs = ["Desigualdades y sus propiedades", "Intervalos y representación", "Inecuaciones con coeficientes enteros",
            "Inecuaciones con coeficientes fraccionarios", "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/8B/inecuaciones", "Inecuaciones lineales", "Inecuaciones lineales (OA 9)",
                  "Desigualdades, intervalos e inecuaciones de primer grado con coeficientes enteros y fraccionarios", "OA 9")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    rr = random.Random(91)

    # 1. propiedades --------------------------------------------------------------
    l1 = []
    for a1, b1, op_, c1 in [(3, 7, "suma $4$", None), (-2, 5, "resta $6$", None), (4, 9, "multiplica por $3$", None), (4, 9, "multiplica por $-2$", None),
                            (-6, 12, "divide por $3$", None), (-6, 12, "divide por $-3$", None), (5, -1, "multiplica por $-1$", None), (-8, -2, "divide por $-2$", None)]:
        oper = op_.split("$")[1]
        f_ = {"suma": lambda v: v + int(oper), "resta": lambda v: v - int(oper), "multiplica": lambda v: v * int(oper), "divide": lambda v: sp.Rational(v, int(oper))}[op_.split()[0]]
        na, nb = f_(a1), f_(b1)
        rel = "<" if na < nb else ">"
        l1.append(("B", f"Se sabe que ${a1}<{b1}$. Si a ambos lados se le {op_.replace('suma', 'suma').replace('resta', 'resta')}, ¿qué desigualdad se obtiene?",
                   f"$\\ro{{{R(na)}{rel}{R(nb)}}}$" + (" (el signo se invierte)." if rel == ">" else ".")))
    l1 += [("M", "Si $a<b$ y $c<0$, ¿qué relación hay entre $ac$ y $bc$?", "$\\ro{ac>bc}$: al multiplicar por un negativo se invierte."),
           ("M", "Si $a<b$ y $b<c$, ¿qué se puede concluir?", "$\\ro{a<c}$ (propiedad transitiva)."),
           ("M", "Si $x>5$, ¿qué se puede decir de $-x$?", "$\\ro{-x<-5}$."),
           ("M", "Si $x<3$, ¿qué se puede decir de $2x-1$?", "$\\ro{2x-1<5}$."),
           ("M", "Si $-2\\le x\\le4$, ¿entre qué valores está $3x$?", "$\\ro{-6\\le3x\\le12}$."),
           ("A", "Si $0<x<1$, ¿es cierto que $x^2<x$? Justifica.", "\\ro{Sí}: al multiplicar $x<1$ por $x>0$ se obtiene $x^2<x$."),
           ("A", "Si $0<x<1$, ¿es cierto que $\\dfrac{1}{x}>1$? Justifica.", "\\ro{Sí}: al dividir $x<1$ por $x>0$ se obtiene $1<\\dfrac{1}{x}$."),
           ("A", "Si $-3<x<-1$, ¿entre qué valores está $-2x+1$?", "$\\ro{3<-2x+1<7}$.")]
    K.seccion("Propiedades de las desigualdades", S(1), "practica", "Aplica las propiedades de las desigualdades.", l1, cols=1, cols_sol=2, hab="Argumentar")

    # 2. intervalos -----------------------------------------------------------------
    l2 = []
    for des, iv in [("x<3", "\\left]-\\infty,3\\right["), ("x\\ge-2", "\\left[-2,+\\infty\\right["), ("x\\le5", "\\left]-\\infty,5\\right]"),
                    ("x>0", "\\left]0,+\\infty\\right["), ("-1<x<4", "\\left]-1,4\\right["), ("2\\le x\\le7", "\\left[2,7\\right]"),
                    ("-3<x\\le1", "\\left]-3,1\\right]"), ("0\\le x<6", "\\left[0,6\\right[")]:
        l2.append(("B", f"Escribe como intervalo: ${des}$.", f"$\\ro{{{iv}}}$"))
    for iv, des in [("\\left]-\\infty,-4\\right]", "x\\le-4"), ("\\left]2,+\\infty\\right[", "x>2"), ("\\left[-5,5\\right[", "-5\\le x<5"),
                    ("\\left]\\dfrac{1}{2},3\\right]", "\\dfrac{1}{2}<x\\le3"), ("\\left]-\\infty,0\\right[", "x<0"), ("\\left[-\\dfrac{3}{4},+\\infty\\right[", "x\\ge-\\dfrac{3}{4}")]:
        l2.append(("M", f"Escribe como desigualdad: ${iv}$.", f"$\\ro{{{des}}}$"))
    l2 += [("M", "Escribe como intervalo el conjunto $\\{x\\in\\mathbb{Q}\\mid x>-1\\}$ e indica si el $-1$ pertenece.", "$\\ro{\\left]-1,+\\infty\\right[}$; el $-1$ \\ro{no} pertenece (círculo abierto)."),
           ("M", "¿Cuántos números enteros hay en $\\left[-2,3\\right[$?", "$-2,-1,0,1,2$: \\ro{$5$}."),
           ("A", "Escribe como intervalo los números que están a $3$ o más unidades y a $5$ o menos unidades del $7$.", "\\ro{$\\left[2,4\\right]$ y $\\left[10,12\\right]$}."),
           ("A", "Escribe como intervalo la intersección de $x>-2$ y $x\\le3$.", "$\\ro{\\left]-2,3\\right]}$.")]
    K.seccion("Intervalos", S(2), "representacion", "Cambia de una notación a otra.", l2, cols=2, cols_sol=2, hab="Representar")

    # 3. enteras --------------------------------------------------------------------
    l3, vis = [], set()
    while len(l3) < 38:
        aa, bb, op = rr.choice([2, 3, 4, 5, 6, -2, -3, -4, -5]), rr.randint(-10, 12), rr.choice(OPS)
        x0 = rr.randint(-5, 7)
        if bb == 0 or (aa, bb, op) in vis:
            continue
        vis.add((aa, bb, op))
        txt = f"{P(aa * x + bb)}{op}{aa * x0 + bb}"
        lat, des, iv, r0, op2 = ineq(txt)
        l3.append(("B" if aa > 0 else "M", f"${lat}$", f"$\\ro{{{des}}}$, es decir, ${iv}$" + (" (se invierte el signo)." if aa < 0 else ".")))
    for txt, dd in [("3x-4<=9", "B"), ("5-(x-4)<=x+3", "M"), ("5(x-4)-4(3-x)>x+2(x-6)", "A"), ("7(3x+5)-4(3-2x)<3x-2(3x-5)", "A"),
                    ("4(1-x)+x-3(x-4)<=2x+7", "A"), ("2(x+1)>=3(x-2)", "M"), ("6x-(2x+5)<3(x+1)", "M"), ("-2(x-3)+5>4x-1", "M")]:
        lat, des, iv, r0, op2 = ineq(txt)
        l3.append((dd, f"${lat.replace('*', '')}$", f"$\\ro{{{des}}}$, es decir, ${iv}$."))
    K.seccion("Inecuaciones con coeficientes enteros", S(3), "practica", "Resuelve cada inecuación y escribe la solución como intervalo.", l3, cols=2, cols_sol=1, hab="Resolver problemas")

    # 4. fraccionarias -------------------------------------------------------------
    l4 = []
    for txt, dd in [("{x}/{3}<=4", "B"), ("{x}/{2}>-3", "B"), ("{x}/{5}+1<3", "B"), ("{2x}/{3}>=6", "B"), ("{x}/{4}+{1}/{2}<={x}/{2}", "M"),
                    ("{x+4}/{3}-1<={x-2}/{4}", "M"), ("{2x-1}/{7}+{x-3}/{14}<={x+1}/{21}-1", "A"), ("{2}/{3}x+{5}/{2}<=0", "M"),
                    ("{3(x-5)}/{5}+{2(1-x)}/{2}>{x-4}/{3}", "A"), ("{x}/{6}-{x}/{4}>1", "M"), ("{1-x}/{2}<{1}/{3}", "M"),
                    ("{3x+1}/{4}-{x}/{2}>={x-1}/{3}", "A"), ("{-x}/{5}+2>0", "M"), ("{5x-2}/{2}<{4-x}/{3}", "A"),
                    ("{x}/{3}-{2x}/{9}<=-1", "M"), ("{2(x+1)}/{3}-{x}/{6}>={1}/{2}", "A"), ("{x-1}/{2}-{x+1}/{3}<1", "M"), ("{3}/{4}x-2>{x}/{2}", "M")]:
        lat, des, iv, r0, op2 = ineq(txt)
        l4.append((dd, f"${lat}$", f"$\\ro{{{des}}}$, es decir, ${iv}$."))
    for den, h, rhs, op in [(2, 3, 7, "<"), (3, -1, 4, ">="), (4, 2, -1, "<="), (5, -3, 2, ">"), (2, -5, -2, ">="), (3, 4, 10, "<"),
                            (6, 1, 3, "<="), (4, -2, 0, ">"), (5, 1, -3, "<"), (2, 7, 9, ">=")]:
        lat, des, iv, r0, op2 = ineq(f"{{x}}/{{{den}}}{'+' if h > 0 else ''}{h}{op}{rhs}")
        l4.append(("B", f"${lat}$", f"$\\ro{{{des}}}$, es decir, ${iv}$."))
    K.seccion("Inecuaciones con coeficientes fraccionarios", S(4), "practica", "Multiplica por el m.c.m. de los denominadores (positivo), resuelve y escribe la solución como intervalo.", l4, cols=2, cols_sol=1, hab="Resolver problemas")

    # 5. problemas -------------------------------------------------------------------
    pr = [("M", "A Juan le pagan $\\$12{.}000$ por hora y necesita ganar al menos $\\$180{.}000$ a la semana. ¿Cuántas horas debe trabajar como mínimo?", "$12{.}000h\\ge180{.}000\\Rightarrow h\\ge15$: \\ro{$15$ horas}."),
          ("M", "Una fábrica tiene un costo fijo de $\\$500{.}000$ y $\\$25{.}000$ por bicicleta. Si no quiere gastar más de $\\$1{.}000{.}000$, ¿cuántas bicicletas puede producir como máximo?", "$500{.}000+25{.}000b\\le1{.}000{.}000\\Rightarrow b\\le20$: \\ro{$20$}."),
          ("M", "Con un $10\\%$ de descuento, el precio final no debe superar $\\$45{.}000$. ¿Cuál es el precio original máximo?", "$0{,}9x\\le45{.}000\\Rightarrow\\ro{\\$50{.}000}$."),
          ("M", "María tiene $\\$200{.}000$, gasta $\\$80{.}000$ en comida y cada bebida cuesta $\\$5{.}000$. ¿Cuántas bebidas puede comprar como máximo?", "$80{.}000+5{.}000b\\le200{.}000\\Rightarrow\\ro{24}$."),
          ("B", "Cada cuaderno cuesta $\\$2{.}500$ y Pedro tiene a lo más $\\$20{.}000$. ¿Cuántos cuadernos puede comprar como máximo?", "$2{.}500c\\le20{.}000\\Rightarrow\\ro{8}$."),
          ("A", "Laura quiere juntar $\\$450{.}000$ en $8$ meses y ya tiene $\\$120{.}000$. ¿Cuánto debe ahorrar como mínimo cada mes?", "$120{.}000+8x\\ge450{.}000\\Rightarrow x\\ge\\ro{\\$41{.}250}$."),
          ("A", "Marta quiere pagar un curso de $\\$300{.}000$; tiene $\\$50{.}000$ y ahorrará $x$ cada mes durante $6$ meses. ¿Cuál es el ahorro mensual mínimo?", "$50{.}000+6x\\ge300{.}000\\Rightarrow x\\ge41{.}666{,}\\overline{6}$: \\ro{unos $\\$41{.}667$}."),
          ("A", "Si el cuádruple de un número no es mayor o igual que el triple del número más $4$, ¿cuántos números naturales cumplen la condición?", "$4x<3x+4\\Rightarrow x<4$: \\ro{$1$, $2$ y $3$} (tres números)."),
          ("M", "Un rectángulo tiene $8$ cm de ancho. ¿Cuánto puede medir el largo para que el perímetro sea menor que $50$ cm?", "$16+2\\ell<50\\Rightarrow\\ro{\\ell<17}$ cm."),
          ("M", "Un plan de celular cuesta $\\$9{.}000$ más $\\$40$ por minuto. ¿Cuántos minutos se pueden usar para no pagar más de $\\$15{.}000$?", "$9{.}000+40m\\le15{.}000\\Rightarrow\\ro{m\\le150}$."),
          ("A", "Una empresa de arriendo cobra $\\$20{.}000$ más $\\$150$ por km; otra, $\\$300$ por km. ¿Desde cuántos km conviene la primera?", "$20{.}000+150k<300k\\Rightarrow\\ro{k>133{,}3}$: desde $134$ km."),
          ("A", "La nota final es el promedio de tres notas. Si tienes $4{,}5$ y $5{,}2$, ¿qué nota necesitas como mínimo para aprobar con $4{,}0$?", "$\\dfrac{9{,}7+n}{3}\\ge4\\Rightarrow\\ro{n\\ge2{,}3}$.")]
    K.seccion("Problemas con inecuaciones", S(5), "problema_rutinario", "Plantea una inecuación, resuélvela y responde.", pr, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Al resolver $-3x<12$, Camila escribió $x<-4$.", "Al dividir por $-3$ se invierte el signo: \\ro{$x>-4$}."),
           ("M", "Diego escribió que $x\\le5$ es el intervalo $\\left]-\\infty,5\\right[$.", "El $5$ pertenece: \\ro{$\\left]-\\infty,5\\right]$}."),
           ("A", "En la ficha, $a\\le x<b$ aparece como $\\left]a,b\\right]$.", "Se incluye $a$ y no $b$: \\ro{$\\left[a,b\\right[$}."),
           ("A", "En la ficha, $38x>20$ se resolvió como $x>\\dfrac{10}{17}$.", "$\\dfrac{20}{38}=\\dfrac{10}{19}$; además, el paso anterior tenía un error: la solución correcta de la inecuación del ejemplo es \\ro{$x<-\\dfrac{10}{11}$}.")]
    K.seccion("Detecta y corrige el error", S(3), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    # ---------------------------------------------------------------- teoría
    K.bloque(S(1), "Desigualdades y sus propiedades",
             "Una \\textbf{desigualdad} relaciona dos expresiones que no son iguales: $a<b$ ($a$ es menor que $b$), $a>b$, $a\\le b$ ($a$ es menor o igual que $b$) o $a\\ge b$. Las dos primeras son \\textbf{estrictas}. Propiedades: sumar o restar un número a ambos lados no cambia la desigualdad; multiplicar o dividir por un número \\textbf{positivo} tampoco; multiplicar o dividir por un número \\textbf{negativo} la \\textbf{invierte}. Además, si $a<b$ y $b<c$, entonces $a<c$ (transitividad).",
             "a<b\\ \\text{y}\\ c<0\\ \\Rightarrow\\ ac>bc",
             [("$3<7$. Multiplica por $-2$.", "$-6>-14$: el signo \\ro{se invierte}.")],
             importante=["Al multiplicar o dividir por un número negativo, se invierte el signo de la desigualdad."], n_ej=8, cols=1)
    K.bloque(S(2), "Intervalos",
             "La solución de una inecuación es un conjunto de números que se escribe como desigualdad, como \\textbf{intervalo} o en la recta numérica. El corchete hacia adentro $[\\,$ incluye el extremo (círculo cerrado); hacia afuera $]\\,$ lo excluye (círculo abierto). En $\\pm\\infty$ el corchete va siempre abierto.",
             "x<a:\\ \\left]-\\infty,a\\right[;\\quad x\\ge a:\\ \\left[a,+\\infty\\right[;\\quad a\\le x<b:\\ \\left[a,b\\right[",
             [("$-1<x\\le4$", "$\\ro{\\left]-1,4\\right]}$: abierto en $-1$ y cerrado en $4$."),
              ("$\\{x\\in\\mathbb{Q}\\mid x>2\\}$", "$\\ro{\\left]2,+\\infty\\right[}$.")], n_ej=8)
    K.bloque(S(3), "Inecuaciones con coeficientes enteros",
             "Una \\textbf{inecuación} se resuelve como una ecuación: se eliminan paréntesis, se reducen términos y se aísla la variable. La única diferencia es que \\textbf{al multiplicar o dividir por un negativo se invierte el signo}. La solución es un intervalo.",
             "", [("$2x+3<7$", "$2x<4\\Rightarrow x<2$: $\\ro{\\left]-\\infty,2\\right[}$."),
                  ("$5-(x-4)\\le x+3$", "$9-x\\le x+3\\Rightarrow-2x\\le-6\\Rightarrow x\\ge3$: $\\ro{\\left[3,+\\infty\\right[}$.")], n_ej=8)
    K.bloque(S(4), "Inecuaciones con coeficientes fraccionarios",
             "Se multiplica toda la inecuación por el m.c.m. de los denominadores (un número positivo, así que el signo no cambia) y se resuelve como antes.",
             "", [("$\\dfrac{2}{3}x+\\dfrac{5}{2}\\le0$", "Por $6$: $4x+15\\le0\\Rightarrow x\\le-\\dfrac{15}{4}$: $\\ro{\\left]-\\infty,-\\dfrac{15}{4}\\right]}$."),
                  ("$\\dfrac{3(x-5)}{5}+\\dfrac{2(1-x)}{2}>\\dfrac{x-4}{3}$", "Por $30$: $-12x-60>10x-40\\Rightarrow-22x>20\\Rightarrow x<-\\dfrac{10}{11}$ (se invierte): $\\ro{\\left]-\\infty,-\\dfrac{10}{11}\\right[}$.")], n_ej=8)
    K.bloque(S(5), "Resolución de problemas", "",
             problemas=("Cada cuaderno cuesta $\\$2{.}500$ y Pedro tiene a lo más $\\$20{.}000$. ¿Cuántos cuadernos puede comprar?",
                        ["Se pide el número máximo de cuadernos $c$.", "Precio $\\$2{.}500$; «a lo más $\\$20{.}000$» significa $\\le20{.}000$.",
                         "$2{.}500c\\le20{.}000\\Rightarrow c\\le8$.", "$8\\cdot2{.}500=20{.}000$ \\checkmark. Puede comprar \\ro{$8$ cuadernos} como máximo."]), n_ej=6)

    # ---------------------------------------------------------------- ítems
    def sm_in(sub, d_, txt, h="Resolver problemas"):
        lat, des, iv, r0, op2 = ineq(txt)
        ok = f"${iv}$"
        inv = {"<": ">", ">": "<", "<=": ">=", ">=": "<="}[op2]
        def ivf(r_, o_):
            return f"$\\left]-\\infty,\\,{R(r_)}\\right{'[' if o_ == '<' else ']'}$" if o_ in ("<", "<=") else f"$\\left{'[' if o_ == '>=' else ']'}{R(r_)},\\,+\\infty\\right[$"
        cands = [(ivf(r0, inv), "no invierte el signo (o lo invierte sin razón)"), (ivf(-r0, op2), "error de signo al despejar"),
                 (ivf(r0, {"<": "<=", "<=": "<", ">": ">=", ">=": ">"}[op2]), "confunde intervalo abierto y cerrado"), (ivf(r0 + 1, op2), "error al reducir")]
        K.sm(sub, d_, f"La solución de ${lat}$ es:", ok, distintos(ok, cands), hab=h)
    for d_, txt in [("B", "3x-4<=9"), ("B", "2x+3<7"), ("B", "x+5>2"), ("M", "-3x<12"), ("M", "5-(x-4)<=x+3"), ("M", "-2x+1>=7"), ("A", "5(x-4)-4(3-x)>x+2(x-6)"), ("A", "4(1-x)+x-3(x-4)<=2x+7")]:
        sm_in(S(3), d_, txt)
    for d_, txt in [("B", "{x}/{3}<=4"), ("M", "{x}/{4}+{1}/{2}<={x}/{2}"), ("M", "{2}/{3}x+{5}/{2}<=0"), ("A", "{x+4}/{3}-1<={x-2}/{4}"), ("A", "{3(x-5)}/{5}+{2(1-x)}/{2}>{x-4}/{3}")]:
        sm_in(S(4), d_, txt)
    prop = [("B", "Si $a<b$, entonces $a+5$ y $b+5$ cumplen:", "$a+5<b+5$", [("$a+5>b+5$", "invierte sin razón"), ("$a+5=b+5$", "iguala"), ("No se puede saber", "desconoce la propiedad")], "Argumentar"),
            ("B", "Si $a<b$ y $c<0$, entonces:", "$ac>bc$", [("$ac<bc$", "no invierte"), ("$ac=bc$", "iguala"), ("$a+c>b+c$", "aplica la regla a la suma")], "Argumentar"),
            ("M", "Si $x>5$, entonces $-x$ cumple:", "$-x<-5$", [("$-x>-5$", "no invierte"), ("$-x>5$", "solo cambia el signo de $x$"), ("$-x<5$", "solo cambia el signo de $x$ e invierte")], "Argumentar"),
            ("M", "Si $-2\\le x\\le4$, entonces $3x$ está entre:", "$-6$ y $12$", [("$1$ y $7$", "suma $3$"), ("$-\\dfrac{2}{3}$ y $\\dfrac{4}{3}$", "divide"), ("$6$ y $-12$", "invierte sin razón")], "Resolver problemas"),
            ("A", "Si $0<x<1$, ¿cuál es verdadera?", "$x^2<x$", [("$x^2>x$", "cree que elevar siempre aumenta"), ("$\\dfrac{1}{x}<1$", "no invierte al dividir"), ("$x^2>1$", "eleva el extremo")], "Argumentar"),
            ("A", "Si $-3<x<-1$, entonces $-2x+1$ está entre:", "$3$ y $7$", [("$-5$ y $-1$", "no invierte al multiplicar por $-2$"), ("$7$ y $3$, con $-2x+1<3$", "invierte mal"), ("$-7$ y $-3$", "error de signo")], "Resolver problemas")]
    for d_, e, ok, ds, h in prop:
        K.sm(S(1), d_, e, ok, ds, hab=h)
    ivs = [("B", "El intervalo que corresponde a $x<3$ es:", "$\\left]-\\infty,3\\right[$", [("$\\left]-\\infty,3\\right]$", "incluye el $3$"), ("$\\left]3,+\\infty\\right[$", "confunde el sentido"), ("$\\left[3,+\\infty\\right[$", "confunde el sentido y el extremo")]),
           ("B", "El intervalo que corresponde a $2\\le x\\le7$ es:", "$\\left[2,7\\right]$", [("$\\left]2,7\\right[$", "excluye los extremos"), ("$\\left[2,7\\right[$", "excluye el $7$"), ("$\\left]2,7\\right]$", "excluye el $2$")]),
           ("M", "La desigualdad que corresponde a $\\left]-5,1\\right]$ es:", "$-5<x\\le1$", [("$-5\\le x<1$", "lee los corchetes al revés"), ("$-5\\le x\\le1$", "incluye el $-5$"), ("$-5<x<1$", "excluye el $1$")]),
           ("M", "¿Cuántos números enteros hay en $\\left[-2,3\\right[$?", "$5$", [("$6$", "incluye el $3$"), ("$4$", "excluye el $-2$"), ("$5{,}5$", "resta los extremos")]),
           ("A", "Los números que están a $3$ o más y a $5$ o menos unidades del $7$ son:", "$\\left[2,4\\right]\\cup\\left[10,12\\right]$", [("$\\left[4,10\\right]$", "toma los de distancia menor que $3$"), ("$\\left[2,12\\right]$", "une todo"), ("$\\left]2,4\\right[\\cup\\left]10,12\\right[$", "excluye los extremos")])]
    for d_, e, ok, ds in ivs:
        K.sm(S(2), d_, e, ok, ds, hab="Representar")
    prs = [("M", "Le pagan $\\$12{.}000$ por hora y necesita al menos $\\$180{.}000$. Las horas mínimas son:", "$15$", [("$14$", "redondea hacia abajo"), ("$16$", "agrega una"), ("$168$", "resta")]),
           ("M", "Costo fijo $\\$500{.}000$ y $\\$25{.}000$ por bicicleta, sin pasar de $\\$1{.}000{.}000$. Máximo de bicicletas:", "$20$", [("$40$", "olvida el costo fijo"), ("$60$", "suma el costo fijo"), ("$21$", "agrega una")]),
           ("A", "Laura junta $\\$450{.}000$ en $8$ meses y ya tiene $\\$120{.}000$. Ahorro mensual mínimo:", "$\\$41{.}250$", [("$\\$56{.}250$", "olvida lo ahorrado"), ("$\\$71{.}250$", "suma lo ahorrado"), ("$\\$330{.}000$", "no divide por $8$")]),
           ("A", "Si el cuádruple de un número no es mayor o igual que su triple más $4$, ¿cuántos naturales cumplen?", "$3$", [("$4$", "incluye el $4$"), ("Infinitos", "invierte el signo"), ("$0$", "no considera los naturales")]),
           ("M", "Plan de $\\$9{.}000$ más $\\$40$ por minuto, sin pasar de $\\$15{.}000$. Máximo de minutos:", "$150$", [("$375$", "olvida el cargo fijo"), ("$600$", "suma el cargo fijo"), ("$149$", "usa desigualdad estricta")])]
    for d_, e, ok, ds in prs:
        K.sm(S(5), d_, e, ok, ds, hab="Modelar")
    vf = [(S(1), "B", "Si $a<b$, entonces $a-3<b-3$.", True, "Restar no cambia la desigualdad."),
          (S(1), "B", "Si $a<b$, entonces $-a<-b$.", False, "Multiplicar por $-1$ invierte: $-a>-b$."),
          (S(1), "M", "Si $0<x<1$, entonces $\\dfrac{1}{x}>1$.", True, "Al dividir $x<1$ por $x>0$."),
          (S(1), "M", "Si $a<b$ y $b<c$, entonces $a<c$.", True, "Propiedad transitiva."),
          (S(2), "B", "El intervalo $\\left[-1,4\\right[$ incluye al $4$.", False, "El corchete hacia afuera lo excluye."),
          (S(2), "B", "$x\\ge2$ se escribe $\\left[2,+\\infty\\right[$.", True, "Cerrado en $2$."),
          (S(2), "M", "En la recta numérica, $x<3$ se marca con círculo cerrado en $3$.", False, "Círculo abierto: el $3$ no pertenece."),
          (S(2), "A", "$\\left]-\\infty,+\\infty\\right[$ representa a todos los números.", True, "No tiene extremos."),
          (S(3), "B", "La solución de $2x>8$ es $x>4$.", True, "Se divide por $2$."),
          (S(3), "M", "La solución de $-2x>8$ es $x>-4$.", False, "Se invierte: $x<-4$."),
          (S(3), "M", "$x=3$ es solución de $5-(x-4)\\le x+3$.", True, "$6\\le6$."),
          (S(4), "M", "Al multiplicar una inecuación por el m.c.m. de los denominadores se invierte el signo.", False, "El m.c.m. es positivo: no se invierte."),
          (S(4), "A", "La solución de $\\dfrac{x}{6}-\\dfrac{x}{4}>1$ es $x<-12$.", True, "$2x-3x>12\\Rightarrow-x>12$."),
          (S(5), "B", "«A lo más $10$» se escribe $\\le10$.", True, "Puede ser $10$ o menos."),
          (S(5), "M", "«Al menos $5$» se escribe $<5$.", False, "Se escribe $\\ge5$."),
          (S(5), "A", "Si con $\\$20{.}000$ compro cuadernos de $\\$3{.}000$, puedo comprar $7$.", False, "$7\\cdot3{.}000=21{.}000>20{.}000$: máximo $6$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(2), "B", "Relaciona cada desigualdad con su intervalo.",
         [("$x<1$", "$\\left]-\\infty,1\\right[$"), ("$x\\ge1$", "$\\left[1,+\\infty\\right[$"), ("$-1<x\\le1$", "$\\left]-1,1\\right]$"), ("$x\\le1$", "$\\left]-\\infty,1\\right]$")], ["$\\left]1,+\\infty\\right[$"])
    K.tp(S(3), "M", "Relaciona cada inecuación con su solución.",
         [("$x+3>5$", "$x>2$"), ("$-x>2$", "$x<-2$"), ("$2x\\le-4$", "$x\\le-2$"), ("$-3x\\ge-6$", "$x\\le2$")], ["$x\\ge-2$"])
    K.tp(S(5), "M", "Relaciona cada expresión con su desigualdad.",
         [("a lo más $8$", "$x\\le8$"), ("al menos $8$", "$x\\ge8$"), ("más de $8$", "$x>8$"), ("menos de $8$", "$x<8$")], ["$x=8$"])
    K.tp(S(1), "M", "Relaciona cada operación sobre $a<b$ con el resultado.",
         [("sumar $2$", "$a+2<b+2$"), ("multiplicar por $2$", "$2a<2b$"), ("multiplicar por $-2$", "$-2a>-2b$"), ("dividir por $-1$", "$-a>-b$")], ["$-2a<-2b$"])

    ficha = {"numero": 2, "titulo": "Inecuaciones lineales",
             "oa": {"numero": "9", "texto": "Resolver inecuaciones lineales con coeficientes racionales en el contexto de la resolución de problemas, por medio de representaciones gráficas, simbólicas, de manera manual y/o con software educativo."},
             "objetivo": "Usar las propiedades de las desigualdades para resolver inecuaciones lineales, representar sus soluciones como intervalos y resolver problemas.",
             "indicadores": ["Aplican las propiedades de las desigualdades.", "Representan conjuntos de números como desigualdad, intervalo y en la recta numérica.",
                             "Resuelven inecuaciones lineales con coeficientes enteros y fraccionarios.", "Resuelven problemas que se modelan con inecuaciones."],
             "definicion": "Una \\textbf{inecuación} es una desigualdad con una incógnita; su solución es el conjunto de valores que la cumplen.",
             "ejemplo": "$2x+3<7\\Rightarrow x<2$, es decir, $\\left]-\\infty,2\\right[$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "8B", "ecuaciones_e_inecuaciones_lineales", "P", "Inecuaciones lineales", "OA 9",
                      "Resolver inecuaciones lineales con coeficientes racionales en el contexto de la resolución de problemas, por medio de representaciones gráficas, simbólicas, de manera manual y/o con software educativo.",
                      "Inecuaciones lineales y problemas.", K.carpeta, subs))



# ====================================================================================== RELACIONES Y FUNCIONES
def conj(xs):
    return "\\{" + ",".join(str(v) for v in xs) + "\\}"


def pares(ps):
    return "\\{" + ",".join(f"({u},{v})" for u, v in ps) + "\\}"


def relaciones():
    cod = "8B-ALG-FUN"
    subs = ["Relación: dominio, codominio y recorrido", "Producto cartesiano", "Imagen y preimagen", "Relación y función",
            "Notación y evaluación de funciones", "Tablas y gráficos de funciones"]
    K = Contenido(cod, "contenido/algebra/8B/relaciones_funciones", "Relaciones y funciones", "Relaciones y funciones (OA 7)",
                  "Relación, producto cartesiano, imagen y preimagen, concepto de función y evaluación", "OA 7")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    rr = random.Random(77)

    # 1. dominio, codominio y recorrido ---------------------------------------------
    l1 = []
    casos = [(["a", "b", "c", "d"], [1, 2, 3, 4, 5], [("a", 1), ("b", 2), ("c", 3), ("d", 4), ("d", 5)]),
             (["a", "b", "c", "d", "e"], [1, 2, 3], [("a", 1), ("c", 3), ("e", 1)]),
             ([1, 2, 3], [4, 5, 6, 7], [(1, 4), (2, 6), (3, 7)]), ([1, 2, 3, 4], ["x", "y"], [(1, "x"), (3, "x"), (4, "y")]),
             ([0, 1, 2], [0, 1, 4, 9], [(0, 0), (1, 1), (2, 4)]), (["p", "q", "r"], [1, 2], [("p", 2), ("q", 2)]),
             ([-1, 0, 1], [-2, 0, 2, 4], [(-1, -2), (0, 0), (1, 2)]), ([2, 4, 6, 8], [1, 2, 3, 4], [(2, 1), (4, 2), (6, 3), (8, 4)]),
             (["m", "n"], [5, 6, 7], [("m", 5), ("m", 6), ("n", 7)]), ([1, 2, 3, 4, 5], [10, 20], [(1, 10), (2, 10), (5, 20)])]
    for i, (A, B, R_) in enumerate(casos):
        dom = sorted({u for u, _ in R_}, key=str)
        rec = sorted({v for _, v in R_}, key=str)
        l1.append(("B" if i < 6 else "M", f"Sea $A={conj(A)}$, $B={conj(B)}$ y $R={pares(R_)}\\subseteq A\\times B$. Determina dominio, codominio y recorrido de $R$.",
                   f"$\\mathrm{{Dom}}(R)=\\ro{{{conj(dom)}}}$; codominio $\\ro{{{conj(B)}}}$; $\\mathrm{{Rec}}(R)=\\ro{{{conj(rec)}}}$."))
    for regla, A in [("y=2x", [1, 2, 3]), ("y=x+3", [0, 1, 2, 3]), ("y=x^2", [-2, -1, 0, 1, 2]), ("y=10-x", [2, 4, 6]), ("y=3x-1", [0, 1, 2])]:
        f_ = sp.lambdify(x, SY(regla.split("=")[1]))
        ps = [(u, int(f_(u))) for u in A]
        l1.append(("M", f"La relación $R$ asocia a cada $x\\in{conj(A)}$ el valor ${regla}$. Escríbela como pares ordenados y da su recorrido.",
                   f"$R=\\ro{{{pares(ps)}}}$; $\\mathrm{{Rec}}(R)=\\ro{{{conj(sorted(set(v for _, v in ps)))}}}$."))
    l1 += [("A", "En $A=\\{1,2,3,4\\}$ se define $R=\\{(x,y)\\in A\\times A\\mid x<y\\}$. Escribe $R$, su dominio y su recorrido.", "$R=\\{(1,2),(1,3),(1,4),(2,3),(2,4),(3,4)\\}$; $\\mathrm{Dom}=\\ro{\\{1,2,3\\}}$, $\\mathrm{Rec}=\\ro{\\{2,3,4\\}}$."),
           ("A", "En $A=\\{1,2,3,4,6\\}$ se define $R=\\{(x,y)\\in A\\times A\\mid y=2x\\}$. Escribe $R$, su dominio y su recorrido.", "$R=\\{(1,2),(2,4),(3,6)\\}$; $\\mathrm{Dom}=\\ro{\\{1,2,3\\}}$, $\\mathrm{Rec}=\\ro{\\{2,4,6\\}}$."),
           ("A", "En $A=\\{1,2,3,4,5,6\\}$ se define $R=\\{(x,y)\\in A\\times A\\mid x\\text{ es divisor de }y,\\ x\\ne y\\}$. Escribe su recorrido.", "$\\mathrm{Rec}=\\ro{\\{2,3,4,5,6\\}}$."),
           ("A", "¿Puede el recorrido de una relación tener más elementos que el codominio? Explica.", "\\ro{No}: el recorrido está contenido en el codominio.")]
    K.seccion("Dominio, codominio y recorrido", S(1), "representacion", "Determina lo pedido para cada relación.", l1, cols=1, cols_sol=1, hab="Representar")

    # 2. producto cartesiano ---------------------------------------------------------
    l2 = []
    for A, B in [([1, 2], ["a", "b", "c"]), ([5, 7, 9], ["z", "p"]), (["a", "b", "c"], ["a", "b", "c", "d"]), ([1, 2, 3, 4], ["a", "c"]),
                 (["\\alpha", "\\beta"], ["\\star", "\\circ", "\\diamond"]), ([0, 1], [0, 1]), (["x"], [1, 2, 3]), ([2, 3], [4])]:
        AB = [(u, v) for u in A for v in B]
        big = len(AB) > 8
        l2.append(("B" if not big else "M", f"Sea $A={conj(A)}$ y $B={conj(B)}$. Determina $A\\times B$ y su número de elementos.",
                   ("$A\\times B=\\ro{" + pares(AB) + "}$" if not big else f"Tiene $\\ro{{{len(A)}\\cdot{len(B)}={len(AB)}}}$ pares, de $({A[0]},{B[0]})$ a $({A[-1]},{B[-1]})$") + f"; $\\ro{{{len(AB)}}}$ elementos."))
    for na, nb in [(3, 4), (5, 2), (6, 6), (10, 3)]:
        l2.append(("M", f"Si $A$ tiene ${na}$ elementos y $B$ tiene ${nb}$, ¿cuántos elementos tiene $A\\times B$?", f"$\\ro{{{na * nb}}}$."))
    l2 += [("M", "Si $A=\\{1,2\\}$ y $B=\\{3,4\\}$, ¿es $A\\times B=B\\times A$? Justifica.", "\\ro{No}: $(1,3)\\in A\\times B$, pero $(1,3)\\notin B\\times A$."),
           ("A", "Si $A\\times B$ tiene $12$ elementos y $A$ tiene $3$, ¿cuántos tiene $B$?", "$\\ro{4}$."),
           ("A", "Si $A\\times A$ tiene $25$ elementos, ¿cuántos tiene $A$?", "$\\ro{5}$."),
           ("A", "Sea $A=\\{1,2,3\\}$. ¿Cuántas relaciones de $A$ en $A$ contienen el par $(1,1)$ y otros dos pares?", "Se eligen $2$ de los $8$ pares restantes: $\\ro{28}$ relaciones.")]
    K.seccion("Producto cartesiano", S(2), "practica", "Calcula el producto cartesiano o el número de pares.", l2, cols=1, cols_sol=1, hab="Representar")

    # 3. imagen y preimagen ----------------------------------------------------------
    l3 = [("B", "Sea $R=\\{(1,2),(2,3),(3,4),(4,5)\\}$. ¿Cuál es la imagen de $1$ y de $4$?", "\\ro{$2$ y $5$}."),
          ("B", "Sea $R=\\{(1,2),(2,3),(3,4),(4,5)\\}$. ¿Cuál es la preimagen de $3$ y de $5$?", "\\ro{$2$ y $4$}."),
          ("B", "Sea $C=\\{(a,b),(b,b),(c,b)\\}$. ¿Cuál es la preimagen de $b$?", "\\ro{$a$, $b$ y $c$}."),
          ("B", "Sea $P=\\{(a,2),(b,4),(c,6)\\}$. ¿Cuál es la imagen de $a$?", "$\\ro{2}$."),
          ("M", "Sea $R=\\{(\\circ,\\star),(\\star,\\clubsuit),(\\circ,\\clubsuit)\\}$. ¿Cuál es la preimagen de $\\clubsuit$ y las imágenes de $\\circ$?", "Preimagen de $\\clubsuit$: \\ro{$\\star$ y $\\circ$}; imágenes de $\\circ$: \\ro{$\\star$ y $\\clubsuit$}."),
          ("M", "Sea $Q=\\{(1,1),(1,2),(1,3),(1,4)\\}$. ¿Cuál es la imagen de $1$?", "\\ro{$1$, $2$, $3$ y $4$} (tiene cuatro imágenes)."),
          ("B", "Sea $Z=\\{(a,a),(b,b),(c,c),(d,d),(e,e)\\}$. ¿Cuál es la imagen de $a$?", "\\ro{$a$}."),
          ("M", "Sea $R=\\{(a,2),(b,3),(c,4),(d,5),(e,2),(f,3)\\}$. ¿Cuál es la imagen de $f$ y la preimagen de $2$?", "Imagen de $f$: \\ro{$3$}; preimagen de $2$: \\ro{$a$ y $e$}."),
          ("M", "Sea $R=\\{(a,1),(c,3),(e,1)\\}$ con $A=\\{a,b,c,d,e\\}$ y $B=\\{1,2,3\\}$. ¿Qué elementos de $A$ no tienen imagen? ¿Qué elementos de $B$ no tienen preimagen?", "Sin imagen: \\ro{$b$ y $d$}; sin preimagen: \\ro{$2$}.")]
    for regla in ["2x+1", "x^2", "5-x", "3x-4", "{x}/{2}", "x^2-1"]:
        f_ = SY(regla)
        v0 = rr.choice([-2, -1, 2, 3, 4])
        l3.append(("B", f"Si $f(x)={TX(regla)}$, ¿cuál es la imagen de ${v0}$?", f"$f({v0})=\\ro{{{R(f_.subs(x, v0))}}}$."))
    for regla, k_ in [("2x+1", 9), ("5-x", -3), ("3x-4", 11), ("{x}/{2}", 7), ("4x+2", 0), ("x^2", 16), ("x^2+1", 10), ("-2x+6", 2)]:
        f_ = SY(regla)
        sols = sp.solve(sp.Eq(f_, k_), x)
        l3.append(("M" if len(sols) == 1 else "A", f"Si $f(x)={TX(regla)}$, ¿cuál es la preimagen de ${k_}$?",
                   ("$x=\\ro{" + R(sols[0]) + "}$." if len(sols) == 1 else "\\ro{" + " y ".join(f"${R(v)}$" for v in sorted(sols)) + "}.")))
    for regla, k_ in [("x+7", 3), ("6x", -18), ("2x-5", 0), ("{x}/{3}+1", 4), ("7-3x", 1), ("5x+2", 12), ("{x-1}/{2}", -3), ("10-2x", 10)]:
        sols = sp.solve(sp.Eq(SY(regla), k_), x)
        l3.append(("M", f"Si $f(x)={TX(regla)}$, ¿cuál es la preimagen de ${k_}$?", f"$x=\\ro{{{R(sols[0])}}}$."))
    K.seccion("Imagen y preimagen", S(3), "practica", "Determina la imagen o la preimagen pedida.", l3, cols=1, cols_sol=1, hab="Resolver problemas")

    # 4. relación y función ----------------------------------------------------------
    l4 = []
    for R_, A in [([(1, 2), (2, 3), (3, 4)], [1, 2, 3]), ([(1, 2), (1, 3), (2, 4)], [1, 2]), ([(1, 5), (2, 5), (3, 5)], [1, 2, 3]),
                  ([(1, 1), (2, 4)], [1, 2, 3]), ([("a", 1), ("b", 1), ("c", 2), ("d", 3)], ["a", "b", "c", "d"]), ([("a", 1), ("a", 2)], ["a"]),
                  ([(0, 0), (1, 1), (-1, 1)], [-1, 0, 1]), ([(2, 3), (2, 3), (4, 5)], [2, 4]), ([(1, 4), (2, 5), (3, 6), (3, 7)], [1, 2, 3]),
                  ([(-2, 4), (-1, 1), (0, 0), (1, 1), (2, 4)], [-2, -1, 0, 1, 2])]:
        dom = {u for u, _ in R_}
        uni = all(len({v for u2, v in R_ if u2 == u}) == 1 for u in dom)
        es = uni and dom == set(A)
        why = ("cada elemento de $A$ tiene exactamente una imagen" if es else
               "algún elemento tiene más de una imagen" if not uni else "algún elemento de $A$ no tiene imagen")
        l4.append(("B" if len(R_) <= 3 else "M", f"Sea $A={conj(A)}$ y $R={pares(R_)}$. ¿Es $R$ una función de $A$ en su codominio?",
                   f"\\ro{{{'Sí' if es else 'No'}}}: {why}."))
    for tab, es, why in [("$x$: $1,2,3,4$; $y$: $3,5,7,9$", True, "a cada $x$ le corresponde un solo $y$"),
                         ("$x$: $1,1,2,3$; $y$: $2,4,6,8$", False, "el $1$ tiene dos valores de $y$"),
                         ("$x$: $-1,0,1,2$; $y$: $5,5,5,5$", True, "todos tienen una sola imagen, aunque sea la misma"),
                         ("$x$: $4,4,9,9$; $y$: $2,-2,3,-3$", False, "el $4$ y el $9$ tienen dos imágenes")]:
        l4.append(("M", f"¿Representa una función la tabla {tab}?", f"\\ro{{{'Sí' if es else 'No'}}}: {why}."))
    l4 += [("A", "¿Toda función es una relación? ¿Toda relación es una función? Explica.", "Toda función es una relación, pero \\ro{no toda relación es función}: en una relación un elemento puede tener varias imágenes o ninguna."),
           ("A", "¿Representa $y$ una función de $x$ la relación $x=y^2$, con $x,y$ números reales? Justifica.", "\\ro{No}: $x=4$ se relaciona con $y=2$ y con $y=-2$."),
           ("A", "La relación que asocia a cada estudiante con su RUT, ¿es función? ¿Y la que asocia cada curso con sus estudiantes?", "La primera \\ro{sí} (un RUT por estudiante); la segunda \\ro{no} (un curso tiene muchos estudiantes)."),
           ("A", "¿Qué condición debe cumplir un gráfico para representar una función?", "Toda recta vertical lo corta \\ro{a lo más en un punto} (en cada $x$ del dominio, exactamente en uno).")]
    K.seccion("Relación y función", S(4), "practica", "Decide si es función y justifica.", l4, cols=1, cols_sol=1, hab="Argumentar")

    # 5. notación y evaluación -------------------------------------------------------
    l5 = []
    for regla, vals in [("3x-2", [0, 2, -1]), ("x^2+1", [0, 3, -2]), ("-2x+5", [1, -3, 4]), ("{x+1}/{2}", [1, 5, -3]), ("x^2-x", [2, -1, 3]),
                        ("4-x^2", [0, 1, -2]), ("2x^2-3x+1", [1, 0, 2]), ("{3x}/{4}-1", [4, 0, -8])]:
        f_ = SY(regla)
        l5.append(("B" if "^" not in regla else "M", f"Si $f(x)={TX(regla)}$, calcula " + ", ".join(f"$f({v})$" for v in vals) + ".",
                   ", ".join(f"$f({v})=\\ro{{{R(f_.subs(x, v))}}}$" for v in vals) + "."))
    for regla, expr_, res in [("2x+1", "f(3)+f(-1)", None), ("x^2", "f(2)\\cdot f(-3)", None), ("3x-4", "f(a+1)", 3 * a - 1), ("x^2+1", "f(a)-f(-a)", 0),
                              ("5x", "f(2a)", 10 * a), ("x-2", "f(x+2)", x)]:
        f_ = SY(regla)
        if res is None:
            val = sp.sympify(expr_.replace("\\cdot", "*").replace("f(", "F(")).subs("F", sp.Lambda(x, f_)) if False else None
            if expr_ == "f(3)+f(-1)":
                val = f_.subs(x, 3) + f_.subs(x, -1)
            else:
                val = f_.subs(x, 2) * f_.subs(x, -3)
            l5.append(("M", f"Si $f(x)={TX(regla)}$, calcula ${expr_}$.", f"$\\ro{{{R(val)}}}$."))
        else:
            l5.append(("A", f"Si $f(x)={TX(regla)}$, calcula ${expr_}$.", f"$\\ro{{{P(res)}}}$."))
    l5 += [("A", "Si $f(x)=ax+3$ y $f(2)=11$, ¿cuánto vale $a$?", "$2a+3=11\\Rightarrow a=\\ro{4}$."),
           ("A", "Si $f(x)=2x+b$ y $f(-1)=5$, ¿cuánto vale $f(3)$?", "$b=7$: $f(3)=\\ro{13}$."),
           ("M", "Un taxi cobra $f(k)=500k+800$ pesos por $k$ km. ¿Cuánto cuesta un viaje de $6$ km?", "$f(6)=\\ro{\\$3{.}800}$."),
           ("M", "El costo de producir $n$ poleras es $C(n)=2{.}500n+30{.}000$. Calcula $C(20)$ e interprétalo.", "$C(20)=\\ro{\\$80{.}000}$: es el costo de producir $20$ poleras.")]
    for regla, v0 in [("5x-3", 2), ("7-2x", -3), ("x^2+2x", -1), ("{2x-1}/{3}", 5), ("3x^2", -2), ("10-x^2", 4), ("x^3", -2), ("{x}/{4}+3", -8),
                      ("6x+1", {1}/{2} if False else 0), ("-x+9", 9), ("2(x-1)", 6), ("x^2-4x+4", 2)]:
        l5.append(("B" if "^" not in regla else "M", f"Si $f(x)={TX(regla)}$, calcula $f({v0})$.", f"$f({v0})=\\ro{{{R(SY(regla).subs(x, v0))}}}$."))
    K.seccion("Notación y evaluación de funciones", S(5), "practica", "Evalúa la función en los valores indicados.", l5, cols=1, cols_sol=1, hab="Resolver problemas")

    # 6. tablas y gráficos -----------------------------------------------------------
    l6 = []
    for m_, n_ in [(2, 1), (3, -2), (-1, 4), (Q2 := sp.Rational(1, 2), 0), (-2, 3), (5, 0)]:
        f_ = m_ * x + n_
        l6.append(("B", f"Completa la tabla de $f(x)={P(f_)}$ para $x=-2,-1,0,1,2$ y escribe los pares ordenados.",
                   "Pares: \\ro{" + ", ".join(f"$({v},{R(f_.subs(x, v))})$" for v in [-2, -1, 0, 1, 2]) + "}."))
    for ps, regla in [([(0, 1), (1, 3), (2, 5), (3, 7)], "2x+1"), ([(0, 10), (1, 8), (2, 6), (3, 4)], "10-2x"), ([(1, 3), (2, 6), (3, 9), (4, 12)], "3x"),
                      ([(0, -1), (2, 0), (4, 1), (6, 2)], "{x}/{2}-1")]:
        l6.append(("M", f"Encuentra una regla $f(x)$ para la tabla de pares ${pares(ps)}$.", f"$f(x)=\\ro{{{TX(regla)}}}$."))
    l6 += [("M", "Una vela de $20$ cm se consume $2$ cm por hora. Escribe la altura $h(t)$ y haz una tabla para $t=0,1,2,3,4$.", "$h(t)=\\ro{20-2t}$: $20,18,16,14,12$."),
           ("M", "Un estanque tiene $50$ L y recibe $5$ L por minuto. Escribe $V(t)$ y calcula $V(8)$.", "$V(t)=\\ro{50+5t}$; $V(8)=\\ro{90}$ L."),
           ("A", "En una tabla, cuando $x$ aumenta en $1$, $f(x)$ aumenta siempre en $3$, y $f(0)=-4$. Escribe $f(x)$ y calcula $f(10)$.", "$f(x)=\\ro{3x-4}$; $f(10)=\\ro{26}$."),
           ("A", "Los puntos $(1,4)$, $(2,7)$ y $(3,10)$ están en la gráfica de una función de cambio constante. ¿Pertenece $(10,31)$?", "$f(x)=3x+1$: $f(10)=31$, \\ro{sí pertenece}."),
           ("A", "¿Pueden los puntos $(2,5)$ y $(2,8)$ pertenecer a la gráfica de una misma función? Justifica.", "\\ro{No}: el $2$ tendría dos imágenes.")]
    K.seccion("Tablas y gráficos de funciones", S(6), "representacion", "Representa la función con tablas, pares o reglas.", l6, cols=1, cols_sol=1, hab="Representar")

    # ---------------------------------------------------------------- teoría
    K.bloque(S(1), "Relación",
             "Una \\textbf{relación} $R$ entre dos conjuntos $A$ y $B$ es un conjunto de pares ordenados $(a,b)$, con $a\\in A$ y $b\\in B$; es decir, $R\\subseteq A\\times B$. El \\textbf{dominio} de $R$ son los primeros elementos de los pares; el \\textbf{codominio} es el conjunto $B$ completo; el \\textbf{recorrido} son los segundos elementos de los pares. Se puede representar con un \\textbf{diagrama sagital}: flechas desde los elementos de $A$ hacia los de $B$.",
             "\\mathrm{Dom}(R)=\\{a\\in A\\mid(a,b)\\in R\\},\\quad\\mathrm{Rec}(R)=\\{b\\in B\\mid(a,b)\\in R\\}",
             [("$A=\\{a,b,c,d,e\\}$, $B=\\{1,2,3\\}$, $R=\\{(a,1),(c,3),(e,1)\\}$.", "$\\mathrm{Dom}(R)=\\ro{\\{a,c,e\\}}$, codominio $\\ro{\\{1,2,3\\}}$, $\\mathrm{Rec}(R)=\\ro{\\{1,3\\}}$.")], n_ej=6, cols=1)
    K.bloque(S(2), "Producto cartesiano",
             "El \\textbf{producto cartesiano} $A\\times B$ es el conjunto de \\textbf{todos} los pares ordenados con primer elemento en $A$ y segundo en $B$. Si $A$ tiene $m$ elementos y $B$ tiene $n$, $A\\times B$ tiene $m\\cdot n$ pares.",
             "A\\times B=\\{(a,b)\\mid a\\in A\\ \\text{y}\\ b\\in B\\}",
             [("$A=\\{1,2\\}$, $B=\\{x,y\\}$.", "$A\\times B=\\ro{\\{(1,x),(1,y),(2,x),(2,y)\\}}$: $2\\cdot2=4$ pares.")], n_ej=6, cols=1)
    K.bloque(S(3), "Imagen y preimagen",
             "Si $(a,b)\\in R$, se dice que $b$ es \\textbf{imagen} de $a$ y que $a$ es \\textbf{preimagen} de $b$. El conjunto de las imágenes es el recorrido; el de las preimágenes es el dominio.",
             "", [("$R=\\{(a,1),(c,3),(e,1)\\}$", "La imagen de $a$ es $1$; la de $c$ es $3$. La preimagen de $1$ es \\ro{$a$ y también $e$}; la de $3$ es \\ro{$c$}; $2$ no tiene preimagen, y $b$ y $d$ no tienen imagen.")], n_ej=8, cols=1)
    K.bloque(S(4), "Relación y función",
             "Una \\textbf{función} $f:A\\to B$ es una relación especial: \\textbf{a cada elemento de $A$ le corresponde exactamente un elemento de $B$}. Toda función es una relación, pero no toda relación es función: en una relación un elemento puede tener varias imágenes o ninguna.",
             "f:A\\to B,\\quad x\\mapsto f(x)",
             [("$A=\\{1,2,3\\}$, $R=\\{(1,5),(2,5),(3,5)\\}$.", "\\ro{Es función}: cada elemento tiene una sola imagen (que todas lleguen al $5$ no importa)."),
              ("$A=\\{\\alpha,\\beta,\\delta\\}$, $R=\\{(\\alpha,1),(\\beta,2),(\\delta,1),(\\delta,3)\\}$.", "\\ro{No es función}: $\\delta$ tiene dos imágenes.")], n_ej=8, cols=1)
    K.bloque(S(5), "Notación y evaluación de funciones",
             "Una función se escribe $f(x)$: $f$ es su nombre y $x$ la variable independiente. \\textbf{Evaluar} $f$ en un número es reemplazar $x$ por ese número; el resultado es la imagen.",
             "", [("$f(x)=3x-2$", "$f(4)=3\\cdot4-2=\\ro{10}$; $f(-1)=\\ro{-5}$.")], n_ej=6, cols=1)
    K.bloque(S(6), "Tablas y gráficos de funciones",
             "Una función se puede representar con una regla $f(x)$, con una tabla de valores, con pares ordenados o con un gráfico en el plano cartesiano. Un gráfico representa una función si \\textbf{cada recta vertical lo corta a lo más en un punto}.",
             "", [("$f(x)=2x+1$ para $x=0,1,2$", "Tabla: $1,3,5$. Pares: $\\ro{(0,1),(1,3),(2,5)}$; en el gráfico, puntos sobre una recta.")], n_ej=6, cols=1)

    # ---------------------------------------------------------------- ítems
    its = [(S(1), "B", "Si $R=\\{(1,4),(2,6),(3,4)\\}$, su recorrido es:", "$\\{4,6\\}$", [("$\\{1,2,3\\}$", "da el dominio"), ("$\\{4,6,4\\}$", "repite elementos"), ("$\\{1,2,3,4,6\\}$", "une dominio y recorrido")], "Representar"),
           (S(1), "B", "Si $R=\\{(a,1),(c,3),(e,1)\\}\\subseteq\\{a,b,c,d,e\\}\\times\\{1,2,3\\}$, su dominio es:", "$\\{a,c,e\\}$", [("$\\{a,b,c,d,e\\}$", "da el conjunto de partida completo"), ("$\\{1,3\\}$", "da el recorrido"), ("$\\{1,2,3\\}$", "da el codominio")], "Representar"),
           (S(1), "M", "Si $R\\subseteq A\\times B$, siempre se cumple que:", "el recorrido está contenido en $B$", [("el recorrido es igual a $B$", "confunde recorrido con codominio"), ("el dominio es igual a $A$", "solo vale para funciones"), ("$A$ y $B$ tienen igual cantidad de elementos", "no es necesario")], "Argumentar"),
           (S(1), "M", "En $A=\\{1,2,3,4\\}$, $R=\\{(x,y)\\mid x<y\\}$ tiene recorrido:", "$\\{2,3,4\\}$", [("$\\{1,2,3\\}$", "da el dominio"), ("$\\{1,2,3,4\\}$", "da todo $A$"), ("$\\{4\\}$", "toma solo el mayor")], "Resolver problemas"),
           (S(2), "B", "Si $A=\\{1,2\\}$ y $B=\\{a,b,c\\}$, $A\\times B$ tiene:", "$6$ elementos", [("$5$ elementos", "suma"), ("$8$ elementos", "calcula $2^3$"), ("$9$ elementos", "calcula $3^2$")], "Resolver problemas"),
           (S(2), "B", "¿Cuál par pertenece a $\\{1,2\\}\\times\\{x,y\\}$?", "$(2,x)$", [("$(x,2)$", "invierte el orden"), ("$(1,2)$", "toma ambos de $A$"), ("$(x,y)$", "toma ambos de $B$")], "Representar"),
           (S(2), "M", "Si $A\\times B$ tiene $12$ elementos y $A$ tiene $3$, entonces $B$ tiene:", "$4$", [("$9$", "resta"), ("$36$", "multiplica"), ("$15$", "suma")], "Resolver problemas"),
           (S(2), "A", "Si $A=\\{1,2\\}$ y $B=\\{3,4\\}$, ¿cuál es verdadera?", "$(1,3)\\in A\\times B$ y $(1,3)\\notin B\\times A$", [("$A\\times B=B\\times A$", "cree que es conmutativo"), ("$(3,1)\\in A\\times B$", "invierte el par"), ("$A\\times B$ tiene $4$ pares y $B\\times A$ tiene $2$", "cuenta mal")], "Argumentar"),
           (S(3), "B", "Si $R=\\{(1,2),(2,3),(3,4)\\}$, la imagen de $2$ es:", "$3$", [("$1$", "da la preimagen"), ("$2$", "repite el número"), ("$4$", "toma el último")], "Resolver problemas"),
           (S(3), "B", "Si $R=\\{(1,2),(2,3),(3,4)\\}$, la preimagen de $2$ es:", "$1$", [("$3$", "da la imagen"), ("$2$", "repite el número"), ("No tiene", "busca en el dominio")], "Resolver problemas"),
           (S(3), "M", "Si $R=\\{(a,2),(b,3),(e,2),(f,3)\\}$, la preimagen de $2$ es:", "$a$ y $e$", [("solo $a$", "toma solo la primera"), ("$3$", "da otra imagen"), ("$b$ y $f$", "confunde con la de $3$")], "Resolver problemas"),
           (S(3), "M", "Si $f(x)=3x-4$, la preimagen de $11$ es:", "$5$", [("$29$", "calcula la imagen"), ("$\\dfrac{7}{3}$", "resta en vez de sumar"), ("$15$", "suma $4$ sin dividir")], "Resolver problemas"),
           (S(3), "A", "Si $f(x)=x^2+1$, la preimagen de $10$ es:", "$3$ y $-3$", [("solo $3$", "olvida la raíz negativa"), ("$101$", "calcula la imagen"), ("$\\pm\\sqrt{11}$", "suma $1$")], "Resolver problemas"),
           (S(4), "B", "¿Cuál relación es una función de $A=\\{1,2,3\\}$ en $B$?", "$\\{(1,5),(2,5),(3,5)\\}$", [("$\\{(1,4),(1,5),(2,6),(3,7)\\}$", "el $1$ tiene dos imágenes"), ("$\\{(1,4),(2,5)\\}$", "el $3$ no tiene imagen"), ("$\\{(4,1),(5,2),(6,3)\\}$", "los pares están al revés")], "Argumentar"),
           (S(4), "M", "La tabla $x$: $1,1,2,3$; $y$: $2,4,6,8$:", "no es función, porque el $1$ tiene dos imágenes", [("es función, porque los $y$ son distintos", "mira la columna equivocada"), ("es función, porque los $y$ son pares", "criterio sin sentido"), ("no es función, porque el $2$ tiene una imagen", "criterio incorrecto")], "Argumentar"),
           (S(4), "M", "La tabla $x$: $-1,0,1,2$; $y$: $5,5,5,5$:", "es función", [("no es función, porque las imágenes se repiten", "confunde la condición"), ("no es función, porque no tiene negativos en $y$", "criterio sin sentido"), ("es relación pero no función", "confunde la condición")], "Argumentar"),
           (S(4), "A", "Un gráfico representa una función si:", "toda recta vertical lo corta a lo más una vez", [("toda recta horizontal lo corta a lo más una vez", "confunde vertical con horizontal"), ("pasa por el origen", "condición innecesaria"), ("es una recta", "condición innecesaria")], "Argumentar"),
           (S(4), "A", "¿Cuál afirmación es verdadera?", "Toda función es una relación", [("Toda relación es una función", "invierte la implicación"), ("Una función no puede repetir imágenes", "confunde con inyectiva"), ("Una relación siempre tiene dominio igual a $A$", "solo vale para funciones")], "Argumentar"),
           (S(5), "B", "Si $f(x)=3x-2$, entonces $f(4)$ es:", "$10$", [("$14$", "suma $2$"), ("$\\dfrac{2}{3}$", "calcula la preimagen de $0$"), ("$32$", "pega $3$ y $4$")], "Resolver problemas"),
           (S(5), "B", "Si $f(x)=x^2+1$, entonces $f(-2)$ es:", "$5$", [("$-3$", "calcula $-2^2$"), ("$-4$", "multiplica por $2$"), ("$3$", "suma $x+1$ sin elevar")], "Resolver problemas"),
           (S(5), "M", "Si $f(x)=2x+1$, entonces $f(3)+f(-1)$ es:", "$6$", [("$f(2)$", "suma dentro"), ("$5$", "evalúa en $2$"), ("$8$", "error de signo")], "Resolver problemas"),
           (S(5), "M", "Si $f(x)=ax+3$ y $f(2)=11$, entonces $a$ es:", "$4$", [("$7$", "suma $3$ en vez de restar"), ("$8$", "no divide por $2$"), ("$\\dfrac{11}{2}$", "olvida el $3$")], "Resolver problemas"),
           (S(5), "A", "Si $f(x)=3x-4$, entonces $f(a+1)$ es:", "$3a-1$", [("$3a-3$", "no multiplica el $1$"), ("$3a+7$", "suma $4$ en vez de restar"), ("$3a-4+1$", "suma $1$ al final")], "Resolver problemas"),
           (S(5), "A", "Un taxi cobra $f(k)=500k+800$. Con $\\$6{.}300$ se recorrieron:", "$11$ km", [("$12{,}6$ km", "olvida el cargo fijo"), ("$3{.}150{.}800$ km", "evalúa $f(6{.}300)$"), ("$14{,}2$ km", "suma el cargo fijo")], "Modelar"),
           (S(6), "B", "Para $f(x)=2x+1$, el par que pertenece a su gráfico es:", "$(3,7)$", [("$(7,3)$", "invierte el par"), ("$(3,6)$", "olvida el $1$"), ("$(0,0)$", "cree que pasa por el origen")], "Representar"),
           (S(6), "M", "La regla de la tabla $(0,1),(1,3),(2,5),(3,7)$ es:", "$f(x)=2x+1$", [("$f(x)=x+1$", "mira solo el primer par"), ("$f(x)=2x$", "olvida el valor inicial"), ("$f(x)=3x-2$", "usa solo el segundo par")], "Representar"),
           (S(6), "M", "Una vela de $20$ cm baja $2$ cm por hora. Su altura es:", "$h(t)=20-2t$", [("$h(t)=20+2t$", "suma en vez de restar"), ("$h(t)=2t-20$", "invierte"), ("$h(t)=20t-2$", "intercambia los números")], "Modelar"),
           (S(6), "A", "Si $f$ aumenta $3$ cada vez que $x$ aumenta $1$ y $f(0)=-4$, entonces $f(10)$ es:", "$26$", [("$30$", "olvida el $-4$"), ("$34$", "suma $4$"), ("$-1$", "suma solo un $3$")], "Resolver problemas"),
           (S(6), "A", "¿Cuál par de puntos NO puede estar en el gráfico de una misma función?", "$(2,5)$ y $(2,8)$", [("$(2,5)$ y $(3,5)$", "las imágenes pueden repetirse"), ("$(0,0)$ y $(1,1)$", "es posible"), ("$(-1,4)$ y $(1,4)$", "las imágenes pueden repetirse")], "Argumentar")]
    for sub, d_, e, ok, ds, h in its:
        K.sm(sub, d_, e, ok, ds, hab=h)
    vf = [(S(1), "B", "El codominio de una relación es el conjunto de llegada completo.", True, "El recorrido son las imágenes efectivas."),
          (S(1), "M", "El recorrido de una relación siempre es igual al codominio.", False, "Puede ser un subconjunto."),
          (S(2), "B", "$(1,a)$ y $(a,1)$ son el mismo par ordenado.", False, "El orden importa."),
          (S(2), "M", "Si $A$ tiene $4$ elementos y $B$ tiene $3$, $A\\times B$ tiene $12$.", True, "$4\\cdot3$."),
          (S(2), "A", "$A\\times B=B\\times A$ para cualquier par de conjuntos.", False, "Solo si $A=B$ (o alguno es vacío)."),
          (S(3), "B", "En $R=\\{(1,2),(3,4)\\}$, la imagen de $3$ es $4$.", True, "Par $(3,4)$."),
          (S(3), "M", "En una relación, un elemento puede tener más de una preimagen.", True, "Por ejemplo $(a,1)$ y $(e,1)$."),
          (S(3), "M", "Si $f(x)=2x$, la preimagen de $8$ es $16$.", False, "Es $4$."),
          (S(4), "B", "Toda función es una relación.", True, "Es una relación especial."),
          (S(4), "B", "Toda relación es una función.", False, "Puede haber elementos con varias imágenes o sin imagen."),
          (S(4), "M", "En una función, dos elementos distintos pueden tener la misma imagen.", True, "Lo que no puede pasar es que uno tenga dos imágenes."),
          (S(4), "A", "La relación $x=y^2$ define a $y$ como función de $x$.", False, "$x=4$ tiene $y=2$ e $y=-2$."),
          (S(5), "B", "Si $f(x)=x^2$, entonces $f(-3)=-9$.", False, "$(-3)^2=9$."),
          (S(5), "M", "Si $f(x)=5x$, entonces $f(2a)=10a$.", True, "$5\\cdot2a$."),
          (S(6), "M", "Los puntos $(0,1)$, $(1,3)$ y $(2,5)$ pertenecen a $f(x)=2x+1$.", True, "Se comprueba evaluando."),
          (S(6), "A", "Un gráfico que una recta vertical corta en dos puntos representa una función.", False, "Ese $x$ tendría dos imágenes.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(1), "B", "Para $R=\\{(a,1),(c,3),(e,1)\\}\\subseteq\\{a,b,c,d,e\\}\\times\\{1,2,3\\}$, relaciona cada concepto con su conjunto.",
         [("Dominio", "$\\{a,c,e\\}$"), ("Codominio", "$\\{1,2,3\\}$"), ("Recorrido", "$\\{1,3\\}$"), ("Conjunto de partida", "$\\{a,b,c,d,e\\}$")], ["$\\{b,d\\}$"])
    K.tp(S(5), "M", "Si $f(x)=2x-3$, relaciona cada expresión con su valor.",
         [("$f(0)$", "$-3$"), ("$f(2)$", "$1$"), ("$f(-1)$", "$-5$"), ("$f(5)$", "$7$")], ["$3$"])
    K.tp(S(4), "M", "Relaciona cada relación en $A=\\{1,2\\}$ con su clasificación.",
         [("$\\{(1,3),(2,4)\\}$", "función con imágenes distintas"), ("$\\{(1,3),(2,3)\\}$", "función con imagen repetida"), ("$\\{(1,3),(1,4)\\}$", "no es función: el $1$ tiene dos imágenes"),
          ("$\\{(1,3)\\}$", "no es función: el $2$ no tiene imagen")], ["no es relación"])
    K.tp(S(6), "M", "Relaciona cada tabla con su regla.",
         [("$(0,1),(1,3),(2,5)$", "$2x+1$"), ("$(0,0),(1,3),(2,6)$", "$3x$"), ("$(0,4),(1,3),(2,2)$", "$4-x$"), ("$(0,0),(1,1),(2,4)$", "$x^2$")], ["$x+1$"])

    ficha = {"numero": 3, "titulo": "Relaciones y funciones",
             "oa": {"numero": "7", "texto": "Mostrar que comprenden la noción de función por medio de un cambio lineal:\\begin{itemize}\\item utilizando tablas;\\item usando metáforas de máquinas;\\item estableciendo reglas entre $x$ e $y$;\\item representando de manera gráfica (plano cartesiano, diagramas de Venn), de manera manual y/o con software educativo.\\end{itemize}"},
             "objetivo": "Diferenciar entre relaciones y funciones y comprender el concepto de función.",
             "indicadores": ["Determinan dominio, codominio y recorrido de una relación.", "Calculan productos cartesianos.",
                             "Determinan imágenes y preimágenes.", "Distinguen relaciones que son funciones de las que no lo son, y lo justifican.",
                             "Evalúan funciones y las representan con tablas, pares ordenados y reglas."],
             "definicion": "Una \\textbf{función} $f:A\\to B$ es una relación que asigna a cada elemento de $A$ exactamente un elemento de $B$.",
             "ejemplo": "$\\{(1,5),(2,5),(3,5)\\}$ es función de $\\{1,2,3\\}$ en $\\{5\\}$; $\\{(1,4),(1,5)\\}$ no lo es.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "8B", "funcion_lineal_y_afin", "I", "Relaciones y funciones", "OA 7",
                      "Mostrar que comprenden la noción de función por medio de un cambio lineal: utilizando tablas; usando metáforas de máquinas; estableciendo reglas entre x e y; representando de manera gráfica (plano cartesiano, diagramas de Venn), de manera manual y/o con software educativo.",
                      "Relaciones y noción de función.", K.carpeta, subs))



# ====================================================================================== FUNCIÓN AFÍN
def afin():
    cod = "8B-ALG-AFIN"
    subs = ["Pendiente y coeficiente de posición", "Intersecciones con los ejes", "Crecimiento y decrecimiento",
            "Imagen y preimagen", "Función lineal", "Función constante", "Función a partir de puntos", "Resolución de problemas"]
    K = Contenido(cod, "contenido/algebra/8B/funcion_afin", "Función afín, lineal y constante", "Función afín (OA 10)",
                  "Pendiente, coeficiente de posición, intersecciones, crecimiento, función lineal y constante", "OA 10")
    S = lambda k: f"{cod}-{k:02d}"  # noqa: E731
    Rt = sp.Rational
    fs = [(2, 3), (-3, 1), (Rt(1, 2), -4), (-1, 5), (4, -2), (Rt(-2, 3), 6), (5, 0), (-2, -7), (Rt(3, 4), 1), (1, -9), (-4, 8), (Rt(5, 2), -5)]

    def F_(m_, n_):
        return P(m_ * x + n_) if n_ or m_ else "0"

    l1 = [("B" if sp.Rational(m_).q == 1 else "M", f"$f(x)={F_(m_, n_)}$", f"$m=\\ro{{{R(m_)}}}$, $n=\\ro{{{R(n_)}}}$.") for m_, n_ in fs]
    l1 += [("M", "$f(x)=7-3x$", "$m=\\ro{-3}$, $n=\\ro{7}$."), ("M", "$f(x)=\\dfrac{x-4}{2}$", "$m=\\ro{\\dfrac{1}{2}}$, $n=\\ro{-2}$."),
           ("A", "$2x+3y=6$ (escribe $y=f(x)$)", "$y=-\\dfrac{2}{3}x+2$: $m=\\ro{-\\dfrac{2}{3}}$, $n=\\ro{2}$."), ("A", "$y-5=4(x+1)$", "$y=4x+9$: $m=\\ro{4}$, $n=\\ro{9}$.")]
    K.seccion("Pendiente y coeficiente de posición", S(1), "representacion", "Identifica la pendiente $m$ y el coeficiente de posición $n$.", l1, hab="Representar")
    l2 = []
    for m_, n_ in fs + [(3, -6), (-5, 10), (Rt(1, 3), 2), (-6, -3), (2, -8), (-4, 2), (Rt(3, 2), -6), (7, 14), (-1, -1), (Rt(-1, 4), 3), (8, 4), (-3, -9)]:
        if m_ == 0:
            continue
        x0 = -sp.Rational(n_) / m_
        l2.append(("B" if sp.Rational(x0).q == 1 and sp.Rational(m_).q == 1 else "M", f"$f(x)={F_(m_, n_)}$",
                   f"Eje $Y$: $\\ro{{(0,{R(n_)})}}$; eje $X$: $\\ro{{({R(x0)},0)}}$."))
    K.seccion("Intersecciones con los ejes", S(2), "practica", "Calcula los puntos de intersección con los ejes coordenados.", l2, hab="Resolver problemas")
    l3 = [("B", f"$f(x)={F_(m_, n_)}$", f"\\ro{{{'Creciente' if m_ > 0 else 'Decreciente'}}}, porque $m={R(m_)}{'>' if m_ > 0 else '<'}0$.") for m_, n_ in fs[:10]]
    l3 += [("M", "Ordena de menor a mayor inclinación: $y=3x$, $y=\\dfrac{1}{2}x$, $y=-5x$.", "Por $|m|$: \\ro{$\\dfrac{1}{2}x$, $3x$, $-5x$}."),
           ("M", "¿Para qué valores de $k$ la función $f(x)=(k-2)x+1$ es creciente?", "$k-2>0$: \\ro{$k>2$}."),
           ("A", "¿Para qué valores de $k$ la función $f(x)=(3-k)x+k$ es decreciente? ¿Y constante?", "Decreciente si \\ro{$k>3$}; constante si \\ro{$k=3$}."),
           ("A", "Si $f$ es afín, $f(1)=4$ y $f(3)=0$, ¿es creciente o decreciente? Justifica.", "$m=\\dfrac{0-4}{3-1}=-2<0$: \\ro{decreciente}.")]
    K.seccion("Crecimiento y decrecimiento", S(3), "practica", "Indica si la función es creciente, decreciente o constante y justifica.", l3, hab="Argumentar")
    l4 = []
    for m_, n_, v0, k_ in [(2, 1, 4, 7), (-3, 4, 2, -5), (6, 0, -1, 3), (Rt(1, 3), 1, 9, 2), (-5, 2, 1, -8), (1, -6, 10, 0), (-4, -1, -2, 3), (Rt(2, 5), -2, 5, 2),
                           (-2, 5, 3, 1), (3, -1, -2, 8), (Rt(1, 2), 4, 6, 0), (-1, 7, 0, -3), (4, 3, Rt(1, 2), 11), (Rt(-3, 4), 2, 8, 5), (5, -10, 2, 0), (-3, 6, -1, 0)]:
        f_ = m_ * x + n_
        pre = sp.solve(sp.Eq(f_, k_), x)[0]
        l4.append(("B" if sp.Rational(m_).q == 1 else "M", f"Para $f(x)={F_(m_, n_)}$, calcula $f({R(v0)})$ y la preimagen de ${k_}$.",
                   f"$f({R(v0)})=\\ro{{{R(f_.subs(x, v0))}}}$; preimagen de ${k_}$: $x=\\ro{{{R(pre)}}}$."))
    l4 += [("M", "¿Cuál es el dominio y el recorrido de $f(x)=-2x+5$?", "Dominio \\ro{$\\mathbb{Q}$} (todos los números); recorrido \\ro{$\\mathbb{Q}$}."),
           ("M", "¿Cuál es el recorrido de $f(x)=4$?", "\\ro{$\\{4\\}$}."),
           ("A", "Si $f(x)=2x-1$ con dominio $\\{0,1,2,3\\}$, ¿cuál es su recorrido?", "$\\ro{\\{-1,1,3,5\\}}$."),
           ("A", "Si $f(x)=3x+1$ y $f(a)=f(5)$, ¿cuánto vale $a$? ¿Por qué?", "$a=\\ro{5}$: una función afín con $m\\ne0$ no repite imágenes.")]
    K.seccion("Imagen, preimagen, dominio y recorrido", S(4), "practica", "Responde para cada función.", l4, cols=1, cols_sol=1, hab="Resolver problemas")
    l5 = []
    for k_, v0 in [(3, 4), (-2, 5), (Rt(1, 2), 10), (Rt(-4, 3), 6), (6, -1), (-1, -7)]:
        l5.append(("B", f"Para $f(x)={P(k_ * x)}$, calcula $f({v0})$ e indica si pasa por el origen.", f"$f({v0})=\\ro{{{R(k_ * v0)}}}$; \\ro{{sí}} pasa por $(0,0)$."))
    for (x1, y1) in [(2, 6), (5, -10), (4, 2), (-3, 12), (8, 6)]:
        mm = Rt(y1, x1)
        l5.append(("M", f"Una función lineal pasa por $({x1},{y1})$. Escribe $f(x)$.", f"$m=\\dfrac{{{y1}}}{{{x1}}}$: $f(x)=\\ro{{{P(mm * x)}}}$."))
    l5 += [("M", "¿Es lineal $f(x)=3x+2$? Justifica.", "\\ro{No}: $f(0)=2\\ne0$; es afín."),
           ("A", "Si $f$ es lineal y $f(3)=12$, ¿cuánto vale $f(5)$?", "$m=4$: $f(5)=\\ro{20}$."),
           ("A", "Muestra que si $f$ es lineal, $f(a+b)=f(a)+f(b)$.", "$m(a+b)=ma+mb$: \\ro{se cumple}.")]
    K.seccion("Función lineal", S(5), "practica", "Trabaja con funciones lineales $f(x)=mx$.", l5, cols=1, cols_sol=1, hab="Resolver problemas")
    l6 = [("B", f"$f(x)={k_}$: calcula $f(-2)$, $f(0)$ y $f(7)$.", f"\\ro{{Todas valen ${k_}$}}.") for k_ in [3, -5, 0]]
    l6 += [("B", "¿Cuál es la pendiente de $f(x)=-4$?", "$m=\\ro{0}$."), ("B", "¿Dónde corta al eje $Y$ la función $f(x)=6$?", "En $\\ro{(0,6)}$."),
           ("M", "¿Corta al eje $X$ la función $f(x)=2$? Justifica.", "\\ro{No}: $f(x)=2\\ne0$ para todo $x$; es una recta horizontal."),
           ("M", "¿Cuál es la preimagen de $4$ en $f(x)=4$? ¿Y la de $1$?", "De $4$: \\ro{todos los números}; de $1$: \\ro{ninguno}."),
           ("M", "Un estacionamiento cobra $\\$3{.}000$ por día sin importar las horas. Escribe la función y su gráfica.", "$C(h)=\\ro{3{.}000}$: recta horizontal."),
           ("A", "¿Para qué valor de $k$ la función $f(x)=(2k-6)x+k$ es constante? ¿Cuál es esa constante?", "$k=\\ro{3}$; $f(x)=\\ro{3}$."),
           ("A", "¿Es la recta $x=2$ el gráfico de una función constante? Justifica.", "\\ro{No}: es vertical; ni siquiera es función.")]
    K.seccion("Función constante", S(6), "practica", "Trabaja con funciones constantes $f(x)=n$.", l6, cols=1, cols_sol=1, hab="Representar")
    l7 = []
    for (x1, y1), (x2, y2) in [((0, 1), (2, 5)), ((1, 4), (3, 0)), ((0, -3), (4, 5)), ((2, 3), (6, 5)), ((-1, 2), (1, 8)), ((0, 5), (5, 0)),
                               ((3, 7), (5, 11)), ((-2, -1), (2, 1)), ((1, 1), (4, -5)), ((0, 2), (3, 2))]:
        mm = Rt(y2 - y1, x2 - x1)
        nn_ = y1 - mm * x1
        l7.append(("M" if (x1 and x2) else "B", f"Determina la función afín que pasa por $({x1},{y1})$ y $({x2},{y2})$.",
                   f"$m=\\dfrac{{{y2}-({y1})}}{{{x2}-({x1})}}={R(mm)}$: $f(x)=\\ro{{{F_(mm, nn_)}}}$."))
    l7 += [("A", "Una función afín tiene pendiente $-3$ y pasa por $(2,1)$. Escríbela.", "$n=1+6=7$: $f(x)=\\ro{-3x+7}$."),
           ("A", "Si $f$ es afín, $f(0)=4$ y $f(2)=10$, calcula $f(5)$.", "$f(x)=3x+4$: $f(5)=\\ro{19}$."),
           ("A", "¿Están alineados $(0,1)$, $(2,5)$ y $(5,11)$? Justifica.", "$f(x)=2x+1$ y $f(5)=11$: \\ro{sí}.")]
    K.seccion("Función a partir de puntos", S(7), "practica", "Calcula la pendiente $m=\\dfrac{y_2-y_1}{x_2-x_1}$ y luego el coeficiente de posición.", l7, cols=1, cols_sol=1, hab="Resolver problemas")
    l8 = [("M", "Un taxi cobra $\\$800$ de bajada de bandera y $\\$500$ por km. Escribe $C(k)$ y calcula el costo de $7$ km.", "$C(k)=\\ro{500k+800}$; $C(7)=\\ro{\\$4{.}300}$."),
          ("M", "Una vela de $24$ cm se consume $3$ cm por hora. Escribe $h(t)$ y calcula cuándo se apaga.", "$h(t)=\\ro{24-3t}$; se apaga a las \\ro{$8$ horas}."),
          ("M", "Un plan de celular cuesta $\\$9{.}000$ fijos más $\\$40$ por minuto. Escribe $C(m)$ e interpreta $m$ y $n$.", "$C(m)=\\ro{40m+9{.}000}$: $40$ es el costo por minuto; $9{.}000$, el cargo fijo."),
          ("M", "Un estanque tiene $1{.}200$ L y se vacía a $15$ L por minuto. ¿En cuánto tiempo quedan $450$ L?", "$1{.}200-15t=450\\Rightarrow\\ro{50}$ minutos."),
          ("M", "Un vendedor gana $\\$400{.}000$ fijos más un $5\\%$ de sus ventas $v$. Escribe $S(v)$ y calcula su sueldo si vende $\\$2{.}000{.}000$.", "$S(v)=\\ro{0{,}05v+400{.}000}$; $\\ro{\\$500{.}000}$."),
          ("A", "Una empresa A cobra $\\$20{.}000$ más $\\$150$ por km; otra B, $\\$300$ por km. ¿Desde cuántos km conviene A?", "$20{.}000+150k<300k\\Rightarrow k>133{,}\\overline{3}$: \\ro{desde $134$ km}."),
          ("A", "La temperatura baja $6^\\circ$C por cada km de altura. Si a nivel del mar hay $20^\\circ$C, ¿a qué altura hay $-4^\\circ$C?", "$T(h)=20-6h=-4\\Rightarrow\\ro{4}$ km."),
          ("A", "Un resorte mide $10$ cm y se alarga $2$ cm por cada kg colgado. ¿Cuánto mide con $3{,}5$ kg? ¿Qué peso lo deja en $25$ cm?", "$L=10+2p$: \\ro{$17$ cm}; \\ro{$7{,}5$ kg}."),
          ("B", "Un kilo de pan cuesta $\\$1{.}500$. Escribe el costo $C(k)$ de $k$ kilos. ¿Es lineal o afín?", "$C(k)=\\ro{1{.}500k}$: \\ro{lineal}."),
          ("B", "Un gimnasio cobra $\\$15{.}000$ de matrícula y $\\$20{.}000$ al mes. Escribe el costo de $x$ meses.", "$C(x)=\\ro{20{.}000x+15{.}000}$.")]
    K.seccion("Problemas con funciones afines", S(8), "problema_rutinario", "Modela con una función afín y responde.", l8, cols=1, cols_sol=1, hab="Modelar")

    # teoría
    K.bloque(S(1), "Función afín",
             "Una \\textbf{función afín} tiene la forma $f(x)=mx+n$. La \\textbf{pendiente} $m$ indica cuánto cambia $f(x)$ cuando $x$ aumenta en $1$ (la inclinación de la recta); el \\textbf{coeficiente de posición} $n$ es el valor de $f(0)$, donde la recta corta al eje $Y$. Su gráfica es una \\textbf{recta}; su dominio y su recorrido son todos los números (en este nivel, $\\mathbb{Q}$).",
             "f(x)=mx+n", [("$f(x)=-2x+5$", "Pendiente $m=\\ro{-2}$; coeficiente de posición $n=\\ro{5}$.")],
             observacion=["Si $n=0$, la función es \\textbf{lineal}; si $m=0$, es \\textbf{constante}."], n_ej=8)
    K.bloque(S(2), "Intersecciones con los ejes",
             "Con el eje $Y$: se evalúa $f(0)=n$, y el punto es $(0,n)$. Con el eje $X$: se resuelve $f(x)=0$, es decir, $x=-\\dfrac{n}{m}$, y el punto es $\\left(-\\dfrac{n}{m},0\\right)$.",
             "", [("$f(x)=-2x+5$", "$f(0)=5$: $\\ro{(0,5)}$. $-2x+5=0\\Rightarrow x=2{,}5$: $\\ro{(2{,}5;\\ 0)}$.")], n_ej=8)
    K.bloque(S(3), "Crecimiento y decrecimiento",
             "Si $m>0$ la función es \\textbf{creciente} ($f(x)$ aumenta cuando $x$ aumenta); si $m<0$ es \\textbf{decreciente}; si $m=0$ es \\textbf{constante}. Mientras mayor es $|m|$, más inclinada es la recta.",
             "", [("$f(x)=-2x+5$", "$m=-2<0$: \\ro{decreciente}."), ("$f(x)=3x$", "$m=3>0$: \\ro{creciente}.")], n_ej=8)
    K.bloque(S(4), "Imagen y preimagen",
             "La \\textbf{imagen} de un número se obtiene evaluando; la \\textbf{preimagen} de $k$ se obtiene resolviendo $f(x)=k$.",
             "", [("$f(x)=-2x+5$: imagen de $3$ y preimagen de $1$.", "$f(3)=\\ro{-1}$; $-2x+5=1\\Rightarrow x=\\ro{2}$.")], n_ej=6, cols=1)
    K.bloque(S(5), "Función lineal",
             "Una \\textbf{función lineal} es de la forma $f(x)=mx$: es afín con $n=0$, su gráfica es una recta que \\textbf{pasa por el origen} y modela la proporcionalidad directa ($m$ es la constante de proporcionalidad).",
             "f(x)=mx", [("$f(x)=3x$", "$f(0)=0$; $f(2)=6$; pasa por \\ro{$(0,0)$} y es creciente.")], n_ej=6, cols=1)
    K.bloque(S(6), "Función constante",
             "Una \\textbf{función constante} es de la forma $f(x)=n$: todas las imágenes son iguales. Su gráfica es una recta \\textbf{horizontal} que corta al eje $Y$ en $(0,n)$; su recorrido es $\\{n\\}$ y su pendiente es $0$.",
             "f(x)=n", [("$f(x)=3$", "$f(-5)=f(0)=f(8)=\\ro{3}$; recorrido $\\ro{\\{3\\}}$.")], n_ej=6, cols=1)
    K.bloque(S(7), "Función a partir de dos puntos",
             "Si la recta pasa por $(x_1,y_1)$ y $(x_2,y_2)$, su pendiente es la razón de cambio $m=\\dfrac{y_2-y_1}{x_2-x_1}$. Luego se calcula $n$ reemplazando un punto en $y=mx+n$.",
             "m=\\dfrac{y_2-y_1}{x_2-x_1}", [("Pasa por $(0,1)$ y $(2,5)$.", "$m=\\dfrac{5-1}{2-0}=2$ y $n=1$: $f(x)=\\ro{2x+1}$.")], n_ej=6, cols=1)
    K.bloque(S(8), "Resolución de problemas", "",
             problemas=("Un taxi cobra $\\$800$ de bajada de bandera y $\\$500$ por km. ¿Cuánto cuesta un viaje de $7$ km?",
                        ["Se pide el costo de $7$ km.", "Cargo fijo $n=800$; costo por km $m=500$.", "$C(k)=500k+800$; $C(7)=3{.}500+800=4{.}300$.",
                         "$\\$4{.}300$ es mayor que el cargo fijo, como se esperaba. Cuesta \\ro{$\\$4{.}300$}."]), n_ej=6)

    # ítems
    its = [(S(1), "B", "En $f(x)=-3x+7$, la pendiente y el coeficiente de posición son:", "$m=-3$, $n=7$", [("$m=7$, $n=-3$", "intercambia"), ("$m=3$, $n=7$", "olvida el signo"), ("$m=-3$, $n=0$", "cree que es lineal")], "Representar"),
           (S(1), "M", "En $2x+3y=6$, la pendiente es:", "$-\\dfrac{2}{3}$", [("$2$", "lee el coeficiente de $x$"), ("$\\dfrac{2}{3}$", "olvida el signo"), ("$-\\dfrac{3}{2}$", "invierte")], "Representar"),
           (S(1), "M", "En $f(x)=\\dfrac{x-4}{2}$, el coeficiente de posición es:", "$-2$", [("$-4$", "no divide"), ("$\\dfrac{1}{2}$", "da la pendiente"), ("$4$", "olvida el signo y no divide")], "Representar"),
           (S(2), "B", "La función $f(x)=2x-6$ corta al eje $X$ en:", "$(3,0)$", [("$(0,-6)$", "da el corte con $Y$"), ("$(-3,0)$", "error de signo"), ("$(6,0)$", "no divide por $2$")], "Resolver problemas"),
           (S(2), "B", "La función $f(x)=-4x+8$ corta al eje $Y$ en:", "$(0,8)$", [("$(2,0)$", "da el corte con $X$"), ("$(8,0)$", "invierte las coordenadas"), ("$(0,-4)$", "usa la pendiente")], "Resolver problemas"),
           (S(2), "M", "La función $f(x)=\\dfrac{1}{3}x+2$ corta al eje $X$ en:", "$(-6,0)$", [("$(6,0)$", "error de signo"), ("$\\left(-\\dfrac{2}{3},0\\right)$", "multiplica en vez de dividir"), ("$(0,2)$", "da el corte con $Y$")], "Resolver problemas"),
           (S(2), "A", "Si $f(x)=mx+4$ corta al eje $X$ en $(2,0)$, entonces $m$ es:", "$-2$", [("$2$", "error de signo"), ("$-\\dfrac{1}{2}$", "invierte"), ("$4$", "usa $n$")], "Resolver problemas"),
           (S(3), "B", "¿Cuál función es decreciente?", "$f(x)=5-2x$", [("$f(x)=2x-5$", "mira el signo de $n$"), ("$f(x)=3$", "es constante"), ("$f(x)=\\dfrac{x}{2}$", "es creciente")], "Representar"),
           (S(3), "M", "$f(x)=(k-2)x+1$ es creciente si:", "$k>2$", [("$k<2$", "invierte"), ("$k>0$", "olvida el $-2$"), ("$k=2$", "la hace constante")], "Argumentar"),
           (S(3), "M", "Si $f$ es afín, $f(1)=4$ y $f(3)=0$, entonces $f$ es:", "decreciente", [("creciente", "mira solo el $4$"), ("constante", "no calcula $m$"), ("lineal", "confunde")], "Argumentar"),
           (S(3), "A", "¿Cuál recta es más inclinada?", "$y=-5x$", [("$y=3x$", "compara sin valor absoluto"), ("$y=\\dfrac{1}{2}x+10$", "mira el coeficiente de posición"), ("$y=4$", "es horizontal")], "Argumentar"),
           (S(4), "B", "Si $f(x)=-2x+5$, entonces $f(3)$ es:", "$-1$", [("$11$", "error de signo"), ("$1$", "resta mal"), ("$-6$", "olvida el $5$")], "Resolver problemas"),
           (S(4), "M", "Si $f(x)=-2x+5$, la preimagen de $1$ es:", "$2$", [("$3$", "calcula $f(1)$"), ("$-2$", "error de signo"), ("$3$ y $-3$", "confunde con cuadrática")], "Resolver problemas"),
           (S(4), "A", "Si $f(x)=2x-1$ con dominio $\\{0,1,2,3\\}$, su recorrido es:", "$\\{-1,1,3,5\\}$", [("$\\{0,1,2,3\\}$", "da el dominio"), ("$\\mathbb{Q}$", "no considera el dominio"), ("$\\{1,3,5,7\\}$", "suma $1$")], "Resolver problemas"),
           (S(5), "B", "¿Cuál función es lineal?", "$f(x)=-4x$", [("$f(x)=-4x+1$", "es afín"), ("$f(x)=4$", "es constante"), ("$f(x)=x^2$", "es cuadrática")], "Representar"),
           (S(5), "M", "Si $f$ es lineal y $f(3)=12$, entonces $f(5)$ es:", "$20$", [("$14$", "suma $2$"), ("$15$", "suma $3$"), ("$60$", "multiplica $12\\cdot5$")], "Resolver problemas"),
           (S(5), "M", "La gráfica de una función lineal:", "pasa siempre por el origen", [("es siempre creciente", "puede ser decreciente"), ("es horizontal", "confunde con constante"), ("corta al eje $Y$ en $(0,1)$", "confunde")], "Representar"),
           (S(6), "B", "La gráfica de $f(x)=-3$ es:", "una recta horizontal", [("una recta vertical", "confunde con $x=-3$"), ("una recta decreciente", "mira el signo"), ("un punto", "cree que es un solo valor")], "Representar"),
           (S(6), "M", "El recorrido de $f(x)=4$ es:", "$\\{4\\}$", [("$\\mathbb{Q}$", "confunde con afín"), ("$\\{0\\}$", "usa la pendiente"), ("$\\{0,4\\}$", "mezcla pendiente y constante")], "Representar"),
           (S(6), "A", "$f(x)=(2k-6)x+k$ es constante si $k$ vale:", "$3$", [("$6$", "no divide"), ("$-3$", "error de signo"), ("$0$", "anula $n$")], "Resolver problemas"),
           (S(7), "B", "La pendiente de la recta que pasa por $(0,1)$ y $(2,5)$ es:", "$2$", [("$\\dfrac{1}{2}$", "invierte la razón"), ("$4$", "no divide"), ("$3$", "suma mal")], "Resolver problemas"),
           (S(7), "M", "La función afín que pasa por $(1,4)$ y $(3,0)$ es:", "$f(x)=-2x+6$", [("$f(x)=2x+2$", "error de signo en $m$"), ("$f(x)=-2x+4$", "usa $n=4$"), ("$f(x)=-\\dfrac{1}{2}x+\\dfrac{9}{2}$", "invierte la razón")], "Resolver problemas"),
           (S(7), "A", "Una función afín tiene pendiente $-3$ y pasa por $(2,1)$. Es:", "$f(x)=-3x+7$", [("$f(x)=-3x+1$", "usa la ordenada como $n$"), ("$f(x)=-3x-5$", "error de signo"), ("$f(x)=2x+1$", "usa el punto como coeficientes")], "Resolver problemas"),
           (S(8), "B", "Un taxi cobra $\\$800$ fijos y $\\$500$ por km. ¿Qué función modela el costo?", "$C(k)=500k+800$", [("$C(k)=800k+500$", "intercambia"), ("$C(k)=1{.}300k$", "suma ambos"), ("$C(k)=500k$", "olvida el fijo")], "Modelar"),
           (S(8), "M", "Una vela de $24$ cm baja $3$ cm por hora. Se apaga a las:", "$8$ horas", [("$72$ horas", "multiplica"), ("$21$ horas", "resta"), ("$27$ horas", "suma")], "Modelar"),
           (S(8), "M", "Un estanque de $1{.}200$ L se vacía a $15$ L/min. Quedan $450$ L a los:", "$50$ min", [("$80$ min", "lo vacía entero"), ("$30$ min", "usa $450$ como lo que sale"), ("$110$ min", "suma")], "Modelar"),
           (S(8), "A", "A cobra $\\$20{.}000+\\$150$ por km y B $\\$300$ por km. A conviene desde:", "$134$ km", [("$133$ km", "no redondea hacia arriba"), ("$67$ km", "divide por $300$"), ("$100$ km", "estima")], "Modelar")]
    for sub, d_, e, ok, ds, h in its:
        K.sm(sub, d_, e, ok, ds, hab=h)
    vf = [(S(1), "B", "En $f(x)=4x-1$, la pendiente es $4$.", True, "Coeficiente de $x$."),
          (S(1), "M", "En $f(x)=5-x$, la pendiente es $5$.", False, "Es $-1$."),
          (S(2), "B", "Toda función afín corta al eje $Y$ en $(0,n)$.", True, "$f(0)=n$."),
          (S(2), "M", "$f(x)=3x-6$ corta al eje $X$ en $(-2,0)$.", False, "En $(2,0)$."),
          (S(3), "B", "Si $m<0$ la función es decreciente.", True, "Al aumentar $x$, $f(x)$ disminuye."),
          (S(3), "M", "$f(x)=-2+3x$ es decreciente porque tiene un $-2$.", False, "Es creciente: $m=3$."),
          (S(4), "M", "Si $f(x)=2x+3$, la preimagen de $7$ es $17$.", False, "Es $2$; $17$ es $f(7)$."),
          (S(4), "A", "Una función afín con $m\\ne0$ no repite imágenes.", True, "Si $ma+n=mb+n$, entonces $a=b$."),
          (S(5), "B", "Toda función lineal pasa por el origen.", True, "$f(0)=0$."),
          (S(5), "M", "$f(x)=2x+1$ es lineal.", False, "Es afín: $f(0)=1$."),
          (S(5), "A", "Si $f$ es lineal, $f(2a)=2f(a)$.", True, "$m\\cdot2a=2ma$."),
          (S(6), "B", "La pendiente de una función constante es $0$.", True, "No cambia."),
          (S(6), "M", "$f(x)=5$ corta al eje $X$.", False, "Es horizontal en $y=5$."),
          (S(7), "M", "La recta que pasa por $(1,3)$ y $(2,5)$ tiene pendiente $2$.", True, "$\\dfrac{5-3}{2-1}$."),
          (S(8), "M", "En $C(k)=500k+800$, el $800$ es el costo por kilómetro.", False, "Es el cargo fijo; $500$ es el costo por km."),
          (S(8), "A", "Un gimnasio con matrícula y mensualidad se modela con una función lineal.", False, "Es afín: la matrícula es el coeficiente de posición.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(1), "B", "Relaciona cada función con su tipo.",
         [("$f(x)=3x+2$", "afín"), ("$f(x)=-x$", "lineal"), ("$f(x)=7$", "constante"), ("$f(x)=x^2$", "no es afín")], ["inversa"])
    K.tp(S(2), "M", "Relaciona cada función con su intersección con el eje $X$.",
         [("$f(x)=2x-4$", "$(2,0)$"), ("$f(x)=x+3$", "$(-3,0)$"), ("$f(x)=-x+5$", "$(5,0)$"), ("$f(x)=3x$", "$(0,0)$")], ["$(0,5)$"])
    K.tp(S(3), "M", "Relaciona cada función con su comportamiento.",
         [("$f(x)=2x-1$", "creciente"), ("$f(x)=1-2x$", "decreciente"), ("$f(x)=-1$", "constante"), ("$f(x)=0{,}5x$", "creciente y lineal")], ["decreciente y lineal"])
    K.tp(S(8), "M", "Relaciona cada situación con su función.",
         [("Pan a $\\$1{.}500$ el kilo", "$1{.}500x$"), ("Taxi: $\\$800$ fijos y $\\$500$ por km", "$500x+800$"),
          ("Estacionamiento a $\\$3{.}000$ el día", "$3{.}000$"), ("Vela de $24$ cm que baja $3$ cm por hora", "$24-3x$")], ["$800x+500$"])

    ficha = {"numero": 4, "titulo": "Función afín, lineal y constante",
             "oa": {"numero": "10", "texto": "Mostrar que comprenden la función afín:\\begin{itemize}\\item generalizándola como la suma de una constante con una función lineal;\\item trasladando funciones lineales en el plano cartesiano;\\item determinando el cambio constante de un intervalo a otro, de manera gráfica y simbólica, de manera manual y/o con software educativo;\\item relacionándola con el interés simple;\\item utilizándola para resolver problemas de la vida diaria y de otras asignaturas.\\end{itemize}"},
             "objetivo": "Diferenciar entre funciones afines, lineales y constantes, evaluarlas, determinar sus intersecciones con los ejes, su dominio y recorrido, y usarlas para resolver problemas.",
             "indicadores": ["Identifican la pendiente y el coeficiente de posición.", "Calculan las intersecciones con los ejes.",
                             "Determinan si la función es creciente, decreciente o constante.", "Calculan imágenes y preimágenes.",
                             "Distinguen funciones afines, lineales y constantes.", "Determinan una función afín a partir de dos puntos.",
                             "Resuelven problemas que se modelan con funciones afines."],
             "definicion": "Una \\textbf{función afín} es $f(x)=mx+n$; si $n=0$ es \\textbf{lineal} y si $m=0$ es \\textbf{constante}.",
             "ejemplo": "$f(x)=-2x+5$: decreciente, corta al eje $Y$ en $(0,5)$ y al eje $X$ en $(2{,}5;\\ 0)$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "8B", "funcion_lineal_y_afin", "I", "Función afín, lineal y constante", "OA 10",
                      "Mostrar que comprenden la función afín: generalizándola como la suma de una constante con una función lineal; trasladando funciones lineales en el plano cartesiano; determinando el cambio constante de un intervalo a otro, de manera gráfica y simbólica, de manera manual y/o con software educativo; relacionándola con el interés simple; utilizándola para resolver problemas de la vida diaria y de otras asignaturas.",
                      "Función afín, lineal y constante.", K.carpeta, subs))


if __name__ == "__main__":
    ecuaciones()
    inecuaciones()
    relaciones()
    afin()
