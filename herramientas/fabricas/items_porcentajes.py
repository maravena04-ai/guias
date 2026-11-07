"""Bancos de ítems: porcentajes (7°), variación porcentual (8°) y matemática financiera (4° medio)."""
from fractions import Fraction as Q
from math import log
from mp import fr
from items import BancoItems


def m(x):
    return f"${fr(Q(x))}$"


# =================================================================== 7° porcentajes
REP, PFD, REF, CM, PC, PP, QP, CT, MM, COMP, GC, AD, PR = (
    "Representación de porcentajes", "Porcentaje, fracción y decimal", "Porcentajes de referencia", "Cálculo mental de porcentajes", "Porcentaje de una cantidad",
    "Porcentajes y proporciones", "¿Qué porcentaje es?", "Cálculo del total", r"Porcentajes mayores que $100\%$ y menores que $1\%$", "Comparación de porcentajes",
    "Porcentajes en gráficos circulares", "Aumentos y descuentos sencillos", "Resolución de problemas")
B = BancoItems(r"7.\textsuperscript{o} básico", "7B", "Porcentajes", "Porcentajes", "OA 4", "7B-PORC", semilla=51)
S = B.s
S(REP, "B", r"En una cuadrícula de $100$ cuadrados se pintan $35$. ¿Qué porcentaje queda sin pintar?", r"$65\%$", r"$35\%$", "calcula la parte pintada",
  r"$0{,}65\%$", "escribe el decimal y le agrega el símbolo $\\%$", r"$135\%$", "suma $100+35$")
S(PFD, "B", r"$\dfrac{3}{4}$ expresado como porcentaje es:", r"$75\%$", r"$34\%$", "escribe las cifras de la fracción", r"$0{,}75\%$", "olvida multiplicar por $100$", r"$7{,}5\%$", "multiplica por $10$")
S(PFD, "B", r"$0{,}08$ expresado como porcentaje es:", r"$8\%$", r"$0{,}8\%$", "multiplica por $10$", r"$80\%$", "multiplica por $1{.}000$", r"$0{,}08\%$", "olvida multiplicar por $100$")
S(PFD, "M", r"$12{,}5\%$ expresado como fracción irreductible es:", m(Q(1, 8)), m(Q(5, 4)), "escribe $\\frac{125}{100}$", m(Q(12, 5)), "usa las cifras como numerador y denominador",
  m(Q(1, 80)), "escribe $\\frac{12{,}5}{1{.}000}$")
S(REF, "B", r"El $50\%$ de $86$ es:", "$43$", "$50$", "da el porcentaje", "$36$", "resta $50$", "$172$", "calcula el doble")
S(REF, "M", r"El $25\%$ de $360$ es:", "$90$", r"$14{,}4$", "divide por $25$", "$335$", "resta $25$", "$180$", "calcula el $50\\%$")
S(CM, "M", r"El $15\%$ de $4{.}700$ es:", "$705$", "$470$", "calcula solo el $10\\%$", r"$70{,}5$", "corre mal la coma", r"$4{.}715$", "suma $15$")
S(PC, "B", r"El $20\%$ de $45$ es:", "$9$", "$900$", "multiplica sin dividir por $100$", "$25$", "resta $45-20$", r"$2{,}25$", "divide $45:20$")
S(PC, "M", r"El $35\%$ de $2{.}400$ es:", "$840$", r"$8{.}400$", "cuenta mal los ceros", r"$68{,}6$", "divide $2{.}400:35$", r"$2{.}365$", "resta $35$")
S(PP, "M", r"Si el $100\%$ de una cantidad es $80$, ¿cuánto es el $15\%$?", "$12$", r"$1{,}2$", "corre mal la coma", "$120$", "multiplica $15\\cdot8$", "$65$", "resta $80-15$")
S(QP, "B", r"¿Qué porcentaje es $12$ de $48$?", r"$25\%$", r"$400\%$", "divide el total por la parte", r"$4\%$", "divide el total por la parte y olvida el $100$", r"$36\%$", "resta $48-12$")
S(QP, "M", r"¿Qué porcentaje es $9$ de $15$?", r"$60\%$", r"$0{,}6\%$", "olvida multiplicar por $100$", r"$166{,}\overline{6}\%$", "divide el total por la parte", r"$9\%$", "da la parte como porcentaje")
S(CT, "M", r"El $30\%$ de un número es $45$. ¿Cuál es el número?", "$150$", r"$13{,}5$", "calcula el $30\\%$ de $45$", "$75$", "suma $30$", r"$1{,}5$", "divide $45:30$ y olvida el $100$")
S(CT, "A", r"Con un descuento del $25\%$ se pagaron $\$\,6{.}000$. ¿Cuál era el precio original?", r"$\$\,8{.}000$", r"$\$\,7{.}500$", "suma el $25\\%$ de $6{.}000$",
  r"$\$\,4{.}500$", "calcula el $75\\%$ de $6{.}000$", r"$\$\,1{.}500$", "calcula el descuento sobre lo pagado")
assert Q(6000) / Q(3, 4) == 8000
S(MM, "M", r"El $150\%$ de $40$ es:", "$60$", "$600$", "divide por $10$ en vez de $100$", "$6$", "corre mal la coma", "$190$", "suma $150+40$")
S(MM, "M", r"El $0{,}5\%$ de $2{.}000$ es:", "$10$", r"$1{.}000$", "calcula el $50\\%$", "$100$", "calcula el $5\\%$", "$1$", "calcula el $0{,}05\\%$")
S(COMP, "M", r"Un televisor cuesta $\$\,50{.}000$. ¿Qué oferta da el mayor descuento?", r"$30\%$ de descuento.", r"$\$\,12{.}000$ de descuento.", "es menor que $15{.}000$",
  r"$\dfrac{1}{4}$ de descuento.", "equivale a $12{.}500$", r"$20\%$ de descuento.", "equivale a $10{.}000$")
S(COMP, "A", r"En el curso A aprobaron $18$ de $24$ estudiantes y en el B, $21$ de $30$. ¿Qué curso tiene mayor porcentaje de aprobación?", r"El A, con $75\%$.",
  r"El B, porque $21>18$.", "compara cantidades y no porcentajes", "Ambos tienen el mismo.", "el B tiene $70\\%$", r"El A, con $18\%$.", "da la cantidad como porcentaje")
S(GC, "M", r"En un gráfico circular, un sector de $90^\circ$ representa:", r"el $25\%$.", r"el $90\%$.", "confunde grados con porcentaje", r"el $9\%$.", "divide los grados por $10$",
  r"el $50\%$.", "cree que $90^\\circ$ es la mitad")
S(GC, "A", r"En un gráfico circular, ¿qué ángulo corresponde al $15\%$?", r"$54^\circ$", r"$15^\circ$", "confunde porcentaje con grados", r"$24^\circ$", "divide $360:15$", r"$0{,}54^\circ$", "corre mal la coma")
S(AD, "B", r"Una polera cuesta $\$\,12{.}000$ y tiene $20\%$ de descuento. ¿Cuánto se paga?", r"$\$\,9{.}600$", r"$\$\,2{.}400$", "calcula solo el descuento",
  r"$\$\,11{.}980$", "resta $20$ pesos", r"$\$\,14{.}400$", "suma el descuento")
