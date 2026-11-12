"""Álgebra 3.º medio · Función exponencial y Función logarítmica (OA 3, Formación General).

Fuente: guías teórico-prácticas del docente (código LaTeX), extraídas a fuentes/guias_3m_exp_log.json:
los 64 ejercicios de desarrollo de cada guía (con su habilidad, dificultad y solución) y sus 20 preguntas
de cierre. Se completan con ejercicios generados (respuestas calculadas). Uso:  python3 herramientas/fabricas/algebra_3m.py"""
import json
import os
import re
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, R, registrar, entrada  # noqa: E402
from algebra_2m import n as NUM  # noqa: E402

Rt = sp.Rational
FUENTE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fuentes", "guias_3m_exp_log.json"), encoding="utf-8"))
DIF = {"Básica": "B", "Baja": "B", "Media": "M", "Alta": "A"}
OA_TXT = ("Aplicar modelos matemáticos que describen fenómenos o situaciones de crecimiento y decrecimiento, que involucran las funciones "
          "exponencial y logarítmica, de forma manuscrita, con uso de herramientas tecnológicas y promoviendo la búsqueda, selección, "
          "contrastación y verificación de información en ambientes digitales y redes sociales.")


def limpia(t):
    """LaTeX de la guía -> convenciones del repositorio (\\dfrac, coma decimal, miles con {.})."""
    t = t.replace("\\textbf{Resolución.} ", "").replace("\\textbf{Justificación.} ", "")
    t = re.sub(r"\\d?frac(\d)(\d)", r"\\dfrac{\1}{\2}", t)
    t = re.sub(r"\\d?frac(\d)\{", r"\\dfrac{\1}{", t)
    t = re.sub(r"\\d?frac\s?([A-Za-z])\s?([A-Za-z])", r"\\dfrac{\1}{\2}", t)
    t = re.sub(r"(?<![\\\w])frac", "frac", t)
    t = t.replace("\\frac{", "\\dfrac{")
    t = re.sub(r"(\d)\\,(\d{3})", r"\1{.}\2", t)
    t = re.sub(r"(\d)\\,(\d{3})", r"\1{.}\2", t)
    t = re.sub(r"(\d)\.(\d)", r"\1{,}\2", t)
    t = t.replace("\\mathbb R", "\\mathbb{R}")
    return t


def de_guia(K, guia, leccion, asignar, instr="Desarrolla cada ejercicio en tu cuaderno."):
    """Agrega los 16 ejercicios de una lección de la guía, repartidos por subtema según asignar: {indice: subtema}."""
    L = FUENTE[guia]["lecciones"][leccion]
    sols = [s for s in FUENTE[guia]["sols"] if not s["n"].startswith("Alt")]
    sols = sols[16 * leccion:16 * leccion + 16]
    por_sub = {}
    for i, (e, s) in enumerate(zip(L["ej"], sols)):
        res = limpia(s["res"])
        ans = limpia(s["ans"])
        sol = res if ans.strip() in ("--", "") else f"\\ro{{{ans}}}. {res}"
        por_sub.setdefault(asignar[i], []).append((DIF[s["dif"]], limpia(e), sol, s["hab"]))
    for sub, lista in por_sub.items():
        K.seccion("Ejercicios de la guía docente", sub, "practica", instr, [t[:3] for t in lista], cols=1, cols_sol=1,
                  origen="guía teórico-práctica del docente")
        for e, t in zip(K.ej[-len(lista):], lista):
            e["habilidad"] = t[3]


def cierre(K, guia, leccion, subs, errores):
    """Las 5 preguntas de cierre como selección múltiple. errores: lista de 5 dicts {índice de opción: error}."""
    L = FUENTE[guia]["lecciones"][leccion]
    if FUENTE[guia]["keys"]:
        claves = FUENTE[guia]["keys"][leccion].replace(" ", "").split("-")
    else:
        alts = [s for s in FUENTE[guia]["sols"] if s["n"].startswith("Alt")]
        claves = [s["ans"] for s in alts[5 * leccion:5 * leccion + 5]]
    for q, cl, sub, er in zip(L["cierre"], claves, subs, errores):
        ok = "ABCD".index(cl)
        ops = [limpia(o) for o in q["opts"]]
        ops = [o if "$" in o or o.endswith(".") else o for o in ops]
        dis = [(ops[j], er[j]) for j in range(4) if j != ok]
        K.sm(sub, "B" if q["hab"] != "Argumentar" else "M", limpia(q["enun"]), ops[ok], dis, hab=q["hab"])


def INT(a_, b_, ca="]", cb="["):
    return f"\\left{ca}{a_},\\,{b_}\\right{cb}"


