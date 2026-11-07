"""Secciones adicionales v2: raíz cuadrada 8°, raíces 2°M, reales 2°M, logaritmos 2°M."""
from fractions import Fraction as Q
from math import isqrt, sqrt, log, pi
from mp import fr, num


def c2(x):
    return ("%.1f" % x).replace(".", "{,}")


def simp(n, k=2):
    c, r = 1, n
    p = 2
    while p ** k <= r:
        while r % (p ** k) == 0:
            r //= p ** k; c *= p
        p += 1
    return c, r


def rl(c, r, k=2):
    idx = "" if k == 2 else f"[{k}]"
    return str(c) if r == 1 else (str(c) if c != 1 else "") + f"\\sqrt{idx}{{{r}}}"


def extra_8b(b):
    b.seccion("Más raíces exactas", "Calcula.", [(f"$\\sqrt{{{num(n*n)}}}$", f"${n}$", "B") for n in [12, 14, 17, 18, 19, 21, 24, 35, 50, 60, 80, 99]], cols=6, cols_sol=6)
    it = [(f"$\\sqrt{{{n}}}$", f"$\\approx{c2(sqrt(n))}$", "M") for n in [2, 3, 5, 7, 11, 18, 27, 40, 60, 95]]
    b.seccion("Estimación con un decimal", "Estima cada raíz con un decimal (comprueba elevando al cuadrado).", it, cols=5, cols_sol=5)
    it = [(f"$\\sqrt{{{t.replace(',', '{,}')}}}$", f"${r}$", "M") for t, r in [("0,09", "0{,}3"), ("0,81", "0{,}9"), ("1,44", "1{,}2"), ("2,25", "1{,}5"),
          ("0,0049", "0{,}07"), ("6,25", "2{,}5"), ("0,16", "0{,}4"), ("12,25", "3{,}5")]]
    b.seccion("Raíces de decimales", "Calcula.", it, cols=4, cols_sol=4)
    it = [(f"$\\sqrt{{{fr(q)}}}$", f"${fr(Q(isqrt(q.numerator), isqrt(q.denominator)))}$", "B") for q in [Q(16, 25), Q(49, 64), Q(1, 81), Q(121, 100), Q(9, 400), Q(225, 16), Q(64, 169), Q(4, 361)]]
    b.seccion("Raíces de fracciones", "Calcula.", it, cols=4, cols_sol=4)
    vf = [(r"$\sqrt{16}+\sqrt{9}=\sqrt{25}$", r"F: $7\neq5$"), (r"$\sqrt{4\cdot25}=\sqrt4\cdot\sqrt{25}$", "V"), (r"$\sqrt{0{,}4}=0{,}2$", r"F: $0{,}2^2=0{,}04$"),
          (r"$\sqrt{81}=\pm9$", r"F: la raíz cuadrada es $9$"), (r"$(\sqrt{7})^2=7$", "V"), (r"$\sqrt{50}$ está entre $7$ y $8$", "V")]
    b.seccion("Verdadero o falso", "", [x + ("A",) for x in vf], cols=2, cols_sol=3)
    it = [(r"$\sqrt{\square}=13$", "$169$"), (r"$\square^2=196$", "$14$"), (r"$\sqrt{\square}=0{,}6$", r"$0{,}36$"), (r"$\sqrt{\square}=\dfrac{3}{7}$", r"$\dfrac{9}{49}$"),
          (r"$\sqrt{36}\cdot\square=30$", "$5$"), (r"$\sqrt{\square}+\sqrt{16}=9$", "$25$"), (r"$\sqrt{\square\cdot4}=10$", "$25$"), (r"$\sqrt{2^{\square}}=8$", "$6$")]
    b.seccion("Número que falta", "", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"Un cuadrado tiene área $2{,}25$ m$^2$. ¿Cuánto mide su lado?", r"$1{,}5$ m"), (r"El perímetro de un cuadrado de área $324$ cm$^2$ es:", r"$72$ cm"),
          (r"Un huerto cuadrado de $400$ m$^2$ se divide en $4$ cuadrados iguales. ¿Lado de cada uno?", r"$10$ m"),
          (r"¿Cuántas baldosas cuadradas de $50$ cm de lado cubren un piso cuadrado de $9$ m$^2$?", r"Lado $3$ m: $6\cdot6=36$"),
          (r"El área de un cuadrado es $\dfrac{49}{4}$ cm$^2$. ¿Su lado?", r"$\dfrac{7}{2}$ cm"), (r"Se forma un cuadrado con $289$ fichas. ¿Cuántas por lado?", r"$17$"),
          (r"Un cuadrado tiene el doble de área que otro de lado $3$ cm. Estima su lado con un decimal.", r"$\sqrt{18}\approx4{,}2$ cm"),
          (r"\desafio ¿Qué número natural es igual al doble de su raíz cuadrada?", r"$4$ (y $0$)")]
    b.seccion("Problemas geométricos", "", [x + ("M",) for x in it], cols=1, cols_sol=2)


