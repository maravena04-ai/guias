"""Línea porcentajes: 7° porcentajes · 8° variaciones porcentuales · 4°M matemática financiera."""
from fractions import Fraction as Q
from mp import fr, dec, num
from doc import Banco
from ficha import Ficha
import porcentajes_extra as PX
import bancos_150 as B150


def P_(x):
    return dec(Q(x)).replace("{.}", "{.}")


def pesos(x):
    return r"\$\," + num(int(round(x)))


def cuad(k):
    """Cuadrícula 10x10 con k cuadros pintados."""
    return (r"\tikz[scale=0.16,baseline=0.6ex]{\foreach \i in {0,...,9}\foreach \j in {0,...,9}{\pgfmathtruncatemacro\n{\j*10+\i}"
            rf"\ifnum\n<{k}\relax\filldraw[fill=mpazul!50,draw=gray] (\i,9-\j) rectangle +(1,1);\else\draw[gray] (\i,9-\j) rectangle +(1,1);\fi}}}}")


# =============================================================== 7° PORCENTAJES
b = Banco(r"7.\textsuperscript{o} básico", "Porcentajes (OA 4)", "Porcentajes", "Representación, cálculo y aplicación de porcentajes", "OA 4")
it = [(f"¿Qué porcentaje está pintado? \\ {cuad(k)}", f"${k}\\%$", "B") for k in [35, 70, 8, 50, 92, 25]]
b.seccion("Representación de porcentajes", "", it, cols=3, cols_sol=6)
it = []
for p in [20, 75, 5, 40, 12, 150, 2, 62.5]:
    q = Q(str(p)) / 100
    it.append((f"Escribe ${str(p).replace('.', '{,}')}\\%$ como fracción irreductible y como decimal.", f"${fr(q)}$; \\ ${dec(q)}$", "B" if p <= 100 else "M"))
for q in [Q(1, 4), Q(3, 5), Q(7, 20), Q(1, 8), Q(9, 10), Q(6, 5)]:
    it.append((f"Escribe ${fr(q)}$ como porcentaje.", f"${dec(q * 100)}\\%$", "B"))
for d in ["0,3", "0,07", "1,25", "0,045"]:
    v = Q(d.replace(",", "."))
    it.append((f"Escribe ${d.replace(',', '{,}')}$ como porcentaje.", f"${dec(v * 100)}\\%$", "M"))
b.seccion("Porcentaje, fracción y decimal", "", it, cols=2, cols_sol=3)
it = []
for p, c in [(10, 450), (25, 80), (50, 3400), (20, 150), (75, 120), (5, 860), (30, 2500), (1, 36000), (15, 200), (40, 75), (12, 250), (80, 45), (150, 60), (2.5, 400), (35, 1800), (8, 12500)]:
    v = Q(str(p)) / 100 * c
    it.append((f"${str(p).replace('.', '{,}')}\\%$ de ${num(c)}$", f"${dec(v)}$", "B" if p in (10, 25, 50, 20, 1, 5) else "M"))
b.seccion("Porcentaje de una cantidad", "Calcula.", it, cols=4, cols_sol=4)
it = []
for parte, total in [(15, 60), (9, 36), (40, 160), (7, 28), (45, 300), (18, 24), (120, 80), (3, 200), (630, 900), (51, 85), (13, 52), (2, 400)]:
    it.append((f"¿Qué porcentaje es ${parte}$ de ${total}$?", f"${dec(Q(parte, total) * 100)}\\%$", "M"))
b.seccion("¿Qué porcentaje representa?", "", it, cols=2, cols_sol=4)
it = []
for p, parte in [(10, 35), (25, 18), (50, 240), (20, 13), (75, 600), (5, 4), (40, 26), (15, 9), (60, 150), (80, 72)]:
    it.append((f"Si el ${p}\\%$ de un número es ${parte}$, ¿cuál es el número?", f"${dec(Q(parte * 100, p))}$", "M"))
