"""Secciones v3 para llevar a 150 ejercicios los bancos que tenían cerca de 100.
Cada función recibe el Banco ya armado y agrega secciones nuevas (sin repetir las existentes),
priorizando los niveles M y A para acercar la mezcla a 35 % B, 45 % M, 20 % A.
Las respuestas se calculan aquí; los casos verbales se verifican con assert al final."""
from fractions import Fraction as Q
from math import isqrt, log10, log, sqrt, gcd
from mp import fr, dec, num, cientifica


def D(x):
    return dec(Q(x))


def pc(x):
    """Porcentaje o decimal en LaTeX con coma: 2.5 -> 2{,}5."""
    s = str(x)
    return s.replace(".", "{,}")


def pesos(x):
    return r"\$\," + num(int(round(x)))


def pot10(n):
    return f"10^{{{n}}}"


def ap(x, k=2):
    """Aproximación decimal con coma."""
    s = f"{x:.{k}f}".replace(".", "{,}")
    return s


def check(total_esperado, b):
    assert b.total() == total_esperado, (b.tema, b.total())


# =================================================================== 7° potencias de base 10 (116 -> 150)
def c150_7b_potencias10(b):
    exprs = [("10^0+10^2", 101), ("5\\cdot10^0", 5), ("10^1-10^0", 9), ("10^3:10^3", 1), ("7\\cdot10^2+3\\cdot10^0", 703),
             ("10^0\\cdot10^5", 100000), ("(10^0+10^0)\\cdot10^3", 2000), ("10^2-10^1-10^0", 89)]
    it = [(f"\\mbox{{${e}$}}", f"${num(v)}$", "B" if i < 2 else "M") for i, (e, v) in enumerate(exprs)]
    b.seccion("Exponente cero", "Calcula. Recuerda que $10^0=1$.", it, cols=4, cols_sol=4)
    ops = [((4, 3), "*", 7), ((10, 5), "/", 5), ((2, 2, 2), "*", 6), ((9, 3), "/", 6), ((1, 8), "*", 9), ((6, 6), "/", 0), ((3, 5, 2), "*", 10),
           ((12, 4), "/", 8)]
    it = []
    for k, (es, op, r) in enumerate(ops):
        if op == "*":
            lat = "\\cdot".join(pot10(e) for e in es)
            assert sum(es) == r
        else:
            lat = f"{pot10(es[0])}:{pot10(es[1])}"
            assert es[0] - es[1] == r
        it.append((f"\\mbox{{${lat}$}}", f"$10^{{{r}}}$", "M"))
    it += [(r"\mbox{$10^3\cdot10^4:10^5$}", r"$10^{2}$", "A"), (r"\mbox{$(10^2\cdot10^6):(10\cdot10^3)$}", r"$10^{4}$", "A")]
    b.seccion("Multiplicación y división de potencias de base 10", "Escribe como una sola potencia de 10.", it, cols=4, cols_sol=5)
    datos = [("El Sol está a unos $150{.}000{.}000$ km de la Tierra.", 150000000, "km"),
             ("Chile tiene unos $756{.}000$ km$^2$ de superficie continental.", 756000, "km$^2$"),
             ("Un año tiene unos $31{.}500{.}000$ segundos.", 31500000, "s"),
             ("En la Vía Láctea hay unas $200{.}000{.}000{.}000$ estrellas.", 200000000000, "estrellas"),
             ("La Cordillera de los Andes mide unos $7{.}000$ km de largo.", 7000, "km"),
             ("Un estadio recibe $48{.}000$ personas en un partido.", 48000, "personas")]
    it = [(f"{t} Escríbelo en notación científica.", f"${cientifica(v)}$ {u}", "M") for t, v, u in datos]
    it += [(r"Una ciudad tiene $3{,}2\cdot10^5$ habitantes y otra $8\cdot10^4$. ¿Cuántos habitantes tienen entre las dos? Responde en notación científica.",
            r"$320{.}000+80{.}000=400{.}000=4\cdot10^5$", "A"),
           (r"Un libro tiene $2{,}5\cdot10^2$ páginas con $4\cdot10^2$ palabras cada una. ¿Cuántas palabras tiene? Usa notación científica.",
            r"$2{,}5\cdot4\cdot10^{4}=10\cdot10^4=1\cdot10^5$", "A")]
    assert 320000 + 80000 == 4 * 10**5 and 250 * 400 == 10**5
    b.seccion("Notación científica en contexto", "", it, cols=1, cols_sol=2)
    err = [(r"Benjamín escribió $10^4=40$.", r"$10^4=10\cdot10\cdot10\cdot10=10{.}000$; no se multiplica $10$ por $4$."),
           (r"Sofía dice que $10^0=0$.", r"$10^0=1$: siguiendo el patrón $10^1:10=1$."),
           (r"Matías escribió $45{.}000=45\cdot10^3$ en notación científica.", r"El factor debe estar entre $1$ y $10$: $4{,}5\cdot10^4$."),
           (r"Javiera calculó $10^3\cdot10^2=10^6$.", r"Se suman los exponentes: $10^5$."),
           (r"Tomás escribió $3{,}7:10^2=370$.", r"Al dividir la coma va a la izquierda: $0{,}037$."),
           (r"Catalina dice que $2\cdot10^5>9\cdot10^4$ es falso porque $2<9$.", r"Es verdadero: primero se compara el exponente, $200{.}000>90{.}000$."),
           (r"Diego descompuso $5{.}030=5\cdot10^3+3\cdot10^2$.", r"El $3$ está en las decenas: $5\cdot10^3+3\cdot10^1$."),
           (r"Fernanda escribió $6{,}2\cdot10^4=6{.}200{.}000$.", r"La coma avanza $4$ lugares: $62{.}000$.")]
    b.seccion("Detecta y corrige el error", "Explica el error y escribe la respuesta correcta.", [(e, s, "A") for e, s in err], cols=1, cols_sol=1)
    assert 62000 == Q("6.2") * 10**4 and Q("3.7") / 100 == Q("0.037")


