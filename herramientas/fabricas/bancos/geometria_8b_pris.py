from aplicar import S, V, T

CARPETA = "contenido/geometria/8B/pris"

ITEMS = [
    # 01 cuerpos y Euler
    S("01", "B", "R", r"¿Cuántas caras tiene un prisma pentagonal?", r"$7$", (r"$5$", "olvida las bases"), (r"$10$", "cuenta vértices"), (r"$15$", "cuenta aristas")),
    S("01", "B", "R", r"¿Cuántos vértices tiene un prisma triangular?", r"$6$", (r"$3$", "cuenta una base"), (r"$9$", "cuenta aristas"), (r"$5$", "cuenta caras")),
    S("01", "M", "R", r"Un poliedro tiene $6$ vértices y $12$ aristas. Según la fórmula de Euler, ¿cuántas caras tiene?", r"$8$", (r"$6$", "copia los vértices"), (r"$4$", "resta mal"), (r"$18$", "suma")),
    S("01", "M", "A", r"¿Cuál de estos cuerpos no es un poliedro?", r"el cono", (r"la pirámide cuadrada", "es poliedro"), (r"el cubo", "es poliedro"), (r"el prisma hexagonal", "es poliedro")),
    S("01", "A", "R", r"Un prisma tiene $24$ aristas. ¿Qué polígono es su base?", r"un octógono", (r"un hexágono", "divide por $4$"), (r"un dodecágono", "divide por $2$"), (r"un polígono de $24$ lados", "copia")),
    S("01", "A", "A", r"¿Se cumple $C+V-A=2$ en un prisma de base de $n$ lados?", r"sí: $(n+2)+2n-3n=2$", (r"solo si $n$ es par", "no generaliza"), (r"solo para el cubo", "no generaliza"), (r"no, nunca", "desconoce Euler")),
    # 02 redes y área
    S("02", "B", "R", r"¿Cuál es el área total de una caja de $2\times3\times4$ cm?", r"$52$ cm$^2$", (r"$24$ cm$^2$", "calcula el volumen"), (r"$26$ cm$^2$", "olvida duplicar"), (r"$9$ cm$^2$", "suma las aristas")),
    S("02", "B", "P", r"La red de un cubo está formada por:", r"$6$ cuadrados iguales", (r"$4$ cuadrados y $2$ rectángulos", "lo confunde con un paralelepípedo"), (r"$8$ cuadrados", "cuenta vértices"), (r"$12$ cuadrados", "cuenta aristas")),
    S("02", "M", "R", r"Un prisma triangular tiene bases de catetos $3$ y $4$ cm (hipotenusa $5$) y altura $10$ cm. ¿Cuál es su área total?", r"$132$ cm$^2$", (r"$120$ cm$^2$", "olvida las bases"), (r"$60$ cm$^2$", "calcula el volumen"), (r"$126$ cm$^2$", "suma una base")),
    S("02", "M", "R", r"¿Cuál es el área lateral de un cilindro de radio $3$ cm y altura $10$ cm? (usa $\pi\approx3{,}14$)", r"$188{,}4$ cm$^2$", (r"$94{,}2$ cm$^2$", r"usa $\pi r h$"), (r"$282{,}6$ cm$^2$", "calcula el volumen"), (r"$244{,}92$ cm$^2$", "suma las tapas")),
    S("02", "A", "M", r"Se quiere pintar las paredes y el techo (no el piso) de una pieza de $4\times3$ m y $2{,}5$ m de alto. ¿Cuántos m$^2$ se pintan?", r"$47$ m$^2$", (r"$35$ m$^2$", "olvida el techo"), (r"$59$ m$^2$", "incluye el piso"), (r"$30$ m$^2$", "calcula el volumen")),
    S("02", "A", "R", r"El área total de un cubo es $150$ cm$^2$. ¿Cuál es su volumen?", r"$125$ cm$^3$", (r"$25$ cm$^3$", "da el área de una cara"), (r"$5$ cm$^3$", "da la arista"), (r"$1.000$ cm$^3$", "usa arista $10$")),
    # 03 unidades
    S("03", "B", "R", r"¿Cuántos litros caben en $1$ m$^3$?", r"$1.000$ L", (r"$100$ L", "error de factor"), (r"$10$ L", "error de factor"), (r"$1.000.000$ L", "convierte a cm$^3$")),
    S("03", "B", "R", r"$2{,}5$ L equivalen a:", r"$2.500$ cm$^3$", (r"$250$ cm$^3$", "multiplica por $100$"), (r"$25$ cm$^3$", "multiplica por $10$"), (r"$25.000$ cm$^3$", "multiplica por $10.000$")),
    S("03", "M", "R", r"$0{,}4$ m$^3$ equivalen a:", r"$400$ dm$^3$", (r"$40$ dm$^3$", "multiplica por $100$"), (r"$4$ dm$^3$", "multiplica por $10$"), (r"$4.000$ dm$^3$", "multiplica por $10.000$")),
    S("03", "M", "M", r"Una botella tiene $500$ cm$^3$. ¿Cuántas botellas se llenan con un bidón de $20$ L?", r"$40$", (r"$4$", "error de conversión"), (r"$400$", "error de conversión"), (r"$25$", "divide al revés")),
    S("03", "A", "A", r"¿Por qué $1$ m$^3$ no es igual a $100$ dm$^3$?", r"porque $1$ m $=10$ dm y $10^3=1.000$", (r"porque $1$ m $=100$ dm", "error de conversión"), (r"sí es igual", "aplica factor lineal"), (r"porque los litros no son volumen", "sin sentido")),
    # 04 cubo y paralelepípedo
    S("04", "B", "R", r"¿Cuál es el volumen de un cubo de arista $4$ cm?", r"$64$ cm$^3$", (r"$16$ cm$^3$", "eleva al cuadrado"), (r"$12$ cm$^3$", "multiplica por $3$"), (r"$96$ cm$^3$", "calcula el área total")),
    S("04", "B", "R", r"Una caja de zapatos mide $30\times20\times12$ cm. ¿Cuál es su volumen?", r"$7.200$ cm$^3$", (r"$62$ cm$^3$", "suma"), (r"$600$ cm$^3$", "olvida una dimensión"), (r"$2.400$ cm$^3$", "calcula el área total")),
    S("04", "M", "R", r"Un cubo tiene volumen $343$ cm$^3$. ¿Cuánto mide su arista?", r"$7$ cm", (r"$114{,}3$ cm", "divide por $3$"), (r"$49$ cm", "da el área de una cara"), (r"$18{,}5$ cm", "saca raíz cuadrada")),
    S("04", "M", "M", r"Una caja de $40\times30$ cm de base contiene $24$ L de agua. ¿Qué altura alcanza el agua?", r"$20$ cm", (r"$2$ cm", "no convierte litros"), (r"$0{,}02$ cm", "divide al revés"), (r"$200$ cm", "error de conversión")),
    S("04", "A", "R", r"¿Cuántos cubitos de $2$ cm de arista caben en una caja de $10\times8\times6$ cm?", r"$60$", (r"$480$", "da el volumen"), (r"$240$", "divide por $2$"), (r"$12$", "suma")),
    S("04", "A", "A", r"Si cada arista de un paralelepípedo se triplica, su volumen:", r"se multiplica por $27$", (r"se triplica", "aplica factor lineal"), (r"se multiplica por $9$", "aplica factor de área"), (r"aumenta en $3$", "suma")),
    # 05 prismas rectos
    S("05", "B", "R", r"Un prisma tiene área basal $12$ cm$^2$ y altura $5$ cm. ¿Cuál es su volumen?", r"$60$ cm$^3$", (r"$17$ cm$^3$", "suma"), (r"$30$ cm$^3$", "divide por $2$"), (r"$20$ cm$^3$", "divide por $3$")),
    S("05", "M", "R", r"Un prisma triangular tiene base de $6$ cm y altura del triángulo $4$ cm; la altura del prisma es $10$ cm. ¿Cuál es su volumen?", r"$120$ cm$^3$", (r"$240$ cm$^3$", "olvida dividir por $2$"), (r"$20$ cm$^3$", "suma"), (r"$40$ cm$^3$", "divide de más")),
    S("05", "M", "R", r"Un prisma tiene volumen $180$ cm$^3$ y altura $9$ cm. ¿Cuál es el área basal?", r"$20$ cm$^2$", (r"$1.620$ cm$^2$", "multiplica"), (r"$171$ cm$^2$", "resta"), (r"$2$ cm$^2$", "divide mal")),
    S("05", "M", "M", r"Un canal de agua tiene sección en forma de trapecio de bases $40$ y $60$ cm y altura $30$ cm, con $10$ m de largo. ¿Qué volumen tiene?", r"$1{,}5$ m$^3$", (r"$3$ m$^3$", "olvida dividir por $2$"), (r"$150$ m$^3$", "error de conversión"), (r"$0{,}15$ m$^3$", "error de conversión")),
    S("05", "A", "M", r"Una carpa tiene forma de prisma triangular: frente de $3$ m de base y $2$ m de alto, y $4$ m de largo. ¿Cuántos m$^3$ de aire contiene?", r"$12$ m$^3$", (r"$24$ m$^3$", "olvida dividir por $2$"), (r"$9$ m$^3$", "suma"), (r"$6$ m$^3$", "divide de más")),
    S("05", "A", "R", r"Un prisma hexagonal regular tiene área basal $24\sqrt3$ cm$^2$ y altura $5$ cm. Su volumen es:", r"$120\sqrt3$ cm$^3$", (r"$29\sqrt3$ cm$^3$", "suma"), (r"$40\sqrt3$ cm$^3$", "divide por $3$"), (r"$120$ cm$^3$", "pierde la raíz")),
    # 06 cilindro
    S("06", "B", "R", r"Un cilindro tiene radio $2$ cm y altura $10$ cm. ¿Cuál es su volumen?", r"$40\pi$ cm$^3$", (r"$20\pi$ cm$^3$", "no eleva el radio"), (r"$400\pi$ cm$^3$", "eleva la altura"), (r"$80\pi$ cm$^3$", "usa el diámetro sin elevar")),
    S("06", "M", "R", r"Una lata tiene $8$ cm de diámetro y $12$ cm de alto. ¿Cuál es su volumen?", r"$192\pi$ cm$^3$", (r"$768\pi$ cm$^3$", "usa el diámetro como radio"), (r"$96\pi$ cm$^3$", "no eleva"), (r"$48\pi$ cm$^3$", "divide de más")),
    S("06", "M", "R", r"Un cilindro tiene volumen $90\pi$ cm$^3$ y radio $3$ cm. ¿Cuál es su altura?", r"$10$ cm", (r"$30$ cm", "no eleva el radio"), (r"$3{,}3$ cm", "divide mal"), (r"$810$ cm", "multiplica")),
    S("06", "A", "M", r"Un estanque cilíndrico de $2$ m de radio y $1{,}5$ m de alto, ¿cuántos litros contiene aproximadamente? (usa $\pi\approx3{,}14$)", r"$18.840$ L", (r"$18{,}84$ L", "no convierte"), (r"$9.420$ L", "no eleva el radio"), (r"$75.360$ L", "usa el diámetro")),
    S("06", "A", "A", r"Dos cilindros: A de radio $4$ y altura $2$; B de radio $2$ y altura $8$. ¿Qué se puede decir de sus volúmenes?", r"son iguales, $32\pi$", (r"A es el doble que B", "calcula mal"), (r"B es el doble que A", "no eleva el radio"), (r"B es cuatro veces A", "compara mal")),
    # 07 compuestos
    S("07", "M", "R", r"Un cuerpo está formado por dos cubos de $3$ cm puestos uno sobre otro. ¿Cuál es su volumen?", r"$54$ cm$^3$", (r"$27$ cm$^3$", "cuenta uno"), (r"$108$ cm$^3$", "calcula el área"), (r"$18$ cm$^3$", "suma aristas")),
    S("07", "M", "R", r"Una pieza en forma de L se descompone en un paralelepípedo de $4\times2\times3$ y otro de $2\times2\times3$. ¿Cuál es su volumen total?", r"$36$ cm$^3$", (r"$24$ cm$^3$", "cuenta uno"), (r"$12$ cm$^3$", "cuenta solo el pequeño"), (r"$288$ cm$^3$", "multiplica los volúmenes")),
    S("07", "A", "R", r"A un cubo de $6$ cm se le hace un agujero cilíndrico de radio $1$ cm que lo atraviesa. ¿Cuál es el volumen restante? (usa $\pi\approx3$)", r"$198$ cm$^3$", (r"$216$ cm$^3$", "no resta"), (r"$213$ cm$^3$", r"resta solo $\pi$"), (r"$234$ cm$^3$", "suma")),
    S("07", "A", "M", r"Un edificio de juguete es un cubo de $10$ cm con un prisma triangular encima (techo) de base $10$ cm, altura $4$ cm y largo $10$ cm. ¿Volumen total?", r"$1.200$ cm$^3$", (r"$1.400$ cm$^3$", "olvida dividir el techo por $2$"), (r"$1.000$ cm$^3$", "olvida el techo"), (r"$200$ cm$^3$", "da solo el techo")),
    # 08 problemas
    S("08", "M", "M", r"Un acuario de $50\times30\times40$ cm se llena hasta $\dfrac34$. ¿Cuántos litros contiene?", r"$45$ L", (r"$60$ L", "lo llena entero"), (r"$4{,}5$ L", "error de conversión"), (r"$450$ L", "error de conversión")),
    S("08", "M", "M", r"Para envolver un regalo en forma de caja de $20\times10\times5$ cm, ¿cuánto papel se necesita como mínimo?", r"$700$ cm$^2$", (r"$1.000$ cm$^2$", "calcula el volumen"), (r"$350$ cm$^2$", "olvida duplicar"), (r"$35$ cm$^2$", "suma")),
    S("08", "A", "M", r"Una piscina de $10\times5$ m se llena a razón de $500$ L por minuto. ¿Cuánto tarda en llenarse hasta $1$ m de altura?", r"$100$ minutos", (r"$10$ minutos", "error de conversión"), (r"$1.000$ minutos", "error de conversión"), (r"$25$ minutos", "divide mal")),
    # VF
    V("01", "M", r"Un cubo tiene $8$ vértices, $12$ aristas y $6$ caras.", True, r"$6+8-12=2$."),
    V("01", "A", r"Una pirámide de base de $n$ lados tiene $n+1$ caras.", True, r"$n$ caras laterales más la base."),
    V("02", "B", r"El área total de un cubo de arista $a$ es $6a^2$.", True, r"Tiene $6$ caras cuadradas de área $a^2$."),
    V("02", "M", r"Cajas con el mismo volumen tienen siempre la misma área total.", False, r"Por ejemplo, $1\times1\times8$ y $2\times2\times2$ tienen volumen $8$ y áreas $34$ y $24$."),
    V("03", "B", r"$1$ dm$^3$ equivale a $1$ litro.", True, r"Es la definición del litro."),
    V("04", "M", r"Si la arista de un cubo se triplica, su área total se multiplica por $9$.", True, r"El área escala con el cuadrado."),
    V("05", "M", r"Dos prismas con igual área basal e igual altura tienen igual volumen.", True, r"$V=A_b\cdot h$."),
    V("06", "B", r"El volumen de un cilindro es $\pi r^2 h$.", True, r"Área del círculo basal por la altura."),
    V("06", "A", r"Si se duplica la altura de un cilindro, su volumen se cuadruplica.", False, r"Se duplica; se cuadruplica al duplicar el radio."),
    V("07", "M", r"El volumen de un cuerpo compuesto es la suma de los volúmenes de sus partes.", True, r"Si las partes no se superponen."),
    V("08", "M", r"Para saber cuánta agua cabe en un estanque se calcula su volumen.", True, r"La capacidad corresponde al volumen interior."),
    # TP
    T("01", "B", "Relaciona cada cuerpo con su número de caras.", [("cubo", "$6$"), ("prisma triangular", "$5$"), ("prisma hexagonal", "$8$"), ("tetraedro", "$4$")], ["$7$"]),
    T("02", "M", "Relaciona cada cuerpo con su área total.", [("cubo de arista $2$", "$24$"), ("caja de $1\\times2\\times3$".replace("\\\\","\\"), "$22$"), ("cubo de arista $3$", "$54$")], ["$36$"]),
    T("03", "B", "Relaciona cada volumen con su equivalencia.", [("$1$ m$^3$", "$1.000$ L"), ("$1$ dm$^3$", "$1$ L"), ("$1$ cm$^3$", "$1$ mL")], ["$100$ L"]),
    T("04", "M", "Relaciona cada cubo con su volumen.", [("arista $2$", "$8$"), ("arista $3$", "$27$"), ("arista $5$", "$125$"), ("arista $10$", "$1.000$")], ["$100$"]),
    T("06", "M", "Relaciona cada cilindro con su volumen.", [("$r=1$, $h=5$", r"$5\pi$"), ("$r=2$, $h=5$", r"$20\pi$"), ("$r=3$, $h=2$", r"$18\pi$")], [r"$10\pi$"]),
    T("05", "A", "Relaciona cada prisma con su volumen.", [("base de $10$ cm$^2$, altura $7$", "$70$"), ("base cuadrada de lado $3$, altura $4$", "$36$"), ("base triangular de $4\\times5/2$, altura $6$".replace("\\\\","\\"), "$60$")], ["$120$"]),
    T("08", "B", "Relaciona cada pregunta con lo que hay que calcular.", [("cuánto papel envuelve una caja", "área total"), ("cuánta agua cabe en un estanque", "volumen"), ("cuánta cinta rodea una caja por los bordes", "suma de aristas")], ["número de caras"]),
    T("07", "M", "Relaciona cada cuerpo compuesto con su volumen.", [("dos cubos de arista $2$ pegados", "$16$"), ("cubo de arista $4$ sin un cubito de arista $1$", "$63$"), ("tres cubos de arista $1$ en fila", "$3$")], ["$64$"]),
]
