"""Primera versión de mapeo_<NIVEL>.json para 8° básico a 4° medio (tareas 1.1 a 1.5 de cada nivel), con el mismo
método que 7°: catálogo = subtemas de la ficha; cada sección del banco va a un subtema y una actividad.
Las secciones marcadas con una lista de candidatos (o None = todos) se asignan EJERCICIO POR EJERCICIO con una medida
de parecido entre el ejercicio y el texto de cada bloque de teoría (TF-IDF), más algunas reglas de forma. Esas
asignaciones quedan marcadas "metodo": "parecido" para la revisión docente.
No sobrescribe un mapeo existente (puede tener correcciones del docente) salvo con --forzar.
Uso (desde la raíz):  python3 herramientas/migracion/propuesta_mapeo_niveles.py 8B [1M 2M 3M 4M]"""
import collections
import json
import math
import os
import re
import sys

CRUDO = "salida/fabricas/crudo"
P, R, CM, NF, DE, PR, PN, D = ("practica", "representacion", "calculo_mental", "numero_que_falta", "detecta_el_error",
                               "problema_rutinario", "problema_no_rutinario", "desafio")
X = None  # candidatos: todos los subtemas

# código -> (crudo, {sección: (subtema | [candidatos] | None, actividad)})
CONT = {
    "8B-NUM-ENT": ("8b_enteros", None),  # banco escrito a mano: ver migrar_banco_a_mano_8B.py
    "8B-NUM-RAC": ("8b_racionales", {
        "El conjunto de los números racionales": (1, P), "Orden de racionales en la recta numérica": (2, R),
        "Opuesto, inverso multiplicativo y valor absoluto": (3, P), "Adición y sustracción de racionales": (4, P),
        "Multiplicación de racionales": (5, P), "División de racionales": (6, P), "Operaciones combinadas": (7, P),
        "Número que falta": ([4, 5, 6], NF), "Cálculo mental, estimación y distancias": ([2, 3, 4, 5], CM),
        "Significado del signo según el contexto": (1, P), "Problemas rutinarios": (8, PR),
        "Problemas no rutinarios y desafíos": (8, PN)}),
    "8B-NUM-POT": ("8b_potencias", {
        "Cálculo de potencias": ([1, 2, 3], P), "Escritura como potencia": (1, P), "Multiplicación de potencias": ([5, 6], P),
        "División de potencias": ([7, 8], P), "Operaciones combinadas": (9, P), "Problemas": (11, PR),
        "Más potencias": ([1, 2, 3], P), "Escritura como potencia de una base dada": (1, P),
        "Igual base: multiplicación y división": ([5, 7], P), "Igual exponente": ([6, 8], P), "Verdadero o falso": (X, P),
        "Número que falta": (X, NF), "Áreas y volúmenes": ([2, 3], PR), "Patrones y desafíos": (10, D),
        "Comparación de potencias": (4, P), "Operaciones combinadas con potencias": (9, P), "Detecta y corrige el error": (X, DE)}),
    "8B-NUM-RAIZ": ("8b_raiz_cuadrada", {
        "Raíces cuadradas exactas": (3, P), "Estimación": (5, P), "Raíces de fracciones y decimales": (8, P),
        "Operaciones": (10, P), "Problemas": (12, PR), "Más raíces exactas": (3, P), "Estimación con un decimal": (6, P),
        "Raíces de decimales": (8, P), "Raíces de fracciones": (8, P), "Verdadero o falso": (X, P), "Número que falta": (X, NF),
        "Problemas geométricos": (11, PR), "Cuadrados perfectos": (1, P), "Raíces por descomposición en factores primos": (4, P),
        "Orden de raíces y decimales": (7, R), "Propiedades de la raíz cuadrada": (9, P),
        "Operaciones combinadas con raíces": (10, P), "Detecta y corrige el error": (X, DE)}),
    "8B-NUM-PORC": ("8b_variacion_porcentual", {
        "Aumentos y descuentos": ([2, 3], P), "Factor de variación": (1, P), "IVA": (7, P),
        "Variación porcentual entre dos valores": (5, P), "Variaciones sucesivas": (8, P), "Interés simple": (9, P),
        "Valor original": (6, P), "Verdadero o falso": (X, P), "Problemas en contexto": (12, PR), "Desafíos": (12, D),
        "Número que falta": (X, NF), "El porcentaje como factor": (1, P), "Aumentos porcentuales": (2, P),
        "Disminuciones porcentuales": (3, P), "Del factor al porcentaje": (4, P), "Interés anual del ahorro": (10, P),
        "Variaciones en tablas y gráficos": (11, R)}),
    "1M-NUM-RAC": ("1m_racionales", {
        "El conjunto Q y su densidad": (1, P), "Operaciones combinadas con paréntesis, corchetes y llaves": (2, P),
        "Fracciones compuestas": (3, P), "Representación decimal y clasificación": (4, P),
        "Transformación de decimal a fracción": (5, P), "Operatoria con decimales periódicos y semiperiódicos": (6, P),
        "Orden entre fracciones y decimales": ([1, 4], P), "Valoración de expresiones": (2, P),
        "Ecuaciones con números racionales": (2, P), "Detecta y corrige el error": (X, DE), "Problemas": (7, PR),
        "Desafíos": (7, D)}),
    "1M-NUM-POT": ("1m_potencias", {
        "Potencias de base racional": (2, P), "Exponente cero y negativo": ([4, 5], P), "Propiedades de las potencias": ([6, 7, 8], P),
        "Notación científica": (10, P), "Operaciones combinadas": (9, P), "Problemas de crecimiento y decrecimiento": (12, PR),
        "Más potencias de base racional": (2, P), "Exponente negativo": (5, P), "Más propiedades": ([6, 7, 8, 9], P),
        "Notación científica con exponente negativo": (10, P), "Ecuaciones exponenciales simples": (9, P),
        "Verdadero o falso": (X, P), "Más problemas de crecimiento y decrecimiento": (12, PR),
        "Detecta y corrige el error": (X, DE), "Número que falta": (X, NF), "Potencia de una potencia": (8, P),
        "Operaciones en notación científica": (11, P), "Reducción con bases primas": (9, P)}),
    "2M-NUM-REAL": ("2m_reales", {
        "Clasificación": (1, P), "Aproximación": (5, P), "Acotación": (6, P), "Operaciones y clausura": (11, P),
        "Orden y razonamiento": (9, P), "Más clasificación": (1, P), "Más aproximaciones": (5, P), "Más acotación": (6, P),
        "Orden en los reales": (9, P), "Verdadero o falso": (X, P), "Irracionales en la recta y con Pitágoras": (7, R),
        "Problemas": (13, PR), "Operaciones con irracionales": (11, P), "Decimales y fracciones": (2, P),
        "Intervalos encajados": (6, P), "Densidad de los números reales": (10, P),
        "Construcción con el teorema de Pitágoras": (8, R), "Argumentos de irracionalidad": (4, P), "Error de aproximación": (12, P)}),
    "2M-NUM-RAIZ": ("2m_raices", {
        "Raíces exactas": (1, P), "Simplificación": (5, P), "Multiplicación y división": ([3, 4], P),
        "Adición y sustracción": (7, P), "Racionalización": (10, P), "Problemas": (13, PR), "Más simplificaciones": (5, P),
        "Introducir factores en la raíz": (6, P), "Más multiplicaciones y divisiones": ([3, 4], P),
        "Más reducción y productos": ([7, 8], P), "Más racionalización": ([10, 11], P), "Detecta y corrige el error": (X, DE),
        "Raíz de una potencia": (2, P), "Existencia de raíces enésimas": (1, P),
        "Multiplicación de expresiones con raíces": (8, P), "Raíces de distinto índice": (9, P),
        "Racionalización con binomios": (11, P), "Estimación de expresiones con raíces": (12, P),
        "Problemas geométricos con raíces": (13, PR)}),
    "2M-NUM-POT": ("2m_potencias_racionales", {
        "Cálculo de potencias de exponente racional": ([2, 3], P), "Exponente racional negativo": (4, P),
        "Conversión entre raíces y potencias": ([5, 6], P), "Propiedades": (7, P), "Problemas": (11, PR),
        "Más potencias de exponente racional": ([2, 3, 4], P), "Más conversiones": ([5, 6], P),
        "Propiedades con expresiones": (7, P), "Ecuaciones con exponente racional": (10, P),
        "Orden, modelos y desafíos": ([9, 11], P), "Estimación": (9, P), "Detecta y corrige el error": (X, DE),
        "Número que falta": (X, NF), "Problemas y desafíos": (11, PN), "Raíz enésima": (1, P),
        "Potencia de una potencia y raíz de una raíz": (8, P), "Comparación de potencias de exponente racional": (9, P),
        "Exponente racional con bases decimales": (3, P)}),
    "2M-NUM-LOG": ("2m_logaritmos", {
        "Cálculo de logaritmos": (2, P), "Potencia y logaritmo": (1, P), "Propiedades": ([6, 7, 8, 9], P),
        "Ecuaciones": (11, P), "Problemas": (12, PR), "Más cálculo de logaritmos": (2, P), "Más transformaciones": (1, P),
        "Más propiedades": ([6, 7, 8, 9], P), "Desarrollar y reducir": (9, P), "Más ecuaciones": (11, P),
        "Más problemas": (12, PR), "Número que falta": (X, NF), "Cambio de base y aproximación": (10, P),
        "Logaritmo decimal y estimación": (5, P), "Logaritmos con fracciones y raíces": (3, P), "Cambio de base exacto": (10, P),
        "Propiedades con valores aproximados": (9, P), "Problemas de aplicación: pH, sismos y sonido": (12, PR)}),
    "3M-NUM-COMP": ("3m_complejos", {
        "Unidad imaginaria y potencias de $i$": ([1, 2], P), "Raíces cuadradas de números negativos": (1, P),
        "Forma binomial: parte real e imaginaria": (3, P), "Representación en el plano complejo": (4, R),
        "Adición y sustracción": (5, P), "Multiplicación y potencias": (7, P), "Conjugado y módulo": ([8, 9], P),
        "División": (10, P), "Operaciones combinadas": ([5, 7, 10], P), "Ecuaciones": ([12, 13], P),
        "Verdadero o falso": (X, P), "Desafíos": (14, D), "Inverso multiplicativo": (11, P),
        "Multiplicación por $i$ y rotaciones": (6, R), "Distancia entre complejos": (9, P)}),
    "4M-NUM-FIN": ("4m_financiera", {
        "Interés simple y compuesto": (4, P), "Capitalización en distintos períodos": (5, P),
        "Tiempo, tasa y valor presente": ([7, 8], P), "Créditos en cuotas fijas": (10, P), "Inflación e IPC": (12, P),
        "Unidad de Fomento (UF)": (12, P), "Toma de decisiones": (14, PN), "Verdadero o falso": (X, P), "Desafíos": (14, D),
        "Práctica de interés simple": (2, P), "Práctica de interés compuesto": (3, P), "Depreciación": (3, P),
        "Tasas equivalentes": (6, P), "Descuentos sucesivos": (1, P), "Número que falta": (X, NF), "Factores de variación": (1, P),
        "Interés simple: dato que falta": (2, NF), "Valor presente": (8, P), "Ahorro periódico": (9, P),
        "Rentabilidad real e índices": (13, P), "Costo total de créditos": (11, P)}),
}


