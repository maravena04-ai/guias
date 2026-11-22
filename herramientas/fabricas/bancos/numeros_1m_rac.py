from aplicar import S, V, T

CARPETA = "contenido/numeros/1M/racionales"

ITEMS = [
    S("07", "M", "M", r"Un ciclista recorre $\dfrac{2}{7}$ de una ruta el sábado y $\dfrac{3}{5}$ de lo que quedaba el domingo. Si faltan $14$ km, ¿cuánto mide la ruta?", r"$49$ km", (r"$35$ km", r"aplica $\dfrac35$ al total"), (r"$70$ km", "invierte una fracción"), (r"$24{,}5$ km", "divide mal")),
    S("07", "A", "M", r"Un grifo llena un estanque en $3$ horas y otro en $6$ horas. Juntos, ¿en cuánto tiempo lo llenan?", r"$2$ horas", (r"$4{,}5$ horas", "promedia"), (r"$9$ horas", "suma los tiempos"), (r"$1{,}5$ horas", "divide mal")),
    V("01", "M", r"Entre dos números racionales distintos siempre hay otro racional.", True, r"Por ejemplo, su promedio."),
    V("04", "M", r"$\dfrac{1}{3}=0{,}\overline{3}$.", True, r"$1:3=0{,}333\dots$"),
    V("05", "A", r"$0{,}\overline{9}=1$.", True, r"$\dfrac{9}{9}=1$."),
    V("06", "M", r"La suma de dos decimales periódicos siempre es un decimal periódico.", False, r"$0{,}\overline{3}+0{,}\overline{6}=1$."),
    T("04", "M", "Une cada fracción con su desarrollo decimal.", [(r"$\dfrac{1}{8}$", r"$0{,}125$"), (r"$\dfrac{4}{9}$", r"$0{,}\overline{4}$"), (r"$\dfrac{1}{6}$", r"$0{,}1\overline{6}$"), (r"$\dfrac{3}{11}$", r"$0{,}\overline{27}$")], [r"$0{,}\overline{16}$"]),
    T("05", "A", "Une cada decimal con su fracción irreductible.", [(r"$0{,}\overline{5}$", r"$\dfrac59$"), (r"$0{,}\overline{12}$", r"$\dfrac{4}{33}$"), (r"$0{,}8\overline{3}$", r"$\dfrac56$")], [r"$\dfrac{12}{100}$"]),
    T("01", "M", "Une cada par con un racional entre ellos.", [(r"$\dfrac13$ y $\dfrac12$", r"$\dfrac{5}{12}$"), (r"$0{,}7$ y $0{,}8$", r"$0{,}75$"), (r"$-1$ y $-\dfrac12$", r"$-\dfrac34$")], [r"$\dfrac{9}{10}$"]),
    T("02", "M", "Une cada expresión con su valor.", [(r"$\dfrac12+\dfrac13\cdot\dfrac32$", "$1$"), (r"$\dfrac23-\dfrac12:\dfrac34$", "$0$"), (r"$\left(1-\dfrac14\right)\cdot\dfrac23$", r"$\dfrac12$")], ["$-1$"]),
    T("04", "B", "Une cada fracción con el tipo de desarrollo decimal.", [(r"$\dfrac{3}{20}$", "finito"), (r"$\dfrac{2}{3}$", "periódico puro"), (r"$\dfrac{7}{30}$", "semiperiódico")], ["infinito no periódico"]),
    T("07", "A", "Une cada problema con su resultado.", [("$\\dfrac34$ de $\\dfrac23$ de $120$".replace("\\\\","\\"), "$60$"), ("número cuyo $\\dfrac25$ es $18$".replace("\\\\","\\"), "$45$"), ("lo que falta de $1$ tras restar $\\dfrac13$ y $\\dfrac14$".replace("\\\\","\\"), r"$\dfrac{5}{12}$")], ["$80$"]),
]