S(AD, "M", r"Un sueldo de $\$\,500{.}000$ sube un $8\%$. ¿Cuál es el nuevo sueldo?", r"$\$\,540{.}000$", r"$\$\,40{.}000$", "calcula solo el aumento",
  r"$\$\,508{.}000$", "calcula mal el $8\\%$ ($8{.}000$)", r"$\$\,900{.}000$", "calcula mal el $8\\%$ ($400{.}000$)")
S(PR, "M", r"En un curso de $40$ estudiantes, el $35\%$ practica fútbol y el $25\%$ básquetbol (nadie practica ambos). ¿Cuántos no practican ninguno?", "$16$",
  "$24$", "calcula los que sí practican", "$60$", "toma el porcentaje como cantidad de personas", "$40$", "da el total del curso")
S(PR, "A", r"Una familia gasta el $30\%$ de $\$\,900{.}000$ en arriendo y el $25\%$ de lo que queda en alimentación. ¿Cuánto gasta en alimentación?", r"$\$\,157{.}500$",
  r"$\$\,225{.}000$", "calcula el $25\\%$ del total y no de lo que queda", r"$\$\,270{.}000$", "calcula el arriendo", r"$\$\,495{.}000$", "suma los porcentajes ($55\\%$)")
assert 900000 * Q(7, 10) * Q(1, 4) == 157500
V = B.vf
V(PFD, "B", r"$50\%=\dfrac{1}{2}$", True, r"$\frac{50}{100}=\frac12$.")
V(PFD, "B", r"$5\%=0{,}5$", False, r"$5\%=\frac{5}{100}=0{,}05$.")
V(PC, "B", r"El $10\%$ de $350$ es $35$.", True, r"Se divide por $10$.")
V(MM, "M", r"Un porcentaje no puede ser mayor que $100\%$.", False, r"Por ejemplo, el $150\%$ de $40$ es $60$.")
V(PC, "M", r"El $20\%$ de $50$ es igual al $50\%$ de $20$.", True, r"Ambos valen $10$.")
V(QP, "M", r"Para saber qué porcentaje es $12$ de $48$, se calcula $\dfrac{48}{12}\cdot100$.", False, r"Es parte sobre total: $\frac{12}{48}\cdot100=25\%$.")
V(CT, "M", r"Si el $10\%$ de un número es $8$, el número es $0{,}8$.", False, r"El número es $10\cdot8=80$.")
V(REF, "B", r"El $25\%$ de una cantidad es su cuarta parte.", True, r"$25\%=\frac14$.")
V(GC, "M", r"En un gráfico circular, el $50\%$ corresponde a un ángulo de $180^\circ$.", True, r"La mitad de $360^\circ$.")
V(AD, "M", r"Un descuento del $20\%$ sobre $\$\,5{.}000$ deja el precio en $\$\,4{.}980$.", False, r"El descuento es $\$\,1{.}000$; el precio queda en $\$\,4{.}000$.")
V(COMP, "A", r"$\dfrac{3}{5}$ de los votos es más que el $55\%$ de los votos.", True, r"$\frac35=60\%$.")
V(PR, "A", r"Si el $150\%$ de un número es $60$, el número es $90$.", False, r"$60:1{,}5=40$; $90$ es el $150\%$ de $60$.")
B.pareados(PFD, "B", "Une cada porcentaje con su fracción irreductible.",
           [(r"$50\%$", m(Q(1, 2))), (r"$25\%$", m(Q(1, 4))), (r"$20\%$", m(Q(1, 5))), (r"$75\%$", m(Q(3, 4))), (r"$10\%$", m(Q(1, 10)))], [m(Q(1, 25)), m(Q(2, 5))])
B.pareados(PFD, "M", "Une cada porcentaje con su expresión decimal.",
           [(r"$7\%$", r"$0{,}07$"), (r"$70\%$", r"$0{,}7$"), (r"$0{,}7\%$", r"$0{,}007$"), (r"$125\%$", r"$1{,}25$"), (r"$12\%$", r"$0{,}12$")], ["$7$", "$12$"])
B.pareados(PC, "M", "Une cada cálculo con su resultado.",
           [(r"$10\%$ de $250$", "$25$"), (r"$25\%$ de $80$", "$20$"), (r"$150\%$ de $60$", "$90$"), (r"$1\%$ de $3{.}000$", "$30$"), (r"$75\%$ de $48$", "$36$")], [r"$2{,}5$", "$900$"])
# --- ampliación items_7b_porcentajes
S(REP, "M", r"En una cuadrícula de $50$ cuadrados se pintan $18$. ¿Qué porcentaje está pintado?", r"$36\%$", r"$18\%$", "cree que la cuadrícula tiene $100$ cuadrados", r"$32\%$", "resta $50-18$", r"$64\%$", "da el porcentaje sin pintar")
S(PFD, "M", r"$\dfrac{7}{20}$ expresado como porcentaje es:", r"$35\%$", r"$7\%$", "toma el numerador como porcentaje", r"$20\%$", "toma el denominador como porcentaje", r"$0{,}35\%$", "olvida multiplicar por $100$")
S(PFD, "A", r"$0{,}045$ expresado como porcentaje es:", r"$4{,}5\%$", r"$45\%$", "corre la coma tres lugares", r"$0{,}45\%$", "corre la coma un lugar", r"$0{,}045\%$", "olvida multiplicar por $100$")
S(REF, "M", r"El $10\%$ de $730$ es:", "$73$", r"$7{,}3$", "divide por $100$", "$730$", "olvida dividir", r"$7{.}300$", "multiplica por $10$")
S(CM, "B", r"El $5\%$ de $600$ es:", "$30$", "$300$", r"calcula el $50\%$", "$120$", "divide por $5$", "$3$", r"calcula el $0{,}5\%$")
S(CM, "A", r"El $35\%$ de $80$ se puede calcular como:", r"El $25\%$ más el $10\%$: $20+8$.", r"El $30\%$ más el $5\%$: $30+5$.", "suma los porcentajes como si fueran cantidades", r"$80-35$", "resta el porcentaje", r"$80:35$", "divide por el porcentaje")
S(PC, "A", r"El $12\%$ de $250$ es:", "$30$", "$3$", "divide por $1{.}000$", r"$20{,}8$", "divide $250:12$", "$300$", "olvida dividir por $10$")
S(PP, "B", r"Si $40$ es el $100\%$, ¿qué porcentaje es $10$?", r"$25\%$", r"$10\%$", "toma la cantidad como porcentaje", r"$40\%$", "toma el total como porcentaje", r"$4\%$", "divide $40:10$")
S(QP, "A", r"En un curso de $32$ estudiantes, $8$ usan lentes. ¿Qué porcentaje NO usa lentes?", r"$75\%$", r"$25\%$", "da el porcentaje que usa lentes", r"$24\%$", "resta $32-8$", r"$8\%$", "toma la cantidad como porcentaje")
S(CT, "M", r"Si el $20\%$ de los estudiantes de un colegio son $90$, ¿cuántos estudiantes hay?", "$450$", "$18$", r"calcula el $20\%$ de $90$", "$110$", "suma $90+20$", "$180$", "multiplica por $2$")
S(MM, "A", r"Una planta medía $40$ cm y ahora mide el $250\%$ de esa altura. ¿Cuánto mide?", "$100$ cm", "$250$ cm", "toma el porcentaje como medida", "$10$ cm", "divide por $4$", "$140$ cm", "suma $100$ a la medida")
S(COMP, "B", r"¿Qué es mayor?", r"El $50\%$ de $60$.", r"El $25\%$ de $100$.", "compara los porcentajes y no los resultados", r"El $10\%$ de $200$.", "compara las cantidades base", r"Son todos iguales.", "no calcula")
S(GC, "B", r"En un gráfico circular, el $25\%$ corresponde a un ángulo de:", r"$90^\circ$", r"$25^\circ$", "toma el porcentaje como grados", r"$45^\circ$", r"usa $180^\circ$ como total", r"$50^\circ$", "duplica el porcentaje")
S(AD, "A", r"Un libro cuesta $\$\,15{.}000$. Primero sube un $10\%$ y luego se vende con $10\%$ de descuento. ¿Cuál es el precio final?", r"$\$\,14{.}850$", r"$\$\,15{.}000$", "cree que los porcentajes se anulan", r"$\$\,16{.}500$", "olvida el descuento", r"$\$\,13{.}500$", "olvida el aumento")
assert 15000 * 1.1 * 0.9 == 14850
V(PFD, "M", r"$\dfrac{1}{5}=20\%$", True, r"$\frac15=\frac{20}{100}$.")
V(CM, "M", r"Para calcular el $1\%$ de una cantidad se divide por $100$.", True, r"$1\%=\frac{1}{100}$.")
V(GC, "A", r"En un gráfico circular, el $10\%$ corresponde a $10^\circ$.", False, r"$10\%$ de $360^\circ$ es $36^\circ$.")
V(AD, "M", r"Si una polera de $\$\,10{.}000$ tiene $15\%$ de descuento, se paga $\$\,8{.}500$.", True, r"$10{.}000\cdot0{,}85=8{.}500$.")
B.pareados(REF, "M", "Une cada porcentaje con la fracción de la cantidad que representa.",
           [(r"$50\%$", r"la mitad"), (r"$25\%$", r"la cuarta parte"), (r"$10\%$", r"la décima parte"), (r"$20\%$", r"la quinta parte"), (r"$75\%$", r"tres cuartos")], ["el doble", "la tercera parte"])
