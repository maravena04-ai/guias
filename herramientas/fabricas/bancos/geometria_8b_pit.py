from aplicar import S, V, T

CARPETA = "contenido/geometria/8B/pit"

ITEMS = [
    # 01 teorema
    S("01", "B", "P", r"¿Cuál es la hipotenusa en un triángulo rectángulo?", r"el lado opuesto al ángulo recto", (r"el lado más corto", "confunde"), (r"cualquier lado que forme el ángulo recto", "confunde con cateto"), (r"la altura", "confunde")),
    S("01", "B", "P", r"Sobre los lados de un triángulo rectángulo se dibujan cuadrados de áreas $9$, $16$ y $25$ cm$^2$. ¿Qué relación muestra el teorema de Pitágoras?", r"$9+16=25$", (r"$9\cdot16=25$", "multiplica"), (r"$25-9=9$", "resta mal"), (r"$9+16+25=50$", "suma todo")),
    S("01", "M", "A", r"Un triángulo tiene lados $a$, $b$, $c$ con $c$ el mayor y $a^2+b^2>c^2$. El triángulo es:", r"acutángulo", (r"rectángulo", "requiere igualdad"), (r"obtusángulo", "invierte la desigualdad"), (r"equilátero", "no se deduce")),
    S("01", "M", "A", r"¿Por qué no se puede aplicar $a^2+b^2=c^2$ a un triángulo de ángulos $50^\circ$, $60^\circ$ y $70^\circ$?", r"porque no es rectángulo", (r"porque es isósceles", "no lo es"), (r"porque sus lados son muy grandes", "sin sentido"), (r"sí se puede aplicar", "desconoce la hipótesis")),
    S("01", "A", "A", r"En $a^2+b^2=c^2$, si los catetos se duplican, la hipotenusa:", r"se duplica", (r"se cuadruplica", "confunde con el área"), (r"aumenta en $2$", "suma"), (r"no cambia", "no razona")),
    # 02 hipotenusa
    S("02", "B", "R", r"Los catetos miden $9$ y $12$ cm. ¿Cuánto mide la hipotenusa?", r"$15$ cm", (r"$21$ cm", "suma los catetos"), (r"$225$ cm", "no saca raíz"), (r"$\sqrt{63}$ cm", "resta los cuadrados")),
    S("02", "B", "R", r"Los catetos miden $5$ y $12$ cm. ¿Cuánto mide la hipotenusa?", r"$13$ cm", (r"$17$ cm", "suma"), (r"$169$ cm", "no saca raíz"), (r"$\sqrt{119}$ cm", "resta")),
    S("02", "M", "R", r"Los catetos miden $1$ y $3$. ¿Cuánto mide la hipotenusa?", r"$\sqrt{10}$", (r"$4$", "suma"), (r"$10$", "no saca raíz"), (r"$2\sqrt2$", "resta")),
    S("02", "M", "R", r"Los catetos miden $2$ y $2$ cm. ¿Cuánto mide la hipotenusa?", r"$2\sqrt2$ cm", (r"$4$ cm", "suma"), (r"$8$ cm", "no saca raíz"), (r"$2$ cm", "copia un cateto")),
    S("02", "A", "R", r"Los catetos miden $0{,}6$ y $0{,}8$ m. ¿Cuánto mide la hipotenusa?", r"$1$ m", (r"$1{,}4$ m", "suma"), (r"$0{,}1$ m", "error decimal"), (r"$10$ m", "error decimal")),
    S("02", "A", "R", r"Los catetos miden $20$ y $21$ cm. ¿Cuánto mide la hipotenusa?", r"$29$ cm", (r"$41$ cm", "suma"), (r"$841$ cm", "no saca raíz"), (r"$\sqrt{41}$ cm", "resta los cuadrados")),
    # 03 cateto
    S("03", "B", "R", r"La hipotenusa mide $10$ cm y un cateto $6$ cm. ¿Cuánto mide el otro cateto?", r"$8$ cm", (r"$4$ cm", "resta las medidas"), (r"$\sqrt{136}$ cm", "suma los cuadrados"), (r"$64$ cm", "no saca raíz")),
    S("03", "M", "R", r"La hipotenusa mide $17$ cm y un cateto $8$ cm. ¿Cuánto mide el otro cateto?", r"$15$ cm", (r"$9$ cm", "resta las medidas"), (r"$\sqrt{353}$ cm", "suma los cuadrados"), (r"$225$ cm", "no saca raíz")),
    S("03", "M", "R", r"La hipotenusa mide $3$ y un cateto $1$. ¿Cuánto mide el otro cateto?", r"$2\sqrt2$", (r"$2$", "resta"), (r"$\sqrt{10}$", "suma los cuadrados"), (r"$8$", "no saca raíz")),
    S("03", "A", "R", r"La hipotenusa mide $25$ y los catetos están en razón $3:4$. ¿Cuánto mide el cateto menor?", r"$15$", (r"$20$", "da el mayor"), (r"$3$", "usa la razón"), (r"$12{,}5$", "divide por $2$")),
    S("03", "A", "A", r"Un estudiante calcula un cateto como $\sqrt{5^2+13^2}$, sabiendo que $13$ es la hipotenusa. ¿Cuál es su error?", r"debió restar: $\sqrt{13^2-5^2}=12$",
      (r"debió sumar $5+13$", "suma"), (r"ninguno, está bien", "no detecta el error"), (r"debió multiplicar $5\cdot13$", "multiplica")),
    # 04 recíproco y tríos
    S("04", "B", "A", r"¿Cuál de estas ternas forma un triángulo rectángulo?", r"$8$, $15$, $17$", (r"$4$, $5$, $6$", "no verifica"), (r"$5$, $6$, $8$", "no verifica"), (r"$7$, $8$, $9$", "no verifica")),
    S("04", "M", "A", r"El triángulo de lados $6$, $7$ y $10$ es:", r"obtusángulo, porque $36+49<100$", (r"rectángulo", "no verifica"), (r"acutángulo, porque $36+49<100$", "interpreta mal la desigualdad"), (r"equilátero", "sin sentido")),
    S("04", "M", "R", r"Si $(5,12,13)$ es un trío pitagórico, ¿cuál de estos también lo es?", r"$(10,24,26)$", (r"$(6,13,14)$", "suma $1$"), (r"$(5,12,14)$", "cambia un número"), (r"$(25,144,169)$", "eleva al cuadrado")),
    S("04", "M", "A", r"¿Cuál es el valor de $x$ para que $(x,40,41)$ sea un trío pitagórico?", r"$9$", (r"$1$", "resta"), (r"$81$", "no saca raíz"), (r"$11$", "adivina")),
    S("04", "A", "A", r"Un carpintero mide $60$ cm, $80$ cm y $1$ m en un marco. ¿Qué puede concluir?", r"que la esquina es recta, porque $60^2+80^2=100^2$",
      (r"que no es recta, porque las unidades son distintas", "no convierte"), (r"que es recta, porque $60+80>100$", "usa la desigualdad triangular"), (r"nada, faltan datos", "no aplica el recíproco")),
    # 05 notables
    S("05", "B", "R", r"La diagonal de un cuadrado de lado $3$ cm mide:", r"$3\sqrt2$ cm", (r"$6$ cm", "suma lados"), (r"$9$ cm", "eleva al cuadrado"), (r"$3\sqrt3$ cm", "confunde con el equilátero")),
    S("05", "M", "R", r"La altura de un triángulo equilátero de lado $6$ cm mide:", r"$3\sqrt3$ cm", (r"$3$ cm", "toma la mitad del lado"), (r"$6\sqrt2$ cm", "confunde con la diagonal del cuadrado"), (r"$\sqrt{45}$ cm", "suma en lugar de restar")),
    S("05", "M", "R", r"La diagonal de un cuadrado mide $10$ cm. ¿Cuánto mide su lado?", r"$5\sqrt2$ cm", (r"$5$ cm", "divide por $2$"), (r"$10\sqrt2$ cm", "multiplica"), (r"$\sqrt{10}$ cm", "saca raíz")),
    S("05", "A", "R", r"El área de un triángulo equilátero de lado $4$ cm es:", r"$4\sqrt3$ cm$^2$", (r"$8$ cm$^2$", "usa altura $4$"), (r"$16$ cm$^2$", "eleva el lado"), (r"$8\sqrt3$ cm$^2$", "olvida dividir por $2$")),
    S("05", "A", "A", r"En un triángulo rectángulo isósceles de catetos $a$, la hipotenusa mide:", r"$a\sqrt2$", (r"$2a$", "suma"), (r"$a\sqrt3$", "confunde con el equilátero"), (r"$a^2$", "eleva")),
    # 06 figuras y cuerpos
    S("06", "B", "R", r"La diagonal de un rectángulo de $5\times12$ cm mide:", r"$13$ cm", (r"$17$ cm", "suma"), (r"$7$ cm", "resta"), (r"$60$ cm", "multiplica")),
    S("06", "M", "R", r"Un rombo tiene diagonales de $10$ y $24$ cm. ¿Cuánto mide su perímetro?", r"$52$ cm", (r"$13$ cm", "da el lado"), (r"$68$ cm", "suma las diagonales al doble"), (r"$120$ cm", "calcula el área")),
    S("06", "M", "R", r"Un trapecio isósceles tiene bases $16$ y $10$ y lados no paralelos de $5$. ¿Cuánto mide su altura?", r"$4$", (r"$3$", "da la proyección"), (r"$\sqrt{34}$", "suma los cuadrados"), (r"$6$", "resta las bases")),
    S("06", "A", "R", r"La diagonal de un paralelepípedo de $3\times4\times12$ cm mide:", r"$13$ cm", (r"$5$ cm", "solo la diagonal de la base"), (r"$19$ cm", "suma las aristas"), (r"$169$ cm", "no saca raíz")),
    S("06", "A", "R", r"¿Cuánto mide la distancia entre los puntos $(1,2)$ y $(4,6)$?", r"$5$", (r"$7$", "suma las diferencias"), (r"$25$", "no saca raíz"), (r"$\sqrt{7}$", "suma mal")),
    S("06", "M", "R", r"Un cono tiene radio $6$ cm y altura $8$ cm. ¿Cuánto mide su generatriz?", r"$10$ cm", (r"$14$ cm", "suma"), (r"$2\sqrt7$ cm", "resta"), (r"$100$ cm", "no saca raíz")),
    # 07 problemas
    S("07", "B", "M", r"Un televisor de $40$ pulgadas (diagonal) tiene $32$ pulgadas de ancho. ¿Cuál es su alto?", r"$24$ pulgadas", (r"$8$ pulgadas", "resta"), (r"$51{,}2$ pulgadas", "suma los cuadrados"), (r"$576$ pulgadas", "no saca raíz")),
    S("07", "M", "M", r"Un barco navega $12$ km al este y luego $5$ km al sur. ¿A qué distancia está del puerto?", r"$13$ km", (r"$17$ km", "suma los recorridos"), (r"$7$ km", "resta"), (r"$169$ km", "no saca raíz")),
    S("07", "M", "M", r"Un cable une la punta de un poste de $8$ m con un punto del suelo a $6$ m de la base. ¿Cuánto mide el cable?", r"$10$ m", (r"$14$ m", "suma"), (r"$2\sqrt7$ m", "resta"), (r"$48$ m", "multiplica")),
    S("07", "M", "M", r"Una rampa sube $1$ m en un recorrido horizontal de $7$ m. ¿Cuánto mide aproximadamente la rampa?", r"$7{,}07$ m", (r"$8$ m", "suma"), (r"$6{,}93$ m", "resta los cuadrados"), (r"$50$ m", "no saca raíz")),
    S("07", "A", "M", r"Una cancha rectangular mide $90\times120$ m. ¿Cuántos metros se ahorra quien cruza en diagonal en vez de ir por dos lados?", r"$60$ m", (r"$150$ m", "da la diagonal"), (r"$210$ m", "da el recorrido por los lados"), (r"$30$ m", "resta los lados")),
    S("07", "A", "M", r"Dos aviones parten del mismo punto: uno vuela $300$ km al norte y otro $400$ km al oeste. ¿Qué distancia los separa?", r"$500$ km", (r"$700$ km", "suma"), (r"$100$ km", "resta"), (r"$250.000$ km", "no saca raíz")),
    # VF
    V("01", "M", r"Si en un triángulo $a^2+b^2=c^2$, entonces es rectángulo.", True, r"Es el recíproco del teorema de Pitágoras."),
    V("01", "A", r"El teorema de Pitágoras relaciona áreas de cuadrados construidos sobre los lados.", True, r"$a^2$, $b^2$ y $c^2$ son esas áreas."),
    V("02", "B", r"La hipotenusa de catetos $6$ y $8$ mide $14$.", False, r"$\sqrt{36+64}=10$."),
    V("02", "M", r"La hipotenusa siempre es el lado mayor de un triángulo rectángulo.", True, r"$c^2=a^2+b^2$ es mayor que $a^2$ y que $b^2$."),
    V("03", "M", r"Para calcular un cateto se resta: $a=\sqrt{c^2-b^2}$.", True, r"Se despeja $a^2$ del teorema."),
    V("04", "B", r"$(3,4,5)$ es un trío pitagórico.", True, r"$9+16=25$."),
    V("04", "M", r"El triángulo de lados $2$, $3$ y $4$ es rectángulo.", False, r"$4+9=13\neq16$."),
    V("04", "A", r"Multiplicar un trío pitagórico por el mismo número da otro trío pitagórico.", True, r"$(ka)^2+(kb)^2=k^2c^2=(kc)^2$."),
    V("05", "B", r"La diagonal de un cuadrado de lado $a$ mide $a\sqrt2$.", True, r"$d^2=a^2+a^2=2a^2$."),
    V("05", "M", r"La altura de un triángulo equilátero de lado $2$ mide $\sqrt3$.", True, r"$h=\sqrt{4-1}=\sqrt3$."),
    V("06", "M", r"La diagonal de un cubo de arista $1$ mide $\sqrt2$.", False, r"Mide $\sqrt3$; $\sqrt2$ es la diagonal de una cara."),
    V("06", "A", r"La distancia entre $(0,0)$ y $(3,4)$ es $7$.", False, r"$\sqrt{9+16}=5$."),
    V("07", "M", r"Una escalera de $5$ m con su pie a $3$ m de la pared llega a $4$ m de altura.", True, r"$\sqrt{25-9}=4$."),
    V("07", "A", r"Si el pie de una escalera se aleja de la pared, la altura que alcanza aumenta.", False, r"La escalera es la hipotenusa fija; si un cateto aumenta, el otro disminuye."),
    # TP
    T("02", "B", "Relaciona cada par de catetos con su hipotenusa.", [("$3$ y $4$", "$5$"), ("$6$ y $8$", "$10$"), ("$5$ y $12$", "$13$"), ("$8$ y $15$", "$17$")], ["$14$"]),
    T("03", "M", "Hipotenusa y un cateto. Relaciona con el otro cateto.", [("$c=5$, $a=3$", "$4$"), ("$c=13$, $a=12$", "$5$"), ("$c=25$, $a=7$", "$24$")], ["$18$"]),
    T("05", "M", "Relaciona cada medida con su valor (lado $2$).", [("diagonal del cuadrado", r"$2\sqrt2$"), ("altura del triángulo equilátero", r"$\sqrt3$"), ("diagonal del cubo", r"$2\sqrt3$")], ["$4$"]),
    T("07", "B", "Relaciona cada situación con lo que representa la hipotenusa.", [("escalera apoyada en una pared", "la escalera"), ("cometa sujeta al suelo", "el hilo"), ("pantalla de televisor", "la diagonal")], ["la altura del muro"]),
    T("06", "A", "Relaciona cada par de puntos con su distancia.", [("$(0,0)$ y $(6,8)$", "$10$"), ("$(1,1)$ y $(4,5)$", "$5$"), ("$(-2,0)$ y $(3,12)$", "$13$")], ["$7$"]),
    T("01", "M", "Relaciona cada condición con el tipo de triángulo ($c$ lado mayor).", [(r"$a^2+b^2=c^2$", "rectángulo"), (r"$a^2+b^2>c^2$", "acutángulo"), (r"$a^2+b^2<c^2$", "obtusángulo")], ["equilátero"]),
    T("06", "M", "Relaciona cada figura con el segmento que se calcula con Pitágoras.", [("rombo", "el lado, con las semidiagonales"), ("rectángulo", "la diagonal, con los lados"), ("cono", "la generatriz, con el radio y la altura")], ["el radio, con el diámetro"]),
    T("04", "A", "Completa cada trío pitagórico.", [("$(7,24,\\,?)$".replace("\\\\","\\"), "$25$"), ("$(9,\\,?,41)$".replace("\\\\","\\"), "$40$"), ("$(?,\\,60,61)$".replace("\\\\","\\"), "$11$")], ["$31$"]),
]
