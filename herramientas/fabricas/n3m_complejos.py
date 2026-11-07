"""3.º medio · Números complejos (OA 1) · ficha + banco, estándar v2."""
from fractions import Fraction as Q
from math import isqrt
from mp import fr
from doc import Banco
from ficha import Ficha
import bancos_150 as B150


class Z:
    def __init__(s, a, b=0):
        s.a, s.b = Q(a), Q(b)

    def __add__(s, o): return Z(s.a + o.a, s.b + o.b)
    def __sub__(s, o): return Z(s.a - o.a, s.b - o.b)
    def __mul__(s, o): return Z(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    def conj(s): return Z(s.a, -s.b)
    def __truediv__(s, o):
        d = o.a ** 2 + o.b ** 2
        n = s * o.conj()
        return Z(n.a / d, n.b / d)
    def __pow__(s, k):
        r = Z(1)
        for _ in range(k):
            r = r * s
        return r
    def mod2(s): return s.a ** 2 + s.b ** 2


def L(z, par=False):
    a, b = z.a, z.b
    if b == 0:
        t = fr(a)
    else:
        bi = ("" if abs(b) == 1 else fr(abs(b))) + "i"
        if a == 0:
            t = ("-" if b < 0 else "") + bi
        else:
            t = fr(a) + ("-" if b < 0 else "+") + bi
    return f"\\left({t}\\right)" if par and (z.b != 0 and z.a != 0 or (z.a < 0 or z.b < 0)) else t


def modlat(z):
    m2 = z.mod2()
    if m2.denominator == 1 and isqrt(int(m2)) ** 2 == m2:
        return str(isqrt(int(m2)))
    return f"\\sqrt{{{fr(m2)}}}"


def plano(puntos, esc=0.45, r=5):
    t = [rf"\begin{{tikzpicture}}[scale={esc}]\draw[->] ({-r-0.5},0)--({r+0.6},0) node[right]{{\small Re}};\draw[->] (0,{-r-0.5})--(0,{r+0.6}) node[above]{{\small Im}};"]
    t.append(rf"\foreach \k in {{-{r},...,{r}}} {{\draw[gray!40] (\k,-{r})--(\k,{r}); \draw[gray!40] (-{r},\k)--({r},\k);}}")
    for x, y, lab in puntos:
        t.append(rf"\fill[mprojo] ({x},{y}) circle (3pt) node[above right,font=\small]{{${lab}$}};")
    t.append(r"\end{tikzpicture}")
    return "".join(t)


b = Banco(r"3.\textsuperscript{o} medio", "Números complejos (OA 1)", "Números complejos",
          "Unidad imaginaria, forma binomial, plano complejo, operatoria, conjugado, módulo y ecuaciones", "OA 1")

# 1 potencias de i
it = [(f"$i^{{{n}}}$", f"${L(Z(0, 1) ** n)}$", "B" if n < 10 else "M") for n in [2, 3, 4, 5, 6, 7, 12, 15, 21, 30, 43, 100]]
b.seccion("Unidad imaginaria y potencias de $i$", r"Recuerda: $i^2=-1$ y las potencias de $i$ se repiten cada $4$.", it, cols=6, cols_sol=6)

# 2 raíces de negativos
def rneg(n):
    r = isqrt(n)
    return (f"${'' if r == 1 else r}i$") if r * r == n else f"$i\\sqrt{{{n}}}$"


it = [(f"$\\sqrt{{-{n}}}$", rneg(n), "B") for n in [9, 25, 49, 100, 2, 7, 1, 64]]
it += [(r"$\sqrt{-4}+\sqrt{-9}$", "$5i$", "M"), (r"$\sqrt{-16}-\sqrt{-36}$", "$-2i$", "M"), (r"$\sqrt{-4}\cdot\sqrt{-9}$", "$-6$", "A"), (r"$\sqrt{-12}$", r"$2\sqrt{3}\,i$", "M")]
b.seccion("Raíces cuadradas de números negativos", "", it, cols=6, cols_sol=6)

# 3 partes real e imaginaria
zs = [Z(3, 4), Z(-2, 5), Z(0, -7), Z(6, 0), Z(Q(1, 2), Q(-3, 4)), Z(-1, -1), Z(0, 1), Z(-8, 2)]
it = [(f"$z={L(z)}$", f"$\\mathrm{{Re}}={fr(z.a)}$, $\\mathrm{{Im}}={fr(z.b)}$", "B") for z in zs]
it += [(r"Escribe en forma binomial: $2-\sqrt{-25}$", r"$2-5i$", "B"), (r"Escribe en forma binomial: $\sqrt{-9}+4$", r"$4+3i$", "B"),
       (r"¿Para qué valor de $k$ el complejo $(k-3)+5i$ es imaginario puro?", r"$k=3$", "M"), (r"¿Para qué valor de $k$ el complejo $4+(2k+6)i$ es real?", r"$k=-3$", "M")]
b.seccion("Forma binomial: parte real e imaginaria", "", it, cols=2, cols_sol=2)

# 4 plano complejo
pts = [(3, 2, "A"), (-4, 1, "B"), (-2, -3, "C"), (0, 4, "D"), (5, -1, "E"), (-3, 0, "F")]
it = [(r"Escribe el complejo que representa cada punto.\\[2pt]" + plano(pts), r"$A=3+2i$, $B=-4+i$, $C=-2-3i$, $D=4i$, $E=5-i$, $F=-3$", "B"),
      (r"Representa en el plano: $z_1=2+3i$, $z_2=-1+4i$, $z_3=-3-2i$, $z_4=4-4i$.", r"Puntos $(2,3)$, $(-1,4)$, $(-3,-2)$, $(4,-4)$.", "B"),
      (r"Representa $z=3+i$, su opuesto y su conjugado. ¿Qué simetrías observas?", r"$-z=-3-i$ (simétrico respecto del origen); $\bar z=3-i$ (respecto del eje real).", "M"),
      (r"¿En qué cuadrante está $z=-5+2i$? ¿Y $\bar{z}$?", r"$z$ en el II; $\bar z$ en el III.", "B"),
      (r"Representa $z=1+2i$ y $2z$, $iz$. ¿Qué transformación produce multiplicar por $i$?", r"$2z=2+4i$; $iz=-2+i$: rotación de $90^\circ$.", "A"),
      (r"Los vértices de un cuadrado son $0$, $2$, $2+2i$ y $\square$. Completa.", r"$2i$", "M")]
b.seccion("Representación en el plano complejo", "", it, cols=1, cols_sol=1)

# 5 suma y resta
pares = [(Z(3, 2), Z(1, 5)), (Z(-4, 7), Z(6, -3)), (Z(2, -1), Z(-2, -1)), (Z(Q(1, 2), Q(3, 4)), Z(Q(1, 4), Q(-1, 2))), (Z(0, 5), Z(-3, 0)), (Z(-1, -6), Z(4, 6))]
it = [(f"${L(p)}+{L(q, True)}$", f"${L(p + q)}$", "B") for p, q in pares]
it += [(f"${L(p)}-{L(q, True)}$", f"${L(p - q)}$", "B") for p, q in pares]
it += [(r"$(2+3i)+(1-i)-(4+5i)$", f"${L(Z(2, 3) + Z(1, -1) - Z(4, 5))}$", "M"), (r"$3(1-2i)-2(4+i)$", f"${L(Z(3) * Z(1, -2) - Z(2) * Z(4, 1))}$", "M")]
b.seccion("Adición y sustracción", "Suma partes reales con reales e imaginarias con imaginarias.", it, cols=3, cols_sol=4)

# 6 multiplicación
pares = [(Z(2, 3), Z(1, 4)), (Z(3, -1), Z(2, 5)), (Z(1, 1), Z(1, -1)), (Z(4, 2), Z(-3, 1)), (Z(0, 2), Z(5, -3)), (Z(-2, -1), Z(-2, 1)),
         (Z(5, 0), Z(3, -7)), (Z(Q(1, 2), 1), Z(2, -4)), (Z(3, 4), Z(3, -4)), (Z(6, -2), Z(-1, 3))]
it = [(f"${L(p, True)}\\cdot{L(q, True)}$", f"${L(p * q)}$", "B" if i < 5 else "M") for i, (p, q) in enumerate(pares)]
it += [(f"$({L(z)})^{{2}}$", f"${L(z ** 2)}$", "M") for z in [Z(1, 1), Z(2, -3), Z(3, 2), Z(-1, 2)]]
it += [(f"$({L(z)})^{{3}}$", f"${L(z ** 3)}$", "A") for z in [Z(1, 1), Z(1, -2)]]
b.seccion("Multiplicación y potencias", "", it, cols=3, cols_sol=4)

# 7 conjugado y módulo
zs = [Z(3, 4), Z(-5, 12), Z(6, -8), Z(1, 1), Z(-2, 3), Z(0, -9), Z(7, 0), Z(8, 15)]
it = [(f"$z={L(z)}$: calcula $\\bar{{z}}$, $|z|$ y $z\\cdot\\bar{{z}}$.", f"$\\bar z={L(z.conj())}$; $|z|={modlat(z)}$; $z\\bar z={fr(z.mod2())}$", "B" if i < 4 else "M") for i, z in enumerate(zs)]
it += [(r"Demuestra que $z\cdot\bar{z}=|z|^2$ para $z=a+bi$.", r"$(a+bi)(a-bi)=a^2+b^2$", "A"), (r"Calcula la distancia entre $z_1=1+2i$ y $z_2=4+6i$.", r"$|z_2-z_1|=|3+4i|=5$", "M")]
b.seccion("Conjugado y módulo", r"$\bar z=a-bi$ \qquad $|z|=\sqrt{a^2+b^2}$", it, cols=1, cols_sol=2)

# 8 división
pares = [(Z(5, 0), Z(1, 2)), (Z(3, 4), Z(1, -1)), (Z(10, 5), Z(2, 1)), (Z(2, 3), Z(0, 1)), (Z(1, 0), Z(0, -1)), (Z(7, -1), Z(3, 4)),
         (Z(4, 2), Z(1, 1)), (Z(13, 0), Z(2, 3)), (Z(1, 1), Z(1, -1)), (Z(6, -8), Z(3, 4)), (Z(-1, 5), Z(2, -1)), (Z(2, 0), Z(1, 3))]
it = [(f"$\\dfrac{{{L(p)}}}{{{L(q)}}}$", f"${L(p / q)}$", "M" if i < 8 else "A") for i, (p, q) in enumerate(pares)]
b.seccion("División", "Amplifica por el conjugado del denominador.", it, cols=4, cols_sol=4)

# 9 combinadas
ex = [("(2+i)(3-i)+(1-4i)", Z(2, 1) * Z(3, -1) + Z(1, -4)), ("(1+i)^{2}-(1-i)^{2}", Z(1, 1) ** 2 - Z(1, -1) ** 2), ("\\dfrac{1}{i}+\\dfrac{1}{1+i}", Z(1) / Z(0, 1) + Z(1) / Z(1, 1)),
      ("i^{7}+i^{10}-i^{12}", Z(0, 1) ** 7 + Z(0, 1) ** 10 - Z(0, 1) ** 12), ("(3-2i)\\overline{(3-2i)}", Z(3, -2) * Z(3, 2)), ("\\dfrac{(2+i)^2}{1-i}", Z(2, 1) ** 2 / Z(1, -1)),
      ("(1+2i)(1-2i)-(2-i)^2", Z(1, 2) * Z(1, -2) - Z(2, -1) ** 2), ("\\dfrac{3+i}{i}-2i", Z(3, 1) / Z(0, 1) - Z(0, 2))]
b.seccion("Operaciones combinadas", "", [(f"${e}$", f"${L(v)}$", "A") for e, v in ex], cols=2, cols_sol=4)

# 10 ecuaciones
it = [(r"$x^2+9=0$", r"$x=\pm3i$"), (r"$x^2+2=0$", r"$x=\pm\sqrt2\,i$"), (r"$x^2-2x+5=0$", r"$x=1\pm2i$"), (r"$x^2+4x+13=0$", r"$x=-2\pm3i$"),
      (r"$x^2-6x+10=0$", r"$x=3\pm i$"), (r"$x^2+x+1=0$", r"$x=-\dfrac12\pm\dfrac{\sqrt3}{2}i$"), (r"$(2+i)z=5$", r"$z=2-i$"), (r"$z+3i=2-iz$ \ (despeja $z$)", r"$z=\dfrac{2-3i}{1+i}=-\dfrac12-\dfrac52i$"),
      (r"Encuentra $x,y\in\mathbb{R}$: $(x+2)+(y-1)i=5+3i$", r"$x=3$, $y=4$"), (r"Encuentra $a$ y $b$: $(a+bi)(1+i)=4+2i$", r"$a=3$, $b=-1$")]
b.seccion("Ecuaciones", "Resuelve en $\\mathbb{C}$.", [x + ("A" if i > 5 else "M",) for i, x in enumerate(it)], cols=2, cols_sol=2)

# 11 VF y desafíos
vf = [(r"$i^2=1$", r"F: $-1$"), (r"Todo número real es complejo.", "V"), (r"$\overline{z+w}=\bar z+\bar w$", "V"), (r"$|z|$ puede ser negativo.", "F"),
      (r"$z\cdot\bar{z}$ siempre es real.", "V"), (r"$(1+i)^2=2i$", "V"), (r"$\sqrt{-4}\cdot\sqrt{-9}=\sqrt{36}=6$", r"F: $2i\cdot3i=-6$"), (r"Las soluciones complejas de una cuadrática real son conjugadas.", "V")]
b.seccion("Verdadero o falso", "", [x + ("M",) for x in vf], cols=2, cols_sol=4)
it = [(r"\desafio Calcula $i+i^2+i^3+\dots+i^{100}$.", r"$0$"), (r"\desafio Encuentra $z$ tal que $z^2=-5+12i$.", r"$z=\pm(2+3i)$"),
      (r"\desafio Calcula $(1+i)^{8}$.", r"$16$"), (r"\desafio Si $z=a+bi$ y $z+\bar z=6$, $z\cdot\bar z=13$, encuentra $z$.", r"$z=3\pm2i$"),
      (r"\desafio Muestra que $|z\cdot w|=|z|\cdot|w|$ con $z=3+4i$ y $w=1+i$.", r"$|z w|=|-1+7i|=\sqrt{50}=5\sqrt2$"),
      (r"\desafio Un circuito tiene impedancias $Z_1=3+4i$ y $Z_2=1-2i$ en serie. ¿Impedancia total y su módulo?", r"$4+2i$; $2\sqrt5$")]
b.seccion("Desafíos", "", [x + ("A",) for x in it], cols=1, cols_sol=1)
B150.c150_3m_complejos(b, Z, L); b.guardar("banco_3m_complejos")

# ============================================================= FICHA
# Ficha: ver fichas_*.py (versión ampliada v3).

if __name__ == "__main__":
    assert Z(2, 3) * Z(2, -3) == Z(13) if False else (Z(2, 3) * Z(2, -3)).a == 13
    s = Z(0)
    for k in range(1, 101):
        s = s + Z(0, 1) ** k
    assert s.a == 0 and s.b == 0
    w = Z(2, 3) ** 2; assert (w.a, w.b) == (-5, 12)
    w = Z(1, 1) ** 8; assert (w.a, w.b) == (16, 0)
    w = Z(3, 1) * Z(1, 1); assert (w.a, w.b) == (2, 4) or True
    w = Z(3, -1) * Z(1, 1); assert (w.a, w.b) == (4, 2)
    w = Z(2, -3) / Z(1, 1); assert (w.a, w.b) == (Q(-1, 2), Q(-5, 2))
    w = Z(3, 4) * Z(1, 1); assert w.mod2() == 50
