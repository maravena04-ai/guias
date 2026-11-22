from aplicar import S, V, T

CARPETA = "contenido/algebra/7B/razones_proporciones"

ITEMS = [
    S("01", "M", "M", r"Una receta de jugo usa $2$ partes de concentrado por cada $7$ de agua. ¿Qué razón hay entre concentrado y total de jugo?", r"$2:9$", (r"$2:7$", "compara con el agua"), (r"$7:9$", "compara agua y total"), (r"$9:2$", "invierte")),
    S("02", "M", "R", r"Si $\dfrac{x}{12}=\dfrac{15}{20}$, ¿cuánto vale $x$?", r"$9$", (r"$16$", "invierte la proporción"), (r"$7$", "resta"), (r"$25$", "multiplica mal")),
    S("03", "A", "R", r"En un curso, la razón entre quienes aprueban y reprueban es $7:2$. Si reprueban $8$, ¿cuántos estudiantes hay?", r"$36$", (r"$28$", "da los que aprueban"), (r"$18$", r"usa $8+2\cdot5$"), (r"$63$", r"multiplica $7\cdot9$")),
    S("04", "M", "M", r"Tres socios aportan $\$\,2$, $\$\,3$ y $\$\,5$ millones y reparten una ganancia de $\$\,4$ millones proporcionalmente. ¿Cuánto recibe el que aportó más?", r"$\$\,2$ millones", (r"$\$\,1{,}33$ millones", "reparte en partes iguales"), (r"$\$\,5$ millones", "copia el aporte"), (r"$\$\,1{,}2$ millones", "usa la parte del segundo")),
    S("05", "M", "M", r"En un mapa a escala $1:50.000$, dos ciudades están a $6$ cm. ¿Cuál es la distancia real?", r"$3$ km", (r"$300$ m", "error de conversión"), (r"$30$ km", "error de conversión"), (r"$8.333$ m", "divide")),
    S("05", "A", "A", r"¿Cuál de estas situaciones es de proporcionalidad directa?", r"el precio total de manzanas a precio fijo por kilo y los kilos comprados", (r"la edad y la estatura de una persona", "aumentan juntas pero no proporcionalmente"), (r"la velocidad y el tiempo para un trayecto fijo", "es inversa"), (r"el número de pintores y los días para pintar una casa", "es inversa")),
    S("06", "M", "M", r"Con $8$ llaves iguales un estanque se llena en $3$ horas. ¿Cuánto tarda con $6$ llaves?", r"$4$ horas", (r"$2{,}25$ horas", "usa proporción directa"), (r"$1$ hora", "resta"), (r"$5$ horas", "suma")),
    S("06", "A", "M", r"Un alimento para $20$ animales dura $15$ días. Si llegan $5$ animales más, ¿cuánto dura?", r"$12$ días", (r"$18{,}75$ días", "usa proporción directa"), (r"$10$ días", "resta $5$"), (r"$20$ días", "suma $5$")),
    S("07", "M", "M", r"Una impresora imprime $45$ páginas en $3$ minutos. ¿Cuántas imprime en $10$ minutos?", r"$150$", (r"$135$", "multiplica por $3$"), (r"$13{,}5$", "divide"), (r"$52$", "suma $7$")),
    S("07", "A", "M", r"Un mapa tiene escala $1:200.000$. Un trayecto real de $15$ km, ¿cuánto mide en el mapa?", r"$7{,}5$ cm", (r"$75$ cm", "error de conversión"), (r"$0{,}75$ cm", "error de conversión"), (r"$3$ cm", "confunde")),
    S("07", "A", "M", r"El precio de una mezcla de café es proporcional a su masa. Si $250$ g cuestan $\$\,3.200$, ¿cuánto cuesta $1{,}5$ kg?", r"$\$\,19.200$", (r"$\$\,4.800$", "multiplica por $1{,}5$"), (r"$\$\,12.800$", "usa $1$ kg"), (r"$\$\,480.000$", "no convierte")),
    V("01", "M", r"Una razón compara dos cantidades mediante un cociente.", True, r"$a:b=\dfrac ab$."),
    V("04", "B", r"Si $a:b:c=2:3:5$ y $a=10$, entonces $c=25$.", True, r"La constante es $5$: $c=5\cdot5=25$."),
    V("06", "M", r"Si una magnitud se duplica y la otra se reduce a la mitad, son inversamente proporcionales.", True, r"El producto se mantiene constante."),
    V("07", "A", r"Si $2$ obreros tardan $10$ días, $4$ obreros tardan $20$ días.", False, r"Es proporcionalidad inversa: tardan $5$ días."),
    T("01", "B", "Relaciona cada razón con su forma simplificada.", [("$10:15$", "$2:3$"), ("$18:24$", "$3:4$"), ("$35:14$", "$5:2$"), ("$8:40$", "$1:5$")], ["$4:5$"]),
    T("04", "M", "Reparte $\\$\\,120$ en la razón indicada y relaciona con la parte mayor.".replace("\\\\","\\"), [("$1:2$", "$80$"), ("$1:1:2$", "$60$"), ("$3:5$", "$75$")], ["$40$"]),
    T("05", "M", "Si $y$ es directamente proporcional a $x$ con $y=12$ cuando $x=3$, relaciona.", [("$x=1$", "$y=4$"), ("$x=5$", "$y=20$"), ("$x=10$", "$y=40$")], ["$y=36$"]),
    T("06", "M", "Si $x\\cdot y=36$, relaciona cada $x$ con su $y$.".replace("\\\\","\\"), [("$x=3$", "$y=12$"), ("$x=4$", "$y=9$"), ("$x=6$", "$y=6$"), ("$x=18$", "$y=2$")], ["$y=33$"]),
    T("07", "A", "Relaciona cada situación con su tipo de proporcionalidad.", [("kilos de pan y precio a pagar", "directa"), ("velocidad y tiempo en un trayecto fijo", "inversa"), ("edad y número de calzado", "ninguna")], ["cuadrática"]),
    T("02", "M", "Relaciona cada proporción con el valor de $x$.", [(r"$\dfrac{x}{6}=\dfrac{10}{15}$", "$4$"), (r"$\dfrac{7}{x}=\dfrac{21}{9}$", "$3$"), (r"$\dfrac{2}{5}=\dfrac{x}{35}$", "$14$")], ["$12$"]),
]