# ====================================================================================== LOGARÍTMICA
def logaritmica():
    cod = "3M-ALG-LOG"
    subs = ["Concepto de logaritmo y condiciones de existencia", "Función logarítmica básica", "Propiedades de los logaritmos",
            "Cambio de base, logaritmo decimal y natural", "Transformaciones de la función logarítmica", "Dominio, asíntota e intersecciones",
            "Ecuaciones logarítmicas", "Escalas logarítmicas y modelación"]
    K = Contenido(cod, "contenido/algebra/3M/funcion_logaritmica", "Función logarítmica", "Función logarítmica (OA 3)",
                  "Concepto, propiedades, gráfica y transformaciones, ecuaciones y modelos logarítmicos", "OA 3")
    S = lambda k_: f"{cod}-{k_:02d}"  # noqa: E731
    a1 = {i: S(1) for i in range(16)}
    a1.update({i: S(2) for i in (8, 9, 10, 11, 12, 15)})
    de_guia(K, "log", 0, a1)
    de_guia(K, "log", 1, {i: S(3) if i < 10 else S(4) for i in range(16)})
    de_guia(K, "log", 2, {i: S(6) if i in (0, 1, 6, 7, 8, 9, 11) else S(5) for i in range(16)})
    de_guia(K, "log", 3, {i: S(7) if i < 11 else S(8) for i in range(16)})

    # ---- generados
    ev = [(2, 32), (3, 81), (5, 125), (10, 1000), (2, Rt(1, 16)), (3, Rt(1, 9)), (4, 2), (8, 4), (27, 9), (Rt(1, 2), 8), (Rt(1, 3), 27), (9, Rt(1, 3)),
          (7, 1), (6, 6), (16, 8), (10, Rt(1, 100))]
    l1 = []
    for b_, N in ev:
        v = sp.nsimplify(sp.log(N) / sp.log(b_))
        d_ = "B" if v.is_Integer and v >= 0 else ("M" if v.is_Integer else "A")
        l1.append((d_, f"$\\log_{{{R(b_, False)}}}{R(N)}$" if sp.Rational(b_).q == 1 else f"$\\log_{{{R(b_, False)}}}{R(N)}$",
                   f"${R(b_)}^{{{R(v, False)}}}={R(N)}$: $\\ro{{{R(v)}}}$"))
    K.seccion("Evalúa el logaritmo", S(1), "practica", "Calcula el valor del logaritmo buscando el exponente.", l1, hab="Resolver problemas")
    eq = [("2^6=64", "\\log_2 64=6"), ("10^{-2}=0{,}01", "\\log 0{,}01=-2"), ("3^{-4}=\\dfrac{1}{81}", "\\log_3\\dfrac{1}{81}=-4"), ("49^{1/2}=7", "\\log_{49}7=\\dfrac{1}{2}"),
          ("\\left(\\dfrac{1}{2}\\right)^{3}=\\dfrac{1}{8}", "\\log_{1/2}\\dfrac{1}{8}=3"), ("e^0=1", "\\ln 1=0")]
    l1b = [("B" if i < 2 else "M", f"${e}$", f"$\\ro{{{l_}}}$") for i, (e, l_) in enumerate(eq)]
    l1b += [("B", "$\\log_5 25=2$", "$\\ro{5^2=25}$"), ("M", "$\\log_8 2=\\dfrac{1}{3}$", "$\\ro{8^{1/3}=2}$"), ("A", "$\\log_a 81=4$; halla $a$.", "$a^4=81$: $\\ro{a=3}$"),
             ("A", "$\\log_x 125=3$; halla $x$.", "$x^3=125$: $\\ro{x=5}$")]
    K.seccion("Forma exponencial y logarítmica", S(1), "representacion", "Escribe la igualdad en la otra forma (exponencial o logarítmica).", l1b, hab="Representar")
    ex = [("\\log_2(-4)", "no existe: argumento negativo"), ("\\log_0 5", "no existe: base $0$"), ("\\log_{-3}9", "no existe: base negativa"), ("\\log_1 1", "no existe: base $1$"),
          ("\\log_7 0", "no existe: argumento $0$"), ("\\log_{0{,}5}4", "existe y vale $-2$")]
    K.seccion("¿Existe el logaritmo?", S(1), "detecta_el_error", "Decide si el logaritmo existe en $\\mathbb{R}$ y justifica.",
              [("B" if i < 4 else "M", f"${e}$", f"\\ro{{{s}}}.") for i, (e, s) in enumerate(ex)], hab="Argumentar")
    fb = [2, 3, 10, Rt(1, 2), Rt(1, 5), 7, Rt(2, 3), Rt(5, 2)]
    l2 = []
    for b_ in fb:
        cre = b_ > 1
        l2.append(("B" if sp.Rational(b_).q == 1 else "M", f"$f(x)=\\log_{{{R(b_, False)}}}x$",
                   f"Dominio $\\left]0,+\\infty\\right[$; recorrido $\\mathbb{{R}}$; asíntota $x=0$; pasa por $(1,0)$ y $\\left({R(b_)},1\\right)$; \\ro{{{'creciente' if cre else 'decreciente'}}}."))
    l2 += [("M", "Ordena de menor a mayor: $\\log_2 5$, $\\log_2 3$, $\\log_2 9$.", "Base $>1$, creciente: $\\ro{\\log_2 3<\\log_2 5<\\log_2 9}$."),
           ("A", "Ordena de menor a mayor: $\\log_{1/2}5$, $\\log_{1/2}3$, $\\log_{1/2}9$.", "Decreciente: $\\ro{\\log_{1/2}9<\\log_{1/2}5<\\log_{1/2}3}$."),
           ("A", "Si $f(x)=\\log_a x$ pasa por $(16,2)$, halla $a$.", "$a^2=16$: $\\ro{a=4}$.")]
    K.seccion("Ficha de la función logarítmica", S(2), "representacion", "Construye la ficha: dominio, recorrido, asíntota, puntos de referencia y monotonía.", l2, cols=1, cols_sol=1, hab="Representar")
    pr = [("\\log_6 4+\\log_6 9", "\\log_6 36=2", "B"), ("\\log_2 48-\\log_2 3", "\\log_2 16=4", "B"), ("\\log_3 27^2", "2\\cdot3=6", "B"), ("\\log 25+\\log 4", "\\log 100=2", "B"),
          ("\\log_5 50-\\log_5 2", "\\log_5 25=2", "M"), ("2\\log_3 6-\\log_3 4", "\\log_3 9=2", "M"), ("\\log_2\\sqrt[3]{16}", "\\dfrac{4}{3}", "M"), ("\\dfrac{1}{2}\\log_4 16+\\log_4 2", "\\dfrac{3}{2}", "A"),
          ("\\log 8+\\log 125", "\\log 1000=3", "M"), ("3\\log_2 4-\\log_2 8", "6-3=3", "M")]
    K.seccion("Calcula con propiedades", S(3), "practica", "Calcula usando las propiedades de los logaritmos.", [(d_, f"${e}$", f"$\\ro{{{s}}}$") for e, s, d_ in pr], hab="Resolver problemas")
    dc = [("\\log_2(8x^2)", "3+2\\log_2x", "M"), ("\\log_3\\left(\\dfrac{9}{y}\\right)", "2-\\log_3y", "M"), ("\\log\\left(\\dfrac{x^3y}{100}\\right)", "3\\log x+\\log y-2", "A"),
          ("\\log_5(25\\sqrt{x})", "2+\\dfrac{1}{2}\\log_5x", "A"), ("3\\log_2x+\\log_2y", "\\log_2(x^3y)", "M"), ("\\log a-\\log b+\\log c", "\\log\\left(\\dfrac{ac}{b}\\right)", "M"),
          ("2\\log_3x-\\dfrac{1}{2}\\log_3y", "\\log_3\\left(\\dfrac{x^2}{\\sqrt{y}}\\right)", "A"), ("\\log_7 x+\\log_7(x+1)", "\\log_7(x^2+x)", "B")]
    K.seccion("Desarrolla o condensa", S(3), "representacion", "Desarrolla (o condensa) la expresión usando las propiedades.", [(d_, f"${e}$", f"$\\ro{{{s}}}$") for e, s, d_ in dc], hab="Representar")
    cb = [("\\log_3 10", "\\dfrac{\\log 10}{\\log 3}=\\dfrac{1}{\\log 3}", "M"), ("\\log_5 2", "\\dfrac{\\log 2}{\\log 5}", "B"), ("\\log_4 8", "\\dfrac{\\log_2 8}{\\log_2 4}=\\dfrac{3}{2}", "M"),
          ("\\log_9 27", "\\dfrac{\\log_3 27}{\\log_3 9}=\\dfrac{3}{2}", "M"), ("\\log 10^{-5}", "-5", "B"), ("\\ln e^7", "7", "B"), ("e^{\\ln 4}", "4", "M"), ("10^{\\log 3}", "3", "M"),
          ("\\log_2 3\\cdot\\log_3 8", "\\log_2 8=3", "A"), ("\\log_2 100 \\text{ (entre qué enteros)}", "6<\\log_2100<7", "A")]
    K.seccion("Cambio de base y logaritmos notables", S(4), "practica", "Calcula o expresa usando cambio de base.", [(d_, f"${e}$", f"$\\ro{{{s}}}$") for e, s, d_ in cb], hab="Resolver problemas")
    tr = [(1, 2, 3, 1), (1, 3, -2, 4), (2, 2, 0, -1), (-1, 2, 1, 0), (1, 10, 5, 2), (-3, 3, -1, 2), (Rt(1, 2), 4, 2, -3), (2, Rt(1, 2), 0, 1)]

    def lg(A, b_, h, k):
        Atx = "" if A == 1 else ("-" if A == -1 else R(A))
        arg = "x" if h == 0 else f"x{'-' if h > 0 else '+'}{abs(h)}"
        ktx = "" if k == 0 else f"{'+' if k > 0 else '-'}{abs(k)}"
        return f"{Atx}\\log_{{{R(b_, False)}}}({arg}){ktx}" if h else f"{Atx}\\log_{{{R(b_, False)}}}x{ktx}"
    l5 = []
    for A, b_, h, k in tr:
        cre = (b_ > 1) == (A > 0)
        desc = []
        if h:
            desc.append(f"{abs(h)} a la {'derecha' if h > 0 else 'izquierda'}")
        if k:
            desc.append(f"{abs(k)} hacia {'arriba' if k > 0 else 'abajo'}")
        if A < 0:
            desc.append("reflexión respecto del eje $x$")
        if abs(A) != 1:
            desc.append(("estiramiento" if abs(A) > 1 else "compresión") + f" vertical por ${R(abs(A))}$")
        l5.append(("B" if A == 1 else ("M" if A in (-1, 2) else "A"), f"$f(x)={lg(A, b_, h, k)}$",
                   f"Desde $\\log_{{{R(b_, False)}}}x$: {', '.join(desc)}. Asíntota $x={h}$; \\ro{{{'creciente' if cre else 'decreciente'}}}."))
    K.seccion("Transformaciones", S(5), "representacion", "Describe las transformaciones respecto de la función básica, la asíntota y la monotonía.", l5, cols=1, cols_sol=1, hab="Representar")
    l6 = []
    for A, b_, h, k in tr:
        x0 = h + sp.Rational(b_)**(Rt(-k, 1) / A)
        if h >= 0:
            yi = "no corta al eje $y$"
        else:
            v = sp.nsimplify(sp.log(-h) / sp.log(b_))
            yv = R(A * v + k) if v.is_Rational else lg(A, b_, 0, k).replace("x", str(-h))
            yi = f"corta al eje $y$ en $\\left(0,{yv}\\right)$"
        l6.append(("M" if x0.is_Rational else "A", f"$f(x)={lg(A, b_, h, k)}$",
                   f"Dominio $\\ro{{{INT(h, '+\\infty')}}}$; asíntota $\\ro{{x={h}}}$; corta al eje $x$ en $\\ro{{\\left({RZ(x0)},0\\right)}}$; {yi}."))
    K.seccion("Dominio, asíntota e intersecciones", S(6), "practica", "Determina dominio, asíntota vertical e intersecciones con los ejes.", l6, cols=1, cols_sol=1, hab="Resolver problemas")
    l6b = [("B", "$f(x)=\\log_3(x-7)$", "$\\ro{x>7}$"), ("B", "$f(x)=\\log(x+4)$", "$\\ro{x>-4}$"), ("M", "$f(x)=\\log_2(2x-6)$", "$2x-6>0$: $\\ro{x>3}$"), ("M", "$f(x)=\\log_5(10-x)$", "$\\ro{x<10}$"),
           ("A", "$f(x)=\\log(x^2-9)$", "$\\ro{x<-3\\ \\text{o}\\ x>3}$"), ("A", "$f(x)=\\log_2(x^2+1)$", "$\\ro{\\mathbb{R}}$")]
    K.seccion("Dominio", S(6), "practica", "Determina el dominio de la función.", l6b, hab="Resolver problemas")
    ec = [("\\log_2(x+3)=4", "x=13", "B"), ("\\log_3(2x+1)=2", "x=4", "B"), ("\\log(x-5)=1", "x=15", "B"), ("\\log_5(x^2)=2", "x=\\pm5", "M"),
          ("\\log_2(x-1)=-2", "x=\\dfrac{5}{4}", "M"), ("\\log_4 x=\\dfrac{3}{2}", "x=8", "M"), ("\\log_2 x+\\log_2(x+2)=3", "x=2\\ (\\text{se descarta }-4)", "A"),
          ("\\log x+\\log(x-3)=1", "x=5\\ (\\text{se descarta }-2)", "A"), ("\\log_3(x+6)-\\log_3 x=1", "x=3", "A"), ("\\log_2(x^2-x)=\\log_2 6", "x=3\\ \\text{o}\\ x=-2", "A"),
          ("\\ln(x+1)=0", "x=0", "B"), ("2\\log_3 x=\\log_3(5x-6)", "x=2\\ \\text{o}\\ x=3", "A")]
    for t_, s_, d_ in ec:
        pass
    K.seccion("Ecuaciones logarítmicas", S(7), "practica", "Resuelve la ecuación y verifica las restricciones.", [(d_, f"${t_}$", f"$\\ro{{{s_}}}$") for t_, s_, d_ in ec], hab="Resolver problemas")
    md = [("M", "Calcula el pH de una solución con $[H^+]=10^{-9}$. ¿Es ácida o básica?", "$\\mathrm{pH}=9$: \\ro{básica}."),
          ("M", "Una solución tiene pH $2$. ¿Cuál es su $[H^+]$?", "$\\ro{10^{-2}}$ mol/L."),
          ("M", "Con $L=10\\log(I/I_0)$, ¿cuántos decibeles tiene un sonido con $I=10^6I_0$?", "$\\ro{60}$ dB."),
          ("A", "Si un sonido aumenta $20$ dB, ¿por cuánto se multiplica su intensidad?", "$10^2$: \\ro{por $100$}."),
          ("A", "En la escala de Richter $M=\\log(A/A_0)$. ¿Cuántas veces mayor es la amplitud de un sismo de magnitud $7$ que la de uno de $5$?", "$10^2=\\ro{100}$ veces."),
          ("A", "Un capital crece según $C(t)=1000\\cdot1{,}05^t$. Expresa el tiempo para llegar a $3000$.", "$t=\\ro{\\dfrac{\\log 3}{\\log 1{,}05}}\\approx22{,}5$ años."),
          ("A", "Una población $P(t)=500\\cdot2^{t/3}$ ($t$ en horas). ¿Cuándo llega a $4000$?", "$2^{t/3}=8$: $\\ro{t=9}$ horas."),
          ("M", "Una sustancia decae según $Q(t)=80\\cdot\\left(\\dfrac{1}{2}\\right)^{t}$. ¿Cuándo quedan $5$ g?", "$\\left(\\dfrac12\\right)^t=\\dfrac{1}{16}$: $\\ro{t=4}$.")]
    K.seccion("Problemas con logaritmos", S(8), "problema_rutinario", "Resuelve usando logaritmos.", md, cols=1, cols_sol=1, hab="Modelar")

    # ---- teoría (desde la guía)
    K.bloque(S(1), "Concepto de logaritmo y condiciones de existencia", "Los logaritmos aparecen cuando conocemos el resultado de una potencia y necesitamos determinar el \\textbf{exponente}. En $\\log_a b=c$, $a$ es la base, $b$ el argumento y $c$ el logaritmo. La base debe cumplir $a>0$ y $a\\ne1$, y el argumento debe ser estrictamente positivo.",
             "\\log_a b=c\\ \\Leftrightarrow\\ a^c=b", [("$5^3=125$", "$\\ro{\\log_5 125=3}$."), ("$\\log_3\\left(\\dfrac{1}{27}\\right)$", "$3^{-3}=\\dfrac{1}{27}$: $\\ro{-3}$.")],
             importante=["$\\log_a 1=0$ porque $a^0=1$, y $\\log_a a=1$ porque $a^1=a$.", "No existe $\\log_2(-8)$ ni $\\log_2 0$: el argumento debe ser positivo."], n_ej=8, cols=1)
    K.bloque(S(2), "Función logarítmica básica", "La función $f(x)=\\log_a x$ tiene dominio $\\left]0,+\\infty\\right[$, recorrido $\\mathbb{R}$, corta al eje $x$ en $(1,0)$ y tiene asíntota vertical $x=0$; no corta al eje $y$. Es creciente si $a>1$ y decreciente si $0<a<1$. Es la inversa de $y=a^x$.",
             "f(x)=\\log_a x,\\quad a>0,\\ a\\ne1", [("$f(x)=\\log_{1/3}x$", "Base entre $0$ y $1$: \\ro{decreciente}; pasa por $(1,0)$.")], n_ej=6, cols=1)
    K.bloque(S(3), "Propiedades de los logaritmos", "Como los logaritmos son exponentes, las propiedades de las potencias se traducen en propiedades de los logaritmos. Permiten \\textbf{desarrollar} y \\textbf{condensar} expresiones.",
             "\\log_a(MN)=\\log_aM+\\log_aN;\\quad \\log_a\\left(\\dfrac{M}{N}\\right)=\\log_aM-\\log_aN;\\quad \\log_a(M^k)=k\\log_aM",
             [("$\\log_2\\left(\\dfrac{8x^3}{y}\\right)$", "$\\log_28+\\log_2x^3-\\log_2y=\\ro{3+3\\log_2x-\\log_2y}$."), ("$2\\log_3x+\\log_3y-\\log_3z$", "$\\ro{\\log_3\\left(\\dfrac{x^2y}{z}\\right)}$.")],
             importante=["No existe una propiedad para $\\log_a(M+N)$."], n_ej=8, cols=1)
    K.bloque(S(4), "Cambio de base, logaritmo decimal y natural", "$\\log x$ es el logaritmo decimal (base $10$) y $\\ln x$ el natural (base $e\\approx2{,}71828$). Con el cambio de base se calcula cualquier logaritmo con la calculadora.",
             "\\log_a b=\\dfrac{\\log_c b}{\\log_c a}", [("$\\log_2 7$", "$\\ro{\\dfrac{\\log 7}{\\log 2}}\\approx2{,}81$.")], importante=["$\\log_a(a^x)=x$ y $a^{\\log_a x}=x$ (para $x>0$)."], n_ej=6, cols=1)
    K.bloque(S(5), "Transformaciones de la función logarítmica", "En $f(x)=A\\log_b(x-h)+k$: $h$ traslada horizontalmente (el signo interior se lee al revés), $k$ verticalmente, $|A|$ estira o comprime y $A<0$ refleja respecto del eje $x$, invirtiendo la monotonía.",
             "f(x)=A\\log_b(x-h)+k", [("$g(x)=-2\\log_3(x+1)+4$", "Izquierda $1$, reflexión y estiramiento por $2$, arriba $4$; asíntota $x=-1$; \\ro{decreciente}.")], n_ej=6, cols=1)
    K.bloque(S(6), "Dominio, asíntota e intersecciones", "El argumento debe ser positivo: en $A\\log_b(x-h)+k$ el dominio es $x>h$ y la asíntota es $x=h$. El corte con el eje $x$ se obtiene igualando a cero; el corte con el eje $y$ existe solo si $0$ está en el dominio.",
             "", [("$f(x)=\\log_2(x-1)-3$", "$\\log_2(x-1)=3\\Rightarrow x-1=8$: corta en $\\ro{(9,0)}$; no corta al eje $y$.")], n_ej=6, cols=1)
    K.bloque(S(7), "Ecuaciones logarítmicas", "Se aísla el logaritmo y se pasa a forma exponencial, o se usan las propiedades para dejar un solo logaritmo a cada lado e igualar argumentos. Siempre se verifica que los argumentos queden positivos.",
             "\\log_aM=c\\Leftrightarrow M=a^c;\\qquad \\log_aM=\\log_aN\\Rightarrow M=N", [("$\\log_2x+\\log_2(x-2)=3$", "$x(x-2)=8\\Rightarrow x=4$ o $x=-2$; se descarta $-2$: $\\ro{x=4}$.")], n_ej=8, cols=1)
    K.bloque(S(8), "Escalas logarítmicas y modelación", "Las escalas logarítmicas comprimen rangos muy amplios: pH, decibeles, Richter. Además, al despejar el tiempo en un modelo exponencial aparece un logaritmo.",
             "\\mathrm{pH}=-\\log[H^+];\\qquad L=10\\log\\left(\\dfrac{I}{I_0}\\right)", [("$[H^+]=10^{-4}$", "$\\mathrm{pH}=-\\log10^{-4}=\\ro{4}$.")], n_ej=5, cols=1)

    # ---- ítems: preguntas de cierre de la guía
    E = [[{}, {}, {}, {}] for _ in range(4)]
    cierre(K, "log", 0, [S(1), S(1), S(1), S(2), S(1)], [
        ["", "intercambia base y exponente", "toma el resultado como base", "intercambia resultado y exponente"],
        ["olvida el signo del exponente", "cuenta mal el exponente", "", "confunde con el recíproco"],
        ["vale $0$", "", "vale $-2$", "vale $-1$"],
        ["el dominio es $\\left]0,+\\infty\\right[$", "no existe $\\log 0$", "base menor que $1$: decrece", ""],
        ["", "multiplica $5\\cdot3$", "suma $5+3$", "error de signo en el exponente"]])
    cierre(K, "log", 1, [S(3), S(3), S(3), S(4), S(3)], [
        ["suma mal", "", "multiplica $3\\cdot2$", "toma el argumento $8$"],
        ["error de signo en el cociente", "aplica el exponente a $y$", "confunde cociente de argumentos con cociente de logaritmos", ""],
        ["", "es correcta (producto)", "es correcta (potencia)", "es correcta (cociente)"],
        ["no aplica la inversa", "confunde $\\ln e^4$ con $\\ln 4$", "", "confunde con la base"],
        ["distribuye sobre la suma", "", "eleva la variable equivocada", "factoriza mal el coeficiente"]])
    cierre(K, "log", 2, [S(6), S(6), S(5), S(6), S(5)], [
        ["", "invierte la desigualdad", "incluye el $3$", "confunde con el recorrido"],
        ["error de signo en $h$", "", "confunde con la traslación vertical", "usa $k$"],
        ["confunde con una traslación", "confunde el coeficiente con la base", "olvida la reflexión", ""],
        ["suma $1+2$", "usa $2^2$ sin sumar $1$", "", "error de cálculo"],
        ["olvida la reflexión", "confunde con función constante", "", "confunde el dominio"]])
    cierre(K, "log", 3, [S(7), S(7), S(7), S(8), S(8)], [
        ["suma $3+4$", "calcula $16-3$", "olvida sumar $3$", ""],
        ["no revisa las restricciones", "error al factorizar", "", "error al resolver"],
        ["error de signo", "", "despeja mal", "no iguala argumentos"],
        ["", "olvida el signo de la fórmula", "no aplica el logaritmo", "confunde con el recíproco"],
        ["olvida multiplicar por $10$", "usa $\\log=1$", "no aplica el logaritmo", ""]])
    # ítems propios
    K.sm(S(1), "B", "El valor de $\\log_3 81$ es:", "$4$", [("$27$", "divide $81:3$"), ("$3$", "cuenta mal"), ("$9$", "saca raíz")], hab="Resolver problemas")
    K.sm(S(1), "M", "El valor de $\\log_8 4$ es:", "$\\dfrac{2}{3}$", [("$\\dfrac{1}{2}$", "divide $4:8$"), ("$2$", "divide $8:4$"), ("$\\dfrac{3}{2}$", "invierte")], hab="Resolver problemas")
    K.sm(S(1), "A", "Si $\\log_x 125=3$, entonces $x$ es:", "$5$", [("$375$", "multiplica"), ("$\\dfrac{125}{3}$", "divide"), ("$25$", "saca raíz cuadrada")], hab="Resolver problemas")
    K.sm(S(2), "M", "La función $f(x)=\\log_a x$ pasa por $(16,2)$. Entonces $a$ es:", "$4$", [("$8$", "divide $16:2$"), ("$2$", "usa la ordenada"), ("$256$", "eleva al cuadrado")], hab="Resolver problemas")
    K.sm(S(2), "B", "¿Qué punto pertenece a toda función $f(x)=\\log_a x$?", "$(1,0)$", [("$(0,1)$", "confunde con la exponencial"), ("$(0,0)$", "no existe $\\log 0$"), ("$(a,0)$", "$\\log_a a=1$")], hab="Representar")
    K.sm(S(3), "M", "$\\log_6 4+\\log_6 9$ es igual a:", "$2$", [("$\\log_6 13$", "suma los argumentos"), ("$1$", "error al evaluar"), ("$\\log_{12}36$", "suma las bases")], hab="Resolver problemas")
    K.sm(S(3), "A", "$2\\log_3 6-\\log_3 4$ es igual a:", "$2$", [("$\\log_3 8$", "no eleva el $6$"), ("$\\log_3 32$", "resta mal"), ("$1$", "error al evaluar")], hab="Resolver problemas")
    K.sm(S(4), "M", "Por cambio de base, $\\log_4 8$ es:", "$\\dfrac{3}{2}$", [("$2$", "divide $8:4$"), ("$\\dfrac{2}{3}$", "invierte"), ("$32$", "multiplica")], hab="Resolver problemas")
    K.sm(S(4), "A", "$\\log_2 3\\cdot\\log_3 8$ es igual a:", "$3$", [("$\\log_6 24$", "multiplica bases y argumentos"), ("$\\log_2 11$", "suma argumentos"), ("$1$", "simplifica mal")], hab="Resolver problemas")
    K.sm(S(5), "M", "La gráfica de $f(x)=\\log_2(x+3)-1$ se obtiene desde $\\log_2x$ trasladando:", "$3$ a la izquierda y $1$ hacia abajo", [("$3$ a la derecha y $1$ hacia abajo", "lee el signo interior al derecho"), ("$3$ a la izquierda y $1$ hacia arriba", "signo de $k$"), ("$1$ a la izquierda y $3$ hacia abajo", "intercambia")], hab="Representar")
    K.sm(S(6), "M", "El dominio de $f(x)=\\log_2(2x-6)$ es:", "$x>3$", [("$x>6$", "no divide por $2$"), ("$x>-3$", "error de signo"), ("$x\\ge3$", "incluye el borde")], hab="Resolver problemas")
    K.sm(S(7), "M", "La solución de $\\log_2(x+3)=4$ es:", "$13$", [("$5$", "suma $1$"), ("$8$", "multiplica $2\\cdot4$"), ("$16$", "olvida restar $3$")], hab="Resolver problemas")
    K.sm(S(7), "A", "Las soluciones válidas de $\\log x+\\log(x-3)=1$ son:", "solo $x=5$", [("$x=5$ y $x=-2$", "no revisa las restricciones"), ("solo $x=-2$", "descarta la equivocada"), ("$x=\\dfrac{13}{2}$", "suma en vez de multiplicar")], hab="Resolver problemas")
    K.sm(S(8), "A", "Un sismo de magnitud $7$ tiene amplitud mayor que uno de magnitud $5$ en un factor de:", "$100$", [("$2$", "resta las magnitudes"), ("$20$", "multiplica por $10$"), ("$1{,}4$", "divide $7:5$")], hab="Modelar")
    K.sm(S(8), "M", "Si la intensidad de un sonido se multiplica por $10$, su nivel en decibeles:", "aumenta $10$ dB", [("se multiplica por $10$", "ignora el logaritmo"), ("aumenta $1$ dB", "olvida el factor $10$"), ("se duplica", "confunde")], hab="Modelar")
    vf = [(S(1), "B", "$\\log_2 0=1$.", False, "$\\log_2 0$ no existe."), (S(1), "B", "$\\log_5 1=0$.", True, "$5^0=1$."), (S(1), "M", "$\\log_{-2}4=2$.", False, "La base debe ser positiva."),
          (S(2), "B", "La función $\\log_a x$ corta al eje $y$.", False, "$0$ no está en su dominio."), (S(2), "M", "$\\log_{1/2}x$ es decreciente.", True, "Base entre $0$ y $1$."),
          (S(3), "M", "$\\log(a+b)=\\log a+\\log b$.", False, "No hay propiedad para la suma."), (S(3), "M", "$\\log_2(x^5)=5\\log_2 x$ para $x>0$.", True, "Propiedad de la potencia."),
          (S(4), "B", "$\\ln e=1$.", True, "Base $e$."), (S(4), "M", "$\\log_3 50$ está entre $3$ y $4$.", True, "$27<50<81$."),
          (S(5), "M", "En $\\log_2(x-4)$ la gráfica se traslada $4$ a la izquierda.", False, "A la derecha."), (S(5), "A", "$-\\log_3 x$ es decreciente.", True, "La reflexión invierte la monotonía."),
          (S(6), "M", "La asíntota de $\\log_4(x+2)-5$ es $x=-2$.", True, "Argumento cero en $x=-2$."), (S(6), "M", "El recorrido de $3\\log_2(x-1)+2$ es $\\left]2,+\\infty\\right[$.", False, "Es $\\mathbb{R}$."),
          (S(7), "M", "Toda solución algebraica de una ecuación logarítmica es válida.", False, "Hay que revisar los argumentos."), (S(7), "B", "La solución de $\\log_3 x=2$ es $9$.", True, "$3^2=9$."),
          (S(8), "M", "Una solución con pH $3$ es más ácida que una con pH $5$.", True, "Tiene $100$ veces más $[H^+]$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(1), "B", "Relaciona cada logaritmo con su valor.", [("$\\log_2 8$", "$3$"), ("$\\log_3\\dfrac{1}{9}$", "$-2$"), ("$\\log 1$", "$0$"), ("$\\log_4 2$", "$\\dfrac{1}{2}$")], ["$4$"])
    K.tp(S(3), "M", "Relaciona cada expresión con su forma condensada.", [("$\\log x+\\log y$", "$\\log(xy)$"), ("$\\log x-\\log y$", "$\\log\\dfrac{x}{y}$"), ("$2\\log x$", "$\\log x^2$"), ("$\\dfrac{1}{2}\\log x$", "$\\log\\sqrt{x}$")], ["$\\log(x+y)$"])
    K.tp(S(6), "M", "Relaciona cada función con su asíntota vertical.", [("$\\log_2(x-3)$", "$x=3$"), ("$\\log_2(x+3)$", "$x=-3$"), ("$\\log_2x+3$", "$x=0$"), ("$\\log_2(x-1)+3$", "$x=1$")], ["$y=3$"])
    K.tp(S(8), "M", "Relaciona cada magnitud con su fórmula.", [("pH", "$-\\log[H^+]$"), ("nivel sonoro", "$10\\log\\dfrac{I}{I_0}$"), ("magnitud Richter", "$\\log\\dfrac{A}{A_0}$")], ["$\\ln(e^t)$"])

    ficha = {"numero": 2, "titulo": "Función logarítmica", "oa": {"numero": "3", "texto": OA_TXT},
             "objetivo": "Comprender el logaritmo como exponente, aplicar sus propiedades, analizar la función logarítmica y resolver ecuaciones y problemas con modelos logarítmicos.",
             "indicadores": ["Relacionan la forma exponencial con la logarítmica y evalúan logaritmos.", "Analizan la función logarítmica básica.", "Aplican propiedades y cambio de base.",
                             "Describen transformaciones, dominio, asíntota e intersecciones.", "Resuelven ecuaciones logarítmicas verificando restricciones.", "Modelan con escalas logarítmicas."],
             "definicion": "Para $a>0$, $a\\ne1$ y $b>0$: $\\log_a b=c\\Leftrightarrow a^c=b$.", "ejemplo": "$\\log_2 32=5$ porque $2^5=32$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "3M", "funciones_exponencial_y_logaritmica", "C", "Función logarítmica", "OA 3", OA_TXT, "Función logarítmica: propiedades, gráfica, ecuaciones y modelos.", K.carpeta, subs,
                      nota="Borrador: OA de la Formación General de 3° medio (Decreto 193/2019); falta contrastarlo con el Programa de Estudio."))


def RZ(v):
    v = sp.nsimplify(v)
    return R(v) if v.is_Rational else sp.latex(v).replace(" ", "")


# ====================================================================================== EXPONENCIAL
def exponencial():
    cod = "3M-ALG-FEXP"
    subs = ["Función exponencial básica", "Gráfica, asíntota y monotonía", "Transformaciones y parámetros", "Ecuaciones exponenciales",
            "Reconstrucción de modelos", "Crecimiento y decrecimiento porcentual", "Duplicación, vida media y número e"]
    K = Contenido(cod, "contenido/algebra/3M/funcion_exponencial", "Función exponencial", "Función exponencial (OA 3)",
                  "Anatomía, transformaciones, ecuaciones y modelos de crecimiento y decrecimiento", "OA 3")
    S = lambda k_: f"{cod}-{k_:02d}"  # noqa: E731
    de_guia(K, "exp", 0, {i: S(2) if i in (4, 5, 6, 7, 13, 14, 15) else S(1) for i in range(16)})
    de_guia(K, "exp", 1, {i: S(3) for i in range(16)})
    de_guia(K, "exp", 2, {i: S(4) if i < 8 or i in (14, 15) else S(5) for i in range(16)})
    de_guia(K, "exp", 3, {i: S(7) if i in (2, 3, 12, 13, 15) else S(6) for i in range(16)})

    ev = [(2, 5), (3, -2), (5, 0), (10, -3), (Rt(1, 2), -4), (Rt(2, 3), 2), (8, Rt(1, 3)), (16, Rt(3, 4)), (25, Rt(-1, 2)), (Rt(4, 9), Rt(1, 2)), (27, Rt(-2, 3)), (Rt(1, 8), Rt(-2, 3))]
    l1 = [("B" if sp.Rational(e_).q == 1 and e_ >= 0 else ("M" if sp.Rational(e_).q == 1 else "A"), f"${R(b_) if sp.Rational(b_).q == 1 else '\\left(' + R(b_) + '\\right)'}^{{{R(e_, False)}}}$",
           f"$\\ro{{{R(sp.Rational(b_)**sp.Rational(e_))}}}$") for b_, e_ in ev]
    K.seccion("Calcula potencias", S(1), "practica", "Calcula el valor de la potencia.", l1, hab="Resolver problemas")
    bas = [("f(x)=7^x", "\\ro{Sí}: $7>0$ y $7\\ne1$."), ("f(x)=(-3)^x", "\\ro{No}: base negativa."), ("f(x)=1^x", "\\ro{No}: es constante."), ("f(x)=0{,}4^x", "\\ro{Sí}: $0<0{,}4<1$."),
           ("f(x)=x^3", "\\ro{No}: la variable está en la base (es potencia)."), ("f(x)=\\left(\\dfrac{3}{2}\\right)^x", "\\ro{Sí}.")]
    K.seccion("¿Es función exponencial?", S(1), "detecta_el_error", "Decide si la función es exponencial básica y justifica.", [("B" if i < 4 else "M", f"${e}$", s) for i, (e, s) in enumerate(bas)], hab="Argumentar")
    fb = [2, 5, Rt(1, 3), 10, Rt(3, 4), Rt(5, 2), Rt(1, 10), 4]
    l2 = [("B" if sp.Rational(b_).q == 1 else "M", f"$f(x)={R(b_) if sp.Rational(b_).q == 1 else '\\left(' + R(b_) + '\\right)'}^x$",
           f"Dominio $\\mathbb{{R}}$; recorrido $\\left]0,+\\infty\\right[$; asíntota $y=0$; puntos $\\left(-1,{R(1 / sp.Rational(b_))}\\right)$, $(0,1)$, $\\left(1,{R(b_)}\\right)$; \\ro{{{'creciente' if b_ > 1 else 'decreciente'}}}.") for b_ in fb]
    l2 += [("M", "Ordena de menor a mayor: $3^{-1}$, $3^{0{,}5}$, $3^{-2}$, $3^2$.", "Creciente: $\\ro{3^{-2}<3^{-1}<3^{0{,}5}<3^2}$."),
           ("A", "Ordena de menor a mayor: $0{,}5^{2}$, $0{,}5^{-1}$, $0{,}5^{0}$.", "Decreciente: $\\ro{0{,}5^2<0{,}5^0<0{,}5^{-1}}$.")]
    K.seccion("Ficha de la función exponencial", S(2), "representacion", "Construye la ficha de la función: dominio, recorrido, asíntota, puntos de referencia y monotonía.", l2, cols=1, cols_sol=1, hab="Representar")
    tr = [(1, 2, 1, 3), (2, 3, 0, -1), (-1, 2, 0, 4), (3, Rt(1, 2), -2, 0), (-2, 3, 1, 5), (Rt(1, 2), 4, 0, -2), (-1, Rt(1, 3), 0, 2), (4, 2, -1, -6)]

    def ex(A, b_, h, k):
        Atx = "" if A == 1 else ("-" if A == -1 else R(A) + "\\cdot ")
        btx = R(b_) if sp.Rational(b_).q == 1 else f"\\left({R(b_)}\\right)"
        exp_ = "x" if h == 0 else f"x{'-' if h > 0 else '+'}{abs(h)}"
        ktx = "" if k == 0 else f"{'+' if k > 0 else '-'}{abs(k)}"
        return f"{Atx}{btx}^{{{exp_}}}{ktx}"
    l3 = []
    for A, b_, h, k in tr:
        cre = (b_ > 1) == (A > 0)
        y0 = A * sp.Rational(b_)**(-h) + k
        rec = INT(k, "+\\infty") if A > 0 else INT("-\\infty", k)
        l3.append(("M" if A in (1, -1) else "A", f"$f(x)={ex(A, b_, h, k)}$",
                   f"Asíntota $\\ro{{y={k}}}$; recorrido $\\ro{{{rec}}}$; corta al eje $y$ en $\\ro{{\\left(0,{R(y0)}\\right)}}$; \\ro{{{'creciente' if cre else 'decreciente'}}}."))
    K.seccion("Analiza la función transformada", S(3), "practica", "Determina asíntota, recorrido, intersección con el eje $y$ y monotonía.", l3, cols=1, cols_sol=1, hab="Representar")
    eqs = [("2^{x}=64", "6", "B"), ("3^{x+2}=81", "2", "B"), ("5^{x}=\\dfrac{1}{125}", "-3", "B"), ("10^{2x-1}=1000", "2", "B"), ("8^{x}=32", "\\dfrac{5}{3}", "M"), ("27^{x}=9", "\\dfrac{2}{3}", "M"),
           ("4^{x+1}=2^{3x}", "2", "M"), ("\\left(\\dfrac{1}{2}\\right)^{x}=16", "-4", "M"), ("9^{x}=\\dfrac{1}{3}", "-\\dfrac{1}{2}", "M"), ("2^{x}+2^{x+2}=40", "3", "A"),
           ("3^{x+2}-3^{x}=72", "2", "A"), ("4^{x}-3\\cdot2^{x}-4=0", "2", "A"), ("5^{x^2-1}=1", "\\pm1", "A"), ("2^{x}=7", "\\log_2 7", "A")]
    K.seccion("Ecuaciones exponenciales", S(4), "practica", "Resuelve la ecuación.", [(d_, f"${e}$", f"$\\ro{{x={s}}}$") for e, s, d_ in eqs], hab="Resolver problemas")
    rc = [("f(0)=5,\\ f(1)=15", "f(x)=5\\cdot3^x", "B"), ("f(0)=2,\\ f(3)=16", "f(x)=2\\cdot2^x", "M"), ("f(0)=80,\\ f(2)=20", "f(x)=80\\cdot\\left(\\dfrac{1}{2}\\right)^x", "M"),
          ("f(1)=6,\\ f(2)=18", "f(x)=2\\cdot3^x", "M"), ("f(2)=12,\\ f(4)=48", "f(x)=3\\cdot2^x", "A"), ("f(-1)=2,\\ f(1)=50", "f(x)=10\\cdot5^x", "A"), ("f(0)=1000,\\ f(1)=1050", "f(x)=1000\\cdot1{,}05^x", "B"),
          ("f(0)=64,\\ f(3)=27", "f(x)=64\\cdot\\left(\\dfrac{3}{4}\\right)^x", "A")]
    K.seccion("Reconstruye el modelo", S(5), "practica", "Determina $C$ y $a$ en $f(x)=C\\cdot a^x$ a partir de los datos.", [(d_, f"${e}$", f"$\\ro{{{s}}}$") for e, s, d_ in rc], hab="Resolver problemas")
    pc = [(1500, 4, 3, "B"), (20000, -10, 2, "B"), (800, 12, 2, "M"), (50000, -5, 3, "M"), (3000, 25, 2, "M"), (12000, -20, 3, "A"), (900, Rt(7, 2), 2, "A"), (250000, 6, 2, "A")]
    l6 = []
    for Q0, r_, t_, d_ in pc:
        f_ = 1 + sp.Rational(r_) / 100
        val = Q0 * f_**t_
        l6.append((d_, f"Valor inicial ${NUM(Q0)}$, {'aumenta' if r_ > 0 else 'disminuye'} ${NUM(abs(sp.Rational(r_)))}\\%$ por período. Modelo y valor a los ${t_}$ períodos.",
                   f"$\\ro{{Q(t)={NUM(Q0)}\\cdot{NUM(f_, 4)}^t}}$; $Q({t_})\\approx\\ro{{{NUM(val, 2)}}}$"))
    K.seccion("Modelos de cambio porcentual", S(6), "problema_rutinario", "Escribe el modelo $Q(t)=Q_0\\cdot a^t$ y calcula el valor pedido.", l6, cols=1, cols_sol=1, hab="Modelar")
    dv = [("Una colonia de $300$ bacterias se duplica cada $2$ horas.", "Q(t)=300\\cdot2^{t/2}", "Q(6)=2{.}400", "B"),
          ("Una muestra de $64$ g se reduce a la mitad cada $5$ días.", "Q(t)=64\\cdot\\left(\\dfrac12\\right)^{t/5}", "Q(15)=8\\ \\text{g}", "B"),
          ("Un rumor lo conocen $10$ personas y se triplica cada día.", "Q(t)=10\\cdot3^t", "Q(4)=810", "M"),
          ("Un fármaco de $400$ mg tiene vida media de $6$ horas.", "Q(t)=400\\cdot\\left(\\dfrac12\\right)^{t/6}", "Q(18)=50\\ \\text{mg}", "M"),
          ("Interpreta $Q(t)=50e^{0{,}2t}$.", "\\text{crecimiento continuo, valor inicial }50", "\\text{tasa continua }20\\%", "M"),
          ("Interpreta $Q(t)=900e^{-0{,}05t}$.", "\\text{decrecimiento continuo, valor inicial }900", "\\text{tasa continua }5\\%", "M"),
          ("¿Cuánto tarda en cuadruplicarse una población que se duplica cada $7$ años?", "4=2^{t/7}", "t=14\\ \\text{años}", "A"),
          ("Una sustancia tiene vida media de $3$ años. ¿Qué fracción queda a los $12$ años?", "\\left(\\dfrac12\\right)^{4}", "\\dfrac{1}{16}", "A")]
    K.seccion("Duplicación, vida media y base e", S(7), "problema_rutinario", "Modela la situación y responde.", [(d_, e, f"${m_}$; $\\ro{{{s}}}$") for e, m_, s, d_ in dv], cols=1, cols_sol=1, hab="Modelar")

    # teoría
    K.bloque(S(1), "Función exponencial básica", "Una \\textbf{función exponencial} básica tiene la forma $f(x)=b^x$, con $b>0$ y $b\\ne1$: la variable está en el exponente. Se excluyen las bases negativas (no dan valores reales para todo exponente) y la base $1$ (función constante).",
             "f(x)=b^x,\\quad b>0,\\ b\\ne1", [("$2^{-2}$, $9^{1/2}$, $4^{0{,}5}$", "$\\ro{\\dfrac{1}{4}}$, $\\ro{3}$, $\\ro{2}$.")], n_ej=8, cols=1)
    K.bloque(S(2), "Gráfica, asíntota y monotonía", "Toda función $b^x$ tiene dominio $\\mathbb{R}$, recorrido $\\left]0,+\\infty\\right[$, asíntota horizontal $y=0$ y pasa por $(0,1)$; no corta al eje $x$. Es creciente si $b>1$ y decreciente si $0<b<1$. Los puntos de referencia son $\\left(-1,\\dfrac{1}{b}\\right)$, $(0,1)$ y $(1,b)$.",
             "", [("$f(x)=3^x$", "Puntos $\\left(-1,\\dfrac13\\right)$, $(0,1)$, $(1,3)$; \\ro{creciente}.")], n_ej=6, cols=1)
    K.bloque(S(3), "Transformaciones y parámetros", "En $f(x)=A\\cdot b^{x-h}+k$: $h$ traslada horizontalmente, $k$ verticalmente y fija la asíntota $y=k$; $|A|$ estira o comprime y $A<0$ refleja, de modo que el recorrido queda bajo la asíntota. El dominio sigue siendo $\\mathbb{R}$.",
             "f(x)=A\\cdot b^{x-h}+k", [("$f(x)=2^{x-3}+4$", "Asíntota $y=4$; recorrido $\\left]4,+\\infty\\right[$; $f(0)=\\dfrac18+4=\\ro{\\dfrac{33}{8}}$.")], n_ej=6, cols=1)
    K.bloque(S(4), "Ecuaciones exponenciales", "Si se pueden escribir ambos lados con la misma base, se igualan los exponentes. Cuando la potencia aparece más de una vez, se factoriza o se sustituye $u=b^x$. Si no hay base común, se usan logaritmos.",
             "b^u=b^v\\Rightarrow u=v", [("$4^x=8$", "$2^{2x}=2^3$: $\\ro{x=\\dfrac32}$."), ("$2^x+2^{x+1}=24$", "$3\\cdot2^x=24\\Rightarrow2^x=8$: $\\ro{x=3}$.")], n_ej=8, cols=1)
    K.bloque(S(5), "Reconstrucción de modelos", "En $f(x)=C\\cdot a^x$, el valor inicial es $C=f(0)$ y el factor $a$ se obtiene comparando dos valores.",
             "f(0)=C", [("$f(0)=4$, $f(2)=36$", "$C=4$; $4a^2=36\\Rightarrow a=3$: $\\ro{f(x)=4\\cdot3^x}$.")], n_ej=6, cols=1)
    K.bloque(S(6), "Crecimiento y decrecimiento porcentual", "En un modelo $Q(t)=Q_0\\cdot a^t$, $Q_0$ es el valor inicial y $a$ el factor de cambio: si aumenta $r\\%$, $a=1+\\dfrac{r}{100}$; si disminuye $r\\%$, $a=1-\\dfrac{r}{100}$.",
             "Q(t)=Q_0\\cdot a^t", [("$400$ que aumenta $25\\%$ por hora", "$Q(t)=400\\cdot1{,}25^t$; $Q(3)=\\ro{781{,}25}$.")], n_ej=6, cols=1)
    K.bloque(S(7), "Duplicación, vida media y número e", "Si una cantidad se duplica cada $T$ unidades de tiempo, $Q(t)=Q_0\\cdot2^{t/T}$; si se reduce a la mitad cada $T$ (vida media), $Q(t)=Q_0\\cdot\\left(\\dfrac12\\right)^{t/T}$. Con la base $e$, $Q(t)=Q_0e^{kt}$ modela crecimiento continuo si $k>0$ y decrecimiento si $k<0$.",
             "", [("$120$ que se duplica cada $4$ horas", "$\\ro{Q(t)=120\\cdot2^{t/4}}$.")], n_ej=5, cols=1)

    cierre(K, "exp", 0, [S(1), S(1), S(2), S(2), S(5)], [
        ["base negativa", "", "no basta que sea entera", "excluye $0<b<1$"],
        ["multiplica base por exponente", "error de signo", "", "ignora el signo del exponente"],
        ["", "confunde con el dominio", "incluye el $0$", "error de signo"],
        ["confunde con función constante", "nunca toma valores negativos", "base menor que $1$: decrece", ""],
        ["error al extraer la raíz", "", "divide $27:3$", "toma el valor de la función"]])
    cierre(K, "exp", 1, [S(3), S(3), S(3), S(3), S(3)], [
        ["usa $h$", "confunde con $h$", "", "confunde con una recta vertical"],
        ["", "ignora la reflexión", "confunde con el dominio", "incluye la asíntota e ignora la reflexión"],
        ["confunde con traslación", "$A>0$ no refleja", "confunde con traslación horizontal", ""],
        ["olvida la reflexión", "", "confunde", "restringe sin motivo"],
        ["confunde con el recorrido", "confunde con el logaritmo", "", "usa $h$"]])
    cierre(K, "exp", 2, [S(4), S(4), S(4), S(5), S(5)], [
        ["resta mal", "error de cálculo", "olvida restar $1$", ""],
        ["invierte la fracción", "", "aproxima", "iguala al exponente de $8$"],
        ["error al despejar", "olvida el signo", "", "error de signo"],
        ["", "divide $25:2$... sin raíz", "es igual a $25$", "toma el valor de la función"],
        ["confunde $2^0$", "usa la base", "multiplica por la base", ""]])
    cierre(K, "exp", 3, [S(6), S(6), S(6), S(7), S(7)], [
        ["", "usa solo la tasa", "corresponde a una disminución", "usa el porcentaje como factor"],
        ["corresponde a un aumento", "usa solo la tasa", "suma $1+0{,}85$", ""],
        ["confunde con la tasa", "", "confunde con $Q(1)$", "confunde con el tiempo de duplicación"],
        ["usa mal la base y el período", "invierte el período", "", "confunde con crecimiento porcentual"],
        ["", "el exponente es positivo", "confunde", "sí puede determinarse"]])
    K.sm(S(1), "M", "El valor de $16^{3/4}$ es:", "$8$", [("$12$", "multiplica $16\\cdot\\tfrac34$"), ("$4$", "solo saca la raíz"), ("$64$", "eleva sin raíz")], hab="Resolver problemas")
    K.sm(S(1), "M", "El valor de $25^{-1/2}$ es:", "$\\dfrac{1}{5}$", [("$-5$", "el signo no se traslada al resultado"), ("$5$", "ignora el signo"), ("$-\\dfrac{25}{2}$", "multiplica")], hab="Resolver problemas")
    K.sm(S(2), "B", "Toda función $f(x)=b^x$ pasa por:", "$(0,1)$", [("$(1,0)$", "confunde con el logaritmo"), ("$(0,0)$", "nunca vale $0$"), ("$(1,1)$", "solo si $b=1$")], hab="Representar")
    K.sm(S(2), "M", "La asíntota de $f(x)=5^x$ es:", "$y=0$", [("$x=0$", "confunde con el logaritmo"), ("$y=5$", "usa la base"), ("$y=1$", "usa el corte con el eje $y$")], hab="Representar")
    K.sm(S(3), "M", "La asíntota y el recorrido de $f(x)=-2\\cdot3^x+5$ son:", "$y=5$; $\\left]-\\infty,5\\right[$", [("$y=5$; $\\left]5,+\\infty\\right[$", "ignora la reflexión"), ("$y=-2$; $\\mathbb{R}$", "confunde $A$ con $k$"), ("$x=5$; $\\left]-\\infty,5\\right[$", "asíntota vertical")], hab="Representar")
    K.sm(S(3), "A", "La intersección con el eje $y$ de $f(x)=3\\cdot\\left(\\dfrac12\\right)^{x+2}$ es:", "$\\left(0,\\dfrac{3}{4}\\right)$", [("$(0,3)$", "olvida el $h$"), ("$(0,12)$", "invierte la potencia"), ("$\\left(0,\\dfrac{3}{2}\\right)$", "eleva a $1$")], hab="Resolver problemas")
    K.sm(S(4), "B", "La solución de $3^{x+2}=81$ es:", "$x=2$", [("$x=4$", "olvida restar $2$"), ("$x=27$", "divide $81:3$"), ("$x=79$", "resta $81-2$")], hab="Resolver problemas")
    K.sm(S(4), "M", "La solución de $8^x=32$ es:", "$x=\\dfrac{5}{3}$", [("$x=4$", "divide $32:8$"), ("$x=\\dfrac{3}{5}$", "invierte"), ("$x=2$", "aproxima")], hab="Resolver problemas")
    K.sm(S(4), "A", "La solución de $2^x+2^{x+2}=40$ es:", "$x=3$", [("$x=5$", "toma $40=2^5$ aprox."), ("$x=\\log_2 40$", "no factoriza"), ("$x=2$", "factoriza mal")], hab="Resolver problemas")
    K.sm(S(5), "M", "Si $f(x)=C\\cdot a^x$, $f(0)=80$ y $f(2)=20$, entonces:", "$f(x)=80\\cdot\\left(\\dfrac12\\right)^x$", [("$f(x)=80\\cdot\\left(\\dfrac14\\right)^x$", "no saca la raíz"), ("$f(x)=20\\cdot4^x$", "invierte los datos"), ("$f(x)=80\\cdot2^x$", "ignora que decrece")], hab="Resolver problemas")
    K.sm(S(6), "M", "Una población de $50{.}000$ disminuye $5\\%$ anual. A los $2$ años tiene:", "$45{.}125$", [("$45{.}000$", "resta el $10\\%$"), ("$47{.}500$", "aplica un solo año"), ("$55{.}125$", "aumenta en vez de disminuir")], hab="Modelar")
    K.sm(S(6), "B", "En $Q(t)=75\\cdot0{,}9^t$, la cantidad:", "disminuye $10\\%$ por período", [("aumenta $90\\%$", "lee el factor"), ("disminuye $90\\%$", "lee el factor"), ("aumenta $10\\%$", "confunde el sentido")], hab="Modelar")
    K.sm(S(7), "M", "Un fármaco de $400$ mg tiene vida media de $6$ h. A las $18$ h quedan:", "$50$ mg", [("$100$ mg", "cuenta dos vidas medias"), ("$133$ mg", "divide por $3$"), ("$0$ mg", "piensa en disminución lineal")], hab="Modelar")
    K.sm(S(7), "A", "Una población se duplica cada $7$ años. Se cuadruplica en:", "$14$ años", [("$28$ años", "multiplica $7\\cdot4$"), ("$11$ años", "suma"), ("$7$ años", "confunde duplicar con cuadruplicar")], hab="Modelar")
    vf = [(S(1), "B", "$f(x)=(-2)^x$ es una función exponencial real con dominio $\\mathbb{R}$.", False, "$(-2)^{1/2}$ no es real."), (S(1), "B", "$5^0=1$.", True, "Exponente cero."),
          (S(1), "M", "$2^{-3}$ es negativo.", False, "Es $\\dfrac18>0$."), (S(2), "B", "La función $b^x$ nunca corta al eje $x$.", True, "Siempre es positiva."),
          (S(2), "M", "$\\left(\\dfrac{1}{4}\\right)^x$ es creciente.", False, "Base entre $0$ y $1$: decreciente."), (S(3), "M", "La asíntota de $2^{x-3}+4$ es $y=4$.", True, "Es $y=k$."),
          (S(3), "M", "El dominio de $4\\cdot3^{x+2}-7$ es $\\left]-7,+\\infty\\right[$.", False, "Es $\\mathbb{R}$."), (S(3), "A", "$-2\\cdot\\left(\\dfrac12\\right)^x+1$ es creciente.", True, "La reflexión invierte el decrecimiento."),
          (S(4), "B", "La solución de $2^x=32$ es $x=5$.", True, "$32=2^5$."), (S(4), "M", "La solución de $4^x=8$ es $x=2$.", False, "Es $\\dfrac32$."),
          (S(5), "M", "En $f(x)=C\\cdot a^x$, $C=f(0)$.", True, "$a^0=1$."), (S(6), "B", "Un aumento del $8\\%$ corresponde al factor $1{,}08$.", True, "$1+0{,}08$."),
          (S(6), "M", "Una disminución del $15\\%$ corresponde al factor $0{,}15$.", False, "Es $0{,}85$."), (S(7), "M", "$Q(t)=Q_0e^{-0{,}1t}$ representa crecimiento.", False, "Exponente negativo: decrecimiento."),
          (S(7), "M", "Si algo se duplica cada $3$ horas, $Q(t)=Q_0\\cdot2^{t/3}$.", True, "Cada $3$ horas el exponente aumenta $1$."),
          (S(7), "A", "Tras tres vidas medias queda la octava parte.", True, "$\\left(\\dfrac12\\right)^3=\\dfrac18$.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(1), "B", "Relaciona cada potencia con su valor.", [("$2^{-2}$", "$\\dfrac{1}{4}$"), ("$9^{1/2}$", "$3$"), ("$27^{2/3}$", "$9$"), ("$5^0$", "$1$")], ["$-4$"])
    K.tp(S(3), "M", "Relaciona cada función con su asíntota.", [("$2^x+3$", "$y=3$"), ("$2^{x+3}$", "$y=0$"), ("$-2^x-1$", "$y=-1$"), ("$5\\cdot2^x+2$", "$y=2$")], ["$x=3$"])
    K.tp(S(6), "B", "Relaciona cada cambio con su factor.", [("aumento del $12\\%$", "$1{,}12$"), ("disminución del $12\\%$", "$0{,}88$"), ("aumento del $3{,}5\\%$", "$1{,}035$"), ("disminución del $20\\%$", "$0{,}8$")], ["$0{,}12$"])
    K.tp(S(7), "M", "Relaciona cada situación con su modelo.", [("se duplica cada $3$ h", "$Q_0\\cdot2^{t/3}$"), ("se reduce a la mitad cada $3$ h", "$Q_0\\cdot\\left(\\dfrac12\\right)^{t/3}$"), ("se triplica cada hora", "$Q_0\\cdot3^t$"), ("crece continuamente al $3\\%$", "$Q_0e^{0{,}03t}$")], ["$Q_0\\cdot3t$"])

    ficha = {"numero": 1, "titulo": "Función exponencial", "oa": {"numero": "3", "texto": OA_TXT},
             "objetivo": "Analizar la función exponencial a partir de su expresión y su gráfica, resolver ecuaciones exponenciales y modelar situaciones de crecimiento y decrecimiento.",
             "indicadores": ["Reconocen la función exponencial y las condiciones de su base.", "Determinan dominio, recorrido, asíntota y monotonía.", "Interpretan los parámetros de $A\\cdot b^{x-h}+k$.",
                             "Resuelven ecuaciones exponenciales.", "Reconstruyen modelos a partir de datos.", "Modelan crecimiento y decrecimiento porcentual, duplicación y vida media."],
             "definicion": "Una \\textbf{función exponencial} básica es $f(x)=b^x$, con $b>0$ y $b\\ne1$.", "ejemplo": "$f(x)=2^x$: $f(3)=8$ y $f(-1)=\\dfrac12$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "3M", "funciones_exponencial_y_logaritmica", "C", "Función exponencial", "OA 3", OA_TXT, "Función exponencial: gráfica, transformaciones, ecuaciones y modelos.", K.carpeta, subs,
                      nota="Borrador: OA de la Formación General de 3° medio (Decreto 193/2019); falta contrastarlo con el Programa de Estudio."))


if __name__ == "__main__":
    exponencial()
    logaritmica()