B.guardar("items_7b_porcentajes")

# =================================================================== 8° variación porcentual
FAC, AU, DIS, FP, VP, VI, IVA, VS, IS, IA, TG, PB = (
    "El porcentaje como factor", "Aumentos porcentuales", "Disminuciones porcentuales", "Del factor al porcentaje", "Variación porcentual entre dos valores",
    "Cálculo del valor inicial", "IVA", "Variaciones sucesivas", "Interés simple", "Interés anual del ahorro", "Variaciones en tablas y gráficos", "Resolución de problemas")
B = BancoItems(r"8.\textsuperscript{o} básico", "8B", "Variación porcentual", "Variación porcentual", "OA 5", "8B-VAR", semilla=52)
S = B.s
S(FAC, "B", r"Aumentar una cantidad en un $15\%$ equivale a multiplicarla por:", r"$1{,}15$", r"$0{,}15$", "multiplica solo por el porcentaje", "$15$", "olvida dividir por $100$",
  r"$0{,}85$", "usa el factor de disminución")
S(FAC, "B", r"Disminuir una cantidad en un $30\%$ equivale a multiplicarla por:", r"$0{,}7$", r"$0{,}3$", "multiplica solo por el porcentaje", r"$1{,}3$", "usa el factor de aumento",
  "$30$", "olvida dividir por $100$")
S(AU, "B", r"$\$\,12{.}000$ aumentado en un $10\%$ es:", r"$\$\,13{.}200$", r"$\$\,1{.}200$", "calcula solo el aumento", r"$\$\,12{.}010$", "suma $10$ pesos", r"$\$\,132{.}000$", "cuenta mal los ceros")
S(AU, "M", r"$\$\,25{.}000$ aumentado en un $8\%$ es:", r"$\$\,27{.}000$", r"$\$\,2{.}000$", "calcula solo el aumento", r"$\$\,25{.}008$", "suma $8$ pesos", r"$\$\,23{.}000$", "resta en vez de sumar")
S(DIS, "B", r"Un producto de $\$\,19{.}990$ tiene $30\%$ de descuento. ¿Cuánto se paga?", r"$\$\,13{.}993$", r"$\$\,5{.}997$", "calcula solo el descuento",
  r"$\$\,19{.}960$", "resta $30$ pesos", r"$\$\,25{.}987$", "suma el descuento")
assert 19990 * Q(7, 10) == 13993
S(DIS, "M", r"$\$\,150{.}000$ disminuido en un $12\%$ es:", r"$\$\,132{.}000$", r"$\$\,18{.}000$", "calcula solo la disminución", r"$\$\,168{.}000$", "suma en vez de restar",
  r"$\$\,149{.}988$", "resta $12$ pesos")
S(FP, "M", r"El factor $1{,}025$ corresponde a:", r"un aumento del $2{,}5\%$.", r"un aumento del $25\%$.", "lee $0{,}25$ en vez de $0{,}025$", r"un aumento del $102{,}5\%$.", "no resta el $100\\%$",
  r"una disminución del $2{,}5\%$.", "confunde el sentido de la variación")
S(FP, "M", r"El factor $0{,}95$ corresponde a:", r"una disminución del $5\%$.", r"una disminución del $95\%$.", "da el factor como porcentaje", r"un aumento del $5\%$.", "confunde el sentido de la variación",
  r"una disminución del $0{,}05\%$.", "olvida multiplicar por $100$")
S(VP, "B", r"La matrícula de un liceo pasó de $120$ a $150$ estudiantes. ¿Cuál fue la variación porcentual?", r"$+25\%$", r"$+30\%$", "toma la diferencia como porcentaje",
  r"$+20\%$", "divide por el valor final", r"$+125\%$", "no resta el $100\\%$")
S(VP, "M", r"El kilo de pan pasó de $\$\,1{.}600$ a $\$\,1{.}800$. ¿Cuál fue la variación porcentual?", r"$+12{,}5\%$", r"$+200\%$", "toma la diferencia como porcentaje",
  r"$+11{,}1\%$", "divide por el valor final", r"$+112{,}5\%$", "no resta el $100\\%$")
S(VP, "M", r"Un curso pasó de $150$ a $135$ estudiantes. ¿Cuál fue la variación porcentual?", r"$-10\%$", r"$-15\%$", "toma la diferencia como porcentaje",
  r"$-11{,}1\%$", "divide por el valor final", r"$+10\%$", "olvida que es una disminución")
S(VI, "M", r"Después de un aumento del $20\%$, un producto vale $\$\,36{.}000$. ¿Cuánto valía antes?", r"$\$\,30{.}000$", r"$\$\,28{.}800$", "resta el $20\\%$ del valor final",
  r"$\$\,43{.}200$", "aumenta otra vez un $20\\%$", r"$\$\,35{.}980$", "resta $20$ pesos")
S(VI, "A", r"Con un descuento del $25\%$ se pagan $\$\,45{.}000$. ¿Cuál era el precio original?", r"$\$\,60{.}000$", r"$\$\,56{.}250$", "suma el $25\\%$ del precio final",
  r"$\$\,33{.}750$", "descuenta otra vez un $25\\%$", r"$\$\,180{.}000$", "divide por $0{,}25$ en vez de $0{,}75$")