# =================================================================== 7° porcentajes (104 -> 150)
def c150_7b_porcentajes(b):
    it = []
    for p, c in [(120, 50), (300, 14), (250, 8), (110, 900), (Q("0.5"), 600), (Q("0.1"), 5000), (Q("0.2"), 15000), (175, 40)]:
        v = Q(p) / 100 * c
        it.append((f"${pc(float(p)) if isinstance(p, Q) else p}\\%$ de ${num(c)}$", f"${D(v)}$", "M"))
    b.seccion("Porcentajes mayores que 100\\% y menores que 1\\%", "Calcula.", it, cols=4, cols_sol=4)
    it = []
    for precio, p, tipo in [(8000, 10, "d"), (15000, 20, "d"), (36000, 25, "d"), (24990, 30, "d"), (4500, 50, "d"),
                            (2000, 5, "a"), (60000, 15, "a"), (990, 10, "a"), (12500, 8, "a"), (3600, 25, "a")]:
        v = Q(precio) * (1 - Q(p, 100) if tipo == "d" else 1 + Q(p, 100))
        txt = "descuento" if tipo == "d" else "alza"
        it.append((f"Precio final de ${pesos(precio)}$ con ${p}\\%$ de {txt}.", f"${pesos(v) if v.denominator == 1 else r'\$\,' + D(v)}$", "M"))
    b.seccion("Aumentos y descuentos", "", it, cols=2, cols_sol=2)
    it = []
    for p, c in [(16, 75), (45, 260), (6, 350), (85, 40), (22, 500), (36, 125), (4, 2250), (65, 80)]:
        it.append((f"Completa la tabla: \\ $100\\%\\to{num(c)}$, \\ $1\\%\\to\\square$, \\ ${p}\\%\\to\\square$", f"${D(Q(c, 100))}$; \\ ${D(Q(p * c, 100))}$", "B"))
    b.seccion("Porcentajes con tabla de proporcionalidad", "", it, cols=1, cols_sol=2)
    it = [(r"$\square\%$ de $80=20$", "$25$"), (r"$30\%$ de $\square=45$", "$150$"), (r"$12\%$ de $50=\square$", "$6$"), (r"$\square\%$ de $40=50$", "$125$"),
          (r"$5\%$ de $\square=7$", "$140$"), (r"$\square\%$ de $2{.}000=1$", r"$0{,}05$")]
    assert Q(20, 80) == Q(25, 100) and Q(45 * 100, 30) == 150 and Q(50, 40) == Q(125, 100) and Q(7 * 100, 5) == 140 and Q(1, 2000) * 100 == Q(1, 20)
    b.seccion("Número que falta en porcentajes", "", [x + ("M",) for x in it], cols=3, cols_sol=3)
    err = [(r"Pedro dice que el $20\%$ de $50$ es $20\cdot50=1{.}000$.", r"Hay que dividir por $100$: $\dfrac{20\cdot50}{100}=10$."),
           (r"Ana calculó el $5\%$ de $300$ como $300:5=60$.", r"Eso es el $20\%$. El $5\%$ es $300:20=15$."),
           (r"Luis dice que si el $10\%$ es $8$, el total es $0{,}8$.", r"El total es $10\cdot8=80$."),
           (r"Para saber qué porcentaje es $12$ de $48$, Rosa calculó $\dfrac{48}{12}\cdot100=400\%$.", r"Es parte sobre total: $\dfrac{12}{48}\cdot100=25\%$."),
           (r"Iván dice que $\dfrac{3}{5}=35\%$.", r"$\dfrac{3}{5}=\dfrac{60}{100}=60\%$."),
           (r"Marta dice que $150\%$ de $40$ es menos que $40$.", r"Es más: $1{,}5\cdot40=60$.")]
    b.seccion("Detecta y corrige el error", "", [(e, s, "A") for e, s in err], cols=1, cols_sol=1)
    it = [(r"En un curso de $40$ estudiantes, el $35\%$ practica fútbol y el $25\%$ básquetbol (nadie ambos). ¿Cuántos no practican ninguno?", r"$40\cdot0{,}4=16$"),
          (r"Una familia gasta el $30\%$ de $\$\,900{.}000$ en arriendo y el $25\%$ de lo que queda en alimentación. ¿Cuánto gasta en alimentación?", r"Queda $630{.}000$; $25\%$: $\$\,157{.}500$"),
          (r"Un jugo trae $1{,}2$ L. Si el $15\%$ es pulpa, ¿cuántos mL no son pulpa?", r"$1{.}200\cdot0{,}85=1{.}020$ mL"),
          (r"De $250$ encuestados, el $48\%$ prefiere el cine. De ellos, el $25\%$ va cada semana. ¿Cuántos van cada semana?", r"$250\cdot0{,}48\cdot0{,}25=30$"),
          (r"En una elección votaron $1{.}600$ de $2{.}000$ inscritos y la lista ganadora obtuvo el $55\%$ de los votos. ¿Qué porcentaje de los inscritos votó por ella?", r"$880$ votos: $44\%$"),
          (r"Un huerto de $120$ m$^2$ tiene $45$ m$^2$ de tomates y $30$ m$^2$ de lechugas. ¿Qué porcentaje queda libre?", r"$\dfrac{45}{120}=37{,}5\%$"),
          (r"Un tren lleva $320$ pasajeros. En una estación baja el $25\%$ y suben $40$. ¿Cuántos pasajeros hay ahora?", r"$240+40=280$"),
          (r"Una zapatilla cuesta $\$\,40{.}000$. Con un descuento queda en $\$\,34{.}000$. ¿Qué porcentaje de descuento se aplicó?", r"$15\%$")]
    assert 40 * Q(4, 10) == 16 and 900000 * Q(7, 10) * Q(1, 4) == 157500 and 1200 * Q(85, 100) == 1020 and 250 * Q(48, 100) * Q(1, 4) == 30
    assert 1600 * Q(55, 100) == 880 and Q(880, 2000) == Q(44, 100) and Q(45, 120) == Q(375, 1000) and 320 * Q(3, 4) + 40 == 280 and Q(6000, 40000) == Q(15, 100)
    b.seccion("Problemas de varios pasos", "", [x + ("A",) for x in it], cols=1, cols_sol=2)


# =================================================================== 8° potencias (126 -> 150)
def c150_8b_potencias(b):
    pares = [(3, 3, 3, 2), (2, 5, 5, 2), (4, 3, 8, 2), (9, 2, 3, 4), (6, 2, 2, 6), (5, 3, 11, 2), (10, 2, 2, 7), (7, 2, 2, 5)]
    it = []
    for a_, m, c, n in pares:
        x, y = a_ ** m, c ** n
        s = "<" if x < y else (">" if x > y else "=")
        it.append((f"${a_}^{{{m}}}\\ \\square\\ {c}^{{{n}}}$", f"${num(x)}{s}{num(y)}$", "M"))
    b.seccion("Comparación de potencias", "Escribe $<$, $>$ o $=$.", it, cols=4, cols_sol=2)
    ex = [("3^2+4^2", 25, "M"), ("(3+4)^2", 49, "M"), ("2\\cdot5^2", 50, "M"), ("(2\\cdot5)^2", 100, "M"), ("4^3:4^2+1^3", 5, "M"),
          ("(9-6)^3+2^2", 31, "A"), ("6^2:3^2\\cdot2", 8, "A"), ("10^3:(2^3\\cdot5^3)", 1, "A")]
    assert 3**2 + 4**2 == 25 and 4**3 // 4**2 + 1 == 5 and (9 - 6)**3 + 4 == 31 and 36 // 9 * 2 == 8 and 1000 // (8 * 125) == 1
    b.seccion("Operaciones combinadas con potencias", "Calcula respetando la prioridad.", [(f"\\mbox{{${e}$}}", f"${v}$", d) for e, v, d in ex], cols=4, cols_sol=4)
    err = [(r"$3^2=6$", r"$3^2=3\cdot3=9$"), (r"$2^3\cdot2^2=4^5$", r"Se conserva la base: $2^5=32$."), (r"$5^3:5=1^3$", r"Se conserva la base: $5^2=25$."),
           (r"$2^2+2^3=2^5$", r"Con suma no se suman exponentes: $4+8=12$."), (r"$4^2\cdot5^2=20^4$", r"Se conserva el exponente: $20^2=400$."),
           (r"$12^3:4^3=8^3$", r"Se dividen las bases: $3^3=27$."), (r"$(2+3)^2=2^2+3^2$", r"$(2+3)^2=25$ y $2^2+3^2=13$."), (r"$10^3=30$", r"$10^3=1{.}000$")]
    b.seccion("Detecta y corrige el error", "Cada igualdad es incorrecta. Corrígela.", [(e, s, "A") for e, s in err], cols=2, cols_sol=1)


