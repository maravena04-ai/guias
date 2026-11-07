"""Secciones adicionales v2 para los bancos de potencias (se agregan a los bancos de linea_potencias.py)."""
from fractions import Fraction as Q
from mp import F, POW, POWQ, fr, dec, num, cientifica

PAL = {1: "diez", 2: "cien", 3: "mil", 4: "diez mil", 5: "cien mil", 6: "un millón", 7: "diez millones", 8: "cien millones", 9: "mil millones"}


def L(q):
    return dec(Q(q))


def extra_7b(b):
    it = [(f"Escribe con palabras: $10^{{{n}}}$", PAL[n], "B") for n in [2, 4, 5, 6, 7, 9]]
    it += [("Escribe como potencia de 10: " + PAL[n], f"$10^{{{n}}}$", "B") for n in [3, 8]]
    b.seccion("Lectura y escritura de potencias de 10", "", it, cols=2, cols_sol=4)
    it = []
    for n, pos in [(47852, 3), (309450, 4), (1270000, 6), (58063, 1), (906004, 5), (73, 0), (4500200, 2), (88888, 4), (12345678, 7), (60708, 2)]:
        dig = int(str(n)[-(pos + 1)])
        it.append((f"En ${num(n)}$, ¿qué valor tiene la cifra ubicada en la posición $10^{{{pos}}}$?", f"${dig}\\cdot10^{{{pos}}}={num(dig * 10**pos)}$", "B" if pos < 4 else "M"))
    b.seccion("Valor posicional", "", it, cols=1, cols_sol=2)
    it = []
    for x, op, n in [("4,7", "*", 1), ("0,32", "*", 3), ("15", "*", 6), ("6,005", "*", 2), ("2,4", "*", 7), ("830", "/", 1), ("56000", "/", 4),
                     ("7", "/", 3), ("0,9", "/", 2), ("123,4", "/", 5), ("0,0081", "*", 4), ("3", "/", 6), ("25,6", "*", 3), ("1000", "/", 3), ("0,07", "*", 5), ("406", "/", 4)]:
        v = Q(x.replace(",", ".")) * (10 ** n if op == "*" else Q(1, 10 ** n))
        xl = x.replace(",", "{,}") if "," in x else num(int(x))
        it.append((f"\\mbox{{${xl}{'\\cdot' if op == '*' else ':'}10^{{{n}}}$}}", f"${L(v)}$", "B" if n < 4 else "M"))
    b.seccion("Más multiplicaciones y divisiones por potencias de 10", "", it, cols=4, cols_sol=4)
    pares = [("3\\cdot10^5", Q(3 * 10**5), "8\\cdot10^4", Q(8 * 10**4)), ("1{,}2\\cdot10^7", Q("1.2") * 10**7, "9{,}9\\cdot10^6", Q("9.9") * 10**6),
             ("5\\cdot10^3", Q(5000), "50\\cdot10^2", Q(5000)), ("7{,}1\\cdot10^9", Q("7.1") * 10**9, "7{,}01\\cdot10^9", Q("7.01") * 10**9),
             ("2\\cdot10^8", Q(2 * 10**8), "2\\cdot10^{10}", Q(2 * 10**10)), ("4{,}5\\cdot10^4", Q(45000), "45{.}000", Q(45000))]
    it = [(f"Completa con $<$, $>$ o $=$: \\; ${l1}\\ \\square\\ {l2}$", "$" + ("<" if v1 < v2 else (">" if v1 > v2 else "=")) + "$", "M") for l1, v1, l2, v2 in pares]
    for a_, m, b_, n in [(2, 3, 4, 5), (3, 2, 3, 4), (1.5, 6, 2, 3), (2.5, 4, 4, 2), (1.2, 5, 5, 3), (4, 7, 2, 1)]:
        prod = Q(str(a_)) * Q(str(b_)) * 10 ** (m + n)
        it.append((f"\\mbox{{$({str(a_).replace('.', '{,}')}\\cdot10^{{{m}}})\\cdot({str(b_).replace('.', '{,}')}\\cdot10^{{{n}}})$}}", f"${cientifica(prod)}$", "A"))
    b.seccion("Comparación y producto en notación científica", "Compara (1 a 6) o multiplica y expresa en notación científica (7 a 12).", it, cols=2, cols_sol=3)
    it = [(r"$10^{\square}=100{.}000$", "$5$"), (r"$4{,}5\cdot10^{\square}=45{.}000$", "$4$"), (r"$\square\cdot10^3=7{.}200$", r"$7{,}2$"),
          (r"$38\cdot10^{\square}=3{.}800{.}000$", "$5$"), (r"$\square:10^2=0{,}61$", "$61$"), (r"$1{,}06\cdot10^{\square}=106{.}000{.}000$", "$8$"),
          (r"$500{.}000=5\cdot10^{\square}$", "$5$"), (r"$10^3\cdot10^{\square}=10^7$", "$4$")]
    b.seccion("Número que falta", "", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"¿Cuántos metros hay en $3{,}5$ km?", r"$3{,}5\cdot10^3=3{.}500$ m"), (r"¿Cuántos gramos hay en $0{,}25$ kg?", r"$250$ g"),
          (r"¿Cuántos milímetros hay en $4$ m?", r"$4\cdot10^3=4{.}000$ mm"), (r"¿Cuántos km son $85{.}000$ m?", r"$85$ km"),
          (r"¿Cuántos litros son $7{.}500$ mL?", r"$7{,}5$ L"), (r"¿Cuántos centímetros hay en $2$ km?", r"$2\cdot10^5=200{.}000$ cm"),
          (r"Un archivo pesa $3\cdot10^6$ bytes. ¿Cuántos megabytes son si $1$ MB $=10^6$ bytes?", r"$3$ MB"), (r"¿Cuántos segundos hay en $10^3$ minutos?", r"$60{.}000=6\cdot10^4$ s")]
    b.seccion("Unidades de medida y potencias de 10", "", [x + ("M",) for x in it], cols=1, cols_sol=2)
    it = [(r"\desafio ¿Cuántas cifras tiene $10^{12}$? ¿Y $5\cdot10^{12}$?", r"$13$ y $13$"),
          (r"\desafio Si escribes todos los números de $1$ a $10^3$, ¿cuántas veces escribes la cifra $0$?", r"$192$ veces ($9+180+3$)."),
          (r"La población mundial es cerca de $8\cdot10^9$ y la de Chile $2\cdot10^7$. ¿Cuántas veces es mayor la mundial?", r"$400$ veces."),
          (r"Un grano de arroz pesa $0{,}02$ g. ¿Cuántos granos hay en $1$ kg ($10^3$ g)? Usa notación científica.", r"$1{.}000:0{,}02=50{.}000=5\cdot10^4$ granos.")]
    b.seccion("Desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)


def extra_8b(b):
    it = [((f"${x}^{{{n}}}$"), f"${num(x**n)}$", "B") for x, n in [(2, 4), (2, 5), (3, 4), (2, 6), (4, 3), (5, 4), (12, 2), (20, 3), (1, 9), (0, 5), (11, 3), (25, 2)]]
    b.seccion("Más potencias", "Calcula.", it, cols=6, cols_sol=6)
    it = [(f"Escribe ${num(v)}$ como potencia de base ${bs}$.", f"${bs}^{{{e}}}$", "M") for v, bs, e in [(32, 2, 5), (81, 3, 4), (1000, 10, 3), (343, 7, 3), (64, 4, 3), (64, 8, 2), (256, 2, 8), (625, 5, 4)]]
    b.seccion("Escritura como potencia de una base dada", "", it, cols=2, cols_sol=4)
    it = []
    for x, m, n in [(2, 4, 3), (5, 2, 3), (3, 1, 3), (7, 2, 1), (10, 3, 3), (6, 2, 2), (2, 1, 6), (4, 2, 2), (9, 1, 2), (11, 1, 1)]:
        it.append((f"${x}^{{{m}}}\\cdot{x}^{{{n}}}$", f"${x}^{{{m+n}}}={num(x**(m+n))}$", "B"))
    for x, m, n in [(2, 7, 4), (3, 5, 2), (10, 6, 3), (5, 4, 3), (7, 3, 3), (4, 5, 4), (6, 4, 1), (8, 3, 2), (12, 3, 1), (9, 2, 2)]:
        it.append((f"${x}^{{{m}}}:{x}^{{{n}}}$", f"${x}^{{{m-n}}}={num(x**(m-n))}$", "B"))
    b.seccion("Igual base: multiplicación y división", "Escribe como una sola potencia y calcula.", it, cols=4, cols_sol=4)
    it = [(f"${p}^{{{n}}}\\cdot{q}^{{{n}}}$", f"${p*q}^{{{n}}}={num((p*q)**n)}$", "M") for p, q, n in [(5, 4, 3), (25, 4, 2), (2, 50, 2), (3, 3, 3)]]
    it += [(f"${p}^{{{n}}}:{q}^{{{n}}}$", f"${p//q}^{{{n}}}={num((p//q)**n)}$", "M") for p, q, n in [(18, 6, 3), (45, 9, 2), (100, 20, 3), (14, 7, 3)]]
    b.seccion("Igual exponente", "Escribe como una sola potencia y calcula.", it, cols=4, cols_sol=4)
    vf = [(r"$2^3\cdot2^2=2^6$", r"F: $2^5$"), (r"$3^2\cdot4^2=12^2$", "V"), (r"$5^3:5^3=1$", "V"), (r"$2^3+2^3=2^6$", r"F: $16\neq64$"),
          (r"$(2+3)^2=2^2+3^2$", r"F: $25\neq13$"), (r"$10^2\cdot10^3=100^5$", r"F: $10^5$"), (r"$6^3:2^3=3^3$", "V"), (r"$4^2=2^4$", r"V: ambos $16$")]
    b.seccion("Verdadero o falso", "Indica V o F y justifica.", [x + ("A",) for x in vf], cols=2, cols_sol=4)
    it = [(r"$2^{\square}\cdot2^3=2^5$", "$2$"), (r"$7^3:7^{\square}=7$", "$2$"), (r"$\square^3=125$", "$5$"), (r"$\square^2=169$", "$13$"),
          (r"$3^2\cdot\square^2=36^2$", "$12$"), (r"$10^{\square}=1{.}000$", "$3$"), (r"$4^3:\square^3=8$", "$2$"), (r"$\square^3\cdot2^3=1{.}000$", "$5$")]
    b.seccion("Número que falta", "", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"Un cuadrado tiene lado $13$ cm. ¿Área?", r"$169$ cm$^2$"), (r"Un cubo tiene arista $6$ cm. ¿Volumen?", r"$216$ cm$^3$"),
          (r"Un cubo tiene volumen $64$ cm$^3$. ¿Arista?", r"$4$ cm"), (r"Si la arista de un cubo se duplica, ¿cuántas veces aumenta su volumen?", r"$2^3=8$ veces"),
          (r"Si el lado de un cuadrado se triplica, ¿cuántas veces aumenta su área?", r"$3^2=9$ veces"), (r"¿Cuántos cubitos de $1$ cm forman un cubo de $5$ cm?", r"$125$"),
          (r"Una caja cúbica de $30$ cm de arista, ¿cuántos litros caben? ($1$ L $=1{.}000$ cm$^3$)", r"$27$ L"), (r"Un terreno de $2^3$ m por $2^4$ m, ¿área como potencia?", r"$2^7=128$ m$^2$")]
    b.seccion("Áreas y volúmenes", "", [x + ("M",) for x in it], cols=1, cols_sol=2)
    it = [(r"Una cadena de mensajes: cada persona envía a $3$. ¿Cuántos mensajes nuevos en la ronda $5$?", r"$3^5=243$"),
          (r"Una hoja se dobla por la mitad $6$ veces. ¿Cuántas capas quedan?", r"$2^6=64$"),
          (r"\desafio ¿Cuál es la última cifra de $2^{20}$? (Observa el patrón $2,4,8,6$.)", r"$6$"),
          (r"\desafio ¿Qué es mayor: $2^{10}$ o $10^3$?", r"$2^{10}=1{.}024>1{.}000$"),
          (r"\desafio Un tablero de $8\times8$: en la casilla $1$ hay $1$ grano, en la $2$ hay $2$, en la $3$ hay $4$... ¿Cuántos hay en la casilla $10$?", r"$2^9=512$"),
          (r"Expresa $2^3\cdot3^3\cdot5^3$ como una sola potencia y calcula.", r"$30^3=27{.}000$")]
    b.seccion("Patrones y desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)


def extra_1m(b):
    it = [((f"$\\left({fr(Q(p, q))}\\right)^{{{n}}}$"), f"${fr(Q(p, q) ** n)}$", "B" if abs(n) < 3 else "M") for p, q, n in
          [(2, 7, 2), (-3, 4, 3), (1, 5, 3), (-5, 2, 2), (-1, 3, 4), (7, 10, 2), (-2, 9, 2), (3, 2, 4), (-6, 5, 3), (1, 2, 6)]]
    b.seccion("Más potencias de base racional", "Calcula.", it, cols=5, cols_sol=5)
    it = [((f"$\\left({fr(Q(p, q))}\\right)^{{{n}}}$" if q != 1 or p < 0 else f"${p}^{{{n}}}$"), f"${fr(Q(p, q) ** n)}$", "M") for p, q, n in
          [(4, 1, -3), (2, 5, -3), (-1, 4, -2), (-3, 1, -4), (5, 6, -1), (-2, 3, -4), (10, 1, -5), (3, 7, -2), (-1, 2, -5), (9, 4, -2)]]
    b.seccion("Exponente negativo", "Calcula.", it, cols=5, cols_sol=5)
    pr = [(r"$\dfrac{5^{-3}\cdot5^{7}}{5^{2}}$", Q(25)), (r"$\left(\dfrac{3}{4}\right)^{2}\cdot\left(\dfrac{4}{3}\right)^{2}$", Q(1)), (r"$(2^{-2})^{-3}$", Q(64)),
          (r"$\dfrac{(3^{2})^{3}}{3^{4}\cdot3^{-1}}$", Q(27)), (r"$10^{-3}\cdot10^{5}:10^{-1}$", Q(1000)), (r"$\left(\dfrac{2}{5}\right)^{-1}\cdot\left(\dfrac{2}{5}\right)^{3}$", Q(4, 25)),
          (r"$4^{3}\cdot2^{-5}$", Q(2)), (r"$9^{2}:27$", Q(3)), (r"$\left(-\dfrac{1}{3}\right)^{-2}\cdot\left(-\dfrac{1}{3}\right)^{3}$", Q(-1, 3)),
          (r"$\dfrac{8^{2}\cdot4^{-1}}{2^{3}}$", Q(2)), (r"$(0{,}5)^{-3}$", Q(8)), (r"$(0{,}1)^{-2}\cdot10^{-1}$", Q(10))]
    b.seccion("Más propiedades", "Reduce y calcula.", [(e, f"${fr(v)}$", "M" if i < 8 else "A") for i, (e, v) in enumerate(pr)], cols=3, cols_sol=6)
    it = [(f"${L(x)}$", f"${cientifica(Q(x))}$", "B") for x in ["0.00000052", "0.0909", "0.000001", "0.31", "45600000000"]]
    it += [(r"$(6\cdot10^{-4})\cdot(5\cdot10^{-3})$", r"$3\cdot10^{-6}$", "M"), (r"$(4{,}8\cdot10^{3}):(1{,}2\cdot10^{-5})$", r"$4\cdot10^{8}$", "M"),
           (r"$(2\cdot10^{-3})^{2}$", r"$4\cdot10^{-6}$", "M"), (r"$\dfrac{(3\cdot10^{4})(2\cdot10^{-6})}{6\cdot10^{-5}}$", r"$1\cdot10^{3}$", "A"),
           (r"$7{,}2\cdot10^{-4}$ en forma estándar", r"$0{,}00072$", "B")]
    b.seccion("Notación científica con exponente negativo", "", it, cols=2, cols_sol=4)
    eq = [(r"$2^x=\dfrac{1}{8}$", "-3"), (r"$\left(\dfrac{1}{3}\right)^x=9$", "-2"), (r"$10^x=0{,}0001$", "-4"), (r"$5^{x}=1$", "0"),
          (r"$\left(\dfrac{2}{3}\right)^x=\dfrac{9}{4}$", "-2"), (r"$4^x=\dfrac{1}{64}$", "-3"), (r"$\left(\dfrac{1}{2}\right)^{x}=32$", "-5"), (r"$7^{x+1}=\dfrac{1}{7}$", "-2")]
    b.seccion("Ecuaciones exponenciales simples", "Encuentra el exponente $x$.", [(e, f"$x={v}$", "A") for e, v in eq], cols=4, cols_sol=4)
    vf = [(r"$2^{-3}=-8$", r"F: $\dfrac{1}{8}$"), (r"$(-2)^{-2}=\dfrac{1}{4}$", "V"), (r"$5^0=0$", r"F: $1$"), (r"$3^{-1}+3^{-1}=3^{-2}$", r"F: $\dfrac{2}{3}$"),
          (r"$\left(\dfrac{a}{b}\right)^{-1}=\dfrac{b}{a}$", "V"), (r"$(0{,}2)^{-1}=5$", "V"), (r"$2^{3}\cdot5^{3}=10^{6}$", r"F: $10^3$"), (r"$-2^{-2}=\dfrac{1}{4}$", r"F: $-\dfrac{1}{4}$")]
    b.seccion("Verdadero o falso", "", [x + ("M",) for x in vf], cols=2, cols_sol=4)


def extra_2m(b):
    vals = [(4, 3, 2), (27, 4, 3), (81, 3, 4), (64, 5, 6), (F(1, 4), 3, 2), (F(16, 81), 3, 4), (128, 3, 7), (F(32, 243), 2, 5), (343, 2, 3), (F(9, 25), 1, 2), (10000, 3, 4), (F(1, 8), 5, 3)]
    it = []
    for x, m, n in vals:
        e = POWQ(x, m, n); assert e.exacto
        it.append(("$" + e.l + "$", f"${fr(e.v)}$", "B" if m == 1 else "M"))
    b.seccion("Más potencias de exponente racional", "Calcula.", it, cols=4, cols_sol=6)
    conv = [(r"$\sqrt[7]{a^{2}}$", r"$a^{\frac{2}{7}}$"), (r"$\sqrt[3]{x}\cdot\sqrt{x}$", r"$x^{\frac{5}{6}}$"), (r"$\dfrac{1}{\sqrt[5]{b^{3}}}$", r"$b^{-\frac{3}{5}}$"),
            (r"$\sqrt{\sqrt[3]{y}}$", r"$y^{\frac{1}{6}}$"), (r"$\left(\sqrt[4]{m}\right)^{3}$", r"$m^{\frac{3}{4}}$"), (r"$a^{\frac{4}{9}}$", r"$\sqrt[9]{a^4}$"),
            (r"$x^{-\frac{1}{2}}$", r"$\dfrac{1}{\sqrt{x}}$"), (r"$p^{1{,}5}$", r"$\sqrt{p^3}$"), (r"$5^{0{,}25}$", r"$\sqrt[4]{5}$"), (r"$z^{\frac{6}{4}}$", r"$\sqrt{z^3}$")]
    b.seccion("Más conversiones", "Escribe como potencia (1 a 5) o como raíz (6 a 10).", [x + ("M",) for x in conv], cols=5, cols_sol=5)
    pr = [(r"$a^{\frac{1}{2}}\cdot a^{\frac{1}{3}}$", r"$a^{\frac{5}{6}}$"), (r"$x^{\frac{3}{4}}:x^{\frac{1}{4}}$", r"$x^{\frac{1}{2}}$"), (r"$\left(b^{\frac{2}{3}}\right)^{6}$", r"$b^{4}$"),
          (r"$\dfrac{m^{\frac{5}{2}}}{m^{-\frac{1}{2}}}$", r"$m^{3}$"), (r"$\left(16a^{4}\right)^{\frac{1}{4}}$", r"$2a$"), (r"$\left(\dfrac{x^{6}}{27}\right)^{\frac{1}{3}}$", r"$\dfrac{x^{2}}{3}$"),
          (r"$\sqrt[3]{a^2}\cdot\sqrt[6]{a^2}$", r"$a$"), (r"$\dfrac{\sqrt{x^{3}}}{\sqrt[4]{x}}$", r"$x^{\frac{5}{4}}$"), (r"$\left(8^{\frac{1}{3}}+9^{\frac{1}{2}}\right)^{2}$", r"$25$"),
          (r"$16^{\frac{3}{4}}-8^{\frac{2}{3}}$", r"$4$"), (r"$\left(\dfrac{1}{27}\right)^{-\frac{1}{3}}+4^{-\frac{1}{2}}$", r"$\dfrac{7}{2}$"), (r"$100^{\frac{3}{2}}:1000^{\frac{2}{3}}$", r"$10$")]
    b.seccion("Propiedades con expresiones", "Reduce a una sola potencia o calcula.", [(e, s, "M" if i < 6 else "A") for i, (e, s) in enumerate(pr)], cols=3, cols_sol=4)
    eq = [(r"$x^{\frac{1}{2}}=7$", "49"), (r"$x^{\frac{1}{3}}=-2$", "-8"), (r"$x^{\frac{2}{3}}=4$", r"8\ (x>0)"), (r"$x^{\frac{3}{2}}=27$", "9"),
          (r"$x^{-\frac{1}{2}}=\dfrac{1}{5}$", "25"), (r"$4^{x}=8$", r"\dfrac{3}{2}"), (r"$27^{x}=9$", r"\dfrac{2}{3}"), (r"$8^{x}=\dfrac{1}{4}$", r"-\dfrac{2}{3}")]
    b.seccion("Ecuaciones con exponente racional", "", [(e, f"$x={v}$", "A") for e, v in eq], cols=4, cols_sol=4)
    it = [(r"Ordena: $2^{\frac{1}{2}}$, \ $2^{\frac{1}{3}}$, \ $2^{\frac{3}{4}}$, \ $2^{\frac{2}{3}}$.", r"$2^{\frac13}<2^{\frac12}<2^{\frac23}<2^{\frac34}$"),
          (r"¿Qué es mayor, $3^{\frac{1}{2}}$ o $2^{\frac{2}{3}}$? (Eleva ambos a $6$.)", r"$3^3=27>2^4=16$: $3^{\frac12}$"),
          (r"Ubica entre enteros consecutivos: $10^{\frac{1}{2}}$ y $30^{\frac{1}{3}}$.", r"$3<10^{\frac12}<4$; $3<30^{\frac13}<4$"),
          (r"Una población crece según $P=200\cdot8^{\frac{t}{3}}$. ¿Cuánto vale a los $t=2$ años?", r"$200\cdot4=800$"),
          (r"El lado de un cubo de volumen $V$ es $V^{\frac13}$. ¿Lado si $V=\dfrac{125}{8}$ m$^3$?", r"$\dfrac{5}{2}$ m"),
          (r"\desafio Simplifica $\left(\dfrac{a^{\frac{1}{2}}\cdot b^{-\frac{1}{3}}}{a^{-\frac{1}{2}}\cdot b^{\frac{2}{3}}}\right)^{2}$.", r"$\dfrac{a^{2}}{b^{2}}$")]
    b.seccion("Orden, modelos y desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)


def extra_1m_b(b):
    it = [(r"Un cultivo de $300$ bacterias se triplica cada día. ¿Cuántas hay a los $4$ días?", r"$300\cdot3^4=24{.}300$"),
          (r"Un auto de $\$\,12{.}000{.}000$ pierde $\dfrac{1}{5}$ de su valor cada año. ¿Valor a los $3$ años?", r"$12\cdot10^6\cdot\left(\dfrac{4}{5}\right)^3=\$\,6{.}144{.}000$"),
          (r"Un isótopo pierde la mitad de su masa cada $5$ años. De $640$ g, ¿cuánto queda a los $25$ años?", r"$640\cdot\left(\dfrac12\right)^5=20$ g"),
          (r"Una inversión crece $\dfrac{1}{10}$ cada año. ¿Por cuánto se multiplica en $2$ años?", r"$\left(\dfrac{11}{10}\right)^2=\dfrac{121}{100}$"),
          (r"Un rumor lo conoce $1$ persona y cada hora se cuadruplica. ¿Cuántos lo saben a las $5$ h?", r"$4^5=1{.}024$"),
          (r"Una pelota cae de $2$ m y rebota $\dfrac{3}{4}$ de la altura. ¿Altura del tercer rebote?", r"$2\cdot\left(\dfrac34\right)^3=\dfrac{27}{32}$ m"),
          (r"¿Después de cuántas mitades $1$ kg se reduce a menos de $1$ g?", r"$10$ ($2^{10}=1.024$)"),
          (r"\desafio ¿Qué es mayor: $\left(\dfrac{9}{10}\right)^{-5}$ o $\left(\dfrac{10}{9}\right)^{4}$?", r"$\left(\dfrac{10}{9}\right)^5>\left(\dfrac{10}{9}\right)^4$")]
    b.seccion("Más problemas de crecimiento y decrecimiento", "", [x + ("M" if i < 6 else "A",) for i, x in enumerate(it)], cols=1, cols_sol=1)
    err = [(r"$2^3\cdot2^4=4^7$", r"Se conserva la base: $2^7$."), (r"$3^{-2}=-9$", r"$3^{-2}=\dfrac19$."), (r"$(2^3)^2=2^5$", r"Se multiplican: $2^6$."),
           (r"$\left(\dfrac{2}{3}\right)^{-2}=-\dfrac{4}{9}$", r"$\dfrac94$."), (r"$5^3:5^5=5^2$", r"$5^{-2}=\dfrac{1}{25}$."), (r"$(-3)^2=-9$", r"$9$.")]
    b.seccion("Detecta y corrige el error", "", [x + ("M",) for x in err], cols=2, cols_sol=2)
    it = [(r"$3^{\square}=\dfrac{1}{27}$", "$-3$"), (r"$\left(\dfrac{1}{2}\right)^{\square}=16$", "$-4$"), (r"$5^{4}\cdot5^{\square}=5$", "$-3$"),
          (r"$(2^{\square})^{3}=2^{-6}$", "$-2$"), (r"$\square^{-1}=\dfrac{7}{2}$", r"$\dfrac{2}{7}$"), (r"$\square^{2}=\dfrac{9}{49}$", r"$\pm\dfrac{3}{7}$"),
          (r"$10^{\square}=0{,}001$", "$-3$"), (r"$4\cdot10^{\square}=0{,}0004$", "$-4$")]
    b.seccion("Número que falta", "", [x + ("M",) for x in it], cols=4, cols_sol=4)


def extra_2m_b(b):
    it = [(r"$5^{\frac{1}{2}}$", r"$2<5^{\frac12}<3$"), (r"$20^{\frac{1}{2}}$", r"$4<20^{\frac12}<5$"), (r"$10^{\frac{1}{3}}$", r"$2<10^{\frac13}<3$"),
          (r"$100^{\frac{1}{3}}$", r"$4<100^{\frac13}<5$"), (r"$50^{\frac{1}{4}}$", r"$2<50^{\frac14}<3$"), (r"$7^{\frac{3}{2}}$", r"$18<7^{\frac32}<19$"),
          (r"$2^{\frac{5}{2}}$", r"$5<2^{\frac52}<6$"), (r"$30^{\frac{2}{3}}$", r"$9<30^{\frac23}<10$")]
    b.seccion("Estimación", "Indica entre qué enteros consecutivos se encuentra.", [x + ("M",) for x in it], cols=4, cols_sol=2)
    err = [(r"$8^{\frac{2}{3}}=\dfrac{16}{3}$", r"$8^{\frac23}=4$: el exponente no multiplica la base."), (r"$4^{-\frac{1}{2}}=-2$", r"$\dfrac{1}{2}$"),
           (r"$\sqrt[3]{x^2}=x^{\frac{3}{2}}$", r"$x^{\frac23}$"), (r"$a^{\frac12}\cdot a^{\frac13}=a^{\frac16}$", r"Se suman: $a^{\frac56}$"),
           (r"$(9+16)^{\frac12}=3+4$", r"$25^{\frac12}=5$"), (r"$27^{\frac{1}{3}}=9$", r"$3$")]
    b.seccion("Detecta y corrige el error", "", [x + ("M",) for x in err], cols=2, cols_sol=2)
    it = [(r"$\square^{\frac{1}{2}}=6$", "$36$"), (r"$32^{\square}=2$", r"$\dfrac15$"), (r"$16^{\square}=8$", r"$\dfrac34$"), (r"$\square^{\frac{1}{3}}=\dfrac{2}{5}$", r"$\dfrac{8}{125}$"),
          (r"$9^{\square}=\dfrac{1}{27}$", r"$-\dfrac32$"), (r"$a^{\frac{1}{4}}\cdot a^{\square}=a$", r"$\dfrac34$"), (r"$\left(x^{\square}\right)^{4}=x^{2}$", r"$\dfrac12$"), (r"$1000^{\square}=100$", r"$\dfrac23$")]
    b.seccion("Número que falta", "", [x + ("A",) for x in it], cols=4, cols_sol=4)
    it = [(r"El volumen de una esfera es proporcional a $r^3$. Si el volumen se multiplica por $8$, ¿por cuánto se multiplica el radio?", r"$8^{\frac13}=2$"),
          (r"El área de un cuadrado es $A$. Si $A$ se multiplica por $9$, ¿por cuánto se multiplica el lado?", r"$9^{\frac12}=3$"),
          (r"Una colonia sigue $N=50\cdot16^{\frac{t}{4}}$. ¿Cuántos individuos hay a los $t=3$ días?", r"$50\cdot8=400$"),
          (r"Un capital se multiplica por $1{,}44$ en $2$ años con crecimiento constante. ¿Factor anual?", r"$1{,}44^{\frac12}=1{,}2$"),
          (r"El período de un péndulo es proporcional a $L^{\frac12}$. Si $L$ se cuadruplica, ¿qué pasa con el período?", r"Se duplica."),
          (r"Una cantidad se multiplica por $27$ en $6$ horas. ¿Por cuánto se multiplica cada $2$ horas?", r"$27^{\frac13}=3$"),
          (r"\desafio Escribe $\sqrt{2\sqrt{2\sqrt{2}}}$ como potencia de base $2$.", r"$2^{\frac78}$"),
          (r"\desafio Si $a^{\frac{1}{2}}+a^{-\frac{1}{2}}=3$, calcula $a+a^{-1}$.", r"Elevando al cuadrado: $a+2+a^{-1}=9$: $7$")]
    b.seccion("Problemas y desafíos", "", [x + ("M" if i < 6 else "A",) for i, x in enumerate(it)], cols=1, cols_sol=1)
