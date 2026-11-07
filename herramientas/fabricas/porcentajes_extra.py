"""Secciones adicionales v2 para 8° variaciones y 4°M financiera."""
from fractions import Fraction as Q
from mp import dec, num


def pesos(x):
    return r"\$\," + num(int(round(x)))


def extra_8b(b):
    it = [(r"$\square\cdot1{,}2=36{.}000$", r"$30{.}000$"), (r"$50{.}000\cdot\square=42{.}500$", r"$0{,}85$"), (r"$\square\%$ de descuento: $\$\,80{.}000\to\$\,60{.}000$", r"$25\%$"),
          (r"$\square\%$ de alza: $\$\,1{.}500\to\$\,1{.}800$", r"$20\%$"), (r"Neto $\square$, total con IVA $\$\,23{.}800$", r"$\$\,20{.}000$"), (r"$C\cdot0{,}05\cdot3=\$\,30{.}000\Rightarrow C=\square$", r"$\$\,200{.}000$"),
          (r"$1{,}1\cdot\square=1{,}21$", r"$1{,}1$"), (r"$0{,}9\cdot\square=0{,}72$", r"$0{,}8$"), (r"$\square\%$ de $480=96$", r"$20\%$"), (r"$12\%$ de $\square=54$", r"$450$")]
    b.seccion("Número que falta", "", [x + ("M",) for x in it], cols=2, cols_sol=4)


def extra_4m(b):
    it = []
    for c, r, t in [(400000, 5, 2), (1200000, 3, 4), (250000, 12, 1), (900000, 4, 5), (2000000, 2, 3), (650000, 6, 2), (150000, 8, 3), (3500000, 1.5, 6)]:
        i = c * r * t / 100
        it.append((f"Interés simple: ${pesos(c)}$, ${str(r).replace('.', '{,}')}\\%$ anual, ${t}$ años.", f"$I={pesos(i)}$; $M={pesos(c + i)}$", "B"))
    b.seccion("Práctica de interés simple", "", it, cols=2, cols_sol=2)
    it = []
    for c, r, t in [(100000, 10, 2), (500000, 4, 3), (1000000, 7, 5), (250000, 3, 10), (800000, 5, 6), (2000000, 2, 8), (60000, 20, 3), (1500000, 6, 4), (300000, 9, 2), (5000000, 1, 12)]:
        it.append((f"Monto compuesto: ${pesos(c)}$, ${r}\\%$ anual, ${t}$ años.", f"${pesos(c * (1 + r / 100) ** t)}$", "M"))
    b.seccion("Práctica de interés compuesto", "", it, cols=2, cols_sol=2)
    it = []
    for v, p, t in [(12000000, 15, 3), (800000, 20, 2), (25000000, 10, 5), (450000, 25, 4), (6000000, 12, 3), (1500000, 30, 2)]:
        it.append((f"Un bien de ${pesos(v)}$ se deprecia ${p}\\%$ anual. ¿Valor a los ${t}$ años?", f"${pesos(v * (1 - p / 100) ** t)}$", "M"))
    b.seccion("Depreciación", r"$V=V_0(1-r)^t$", it, cols=1, cols_sol=2)
    it = []
    for m in [0.5, 1.2, 2, 0.8, 1.5, 3]:
        it.append((f"Tasa mensual ${str(m).replace('.', '{,}')}\\%$: ¿tasa anual equivalente (compuesta)?", f"${dec(Q(round(((1 + m / 100) ** 12 - 1) * 100, 2)).limit_denominator(100))}\\%$".replace(".", "{,}"), "A"))
    b.seccion("Tasas equivalentes", r"$1+r_a=(1+r_m)^{12}$. Redondea a la centésima.", it, cols=2, cols_sol=3)
    it = []
    for c, d1, d2 in [(100000, 20, 10), (250000, 30, 20), (80000, 15, 15), (500000, 40, 10), (60000, 25, 25), (1200000, 10, 5)]:
        fin = c * (1 - d1 / 100) * (1 - d2 / 100)
        it.append((f"${pesos(c)}$ con descuentos sucesivos de ${d1}\\%$ y ${d2}\\%$: precio final y descuento total.", f"${pesos(fin)}$; ${dec(Q(round((1 - fin / c) * 100, 2)).limit_denominator(100))}\\%$".replace(".", "{,}"), "M"))
    b.seccion("Descuentos sucesivos", "", it, cols=1, cols_sol=2)
    it = [(r"$C\cdot1{,}05^2=\$\,441{.}000\Rightarrow C=\square$", r"$\$\,400{.}000$"), (r"$500{.}000(1+r)^2=605{.}000\Rightarrow r=\square$", r"$10\%$"),
          (r"$1{.}000{.}000\cdot1{,}1^{t}=1{.}331{.}000\Rightarrow t=\square$", "$3$"), (r"Simple: $C(1+0{,}04\cdot5)=\$\,600{.}000\Rightarrow C=\square$", r"$\$\,500{.}000$"),
          (r"$12$ UF $=\square$ si $1$ UF $=\$\,39{.}500$", r"$\$\,474{.}000$"), (r"Inflación $\square$ si un precio pasa de $\$\,2{.}500$ a $\$\,2{.}600$", r"$4\%$")]
    b.seccion("Número que falta", "", [x + ("A",) for x in it], cols=1, cols_sol=3)