S(IVA, "B", r"Un producto tiene un precio neto de $\$\,10{.}000$. ¿Cuánto cuesta con IVA ($19\%$)?", r"$\$\,11{.}900$", r"$\$\,1{.}900$", "calcula solo el IVA",
  r"$\$\,10{.}019$", "suma $19$ pesos", r"$\$\,8{.}100$", "resta el IVA")
S(IVA, "M", r"¿Cuánto es el IVA ($19\%$) de un producto con precio neto de $\$\,50{.}000$?", r"$\$\,9{.}500$", r"$\$\,59{.}500$", "da el precio con IVA", r"$\$\,950$", "cuenta mal los ceros",
  r"$\$\,40{.}500$", "resta el IVA al neto")
S(IVA, "A", r"Un producto cuesta $\$\,23{.}800$ con IVA incluido. ¿Cuál es su precio neto?", r"$\$\,20{.}000$", r"$\$\,19{.}278$", "resta el $19\\%$ del precio con IVA",
  r"$\$\,4{.}522$", "calcula el $19\\%$ del precio con IVA", r"$\$\,28{.}322$", "suma el IVA otra vez")
assert Q(23800) / Q(119, 100) == 20000 and 23800 * Q(81, 100) == 19278
S(VS, "M", r"Un precio de $\$\,1{.}000$ sube un $10\%$ y luego baja un $10\%$. ¿Cuál es el precio final?", r"$\$\,990$", r"$\$\,1{.}000$", "cree que las variaciones se compensan",
  r"$\$\,900$", "aplica solo la bajada", r"$\$\,1{.}100$", "aplica solo la subida")
S(VS, "A", r"Dos aumentos sucesivos del $20\%$ equivalen a un aumento de:", r"$44\%$", r"$40\%$", "suma los porcentajes", r"$4\%$", "multiplica los porcentajes", r"$144\%$", "no resta el $100\\%$")
S(IS, "M", r"¿Cuánto interés generan $\$\,200{.}000$ al $5\%$ anual simple durante $3$ años?", r"$\$\,30{.}000$", r"$\$\,10{.}000$", "calcula un solo año",
  r"$\$\,230{.}000$", "da el monto final", r"$\$\,31{.}525$", "calcula interés compuesto")
S(IS, "A", r"Un capital de $\$\,400{.}000$ generó $\$\,48{.}000$ de interés simple en $2$ años. ¿Cuál es la tasa anual?", r"$6\%$", r"$12\%$", "no divide por los años",
  r"$3\%$", "divide dos veces por $2$", r"$8{,}3\%$", "divide el capital por el interés")
S(IA, "M", r"Se ahorran $\$\,100{.}000$ al $10\%$ anual y los intereses se dejan en la cuenta. ¿Cuánto hay a los $2$ años?", r"$\$\,121{.}000$", r"$\$\,120{.}000$", "calcula interés simple",
  r"$\$\,110{.}000$", "calcula un solo año", r"$\$\,144{.}000$", "usa un factor de $1{,}2$")
S(TG, "M", r"Un precio pasó de $\$\,2{.}000$ a $\$\,3{.}000$ en un año y de $\$\,3{.}000$ a $\$\,4{.}000$ al año siguiente. ¿En qué año fue mayor la variación porcentual?",
  r"En el primero: $50\%$ contra $33{,}3\%$.", "Fue igual: subió $\\$\\,1{.}000$ cada año.", "compara diferencias y no porcentajes",
  "En el segundo, porque el precio es mayor.", "un precio mayor no implica mayor variación", "No se puede saber.", "basta calcular ambas variaciones")
S(PB, "M", r"La bencina bajó de $\$\,1{.}300$ a $\$\,1{.}235$ el litro. ¿Cuál fue la variación porcentual?", r"$-5\%$", r"$-65\%$", "toma la diferencia como porcentaje",
  r"$-5{,}3\%$", "divide por el valor final", r"$+5\%$", "olvida que es una disminución")
S(PB, "A", r"Un producto sube un $25\%$ y luego se ofrece con $20\%$ de descuento. Comparado con el precio inicial, el precio final es:", "igual.",
  r"$5\%$ más caro.", "resta los porcentajes", r"$5\%$ más barato.", "resta los porcentajes en el orden contrario", r"$45\%$ más barato.", "suma los porcentajes")
assert Q(125, 100) * Q(80, 100) == 1
V = B.vf
V(FAC, "B", r"Aumentar en un $20\%$ es multiplicar por $1{,}2$.", True, r"$100\%+20\%=120\%=1{,}2$.")
V(FAC, "B", r"Disminuir en un $20\%$ es multiplicar por $0{,}2$.", False, r"Se multiplica por $0{,}8$.")
V(AU, "M", r"Si un precio sube un $50\%$ y luego baja un $50\%$, vuelve a su valor inicial.", False, r"$1{,}5\cdot0{,}5=0{,}75$: queda en el $75\%$.")
V(VP, "M", r"La variación de $80$ a $100$ es de $+25\%$.", True, r"$\frac{20}{80}=25\%$.")
V(VP, "M", r"La variación de $100$ a $80$ es de $-25\%$.", False, r"$\frac{-20}{100}=-20\%$.")
V(VI, "M", r"Si después de un aumento del $10\%$ algo vale $110$, antes valía $100$.", True, r"$110:1{,}1=100$.")
V(IVA, "B", r"En Chile, el IVA es del $19\%$.", True, r"Se aplica sobre el precio neto.")
V(IVA, "M", r"Si un precio con IVA es $\$\,11{.}900$, el neto se obtiene restando el $19\%$ de $\$\,11{.}900$.", False, r"Se divide por $1{,}19$: el neto es $\$\,10{.}000$.")
V(VS, "A", r"Dos descuentos sucesivos del $10\%$ equivalen a un descuento del $20\%$.", False, r"$0{,}9\cdot0{,}9=0{,}81$: equivalen a un $19\%$.")
V(IS, "M", r"En interés simple, el interés que se gana es el mismo cada año.", True, r"Se calcula siempre sobre el capital inicial.")
V(IA, "A", r"Si los intereses se dejan en la cuenta, se gana más que con interés simple a la misma tasa, después de más de un año.", True, r"Los intereses también generan intereses.")
V(FP, "M", r"Un factor $0{,}6$ corresponde a una disminución del $60\%$.", False, r"Corresponde a una disminución del $40\%$.")
B.pareados(FAC, "B", "Une cada variación con su factor.",
           [(r"$+5\%$", r"$1{,}05$"), (r"$-5\%$", r"$0{,}95$"), (r"$+50\%$", r"$1{,}5$"), (r"$-50\%$", r"$0{,}5$"), (r"$+100\%$", "$2$")], [r"$0{,}05$", r"$1{,}005$"])
B.pareados(VP, "M", "Une cada cambio con su variación porcentual.",
           [(r"De $40$ a $50$", r"$+25\%$"), (r"De $50$ a $40$", r"$-20\%$"), (r"De $200$ a $230$", r"$+15\%$"), (r"De $80$ a $60$", r"$-25\%$"), (r"De $10$ a $30$", r"$+200\%$")],
           [r"$+20\%$", r"$-15\%$"])
