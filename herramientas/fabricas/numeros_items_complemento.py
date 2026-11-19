"""numeros_items_complemento.py · Equilibra la mezcla de dificultad de los ítems de Números (regla 9).

Diez contenidos tenían pocos ítems de dificultad baja (B entre 14 % y 24 %, meta 35 %). Este post-procesador les
agrega ítems de selección múltiple escritos a mano, marcados con "origen": "complemento" y "verificado": false
(quedan pendientes de aprobación). Si se vuelve a ejecutar, primero quita los que agregó (es idempotente).

Cada ítem: (subtema, dificultad, enunciado, clave, alternativa correcta, [(distractor, error que lo produce) x3]).

Uso (desde la raíz):  python3 herramientas/fabricas/numeros_items_complemento.py"""
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ORIGEN = "complemento"

I = {
    "8B-NUM-ENT": [
        ("03", "B", r"Calcula el resultado de la operación con números enteros $(-1)\cdot(-23)$.", "B", r"$23$",
         [(r"$-23$", r"olvida que menos por menos es más"), (r"$-24$", r"suma en lugar de multiplicar"),
          (r"$22$", r"resta en lugar de multiplicar")]),
        ("04", "B", r"¿Qué signo tiene $(-2)\cdot(-3)\cdot(-1)\cdot4$?", "A", r"Negativo",
         [(r"Positivo", r"cuenta mal los factores negativos"), (r"Depende del valor de los números", r"no usa la regla de los signos"),
          (r"No tiene signo", r"no reconoce que el producto es distinto de $0$")]),
        ("06", "B", r"Si $(-8)\cdot 5=-40$, entonces $(-40):5=$", "C", r"$-8$",
         [(r"$8$", r"olvida la regla de los signos"), (r"$-200$", r"multiplica en lugar de dividir"),
          (r"$-35$", r"resta en lugar de dividir")]),
        ("10", "B", r"Calcula el resultado de la operación con números enteros $-(4-9)$.", "D", r"$5$",
         [(r"$-5$", r"no cambia el signo del resultado del paréntesis"), (r"$-13$", r"cambia solo el signo del $4$"),
          (r"$13$", r"cambia solo el signo del $9$ y suma")]),
        ("11", "B", r"El promedio de $-6$, $2$ y $-14$ es:", "A", r"$-6$",
         [(r"$-18$", r"no divide por la cantidad de datos"), (r"$-9$", r"divide por $2$"),
          (r"$6$", r"olvida el signo negativo")]),
        ("12", "B", r"En la secuencia $7,\ 3,\ -1,\ -5,\ \dots$ el término que sigue es:", "C", r"$-9$",
         [(r"$-1$", r"suma $4$ en vez de restar"), (r"$-10$", r"resta $5$"), (r"$9$", r"olvida el signo")]),
    ],
    "8B-NUM-RAIZ": [
        ("06", "B", r"Aproximada a la décima, $\sqrt{30}$ es:", "B", r"$5{,}5$",
         [(r"$15$", r"divide por $2$"), (r"$5{,}3$", r"toma $30$ como $5^2+3$"), (r"$6{,}1$", r"aproxima por exceso sin comparar")]),
        ("10", "B", r"Calcula el valor de $\sqrt{25}+\sqrt{9}$.", "D", r"$8$",
         [(r"$\sqrt{34}$", r"suma los radicandos"), (r"$34$", r"suma los radicandos sin la raíz"), (r"$15$", r"multiplica las raíces")]),
        ("11", "B", r"Un cuadrado tiene $144$ cm$^2$ de área. Su perímetro es:", "A", r"$48$ cm",
         [(r"$12$ cm", r"da el lado en vez del perímetro"), (r"$36$ cm", r"divide el área por $4$"), (r"$576$ cm", r"multiplica el área por $4$")]),
        ("12", "B", r"Un terreno cuadrado de $400$ m$^2$ se cercará por su borde. ¿Cuántos metros de cerca se necesitan?", "C", r"$80$ m",
         [(r"$20$ m", r"da solo el lado"), (r"$100$ m", r"divide el área por $4$"), (r"$200$ m", r"divide el área por $2$")]),
        ("02", "B", r"El lado de un cuadrado de área $81$ m$^2$ mide:", "B", r"$9$ m",
         [(r"$40{,}5$ m", r"divide por $2$"), (r"$20{,}25$ m", r"divide por $4$"), (r"$6561$ m", r"eleva al cuadrado")]),
    ],
    "1M-NUM-RAC": [
        ("01", "B", r"¿Cuál de estos números está entre $\dfrac{1}{2}$ y $1$?", "C", r"$\dfrac{3}{4}$",
         [(r"$\dfrac{1}{3}$", r"cree que mayor denominador da mayor número"), (r"$\dfrac{5}{4}$", r"no compara con $1$"),
          (r"$\dfrac{2}{5}$", r"compara solo los numeradores")]),
        ("02", "B", r"Calcula $\dfrac{1}{2}+\dfrac{1}{3}$ y expresa el resultado como fracción irreducible.", "A", r"$\dfrac{5}{6}$",
         [(r"$\dfrac{2}{5}$", r"suma numeradores y denominadores"), (r"$\dfrac{1}{6}$", r"multiplica"),
          (r"$\dfrac{2}{6}$", r"suma solo los numeradores sobre el producto")]),
        ("02", "B", r"Calcula $\dfrac{3}{4}\cdot\dfrac{2}{9}$ y expresa el resultado como fracción irreducible.", "D", r"$\dfrac{1}{6}$",
         [(r"$\dfrac{5}{13}$", r"suma en lugar de multiplicar"), (r"$\dfrac{27}{8}$", r"multiplica en cruz"),
          (r"$\dfrac{6}{13}$", r"multiplica numeradores y suma denominadores")]),
        ("02", "B", r"Calcula $2-\dfrac{3}{5}$ y expresa el resultado como fracción irreducible.", "B", r"$\dfrac{7}{5}$",
         [(r"$-\dfrac{1}{5}$", r"resta $2-3$ en el numerador"), (r"$\dfrac{1}{5}$", r"resta $3-2$"),
          (r"$\dfrac{13}{5}$", r"suma en lugar de restar")]),
        ("03", "B", r"Calcula $\dfrac{\ \dfrac{1}{2}\ }{4}$ y expresa el resultado como fracción irreducible.", "A", r"$\dfrac{1}{8}$",
         [(r"$2$", r"multiplica $\dfrac{1}{2}$ por $4$"), (r"$\dfrac{1}{2}$", r"ignora el $4$"), (r"$8$", r"invierte el resultado")]),
        ("03", "B", r"Calcula el valor de $\dfrac{3}{\ \dfrac{1}{2}\ }$.", "C", r"$6$",
         [(r"$\dfrac{3}{2}$", r"multiplica por $\dfrac{1}{2}$"), (r"$\dfrac{1}{6}$", r"invierte el resultado"),
          (r"$\dfrac{5}{2}$", r"resta $3-\dfrac{1}{2}$")]),
        ("04", "B", r"$\dfrac{3}{4}$ escrito como decimal es:", "B", r"$0{,}75$",
         [(r"$0{,}34$", r"escribe numerador y denominador seguidos"), (r"$1{,}33$", r"divide $4:3$"), (r"$0{,}7$", r"aproxima mal")]),
        ("05", "B", r"$0{,}25$ escrito como fracción irreducible es:", "D", r"$\dfrac{1}{4}$",
         [(r"$\dfrac{25}{10}$", r"usa denominador $10$"), (r"$\dfrac{2}{5}$", r"lee las cifras como numerador y denominador"),
          (r"$\dfrac{25}{1000}$", r"usa demasiados ceros")]),
        ("05", "B", r"$0{,}\overline{3}$ escrito como fracción es:", "A", r"$\dfrac{1}{3}$",
         [(r"$\dfrac{3}{10}$", r"lo trata como decimal finito"), (r"$\dfrac{3}{100}$", r"cuenta mal las cifras"),
          (r"$\dfrac{1}{30}$", r"ubica mal la coma")]),
        ("05", "B", r"$1{,}2$ escrito como fracción irreducible es:", "C", r"$\dfrac{6}{5}$",
         [(r"$\dfrac{12}{100}$", r"usa un cero de más"), (r"$\dfrac{1}{2}$", r"lee $1$ y $2$ como fracción"),
          (r"$\dfrac{12}{5}$", r"no divide por $10$")]),
        ("06", "B", r"Calcula el valor de $0{,}\overline{3}+0{,}\overline{6}$.", "B", r"$1$",
         [(r"$0{,}9$", r"lo trata como decimal finito"), (r"$0{,}\overline{6}$", r"suma solo una vez el período"),
          (r"$0{,}\overline{18}$", r"multiplica los períodos")]),
        ("06", "B", r"Calcula el valor de $2\cdot0{,}\overline{4}$.", "D", r"$0{,}\overline{8}$",
         [(r"$0{,}8$", r"pierde el período"), (r"$0{,}\overline{6}$", r"suma $2$ en vez de multiplicar"),
          (r"$\dfrac{4}{9}$", r"no multiplica")]),
        ("07", "B", r"Una botella tiene $\dfrac{3}{4}$ L de jugo y se sirve la mitad. ¿Cuánto jugo queda en la botella?", "A", r"$\dfrac{3}{8}$ L",
         [(r"$\dfrac{1}{4}$ L", r"resta $\dfrac{3}{4}-\dfrac{1}{2}$"), (r"$\dfrac{3}{2}$ L", r"divide por $\dfrac{1}{2}$"),
          (r"$\dfrac{1}{2}$ L", r"toma la mitad de $1$ L")]),
        ("07", "B", r"Juan comió $\dfrac{1}{3}$ de una pizza y Ana $\dfrac{1}{4}$. ¿Qué fracción de la pizza comieron entre los dos?", "C", r"$\dfrac{7}{12}$",
         [(r"$\dfrac{2}{7}$", r"suma numeradores y denominadores"), (r"$\dfrac{1}{12}$", r"multiplica las fracciones"),
          (r"$\dfrac{5}{12}$", r"deja lo que sobra")]),
    ],
    "1M-NUM-POT": [
        ("09", "B", r"Calcula el valor de $\dfrac{2^5\cdot2^3}{2^6}$.", "A", r"$4$",
         [(r"$2$", r"resta mal los exponentes"), (r"$2^{14}$", r"suma todos los exponentes"), (r"$2^{\frac{15}{6}}$", r"multiplica los exponentes")]),
        ("11", "B", r"Calcula $(2\cdot10^3)\cdot(3\cdot10^4)$ y expresa el resultado en notación científica.", "C", r"$6\cdot10^7$",
         [(r"$6\cdot10^{12}$", r"multiplica los exponentes"), (r"$5\cdot10^7$", r"suma los coeficientes"),
          (r"$6\cdot10^1$", r"resta los exponentes")]),
        ("12", "B", r"Una colonia de bacterias se duplica cada hora. Si parte con $5$, ¿cuántas hay después de $3$ horas?", "D", r"$40$",
         [(r"$30$", r"suma $5\cdot2\cdot3$"), (r"$15$", r"multiplica $5\cdot3$"), (r"$125$", r"calcula $5^3$")]),
        ("13", "B", r"Una hoja se dobla por la mitad $4$ veces. ¿En cuántas capas queda?", "B", r"$16$",
         [(r"$8$", r"calcula $2\cdot4$"), (r"$4$", r"cuenta los dobleces"), (r"$32$", r"calcula $2^5$")]),
    ],
    "2M-NUM-REAL": [
        ("04", "B", r"¿Cuál de estos números es racional?", "C", r"$\sqrt{49}$",
         [(r"$\sqrt{2}$", r"no reconoce que $2$ no es cuadrado perfecto"), (r"$\sqrt{8}$", r"cree que $8$ es cuadrado perfecto"),
          (r"$\pi$", r"confunde $\pi$ con $3{,}14$")]),
        ("10", "B", r"¿Cuántos números reales hay entre $1$ y $2$?", "D", r"Infinitos",
         [(r"Ninguno", r"piensa solo en enteros"), (r"$9$", r"cuenta solo las décimas"), (r"$99$", r"cuenta solo las centésimas")]),
        ("13", "B", r"Un cuadrado tiene $2$ m$^2$ de área. ¿Qué tipo de número es la medida de su lado?", "A", r"Irracional",
         [(r"Entero", r"cree que $\sqrt{2}=1$"), (r"Racional periódico", r"confunde con decimal infinito periódico"),
          (r"Natural", r"cree que el lado es $2$")]),
    ],
    "2M-NUM-RAIZ": [
        ("06", "B", r"$3\sqrt{2}$ escrito como una sola raíz es:", "B", r"$\sqrt{18}$",
         [(r"$\sqrt{6}$", r"multiplica $3\cdot2$ sin elevar"), (r"$\sqrt{12}$", r"eleva el $2$ en vez del $3$"),
          (r"$\sqrt{36}$", r"eleva el producto")]),
        ("08", "B", r"Simplifica la expresión $\sqrt{3}\left(\sqrt{3}+1\right)$.", "C", r"$3+\sqrt{3}$",
         [(r"$3+1$", r"multiplica solo el primer término"), (r"$\sqrt{3}+1$", r"no multiplica"),
          (r"$9+\sqrt{3}$", r"calcula $\sqrt{3}\cdot\sqrt{3}=9$")]),
        ("11", "B", r"Para racionalizar $\dfrac{1}{\sqrt{5}-1}$ se amplifica por:", "A", r"$\sqrt{5}+1$",
         [(r"$\sqrt{5}-1$", r"amplifica por el mismo denominador"), (r"$\sqrt{5}$", r"lo trata como monomio"),
          (r"$5+1$", r"eleva solo la raíz")]),
        ("13", "B", r"La diagonal de un cuadrado de lado $3$ cm mide:", "D", r"$3\sqrt{2}$ cm",
         [(r"$6$ cm", r"suma los lados"), (r"$\sqrt{6}$ cm", r"calcula $\sqrt{3+3}$"), (r"$9$ cm", r"calcula el área")]),
        ("02", "B", r"Calcula el valor de la raíz $\sqrt[3]{5^3}$.", "B", r"$5$",
         [(r"$15$", r"multiplica $5\cdot3$"), (r"$125$", r"no aplica la raíz"), (r"$\sqrt{5}$", r"cambia el índice")]),
    ],
    "2M-NUM-POT": [
        ("03", "B", r"Calcula el valor de la potencia $27^{\frac{2}{3}}$.", "C", r"$9$",
         [(r"$18$", r"multiplica $27\cdot\dfrac{2}{3}$"), (r"$3$", r"solo extrae la raíz"), (r"$729$", r"solo eleva al cuadrado")]),
        ("04", "B", r"Calcula $9^{-\frac{1}{2}}$ y expresa el resultado como fracción irreducible.", "A", r"$\dfrac{1}{3}$",
         [(r"$-3$", r"interpreta el signo como negativo de la base"), (r"$3$", r"ignora el signo del exponente"),
          (r"$-\dfrac{9}{2}$", r"multiplica la base por el exponente")]),
        ("04", "B", r"Calcula $8^{-\frac{1}{3}}$ y expresa el resultado como fracción irreducible.", "D", r"$\dfrac{1}{2}$",
         [(r"$-2$", r"interpreta el signo como negativo de la base"), (r"$2$", r"ignora el signo del exponente"),
          (r"$-\dfrac{8}{3}$", r"multiplica la base por el exponente")]),
        ("07", "B", r"Calcula el valor de $5^{\frac{1}{2}}\cdot5^{\frac{1}{2}}$.", "B", r"$5$",
         [(r"$25$", r"multiplica las bases"), (r"$5^{\frac{1}{4}}$", r"multiplica los exponentes"), (r"$\sqrt{5}$", r"no suma los exponentes")]),
        ("09", "B", r"¿Cuál es mayor: $4^{\frac{1}{2}}$ o $8^{\frac{1}{3}}$?", "C", r"Son iguales",
         [(r"$4^{\frac{1}{2}}$", r"compara solo los exponentes"), (r"$8^{\frac{1}{3}}$", r"compara solo las bases"),
          (r"No se pueden comparar", r"no calcula las raíces")]),
        ("10", "B", r"Si $x^{\frac{1}{2}}=6$, entonces $x=$", "A", r"$36$",
         [(r"$3$", r"divide por $2$"), (r"$12$", r"multiplica por $2$"), (r"$\sqrt{6}$", r"extrae la raíz en vez de elevar")]),
        ("11", "B", r"Un cubo tiene $64$ cm$^3$ de volumen. Su arista, $64^{\frac{1}{3}}$, mide:", "D", r"$4$ cm",
         [(r"$8$ cm", r"calcula $64^{\frac{1}{2}}$"), (r"$21{,}3$ cm", r"divide por $3$"), (r"$16$ cm", r"divide por $4$")]),
    ],
    "2M-NUM-LOG": [
        ("09", "B", r"Calcula el valor de $\log_2 8+\log_2 4$.", "B", r"$5$",
         [(r"$12$", r"suma los argumentos"), (r"$6$", r"multiplica los logaritmos"), (r"$\log_2 12$", r"suma los argumentos dentro del logaritmo")]),
        ("10", "B", r"Por cambio de base, $\log_3 7$ es igual a:", "C", r"$\dfrac{\log 7}{\log 3}$",
         [(r"$\dfrac{\log 3}{\log 7}$", r"invierte la fracción"), (r"$\log 7-\log 3$", r"lo confunde con el logaritmo de un cociente"),
          (r"$\log\dfrac{7}{3}$", r"divide los argumentos")]),
        ("11", "B", r"Si $2^x=16$, entonces $x=$", "A", r"$4$",
         [(r"$8$", r"divide $16:2$"), (r"$14$", r"resta $16-2$"), (r"$32$", r"multiplica")]),
        ("11", "B", r"Si $\log_5 x=2$, entonces $x=$", "D", r"$25$",
         [(r"$10$", r"multiplica $5\cdot2$"), (r"$32$", r"calcula $2^5$"), (r"$7$", r"suma $5+2$")]),
        ("12", "B", r"Un capital se multiplica por $10$ cada década. ¿Cuántas décadas tarda en multiplicarse por $1000$?", "B", r"$3$",
         [(r"$100$", r"divide $1000:10$"), (r"$10$", r"cuenta los ceros mal"), (r"$990$", r"resta")]),
    ],
    "3M-NUM-COMP": [
        ("10", "B", r"Calcula $\dfrac{6+4i}{2}$ y expresa el resultado en la forma $a+bi$.", "C", r"$3+2i$",
         [(r"$3+4i$", r"divide solo la parte real"), (r"$6+2i$", r"divide solo la parte imaginaria"), (r"$5i$", r"suma las partes")]),
        ("11", "B", r"El inverso multiplicativo de $i$ es:", "A", r"$-i$",
         [(r"$i$", r"cree que $i\cdot i=1$"), (r"$1$", r"confunde con el neutro"), (r"$-1$", r"confunde con $i^2$")]),
        ("12", "B", r"Si $z+3i=5+7i$, entonces $z=$", "D", r"$5+4i$",
         [(r"$5+10i$", r"suma en vez de restar"), (r"$2+7i$", r"resta el $3$ a la parte real"), (r"$8+7i$", r"suma el $3$ a la parte real")]),
        ("13", "B", r"Las soluciones de $x^2+9=0$ son:", "B", r"$x=\pm3i$",
         [(r"$x=\pm3$", r"olvida que el radicando es negativo"), (r"$x=\pm9i$", r"no extrae la raíz"), (r"No tiene solución", r"solo piensa en los reales")]),
        ("14", "B", r"Dos impedancias $Z_1=3+2i$ y $Z_2=1+4i$ en serie se suman. La impedancia total es:", "A", r"$4+6i$",
         [(r"$3+8i$", r"multiplica las partes imaginarias"), (r"$10i$", r"suma todo como parte imaginaria"), (r"$4+6$", r"pierde la unidad imaginaria")]),
    ],
    "4M-NUM-FIN": [
        ("04", "B", r"$\$\,100{.}000$ al $10\%$ anual durante $2$ años. ¿Cuánto más da el interés compuesto que el simple?", "C", r"$\$\,1{.}000$",
         [(r"$\$\,0$", r"cree que dan lo mismo"), (r"$\$\,10{.}000$", r"da el interés de un año"), (r"$\$\,21{.}000$", r"da el interés compuesto total")]),
        ("06", "B", r"Una tasa de $1\%$ mensual con interés simple equivale a una tasa anual de:", "B", r"$12\%$",
         [(r"$1\%$", r"no multiplica por los meses"), (r"$100\%$", r"multiplica por $100$"), (r"$13\%$", r"suma $1+12$")]),
        ("07", "B", r"Según la regla del $72$, a una tasa de $8\%$ anual un capital se duplica en aproximadamente:", "D", r"$9$ años",
         [(r"$8$ años", r"copia la tasa"), (r"$576$ años", r"multiplica $72\cdot8$"), (r"$64$ años", r"resta $72-8$")]),
        ("10", "B", r"Un crédito se paga en $12$ cuotas de $\$\,50{.}000$. El total pagado es:", "A", r"$\$\,600{.}000$",
         [(r"$\$\,62{.}000$", r"suma $50{.}000+12{.}000$"), (r"$\$\,500{.}000$", r"multiplica por $10$"),
          (r"$\$\,4{.}167$", r"divide en vez de multiplicar")]),
        ("11", "B", r"Se pidió un crédito de $\$\,500{.}000$ y se pagaron $\$\,620{.}000$ en total. Los intereses fueron:", "C", r"$\$\,120{.}000$",
         [(r"$\$\,620{.}000$", r"confunde con el total"), (r"$\$\,1{.}120{.}000$", r"suma en vez de restar"),
          (r"$24\%$", r"da el porcentaje y no el monto")]),
    ],
}


