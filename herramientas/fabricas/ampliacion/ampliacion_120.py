"""ampliacion_120.py · Lleva cada banco de alternativas a 120 preguntas (encargo del docente, 30-11-2026).

Agrega preguntas nuevas de selección múltiple, generadas por plantillas con datos al azar (semilla fija) y
respuestas calculadas por código, hasta que cada uno de los 66 contenidos tenga 120 alternativas. Las plantillas
están en amp120_num.py, amp120_alg.py, amp120_geo.py y amp120_dat.py; además se reutilizan las plantillas con
gráficos de algebra_graficos.py y de graficos_complemento_*.py, para que la parte con figura se mantenga.

No modifica ninguna pregunta existente. Lo agregado lleva "origen": "ampliacion_120", figuras <contenido>-Qnnn
y revisión pendiente. Es idempotente: al volver a ejecutarlo quita lo que agregó y lo genera igual.
Va después de graficos_complemento.py (que debe correr antes, porque cuenta las alternativas sin la ampliación).

Uso (desde la raíz):
    python3 herramientas/fabricas/ampliacion/ampliacion_120.py              todos los contenidos
    python3 herramientas/fabricas/ampliacion/ampliacion_120.py 7B-NUM-ENT   solo ese contenido
Después: python3 herramientas/figuras_svg.py <contenido>-Q y python3 herramientas/validar.py"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import importlib
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import graficos_complemento as GC  # noqa: E402

ORIGEN = "ampliacion_120"
TOTAL = 120
MODULOS = ["amp120_num", "amp120_alg", "amp120_geo", "amp120_dat"]

# plantillas reutilizadas con otro subtema (el de la plantilla no existe en ese contenido)
SUBTEMA = {
    "1M-NUM-RAC": {"ra_operar": "02", "ra_problema": "07"},
    "2M-NUM-REAL": {"rz2_simplificar": "11"},
    "2M-NUM-RAIZ": {"re_espiral": "13"},
    "2M-NUM-POT": {"p1_negativo": "04"},
}


# en estas unidades con gráficos la ampliación toma más seguido las plantillas con figura (regla 18: 40 %)
PESO_FIGURA = {"1M-ALG-SIST": 12, "2M-GEO-ESF": 3, "8B-EST-COMB": 3}
FIGURA = {"co_arbol_ropa", "si_grafico", "es_volumen", "es_compuesto", "co_arbol_contar", "co_caminos", "co_dos_ruletas", "co_arbol_prob", "co_moneda_dado"}


def con_sub(gen, sub):
    def g(r, F):
        x = gen(r, F)
        if x:
            x = dict(x, sub=sub)
        return x
    g.__name__ = gen.__name__
    return g


def plantillas():
    nuevas = {}
    for mname in MODULOS:
        try:
            mod = importlib.import_module(mname)
        except ModuleNotFoundError as e:
            if e.name == mname:
                continue
            raise
        for cod, gens in mod.PLANTILLAS.items():
            nuevas.setdefault(cod, []).extend(gens)
    graf = {**GC.plantillas_algebra(), **GC.plantillas_extra()}
    out = {}
    for cod in sorted(set(nuevas) | set(graf)):
        gens = list(nuevas.get(cod, []))
        cambios = SUBTEMA.get(cod, {})
        gens = [con_sub(g, cambios[g.__name__]) if g.__name__ in cambios else g for g in gens]
        g_graf, paneles = (graf[cod][0], graf[cod][1]) if cod in graf else ([], None)
        # intercaladas: una nueva, una con gráfico, para que la ampliación no cambie mucho la parte con figura
        mezcla = []
        for k in range(max(len(gens), len(g_graf))):
            if k < len(gens):
                mezcla.append(gens[k])
            if k < len(g_graf):
                mezcla.append(g_graf[k])
        k = PESO_FIGURA.get(cod, 1)
        mezcla = [g for g in mezcla for _ in range(k if g.__name__ in FIGURA else 1)]
        out[cod] = (mezcla, paneles)
    return out


def main():
    solo = [a for a in sys.argv[1:] if not a.startswith("-")]
    for cod, (gens, paneles) in plantillas().items():
        if solo and cod not in solo:
            continue
        c, s, p, n = GC.armar(cod, gens, paneles, origen=ORIGEN, letra="Q", total=TOTAL, semilla="ampliacion120")
        print(f"{c:14} {s:3} alternativas · {p:4.0%} con figura · agregadas {n}")


if __name__ == "__main__":
    main()