B.pareados(VI, "M", "Une cada situación con su resultado.",
           [(r"Neto $\$\,10{.}000$ más IVA", r"$\$\,11{.}900$"), (r"IVA de un neto de $\$\,20{.}000$", r"$\$\,3{.}800$"), (r"$\$\,50{.}000$ con $20\%$ de descuento", r"$\$\,40{.}000$"),
            (r"$\$\,30{.}000$ con un aumento del $10\%$", r"$\$\,33{.}000$"), (r"Valor inicial si tras un alza del $25\%$ vale $\$\,62{.}500$", r"$\$\,50{.}000$")],
           [r"$\$\,8{.}100$", r"$\$\,37{.}500$"])
# --- ampliación items_8b_variacion_porcentual
S(FAC, "M", r"Multiplicar una cantidad por $1{,}08$ equivale a:", r"aumentarla en un $8\%$.", r"aumentarla en un $108\%$.", "toma el factor como porcentaje de aumento", r"aumentarla en un $0{,}8\%$.", "lee mal el decimal", r"disminuirla en un $8\%$.", "confunde aumento con disminución")
S(AU, "A", r"Un arriendo de $\$\,450{.}000$ se reajusta en un $3{,}5\%$. ¿Cuál es el nuevo arriendo?", r"$\$\,465{.}750$", r"$\$\,453{.}500$", "suma $3{.}500$", r"$\$\,607{.}500$", "multiplica por $1{,}35$", r"$\$\,15{.}750$", "da solo el aumento")
assert round(450000 * 1.035) == 465750
S(DIS, "A", r"Un notebook de $\$\,640{.}000$ tiene un descuento del $15\%$ y luego otro del $5\%$ sobre el nuevo precio. ¿Cuánto se paga?", r"$\$\,516{.}800$", r"$\$\,512{.}000$", r"suma los descuentos ($20\%$)", r"$\$\,544{.}000$", "aplica solo el primer descuento", r"$\$\,123{.}200$", "da solo el descuento total")
assert round(640000 * 0.85 * 0.95) == 516800
S(FP, "B", r"El factor $1{,}3$ corresponde a:", r"un aumento del $30\%$.", r"un aumento del $3\%$.", "lee el decimal como unidades", r"un aumento del $130\%$.", "toma el factor como porcentaje", r"una disminución del $30\%$.", "confunde aumento con disminución")
S(VP, "A", r"Una acción pasó de $\$\,2{.}500$ a $\$\,2{.}000$. ¿Cuál fue la variación porcentual?", r"$-20\%$", r"$-25\%$", "divide por el valor final", r"$-500\%$", "da la diferencia como porcentaje", r"$20\%$", "olvida el signo")
S(VI, "B", r"Después de un aumento del $50\%$, un producto vale $\$\,9{.}000$. ¿Cuánto valía antes?", r"$\$\,6{.}000$", r"$\$\,4{.}500$", r"resta el $50\%$ del precio final", r"$\$\,13{.}500$", "aplica el aumento al precio final", r"$\$\,18{.}000$", "multiplica por $2$")
S(IVA, "A", r"Un producto con IVA cuesta $\$\,5{.}950$. ¿Cuánto IVA se pagó?", r"$\$\,950$", r"$\$\,1{.}130{,}5$", r"calcula el $19\%$ del precio con IVA", r"$\$\,5{.}000$", "da el precio neto", r"$\$\,4{.}819{,}5$", r"resta el $19\%$ del precio con IVA")
assert 5950 / 1.19 == 5000
S(VS, "B", r"Un precio sube un $10\%$ y luego otro $10\%$. El factor total es:", r"$1{,}21$", r"$1{,}2$", "suma los porcentajes", r"$1{,}01$", "multiplica $0{,}1\\cdot0{,}1$ y suma $1$", r"$2{,}2$", "suma los factores")
S(VS, "M", r"Un precio baja un $20\%$ y luego sube un $20\%$. Respecto del precio inicial, el precio final:", r"es un $4\%$ menor.", "es igual.", "cree que los porcentajes se anulan", r"es un $4\%$ mayor.", "invierte el resultado", r"es un $40\%$ mayor.", "suma los porcentajes")
S(IS, "B", r"¿Cuánto interés simple generan $\$\,50{.}000$ al $4\%$ anual durante $2$ años?", r"$\$\,4{.}000$", r"$\$\,2{.}000$", "calcula un solo año", r"$\$\,54{.}000$", "da el monto final", r"$\$\,400$", "divide por $1{.}000$ en vez de $100$")
S(IA, "A", r"Se ahorran $\$\,200{.}000$ al $5\%$ anual y los intereses se dejan en la cuenta. ¿Cuánto hay después de $2$ años?", r"$\$\,220{.}500$", r"$\$\,220{.}000$", "calcula interés simple", r"$\$\,210{.}000$", "considera un solo año", r"$\$\,20{.}500$", "da solo el interés")
assert round(200000 * 1.05**2) == 220500
S(TG, "B", r"Las ventas fueron $200$ en enero y $250$ en febrero. ¿Cuál fue la variación porcentual?", r"$+25\%$", r"$+20\%$", "divide por el valor final", r"$+50\%$", "toma la diferencia como porcentaje", r"$+125\%$", "da el porcentaje del valor final")
S(PB, "M", r"Una tienda sube sus precios un $20\%$ y luego anuncia un $20\%$ de descuento. Un artículo costaba $\$\,10{.}000$. ¿Cuánto cuesta ahora?", r"$\$\,9{.}600$", r"$\$\,10{.}000$", "cree que los porcentajes se anulan", r"$\$\,12{.}000$", "olvida el descuento", r"$\$\,8{.}000$", "olvida el aumento")
S(PB, "A", r"La población de un pueblo aumentó un $10\%$ y quedó en $5{.}500$ habitantes. ¿Cuántos habitantes más hay?", "$500$", "$550$", r"calcula el $10\%$ de la población final", r"$5{.}000$", "da la población inicial", r"$6{.}050$", "aplica el aumento a la población final")
V(FAC, "M", r"Multiplicar por $0{,}85$ equivale a disminuir en un $15\%$.", True, r"$1-0{,}85=0{,}15$.")
V(VS, "M", r"Un aumento del $10\%$ seguido de otro del $20\%$ equivale a un aumento del $32\%$.", True, r"$1{,}1\cdot1{,}2=1{,}32$.")
V(VI, "A", r"Para obtener el precio antes de un aumento del $25\%$ se resta el $25\%$ del precio final.", False, r"Se divide por $1{,}25$: restar el $25\%$ del precio final da un valor menor.")
V(IS, "M", r"$\$\,100{.}000$ al $3\%$ anual simple generan $\$\,9{.}000$ de interés en $3$ años.", True, r"$100{.}000\cdot0{,}03\cdot3=9{.}000$.")
B.pareados(VS, "A", "Une cada par de variaciones sucesivas con su variación total.",
           [(r"$+10\%$ y $+10\%$", r"$+21\%$"), (r"$+20\%$ y $-20\%$", r"$-4\%$"), (r"$-10\%$ y $-10\%$", r"$-19\%$"), (r"$+50\%$ y $-50\%$", r"$-25\%$"), (r"$+25\%$ y $-20\%$", r"$0\%$")], [r"$+20\%$", r"$-20\%$"])
