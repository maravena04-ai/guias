"""Banco de ejercicios 1.º medio · Números racionales: operatoria y decimales."""
from fractions import Fraction as Q
from mp import F, M, D, P, C, FC, PER, fr, dec, tipo_decimal
from doc import Banco, calc

b = Banco(r"1.\textsuperscript{o} medio", "Números racionales (OA 1)",
          "Números racionales",
          "Operatoria simbólica, fracciones compuestas y representación decimal",
          "OA 1")

# 1. Combinadas con paréntesis y corchetes ----------------------------------
ex = [F(2, 3) - F(1, 2) * C(F(5, 6) - P(F(-1, 3))),
      C(F(3, 4) - F(1, 6)) / P(F(-7, 9)) + F(1, 2),
      F(-1, 2) * P(F(2, 5) - F(3, 4)) - F(3, 10) / P(-3),
      4 - P(F(1, 3) - F(13, 12)) / F(1, 2),
      2 * P(F(7, 3) - F(1, 6)) - P(F(5, 6) - F(10, 3)) * (-2),
      C(2 - P(F(1, 3) / F(5, 12) - P(F(5, 6) - F(1, 4)))) / F(5, 6),
      F(1, 2) / P(F(3, 5) - F(7, 15)) - F(3, 4) / P(F(1, 8) - F(7, 16)),
      P(F(-2, 3)) * P(F(-2, 3)) - F(4, 9) * C(1 - P(F(-1, 2))),
      M(1, 1, 2) - M(2, 3, 4) / P(M(1, 1, 4, -1)),
      C(F(-3, 5) + F(1, 4)) * C(F(2, 7) - F(3, 7) / F(3, 2))]
b.seccion("Operaciones combinadas con paréntesis y corchetes", "Resuelve paso a paso y expresa el resultado como fracción irreductible.",
          [calc(e) for e in ex], cols=2, cols_sol=4)

# 2. Fracciones compuestas --------------------------------------------------
ex = [FC(1, 1 - F(1, 3)),
      FC(F(2, 3) + F(1, 6), F(5, 4)),
      FC(1, 1 - FC(1, 1 + F(1, 2))),
      FC(F(3, 4) - 1, F(1, 2) + F(1, 8)),
      2 + FC(1, 2 + FC(1, 2)),
      FC(F(-1, 2) * F(4, 5), F(2, 3) - F(3, 2)),
      FC(1 - FC(1, 3), 1 + FC(1, 3)),
      1 - FC(1, 1 - FC(1, 1 - F(1, 2)))]
b.seccion("Fracciones compuestas", "Resuelve desde la fracción más interior hacia afuera.", [calc(e) for e in ex], cols=2, cols_sol=4)

# 3. Clasificación de decimales ---------------------------------------------
pares = [(4, 5), (8, 9), (11, 90), (15, 20), (5, 18), (19, 3), (231, 90), (7, 16), (2, 7), (-17, 12)]
it = [(rf"\mbox{{${fr(Q(n, d))}$}}", f"${dec(Q(n, d))}$, {tipo_decimal(Q(n, d))}") for n, d in pares]
b.seccion("Clasificación de números decimales", "Escribe cada fracción como decimal y clasifícalo en finito, periódico o semiperiódico.",
          it, cols=3, cols_sol=2)

# 4. Decimal a fracción -----------------------------------------------------
nums = [D("0,4"), D("2,15"), D("-1,54"), PER("3", "", "7"), PER("3", "", "51"), PER("1", "", "432"),
        PER("0", "", "9"), PER("2", "1", "8"), PER("3", "14", "2"), PER("0", "2", "68"),
        PER("5", "", "83", -1), PER("7", "4", "1", -1)]
it = [(f"\\mbox{{${n.l}$}}", f"${fr(n.v)}$") for n in nums]
b.seccion("Transformación de decimal a fracción", "Escribe cada decimal como fracción irreductible.", it, cols=3, cols_sol=4)

# 5. Operatoria con decimales periódicos -----------------------------------
ex = [PER("0", "", "3") + PER("0", "", "6"),
      PER("1", "", "2") - PER("0", "", "4"),
      PER("0", "", "6") * D("1,5"),
      PER("0", "1", "6") / PER("0", "", "3"),
      PER("2", "", "3") * 3 - PER("0", "", "9"),
      PER("0", "", "27") + PER("0", "", "72"),
      PER("1", "", "1") * PER("0", "", "9") + PER("0", "0", "5")]
it = [calc(e) for e in ex]
it.append((r"¿Es cierto que $0{,}\overline{9}=1$? Justifícalo transformando a fracción.",
           r"Sí: $0{,}\overline{9}=\dfrac{9}{9}=1$."))
b.seccion("Operatoria con decimales periódicos y semiperiódicos", "Transforma cada decimal a fracción y luego opera.", it, cols=2, cols_sol=3)