# =================================================================== 8° raíz cuadrada (102 -> 150)
def c150_8b_raiz(b):
    nums = [196, 200, 289, 360, 441, 500, 625, 1000]
    it = [(f"¿Es ${num(n)}$ cuadrado perfecto?", (f"Sí: ${isqrt(n)}^2$" if isqrt(n) ** 2 == n else "No"), "B") for n in nums]
    b.seccion("Cuadrados perfectos", "", it, cols=2, cols_sol=4)
    it = []
    for n in [324, 784, 1296, 2025, 1764, 3136, 5184, 7056]:
        r = isqrt(n); assert r * r == n
        fac = {}
        m, p = n, 2
        while m > 1:
            while m % p == 0:
                fac[p] = fac.get(p, 0) + 1; m //= p
            p += 1
        lat = "\\cdot".join(f"{p}^{{{e}}}" if e > 1 else f"{p}" for p, e in fac.items())
        it.append((f"$\\sqrt{{{num(n)}}}$ (usa factores primos)", f"$\\sqrt{{{lat}}}={r}$", "M"))
    b.seccion("Raíces por descomposición en factores primos", "", it, cols=2, cols_sol=2)
    grupos = [[12, 9, 8], [50, 7.5, 40], [17, 26, 5], [99, 10, 80], [3, 2, 1.7], [60, 7.7, 59], [30, 5.4, 5.5], [2, 1.4, 1.42]]
    it = []
    for g in grupos:
        a_, bv, c = g
        items = [(f"\\sqrt{{{a_}}}", sqrt(a_)), (pc(bv), bv), (f"\\sqrt{{{c}}}" if isinstance(c, int) and c > 2 else pc(c), sqrt(c) if isinstance(c, int) and c > 2 else c)]
        orden = "<".join(l for l, v in sorted(items, key=lambda t: t[1]))
        it.append(("Ordena de menor a mayor: $" + r",\ ".join(l for l, v in items) + "$", f"${orden}$", "M"))
    b.seccion("Orden de raíces y decimales", "", it, cols=1, cols_sol=2)
    pr = [(r"\sqrt{9\cdot49}", 21), (r"\sqrt{3}\cdot\sqrt{12}", 6), (r"\sqrt{5}\cdot\sqrt{20}", 10), (r"\sqrt{900:36}", 5), (r"\dfrac{\sqrt{72}}{\sqrt{2}}", 6),
          (r"\sqrt{2}\cdot\sqrt{8}", 4), (r"\sqrt{16\cdot81\cdot100}", 360), (r"\dfrac{\sqrt{150}}{\sqrt{6}}", 5)]
    assert 4 * 9 * 10 == 360
    b.seccion("Propiedades de la raíz cuadrada", "Calcula aplicando $\\sqrt{a\\cdot b}=\\sqrt a\\cdot\\sqrt b$ o $\\sqrt{a:b}=\\sqrt a:\\sqrt b$.",
              [(f"${e}$", f"${v}$", "M") for e, v in pr], cols=4, cols_sol=4)
    cb = [(r"3\cdot\sqrt{49}-2^3", 13, "M"), (r"\sqrt{5^2-4^2}", 3, "M"), (r"\dfrac{\sqrt{81}+\sqrt{9}}{\sqrt{16}}", 3, "M"), (r"(\sqrt{49}-\sqrt{4})^2", 25, "M"),
          (r"\sqrt{13^2-12^2}+\sqrt{3^2+4^2}", 10, "A"), (r"10-\sqrt{10^2-8^2}", 4, "A"), (r"\sqrt{\sqrt{81}}", 3, "A"), (r"\sqrt{2^6}\cdot\sqrt{3^2}", 24, "A")]
    b.seccion("Operaciones combinadas con raíces", "Calcula.", [(f"\\mbox{{${e}$}}", f"${v}$", d) for e, v, d in cb], cols=4, cols_sol=4)
    err = [(r"$\sqrt{16}=8$", r"$\sqrt{16}=4$, porque $4^2=16$."), (r"$\sqrt{9+16}=3+4=7$", r"$\sqrt{25}=5$: la raíz no se distribuye en la suma."),
           (r"$\sqrt{0{,}9}=0{,}3$", r"$0{,}3^2=0{,}09$. $\sqrt{0{,}09}=0{,}3$; $\sqrt{0{,}9}\approx0{,}95$."), (r"$\sqrt{50}$ está entre $25$ y $26$.", r"Está entre $7$ y $8$."),
           (r"$\sqrt{81}=\pm9$", r"$\sqrt{81}=9$: la raíz cuadrada es no negativa."), (r"$\sqrt{200}=100$", r"$\sqrt{200}\approx14{,}1$; $100^2=10{.}000$."),
           (r"Si el área es $36$ cm$^2$, el perímetro es $36$ cm.", r"Lado $6$ cm; perímetro $24$ cm."), (r"$\left(\sqrt{7}\right)^2=49$", r"$\left(\sqrt{7}\right)^2=7$.")]
    b.seccion("Detecta y corrige el error", "", [(e, s, "A") for e, s in err], cols=1, cols_sol=1)


# =================================================================== 8° variación porcentual (102 -> 150)
def c150_8b_variacion(b):
    it = [(f"${pc(p)}\\%$ de ${num(c)}$", f"${D(Q(str(p)) * c / 100)}$", "B") for p, c in
          [(6, 4500), (19, 30000), (35, 640), (120, 85), (2.5, 80000), (105, 2000), (0.8, 50000), (90, 1250), (4.5, 600000), (250, 16)]]
    b.seccion("El porcentaje como factor", "Escribe el factor y calcula.", it, cols=3, cols_sol=5)
    it = []
    for v, p in [(12000, 10), (25000, 8), (3600, 25), (7200, 35), (480, 5), (820000, 6), (64, Q(25, 2)), (990, 20)]:
        r = Q(v) * (1 + Q(p) / 100)
        it.append((f"${num(v)}$ aumentado en ${D(Q(p))}\\%$", f"${D(r)}$", "B"))
    b.seccion("Aumentos porcentuales", "Calcula el valor final usando el factor de aumento.", it, cols=2, cols_sol=4)
    it = []
    for v, p in [(12000, 10), (25000, 40), (19990, 30), (150000, 12), (900, 25), (45000, 5), (1200000, 18), (3490, 50)]:
        r = Q(v) * (1 - Q(p) / 100)
        it.append((f"${num(v)}$ disminuido en ${p}\\%$", f"${D(r)}$", "B"))
    b.seccion("Disminuciones porcentuales", "Calcula el valor final usando el factor de disminución.", it, cols=2, cols_sol=4)
    it = []
    for k in ["1.15", "0.9", "1.025", "0.6", "1.19", "0.995", "3", "0.5"]:
        q = Q(k)
        txt = f"aumento de ${D((q - 1) * 100)}\\%$" if q > 1 else f"disminución de ${D((1 - q) * 100)}\\%$"
        it.append((f"Factor ${D(q)}$", txt, "B" if k in ("1.15", "0.9", "0.6", "0.5") else "M"))
    b.seccion("Del factor al porcentaje", "Indica qué variación porcentual representa cada factor.", it, cols=4, cols_sol=2)
    it = []
    for c, r, t in [(100000, 10, 3), (300000, 5, 2), (50000, 20, 2), (1000000, 3, 2), (400000, 4, 3), (80000, 50, 3)]:
        m = Q(c) * (1 + Q(r, 100)) ** t
        it.append((f"Se ahorran ${pesos(c)}$ al ${r}\\%$ anual y los intereses se dejan en la cuenta. ¿Cuánto hay a los ${t}$ años?",
                   f"${pesos(c)}\\cdot{D(1 + Q(r, 100))}^{{{t}}}={r'\$\,' + D(m)}$", "M" if t == 2 else "A"))
    it += [(r"Con $\$\,100{.}000$ al $10\%$ anual por $3$ años, ¿cuánto más se gana dejando los intereses en la cuenta que con interés simple?", r"$133{.}100-130{.}000=\$\,3{.}100$", "A"),
           (r"Un ahorro de $\$\,200{.}000$ al $5\%$ anual: ¿en qué año supera por primera vez los $\$\,240{.}000$?", r"$200{.}000\cdot1{,}05^4\approx243{.}101$: en el año $4$.", "A")]
    assert 100000 * Q(11, 10) ** 3 == 133100 and 200000 * Q(105, 100) ** 3 < 240000 < 200000 * Q(105, 100) ** 4
    b.seccion("Interés anual del ahorro", "", it, cols=1, cols_sol=1)
    it = [(r"La matrícula de un liceo pasó de $120$ a $150$ estudiantes. Variación porcentual.", r"$+25\%$"),
          (r"De $150$ a $135$ estudiantes. Variación porcentual.", r"$-10\%$"), (r"De $135$ a $162$ estudiantes. Variación porcentual.", r"$+20\%$"),
          (r"El kilo de pan pasó de $\$\,1{.}600$ a $\$\,1{.}800$. Variación porcentual.", r"$+12{,}5\%$"),
          (r"La bencina bajó de $\$\,1{.}300$ a $\$\,1{.}235$. Variación porcentual.", r"$-5\%$"),
          (r"Ventas mensuales: $40$, $50$ y $45$ millones. Calcula las dos variaciones sucesivas.", r"$+25\%$ y $-10\%$")]
    assert Q(30, 120) == Q(1, 4) and Q(-15, 150) == Q(-1, 10) and Q(27, 135) == Q(1, 5) and Q(200, 1600) == Q(1, 8) and Q(-65, 1300) == Q(-1, 20)
    b.seccion("Variaciones en tablas y gráficos", "", [x + ("M",) for x in it], cols=1, cols_sol=3)