b.seccion("Cálculo del total", "", it, cols=2, cols_sol=5)
it = [(r"El $10\%$ de $3{.}750$", r"$375$"), (r"El $50\%$ de $98$", r"$49$"), (r"El $25\%$ de $64$", r"$16$"), (r"El $1\%$ de $4{.}500$", r"$45$"),
      (r"El $20\%$ de $350$ (doble del $10\%$)", r"$70$"), (r"El $5\%$ de $1{.}200$ (mitad del $10\%$)", r"$60$"), (r"El $75\%$ de $200$", r"$150$"),
      (r"El $15\%$ de $80$ ($10\%+5\%$)", r"$12$"), (r"El $200\%$ de $35$", r"$70$"), (r"El $0{,}5\%$ de $1{.}000$", r"$5$")]
b.seccion("Cálculo mental", "", [x + ("B",) for x in it], cols=2, cols_sol=5)
it = [(r"¿Qué es mayor: el $30\%$ de $50$ o el $50\%$ de $30$?", r"Son iguales: $15$.", "M"), (r"¿Qué es mayor: $\dfrac{2}{5}$ o el $45\%$?", r"El $45\%$", "B"),
      (r"¿Qué es mayor: el $20\%$ de $90$ o el $25\%$ de $70$?", r"$18>17{,}5$: el primero.", "M"), (r"Ordena: $0{,}6$; \ $55\%$; \ $\dfrac{5}{8}$; \ $0{,}58$.", r"$55\%<0{,}58<0{,}6<\dfrac58$", "M"),
      (r"En un curso de $40$ hay $18$ mujeres y en otro de $32$ hay $15$. ¿Dónde es mayor el porcentaje de mujeres?", r"$45\%$ vs $46{,}875\%$: en el segundo.", "A"),
      (r"¿El $10\%$ del $10\%$ de $5{.}000$ es lo mismo que el $1\%$ de $5{.}000$?", r"Sí: $50$.", "M")]
b.seccion("Comparación de porcentajes", "", it, cols=1, cols_sol=2)
it = []
for p in [25, 10, 40, 5, 60, 12.5]:
    it.append((f"¿Cuántos grados mide el sector de un gráfico circular que representa el ${str(p).replace('.', '{,}')}\\%$?", f"${dec(Q(str(p)) * Q(36, 10))}^\\circ$", "M"))
it += [(r"En una encuesta a $200$ personas, $70$ prefieren fútbol. ¿Qué porcentaje y cuántos grados le corresponden en un gráfico circular?", r"$35\%$; $126^\circ$", "A"),
       (r"Un sector mide $72^\circ$. ¿Qué porcentaje del total representa?", r"$20\%$", "A")]
b.seccion("Porcentajes en gráficos circulares", "Recuerda: $100\\%$ corresponde a $360^\\circ$.", it, cols=1, cols_sol=3)
it = [(r"Un curso tiene $36$ estudiantes y el $25\%$ usa lentes. ¿Cuántos usan lentes?", r"$9$"),
      (r"De $\$\,48{.}000$ de mesada, Sofía ahorra el $15\%$. ¿Cuánto ahorra?", r"$\$\,7{.}200$"),
      (r"En una prueba de $60$ preguntas, Tomás acertó $48$. ¿Qué porcentaje acertó?", r"$80\%$"),
      (r"Un estanque de $2{.}500$ L está al $64\%$. ¿Cuántos litros tiene?", r"$1{.}600$ L"),
      (r"El $30\%$ de los estudiantes de un colegio son de enseñanza media y son $270$. ¿Cuántos estudiantes tiene el colegio?", r"$900$"),
      (r"Una receta usa $250$ g de harina y $50$ g de azúcar. ¿Qué porcentaje del total de estos ingredientes es azúcar?", r"$\dfrac{50}{300}\approx16{,}7\%$"),
      (r"En Chile, cerca del $85\%$ de las personas vive en zonas urbanas. De $19{.}600{.}000$ habitantes, ¿cuántos aproximadamente?", r"$16{.}660{.}000$"),
      (r"Un celular tiene $64$ GB y se han usado $48$ GB. ¿Qué porcentaje queda libre?", r"$25\%$"),
      (r"En una votación de $1{.}250$ estudiantes, la lista A obtuvo el $42\%$. ¿Cuántos votos obtuvo?", r"$525$"),
      (r"Un terreno de $800$ m$^2$ tiene $\dfrac{3}{8}$ de áreas verdes. ¿Qué porcentaje es?", r"$37{,}5\%$"),
      (r"Una botella de $1{,}5$ L tiene $12\%$ de jugo natural. ¿Cuántos mL de jugo tiene?", r"$180$ mL"),
      (r"Un equipo ganó $18$ de $24$ partidos. ¿Qué porcentaje perdió o empató?", r"$25\%$")]
