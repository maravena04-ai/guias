"""Línea potencias: 7° base 10 · 8° base natural · 1°M base racional · 2°M exponente racional."""
from fractions import Fraction as Q
from mp import F, P, POW, POWQ, RAIZ, fr, dec, num, cientifica
from doc import Banco, calc
from ficha import Ficha
import bancos_150 as B150
from potencias_extra import extra_7b, extra_8b, extra_1m, extra_2m, extra_1m_b, extra_2m_b

S = lambda e: "$" + fr(e.v) + "$"


def pw(b, n):
    return POW(b, n)


CUADRADO_CUBO = r"""\begin{center}\begin{tikzpicture}[scale=0.45]
\foreach \i in {0,1,2} \foreach \j in {0,1,2} \draw[fill=mpazul!15] (\i,\j) rectangle +(1,1);
\node[below] at (1.5,-0.2) {$3^2=3\cdot3=9$};
\begin{scope}[xshift=7cm]
\foreach \x in {0,1,2} \foreach \y in {0,1,2} {\draw[fill=mprojo!12] (\x,\y) rectangle +(1,1);}
\foreach \x in {0,1,2} \draw[fill=mprojo!25] (\x,3)--(\x+0.6,3.6)--(\x+1.6,3.6)--(\x+1,3)--cycle;
\foreach \y in {0,1,2} \draw[fill=mprojo!35] (3,\y)--(3.6,\y+0.6)--(3.6,\y+1.6)--(3,\y+1)--cycle;
\node[below] at (1.8,-0.2) {$3^3=3\cdot3\cdot3=27$};
\end{scope}\end{tikzpicture}\end{center}"""

BACTERIAS = r"""\begin{center}\begin{tikzpicture}[scale=0.55]
\foreach \h/\n in {0/1,1/2,2/4,3/8} {\node at (\h*4,-1.2) {\small hora $\h$: $2^{\h}=\n$};
\foreach \k in {1,...,\n} \fill[mpazul!60] (\h*4-1.4+0.35*\k,0) circle (0.13);}
\end{tikzpicture}\end{center}"""

# ================================================================= 7° base 10
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"7.\textsuperscript{o} básico", "Potencias de base 10", "Potencias de base 10",
          "Potencias, valor posicional, operaciones y notación científica", "OA 5")
b.seccion("Potencias de base 10", "Calcula (1 a 6) o escribe como potencia de 10 (7 a 10).",
          [(f"$10^{{{n}}}$", f"${num(10**n)}$") for n in [2, 5, 0, 8, 1, 6]] +
          [(f"${num(10**n)}$", f"$10^{{{n}}}$") for n in [3, 7, 9, 4]], cols=3, cols_sol=4)
it = []
for n in [4528, 70306, 905040, 3001200]:
    s = str(n); L = len(s)
    terms = [f"{d}\\cdot10^{{{L-1-i}}}" for i, d in enumerate(s) if d != "0"]
    it.append((f"Descompón ${num(n)}$.", "$" + "+".join(terms) + "$"))
for parts in [[(6, 3), (2, 1), (5, 0)], [(4, 5), (7, 2)], [(1, 6), (3, 4), (8, 0)], [(9, 4), (9, 3), (9, 1)]]:
    lat = "+".join(f"{c}\\cdot10^{{{e}}}" for c, e in parts)
    it.append((f"Compón: ${lat}$", f"${num(sum(c*10**e for c, e in parts))}$"))
b.seccion("Descomposición y composición", "", it, cols=2, cols_sol=2)
ops = [("27", "\\cdot", 4), ("3,8", "\\cdot", 2), ("0,056", "\\cdot", 3), ("4,1", "\\cdot", 5), ("90000", ":", 3),
       ("7200", ":", 2), ("65", ":", 3), ("8", ":", 4), ("1,25", "\\cdot", 6), ("340000", ":", 5)]
it = []
for x, op, n in ops:
    v = Q(x.replace(",", ".")) * (10 ** n if op == "\\cdot" else Q(1, 10 ** n))
    xl = num(int(x)) if "," not in x else x.replace(",", "{,}")
    it.append((f"\\mbox{{${xl}{op}10^{{{n}}}$}}", f"${dec(v)}$"))
b.seccion("Multiplicación y división por potencias de 10", "Desplaza la coma tantos lugares como indica el exponente.", it, cols=3, cols_sol=4)
it = [(f"${num(n)}$", f"${cientifica(n)}$") for n in [45000, 8200000, 300000000, 19000, 6070000000, 512000]]
it += [(f"${m.replace(',', '{,}')}\\cdot10^{{{e}}}$", f"${dec(Q(m.replace(',', '.')) * 10**e)}$") for m, e in
       [("7", 3), ("2,5", 4), ("6,08", 6), ("1,9", 8), ("3,33", 2), ("9,1", 5)]]