def main():
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "numeros.json"), encoding="utf-8"))
    total = 0
    for c in cat["contenidos"]:
        ruta = os.path.join(RAIZ, c["carpeta"], "items.json")
        if not os.path.exists(ruta):
            continue
        doc = json.load(open(ruta, encoding="utf-8"))
        antes = len(doc["items"])
        doc["items"] = [i for i in doc["items"] if i.get("origen") != ORIGEN]
        nuevos = I.get(c["id"], [])
        if not nuevos and antes == len(doc["items"]):
            continue
        if nuevos:
            n = max(int(m.group(1)) for i in doc["items"] if (m := re.search(r"-SM(\d+)$", i["id"])))
            subs = {s["id"] for s in c["subtemas"]}
            for k, (sub, dif, enun, clave, ok, dis) in enumerate(nuevos, 1):
                sid = f"{c['id']}-{sub}"
                assert sid in subs, sid
                alts, errores, it = [None] * 4, {}, iter(dis)
                for j, L in enumerate("ABCD"):
                    if L == clave:
                        alts[j] = ok
                    else:
                        alts[j], errores[L] = next(it)
                assert len(set(alts)) == 4, (sid, alts)
                doc["items"].append({"id": f"{c['id']}-SM{n + k:02d}", "subtema": sid, "tipo": "seleccion_multiple",
                                     "dificultad": dif, "enunciado": enun, "alternativas": alts, "clave": clave,
                                     "errores": errores, "verificado": False, "origen": ORIGEN})
            total += len(nuevos)
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
    print(f"ítems agregados: {total}")


if __name__ == "__main__":
    main()
