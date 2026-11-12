"""Álgebra 4.º medio · Funciones potencia f(x)=a·x^n con n entero (Formación General).

Tema que el docente pidió armar ("añade características de la función potencia"): no hay ficha de origen.
Características calculadas por casos (n par/impar, positivo/negativo, signo de a). Uso:  python3 herramientas/fabricas/algebra_4m.py"""
import os
import sys

import sympy as sp

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alg import Contenido, R, registrar, entrada  # noqa: E402

Rt = sp.Rational
OA_TXT = ("Construir modelos de situaciones o fenómenos de crecimiento, decrecimiento y periódicos que involucren funciones potencias "
          "de exponente entero y trigonométricas sen(x) y cos(x), de forma manuscrita, con uso de herramientas tecnológicas y promoviendo "
          "la búsqueda, selección, contrastación y verificación de información en ambientes digitales y redes sociales.")
RE = "\\mathbb{R}"
R0 = "\\mathbb{R}-\\{0\\}"


def F(a, n_, nom="f"):
    at = "" if a == 1 else ("-" if a == -1 else R(a))
    pot = "x" if n_ == 1 else f"x^{{{n_}}}"
    return f"{nom}(x)={at}{pot}"


def feats(a, n_):
    """Dominio, recorrido, simetría, monotonía, asíntotas y puntos de f(x)=a x^n."""
    par = n_ % 2 == 0
    pos = a > 0
    if n_ > 0:
        dom = RE
        if par:
            rec = "\\left[0,+\\infty\\right[" if pos else "\\left]-\\infty,0\\right]"
            mono = ("decreciente en $\\left]-\\infty,0\\right]$ y creciente en $\\left[0,+\\infty\\right[$" if pos else
                    "creciente en $\\left]-\\infty,0\\right]$ y decreciente en $\\left[0,+\\infty\\right[$")
        else:
            rec = RE
            mono = "creciente en $\\mathbb{R}$" if pos else "decreciente en $\\mathbb{R}$"
        asi = "sin asíntotas"
    else:
        dom = R0
        if par:
            rec = "\\left]0,+\\infty\\right[" if pos else "\\left]-\\infty,0\\right["
            mono = ("creciente en $\\left]-\\infty,0\\right[$ y decreciente en $\\left]0,+\\infty\\right[$" if pos else
                    "decreciente en $\\left]-\\infty,0\\right[$ y creciente en $\\left]0,+\\infty\\right[$")
        else:
            rec = R0
            mono = ("decreciente en $\\left]-\\infty,0\\right[$ y en $\\left]0,+\\infty\\right[$" if pos else
                    "creciente en $\\left]-\\infty,0\\right[$ y en $\\left]0,+\\infty\\right[$")
        asi = "asíntotas $x=0$ e $y=0$"
    sim = "par (simétrica respecto del eje $y$)" if par else "impar (simétrica respecto del origen)"
    return dict(dom=dom, rec=rec, mono=mono, asi=asi, sim=sim, p1=(1, a), pm1=(-1, a * (-1)**n_))


