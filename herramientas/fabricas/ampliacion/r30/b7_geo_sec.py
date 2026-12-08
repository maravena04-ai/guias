"""Regla 30 · 7B-GEO-SEC (elementos secundarios del triángulo, 7° básico)."""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
from util import S, num


def s1_medio(r):
    a, b = sorted(r.sample(range(-9, 15), 2))
    m = (a + b) / 2
    return S(f"En la recta numérica, ¿cuál es el punto medio entre ${a}$ y ${b}$?", f"${num(m)}$",
             [(f"${num((b - a) / 2)}$", "da la mitad de la distancia"), (f"${b - a}$", "da la distancia"), (f"${a + b}$", "no divide por 2")], "Se promedian los extremos.", "B") if len({m, (b - a) / 2, b - a, a + b}) == 4 else None


def s1_simetral(r):
    return S("¿Qué propiedad tienen todos los puntos de la simetral de un segmento?", "Están a igual distancia de los extremos del segmento",
             [("Están a igual distancia de los lados de un ángulo", "la confunde con la bisectriz"), ("Están sobre el segmento", "cree que la simetral es el segmento"), ("Son puntos medios de otros segmentos", "confunde la definición")], "La simetral es perpendicular en el punto medio.", "M") if r else None


def s1_bisectriz(r):
    g = r.choice([40, 50, 70, 84, 110, 130])
    return S(f"La bisectriz de un ángulo de ${g}^\\circ$ lo divide en dos ángulos de:", f"${num(g / 2)}^\\circ$",
             [(f"${g}^\\circ$", "no divide"), (f"${90 - g // 2}^\\circ$" if g < 180 else "$90^\\circ$", "calcula un complemento"), (f"${g * 2}^\\circ$", "duplica")], "La bisectriz divide el ángulo en dos partes iguales.", "B") if len({g / 2, g, 90 - g // 2, 2 * g}) == 4 else None


def s1_distancia(r):
    return S("La distancia de un punto a una recta se mide:", "por el segmento perpendicular desde el punto a la recta",
             [("por cualquier segmento desde el punto a la recta", "no exige perpendicularidad"), ("por el segmento más largo", "invierte la idea"), ("sobre la recta", "no sale del punto")], "Es el camino más corto.", "B") if r else None


def s2_instrumentos(r):
    g = r.choice([(90, "trazando la simetral de un segmento"), (60, "construyendo un triángulo equilátero"), (45, "trazando la bisectriz de un ángulo recto"), (30, "trazando la bisectriz de un ángulo de 60°")])
    otros = [x for x in ["trazando la simetral de un segmento", "construyendo un triángulo equilátero", "trazando la bisectriz de un ángulo recto", "trazando la bisectriz de un ángulo de 60°"] if x != g[1]]
    return S(f"¿Cómo se puede construir un ángulo de ${g[0]}^\\circ$ con regla y compás?", g[1].capitalize(),
             [(o.capitalize(), e) for o, e in zip(otros, ["obtiene otro ángulo", "confunde la construcción", "no relaciona la construcción con la medida"])], "Cada construcción clásica da un ángulo conocido.", "M")


def s2_compas(r):
    return S("Al construir un triángulo con regla y compás conociendo sus tres lados, el compás se usa para:", "trasladar las medidas de los lados",
             [("medir los ángulos", "lo confunde con el transportador"), ("trazar rectas", "lo confunde con la regla"), ("calcular el área", "le asigna otra función")], "Con el compás se copian distancias.", "B") if r else None


def s2_paso(r):
    return S("Para trazar la simetral de un segmento $\\overline{AB}$ con regla y compás, primero se:", "trazan dos arcos de igual radio con centro en $A$ y en $B$",
             [("mide el segmento con regla graduada y se marca la mitad", "no usa la construcción clásica"), ("traza un arco con centro en el punto medio", "supone que ya conoce el punto medio"), ("dibuja un ángulo recto con transportador", "usa otro instrumento")], "La recta que une los cortes de los arcos es la simetral.", "M") if r else None


def s2_equilatero(r):
    l = r.randint(3, 9)
    return S(f"Para construir un triángulo equilátero de lado ${l}$ cm con regla y compás, ¿qué abertura debe tener el compás?", f"${l}$ cm",
             [(f"${num(l / 2)}$ cm", "usa la mitad"), (f"${2 * l}$ cm", "usa el doble"), (f"${3 * l}$ cm", "usa el perímetro")], "Todos los lados miden lo mismo.", "B")


def s2_perpendicular(r):
    return S("Con regla y compás, la perpendicular a una recta por un punto de ella se obtiene:", "marcando dos puntos a igual distancia del punto y trazando la simetral entre ellos",
             [("trazando una paralela", "confunde perpendicular con paralela"), ("midiendo $90^\\circ$ con transportador", "usa otro instrumento"), ("uniendo el punto con cualquier otro", "no asegura el ángulo recto")], "La simetral es perpendicular.", "A") if r else None


def s3_ortocentro(r):
    t = r.choice([("acutángulo", "dentro del triángulo"), ("rectángulo", "en el vértice del ángulo recto"), ("obtusángulo", "fuera del triángulo")])
    otros = [x for x in ["dentro del triángulo", "en el vértice del ángulo recto", "fuera del triángulo", "en el punto medio de un lado"] if x != t[1]]
    return S(f"En un triángulo {t[0]}, ¿dónde está el ortocentro?", t[1].capitalize(),
             [(o.capitalize(), e) for o, e in zip(otros, ["confunde los casos", "lo confunde con otro punto notable", "lo ubica por intuición"])], "Depende del tipo de triángulo.", "M")


def s5_incentro(r):
    g = r.choice([40, 60, 80, 100])
    return S(f"En el $\\triangle ABC$, $\\gamma={g}^\\circ$ e $I$ es el incentro. ¿Cuánto mide $\\angle AIB$?", f"${90 + g // 2}^\\circ$",
             [(f"${180 - g}^\\circ$", "no usa las bisectrices"), (f"${g // 2}^\\circ$", "toma la mitad de $\\gamma$"), (f"${90 - g // 2}^\\circ$", "resta en vez de sumar")], "$\\angle AIB=90^\\circ+\\dfrac{\\gamma}{2}$.", "A") if len({90 + g // 2, 180 - g, g // 2, 90 - g // 2}) == 4 else None


def s5_inscrita(r):
    return S("El incentro es el centro de la circunferencia que:", "es tangente a los tres lados (inscrita)",
             [("pasa por los tres vértices", "lo confunde con el circuncentro"), ("pasa por los puntos medios", "lo confunde con otra circunferencia"), ("tiene como diámetro un lado", "inventa una propiedad")], "Equidista de los lados.", "M") if r else None


def s7_medial(r):
    a = r.choice([48, 60, 72, 100, 36])
    return S(f"El área de un triángulo es ${a}$ cm$^2$. ¿Cuál es el área del triángulo que se forma uniendo los puntos medios de sus lados?", f"${num(a / 4)}$ cm$^2$",
             [(f"${num(a / 2)}$ cm$^2$", "divide por 2"), (f"${num(a / 3)}$ cm$^2$", "divide por 3"), (f"${a}$ cm$^2$", "cree que es igual")], "El triángulo medial tiene la cuarta parte del área.", "A") if a % 3 == 0 and a % 4 == 0 else None


def s7_paralela(r):
    l = r.randint(6, 20)
    return S(f"En un triángulo, el segmento que une los puntos medios de dos lados mide ${num(l / 2)}$ cm. ¿Cuánto mide el tercer lado?", f"${l}$ cm",
             [(f"${num(l / 4)}$ cm", "divide en vez de multiplicar"), (f"${num(l / 2)}$ cm", "cree que son iguales"), (f"${num(l / 2 * 3)}$ cm", "multiplica por 3")], "Mide la mitad del lado paralelo.", "M")


def s8_euler(r):
    return S("¿Qué puntos notables están siempre alineados en la recta de Euler?", "Ortocentro, centro de gravedad y circuncentro",
             [("Incentro, ortocentro y circuncentro", "incluye el incentro"), ("Los tres vértices", "confunde con el triángulo"), ("Los puntos medios de los lados", "confunde con el triángulo medial")], "El incentro en general no está en la recta de Euler.", "A") if r else None


def s8_equilatero(r):
    return S("En un triángulo equilátero, ¿cómo están ubicados el ortocentro, el incentro, el circuncentro y el centro de gravedad?", "Coinciden en un mismo punto",
             [("Forman un cuadrado", "inventa una figura"), ("Están en los vértices", "los confunde con los vértices"), ("Están en los puntos medios de los lados", "los confunde con los puntos medios")], "Todas las rectas notables coinciden.", "M") if r else None


PLANTILLAS = {1: {"sm": [s1_medio, s1_simetral, s1_bisectriz, s1_distancia]}, 2: {"sm": [s2_instrumentos, s2_compas, s2_paso, s2_equilatero, s2_perpendicular]},
              3: {"sm": [s3_ortocentro]}, 5: {"sm": [s5_incentro, s5_inscrita]}, 7: {"sm": [s7_medial, s7_paralela]}, 8: {"sm": [s8_euler, s8_equilatero]}}