# =================================================================== 1° medio potencias (130 -> 150)
def c150_1m_potencias(b):
    it = [(r"$(3^2)^2$", "$81$"), (r"$(2^{-1})^3$", r"$\dfrac18$"), (r"$\left[\left(\dfrac{2}{3}\right)^{-1}\right]^{2}$", r"$\dfrac94$"), (r"$\left((-1)^3\right)^5$", "$-1$"),
          (r"$(10^{-2})^{-2}$", r"$10{.}000$"), (r"$\left[(0{,}5)^2\right]^{-2}$", "$16$"), (r"$(9^2)^{-1}\cdot3^4$", "$1$"), (r"$\left[\left(-\dfrac{1}{3}\right)^{-1}\right]^{-3}$", r"$-\dfrac{1}{27}$")]
    assert Q(1, 2) ** 3 == Q(1, 8) and (Q(1, 4)) ** -2 == 16 and Q(1, 81) * 81 == 1 and Q(-3) ** -3 == Q(-1, 27)
    b.seccion("Potencia de una potencia", "Reduce y calcula.", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"$(7\cdot10^{3})^2$", r"$4{,}9\cdot10^{7}$"), (r"$(2{,}5\cdot10^{-2})\cdot(4\cdot10^{-5})$", r"$1\cdot10^{-6}$"), (r"$\dfrac{9\cdot10^{-6}}{3\cdot10^{-8}}$", r"$3\cdot10^{2}$"),
          (r"$\dfrac{(4\cdot10^{3})(3\cdot10^{-1})}{6\cdot10^{-4}}$", r"$2\cdot10^{6}$"), (r"$\dfrac{1{,}5\cdot10^{-3}}{5\cdot10^{2}}$", r"$3\cdot10^{-6}$"),
          (r"$(1{,}1\cdot10^{8})\cdot(1\cdot10^{-8})$", r"$1{,}1$")]
    assert Q(7000) ** 2 == Q(49) * 10**6 and Q("0.025") * Q("0.00004") == Q(1, 10**6) and Q("0.000009") / Q("0.00000003") == 300
    assert Q(4000) * Q("0.3") / Q("0.0006") == 2 * 10**6 and Q("0.0015") / 500 == Q(3, 10**6)
    b.seccion("Operaciones en notación científica", "Opera y expresa en notación científica.", [x + ("A",) for x in it], cols=2, cols_sol=3)
    it = [(r"$\dfrac{8^2\cdot2^{-3}}{4}$", "$2$"), (r"$\dfrac{25^{-1}\cdot5^{4}}{125}$", r"$\dfrac15$"), (r"$\dfrac{9^{3}}{27^{2}}$", "$1$"),
          (r"$\dfrac{16^{2}\cdot4^{-3}}{8^{-1}}$", "$32$"), (r"$\dfrac{2^{-1}+2^{-2}}{2^{-3}}$", "$6$"), (r"$\dfrac{(-2)^{3}\cdot4^{-1}}{(-2)^{-1}}$", "$4$")]
    assert Q(64, 8) / 4 == 2 and Q(625, 25) / 125 == Q(1, 5) and Q(729, 729) == 1 and Q(256, 64) * 8 == 32 and (Q(1, 2) + Q(1, 4)) * 8 == 6 and Q(-8, 4) / Q(-1, 2) == 4
    b.seccion("Reducción con bases primas", "Escribe las bases como potencias de un primo y calcula.", [x + ("A",) for x in it], cols=3, cols_sol=6)