b.seccion("Notación científica", "Escribe en notación científica (1 a 6) o en forma estándar (7 a 12).", it, cols=3, cols_sol=3)
b.seccion("Comparación", "", [
    (r"Ordena de menor a mayor: $3\cdot10^5$, \ $2\cdot10^6$, \ $9\cdot10^4$, \ $5{,}5\cdot10^5$.", r"$9\cdot10^4<3\cdot10^5<5{,}5\cdot10^5<2\cdot10^6$"),
    (r"¿Cuántas veces mayor es $10^7$ que $10^4$?", r"$10^3=1{.}000$ veces."),
    (r"¿Qué número es mayor, $8\cdot10^3$ o $1\cdot10^4$? Justifica.", r"$1\cdot10^4=10{.}000>8{.}000$."),
    (r"Completa: $4{.}500{.}000=4{,}5\cdot10^{\square}$", r"$6$")], cols=1, cols_sol=1)
b.seccion("Problemas en contexto", "Usa potencias de base 10 o notación científica.", [
    (r"La distancia media de la Tierra a la Luna es $384{.}400$ km. Escríbela en notación científica.", r"$3{,}844\cdot10^5$ km"),
    (r"Un cuerpo humano tiene unos $3\cdot10^{13}$ glóbulos rojos. Escribe esa cantidad en forma estándar.", r"$30{.}000{.}000{.}000{.}000$"),
    (r"Una fábrica produce $2{,}4\cdot10^4$ botellas al día. ¿Cuántas produce en $10^2$ días?", r"$2{,}4\cdot10^6=2{.}400{.}000$ botellas."),
    (r"Si $1$ km $=10^3$ m, ¿cuántos metros hay en $4{.}300$ km? Escríbelo en notación científica.", r"$4{,}3\cdot10^6$ m"),
    (r"Una persona parpadea unas $15{.}000$ veces al día. ¿Cuántas veces en $10^3$ días? Usa notación científica.", r"$1{,}5\cdot10^7$ veces."),
    (r"Un disco duro guarda $10^{12}$ bytes y una foto ocupa $10^6$ bytes. ¿Cuántas fotos caben?", r"$10^{12}:10^6=10^6=1{.}000{.}000$ fotos.")], cols=1, cols_sol=1)
extra_7b(b); B150.c150_7b_potencias10(b); b.guardar("banco_7b_potencias10")

# ================================================================= 8° base natural
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"8.\textsuperscript{o} básico", "Potencias (OA 3)", "Potencias",
          "Potencias de base y exponente natural: multiplicación y división", "OA 3")
b.seccion("Cálculo de potencias", "Calcula.", [calc(pw(x, n)) for x, n in
          [(4, 2), (8, 2), (11, 2), (15, 2), (3, 3), (6, 3), (7, 3), (9, 3), (2, 3), (10, 2)]], cols=4, cols_sol=5)
b.seccion("Escritura como potencia", "Escribe como potencia de exponente 2 o 3.", [
    (r"$5\cdot5\cdot5$", r"$5^3$"), (r"$12\cdot12$", r"$12^2$"), (r"$64$ (exponente 3)", r"$4^3$"),
    (r"$81$ (exponente 2)", r"$9^2$"), (r"$1{.}000$ (exponente 3)", r"$10^3$"), (r"$125$", r"$5^3$")], cols=3, cols_sol=3)
it = []
for (x, m, n) in [(2, 1, 2), (3, 2, 1), (5, 1, 1), (10, 1, 2), (4, 1, 2), (6, 1, 1)]:
    it.append((f"$ {x}^{{{m}}}\\cdot{x}^{{{n}}}$", f"${x}^{{{m+n}}}={num(x**(m+n))}$"))
for (x, y, n) in [(2, 5, 2), (3, 2, 3), (4, 5, 3), (2, 7, 2)]:
    it.append((f"${x}^{{{n}}}\\cdot{y}^{{{n}}}$", f"$({x}\\cdot{y})^{{{n}}}={x*y}^{{{n}}}={num((x*y)**n)}$"))
b.seccion("Multiplicación de potencias", "Escribe como una sola potencia y calcula.", it, cols=2, cols_sol=2)
it = []
for (x, m, n) in [(3, 3, 1), (7, 3, 2), (10, 3, 1), (2, 3, 3), (5, 2, 1), (9, 3, 2)]:
    it.append((f"${x}^{{{m}}}:{x}^{{{n}}}$", f"${x}^{{{m-n}}}={num(x**(m-n))}$"))
