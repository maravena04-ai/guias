from aplicar import S, V, T

CARPETA = "contenido/algebra/3M/funcion_exponencial"

ITEMS = [
    V("02", "B", r"La función $f(x)=2^x$ tiene como asíntota horizontal la recta $y=0$.", True, r"$2^x>0$ y tiende a $0$ cuando $x\to-\infty$."),
    V("02", "M", r"La función $f(x)=\left(\dfrac13\right)^x$ es creciente.", False, r"Su base está entre $0$ y $1$: es decreciente."),
    V("04", "M", r"La solución de $3^{x+1}=27$ es $x=2$.", True, r"$x+1=3$."),
    V("07", "A", r"Si una sustancia tiene vida media de $5$ años, tras $15$ años queda $\dfrac18$ de ella.", True, r"Son $3$ vidas medias: $\left(\dfrac12\right)^3$."),
    V("03", "M", r"La función $g(x)=2^x+3$ tiene asíntota horizontal $y=3$.", True, r"Traslación vertical de $3$ unidades."),
    T("04", "M", "Relaciona cada ecuación con su solución.", [(r"$2^x=32$", "$5$"), (r"$5^x=\dfrac1{25}$", "$-2$"), (r"$9^x=3$", r"$\dfrac12$")], ["$-5$"]),
    T("03", "M", "Relaciona cada función con su asíntota horizontal.", [(r"$f(x)=2^x-4$", "$y=-4$"), (r"$f(x)=3^{x-1}$", "$y=0$"), (r"$f(x)=5+\left(\dfrac12\right)^x$", "$y=5$")], ["$y=-1$"]),
    T("01", "B", "Relaciona cada evaluación con su valor.", [(r"$2^3$", "$8$"), (r"$3^{-1}$", r"$\dfrac13$"), (r"$4^{1/2}$", "$2$")], ["$-3$"]),
    T("06", "M", "Relaciona cada modelo con su interpretación.", [(r"$500\cdot1{,}08^t$", r"crece un $8\%$ por período"), (r"$500\cdot0{,}92^t$", r"decrece un $8\%$ por período"), (r"$500\cdot1{,}8^t$", r"crece un $80\%$ por período")], [r"decrece un $92\%$ por período"]),
    T("07", "A", "Una muestra de $80$ g se desintegra. Relaciona cada vida media con lo que queda a las $6$ h.", [("vida media de $2$ h", "$10$ g"), ("vida media de $3$ h", "$20$ g"), ("vida media de $6$ h", "$40$ g")], ["$0$ g"]),
    T("05", "A", "Relaciona cada par de puntos con el modelo $f(x)=a\\cdot b^x$ que pasa por ellos.", [("$(0,3)$ y $(1,6)$", r"$3\cdot2^x$"), ("$(0,5)$ y $(1,15)$", r"$5\cdot3^x$"), ("$(0,4)$ y $(1,2)$", r"$4\cdot\left(\dfrac12\right)^x$")], [r"$2\cdot3^x$"]),
]