def extra_2m_raices(b):
    it = []
    for n, k in [(12, 2), (45, 2), (63, 2), (98, 2), (128, 2), (300, 2), (40, 3), (135, 3), (375, 3), (32, 4), (243, 4), (64, 5)]:
        c, r = simp(n, k); assert c ** k * r == n
        it.append((f"$\\sqrt{'' if k == 2 else f'[{k}]'}{{{n}}}$", f"${rl(c, r, k)}$", "B" if k == 2 else "M"))
    b.seccion("Más simplificaciones", "", it, cols=6, cols_sol=6)
    it = [(f"${c}\\sqrt{{{r}}}$", f"$\\sqrt{{{c*c*r}}}$", "M") for c, r in [(3, 2), (5, 3), (2, 7), (4, 5), (10, 2), (6, 3)]]
    it += [(r"$2\sqrt[3]{5}$", r"$\sqrt[3]{40}$", "M"), (r"$3\sqrt[3]{2}$", r"$\sqrt[3]{54}$", "M")]
    b.seccion("Introducir factores en la raíz", "Escribe como una sola raíz.", it, cols=4, cols_sol=4)
    it = [(r"$\sqrt{3}\cdot\sqrt{27}$", "$9$"), (r"$\sqrt{8}\cdot\sqrt{18}$", "$12$"), (r"$\sqrt[3]{2}\cdot\sqrt[3]{32}$", "$4$"), (r"$3\sqrt{2}\cdot4\sqrt{8}$", "$48$"),
          (r"$\sqrt{10}\cdot\sqrt{15}$", r"$5\sqrt6$"), (r"$\dfrac{\sqrt{90}}{\sqrt{10}}$", "$3$"), (r"$\dfrac{6\sqrt{20}}{3\sqrt{5}}$", "$4$"), (r"$\left(2\sqrt{3}\right)^2$", "$12$")]
    b.seccion("Más multiplicaciones y divisiones", "", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\sqrt{12}+\sqrt{48}$", r"$6\sqrt3$"), (r"$\sqrt{200}-\sqrt{50}$", r"$5\sqrt2$"), (r"$\sqrt{28}+\sqrt{63}-\sqrt{7}$", r"$4\sqrt7$"),
          (r"$2\sqrt{45}-3\sqrt{20}+\sqrt{5}$", r"$\sqrt5$"), (r"$\sqrt[3]{24}+\sqrt[3]{81}$", r"$5\sqrt[3]{3}$"), (r"$\sqrt{2}\left(\sqrt{8}+\sqrt{18}\right)$", "$10$"),
          (r"$\left(\sqrt{5}+1\right)^2$", r"$6+2\sqrt5$"), (r"$\left(\sqrt{7}+\sqrt{2}\right)\left(\sqrt{7}-\sqrt{2}\right)$", "$5$")]
    b.seccion("Más reducción y productos", "", [x + ("A",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\dfrac{12}{\sqrt{6}}$", r"$2\sqrt6$"), (r"$\dfrac{5}{\sqrt{10}}$", r"$\dfrac{\sqrt{10}}{2}$"), (r"$\dfrac{2}{\sqrt[3]{2}}$", r"$\sqrt[3]{4}$"),
          (r"$\dfrac{3}{\sqrt{2}-1}$", r"$3\sqrt2+3$"), (r"$\dfrac{\sqrt{2}}{\sqrt{2}+1}$", r"$2-\sqrt2$"), (r"$\dfrac{6}{\sqrt{5}-\sqrt{3}}$", r"$3\sqrt5+3\sqrt3$")]
    b.seccion("Más racionalización", "", [x + ("A",) for x in it], cols=3, cols_sol=3)
    err = [(r"$\sqrt{9+16}=3+4$", r"$\sqrt{25}=5$"), (r"$\sqrt{2}+\sqrt{3}=\sqrt{5}$", r"No son semejantes: no se suman."), (r"$2\sqrt{3}=\sqrt{6}$", r"$2\sqrt3=\sqrt{12}$"),
           (r"$\sqrt{50}=25\sqrt{2}$", r"$5\sqrt2$"), (r"$\dfrac{1}{\sqrt3}=\dfrac{\sqrt3}{9}$", r"$\dfrac{\sqrt3}{3}$"), (r"$\sqrt[3]{-27}$ no existe", r"Existe: $-3$")]
    b.seccion("Detecta y corrige el error", "", [x + ("M",) for x in err], cols=2, cols_sol=2)


def extra_reales(b):
    nums = [(r"$\sqrt{36}$", r"$\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}$"), (r"$\sqrt{12}$", r"$\mathbb{I},\mathbb{R}$"), (r"$-\dfrac{8}{2}$", r"$\mathbb{Z},\mathbb{Q},\mathbb{R}$"),
            (r"$3{,}1416$", r"$\mathbb{Q},\mathbb{R}$"), (r"$\pi+1$", r"$\mathbb{I},\mathbb{R}$"), (r"$\sqrt{0{,}25}$", r"$\mathbb{Q},\mathbb{R}$"), (r"$\sqrt[3]{-64}$", r"$\mathbb{Z},\mathbb{Q},\mathbb{R}$"),
            (r"$\dfrac{\sqrt{8}}{\sqrt{2}}$", r"$=2$: $\mathbb{N},\mathbb{Z},\mathbb{Q},\mathbb{R}$"), (r"$0{,}12\overline{3}$", r"$\mathbb{Q},\mathbb{R}$"), (r"$\sqrt{3}-\sqrt{3}$", r"$=0$: $\mathbb{Z},\mathbb{Q},\mathbb{R}$"),
            (r"$\dfrac{1}{\sqrt{5}}$", r"$\mathbb{I},\mathbb{R}$"), (r"$\sqrt{-9}$", r"No es real")]
    b.seccion("Más clasificación", "", [x + ("B",) for x in nums], cols=4, cols_sol=2)
    ap = [(r"\sqrt{8}", sqrt(8)), (r"\sqrt{15}", sqrt(15)), (r"\pi^2", pi ** 2), (r"\sqrt{2}\cdot\pi", sqrt(2) * pi), (r"3-\sqrt{5}", 3 - sqrt(5)),
          (r"\dfrac{\sqrt{3}}{2}", sqrt(3) / 2), (r"\sqrt{7}+\sqrt{2}", sqrt(7) + sqrt(2)), (r"\dfrac{\pi}{4}", pi / 4), (r"\sqrt[3]{20}", 20 ** (1 / 3)), (r"5\sqrt{3}", 5 * sqrt(3))]
    b.seccion("Más aproximaciones", "Redondea a la centésima.", [(f"${l}$", f"${('%.2f' % v).replace('.', '{,}')}$", "M") for l, v in ap], cols=5, cols_sol=5)
    it = []
    for n in [7, 19, 31, 50, 77, 120, 200, 2, 1000, 85]:
        r = isqrt(n); it.append((f"$\\sqrt{{{n}}}$", f"${r}<\\sqrt{{{n}}}<{r+1}$", "B"))
    b.seccion("Más acotación", "", it, cols=5, cols_sol=3)
    it = [(r"Ordena: $\sqrt{5}$, \ $2{,}2$, \ $\dfrac{9}{4}$, \ $2{,}\overline{2}$.", r"$2{,}2<2{,}\overline2<\sqrt5<\dfrac94$"),
          (r"Ordena: $-\sqrt{3}$, \ $-1{,}7$, \ $-\dfrac{7}{4}$, \ $-\sqrt{2}$.", r"$-\dfrac74<-\sqrt3<-1{,}7<-\sqrt2$"),
          (r"Ordena: $\pi$, \ $\sqrt{10}$, \ $3{,}14$, \ $\dfrac{355}{113}$.", r"$3{,}14<\pi<\dfrac{355}{113}<\sqrt{10}$"),
          (r"¿Qué número es mayor: $3\sqrt{2}$ o $2\sqrt{3}$?", r"$3\sqrt2=\sqrt{18}>\sqrt{12}$"), (r"¿Qué número es mayor: $\sqrt{2}+\sqrt{3}$ o $\sqrt{10}$?", r"$\sqrt2+\sqrt3\approx3{,}15<3{,}16$: $\sqrt{10}$"),
          (r"Escribe dos irracionales entre $3$ y $4$.", r"Ej.: $\sqrt{10}$ y $\pi$")]
    b.seccion("Orden en los reales", "", [x + ("M",) for x in it], cols=1, cols_sol=2)
    vf = [(r"Todo número real es racional o irracional.", "V"), (r"$\sqrt{4}$ es irracional.", "F"), (r"El producto de dos irracionales siempre es irracional.", r"F: $\sqrt2\cdot\sqrt2=2$"),
          (r"Racional $+$ irracional es irracional.", "V"), (r"$0{,}\overline{9}$ es irracional.", r"F: es $1$"), (r"$\mathbb{Q}\cup\mathbb{I}=\mathbb{R}$", "V"),
          (r"Entre dos racionales hay un irracional.", "V"), (r"$\dfrac{22}{7}=\pi$", "F")]
    b.seccion("Verdadero o falso", "", [x + ("A",) for x in vf], cols=2, cols_sol=4)
    it = [(r"Construye con regla y compás $\sqrt{2}$ (catetos $1$ y $1$).", r"Hipotenusa del triángulo rectángulo isósceles de catetos $1$."),
          (r"Construye $\sqrt{10}$ usando catetos $1$ y $3$.", r"$\sqrt{1^2+3^2}=\sqrt{10}$"), (r"¿Qué catetos enteros sirven para construir $\sqrt{13}$?", r"$2$ y $3$"),
          (r"¿Qué catetos enteros sirven para construir $\sqrt{17}$?", r"$1$ y $4$"), (r"La diagonal de un rectángulo de $2$ por $5$, ¿es racional?", r"$\sqrt{29}$: irracional"),
          (r"La diagonal de un rectángulo de $6$ por $8$, ¿es racional?", r"$10$: racional")]
    b.seccion("Irracionales en la recta y con Pitágoras", "", [x + ("M",) for x in it], cols=1, cols_sol=1)
    it = [(r"Un terreno cuadrado tiene área $50$ m$^2$. ¿Su lado es racional? Aproxímalo.", r"$5\sqrt2\approx7{,}07$ m, irracional."),
          (r"Una rueda de diámetro $70$ cm da $100$ vueltas. ¿Cuántos metros recorre? (Usa $\pi\approx3{,}14$.)", r"$\approx219{,}8$ m"),
          (r"¿Cuántos cm mide la diagonal de una pantalla de $30$ por $40$ cm?", r"$50$ cm"), (r"La diagonal de un cubo de arista $1$ mide $\sqrt{3}$. Aproxímala.", r"$\approx1{,}73$"),
          (r"Un cuadrado de área $2$ y otro de área $8$: ¿cuántas veces mayor es el lado del segundo?", r"$\dfrac{\sqrt8}{\sqrt2}=2$ veces"),
          (r"\desafio Muestra que $\sqrt{2}+\sqrt{8}=\sqrt{18}$.", r"$\sqrt2+2\sqrt2=3\sqrt2=\sqrt{18}$")]
    b.seccion("Problemas", "", [x + ("M",) for x in it], cols=1, cols_sol=1)


def extra_log(b):
    lst = [(2, 64), (3, 243), (7, 49), (10, 10), (2, Q(1, 32)), (5, Q(1, 5)), (16, 4), (125, 5), (Q(1, 3), 81), (100, 10), (9, 27), (4, Q(1, 8)), (10, Q(1, 1000)), (2, 1), (36, 6), (Q(1, 2), Q(1, 16))]
    it = []
    for bb, x in lst:
        v = Q(log(float(x)) / log(float(bb))).limit_denominator(10)
        assert abs(float(Q(bb)) ** float(v) - float(Q(x))) < 1e-9
        base = "" if bb == 10 else f"_{{{fr(Q(bb))}}}"
        it.append((f"$\\log{base} {fr(Q(x))}$", f"${fr(v)}$", "B" if v.denominator == 1 and v > 0 else "M"))
    b.seccion("Más cálculo de logaritmos", "", it, cols=4, cols_sol=8)
    it = [(r"$3^4=81$", r"$\log_3 81=4$"), (r"$10^{3}=1000$", r"$\log1000=3$"), (r"$8^{\frac13}=2$", r"$\log_8 2=\dfrac13$"), (r"$2^{-4}=\dfrac{1}{16}$", r"$\log_2\dfrac{1}{16}=-4$"),
          (r"$\log_6 36=2$", r"$6^2=36$"), (r"$\log_{25}5=\dfrac12$", r"$25^{\frac12}=5$"), (r"$\log 0{,}1=-1$", r"$10^{-1}=0{,}1$"), (r"$\log_3\dfrac{1}{81}=-4$", r"$3^{-4}=\dfrac{1}{81}$")]
    b.seccion("Más transformaciones", "", [x + ("B",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\log_2 6+\log_2\dfrac{2}{3}$", "$2$"), (r"$\log_4 48-\log_4 3$", "$2$"), (r"$\log 8+\log 125$", "$3$"), (r"$\log_3 54-\log_3 2$", "$3$"),
          (r"$4\log_2 \sqrt{2}$", "$2$"), (r"$\log_5 \sqrt[3]{25}$", r"$\dfrac23$"), (r"$\log_2 3\cdot\log_3 8$", "$3$"), (r"$\dfrac{\log 81}{\log 3}$", "$4$"),
          (r"$\log 2+\log 5-\log 100$", "$-1$"), (r"$\log_6 9+2\log_6 2$", "$2$")]
    b.seccion("Más propiedades", "", [x + ("M",) for x in it], cols=4, cols_sol=5)
    it = [(r"$\log(x\,y)$", r"$\log x+\log y$"), (r"$\log\dfrac{x^2}{y}$", r"$2\log x-\log y$"), (r"$\log\sqrt{x}$", r"$\dfrac12\log x$"), (r"$\log_2(8x^3)$", r"$3+3\log_2 x$"),
          (r"$\log x+\log 3$", r"$\log 3x$"), (r"$2\log a-\log b$", r"$\log\dfrac{a^2}{b}$"), (r"$\log_3 x-\log_3 9$", r"$\log_3\dfrac{x}{9}$"), (r"$\dfrac{1}{2}\log m+\log n$", r"$\log(n\sqrt m)$")]
    b.seccion("Desarrollar y reducir", "Desarrolla (1 a 4) o escribe como un solo logaritmo (5 a 8).", [x + ("A",) for x in it], cols=4, cols_sol=4)
    eq = [(r"$5^x=625$", "x=4"), (r"$2^{x-3}=\dfrac{1}{4}$", "x=1"), (r"$9^x=27$", r"x=\dfrac32"), (r"$\log_x 8=3$", "x=2"), (r"$\log_5(2x-1)=2$", "x=13"),
          (r"$\log x+\log 4=2$", "x=25"), (r"$\log_2 x-\log_2 3=1$", "x=6"), (r"$\left(\dfrac{1}{2}\right)^x=8$", "x=-3"), (r"$10^{2x}=1000$", r"x=\dfrac32"), (r"$\log_3(x^2)=4$", r"x=\pm9")]
    b.seccion("Más ecuaciones", "", [(e, f"${v}$", "A") for e, v in eq], cols=5, cols_sol=5)
    it = [(r"Una inversión se duplica cada $6$ años. ¿En cuántos años se multiplica por $16$?", r"$6\log_2 16=24$ años"),
          (r"Una sustancia pierde la mitad cada $3$ h. ¿Cuándo queda $\dfrac{1}{32}$ de la inicial?", r"$3\cdot5=15$ h"),
          (r"El sonido: $L=10\log\dfrac{I}{I_0}$. ¿Cuántos decibeles si $I=10^{6}I_0$?", r"$60$ dB"), (r"¿Cuántas cifras tiene $2^{10}$? Usa $\log2\approx0{,}301$.", r"$\log2^{10}\approx3{,}01$: $4$ cifras"),
          (r"Un sismo de magnitud $8$ comparado con uno de $5$: ¿cuántas veces su amplitud?", r"$10^3=1{.}000$"), (r"Una bacteria se triplica cada hora. ¿Cuándo llega a $729$?", r"$\log_3 729=6$ h")]
    b.seccion("Más problemas", "", [x + ("M",) for x in it], cols=1, cols_sol=1)


def extra_fin(br, bre, bl):
    it = [(f"$\\sqrt{idx}{{{b_}^{{{e}}}}}$", f"${num(b_**(e//k))}$", "B") for b_, e, k, idx in
          [(2, 6, 2, ""), (3, 4, 2, ""), (5, 6, 3, "[3]"), (2, 12, 4, "[4]"), (10, 6, 3, "[3]"), (7, 4, 2, ""), (3, 10, 5, "[5]"), (4, 6, 3, "[3]"), (6, 4, 4, "[4]"), (2, 15, 5, "[5]")]]
    it += [(r"$\sqrt{x^{8}}$", r"$x^4$", "M"), (r"$\sqrt[3]{a^{6}b^{3}}$", r"$a^2b$", "M")]
    br.seccion("Raíz de una potencia", "Calcula o simplifica.", it, cols=4, cols_sol=6)
    it = [(r"$(2+\sqrt{3})(2-\sqrt{3})$", "$1$"), (r"$(\sqrt{5}-1)^2$", r"$6-2\sqrt5$"), (r"$\sqrt{2}(\sqrt{2}+3)$", r"$2+3\sqrt2$"), (r"$(1+\sqrt{2})^2-2\sqrt{2}$", "$3$"),
          (r"$\dfrac{\sqrt{12}+\sqrt{27}}{\sqrt{3}}$", "$5$"), (r"$(3\sqrt{2})^2-(2\sqrt{3})^2$", "$6$"), (r"$\pi\cdot\dfrac{2}{\pi}$", "$2$"), (r"$\sqrt{3}\cdot\sqrt{6}\cdot\sqrt{2}$", "$6$"),
          (r"$(\sqrt{7}-\sqrt{3})(\sqrt{7}+\sqrt{3})$", "$4$"), (r"$\dfrac{6}{\sqrt{3}}-\sqrt{12}$", "$0$"), (r"$(\sqrt{2}+\sqrt{8})^2$", "$18$"), (r"$2\sqrt{5}\cdot3\sqrt{20}$", "$60$")]
    bre.seccion("Operaciones con irracionales", "Calcula; indica si el resultado es racional.", [x + ("M",) for x in it], cols=3, cols_sol=4)
    it = [(r"$\log_{\square}49=2$", "$7$"), (r"$\log_2\square=5$", "$32$"), (r"$\log_3 \square=-2$", r"$\dfrac19$"), (r"$\log\square=4$", r"$10{.}000$"),
          (r"$\log_{\square}2=\dfrac{1}{3}$", "$8$"), (r"$\log_5 125=\square$", "$3$"), (r"$\log_{\square}\dfrac{1}{4}=-1$", "$4$"), (r"$\log_9\square=\dfrac{3}{2}$", "$27$")]
    bl.seccion("Número que falta", "", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\log_2 10$ (usa $\log2\approx0{,}301$)", r"$\approx3{,}32$"), (r"$\log_5 2$ ($\log5\approx0{,}699$)", r"$\approx0{,}43$"),
          (r"$\log_3 7$ ($\log3\approx0{,}477$, $\log7\approx0{,}845$)", r"$\approx1{,}77$"), (r"$\log 6$ a partir de $\log2$ y $\log3$", r"$\approx0{,}778$")]
    bl.seccion("Cambio de base y aproximación", "", [x + ("A",) for x in it], cols=2, cols_sol=2)