# 6. Densidad y orden -------------------------------------------------------
lst = [PER("0", "", "3"), D("0,33"), F(1, 3), PER("0", "3", "4"), D("0,3")]
it = [
    (r"Ordena de menor a mayor: \; $0{,}\overline{3}$, \; $0{,}33$, \; $\dfrac{3}{10}$, \; $0{,}3\overline{4}$, \; $\dfrac{17}{50}$.",
     r"$\dfrac{3}{10}<0{,}33<0{,}\overline{3}<0{,}34=\dfrac{17}{50}<0{,}3\overline{4}$"),
    (r"Encuentra tres números racionales entre $\dfrac{2}{5}$ y $\dfrac{3}{7}$.",
     r"Por ejemplo, con denominador $140$: $\dfrac{57}{140}$, $\dfrac{58}{140}$, $\dfrac{59}{140}$ (entre $\dfrac{56}{140}$ y $\dfrac{60}{140}$)."),
    (r"Calcula el promedio entre $-\dfrac{3}{4}$ y $\dfrac{5}{6}$. ¿Está entre ambos números?",
     r"$\left(-\dfrac{3}{4}+\dfrac{5}{6}\right):2=\dfrac{1}{24}$. Sí, el promedio siempre queda entre ambos."),
    (r"¿Cuántos números racionales hay entre $0{,}1$ y $0{,}2$? Justifica.",
     r"Infinitos: entre dos racionales distintos siempre hay otro (por ejemplo, su promedio)."),
    (r"¿Cuál es la fracción irreductible de denominador $15$ más cercana a $0{,}\overline{6}$ sin ser igual a ella?",
     r"$0{,}\overline{6}=\dfrac{10}{15}$; las más cercanas son $\dfrac{11}{15}$ (irreductible) y $\dfrac{9}{15}=\dfrac{3}{5}$ (no tiene denominador 15). Respuesta: $\dfrac{11}{15}$."),
]
b.seccion("Densidad y orden en los racionales", "", it, cols=1, cols_sol=1)

# 7. Problemas y desafíos ---------------------------------------------------
it = [
    (r"Un estanque contiene $\dfrac{1}{6}$ de su capacidad. Si se agregan $64$ litros llega a la mitad. ¿Cuál es su capacidad?",
     r"$\dfrac{1}{2}-\dfrac{1}{6}=\dfrac{1}{3}$ equivale a $64$ L: capacidad $192$ L."),
    (r"Se extrae $\dfrac{1}{4}$ del agua de un tanque lleno y luego $\dfrac{1}{3}$ de lo que queda. ¿Qué fracción del tanque sigue llena?",
     r"$\dfrac{3}{4}\cdot\dfrac{2}{3}=\dfrac{1}{2}$"),
    (r"La suma de tres fracciones es $\dfrac{3}{5}$. Dos de ellas son $\dfrac{3}{7}$ y $-\dfrac{1}{4}$. ¿Cuál es la tercera?",
     r"$\dfrac{3}{5}-\dfrac{3}{7}+\dfrac{1}{4}=\dfrac{59}{140}$"),
    (r"Un viaje de $750$ km tiene paradas al recorrer $\dfrac{5}{12}$ y $\dfrac{5}{6}$ de la ruta. ¿En qué kilómetros se detienen? ¿Cuántos km hay entre ambas paradas?",
     r"Km $312{,}5$ y km $625$; entre ellas hay $312{,}5$ km."),
    (r"Andrea gasta $\dfrac{2}{5}$ de su sueldo en arriendo, $\dfrac{1}{4}$ del resto en alimentación y le quedan $\$\,360{.}000$. ¿Cuál es su sueldo?",
     r"Queda $\dfrac{3}{5}\cdot\dfrac{3}{4}=\dfrac{9}{20}$ del sueldo: $360{.}000:\dfrac{9}{20}=\$\,800{.}000$."),
    (r"Una llave llena un estanque en $3$ horas y otra en $6$ horas. ¿Cuánto tardan juntas?",
     r"En una hora llenan $\dfrac{1}{3}+\dfrac{1}{6}=\dfrac{1}{2}$: tardan $2$ horas."),
    (r"\desafio Calcula $\dfrac{1}{1\cdot2}+\dfrac{1}{2\cdot3}+\dfrac{1}{3\cdot4}+\dots+\dfrac{1}{9\cdot10}$. (Pista: $\dfrac{1}{n(n+1)}=\dfrac{1}{n}-\dfrac{1}{n+1}$.)",
     r"La suma es telescópica: $1-\dfrac{1}{10}=\dfrac{9}{10}$."),
    (r"\desafio Encuentra la fracción generatriz de $0{,}\overline{142857}$ y explica qué observas.",
     r"$\dfrac{142857}{999999}=\dfrac{1}{7}$: el período de $\dfrac{1}{7}$ tiene $6$ cifras."),
]
b.seccion("Problemas y desafíos", "Plantea, resuelve y comprueba tu respuesta.", it, cols=1, cols_sol=1)

if __name__ == "__main__":
    assert Q(3, 10) < Q("0.33") < Q(1, 3) < Q(17, 50) < PER("0", "3", "4").v and Q(17, 50) == Q("0.34")
    assert Q(2, 5) < Q(57, 140) < Q(59, 140) < Q(3, 7)
    assert (Q(-3, 4) + Q(5, 6)) / 2 == Q(1, 24)
    assert Q(64) / (Q(1, 2) - Q(1, 6)) == 192
    assert Q(3, 5) - Q(3, 7) + Q(1, 4) == Q(59, 140)
    assert 750 * Q(5, 12) == Q(625, 2) and 750 * Q(5, 6) == 625
    assert 360000 / (Q(3, 5) * Q(3, 4)) == 800000
    assert sum(Q(1, n * (n + 1)) for n in range(1, 10)) == Q(9, 10)
    assert PER("0", "", "142857").v == Q(1, 7)
    open("../../salida/fabricas/banco_1m_racionales.tex", "w").write(b.latex())
    print("1M:", b.total(), "ejercicios")