B.guardar("items_8b_variacion_porcentual")

# =================================================================== 4° medio matemática financiera
PFV, ISM, IC, ISC, PCA, TE, TTL, VPR, AP, CCF, CTC, INF, IE, PRF = (
    "Porcentajes y factores de variación", "Interés simple", "Interés compuesto", "Interés simple y compuesto", "Períodos de capitalización",
    "Tasas equivalentes y tasa efectiva anual", "Tiempo y tasa con logaritmos", "Valor presente", "Ahorro periódico", "Créditos en cuotas fijas",
    "Costo total y comparación de créditos", "Inflación, IPC y UF", "Índices económicos", "Resolución de problemas")
B = BancoItems(r"4.\textsuperscript{o} medio", "4M", "Matemática financiera", "Matemática financiera", "OA 1", "4M-FIN", semilla=54)
S = B.s
S(PFV, "B", r"El factor total de tres disminuciones sucesivas del $10\%$ es:", r"$0{,}729$", r"$0{,}7$", "suma las variaciones", r"$0{,}3$", "da el porcentaje total como factor",
  r"$0{,}9$", "aplica una sola disminución")
S(PFV, "M", r"El factor total de un alza del $19\%$ seguida de un descuento del $10\%$ es:", r"$1{,}071$", r"$1{,}09$", "suma las variaciones", r"$1{,}19$", "ignora el descuento",
  r"$0{,}81$", "resta los factores")
assert Q("1.19") * Q("0.9") == Q("1.071")
S(ISM, "B", r"¿Cuánto interés simple generan $\$\,1{.}500{.}000$ al $0{,}8\%$ mensual durante $10$ meses?", r"$\$\,120{.}000$", r"$\$\,12{.}000$", "calcula un solo mes",
  r"$\$\,1{.}620{.}000$", "da el monto final", r"$\$\,1{.}200{.}000$", "usa $8\\%$ mensual")
S(ISM, "M", r"Con interés simple del $5\%$ anual, un capital llega a $\$\,575{.}000$ en $3$ años. ¿Cuál era el capital?", r"$\$\,500{.}000$", r"$\$\,488{.}750$", "resta el $15\\%$ del monto",
  r"$\$\,546{.}250$", "resta el $5\\%$ del monto", r"$\$\,661{.}250$", "suma el $15\\%$ al monto")
S(IC, "B", r"$\$\,1{.}000{.}000$ al $5\%$ anual compuesto durante $2$ años se convierten en:", r"$\$\,1{.}102{.}500$", r"$\$\,1{.}100{.}000$", "calcula interés simple",
  r"$\$\,1{.}050{.}000$", "calcula un solo año", r"$\$\,102{.}500$", "da solo los intereses")
S(IC, "M", r"$\$\,500{.}000$ al $2\%$ mensual compuesto durante $12$ meses se convierten aproximadamente en:", r"$\$\,634{.}121$", r"$\$\,620{.}000$", "calcula interés simple",
  r"$\$\,510{.}000$", "calcula un solo mes", r"$\$\,4{.}458{.}050$", "usa el factor $1{,}2$ en vez de $1{,}02$")
assert round(500000 * 1.02**12) == 634121 and round(500000 * 1.2**12) == 4458050
S(ISC, "M", r"A igual capital, tasa y plazo (de más de un período), el interés compuesto da:", "un monto mayor que el simple.", "el mismo monto que el simple.", "los intereses compuestos generan intereses",
  "un monto menor que el simple.", "confunde los modelos", "un resultado que depende solo del capital.", "también dependen de la tasa y del plazo")
S(PCA, "M", r"Una tasa del $12\%$ anual capitalizable mensualmente corresponde a una tasa mensual de:", r"$1\%$", r"$12\%$", "no divide por los meses", r"$0{,}12\%$", "divide por $100$",
  r"$144\%$", "multiplica por $12$")
S(PCA, "A", r"$\$\,1{.}000{.}000$ al $12\%$ anual capitalizable mensualmente durante $1$ año se convierten en:", r"$\$\,1{.}126{.}825$", r"$\$\,1{.}120{.}000$", "capitaliza una sola vez al año",
  r"$\$\,1{.}010{.}000$", "calcula un solo mes", r"$\$\,3{.}895{.}976$", "usa $12\\%$ mensual")
assert round(1e6 * 1.01**12) == 1126825 and round(1e6 * 1.12**12) == 3895976
S(TE, "A", r"Una tasa del $1{,}5\%$ mensual equivale a una tasa efectiva anual de aproximadamente:", r"$19{,}56\%$", r"$18\%$", "multiplica por $12$", r"$1{,}5\%$", "no convierte la tasa",
  r"$0{,}125\%$", "divide por $12$")
assert abs((1.015**12 - 1) * 100 - 19.56) < 0.01
S(TTL, "A", r"Al $6\%$ anual compuesto, ¿en cuántos años se duplica un capital?", r"$\approx11{,}9$", r"$\approx16{,}7$", "usa interés simple ($100:6$)", r"$\approx33{,}3$", "divide $2:0{,}06$",
  "$2$", "confunde el factor con el tiempo")
assert abs(log(2) / log(1.06) - 11.9) < 0.01
S(VPR, "M", r"¿Cuál es el valor presente de $\$\,1{.}102{.}500$ que se recibirán en $2$ años, con una tasa del $5\%$ anual compuesto?", r"$\$\,1{.}000{.}000$",
  r"$\$\,992{.}250$", "descuenta un $10\\%$ simple", r"$\$\,1{.}050{.}000$", "descuenta un solo año", r"$\$\,1{.}215{.}506$", "capitaliza en vez de descontar")
S(VPR, "A", r"¿Qué conviene más: $\$\,800{.}000$ hoy o $\$\,900{.}000$ en $3$ años, si la tasa es del $5\%$ anual compuesto?", r"Hoy: el valor presente de $\$\,900{.}000$ es $\approx\$\,777{.}454$.",
  r"En $3$ años, porque $900{.}000>800{.}000$.", "compara montos de fechas distintas sin descontar", "Da lo mismo.", "los valores presentes son distintos",
  r"En $3$ años: su valor es $\approx\$\,1{.}041{.}863$.", "capitaliza en vez de descontar")
assert round(900000 / 1.05**3) == 777454
S(AP, "M", r"Se depositan $\$\,100{.}000$ al final de cada año durante $3$ años al $10\%$ anual compuesto. ¿Cuánto se acumula?", r"$\$\,331{.}000$", r"$\$\,300{.}000$", "ignora los intereses",
  r"$\$\,330{.}000$", "calcula intereses simples", r"$\$\,364{.}100$", "deposita al inicio de cada año")
S(AP, "A", r"¿Cuánto hay que depositar al final de cada mes para reunir $\$\,1{.}000{.}000$ en $10$ meses al $1\%$ mensual?", r"$\approx\$\,95{.}582$", r"$\$\,100{.}000$", "ignora los intereses",
  r"$\$\,90{.}000$", "descuenta un $10\\%$ simple", r"$\approx\$\,104{.}622$", "suma los intereses en vez de descontarlos")
