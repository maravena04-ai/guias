"""objetivos.py · Objetivo de aprendizaje de una guía, escrito desde sus temáticas (no el OA del currículum).

Cada temática se vuelve una acción: "Adición de números enteros" -> "sumar números enteros", "Resolución de
problemas" -> "resolver problemas de <contenido>", "Opuesto y valor absoluto" -> "reconocer y usar el opuesto y el
valor absoluto". Si la temática tiene teoría ampliada con objetivo propio (teoria_ampliada.json), se usa ese."""
import re

# sustantivo inicial -> verbo (se reemplaza "X de" por el verbo)
VERBO = {
    "adición": "sumar", "sustracción": "restar", "multiplicación": "multiplicar", "división": "dividir",
    "cálculo": "calcular", "comparación": "comparar", "representación": "representar", "representaciones": "representar",
    "clasificación": "clasificar", "aproximación": "aproximar", "estimación": "estimar", "descomposición": "descomponer",
    "composición": "componer", "reducción": "reducir", "racionalización": "racionalizar", "simplificación": "simplificar",
    "amplificación": "amplificar", "factorización": "factorizar", "construcción": "construir", "lectura": "leer",
    "evaluación": "evaluar", "orden": "ordenar", "transformación": "transformar", "traslación": "trasladar",
    "rotación": "rotar", "reflexión": "reflejar", "resolución": "resolver", "conversión": "convertir",
    "interpretación": "interpretar", "medición": "medir", "determinación": "determinar", "aplicación": "aplicar",
}
# sustantivo inicial -> verbo que se antepone a todo el nombre
ANTEPONE = {
    "ecuaciones": "resolver", "ecuación": "resolver", "inecuaciones": "resolver", "inecuación": "resolver",
    "sistemas": "resolver", "problemas": "resolver", "operaciones": "resolver", "propiedades": "aplicar las",
    "criterios": "aplicar los", "teorema": "aplicar el", "método": "aplicar el", "fórmula": "aplicar la",
    "gráfico": "construir e interpretar el", "gráficos": "construir e interpretar", "tabla": "construir e interpretar la",
    "tablas": "construir e interpretar", "área": "calcular el", "volumen": "calcular el", "perímetro": "calcular el",
    "probabilidad": "calcular la", "distancia": "calcular la", "valor": "determinar el", "cambio": "analizar el",
    "crecimiento": "modelar el", "variaciones": "analizar las", "intervalos": "representar", "comparar": "",
}
_MINUS = re.compile(r"^(El|La|Los|Las|Un|Una)\b")


def _baja(t):
    """Primera letra en minúscula salvo siglas (MCD) y nombres propios conocidos."""
    p = t.split(" ", 1)[0]
    if p.isupper() or p in ("Pitágoras", "Tales", "Euclides", "Eratóstenes"):
        return t
    return t[:1].lower() + t[1:]


_FEM = re.compile(r"(a|ión|dad|tad|tud|sis|ie|z)$")
_MASC_A = {"problema", "sistema", "teorema", "diagrama", "esquema", "programa", "mapa", "día"}
_NEXO = re.compile(r"^(de|en|por|con|entre|según|mediante|sobre|a)\b")


def _articulo(n):
    p = n.split(" ", 1)[0].lower().rstrip(":,")
    pl = p.endswith("s") and not p.endswith(("sis", "is"))
    base = p[:-2] if p.endswith("es") and pl else p[:-1] if pl else p
    fem = bool(_FEM.search(base)) and base not in _MASC_A
    return ("las " if fem else "los ") if pl else ("la " if fem else "el ")


def _verbal(p, resto):
    """Nominalización + resto -> verbo + objeto, o None si no corresponde (p. ej. "Reflexión axial")."""
    pl = p.lower()
    if pl not in VERBO:
        return None
    m = re.match(r"^y (\w+) (.*)$", resto)  # "Adición y sustracción de varios términos"
    if m and m.group(1).lower() in VERBO:
        return f"{VERBO[pl]} y {VERBO[m.group(1).lower()]} " + _objeto(m.group(2))
    if resto and not _NEXO.match(resto):
        return None
    return f"{VERBO[pl]} {_objeto(resto)}".strip()


def _objeto(resto):
    return _baja(re.sub(r"^de (?:(los |las |la |el ))?", lambda m: m.group(1) or "", resto))


def accion(nombre, contenido=""):
    n = nombre.strip().rstrip(".")
    if n.startswith("¿"):
        m = re.match(r"¿(.+) o (.+)\?$", n)
        return f"decidir entre {m.group(1)} y {m.group(2)}" if m else "responder " + _baja(n)
    p, _, resto = n.partition(" ")
    pl = p.lower()
    if pl in ("resolución", "problemas") and re.search(r"problemas", n, re.I) and len(n.split()) <= 4:
        return "resolver problemas" + (f" de {_baja(contenido.split(':')[0])}" if contenido else "")
    v = _verbal(p, resto)
    if v:
        return v
    if pl in ANTEPONE:
        v = ANTEPONE[pl]
        return (f"{v} {_baja(n)}" if v else _baja(n)).strip()
    if _MINUS.match(n):
        return "reconocer y usar " + _baja(n)
    return "reconocer y usar " + _baja(n)  # sin artículo: evita errores de género y número


def frase(acciones):
    acciones = list(dict.fromkeys(acciones))
    # "reconocer y usar A, reconocer y usar B" -> "reconocer y usar A y B" (verbos iguales seguidos)
    junta = []
    for x in acciones:
        v = "reconocer y usar " if x.startswith("reconocer y usar ") else None
        if v and junta and junta[-1][0] == v:
            junta[-1][1].append(x[len(v):])
        else:
            junta.append((v, [x[len(v):]] if v else [x]))
    acciones = [(v or "") + (o[0] if len(o) == 1 else ", ".join(o[:-1]) + " y " + o[-1]) for v, o in junta]
    if len(acciones) == 1:
        return acciones[0]
    return ", ".join(acciones[:-1]) + " y " + acciones[-1]


def objetivo(contenido, temas, ampliada=None):
    """Una oración: el objetivo de aprendizaje de la guía para un contenido y las temáticas elegidas.
    temas: [(id, nombre)]; ampliada: {id: objetivo propio} (teoría ampliada)."""
    ampliada = ampliada or {}
    acc = [(ampliada[s][:1].lower() + ampliada[s][1:]).rstrip(".") if s in ampliada else accion(n, contenido)
           for s, n in temas]
    t = frase(acc).rstrip(".")
    return t[:1].upper() + t[1:] + "."


def acciones(contenido, temas, ampliada=None):
    """Lista de acciones (ya agrupadas, con mayúscula inicial) para mostrar como viñetas."""
    ampliada = ampliada or {}
    acc = [(ampliada[s][:1].lower() + ampliada[s][1:]).rstrip(".") if s in ampliada else accion(n, contenido)
           for s, n in temas]
    out = []
    for x in acc:
        v = "reconocer y usar "
        if x.startswith(v) and out and out[-1][0] == v:
            out[-1][1].append(x[len(v):])
        else:
            out.append((v if x.startswith(v) else "", [x[len(v):]] if x.startswith(v) else [x]))
    res = []
    for v, o in out:
        t = v + (o[0] if len(o) == 1 else ", ".join(o[:-1]) + " y " + o[-1])
        res.append(t[:1].upper() + t[1:].rstrip(".") + ".")
    return list(dict.fromkeys(res))