def fichas_tokens(t):
    t = re.sub(r"\[\[fig:[^\]]*\]\]", " ", t or "")
    toks = re.findall(r"\\[A-Za-z]+|[A-Za-zÁÉÍÓÚáéíóúñ]{4,}|[:^|]", t)
    return [x.lower() for x in toks]


def texto_bloque(b):
    partes = [b["titulo"], b["titulo"], b["explicacion"], b.get("formula") or "", b.get("recordemos") or ""]
    partes += b.get("ejemplos", []) + [e["enunciado"] for e in b.get("ejercicios", [])]
    if b.get("ejemplo"):
        partes.append(b["ejemplo"])
    return " ".join(p for p in partes if p)


class Parecido:
    def __init__(self, bloques):
        self.docs = [collections.Counter(fichas_tokens(texto_bloque(b))) for b in bloques]
        df = collections.Counter(t for d in self.docs for t in d)
        n = len(self.docs)
        self.idf = {t: math.log((n + 1) / (c + 0.5)) for t, c in df.items()}
        self.vec = [self._v(d) for d in self.docs]

    def _v(self, cnt):
        v = {t: (1 + math.log(c)) * self.idf.get(t, 0) for t, c in cnt.items()}
        nn = math.sqrt(sum(x * x for x in v.values())) or 1
        return {t: x / nn for t, x in v.items()}

    def mejor(self, texto, cands):
        q = self._v(collections.Counter(fichas_tokens(texto)))
        return max(cands, key=lambda k: sum(q.get(t, 0) * w for t, w in self.vec[k - 1].items()))


