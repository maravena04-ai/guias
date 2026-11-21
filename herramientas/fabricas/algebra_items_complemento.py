"""algebra_items_complemento.py · Equilibra la mezcla de dificultad de los ítems de Álgebra (regla 9).

Cinco contenidos tenían la mezcla de ítems lejos de 35 % B, 45 % M y 20 % A: 1M-FACT y 1M-SIST con pocos B,
1M-PNOT con exceso de A, 3M-FEXP con pocos A y 4M-POT con pocos B. Este post-procesador les agrega ítems de
selección múltiple escritos a mano, marcados con "origen": "complemento". Si se vuelve a ejecutar, primero quita
los que agregó (es idempotente). Va después de las fábricas de nivel.

Cada ítem: (subtema, dificultad, enunciado, clave, alternativa correcta, [(distractor, error que lo produce) x3]).

Uso (desde la raíz):  python3 herramientas/fabricas/algebra_items_complemento.py"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from algebra_2m import RAIZ  # noqa: E402

ORIGEN = "complemento"
HAB = {"B": "Resolver problemas", "M": "Resolver problemas", "A": "Resolver problemas"}

I = {
    "1M-ALG-FACT": [
        ("03", "B", r"$ax+ay+bx+by$ se factoriza como:", "B", r"$(x+y)(a+b)$",
         [(r"$(a+x)(b+y)$", r"agrupa mal los términos"), (r"$ab(x+y)$", r"extrae solo una parte"),
          (r"$(a+b)+(x+y)$", r"suma los factores en vez de multiplicarlos")]),
        ("07", "B", r"$x^3+8$ es igual a:", "C", r"$(x+2)(x^2-2x+4)$",
         [(r"$(x+2)^3$", r"confunde con el cubo de un binomio"), (r"$(x+2)(x^2+2x+4)$", r"signo del término central"),
          (r"$(x+8)(x^2-8x+64)$", r"no extrae la raíz cúbica de $8$")]),
        ("08", "B", r"Al factorizar $2x^2+5x+3$ se obtiene:", "D", r"$(2x+3)(x+1)$",
         [(r"$(2x+1)(x+3)$", r"combina mal los factores: da $2x^2+7x+3$"), (r"$(x+3)(x+1)$", r"omite el coeficiente $2$"),
          (r"$2(x+3)(x+1)$", r"extrae $2$ de todos los términos")]),
        ("09", "B", r"$5x^2-20$ factorizado completamente es:", "A", r"$5(x+2)(x-2)$",
         [(r"$5(x^2-4)$", r"no termina de factorizar"), (r"$5(x-2)^2$", r"confunde con un cuadrado de binomio"),
          (r"$(x+2)(x-2)$", r"olvida el factor común $5$")]),
        ("02", "B", r"$x(a-b)+y(a-b)$ es igual a:", "C", r"$(a-b)(x+y)$",
         [(r"$(a-b)\cdot xy$", r"multiplica $x$ por $y$"), (r"$(a+b)(x+y)$", r"cambia el signo del binomio"),
          (r"$xy(a-b)^2$", r"multiplica todos los factores")]),
    ],
    "1M-ALG-PNOT": [
        ("01", "B", r"$(3x^2)(-2x^3)$ es:", "A", r"$-6x^5$",
         [(r"$-6x^6$", r"multiplica los exponentes"), (r"$x^5$", r"suma los coeficientes"), (r"$6x^5$", r"error de signo")]),
        ("02", "B", r"$x(x+5)$ es:", "D", r"$x^2+5x$",
         [(r"$x^2+5$", r"multiplica solo el primer término"), (r"$2x+5$", r"suma $x+x$"), (r"$x+5x$", r"no multiplica")]),
        ("03", "B", r"$(x+1)(2x+1)$ es:", "B", r"$2x^2+3x+1$",
         [(r"$2x^2+1$", r"olvida los productos cruzados"), (r"$2x^2+2x+1$", r"suma mal los términos centrales"),
          (r"$3x+2$", r"suma en vez de multiplicar")]),
        ("07", "B", r"¿Cuántos términos tiene el desarrollo de $(a+b)^3$?", "C", r"$4$",
         [(r"$3$", r"lo confunde con el cuadrado de binomio"), (r"$2$", r"eleva término a término"), (r"$6$", r"multiplica $2\cdot3$")]),
        ("08", "B", r"La fila $3$ del triángulo de Pascal es:", "D", r"$1,\ 3,\ 3,\ 1$",
         [(r"$1,\ 2,\ 1$", r"toma la fila $2$"), (r"$1,\ 4,\ 6,\ 4,\ 1$", r"toma la fila $4$"), (r"$1,\ 3,\ 1$", r"omite un término")]),
        ("04", "M", r"$(2x-3)^2$ es:", "A", r"$4x^2-12x+9$",
         [(r"$4x^2+9$", r"olvida el doble producto"), (r"$4x^2-6x+9$", r"no duplica el producto"),
          (r"$4x^2-12x-9$", r"signo del último término")]),
        ("05", "M", r"$(3a+5)(3a-5)$ es:", "C", r"$9a^2-25$",
         [(r"$9a^2+25$", r"signo del segundo cuadrado"), (r"$3a^2-25$", r"no eleva el coeficiente"),
          (r"$9a^2-30a-25$", r"agrega un doble producto")]),
        ("06", "M", r"$(x-4)(x+9)$ es:", "B", r"$x^2+5x-36$",
         [(r"$x^2-5x-36$", r"signo de la suma $-4+9$"), (r"$x^2+5x+36$", r"signo del producto"),
          (r"$x^2-36$", r"omite el término central")]),
        ("07", "M", r"$(x+2)^3$ es:", "D", r"$x^3+6x^2+12x+8$",
         [(r"$x^3+8$", r"eleva cada término"), (r"$x^3+6x^2+6x+8$", r"error en $3\cdot x\cdot2^2$"),
          (r"$x^3+2x^2+4x+8$", r"omite los coeficientes $3$")]),
        ("08", "M", r"El coeficiente de $x^2$ en el desarrollo de $(x+1)^4$ es:", "B", r"$6$",
         [(r"$4$", r"toma el segundo número de la fila"), (r"$1$", r"cree que todos los coeficientes son $1$"),
          (r"$12$", r"multiplica $4\cdot3$")]),
        ("03", "M", r"$(2x+3)(x-5)$ es:", "C", r"$2x^2-7x-15$",
         [(r"$2x^2-15$", r"olvida los productos cruzados"), (r"$2x^2+7x-15$", r"signo del término central"),
          (r"$2x^2-13x-15$", r"suma $-10x-3x$")]),
        ("02", "M", r"$-2a(a^2-3a+1)$ es:", "A", r"$-2a^3+6a^2-2a$",
         [(r"$-2a^3-6a^2-2a$", r"no aplica la regla de los signos"), (r"$-2a^3+6a^2+1$", r"no multiplica el último término"),
          (r"$-2a^2+6a-2$", r"no suma los exponentes")]),
        ("01", "M", r"$\left(-\dfrac{1}{2}x^2y\right)(4xy^3)$ es:", "D", r"$-2x^3y^4$",
         [(r"$-2x^2y^3$", r"no suma los exponentes"), (r"$2x^3y^4$", r"error de signo"),
          (r"$-\dfrac{1}{8}x^3y^4$", r"divide los coeficientes")]),
    ],
    "1M-ALG-SIST": [
        ("03", "B", r"En $\begin{cases}2x+y=3\\4x+2y=k\end{cases}$, ¿para qué valor de $k$ hay infinitas soluciones?", "A", r"$k=6$",
         [(r"$k=3$", r"no amplifica la ecuación"), (r"$k=2$", r"copia el coeficiente de $y$"), (r"Para ningún valor", r"no compara las razones")]),
        ("04", "B", r"Si $y=x+1$ y $x+y=7$, al sustituir $y$ se obtiene:", "C", r"$x+(x+1)=7$",
         [(r"$x+1=7$", r"olvida la $x$ de la segunda ecuación"), (r"$(x+1)+1=7$", r"reemplaza $x$ en vez de $y$"),
          (r"$x\cdot(x+1)=7$", r"multiplica en vez de sumar")]),
        ("05", "B", r"Al igualar $y=2x$ e $y=x+3$, el valor de $x$ es:", "B", r"$3$",
         [(r"$1$", r"despeja mal"), (r"$-3$", r"error de signo"), (r"$6$", r"da el valor de $y$")]),
        ("06", "B", r"En $\begin{cases}x+y=8\\x-y=2\end{cases}$, al sumar las ecuaciones se obtiene:", "D", r"$2x=10$",
         [(r"$2y=10$", r"suma mal las $y$"), (r"$2x=6$", r"resta en vez de sumar"), (r"$x=10$", r"no suma las $x$")]),
        ("06", "B", r"¿Cuál es la solución de $\begin{cases}x+y=8\\x-y=2\end{cases}$?", "A", r"$(5,3)$",
         [(r"$(3,5)$", r"intercambia $x$ e $y$"), (r"$(6,2)$", r"cumple solo la primera"), (r"$(4,4)$", r"cumple solo la primera")]),
        ("07", "B", r"Dos números suman $20$ y su diferencia es $4$. ¿Qué sistema representa la situación?", "C",
         r"$\begin{cases}x+y=20\\x-y=4\end{cases}$",
         [(r"$\begin{cases}x+y=4\\x-y=20\end{cases}$", r"intercambia los datos"),
          (r"$\begin{cases}x\cdot y=20\\x-y=4\end{cases}$", r"traduce «suman» como producto"),
          (r"$\begin{cases}x+y=20\\x=4y\end{cases}$", r"traduce «diferencia» como veces")]),
        ("05", "B", r"Para resolver por igualación $\begin{cases}x=3y\\x=y+4\end{cases}$, se plantea:", "B", r"$3y=y+4$",
         [(r"$3y+y=4$", r"suma las expresiones"), (r"$x=4$", r"toma solo una ecuación"), (r"$3y\cdot(y+4)=0$", r"multiplica")]),
    ],
    "3M-ALG-FEXP": [
        ("01", "A", r"Si $f(x)=a^x$ y $f(3)=\dfrac{1}{8}$, entonces $f(-2)$ es:", "C", r"$4$",
         [(r"$\dfrac{1}{4}$", r"no cambia el signo del exponente"), (r"$-4$", r"cree que la potencia es negativa"),
          (r"$\dfrac{1}{2}$", r"da el valor de la base")]),
        ("02", "A", r"¿Qué afirmación sobre $f(x)=\left(\dfrac{2}{3}\right)^x$ y $g(x)=\left(\dfrac{3}{2}\right)^x$ es correcta?", "A",
         r"Son simétricas respecto del eje $y$",
         [(r"Son simétricas respecto del eje $x$", r"confunde la reflexión"), (r"Ambas son crecientes", r"no compara la base con $1$"),
          (r"Se cortan en $(1,1)$", r"el punto común es $(0,1)$")]),
        ("05", "A", r"Un modelo $f(x)=C\cdot a^x$ cumple $f(1)=6$ y $f(3)=54$. ¿Cuánto vale $f(0)$?", "D", r"$2$",
         [(r"$6$", r"da $f(1)$"), (r"$3$", r"da el factor $a$"), (r"$18$", r"multiplica $6\cdot3$")]),
        ("06", "A", r"Un capital crece un $10\%$ anual. ¿En cuántos años completos supera por primera vez el $150\%$ del capital inicial?", "B",
         r"$5$ años",
         [(r"$4$ años", r"$1{,}1^4\approx1{,}46$ aún no supera $1{,}5$"), (r"$3$ años", r"subestima el crecimiento"),
          (r"$6$ años", r"cuenta un año de más")]),
        ("06", "A", r"Una cantidad disminuye un $20\%$ cada año. ¿Qué porcentaje del valor inicial queda después de $3$ años?", "C",
         r"$51{,}2\%$",
         [(r"$40\%$", r"resta $3\cdot20\%$"), (r"$48{,}8\%$", r"da lo que se perdió"), (r"$80\%$", r"aplica un solo año")]),
        ("07", "A", r"Una bacteria se duplica cada $20$ minutos. Si hay $500$, ¿cuántas habrá en $2$ horas?", "D", r"$32{.}000$",
         [(r"$3{.}000$", r"suma $500$ seis veces"), (r"$6{.}000$", r"multiplica por $2\cdot6$"),
          (r"$16{.}000$", r"cuenta $5$ duplicaciones")]),
        ("04", "A", r"La solución de $4^{x+1}=8^{x}$ es:", "B", r"$x=2$",
         [(r"$x=1$", r"iguala $x+1=x$ sin cambiar a base $2$"), (r"$x=-2$", r"error de signo al despejar"),
          (r"$x=\dfrac{1}{2}$", r"divide los exponentes")]),
    ],
    "4M-ALG-POT": [
        ("06", "B", r"¿Cuál de estas funciones es par?", "C", r"$f(x)=x^4$",
         [(r"$f(x)=x^3$", r"exponente impar"), (r"$f(x)=x^5$", r"exponente impar"), (r"$f(x)=x^{-1}$", r"exponente impar")]),
        ("07", "B", r"La gráfica de $f(x)=(x-3)^2$ se obtiene trasladando la de $y=x^2$:", "A", r"$3$ unidades a la derecha",
         [(r"$3$ unidades a la izquierda", r"lee el signo al revés"), (r"$3$ unidades hacia arriba", r"confunde con traslación vertical"),
          (r"$3$ unidades hacia abajo", r"confunde con traslación vertical")]),
        ("06", "B", r"¿Cuál es el dominio de $f(x)=x^{-2}$?", "D", r"$\mathbb{R}-\{0\}$",
         [(r"$\mathbb{R}$", r"no ve la división por $0$"), (r"$\left]0,+\infty\right[$", r"lo confunde con el recorrido"),
          (r"$\left[0,+\infty\right[$", r"lo confunde con $x^2$")]),
        ("07", "B", r"¿Cuáles son las asíntotas de $f(x)=\dfrac{1}{x}+2$?", "B", r"$x=0$ e $y=2$",
         [(r"$x=2$ e $y=0$", r"intercambia las traslaciones"), (r"$x=-2$ e $y=0$", r"traslada horizontalmente"),
          (r"$x=0$ e $y=0$", r"ignora la traslación")]),
        ("01", "A", r"Si $f(x)=ax^3$ y $f(2)=-24$, ¿cuánto vale $f(-1)$?", "C", r"$3$",
         [(r"$-3$", r"no considera que $(-1)^3=-1$"), (r"$24$", r"cambia solo el signo de $f(2)$"),
          (r"$-12$", r"divide $f(2)$ por $2$")]),
    ],
}


def main():
    cat = json.load(open(os.path.join(RAIZ, "curriculo", "algebra.json"), encoding="utf-8"))
    total = 0
    for c in cat["contenidos"]:
        ruta = os.path.join(RAIZ, c["carpeta"], "items.json")
        doc = json.load(open(ruta, encoding="utf-8"))
        # lo de algebra_graficos.py (origen "graficos") se aparta y vuelve al final, para no cambiar su numeración
        post = [i for i in doc["items"] if i.get("origen") == "graficos"]
        doc["items"] = [i for i in doc["items"] if i.get("origen") not in (ORIGEN, "graficos")]
        nuevos = I.get(c["id"], [])
        if nuevos:
            n = max(int(m.group(1)) for i in doc["items"] if (m := re.search(r"-SM(\d+)$", i["id"])))
            subs = {s["id"] for s in c["subtemas"]}
            for k, (sub, dif, enun, clave, ok, dis) in enumerate(nuevos, 1):
                sid = f"{c['id']}-{sub}"
                assert sid in subs, sid
                letras = "ABCD"
                alts, errores, it = [None] * 4, {}, iter(dis)
                for j, L in enumerate(letras):
                    if L == clave:
                        alts[j] = ok
                    else:
                        alts[j], errores[L] = next(it)
                doc["items"].append({"id": f"{c['id']}-SM{n + k:02d}", "subtema": sid, "tipo": "seleccion_multiple",
                                     "dificultad": dif, "enunciado": enun, "alternativas": alts, "clave": clave,
                                     "errores": errores, "habilidad": HAB[dif], "habilidad_verificada": False,
                                     "origen": ORIGEN})
            total += len(nuevos)
        doc["items"] += post
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=1)
    print(f"ítems agregados: {total}")


if __name__ == "__main__":
    main()