# =================================================================== 2° medio potencias de exponente racional (118 -> 150)
def c150_2m_potencias_racionales(b):
    it = [(r"$\sqrt[3]{-125}$", "$-5$"), (r"$\sqrt[4]{625}$", "$5$"), (r"$\sqrt[5]{-32}$", "$-2$"), (r"$\sqrt[6]{64}$", "$2$"), (r"$\sqrt[4]{-16}$", r"No existe en $\mathbb{R}$"),
          (r"$\sqrt[3]{\dfrac{8}{27}}$", r"$\dfrac23$"), (r"$\sqrt[4]{0{,}0016}$", r"$0{,}2$"), (r"$\sqrt[7]{-1}$", "$-1$")]
    b.seccion("Raíz enésima", "Calcula si existe en $\\mathbb{R}$.", [x + ("B",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\left(16^{\frac{1}{2}}\right)^{\frac{3}{2}}$", "$8$"), (r"$\left(27^{-\frac{1}{2}}\right)^{\frac{2}{3}}$", r"$\dfrac13$"), (r"$\sqrt{\sqrt[3]{729}}$", "$3$"),
          (r"$\left(a^{\frac{3}{5}}\right)^{\frac{10}{3}}$", "$a^{2}$"), (r"$\sqrt{3\sqrt{3}}$", r"$3^{\frac34}$"), (r"$\sqrt[3]{x\sqrt{x}}$", r"$x^{\frac12}$"),
          (r"$\sqrt[4]{\sqrt{x}}$", r"$x^{\frac18}$"), (r"$\left(4^{\frac{3}{4}}\right)^{2}$", "$8$")]
    b.seccion("Potencia de una potencia y raíz de una raíz", "Reduce y calcula si es posible.", [x + ("M",) for x in it], cols=4, cols_sol=4)
    comp = [((9, 1, 2), (27, 1, 3)), ((16, 1, 4), (3, 1, 2)), ((5, 1, 2), (4, 1, 2)), ((3, 1, 3), (2, 1, 2)), ((32, 2, 5), (8, 2, 3)), ((10, 1, 2), (9, 1, 2)),
            ((4, 1, 3), (2, 1, 2)), ((8, 1, 2), (27, 1, 3))]
    it = []
    for (x, m, n), (y, p, q) in comp:
        v1, v2 = x ** (m / n), y ** (p / q)
        s = "=" if abs(v1 - v2) < 1e-9 else ("<" if v1 < v2 else ">")
        it.append((f"${x}^{{\\frac{{{m}}}{{{n}}}}}\\ \\square\\ {y}^{{\\frac{{{p}}}{{{q}}}}}$", f"${s}$", "M"))
    b.seccion("Comparación de potencias de exponente racional", "Escribe $<$, $>$ o $=$.", it, cols=4, cols_sol=8)
    it = [(r"$(0{,}25)^{\frac{1}{2}}$", r"$0{,}5$"), (r"$(0{,}008)^{\frac{1}{3}}$", r"$0{,}2$"), (r"$(0{,}09)^{\frac{3}{2}}$", r"$0{,}027$"), (r"$(0{,}0001)^{\frac{1}{4}}$", r"$0{,}1$"),
          (r"$(1{,}44)^{\frac{1}{2}}$", r"$1{,}2$"), (r"$(0{,}04)^{-\frac{1}{2}}$", "$5$"), (r"$(0{,}001)^{\frac{2}{3}}$", r"$0{,}01$"), (r"$(2{,}25)^{\frac{3}{2}}$", r"$3{,}375$")]
    assert Q("1.5") ** 3 == Q("3.375") and Q("0.3") ** 3 == Q("0.027")
    b.seccion("Exponente racional con bases decimales", "Calcula.", [x + ("B",) for x in it], cols=4, cols_sol=4)


# =================================================================== 2° medio raíces (103 -> 150)
def c150_2m_raices(b):
    it = [(r"$\sqrt[3]{-64}$", "$-4$"), (r"$\sqrt[5]{243}$", "$3$"), (r"$\sqrt[4]{-81}$", r"No existe en $\mathbb{R}$"), (r"$\sqrt[3]{-\dfrac{1}{1000}}$", r"$-\dfrac{1}{10}$"),
          (r"$\sqrt[10]{1{.}024}$", "$2$"), (r"$\sqrt[6]{729}$", "$3$"), (r"$\sqrt[3]{0{,}008}$", r"$0{,}2$"), (r"$\sqrt{-36}$", r"No existe en $\mathbb{R}$")]
    b.seccion("Existencia de raíces enésimas", "Calcula si existe en $\\mathbb{R}$.", [x + ("B",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\sqrt{3}\left(\sqrt{3}+1\right)$", r"$3+\sqrt3$"), (r"$\sqrt{2}\left(\sqrt{18}-\sqrt{2}\right)$", "$4$"), (r"$\left(\sqrt{7}+1\right)\left(\sqrt{7}-1\right)$", "$6$"),
          (r"$\left(2+\sqrt{5}\right)^2$", r"$9+4\sqrt5$"), (r"$\left(\sqrt{6}-\sqrt{2}\right)^2$", r"$8-4\sqrt3$"), (r"$\left(1+\sqrt{2}\right)\left(3+\sqrt{2}\right)$", r"$5+4\sqrt2$"),
          (r"$\left(2\sqrt{3}-1\right)\left(2\sqrt{3}+1\right)$", "$11$"), (r"$\left(\sqrt{5}-\sqrt{3}\right)^2$", r"$8-2\sqrt{15}$")]
    b.seccion("Multiplicación de expresiones con raíces", "Desarrolla y reduce.", [x + ("M",) for x in it], cols=2, cols_sol=4)
    it = [(r"$\sqrt{3}\cdot\sqrt[4]{3}$", r"$\sqrt[4]{27}$"), (r"$\sqrt[3]{4}\cdot\sqrt{2}$", r"$\sqrt[6]{128}=2\sqrt[6]{2}$"), (r"$\sqrt{5}\cdot\sqrt[3]{5}$", r"$\sqrt[6]{3{.}125}$"),
          (r"$\dfrac{\sqrt[3]{9}}{\sqrt{3}}$", r"$\sqrt[6]{3}$"), (r"$\sqrt{2\sqrt{2}}$", r"$\sqrt[4]{8}$"), (r"$\sqrt[4]{\sqrt{256}}$", "$2$"),
          (r"$\sqrt[3]{\sqrt[3]{512}}$", "$2$"), (r"$\dfrac{\sqrt{2}}{\sqrt[3]{2}}$", r"$\sqrt[6]{2}$")]
    assert 5 ** 5 == 3125 and 2 ** 7 == 128
    b.seccion("Raíces de distinto índice", "Escribe como una sola raíz.", [x + ("A",) for x in it], cols=3, cols_sol=3)
    it = [(r"$\dfrac{1}{\sqrt{2}+1}$", r"$\sqrt2-1$"), (r"$\dfrac{3}{\sqrt{5}-\sqrt{2}}$", r"$\sqrt5+\sqrt2$"), (r"$\dfrac{4}{\sqrt{7}+\sqrt{3}}$", r"$\sqrt7-\sqrt3$"),
          (r"$\dfrac{1}{3-\sqrt{8}}$", r"$3+2\sqrt2$"), (r"$\dfrac{2}{\sqrt{6}-2}$", r"$\sqrt6+2$"), (r"$\dfrac{\sqrt{3}}{\sqrt{3}+1}$", r"$\dfrac{3-\sqrt3}{2}$"),
          (r"$\dfrac{5}{\sqrt{6}+1}$", r"$\sqrt6-1$"), (r"$\dfrac{\sqrt{5}+1}{\sqrt{5}-1}$", r"$\dfrac{3+\sqrt5}{2}$")]
    b.seccion("Racionalización con binomios", "Racionaliza.", [x + ("A",) for x in it], cols=3, cols_sol=3)
    exs = [(r"\sqrt{8}+2", 2 * sqrt(2) + 2), (r"\sqrt{12}-1", sqrt(12) - 1), (r"\sqrt{75}", sqrt(75)), (r"\dfrac{10}{\sqrt{5}}", 10 / sqrt(5)),
           (r"2\sqrt{7}-5", 2 * sqrt(7) - 5), (r"\dfrac{1+\sqrt{3}}{2}", (1 + sqrt(3)) / 2), (r"\sqrt{20}+\sqrt{45}", sqrt(20) + sqrt(45)), (r"\left(1+\sqrt{2}\right)^2", (1 + sqrt(2)) ** 2)]
    b.seccion("Estimación de expresiones con raíces", "Simplifica y aproxima a la centésima.", [(f"${e}$", f"$\\approx{ap(v)}$", "M") for e, v in exs], cols=4, cols_sol=4)
    it = [(r"Un cuadrado tiene área $48$ cm$^2$. Expresa su lado simplificado.", r"$4\sqrt3$ cm", "M"),
          (r"Perímetro de un rectángulo de lados $\sqrt{50}$ y $\sqrt{8}$ cm.", r"$2(5\sqrt2+2\sqrt2)=14\sqrt2$ cm", "M"),
          (r"Un cubo tiene volumen $54$ cm$^3$. Expresa su arista simplificada.", r"$3\sqrt[3]{2}$ cm", "M"),
          (r"Hipotenusa de un triángulo rectángulo de catetos $\sqrt{3}$ y $\sqrt{6}$ cm.", r"$3$ cm", "M"),
          (r"Área de un triángulo equilátero de lado $4$ cm (altura $2\sqrt3$ cm).", r"$4\sqrt3\approx6{,}93$ cm$^2$", "A"),
          (r"Diagonal de un rectángulo de lados $\sqrt{12}$ y $2$ cm.", r"$\sqrt{16}=4$ cm", "A"),
          (r"Un cuadrado tiene diagonal $10$ cm. Calcula su lado exacto.", r"$\dfrac{10}{\sqrt2}=5\sqrt2$ cm", "A")]
    b.seccion("Problemas geométricos con raíces", "", it, cols=1, cols_sol=2)


# =================================================================== 2° medio reales (100 -> 150)
def c150_2m_reales(b):
    it = []
    for q in [Q(7, 20), Q(2, 3), Q(5, 6), Q(4, 7), Q(13, 40)]:
        it.append((f"Escribe ${fr(q)}$ como decimal.", f"${D(q)}$", "B"))
    for s, q in [("0{,}24", Q(6, 25)), ("0{,}\\overline{7}", Q(7, 9)), ("0{,}\\overline{18}", Q(2, 11)), ("2{,}1\\overline{6}", Q(13, 6)), ("0{,}0\\overline{3}", Q(1, 30))]:
        assert D(q).replace("{.}", "") == s.replace("{,}", ","), (D(q), s)
        it.append((f"Escribe ${s}$ como fracción irreductible.", f"${fr(q)}$", "M"))
    b.seccion("Decimales y fracciones", "", it, cols=2, cols_sol=5)
    it = []
    for n in [3, 6, 11, 15, 30, 7, 5, 0.5]:
        r = sqrt(n)
        lo = int(r * 10) / 10
        it.append((f"Encierra $\\sqrt{{{pc(n)}}}$ entre dos décimas consecutivas.", f"${pc(lo)}<\\sqrt{{{pc(n)}}}<{pc(round(lo + 0.1, 1))}$", "M"))
    b.seccion("Intervalos encajados", "", it, cols=2, cols_sol=2)
    it = [(r"Un racional entre $\dfrac{2}{5}$ y $\dfrac{1}{2}$.", r"Por ejemplo $\dfrac{9}{20}$"), (r"Un racional entre $0{,}7$ y $0{,}71$.", r"Por ejemplo $0{,}705$"),
          (r"Un irracional entre $2$ y $3$.", r"Por ejemplo $\sqrt5$"), (r"Un racional entre $\sqrt{5}$ y $\sqrt{6}$.", r"Por ejemplo $2{,}4$ ($2{,}4^2=5{,}76$)"),
          (r"Un irracional entre $3{,}1$ y $3{,}2$.", r"Por ejemplo $\pi$ o $\sqrt{10}$"), (r"Un racional entre $\pi$ y $\sqrt{10}$.", r"Por ejemplo $3{,}15$"),
          (r"Un irracional entre $0$ y $0{,}1$.", r"Por ejemplo $\dfrac{\sqrt2}{20}$"), (r"Tres racionales entre $1$ y $\sqrt{2}$.", r"Por ejemplo $1{,}1$; $1{,}2$; $1{,}3$")]
    assert 2.236 < 2.4 < 2.449 and 3.1416 < 3.15 < 3.1623 and 0 < sqrt(2) / 20 < 0.1
    b.seccion("Densidad de los números reales", "Encuentra un número del tipo pedido (hay muchas respuestas).", [x + ("M",) for x in it], cols=1, cols_sol=2)
    it = [(r"$\sqrt{2}$", "$1$ y $1$"), (r"$\sqrt{5}$", "$1$ y $2$"), (r"$\sqrt{10}$", "$1$ y $3$"), (r"$\sqrt{13}$", "$2$ y $3$"), (r"$\sqrt{17}$", "$1$ y $4$"), (r"$\sqrt{20}$", "$2$ y $4$")]
    b.seccion("Construcción con el teorema de Pitágoras", "Indica los catetos enteros que permiten construir cada segmento.",
              [(e, s, "M") for e, s in it], cols=3, cols_sol=3)
    it = [(r"Muestra que $3\sqrt{2}$ es irracional.", r"Si $3\sqrt2=r\in\mathbb{Q}$, entonces $\sqrt2=\dfrac r3\in\mathbb{Q}$: contradicción."),
          (r"Muestra que $5-\sqrt{2}$ es irracional.", r"Si fuera $r$, $\sqrt2=5-r$ sería racional: contradicción."),
          (r"Adapta el argumento de $\sqrt2$ para probar que $\sqrt{3}$ es irracional.", r"$p^2=3q^2\Rightarrow3\mid p\Rightarrow3\mid q$: contradicción con fracción irreductible."),
          (r"¿Es $\sqrt{2}\cdot\sqrt{8}$ irracional?", r"No: $\sqrt{16}=4$."),
          (r"¿Es irracional $\dfrac{\sqrt{2}}{2}$?", r"Sí: es $\dfrac12\cdot\sqrt2$, racional no nulo por irracional."),
          (r"¿Por qué $\sqrt{9}$ no es un ejemplo de irracional?", r"Porque $\sqrt9=3\in\mathbb{Q}$."),
          (r"Da dos irracionales cuya suma sea $10$.", r"Por ejemplo $5+\sqrt2$ y $5-\sqrt2$."),
          (r"¿El producto de dos irracionales distintos puede ser racional?", r"Sí: $\sqrt2\cdot\sqrt8=4$.")]
    b.seccion("Argumentos de irracionalidad", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
    casos = [(r"\sqrt{3}", sqrt(3), "1{,}7", 1.7), (r"\pi", 3.14159265, r"\dfrac{22}{7}", 22 / 7), (r"\sqrt{5}", sqrt(5), "2{,}24", 2.24),
             (r"e", 2.718281828, "2{,}7", 2.7), (r"10\sqrt{3}", 10 * sqrt(3), "17{,}3", 17.3), (r"\varphi", (1 + sqrt(5)) / 2, "1{,}6", 1.6)]
    it = [(f"Error absoluto al usar ${a_}\\approx{l}$.", f"$\\approx{ap(abs(v - x), 3)}$", "M") for a_, v, l, x in casos]
    it += [(r"Área de un círculo de radio $5$ cm con $\pi\approx3{,}14$ y error absoluto.", f"$78{{,}}5$ cm$^2$; error $\\approx{ap(25 * 3.14159265 - 78.5, 3)}$", "A"),
           (r"Diagonal de un cuadrado de lado $10$ cm con $\sqrt2\approx1{,}41$ y error absoluto.", f"$14{{,}}1$ cm; error $\\approx{ap(10 * sqrt(2) - 14.1, 3)}$", "A"),
           (r"Perímetro de una circunferencia de radio $10$ con $\pi\approx3$ y con $\pi\approx3{,}14$. Compara los errores.",
            f"$60$ y $62{{,}}8$; errores $\\approx{ap(20 * 3.14159265 - 60)}$ y $\\approx{ap(20 * 3.14159265 - 62.8, 3)}$", "A"),
           (r"¿Cuántas cifras decimales de $\sqrt2$ se necesitan para que $100\sqrt2$ tenga error menor que $0{,}01$?", r"$4$: $1{,}4142\cdot100=141{,}42$ (error $\approx0{,}0014$).", "A")]
    assert abs(100 * sqrt(2) - 141.42) < 0.01 and abs(100 * sqrt(2) - 141.4) > 0.01
    b.seccion("Error de aproximación", "", it, cols=1, cols_sol=2)


# =================================================================== 2° medio logaritmos (109 -> 150)
def c150_2m_logaritmos(b):
    it = [(r"$\log 45$", "$1$ y $2$"), (r"$\log 7{.}800$", "$3$ y $4$"), (r"$\log 0{,}5$", "$-1$ y $0$"), (r"$\log 2{.}026$", "$3$ y $4$"),
          (r"$\log 0{,}03$", "$-2$ y $-1$"), (r"$\log 999$", "$2$ y $3$"), (r"$\log 150{.}000$", "$5$ y $6$"), (r"$\log 0{,}0007$", "$-4$ y $-3$")]
    for e, s in [(45, (1, 2)), (7800, (3, 4)), (0.5, (-1, 0)), (2026, (3, 4)), (0.03, (-2, -1)), (999, (2, 3)), (150000, (5, 6)), (0.0007, (-4, -3))]:
        assert s[0] < log10(e) < s[1]
    b.seccion("Logaritmo decimal y estimación", "Indica entre qué enteros consecutivos está.", [(e, s, "M") for e, s in it], cols=4, cols_sol=4)
    it = [(r"$\log_9 3$", r"$\dfrac12$"), (r"$\log_{27}3$", r"$\dfrac13$"), (r"$\log_7\sqrt[3]{7}$", r"$\dfrac13$"), (r"$\log_4\dfrac12$", r"$-\dfrac12$"),
          (r"$\log_2\sqrt[3]{16}$", r"$\dfrac43$"), (r"$\log_{100}10$", r"$\dfrac12$"), (r"$\log_8 4$", r"$\dfrac23$"), (r"$\log_3\sqrt[5]{9}$", r"$\dfrac25$")]
    b.seccion("Logaritmos con fracciones y raíces", "Calcula.", [x + ("M",) for x in it], cols=4, cols_sol=4)
    it = [(r"$\log_4 8$", r"$\dfrac32$"), (r"$\log_{27}9$", r"$\dfrac23$"), (r"$\log_{9}27$", r"$\dfrac32$"), (r"$\log_{25}125$", r"$\dfrac32$"),
          (r"$\log_2 5\cdot\log_5 8$", "$3$"), (r"$\log_{16}32$", r"$\dfrac54$"), (r"$\log_3 7\cdot\log_7 9$", "$2$"), (r"$\log_{8}32$", r"$\dfrac53$")]
    b.seccion("Cambio de base exacto", "Calcula usando el cambio de base.", [x + ("M",) for x in it], cols=4, cols_sol=4)
    l2, l3 = 0.301, 0.477
    vals = [("\\log 6", l2 + l3), ("\\log 12", 2 * l2 + l3), ("\\log 1{,}5", l3 - l2), ("\\log 18", l2 + 2 * l3), ("\\log 8", 3 * l2), ("\\log 5", 1 - l2),
            ("\\log 0{,}6", l2 + l3 - 1), ("\\log\\sqrt{3}", l3 / 2)]
    b.seccion("Propiedades con valores aproximados", "Usa $\\log2\\approx0{,}301$ y $\\log3\\approx0{,}477$.",
              [(f"${e}$", f"$\\approx{ap(v, 3) if v >= 0 else '-' + ap(-v, 3)}$", "A") for e, v in vals], cols=4, cols_sol=4)
    it = [(r"¿Cuál es el pH de una solución con $[H^+]=10^{-5}$? ($\mathrm{pH}=-\log[H^+]$)", "$5$", "M"),
          (r"Una solución tiene pH $3$. ¿Cuál es su $[H^+]$?", r"$10^{-3}$", "M"),
          (r"¿Cuántas veces más ácida es una solución de pH $2$ que una de pH $6$?", r"$10^4=10{.}000$ veces", "A"),
          (r"¿Cuántas veces más amplitud tiene un sismo de magnitud $8$ que uno de $5$?", r"$10^3=1{.}000$", "M"),
          (r"Nivel de un sonido con $I=10^{6}I_0$, si $\beta=10\log\dfrac{I}{I_0}$.", r"$60$ dB", "M"),
          (r"Si un sonido pasa de $60$ dB a $90$ dB, ¿cuántas veces aumenta su intensidad?", r"$10^3=1{.}000$ veces", "A"),
          (r"Un capital se duplica cada $8$ años. ¿En cuántos años se multiplica por $16$?", "$32$ años", "M"),
          (r"Un medicamento se reduce a la mitad cada $4$ h. ¿Cuándo queda $\dfrac{1}{32}$ de la dosis?", "$20$ h", "M"),
          (r"\desafio ¿Cuántas cifras tiene $2^{100}$? (Usa $\log2\approx0{,}301$.)", r"$100\log2\approx30{,}1$: $31$ cifras", "A")]
    assert len(str(2 ** 100)) == 31
    b.seccion("Problemas de aplicación: pH, sismos y sonido", "", it, cols=1, cols_sol=2)


# =================================================================== 3° medio complejos (126 -> 150)
def c150_3m_complejos(b, Z, L):
    it = []
    for a_, b_ in [(1, 1), (2, -1), (0, 3), (1, 2), (-3, 4), (5, 0), (0, -1), (3, -4)]:
        z = Z(a_, b_)
        inv = Z(1) / z
        assert (z * inv).a == 1 and (z * inv).b == 0
        it.append((f"Inverso de ${L(z)}$", f"${L(inv)}$", "M"))
    b.seccion("Inverso multiplicativo", "Calcula $z^{-1}$ en forma binomial.", it, cols=4, cols_sol=4)
    it = []
    for a_, b_ in [(3, 4), (1, -2), (-2, 5), (0, 6), (7, 0), (2, 2), (-1, -3), (4, -1)]:
        z = Z(a_, b_)
        w = Z(0, 1) * z
        it.append((f"$i\\cdot{L(z, True)}$", f"${L(w)}$", "M"))
    b.seccion("Multiplicación por $i$ y rotaciones", "Calcula; el resultado es el giro de $90^\\circ$ de $z$.", it, cols=4, cols_sol=4)
    it = []
    for (a1, b1), (a2, b2) in [((1, 2), (4, 6)), ((2, 1), (5, 5)), ((-1, -1), (2, 3)), ((0, 1), (0, -1)), ((3, 0), (0, 4)), ((-2, 3), (1, -1)), ((5, 5), (-1, -3)), ((1, 1), (-1, -1))]:
        d = Z(a2, b2) - Z(a1, b1)
        m2 = d.mod2()
        r = isqrt(int(m2))
        lat = str(r) if r * r == m2 else f"\\sqrt{{{int(m2)}}}"
        it.append((f"Distancia entre ${L(Z(a1, b1))}$ y ${L(Z(a2, b2))}$", f"${lat}$", "M"))
    b.seccion("Distancia entre complejos", "Calcula $|z-w|$.", it, cols=2, cols_sol=4)


# =================================================================== 4° medio financiera (100 -> 150)
def c150_4m_financiera(b):
    it = []
    for v, p in [(820000, Q("5.2")), (1350000, -12), (450000, Q("3.5")), (38500, 6), (2000000, -25), (99990, -15)]:
        r = Q(v) * (1 + Q(p) / 100)
        it.append((f"${pesos(v)}$ con variación de ${'+' if p > 0 else ''}{D(Q(p))}\\%$", f"${r'\$\,' + D(r)}$", "B"))
    for ps in [(8, -8), (-10, -10, -10), (2, 2, 2), (19, -10)]:
        f_ = Q(1)
        for p in ps:
            f_ *= 1 + Q(p, 100)
        lat = r"\cdot".join(D(1 + Q(p, 100)) for p in ps)
        it.append((f"Factor total de las variaciones " + ", ".join(f"${'+' if p > 0 else ''}{p}\\%$" for p in ps), f"${lat}={D(f_)}$", "B"))
    b.seccion("Factores de variación", "", it, cols=1, cols_sol=2)
    it = [(r"Monto: $\$\,200{.}000$ al $4\%$ anual simple por $5$ años.", r"$\$\,240{.}000$", "B"),
          (r"Interés: $\$\,1{.}500{.}000$ al $0{,}8\%$ mensual simple por $10$ meses.", r"$\$\,120{.}000$", "B"),
          (r"Tasa anual simple si $\$\,400{.}000$ ganan $\$\,60{.}000$ en $3$ años.", r"$5\%$", "B"),
          (r"Años si $\$\,250{.}000$ al $8\%$ simple ganan $\$\,50{.}000$.", r"$2{,}5$ años", "B"),
          (r"Capital si el monto es $\$\,575{.}000$ al $5\%$ simple en $3$ años.", r"$\$\,500{.}000$", "M"),
          (r"Tasa anual simple con la que un capital se duplica en $20$ años.", r"$5\%$", "M"),
          (r"Interés: $\$\,3{.}000{.}000$ al $2\%$ anual simple por $7$ años.", r"$\$\,420{.}000$", "B"),
          (r"Monto: $\$\,90{.}000$ al $12\%$ anual simple por $6$ meses.", r"$\$\,95{.}400$", "B")]
    assert 200000 * Q(120, 100) == 240000 and 1500000 * Q(8, 1000) * 10 == 120000 and Q(60000, 400000 * 3) == Q(5, 100) and Q(50000, 250000 * Q(8, 100)) == Q(5, 2)
    assert Q(575000) / Q(115, 100) == 500000 and 3000000 * Q(2, 100) * 7 == 420000 and 90000 * (1 + Q(12, 100) / 2) == 95400
    b.seccion("Interés simple: dato que falta", "", it, cols=1, cols_sol=2)
    it = []
    for m, r, t, u in [(500000, 4, 2, "años"), (3000000, 7, 5, "años"), (1000000, 1, 12, "meses"), (10000000, 5, 10, "años")]:
        c = m / (1 + r / 100) ** t
        it.append((f"Valor presente de ${pesos(m)}$ a recibir en ${t}$ {u} al ${r}\\%$ por período.", f"$\\approx{pesos(c)}$", "M"))
    for hoy, fut, t, r in [(800000, 900000, 3, 5), (200000, 230000, 2, 8), (1000000, 1100000, 2, 6), (500000, 560000, 2, 5)]:
        vp = fut / (1 + r / 100) ** t
        mejor = "hoy" if hoy > vp else "en el futuro"
        it.append((f"¿Conviene ${pesos(hoy)}$ hoy o ${pesos(fut)}$ en ${t}$ años, si la tasa es ${r}\\%$?",
                   f"VP $\\approx{pesos(vp)}$: conviene {mejor}.", "M"))
    b.seccion("Valor presente", "", it, cols=1, cols_sol=1)
    it = []
    for A, i, n, u in [(30000, Q("0.004"), 24, "mensuales"), (20000, Q("0.01"), 12, "mensuales"), (200000, Q("0.05"), 10, "anuales"), (10000, Q("0.003"), 36, "mensuales")]:
        M = float(A) * ((1 + float(i)) ** n - 1) / float(i)
        it.append((f"Depósitos {u} de ${pesos(A)}$ al ${D(i * 100)}\\%$ por período durante ${n}$ períodos. ¿Monto acumulado?", f"$\\approx{pesos(M)}$", "A"))
    for M, i, n in [(1000000, 0.01, 10), (5000000, 0.06, 5), (2000000, 0.005, 24), (3000000, 0.006, 18)]:
        A = M * i / ((1 + i) ** n - 1)
        it.append((f"Depósito periódico para reunir ${pesos(M)}$ en ${n}$ períodos al ${pc(round(i * 100, 2))}\\%$.", f"$\\approx{pesos(A)}$", "A"))
    b.seccion("Ahorro periódico", "Usa $M=A\\cdot\\dfrac{(1+i)^n-1}{i}$.", it, cols=1, cols_sol=2)
    it = []
    for nom, inf in [(6, 4), (7, 3), (3, 5), (10, 10)]:
        r = (1 + nom / 100) / (1 + inf / 100) - 1
        it.append((f"Rentabilidad real de un ahorro al ${nom}\\%$ con inflación de ${inf}\\%$.", f"$\\approx{'-' if r < 0 else ''}{ap(abs(r) * 100)}\\%$", "M"))
    for i0, i1 in [(105, Q("109.2")), (120, 114), (Q("112.4"), Q("117.5"))]:
        v = (Q(i1) / Q(i0) - 1) * 100
        it.append((f"Variación del IPC de ${D(Q(i0))}$ a ${D(Q(i1))}$.", f"$\\approx{'-' if v < 0 else ''}{ap(abs(float(v)))}\\%$", "M"))
    it.append((r"Un sueldo sube de $\$\,800{.}000$ a $\$\,880{.}000$ y el IPC de $110$ a $118{,}8$. ¿Ganó poder adquisitivo?", r"Sueldo $+10\%$, IPC $+8\%$: sí, $\approx+1{,}85\%$ real.", "M"))
    assert abs((1.1 / 1.08 - 1) * 100 - 1.85) < 0.01 and Q("118.8") / 110 == Q(108, 100)
    b.seccion("Rentabilidad real e índices", "", it, cols=1, cols_sol=2)
    it = []
    for C, cuota, n in [(600000, 108000, 6), (600000, 57000, 12), (5000000, 172000, 36), (1000000, 95000, 12), (1000000, 52000, 24), (399990, 44990, 10)]:
        tot = cuota * n
        it.append((f"Crédito de ${pesos(C)}$ en ${n}$ cuotas de ${pesos(cuota)}$: costo total e intereses.", f"${pesos(tot)}$; intereses ${pesos(tot - C)}$", "M"))
    it += [(r"Crédito de $\$\,2{.}000{.}000$ en $24$ cuotas de $\$\,105{.}740$ más seguro de $\$\,2{.}500$ mensual. Costo total.", r"$24\cdot108{.}240=\$\,2{.}597{.}760$", "M"),
           (r"¿Cuál es más cara: CAE de $19\%$ o tasa de $1{,}6\%$ mensual sin gastos?", r"$1{,}016^{12}-1\approx20{,}98\%>19\%$: la tasa mensual.", "M")]
    assert 24 * 108240 == 2597760 and abs((1.016 ** 12 - 1) * 100 - 20.98) < 0.01
    b.seccion("Costo total de créditos", "", it, cols=1, cols_sol=1)