for (x, y, n) in [(15, 5, 2), (8, 2, 3), (36, 12, 2), (100, 25, 3)]:
    it.append((f"${x}^{{{n}}}:{y}^{{{n}}}$", f"$({x}:{y})^{{{n}}}={x//y}^{{{n}}}={num((x//y)**n)}$"))
b.seccion("División de potencias", "Escribe como una sola potencia y calcula.", it, cols=2, cols_sol=2)
b.seccion("Operaciones combinadas", "Calcula respetando la prioridad: primero las potencias.", [calc(e) for e in [
    pw(2, 3) + pw(3, 2), pw(5, 2) - pw(2, 3) * 2, pw(10, 2) / pw(5, 2) + pw(1, 3), P(F(2) + 3) ** 1 * pw(2, 2) if False else pw(P(F(2) + 3), 2) - pw(2, 2) - pw(3, 2),
    pw(4, 3) / pw(4, 2) * pw(3, 2), 3 * pw(2, 3) - 2 * pw(3, 2)]], cols=2, cols_sol=3)
b.seccion("Problemas", "", [
    (r"Una baldosa cuadrada mide $30$ cm de lado. ¿Cuál es su área?", r"$30^2=900$ cm$^2$"),
    (r"Un estanque cúbico mide $2$ m de arista. ¿Cuál es su volumen? ¿Cuántos litros caben si $1$ m$^3=1{.}000$ L?", r"$2^3=8$ m$^3$; $8{.}000$ L."),
    (r"Un cultivo de bacterias se triplica cada hora. Si parte con $1$, ¿cuántas hay a las $3$ horas?", r"$3^3=27$"),
    (r"¿Cuál es el lado de un cuadrado de área $121$ cm$^2$?", r"$11$ cm, porque $11^2=121$."),
    (r"Explica por qué $2^3\cdot2^2$ no es igual a $4^5$.", r"$2^3\cdot2^2=2^5=32$; se suman exponentes pero la base se conserva, y $4^5=1{.}024$."),
    (r"Un cubo de $3$ cm de arista se pinta por fuera y se corta en cubitos de $1$ cm. ¿Cuántos cubitos hay? ¿Cuántos no tienen pintura?", r"$3^3=27$ cubitos; solo el central queda sin pintura: $1$.")], cols=1, cols_sol=1)
extra_8b(b); B150.c150_8b_potencias(b); b.guardar("banco_8b_potencias")

# ================================================================= 1°M base racional, exponente entero
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"1.\textsuperscript{o} medio", "Potencias (OA 2)", "Potencias",
          "Potencias de base racional y exponente entero, propiedades y notación científica", "OA 2")
b.seccion("Potencias de base racional", "Calcula.", [calc(pw(x, n)) for x, n in
          [(F(3, 5), 2), (F(-2, 3), 3), (F(-1, 2), 4), (F(-1, 2), 5), (F(5, 4), 3), (F(-4, 7), 2), (F(1, 3), 4), (F(-10, 3), 3)]] +
          [(r"\mbox{$-\left(\dfrac{2}{3}\right)^2$}", r"$-\dfrac{4}{9}$"), (r"\mbox{$\left(-\dfrac{2}{3}\right)^2$}", r"$\dfrac{4}{9}$")], cols=4, cols_sol=5)
b.seccion("Exponente cero y negativo", "Calcula.", [calc(pw(x, n)) for x, n in
          [(2, -4), (5, -3), (10, -2), (F(1, 3), -2), (F(3, 4), -3), (F(-2, 5), -2), (F(-1, 6), -1), (F(-3), -3), (F(7, 8), 0), (F(-6, 11), -1)]],
          cols=4, cols_sol=5)
props = [(r"$3^4\cdot3^{-6}$", Q(3) ** -2), (r"$2^{-3}:2^{-5}$", Q(2) ** 2), (r"$(5^{-1})^{2}$", Q(5) ** -2),
         (r"$\left(\dfrac{2}{3}\right)^{3}\cdot\left(\dfrac{2}{3}\right)^{-1}$", Q(2, 3) ** 2),
         (r"$\left(\dfrac{1}{4}\right)^{-2}:\left(\dfrac{1}{4}\right)^{-1}$", Q(4)), (r"$\dfrac{7^{5}\cdot7^{-3}}{7^{4}}$", Q(7) ** -2),
         (r"$(0{,}2)^{3}\cdot5^{3}$", Q(1)), (r"$\left[\left(-\dfrac{1}{2}\right)^{2}\right]^{-3}$", Q(64)),
         (r"$\dfrac{(2^{3})^{2}\cdot2^{-4}}{2^{-1}}$", Q(8)), (r"$6^{-2}\cdot3^{2}\cdot2^{2}$", Q(1))]