assert round(1e6 * 0.01 / (1.01**10 - 1)) == 95582
S(CCF, "M", r"Un crédito de $\$\,600{.}000$ se paga en $12$ cuotas de $\$\,57{.}000$. ¿Cuánto se paga en intereses?", r"$\$\,84{.}000$", r"$\$\,684{.}000$", "da el costo total",
  r"$\$\,7{.}000$", "calcula la diferencia en una sola cuota", r"$\$\,50{.}000$", "divide el crédito por $12$")
S(CCF, "A", r"¿Cuál es la cuota fija de un crédito de $\$\,1{.}000{.}000$ al $2\%$ mensual en $12$ cuotas?", r"$\approx\$\,94{.}560$", r"$\approx\$\,83{.}333$", "ignora los intereses",
  r"$\approx\$\,103{.}333$", "calcula intereses simples", r"$\$\,20{.}000$", "da solo el interés del primer mes")
assert round(1e6 * 0.02 / (1 - 1.02**-12)) == 94560
S(CTC, "M", r"¿Qué crédito es más caro: uno con CAE del $19\%$ o uno con tasa del $1{,}6\%$ mensual sin otros gastos?", r"El de $1{,}6\%$ mensual: equivale a $\approx20{,}98\%$ anual.",
  r"El de CAE $19\%$, porque $19>1{,}6$.", "compara tasas de distinto período", r"Son iguales, porque $1{,}6\cdot12\approx19$.", "multiplica por $12$ sin capitalizar",
  "No se pueden comparar.", "se comparan con la tasa anual equivalente")
S(CTC, "M", r"Oferta A: $12$ cuotas de $\$\,95{.}000$. Oferta B: $24$ cuotas de $\$\,52{.}000$. ¿Cuál cuesta menos en total?", r"La A, por $\$\,108{.}000$.",
  "La B, porque su cuota es menor.", "compara cuotas y no el costo total", r"La B, por $\$\,43{.}000$.", "compara la diferencia de cuotas", "Cuestan lo mismo.", "cuestan $1{.}140{.}000$ y $1{.}248{.}000$")
S(INF, "B", r"El IPC pasó de $105$ a $109{,}2$. ¿Cuál fue la inflación del período?", r"$4\%$", r"$4{,}2\%$", "resta los índices", r"$3{,}85\%$", "divide por el índice final", r"$104\%$", "no resta el $100\\%$")
S(INF, "M", r"Un ahorro rinde un $6\%$ anual y la inflación es del $4\%$. ¿Cuál es la rentabilidad real aproximada?", r"$1{,}92\%$", r"$2\%$", "resta las tasas",
  r"$10\%$", "suma las tasas", r"$1{,}5\%$", "divide las tasas")
S(INF, "A", r"Un sueldo sube de $\$\,800{.}000$ a $\$\,880{.}000$ y el IPC pasa de $110$ a $118{,}8$. ¿Qué ocurrió con el poder adquisitivo?", r"Aumentó cerca de un $1{,}85\%$.",
  "Disminuyó.", "el sueldo subió $10\\%$ y los precios $8\\%$", r"Aumentó un $2\%$.", "resta los porcentajes", r"Aumentó un $10\%$.", "ignora la inflación")
S(IE, "M", r"Si $1$ UF $=\$\,39{.}000$, ¿cuánto es un arriendo de $15$ UF?", r"$\$\,585{.}000$", r"$\$\,2{.}600$", "divide en vez de multiplicar", r"$\$\,39{.}015$", "suma",
  r"$\$\,58{.}500$", "cuenta mal los ceros")
S(PRF, "A", r"¿Qué ahorro conviene durante $1$ año: $0{,}4\%$ mensual compuesto o $5\%$ anual?", r"El de $5\%$ anual: $0{,}4\%$ mensual equivale a $\approx4{,}91\%$ anual.",
  r"El de $0{,}4\%$ mensual, porque se capitaliza cada mes.", "no compara tasas equivalentes", r"Son equivalentes, porque $0{,}4\cdot12\approx5$.", "multiplica por $12$ y redondea",
  r"El de $0{,}4\%$ mensual: equivale a $\approx6{,}2\%$ anual.", "calcula mal la tasa equivalente")
assert abs((1.004**12 - 1) * 100 - 4.91) < 0.01
V = B.vf
V(PFV, "B", r"Un descuento del $15\%$ equivale a multiplicar por $0{,}85$.", True, r"$100\%-15\%=85\%$.")
V(ISM, "B", r"En interés simple, los intereses generan intereses.", False, r"Eso ocurre en el interés compuesto.")
V(IC, "M", r"Con interés compuesto, el monto crece en forma exponencial.", True, r"$M=C(1+i)^n$.")
V(PCA, "M", r"Un $12\%$ anual capitalizable mensualmente equivale exactamente a un $12\%$ efectivo anual.", False, r"Equivale a $1{,}01^{12}-1\approx12{,}68\%$.")
V(TE, "M", r"Una tasa del $1\%$ mensual equivale a una tasa efectiva anual del $12\%$.", False, r"Equivale a $\approx12{,}68\%$.")
V(TTL, "A", r"Al $7\%$ anual compuesto, un capital se duplica en unos $10$ años.", True, r"$\frac{\log2}{\log1{,}07}\approx10{,}2$.")
V(VPR, "M", r"Si la tasa es positiva, el valor presente de un pago futuro es menor que el pago.", True, r"Se divide por $(1+i)^n>1$.")
V(AP, "M", r"Ahorrar $\$\,50{.}000$ mensuales durante $10$ meses sin intereses da $\$\,500{.}000$.", True, r"$10\cdot50{.}000$.")
V(CCF, "M", r"El costo total de un crédito es la cuota por el número de cuotas, más los gastos.", True, r"Por eso se compara el costo total y no la cuota.")
V(CTC, "A", r"Un crédito con una cuota más baja siempre es más barato.", False, r"Puede tener más cuotas y un costo total mayor.")
V(INF, "M", r"Si la inflación es mayor que la tasa de un ahorro, la rentabilidad real es negativa.", True, r"El dinero ahorrado pierde poder adquisitivo.")
V(IE, "B", r"La UF es una unidad que se reajusta según la inflación.", True, r"Se reajusta según el IPC.")
B.pareados(PFV, "B", "Une cada variación con su factor.",
           [(r"$+19\%$", r"$1{,}19$"), (r"$-25\%$", r"$0{,}75$"), (r"$+2{,}5\%$", r"$1{,}025$"), (r"$-8\%$", r"$0{,}92$"), (r"$+100\%$", "$2$")], [r"$0{,}19$", r"$1{,}25$"])
B.pareados(ISC, "M", "Une cada concepto con su descripción.",
           [("Interés simple", "Se calcula siempre sobre el capital inicial."), ("Interés compuesto", "Los intereses se suman al capital y generan intereses."),
            ("Valor presente", "Lo que vale hoy un monto que se recibirá en el futuro."), ("CAE", "Costo anual equivalente de un crédito, con todos sus gastos."),
            ("Inflación", "Alza sostenida del nivel general de precios."), ("UF", "Unidad de cuenta que se reajusta según el IPC.")], ["Tasa que no cambia nunca."])
B.pareados(PCA, "M", "Une cada tasa con su tasa efectiva anual aproximada.",
           [(r"$1\%$ mensual", r"$12{,}68\%$"), (r"$2\%$ mensual", r"$26{,}82\%$"), (r"$6\%$ semestral", r"$12{,}36\%$"), (r"$3\%$ trimestral", r"$12{,}55\%$"), (r"$10\%$ anual", r"$10\%$")],
           [r"$12\%$", r"$24\%$"])