def regla_forma(cod, cands, e):
    """Reglas de forma que el parecido no distingue bien."""
    s = set(cands)
    pares = re.findall(r"\(?(-?[\w\\{}]+?)\)?\^\{?(-?\w+)\}?", e)
    if cod in ("8B-NUM-POT",) and len(pares) >= 2:
        bases, exps = {b for b, _ in pares}, {x for _, x in pares}
        div = ":" in e or "\\dfrac" in e
        if len(bases) == 1 and s & {5, 7}:
            return 7 if div and 7 in s else 5 if 5 in s else None
        if len(exps) == 1 and s & {6, 8}:
            return 8 if div and 8 in s else 6 if 6 in s else None
    if cod == "2M-NUM-RAIZ" and s == {3, 4}:
        return 4 if (":" in e or re.search(r"\\dfrac\{\\sqrt", e)) else 3
    if cod == "1M-NUM-POT" and s >= {6, 7, 8}:
        if re.search(r"\)\^", e):
            return 8
        return 7 if ":" in e else 6
    return None


def main():
    niveles = [a for a in sys.argv[1:] if not a.startswith("--")]
    for niv in niveles:
        ruta = f"herramientas/migracion/mapeo_{niv}.json"
        if os.path.exists(ruta) and "--forzar" not in sys.argv:
            print(f"{ruta} ya existe; no se sobrescribe (usa --forzar)"); continue
        out = {"_nota": f"Propuesta para revisión docente (tareas 1.1 a 1.5, {niv}). Corrige aquí y vuelve a ejecutar migrar.py {niv}.",
               "catalogo": {}, "secciones": {}, "ejercicios": {}, "etiquetas_items": {}, "items_por_id": {}}
        for cod, (crudo, secs) in CONT.items():
            if not cod.startswith(niv):
                continue
            fic = json.load(open(f"{CRUDO}/ficha_{crudo}.json"))["datos"]["bloques"]
            out["catalogo"][cod] = [dict(id=f"{cod}-{i:02d}", nombre=b["titulo"]) for i, b in enumerate(fic, 1)]
            if secs is None:
                continue
            par = Parecido(fic)
            banco = json.load(open(f"{CRUDO}/banco_{crudo}.json"))["datos"]
            faltan = [s["titulo"] for s in banco["secciones"] if s["titulo"] not in secs]
            assert not faltan, (cod, faltan)
            out["secciones"][cod], out["ejercicios"][cod] = {}, {}
            n = 0
            for s in banco["secciones"]:
                sub, act = secs[s["titulo"]]
                fijo = isinstance(sub, int)
                out["secciones"][cod][s["titulo"]] = dict(subtema=f"{cod}-{sub:02d}" if fijo else None, actividad=act)
                cands = list(range(1, len(fic) + 1)) if sub is None else sub
                for it in s["items"]:
                    n += 1
                    e = it[0]
                    ac = D if "\\desafio" in e else (NF if act == P and "\\square" in e and "$<$" not in e else act)
                    if fijo:
                        if ac != act:
                            out["ejercicios"][cod][str(n)] = dict(subtema=f"{cod}-{sub:02d}", actividad=ac, enunciado=e[:90])
                        continue
                    k = regla_forma(cod, cands, e) or par.mejor(e + " " + it[1], cands)
                    out["ejercicios"][cod][str(n)] = dict(subtema=f"{cod}-{k:02d}", actividad=ac, metodo="parecido", enunciado=e[:90])
        json.dump(out, open(ruta, "w"), ensure_ascii=False, indent=1)
        print(ruta, {c: len(v) for c, v in out["ejercicios"].items()})


if __name__ == "__main__":
    main()