def potencia():
    cod = "4M-ALG-POT"
    subs = ["Función potencia y evaluación", "Exponente natural par", "Exponente natural impar", "Exponente entero negativo",
            "Efecto del coeficiente a", "Características de la función potencia", "Traslaciones", "Modelación con funciones potencia"]
    K = Contenido(cod, "contenido/algebra/4M/funcion_potencia", "Funciones potencia", "Función potencia (4° medio)",
                  "Gráfica y características de $f(x)=ax^n$ con $n$ entero: dominio, recorrido, simetría, monotonía, asíntotas y modelos", "OA 3")
    S = lambda k_: f"{cod}-{k_:02d}"  # noqa: E731

    # ecuaciones y comparaciones (se agregan al final de sus subtemas)
    ecs = [("x^2=49", "x=\\pm7", "B"), ("x^3=125", "x=5", "B"), ("x^4=81", "x=\\pm3", "B"), ("x^5=-32", "x=-2", "M"), ("2x^3=-54", "x=-3", "M"), ("x^{-1}=4", "x=\\dfrac{1}{4}", "M"),
           ("x^{-2}=9", "x=\\pm\\dfrac{1}{3}", "A"), ("3x^2=-12", "\\text{sin solución real}", "M"), ("x^{-3}=-8", "x=-\\dfrac{1}{2}", "A"), ("\\dfrac{1}{2}x^4=8", "x=\\pm2", "M")]
    cmp_ = [("2^3", "3^2", "2^3<3^2"), ("(-2)^4", "(-2)^3", "(-2)^4>(-2)^3"), ("0{,}5^2", "0{,}5^3", "0{,}5^2>0{,}5^3"), ("2^{-2}", "2^{-3}", "2^{-2}>2^{-3}"),
            ("(-3)^{-1}", "(-3)^{-2}", "(-3)^{-1}<(-3)^{-2}"), ("1{,}1^{5}", "1{,}1^{4}", "1{,}1^5>1{,}1^4"), ("\\left(\\dfrac{1}{2}\\right)^{-2}", "2^{-2}", "\\left(\\dfrac12\\right)^{-2}>2^{-2}"), ("(-1)^{99}", "(-1)^{100}", "(-1)^{99}<(-1)^{100}")]

    # 01 evaluación
    ev = [(1, 3, 2), (2, 2, -3), (-1, 4, 2), (3, -1, 6), (1, -2, -2), (Rt(1, 2), 3, 4), (-4, -2, 2), (5, 0, 7), (2, -3, Rt(1, 2)), (Rt(-1, 3), 3, -3), (1, 5, -1), (-2, 2, Rt(3, 2))]
    l1 = []
    for a, n_, x0 in ev:
        v = sp.Rational(a) * sp.Rational(x0)**n_
        d_ = "B" if n_ > 0 and sp.Rational(x0).q == 1 else ("M" if sp.Rational(x0).q == 1 or n_ > 0 else "A")
        xt = R(x0) if x0 >= 0 and sp.Rational(x0).q == 1 else f"\\left({R(x0)}\\right)"
        l1.append((d_, f"${F(a, n_)}$; calcula $f({R(x0)})$", f"$f({R(x0)})={'' if a == 1 else R(a) + '\\cdot '}{xt}^{{{n_}}}=\\ro{{{R(v)}}}$"))
    K.seccion("Evalúa la función potencia", S(1), "practica", "Evalúa la función en el valor indicado.", l1, cols=1, cols_sol=1, hab="Resolver problemas")
    idf = [("f(x)=3x^4", "\\ro{Sí}: $a=3$, $n=4$."), ("f(x)=4^x", "\\ro{No}: es exponencial (la variable está en el exponente)."), ("f(x)=\\dfrac{2}{x^3}", "\\ro{Sí}: $2x^{-3}$, $n=-3$."),
           ("f(x)=x^2+1", "\\ro{No}: es una potencia trasladada (no de la forma $ax^n$)."), ("f(x)=-x", "\\ro{Sí}: $a=-1$, $n=1$."), ("f(x)=\\dfrac{1}{5x^2}", "\\ro{Sí}: $\\dfrac{1}{5}x^{-2}$.")]
    K.seccion("¿Es una función potencia?", S(1), "representacion", "Decide si es de la forma $f(x)=ax^n$ con $n$ entero; si lo es, identifica $a$ y $n$.", [("B" if i < 3 else "M", f"${e}$", s) for i, (e, s) in enumerate(idf)], hab="Representar")

    def bloque_casos(sub, casos, titulo, instr, hab):
        lst = []
        for a, n_ in casos:
            f_ = feats(a, n_)
            lst.append(("B" if a == 1 else ("M" if sp.Rational(a).q == 1 else "A"), f"${F(a, n_)}$",
                        f"Dominio $\\ro{{{f_['dom']}}}$; recorrido $\\ro{{{f_['rec']}}}$; {f_['sim']}; {f_['mono']}; pasa por $(1,{R(f_['p1'][1])})$ y $(-1,{R(f_['pm1'][1])})$; {f_['asi']}."))
        K.seccion(titulo, sub, "representacion", instr, lst, cols=1, cols_sol=1, hab=hab)
    bloque_casos(S(2), [(1, 2), (1, 4), (2, 2), (-1, 2), (Rt(1, 2), 4), (-3, 4), (1, 6), (Rt(-1, 4), 2)], "Ficha: exponente par", "Determina dominio, recorrido, simetría, monotonía y dos puntos de la gráfica.", "Representar")
    l2b = [("B", "Completa la tabla de $f(x)=x^2$ para $x=-2,-1,0,1,2$.", "$\\ro{4,\\ 1,\\ 0,\\ 1,\\ 4}$."), ("M", "¿Qué función crece más rápido para $x>1$: $x^2$ o $x^4$?", "\\ro{$x^4$}; por ejemplo, $2^4=16>2^2=4$."),
           ("M", "¿Para qué valores de $x$ se cumple $x^4<x^2$?", "$\\ro{-1<x<1,\\ x\\ne0}$."), ("A", "Si $f(x)=ax^4$ pasa por $(2,-8)$, halla $a$.", "$16a=-8$: $\\ro{a=-\\dfrac{1}{2}}$.")]
    K.seccion("Comparación con exponente par", S(2), "practica", "Responde.", l2b, cols=1, cols_sol=1, hab="Argumentar")
    bloque_casos(S(3), [(1, 3), (1, 5), (2, 3), (-1, 3), (Rt(1, 3), 3), (-2, 5), (1, 1), (Rt(-1, 2), 3)], "Ficha: exponente impar", "Determina dominio, recorrido, simetría, monotonía y dos puntos de la gráfica.", "Representar")
    l3b = [("B", "Completa la tabla de $f(x)=x^3$ para $x=-2,-1,0,1,2$.", "$\\ro{-8,\\ -1,\\ 0,\\ 1,\\ 8}$."), ("M", "Si $f(x)=x^3$ y $f(a)=-27$, halla $a$.", "$\\ro{a=-3}$."),
           ("M", "¿Para qué valores de $x$ se cumple $x^3>x$?", "$\\ro{-1<x<0\\ \\text{o}\\ x>1}$."), ("A", "Si $f(x)=ax^3$ pasa por $(-2,4)$, halla $a$.", "$-8a=4$: $\\ro{a=-\\dfrac{1}{2}}$.")]
    K.seccion("Comparación con exponente impar", S(3), "practica", "Responde.", l3b, cols=1, cols_sol=1, hab="Argumentar")
    bloque_casos(S(4), [(1, -1), (1, -2), (2, -1), (-1, -1), (-1, -2), (3, -2), (1, -3), (Rt(1, 2), -1)], "Ficha: exponente negativo", "Determina dominio, recorrido, simetría, monotonía, asíntotas y dos puntos.", "Representar")
    l4b = [("B", "Completa la tabla de $f(x)=\\dfrac{1}{x}$ para $x=-2,-1,\\dfrac{1}{2},1,2$.", "$\\ro{-\\dfrac12,\\ -1,\\ 2,\\ 1,\\ \\dfrac12}$."),
           ("M", "¿Qué ocurre con $f(x)=\\dfrac{1}{x^2}$ cuando $x$ se acerca a $0$?", "\\ro{Crece sin límite}: asíntota vertical $x=0$."),
           ("M", "¿Qué ocurre con $f(x)=\\dfrac{1}{x}$ cuando $x$ crece mucho?", "\\ro{Se acerca a $0$}: asíntota horizontal $y=0$."),
           ("A", "Si $f(x)=\\dfrac{a}{x^2}$ pasa por $(3,2)$, halla $a$.", "$\\dfrac{a}{9}=2$: $\\ro{a=18}$.")]
    K.seccion("Comportamiento cerca de las asíntotas", S(4), "practica", "Responde.", l4b, cols=1, cols_sol=1, hab="Argumentar")
    co = [(2, 2, "estiramiento vertical por $2$"), (Rt(1, 3), 2, "compresión vertical por $\\dfrac{1}{3}$"), (-1, 3, "reflexión respecto del eje $x$"), (-4, 2, "reflexión y estiramiento por $4$"),
          (Rt(1, 2), 3, "compresión vertical por $\\dfrac{1}{2}$"), (-2, -1, "reflexión y estiramiento por $2$"), (5, -2, "estiramiento vertical por $5$"), (Rt(-1, 4), 4, "reflexión y compresión por $\\dfrac14$")]
    l5 = [("B" if abs(a) in (1, 2) else "M", f"${F(a, n_)}$ respecto de $y=x^{{{n_}}}$", f"\\ro{{{t_}}}.") for a, n_, t_ in co]
    l5 += [("M", "Ordena de más abierta a más cerrada: $y=3x^2$, $y=\\dfrac{1}{3}x^2$, $y=x^2$.", "\\ro{$\\dfrac13x^2$, $x^2$, $3x^2$}."),
           ("A", "¿Qué valor de $a$ hace que $y=ax^3$ pase por $(1,-5)$? ¿Qué transformación representa?", "$\\ro{a=-5}$: reflexión y estiramiento por $5$.")]
    K.seccion("Efecto del coeficiente", S(5), "representacion", "Describe el efecto de $a$ sobre la gráfica básica.", l5, cols=1, cols_sol=1, hab="Representar")
    l6 = [("B", "¿Qué funciones $ax^n$ son pares?", "Las de \\ro{$n$ par}."), ("B", "¿Qué funciones $ax^n$ tienen asíntotas?", "Las de \\ro{$n$ negativo}: $x=0$ e $y=0$."),
          ("M", "¿Qué tienen en común las gráficas de $x^2$, $x^4$ y $x^6$?", "Pasan por \\ro{$(-1,1)$, $(0,0)$ y $(1,1)$}, son pares y tienen recorrido $\\left[0,+\\infty\\right[$."),
          ("M", "¿Qué tienen en común $x^{-1}$ y $x^{-3}$?", "Pasan por \\ro{$(1,1)$ y $(-1,-1)$}, son impares y tienen asíntotas $x=0$, $y=0$."),
          ("M", "¿El recorrido de $f(x)=x^5$ es $\\left[0,+\\infty\\right[$?", "\\ro{No}: es $\\mathbb{R}$, porque $n$ es impar."),
          ("A", "Una función $ax^n$ es par, decreciente para $x>0$ y tiene asíntotas. ¿Qué signo tiene $a$ y cómo es $n$?", "\\ro{$a>0$ y $n$ par negativo} (por ejemplo, $x^{-2}$)."),
          ("A", "Una función $ax^n$ es impar, decreciente en $\\mathbb{R}$ y sin asíntotas. ¿Qué signo tiene $a$ y cómo es $n$?", "\\ro{$a<0$ y $n$ impar positivo}."),
          ("A", "Verifica que $f(x)=2x^3$ es impar calculando $f(-x)$.", "$f(-x)=2(-x)^3=-2x^3=\\ro{-f(x)}$.")]
    K.seccion("Características y clasificación", S(6), "practica", "Responde y justifica.", l6, cols=1, cols_sol=1, hab="Argumentar")
    tr = [(1, 2, 3, 1), (1, 3, -2, 0), (1, 2, 0, -4), (-1, 2, 1, 5), (2, 3, 0, 1), (1, -1, 2, 0), (1, -2, 0, 3), (1, -1, -1, 2)]
    l7 = []
    for a, n_, h, k in tr:
        at = "" if a == 1 else ("-" if a == -1 else R(a))
        base = "x" if h == 0 else f"(x{'-' if h > 0 else '+'}{abs(h)})"
        kt = "" if k == 0 else f"{'+' if k > 0 else '-'}{abs(k)}"
        expo = "" if n_ == 1 else f"^{{{n_}}}"
        if n_ > 0:
            extra = f"vértice o centro en $\\ro{{({h},{k})}}$"
        else:
            extra = f"asíntotas $\\ro{{x={h}}}$ e $\\ro{{y={k}}}$"
        desc = []
        if h:
            desc.append(f"{abs(h)} a la {'derecha' if h > 0 else 'izquierda'}")
        if k:
            desc.append(f"{abs(k)} hacia {'arriba' if k > 0 else 'abajo'}")
        if a < 0:
            desc.append("reflexión")
        if abs(a) != 1:
            desc.append(f"estiramiento por ${R(abs(a))}$")
        l7.append(("M" if len(desc) <= 2 else "A", f"$f(x)={at}{base}{expo}{kt}$", f"Desde $x^{{{n_}}}$: {', '.join(desc)}; {extra}."))
    K.seccion("Traslaciones", S(7), "representacion", "Describe las transformaciones respecto de $y=x^n$ e indica el punto clave o las asíntotas.", l7, cols=1, cols_sol=1, hab="Representar")
    l8 = [("B", "El área de un cuadrado de lado $x$ es $A(x)=x^2$. ¿Qué pasa con el área si el lado se triplica?", "\\ro{Se multiplica por $9$}."),
          ("B", "El volumen de un cubo es $V(x)=x^3$. ¿Qué pasa si la arista se duplica?", "\\ro{Se multiplica por $8$}."),
          ("M", "La intensidad de la luz es $I(d)=\\dfrac{k}{d^2}$. Si la distancia se duplica, ¿qué pasa con la intensidad?", "\\ro{Se divide por $4$}."),
          ("M", "La fuerza de atracción entre dos cargas es inversamente proporcional al cuadrado de la distancia. Si $F(1)=36$ N, calcula $F(3)$.", "$F(d)=\\dfrac{36}{d^2}$: $\\ro{4}$ N."),
          ("M", "El tiempo de viaje para recorrer $240$ km es $t(v)=\\dfrac{240}{v}$. ¿Cuánto tarda a $80$ km/h? ¿Qué tipo de función es?", "$\\ro{3}$ h; potencia con \\ro{$n=-1$}."),
          ("A", "La energía cinética es $E(v)=\\dfrac12mv^2$. Para $m=2$ kg, ¿a qué velocidad la energía es $100$ J?", "$v^2=100$: $\\ro{10}$ m/s."),
          ("A", "La distancia de frenado es proporcional al cuadrado de la velocidad. Si a $50$ km/h frena en $15$ m, ¿en cuánto frena a $100$ km/h?", "$\\ro{60}$ m."),
          ("A", "El volumen de una esfera es $V(r)=\\dfrac43\\pi r^3$. Si el radio aumenta un $10\\%$, ¿en qué porcentaje aumenta el volumen?", "$1{,}1^3=1{,}331$: \\ro{$33{,}1\\%$}."),
          ("A", "Un juego de luces se ve con intensidad $I=\\dfrac{900}{d^2}$. ¿A qué distancia la intensidad es $4$?", "$d^2=225$: $\\ro{d=15}$.")]
    K.seccion("Modelación con funciones potencia", S(8), "problema_rutinario", "Modela con una función potencia y responde.", l8, cols=1, cols_sol=1, hab="Modelar")
    err = [("M", "Rodrigo dijo que $f(x)=x^4$ tiene recorrido $\\mathbb{R}$.", "Con $n$ par y $a>0$: $\\ro{\\left[0,+\\infty\\right[}$."),
           ("M", "Fernanda dijo que $f(x)=\\dfrac{1}{x}$ es decreciente en todo su dominio, así que $f(-1)>f(1)$.", "$f(-1)=-1<f(1)=1$: \\ro{es decreciente en cada intervalo por separado}."),
           ("A", "Ignacio dijo que $f(x)=x^{-2}$ es impar porque el exponente es negativo.", "$(-x)^{-2}=x^{-2}$: \\ro{es par}."),
           ("A", "Valeria dijo que $f(x)=-x^3$ es creciente porque el exponente es impar.", "$a<0$: \\ro{es decreciente}.")]
    K.seccion("Detecta y corrige el error", S(6), "detecta_el_error", "Encuentra el error y corrígelo.", err, cols=1, cols_sol=1, hab="Argumentar")

    K.seccion("Ecuaciones con potencias", S(6), "practica", "Resuelve la ecuación en los números reales.", [(d_, f"${e}$", f"$\\ro{{{t_}}}$") for e, t_, d_ in ecs], hab="Resolver problemas")
    K.seccion("Compara potencias", S(6), "practica", "Compara usando $<$, $>$ o $=$.", [("B" if i < 4 else "M", f"${a_}$ y ${b_}$", f"$\\ro{{{t_}}}$") for i, (a_, b_, t_) in enumerate(cmp_)], hab="Argumentar")

    # teoría
    K.bloque(S(1), "Función potencia y evaluación", "Una \\textbf{función potencia} tiene la forma $f(x)=ax^n$, con $a\\ne0$ y $n$ entero: la variable está en la base y el exponente es fijo (al revés de la exponencial). Si $n<0$, $ax^n=\\dfrac{a}{x^{|n|}}$.",
             "f(x)=ax^n,\\quad a\\ne0,\\ n\\in\\mathbb{Z}", [("$f(x)=2x^{-3}$; $f\\left(\\dfrac12\\right)$", "$2\\cdot2^3=\\ro{16}$.")], n_ej=8, cols=1)
    K.bloque(S(2), "Exponente natural par", "Si $n$ es par y positivo, $f(x)=x^n$ tiene dominio $\\mathbb{R}$, recorrido $\\left[0,+\\infty\\right[$, es \\textbf{par} (simétrica respecto del eje $y$), decrece en $\\left]-\\infty,0\\right]$ y crece en $\\left[0,+\\infty\\right[$. Pasa por $(-1,1)$, $(0,0)$ y $(1,1)$; a mayor $n$, más plana cerca de $0$ y más empinada fuera de $[-1,1]$.",
             "", [("$f(x)=x^4$", "$f(-2)=f(2)=\\ro{16}$; mínimo en $(0,0)$.")], n_ej=6, cols=1)
    K.bloque(S(3), "Exponente natural impar", "Si $n$ es impar y positivo, $f(x)=x^n$ tiene dominio y recorrido $\\mathbb{R}$, es \\textbf{impar} (simétrica respecto del origen) y creciente. Pasa por $(-1,-1)$, $(0,0)$ y $(1,1)$.",
             "", [("$f(x)=x^3$", "$f(-2)=\\ro{-8}$ y $f(2)=\\ro{8}$.")], n_ej=6, cols=1)
    K.bloque(S(4), "Exponente entero negativo", "Si $n<0$, $f(x)=x^n=\\dfrac{1}{x^{|n|}}$ no está definida en $0$: su dominio es $\\mathbb{R}-\\{0\\}$ y tiene asíntotas $x=0$ e $y=0$. Con $|n|$ impar (como $\\dfrac1x$) es impar y su recorrido es $\\mathbb{R}-\\{0\\}$; con $|n|$ par (como $\\dfrac{1}{x^2}$) es par y su recorrido es $\\left]0,+\\infty\\right[$.",
             "", [("$f(x)=\\dfrac{1}{x^2}$", "Par; asíntotas $x=0$, $y=0$; recorrido $\\ro{\\left]0,+\\infty\\right[}$.")], n_ej=6, cols=1)
    K.bloque(S(5), "Efecto del coeficiente a", "El coeficiente $a$ multiplica las imágenes: si $|a|>1$ estira verticalmente, si $0<|a|<1$ comprime, y si $a<0$ refleja respecto del eje $x$ (cambiando la monotonía y el recorrido).",
             "", [("$f(x)=-2x^2$", "Reflexión y estiramiento por $2$: recorrido $\\ro{\\left]-\\infty,0\\right]}$.")], n_ej=6, cols=1)
    K.bloque(S(6), "Características de la función potencia", "Las características de $f(x)=ax^n$ dependen de la paridad y el signo de $n$, y del signo de $a$.", "",
             [("$n$ par positivo, $a>0$", "Dom $\\mathbb{R}$; Rec $\\left[0,+\\infty\\right[$; par; mínimo en $(0,0)$."),
              ("$n$ impar positivo, $a>0$", "Dom y Rec $\\mathbb{R}$; impar; creciente."),
              ("$n$ par negativo, $a>0$", "Dom $\\mathbb{R}-\\{0\\}$; Rec $\\left]0,+\\infty\\right[$; par; asíntotas $x=0$, $y=0$."),
              ("$n$ impar negativo, $a>0$", "Dom y Rec $\\mathbb{R}-\\{0\\}$; impar; decreciente en cada intervalo; asíntotas.")],
             importante=["Una función es \\textbf{par} si $f(-x)=f(x)$ e \\textbf{impar} si $f(-x)=-f(x)$."], n_ej=6, cols=1)
    K.bloque(S(7), "Traslaciones", "En $f(x)=a(x-h)^n+k$ la gráfica de $ax^n$ se traslada $h$ unidades horizontalmente y $k$ verticalmente: el punto $(0,0)$ pasa a $(h,k)$ y, si $n<0$, las asíntotas pasan a ser $x=h$ e $y=k$.",
             "f(x)=a(x-h)^n+k", [("$f(x)=\\dfrac{1}{x-2}+3$", "Asíntotas $\\ro{x=2}$ e $\\ro{y=3}$.")], n_ej=6, cols=1)
    K.bloque(S(8), "Modelación con funciones potencia", "Muchas magnitudes son proporcionales a una potencia de otra: áreas ($x^2$), volúmenes ($x^3$), leyes del inverso del cuadrado ($\\dfrac{k}{d^2}$) o proporcionalidad inversa ($\\dfrac{k}{x}$). Si $x$ se multiplica por $c$, $ax^n$ se multiplica por $c^n$.",
             "", problemas=("La intensidad de la luz es $I(d)=\\dfrac{k}{d^2}$. Si la distancia se triplica, ¿qué pasa con la intensidad?",
                            ["Se compara $I(3d)$ con $I(d)$.", "$I(3d)=\\dfrac{k}{9d^2}=\\dfrac{1}{9}I(d)$.", "La intensidad se divide por $9$."]), n_ej=4)

    # ítems
    sm = [
        (S(1), "B", "Si $f(x)=3x^2$, entonces $f(-2)$ es:", "$12$", [("$-12$", "eleva solo el signo"), ("$36$", "eleva $3\\cdot(-2)$"), ("$-6$", "multiplica")]),
        (S(1), "M", "Si $f(x)=2x^{-3}$, entonces $f(2)$ es:", "$\\dfrac{1}{4}$", [("$-16$", "trata el exponente como factor"), ("$16$", "ignora el signo del exponente"), ("$-\\dfrac{1}{4}$", "error de signo")]),
        (S(1), "M", "¿Cuál es una función potencia?", "$f(x)=-5x^3$", [("$f(x)=3^x$", "es exponencial"), ("$f(x)=x^2+x$", "es un polinomio con dos términos"), ("$f(x)=\\log x$", "es logarítmica")]),
        (S(2), "B", "El recorrido de $f(x)=x^4$ es:", "$\\left[0,+\\infty\\right[$", [("$\\mathbb{R}$", "confunde con exponente impar"), ("$\\left]0,+\\infty\\right[$", "excluye el $0$"), ("$\\mathbb{R}-\\{0\\}$", "confunde con exponente negativo")]),
        (S(2), "M", "La gráfica de $f(x)=x^6$ es simétrica respecto:", "del eje $y$", [("del origen", "confunde con impar"), ("del eje $x$", "no es función"), ("de la recta $y=x$", "confunde con la inversa")]),
        (S(2), "M", "¿En qué intervalo $f(x)=x^2$ es decreciente?", "$\\left]-\\infty,0\\right]$", [("$\\left[0,+\\infty\\right[$", "confunde"), ("$\\mathbb{R}$", "ignora el cambio"), ("en ninguno", "ignora la rama izquierda")]),
        (S(2), "A", "Si $f(x)=ax^4$ pasa por $(2,-8)$, entonces $a$ es:", "$-\\dfrac{1}{2}$", [("$-4$", "divide por $2$"), ("$-2$", "divide por $4$"), ("$\\dfrac{1}{2}$", "error de signo")]),
        (S(3), "B", "El recorrido de $f(x)=x^3$ es:", "$\\mathbb{R}$", [("$\\left[0,+\\infty\\right[$", "confunde con par"), ("$\\mathbb{R}-\\{0\\}$", "confunde con negativo"), ("$\\left]0,+\\infty\\right[$", "confunde con exponencial")]),
        (S(3), "M", "La función $f(x)=x^5$ es:", "impar y creciente", [("par y creciente", "confunde paridad"), ("impar y decreciente", "confunde monotonía"), ("par y decreciente", "confunde ambas")]),
        (S(3), "M", "Si $x^3=-64$, entonces $x$ es:", "$-4$", [("$4$", "error de signo"), ("$\\pm4$", "confunde con exponente par"), ("$-\\dfrac{64}{3}$", "divide")]),
        (S(4), "B", "El dominio de $f(x)=\\dfrac{1}{x^2}$ es:", "$\\mathbb{R}-\\{0\\}$", [("$\\mathbb{R}$", "olvida la división por cero"), ("$\\left]0,+\\infty\\right[$", "confunde con recorrido"), ("$\\left[0,+\\infty\\right[$", "confunde")]),
        (S(4), "M", "Las asíntotas de $f(x)=\\dfrac{1}{x}$ son:", "$x=0$ e $y=0$", [("solo $x=0$", "olvida la horizontal"), ("solo $y=0$", "olvida la vertical"), ("$y=x$", "confunde con la simetría")]),
        (S(4), "M", "El recorrido de $f(x)=\\dfrac{1}{x^2}$ es:", "$\\left]0,+\\infty\\right[$", [("$\\mathbb{R}-\\{0\\}$", "confunde con $1/x$"), ("$\\mathbb{R}$", "confunde"), ("$\\left[0,+\\infty\\right[$", "incluye el $0$")]),
        (S(4), "A", "Si $f(x)=\\dfrac{a}{x^2}$ pasa por $(3,2)$, entonces $a$ es:", "$18$", [("$6$", "multiplica por $3$"), ("$\\dfrac{2}{9}$", "divide"), ("$12$", "error al elevar")]),
        (S(5), "B", "Respecto de $y=x^2$, la gráfica de $y=-3x^2$:", "se refleja y se estira", [("se traslada $3$ hacia abajo", "confunde con $k$"), ("se comprime", "confunde"), ("se traslada $3$ a la izquierda", "confunde con $h$")]),
        (S(5), "M", "¿Cuál parábola es más cerrada?", "$y=4x^2$", [("$y=x^2$", "no compara $|a|$"), ("$y=\\dfrac{1}{4}x^2$", "es más abierta"), ("$y=-x^2$", "solo se refleja")]),
        (S(5), "A", "El recorrido de $f(x)=-\\dfrac{2}{x^2}$ es:", "$\\left]-\\infty,0\\right[$", [("$\\left]0,+\\infty\\right[$", "ignora la reflexión"), ("$\\mathbb{R}-\\{0\\}$", "confunde con impar"), ("$\\left]-\\infty,0\\right]$", "incluye el $0$")]),
        (S(6), "M", "Una función $ax^n$ par con asíntotas es, por ejemplo:", "$f(x)=x^{-2}$", [("$f(x)=x^{-1}$", "es impar"), ("$f(x)=x^2$", "no tiene asíntotas"), ("$f(x)=x^3$", "es impar sin asíntotas")]),
        (S(6), "M", "Si $f(-x)=-f(x)$ para todo $x$, la función es:", "impar", [("par", "confunde la definición"), ("creciente", "no se deduce"), ("constante", "no se deduce")]),
        (S(6), "A", "¿Qué tienen en común todas las funciones $x^n$ con $n$ entero?", "pasan por $(1,1)$", [("pasan por $(0,0)$", "no las de $n<0$"), ("son crecientes", "no las pares"), ("tienen dominio $\\mathbb{R}$", "no las de $n<0$")]),
        (S(7), "M", "Las asíntotas de $f(x)=\\dfrac{1}{x-2}+3$ son:", "$x=2$ e $y=3$", [("$x=-2$ e $y=3$", "signo de $h$"), ("$x=3$ e $y=2$", "intercambia"), ("$x=0$ e $y=0$", "ignora la traslación")]),
        (S(7), "M", "El vértice de $f(x)=(x+3)^2-1$ es:", "$(-3,-1)$", [("$(3,-1)$", "signo de $h$"), ("$(-3,1)$", "signo de $k$"), ("$(-1,-3)$", "intercambia")]),
        (S(7), "A", "La función $f(x)=(x-1)^3+2$ corta al eje $y$ en:", "$(0,1)$", [("$(0,2)$", "usa $k$"), ("$(0,3)$", "error de signo"), ("$(0,-1)$", "olvida $k$")]),
        (S(8), "B", "Si la arista de un cubo se duplica, su volumen:", "se multiplica por $8$", [("se duplica", "proporcionalidad directa"), ("se multiplica por $4$", "usa el cuadrado"), ("se multiplica por $6$", "piensa en caras")]),
        (S(8), "M", "Con $I=\\dfrac{k}{d^2}$, si la distancia se triplica la intensidad:", "se divide por $9$", [("se divide por $3$", "usa $n=-1$"), ("se multiplica por $9$", "ignora el signo del exponente"), ("no cambia", "confunde")]),
        (S(8), "M", "Para recorrer $240$ km a $v$ km/h se tarda $t=\\dfrac{240}{v}$. A $60$ km/h se tarda:", "$4$ h", [("$180$ h", "resta"), ("$14{.}400$ h", "multiplica"), ("$0{,}25$ h", "invierte")]),
        (S(8), "A", "Si el radio de una esfera aumenta $10\\%$, su volumen aumenta aproximadamente:", "$33{,}1\\%$", [("$10\\%$", "proporcionalidad directa"), ("$30\\%$", "multiplica $3\\cdot10$"), ("$21\\%$", "usa el cuadrado")]),
        (S(8), "A", "La distancia de frenado es proporcional a $v^2$. Si a $50$ km/h es $15$ m, a $100$ km/h es:", "$60$ m", [("$30$ m", "proporcionalidad directa"), ("$45$ m", "suma"), ("$225$ m", "eleva $15$")]),
    ]
    for sub, d_, e, ok, dis in sm:
        K.sm(sub, d_, e, ok, dis)
    vf = [(S(1), "B", "$f(x)=2^x$ es una función potencia.", False, "Es exponencial."), (S(1), "M", "$\\dfrac{3}{x^4}=3x^{-4}$.", True, "Exponente negativo."),
          (S(2), "B", "$x^2$ y $x^4$ pasan por $(-1,1)$.", True, "$(-1)^{par}=1$."), (S(2), "M", "Para $0<x<1$ se cumple $x^4>x^2$.", False, "Es al revés: $x^4<x^2$."),
          (S(3), "B", "$x^3$ es simétrica respecto del origen.", True, "Es impar."), (S(3), "M", "$-x^3$ es creciente.", False, "Es decreciente."),
          (S(4), "B", "$\\dfrac{1}{x}$ está definida en $x=0$.", False, "No se divide por $0$."), (S(4), "M", "$\\dfrac{1}{x^2}$ es siempre positiva.", True, "$x^2>0$ si $x\\ne0$."),
          (S(4), "M", "$\\dfrac{1}{x}$ es impar.", True, "$\\dfrac{1}{-x}=-\\dfrac1x$."), (S(5), "M", "$y=\\dfrac{1}{2}x^2$ es más abierta que $y=x^2$.", True, "$|a|<1$."),
          (S(5), "A", "$-x^4$ tiene un máximo en $(0,0)$.", True, "Se refleja la gráfica de $x^4$."), (S(6), "M", "Toda función potencia tiene dominio $\\mathbb{R}$.", False, "Las de $n<0$ excluyen el $0$."),
          (S(6), "M", "Una función par cumple $f(-x)=f(x)$.", True, "Definición."), (S(7), "M", "$\\dfrac{1}{x+1}-2$ tiene asíntota $x=1$.", False, "Es $x=-1$."),
          (S(8), "M", "Si el lado de un cuadrado se triplica, su área se triplica.", False, "Se multiplica por $9$."), (S(8), "A", "En $y=\\dfrac{k}{x}$, si $x$ se duplica, $y$ se reduce a la mitad.", True, "Proporcionalidad inversa.")]
    for sub, d_, e, v, j in vf:
        K.vf(sub, d_, e, v, j)
    K.tp(S(6), "M", "Relaciona cada función con su recorrido.", [("$x^2$", "$\\left[0,+\\infty\\right[$"), ("$x^3$", "$\\mathbb{R}$"), ("$x^{-1}$", "$\\mathbb{R}-\\{0\\}$"), ("$x^{-2}$", "$\\left]0,+\\infty\\right[$")], ["$\\left]-\\infty,0\\right]$"])
    K.tp(S(6), "M", "Relaciona cada función con su simetría o característica.", [("$x^4$", "par"), ("$x^5$", "impar sin asíntotas"), ("$x^{-3}$", "impar con asíntotas"), ("$-x^2$", "par con máximo")], ["sin simetría"])
    K.tp(S(1), "B", "Relaciona cada expresión con su valor si $x=2$.", [("$x^3$", "$8$"), ("$x^{-1}$", "$\\dfrac{1}{2}$"), ("$x^{-2}$", "$\\dfrac{1}{4}$"), ("$3x^2$", "$12$")], ["$6$"])
    K.tp(S(8), "M", "Relaciona cada situación con su modelo.", [("área de un cuadrado de lado $x$", "$x^2$"), ("volumen de un cubo de arista $x$", "$x^3$"), ("tiempo para $100$ km a velocidad $x$", "$\\dfrac{100}{x}$"), ("intensidad a distancia $x$", "$\\dfrac{k}{x^2}$")], ["$2^x$"])

    ficha = {"numero": 1, "titulo": "Funciones potencia", "oa": {"numero": "3", "texto": OA_TXT},
             "objetivo": "Reconocer las características de las funciones potencia $f(x)=ax^n$ con $n$ entero y usarlas para modelar situaciones de crecimiento y decrecimiento.",
             "indicadores": ["Evalúan funciones potencia.", "Determinan dominio, recorrido, simetría y monotonía según la paridad y el signo de $n$.", "Reconocen asíntotas cuando $n<0$.",
                             "Describen el efecto del coeficiente $a$ y de las traslaciones.", "Modelan situaciones con funciones potencia."],
             "definicion": "Una \\textbf{función potencia} es $f(x)=ax^n$, con $a\\ne0$ y $n$ entero.", "ejemplo": "$f(x)=x^3$ es impar y creciente; $f(x)=\\dfrac{1}{x^2}$ es par con asíntotas $x=0$ e $y=0$.", "figuras": []}
    K.escribir(ficha)
    registrar(entrada(cod, "4M", "funciones_potencia_y_trigonometricas", "I", "Funciones potencia", "OA 3", OA_TXT, "Función potencia con exponente entero.", K.carpeta, subs,
                      nota="Borrador: OA de la Formación General de 4° medio (Decreto 193/2019); falta contrastar número y texto con el Programa de Estudio."))


if __name__ == "__main__":
    potencia()