for t, n, r in [(0.01, 12, 12.68), (0.02, 12, 26.82), (0.06, 2, 12.36), (0.03, 4, 12.55)]:
    assert abs(((1 + t) ** n - 1) * 100 - r) < 0.01
# --- ampliación items_4m_financiera
S(PFV, "M", r"Un precio sube un $5\%$ durante $3$ años seguidos. El factor total es:", r"$1{,}05^3$", r"$1{,}15$", "suma los porcentajes", r"$3\cdot1{,}05$", "multiplica el factor por el número de años", r"$1{,}5^3$", "lee $5\\%$ como $0{,}5$")
S(PFV, "A", r"¿Qué variación compensa una baja del $20\%$ para volver al valor inicial?", r"Un alza del $25\%$.", r"Un alza del $20\%$.", "cree que los porcentajes se anulan", r"Un alza del $80\%$.", "calcula $100-20$", r"Un alza del $120\%$.", "suma $100+20$")
assert abs(0.8 * 1.25 - 1) < 1e-12
S(ISM, "A", r"¿A qué tasa anual de interés simple un capital se duplica en $8$ años?", r"$12{,}5\%$", r"$8\%$", "toma los años como tasa", r"$25\%$", "divide $200$ por $8$", r"$9{,}05\%$", "usa la fórmula del interés compuesto")
S(IC, "A", r"¿Cuál es la tasa anual compuesta si $\$\,100{.}000$ se convierten en $\$\,121{.}000$ en $2$ años?", r"$10\%$", r"$10{,}5\%$", "divide el interés total por $2$ (interés simple)", r"$21\%$", "da la variación total", r"$1{,}1\%$", "confunde el factor $1{,}1$ con la tasa")
assert abs(1.1**2 - 1.21) < 1e-12
S(ISC, "A", r"$\$\,1{.}000{.}000$ al $10\%$ anual durante $3$ años. ¿Cuánto más se gana con interés compuesto que con simple?", r"$\$\,31{.}000$", r"$\$\,0$", "cree que dan lo mismo", r"$\$\,331{.}000$", "da el interés compuesto", r"$\$\,300{.}000$", "da el interés simple")
assert round(1e6 * 1.1**3) - 1e6 - 300000 == 31000
S(PCA, "B", r"Una tasa del $6\%$ anual capitalizable trimestralmente equivale a una tasa trimestral de:", r"$1{,}5\%$", r"$6\%$", "usa la tasa anual", r"$2\%$", "divide por $3$", r"$0{,}5\%$", "divide por $12$")
S(TE, "M", r"Una tasa del $2\%$ mensual compuesto equivale a una tasa efectiva anual:", r"mayor que $24\%$.", r"igual a $24\%$.", "multiplica por $12$ (interés simple)", r"menor que $24\%$.", "cree que la capitalización disminuye la tasa", r"igual a $2\%$.", "no convierte la tasa")
S(TTL, "M", r"Para saber en cuántos años $n$ un capital al $8\%$ anual compuesto se triplica, se resuelve:", r"$1{,}08^n=3$", r"$1{,}08\cdot n=3$", "usa el modelo lineal", r"$0{,}08^n=3$", "olvida sumar $1$ a la tasa", r"$1{,}8^n=3$", "lee $8\\%$ como $0{,}8$")
S(VPR, "B", r"El valor presente de $\$\,1{.}100{.}000$ que se recibirán en $1$ año, al $10\%$ anual, es:", r"$\$\,1{.}000{.}000$", r"$\$\,990{.}000$", r"resta el $10\%$ del monto futuro", r"$\$\,1{.}210{.}000$", "capitaliza en vez de descontar", r"$\$\,1{.}100{.}000$", "no descuenta")
S(AP, "B", r"Se depositan $\$\,200{.}000$ al final de cada año durante $2$ años al $5\%$ anual. ¿Cuánto hay al final del segundo año?", r"$\$\,410{.}000$", r"$\$\,400{.}000$", "olvida los intereses", r"$\$\,420{.}000$", "capitaliza ambos depósitos un año", r"$\$\,420{.}500$", "capitaliza el primero dos años")
assert 200000 * 1.05 + 200000 == 410000
S(CCF, "M", r"Un crédito de $\$\,2{.}000{.}000$ se paga en $24$ cuotas de $\$\,105{.}000$. ¿Cuánto se paga de intereses?", r"$\$\,520{.}000$", r"$\$\,2{.}520{.}000$", "da el costo total", r"$\$\,105{.}000$", "da una cuota", r"$\$\,21{.}667$", "da el interés por cuota")
S(CTC, "A", r"Para comparar dos créditos con distintos plazos y gastos, el indicador más adecuado es:", "la CAE (carga anual equivalente).", "el valor de la cuota.", "la cuota no considera el plazo", "el número de cuotas.", "no considera la tasa", "el monto solicitado.", "es igual en ambos")
S(INF, "B", r"Si la inflación anual fue del $5\%$, un producto que costaba $\$\,20{.}000$ cuesta aproximadamente:", r"$\$\,21{.}000$", r"$\$\,25{.}000$", "suma $5{.}000$", r"$\$\,19{.}000$", "resta la inflación", r"$\$\,20{.}500$", r"calcula el $2{,}5\%$")
S(IE, "A", r"Un crédito hipotecario tiene un dividendo de $12$ UF. Si la UF sube de $\$\,38{.}000$ a $\$\,39{.}000$, ¿cuánto aumenta el dividendo en pesos?", r"$\$\,12{.}000$", r"$\$\,1{.}000$", "no multiplica por $12$", r"$\$\,468{.}000$", "da el nuevo dividendo", r"$\$\,0$", "cree que el dividendo en UF no cambia en pesos")
V(IC, "B", r"Al $10\%$ anual compuesto, $\$\,100$ se convierten en $\$\,121$ en $2$ años.", True, r"$100\cdot1{,}1^2=121$.")
V(PFV, "M", r"Un alza del $10\%$ seguida de una baja del $10\%$ deja el precio igual.", False, r"$1{,}1\cdot0{,}9=0{,}99$: baja un $1\%$.")
V(TTL, "A", r"Si $1{,}05^n=2$, entonces $n=\dfrac{\log2}{\log1{,}05}$.", True, r"Se aplica logaritmo a ambos lados: $n\log1{,}05=\log2$.")
V(AP, "A", r"En un ahorro periódico con interés, el último depósito es el que más intereses gana.", False, r"El último depósito es el que menos tiempo está en la cuenta: gana menos intereses.")
B.pareados(IC, "M", "Une cada situación (interés compuesto, salvo que se indique) con su monto final.",
           [(r"$\$\,100{.}000$ al $10\%$ anual, $2$ años", r"$\$\,121{.}000$"), (r"$\$\,100{.}000$ al $10\%$ anual simple, $2$ años", r"$\$\,120{.}000$"),
            (r"$\$\,100{.}000$ al $5\%$ anual, $2$ años", r"$\$\,110{.}250$"), (r"$\$\,100{.}000$ al $20\%$ anual, $2$ años", r"$\$\,144{.}000$")], [r"$\$\,110{.}000$", r"$\$\,140{.}000$"])
B.guardar("items_4m_financiera")