b.seccion("Propiedades de las potencias", "Reduce a una sola potencia y calcula.", [(e, f"${fr(v)}$") for e, v in props], cols=2, cols_sol=5)
it = [(f"${dec(Q(x))}$".replace(".", "{.}") if False else f"${dec(Q(x))}$", f"${cientifica(Q(x))}$") for x in
      ["0.0007", "0.0000415", "0.0123", "830000000"]]
it += [(r"$(4\cdot10^{-3})\cdot(2\cdot10^{6})$", r"$8\cdot10^{3}$"), (r"$(9\cdot10^{8}):(3\cdot10^{-2})$", r"$3\cdot10^{10}$"),
       (r"$(5\cdot10^{-4})\cdot(6\cdot10^{-3})$", r"$3\cdot10^{-6}$"), (r"$(1{,}2\cdot10^{5}):(4\cdot10^{9})$", r"$3\cdot10^{-5}$")]
b.seccion("Notación científica", "Escribe en notación científica u opera y expresa el resultado en notación científica.", it, cols=2, cols_sol=4)
b.seccion("Operaciones combinadas", "Calcula.", [calc(e) for e in [
    pw(F(1, 2), -2) + pw(F(2), -1), pw(F(-1, 3), 2) * pw(3, 3) - pw(2, 0), pw(F(2, 3), -1) - pw(F(3, 2), 2),
    P(pw(5, -1) + pw(2, -1)) * 10, pw(F(-1, 2), 3) / pw(F(1, 4), 2), pw(F(3, 5), -2) * pw(F(3, 5), 3) + pw(F(2, 5), 1)]], cols=2, cols_sol=3)
b.seccion("Problemas de crecimiento y decrecimiento", "", [
    (r"Una población de $5{.}000$ insectos se duplica cada semana. ¿Cuántos hay en $5$ semanas?", r"$5{.}000\cdot2^5=160{.}000$"),
    (r"Un auto de $\$\,16{.}000{.}000$ conserva $\dfrac{3}{4}$ de su valor cada año. ¿Cuánto vale a los $2$ años?", r"$16{.}000{.}000\cdot\left(\dfrac{3}{4}\right)^2=\$\,9{.}000{.}000$"),
    (r"Una pelota cae de $81$ cm y rebota a $\dfrac{2}{3}$ de la altura anterior. ¿Altura del cuarto rebote?", r"$81\cdot\left(\dfrac{2}{3}\right)^4=16$ cm"),
    (r"Un virus mide $1{,}2\cdot10^{-7}$ m y una bacteria $3\cdot10^{-6}$ m. ¿Cuántas veces mayor es la bacteria?", r"$\dfrac{3\cdot10^{-6}}{1{,}2\cdot10^{-7}}=25$ veces."),
    (r"Un medicamento de $800$ mg pierde la mitad cada $6$ h. ¿Cuánto queda a las $30$ h?", r"$800\cdot\left(\dfrac{1}{2}\right)^5=25$ mg"),
    (r"\desafio ¿Para qué valor de $n$ se cumple $\left(\dfrac{1}{3}\right)^{n}=81$?", r"$81=3^4=\left(\dfrac{1}{3}\right)^{-4}$: $n=-4$.")], cols=1, cols_sol=1)
extra_1m(b); extra_1m_b(b); B150.c150_1m_potencias(b); b.guardar("banco_1m_potencias")

# ================================================================= 2°M exponente racional
# Ficha: ver fichas_*.py (versión ampliada v3).

b = Banco(r"2.\textsuperscript{o} medio", "Potencias (OA 2)", "Potencias de exponente racional",
          "Exponente fraccionario, conversión con raíces y propiedades", "OA 2")
vals = [(36, 1, 2), (125, 1, 3), (16, 1, 4), (243, 1, 5), (F(1, 64), 1, 3), (F(25, 49), 1, 2), (8, 4, 3), (9, 3, 2),
        (16, 5, 4), (F(27, 8), 2, 3), (F(1, 32), 3, 5), (1000, 2, 3)]