b.seccion("Problemas en contexto", "", [x + ("M",) for x in it], cols=1, cols_sol=2)
it = [(r"\desafio El $20\%$ de un número es $15$ más que el $10\%$ del mismo número. ¿Cuál es el número?", r"$150$"),
      (r"\desafio ¿Qué porcentaje de un número es su mitad de la mitad?", r"$25\%$"),
      (r"\desafio Si el $40\%$ de $A$ es igual al $60\%$ de $B$, ¿qué porcentaje de $A$ es $B$?", r"$\approx66{,}7\%$"),
      (r"En un curso hay $60\%$ de mujeres. Si llegan $4$ hombres, hay $50\%$ de cada uno. ¿Cuántos estudiantes había?", r"$20$"),
      (r"¿Es posible que un número aumente en un $100\%$? ¿Y que disminuya en un $100\%$? Explica.", r"Sí (se duplica); disminuir $100\%$ lo deja en $0$."),
      (r"\desafio El $5\%$ de $2\%$ de un número es $3$. ¿Cuál es el número?", r"$3{.}000$")]
b.seccion("Desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
B150.c150_7b_porcentajes(b); b.guardar("banco_7b_porcentajes")

# Ficha: ver fichas_*.py (versión ampliada v3).

# =============================================================== 8° VARIACIONES PORCENTUALES
b = Banco(r"8.\textsuperscript{o} básico", "Variaciones porcentuales (OA 5)", "Variaciones porcentuales", "Aumentos, descuentos, IVA, interés simple y variaciones sucesivas", "OA 5")
it = [(f"Aumenta ${pesos(c)}$ en un ${p}\\%$.", f"${pesos(c * (100 + p) / 100)}$", "B") for c, p in [(12000, 10), (4500, 20), (80000, 15), (25000, 8), (3600, 25), (150000, 12), (990, 50), (7200, 35)]]
it += [(f"Disminuye ${pesos(c)}$ en un ${p}\\%$.", f"${pesos(c * (100 - p) / 100)}$", "B") for c, p in [(12000, 10), (4500, 20), (80000, 15), (25000, 40), (3600, 25), (150000, 12), (19990, 30), (7200, 5)]]
b.seccion("Aumentos y descuentos", "Calcula el valor final.", it, cols=2, cols_sol=4)
it = [(f"¿Por qué número se multiplica para {'aumentar' if s > 0 else 'disminuir'} en un ${p}\\%$?", f"${dec(Q(100 + s * p, 100))}$", "M") for s, p in [(1, 10), (1, 25), (1, 6), (-1, 15), (-1, 30), (-1, 2), (1, 100), (-1, 50)]]
b.seccion("Factor de variación", "", it, cols=2, cols_sol=4)
it = []
for neto in [10000, 25000, 4200, 79900, 150000]:
    it.append((f"Un producto cuesta ${pesos(neto)}$ sin IVA. ¿Cuál es su precio con IVA ($19\\%$)?", f"${pesos(neto * Q(119, 100))}$", "M"))
for total in [11900, 59500, 238000, 1190, 35700]:
    it.append((f"Un producto cuesta ${pesos(total)}$ con IVA incluido. ¿Cuál es su precio neto y cuánto es el IVA?", f"Neto ${pesos(total / Q(119, 100))}$; IVA ${pesos(total - total / Q(119, 100))}$", "A"))
b.seccion("IVA", "En Chile el IVA es $19\\%$.", it, cols=1, cols_sol=2)
it = []
for a_, b_ in [(500, 600), (800, 600), (1200, 1500), (2500, 2000), (40, 50), (45000, 54000), (320, 240), (19, 38), (75, 60), (1000, 1250), (650, 520), (90, 99)]:
    v = Q(b_ - a_, a_) * 100
    it.append((f"Un valor pasó de ${num(a_)}$ a ${num(b_)}$. ¿Cuál fue la variación porcentual?", f"${'+' if v > 0 else ''}{dec(v)}\\%$", "M"))
b.seccion("Variación porcentual entre dos valores", r"Variación $=\dfrac{\text{final}-\text{inicial}}{\text{inicial}}\cdot100$.", it, cols=1, cols_sol=3)
it = [(f"Un precio de ${pesos(c)}$ {d}.", f"${pesos(c * f1 * f2)}$; variación total ${dec((f1 * f2 - 1) * 100)}\\%$", "A") for c, d, f1, f2 in
      [(10000, "sube $10\\%$ y luego baja $10\\%$", Q(11, 10), Q(9, 10)), (20000, "baja $20\\%$ y luego sube $20\\%$", Q(8, 10), Q(12, 10)),
       (50000, "sube $10\\%$ y luego sube $10\\%$", Q(11, 10), Q(11, 10)), (80000, "tiene descuentos sucesivos de $25\\%$ y $10\\%$", Q(75, 100), Q(9, 10)),
       (40000, "sube $50\\%$ y luego baja $50\\%$", Q(15, 10), Q(5, 10)), (12500, "baja $4\\%$ dos veces seguidas", Q(96, 100), Q(96, 100))]]
it += [(r"¿Es lo mismo un descuento de $30\%$ que dos descuentos sucesivos de $15\%$?", r"No: $0{,}85^2=0{,}7225$, es $27{,}75\%$.", "A"),
       (r"Un precio sube $25\%$. ¿Qué porcentaje debe bajar para volver al original?", r"$20\%$", "A")]
b.seccion("Variaciones sucesivas", "", it, cols=1, cols_sol=1)
it = []
for c, r, t in [(200000, 5, 1), (500000, 4, 3), (1000000, 6, 2), (150000, 10, 4), (80000, 3, 5), (1200000, 2, 6)]:
    i = c * r * t / 100
    it.append((f"Calcula el interés simple de ${pesos(c)}$ al ${r}\\%$ anual durante ${t}$ año{'s' if t > 1 else ''}, y el monto final.", f"$I={pesos(i)}$; monto ${pesos(c + i)}$", "M"))
it += [(r"¿Qué capital genera $\$\,30{.}000$ de interés en $2$ años al $5\%$ anual simple?", r"$\$\,300{.}000$", "A"),
       (r"¿A qué tasa anual simple $\$\,400{.}000$ generan $\$\,48{.}000$ en $3$ años?", r"$4\%$", "A")]
b.seccion("Interés simple", r"Interés simple: $I=C\cdot\dfrac{r}{100}\cdot t$.", it, cols=1, cols_sol=2)
it = [(f"Después de un aumento de ${p}\\%$ un producto cuesta ${pesos(fin)}$. ¿Cuánto costaba antes?", f"${pesos(fin * 100 / (100 + p))}$", "A") for p, fin in [(20, 36000), (25, 15000), (8, 54000), (50, 4500)]]
it += [(f"Con un descuento de ${p}\\%$ un producto cuesta ${pesos(fin)}$. ¿Cuál era su precio original?", f"${pesos(fin * 100 / (100 - p))}$", "A") for p, fin in [(20, 36000), (25, 15000), (40, 9000), (15, 17000)]]
b.seccion("Valor original", "", it, cols=1, cols_sol=2)
vf = [(r"Subir $10\%$ y luego bajar $10\%$ deja el precio igual.", r"F: queda en $99\%$."), (r"Aumentar en $100\%$ es duplicar.", "V"),
      (r"Un descuento de $20\%$ equivale a pagar el $80\%$.", "V"), (r"El IVA de un precio neto de $\$\,100$ es $\$\,19$.", "V"),
      (r"Si un precio con IVA es $\$\,119$, el IVA es $19\%$ de $119$.", r"F: es $19\%$ de $100$."), (r"Dos alzas de $10\%$ equivalen a un alza de $20\%$.", r"F: $21\%$."),
      (r"Una variación de $-25\%$ significa que el valor bajó a la cuarta parte.", r"F: bajó una cuarta parte."), (r"El interés simple es igual todos los años.", "V")]
b.seccion("Verdadero o falso", "", [x + ("M",) for x in vf], cols=1, cols_sol=2)
it = [(r"Una polera de $\$\,15{.}990$ tiene $30\%$ de descuento. ¿Cuánto se paga?", r"$\$\,11{.}193$"),
      (r"El sueldo de Ana era $\$\,650{.}000$ y subió $4{,}5\%$. ¿Cuál es su nuevo sueldo?", r"$\$\,679{.}250$"),
      (r"Un pasaje subió de $\$\,800$ a $\$\,880$. ¿En qué porcentaje subió?", r"$10\%$"),
      (r"La matrícula de un colegio bajó de $1{.}200$ a $1{.}080$ estudiantes. ¿Variación porcentual?", r"$-10\%$"),
      (r"Una tienda ofrece ``$3\times2$''. ¿Qué porcentaje de descuento es por unidad?", r"$\approx33{,}3\%$"),
      (r"Un notebook cuesta $\$\,476{.}000$ con IVA. ¿Cuál es el precio neto?", r"$\$\,400{.}000$"),
      (r"Se depositan $\$\,250{.}000$ al $3\%$ anual simple. ¿Cuánto hay al cabo de $4$ años?", r"$\$\,280{.}000$"),
      (r"En Concepción el precio del pan subió de $\$\,1{.}800$ a $\$\,2{.}070$ el kg. ¿Variación porcentual?", r"$15\%$"),
      (r"Una oferta: $20\%$ de descuento y luego $10\%$ adicional. ¿Descuento total?", r"$28\%$"),
      (r"Un producto de $\$\,30{.}000$ sube $10\%$ en marzo y $5\%$ en abril. ¿Precio final?", r"$\$\,34{.}650$")]
b.seccion("Problemas en contexto", "", [x + ("M",) for x in it], cols=1, cols_sol=2)
it = [(r"\desafio Un precio baja $20\%$. ¿Qué porcentaje debe subir para recuperar su valor?", r"$25\%$"),
      (r"\desafio Tras dos alzas iguales un precio aumentó $44\%$. ¿De cuánto fue cada alza?", r"$20\%$"),
      (r"\desafio La población de un pueblo creció $10\%$ y luego disminuyó $10\%$, quedando en $9{.}900$. ¿Población inicial?", r"$10{.}000$"),
      (r"\desafio ¿Conviene más un $35\%$ de descuento o un $20\%$ seguido de $15\%$?", r"El $35\%$ (el otro es $32\%$).")]
b.seccion("Desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
PX.extra_8b(b); B150.c150_8b_variacion(b); b.guardar("banco_8b_variacion_porcentual")

# Ficha: ver fichas_*.py (versión ampliada v3).

# =============================================================== 4°M MATEMÁTICA FINANCIERA
b = Banco(r"4.\textsuperscript{o} medio", "Matemática financiera (OA 1)", "Matemática financiera", "Interés simple y compuesto, créditos, inflación, UF y toma de decisiones", "OA 1")
it = []
for c, r, t in [(1000000, 5, 3), (500000, 8, 2), (2000000, 3, 5), (750000, 6, 4), (300000, 10, 3), (1500000, 4, 6)]:
    s_ = c * (1 + r * t / 100); k = c * (1 + r / 100) ** t
    it.append((f"Capital ${pesos(c)}$ al ${r}\\%$ anual por ${t}$ años: compara monto con interés simple y compuesto.", f"Simple ${pesos(s_)}$; compuesto ${pesos(k)}$", "M"))
b.seccion("Interés simple y compuesto", r"$M_s=C(1+rt)$ \qquad $M_c=C(1+r)^t$", it, cols=1, cols_sol=1)
it = []
for c, r, t, per in [(1000000, 12, 2, "mensual"), (500000, 6, 3, "semestral"), (2000000, 4, 1, "trimestral"), (800000, 9, 5, "anual"), (1200000, 2.4, 1, "mensual"), (3000000, 5, 10, "anual")]:
    n = {"mensual": 12, "semestral": 2, "trimestral": 4, "anual": 1}[per]
    k = c * (1 + r / 100 / n) ** (n * t)
    it.append((f"${pesos(c)}$ a una tasa anual de ${str(r).replace('.', '{,}')}\\%$ capitalizable {per} durante ${t}$ año{'s' if t > 1 else ''}. ¿Monto final?", f"${pesos(k)}$", "A"))
b.seccion("Capitalización en distintos períodos", r"$M=C\left(1+\dfrac{r}{n}\right)^{n\cdot t}$", it, cols=1, cols_sol=2)
it = [(r"¿En cuántos años se duplica un capital al $6\%$ anual compuesto? (Usa logaritmos.)", r"$t=\dfrac{\log2}{\log1{,}06}\approx11{,}9$ años", "A"),
      (r"¿Qué tasa anual compuesta duplica un capital en $10$ años?", r"$2^{1/10}-1\approx7{,}18\%$", "A"),
      (r"Una tasa mensual de $1\%$, ¿a qué tasa anual compuesta equivale?", r"$1{,}01^{12}-1\approx12{,}68\%$", "A"),
      (r"¿Qué capital hay que depositar hoy al $5\%$ anual compuesto para tener $\$\,1{.}000{.}000$ en $4$ años?", r"$\approx\$\,822{.}702$", "A"),
      (r"Regla del 72: estima en cuántos años se duplica un capital al $8\%$ anual.", r"$72:8=9$ años", "M"),
      (r"¿Cuál es mejor: $10\%$ anual simple o $9\%$ anual compuesto, a $10$ años?", r"Simple: factor $2$; compuesto: $1{,}09^{10}\approx2{,}37$. Conviene el compuesto.", "A")]
b.seccion("Tiempo, tasa y valor presente", "", it, cols=1, cols_sol=1)
it = []
for c, i, n in [(1000000, 2, 12), (3000000, 1.5, 24), (500000, 3, 6), (5000000, 1, 36), (800000, 2.5, 10), (10000000, 0.9, 48)]:
    r = i / 100; cuota = c * r / (1 - (1 + r) ** (-n))
    it.append((f"Crédito de ${pesos(c)}$ al ${str(i).replace('.', '{,}')}\\%$ mensual en ${n}$ cuotas fijas. ¿Valor de la cuota y total pagado?", f"Cuota ${pesos(cuota)}$; total ${pesos(cuota * n)}$", "A"))
b.seccion("Créditos en cuotas fijas", r"Cuota $=\dfrac{C\cdot i}{1-(1+i)^{-n}}$", it, cols=1, cols_sol=1)
it = [(r"Un producto costaba $\$\,10{.}000$ y la inflación anual fue $4\%$. ¿Cuánto cuesta un año después?", r"$\$\,10{.}400$", "B"),
      (r"El IPC subió $0{,}5\%$ cada mes durante $6$ meses. ¿Inflación acumulada?", r"$1{,}005^6-1\approx3{,}04\%$", "M"),
      (r"Si tu sueldo sube $3\%$ y la inflación es $5\%$, ¿ganaste o perdiste poder adquisitivo? ¿Cuánto?", r"Perdiste: $\dfrac{1{,}03}{1{,}05}-1\approx-1{,}9\%$", "A"),
      (r"Una canasta costaba $\$\,85{.}000$ y ahora $\$\,91{.}800$. ¿Variación porcentual?", r"$8\%$", "B"),
      (r"Inflaciones anuales de $4\%$, $6\%$ y $3\%$. ¿Inflación acumulada en los $3$ años?", r"$1{,}04\cdot1{,}06\cdot1{,}03-1\approx13{,}5\%$", "M"),
      (r"Un ahorro rinde $6\%$ anual y la inflación es $4\%$. ¿Rentabilidad real?", r"$\dfrac{1{,}06}{1{,}04}-1\approx1{,}92\%$", "A"),
      (r"Con inflación de $5\%$ anual, ¿cuánto vale en $3$ años algo que hoy cuesta $\$\,20{.}000$?", r"$\approx\$\,23{.}153$", "M"),
      (r"¿Qué significa que el IPC de un mes sea $-0{,}2\%$?", r"Los precios bajaron en promedio $0{,}2\%$ (deflación).", "B")]
b.seccion("Inflación e IPC", "", it, cols=1, cols_sol=1)
uf = 39000
it = [(f"Si $1$ UF $={pesos(uf)}$, ¿cuántos pesos son ${u}$ UF?", f"${pesos(uf * Q(str(u)))}$", "B") for u in [2, 15, 0.5, 120, 3000]]
it += [(f"Si $1$ UF $={pesos(uf)}$, ¿cuántas UF son ${pesos(p)}$?", f"${dec(Q(p, uf))}$ UF", "B") for p in [78000, 1950000, 390000]]
it += [(r"Un arriendo cuesta $12$ UF. Si la UF sube de $\$\,38{.}500$ a $\$\,39{.}270$, ¿cuánto aumenta el arriendo en pesos y en porcentaje?", r"$\$\,9{.}240$; $2\%$", "M"),
       (r"Un crédito hipotecario de $2{.}500$ UF, ¿cuántos pesos son si la UF vale $\$\,39{.}000$?", r"$\$\,97{.}500{.}000$", "B")]
b.seccion("Unidad de Fomento (UF)", "La UF se reajusta según la inflación.", it, cols=1, cols_sol=2)
it = [(r"Tienda A: $\$\,120{.}000$ con $25\%$ de descuento. Tienda B: $\$\,100{.}000$ con $10\%$. ¿Cuál conviene?", r"A: $90{.}000$; B: $90{.}000$. Da lo mismo.", "M"),
      (r"Un televisor: contado $\$\,400{.}000$ o $12$ cuotas de $\$\,38{.}000$. ¿Cuánto se paga de más en cuotas y qué porcentaje es?", r"$\$\,56{.}000$; $14\%$", "M"),
      (r"Banco X: $0{,}8\%$ mensual. Banco Y: $10\%$ anual. Para un ahorro, ¿cuál rinde más en un año (compuesto)?", r"X: $1{,}008^{12}-1\approx10{,}03\%$. Rinde un poco más X.", "A"),
      (r"Depósito a plazo: $\$\,2{.}000{.}000$ a $30$ días al $0{,}4\%$ mensual. ¿Ganancia?", r"$\$\,8{.}000$", "B"),
      (r"¿Conviene un crédito de $\$\,1{.}000{.}000$ en $12$ cuotas de $\$\,95{.}000$ o en $24$ cuotas de $\$\,52{.}000$? Compara el total pagado.", r"$1{.}140{.}000$ vs $1{.}248{.}000$: conviene el de $12$.", "M"),
      (r"Un celular cuesta $\$\,600{.}000$. Se ahorran $\$\,50{.}000$ mensuales con $0{,}5\%$ de interés mensual. ¿Alcanza en $12$ meses?", r"$50{.}000\cdot\dfrac{1{,}005^{12}-1}{0{,}005}\approx616{.}778$: sí.", "A")]
b.seccion("Toma de decisiones", "Compara y fundamenta.", it, cols=1, cols_sol=1)
vf = [(r"El interés compuesto siempre supera al simple a la misma tasa (para $t>1$).", "V"), (r"Una tasa de $1\%$ mensual equivale a $12\%$ anual compuesto.", r"F: $\approx12{,}68\%$"),
      (r"Si la inflación es mayor que el reajuste del sueldo, se pierde poder adquisitivo.", "V"), (r"La UF mantiene su valor en pesos constante.", r"F: se reajusta."),
      (r"Pagar en más cuotas siempre es más barato.", r"F: suele pagarse más interés."), (r"Duplicar el tiempo duplica el monto en interés compuesto.", "F")]
b.seccion("Verdadero o falso", "", [x + ("M",) for x in vf], cols=1, cols_sol=2)
it = [(r"\desafio Un capital al $r\%$ anual compuesto se triplica en $15$ años. ¿Cuál es $r$?", r"$3^{1/15}-1\approx7{,}6\%$", "A"),
      (r"\desafio ¿Qué es mejor para un ahorrante: $12\%$ anual capitalizable anualmente o $11{,}5\%$ capitalizable mensualmente?", r"$12\%$ vs $1{,}00958^{12}-1\approx12{,}13\%$: el segundo.", "A"),
      (r"\desafio Un auto se deprecia $15\%$ anual. ¿En cuántos años vale menos de la mitad?", r"$0{,}85^t<0{,}5\Rightarrow t>4{,}26$: $5$ años.", "A"),
      (r"\desafio Demuestra que con interés compuesto el monto crece en progresión geométrica.", r"$M_{t+1}=M_t(1+r)$: razón constante.", "A")]
b.seccion("Desafíos", "", it, cols=1, cols_sol=1)
PX.extra_4m(b); B150.c150_4m_financiera(b); b.guardar("banco_4m_financiera")

# Ficha: ver fichas_*.py (versión ampliada v3).