b.seccion("Cálculo de potencias de exponente racional", "Calcula.", [calc(POWQ(x, m, n)) for x, m, n in vals], cols=4, cols_sol=6)
neg = [(r"$4^{-\frac{1}{2}}$", Q(1, 2)), (r"$27^{-\frac{1}{3}}$", Q(1, 3)), (r"$8^{-\frac{2}{3}}$", Q(1, 4)), (r"$\left(\dfrac{9}{4}\right)^{-\frac{3}{2}}$", Q(8, 27)),
       (r"$32^{-\frac{4}{5}}$", Q(1, 16)), (r"$\left(\dfrac{1}{81}\right)^{-\frac{1}{4}}$", Q(3))]
b.seccion("Exponente racional negativo", "Calcula.", [(e, f"${fr(v)}$") for e, v in neg], cols=3, cols_sol=6)
conv = [(r"$\sqrt[3]{5}$", r"$5^{\frac{1}{3}}$"), (r"$\sqrt{7^3}$", r"$7^{\frac{3}{2}}$"), (r"$\sqrt[5]{x^2}$", r"$x^{\frac{2}{5}}$"),
        (r"$\dfrac{1}{\sqrt[4]{a}}$", r"$a^{-\frac{1}{4}}$"), (r"$2^{\frac{3}{4}}$", r"$\sqrt[4]{2^3}=\sqrt[4]{8}$"), (r"$6^{\frac{1}{2}}$", r"$\sqrt{6}$"),
        (r"$y^{\frac{7}{3}}$", r"$\sqrt[3]{y^7}$"), (r"$10^{-\frac{2}{5}}$", r"$\dfrac{1}{\sqrt[5]{100}}$")]
b.seccion("Conversión entre raíces y potencias", "Escribe como potencia (1 a 4) o como raíz (5 a 8).", conv, cols=4, cols_sol=4)
pr = [(r"$7^{\frac{1}{4}}\cdot7^{\frac{3}{4}}$", r"$7$"), (r"$2^{\frac{5}{3}}:2^{\frac{2}{3}}$", r"$2$"), (r"$\left(25^{\frac{1}{4}}\right)^{2}$", r"$5$"),
      (r"$\left(8^{\frac{2}{3}}\right)^{\frac{3}{2}}$", r"$8$"), (r"$\sqrt{3}\cdot\sqrt[4]{3}$", r"$3^{\frac{3}{4}}$"), (r"$\sqrt[3]{\sqrt{64}}$", r"$2$"),
      (r"$\dfrac{5^{\frac{3}{2}}\cdot5^{\frac{1}{2}}}{5}$", r"$5$"), (r"$\left(\dfrac{4}{9}\right)^{\frac{1}{2}}\cdot\left(\dfrac{27}{8}\right)^{\frac{1}{3}}$", r"$1$")]
b.seccion("Propiedades", "Reduce aplicando propiedades y calcula si es posible.", pr, cols=2, cols_sol=4)
b.seccion("Problemas", "", [
    (r"Un cubo tiene volumen $512$ cm$^3$. ¿Cuánto mide su arista?", r"$512^{\frac{1}{3}}=8$ cm"),
    (r"El área de un cuadrado es $\dfrac{81}{16}$ m$^2$. ¿Cuánto mide su lado?", r"$\dfrac{9}{4}=2{,}25$ m"),
    (r"Si $x^{\frac{3}{2}}=64$ con $x>0$, ¿cuánto vale $x$?", r"$x=64^{\frac{2}{3}}=16$"),
    (r"Ordena de menor a mayor: $27^{\frac{2}{3}}$, \ $16^{\frac{3}{4}}$, \ $4^{\frac{3}{2}}$, \ $32^{\frac{2}{5}}$.", r"$32^{\frac{2}{5}}=4<16^{\frac{3}{4}}=8=4^{\frac{3}{2}}<27^{\frac{2}{3}}=9$"),
    (r"Una colonia crece según $N=100\cdot4^{\frac{t}{2}}$ ($t$ en horas). ¿Cuántos individuos hay a las $3$ horas?", r"$100\cdot4^{\frac{3}{2}}=100\cdot8=800$"),
    (r"\desafio Escribe $\sqrt{2\sqrt{2}}$ como potencia de base $2$.", r"$\left(2\cdot2^{\frac{1}{2}}\right)^{\frac{1}{2}}=2^{\frac{3}{4}}$")], cols=1, cols_sol=1)
extra_2m(b); extra_2m_b(b); B150.c150_2m_potencias_racionales(b); b.guardar("banco_2m_potencias_racionales")

if __name__ == "__main__":
    assert all(POWQ(x, m, n).exacto for x, m, n in vals)
    assert Q(2, 3) ** -1 - Q(3, 2) ** 2 == Q(-3, 4)
    assert 16000000 * Q(3, 4) ** 2 == 9000000 and 81 * Q(2, 3) ** 4 == 16
