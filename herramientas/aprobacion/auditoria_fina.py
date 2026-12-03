"""auditoria_fina.py · Propuestas de corrección de la revisión fina (paso 1, 02-12-2026).

Recorre el banco y arma salida/revision/auditoria.json: una lista de propuestas, cada una con el registro, el
problema, el texto actual, el texto propuesto y la acción («corregir» o «rechazar»). No cambia ningún archivo de
contenido: las propuestas se revisan en la página «Revisión de preguntas» y las aprobadas se aplican con
aplicar_auditoria.py.

Uso: python3 herramientas/aprobacion/auditoria_fina.py"""
import collections
import glob
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CAMPOS = ("enunciado", "solucion", "alternativas", "afirmaciones", "complemento", "instruccion")


def registros():
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "*.json"))):
        nombre = os.path.basename(f)
        if nombre not in ("items.json", "ejercicios.json"):
            continue
        d = json.load(open(f, encoding="utf-8"))
        for r in d.get("items") or d.get("ejercicios") or []:
            if (r.get("revision") or {}).get("estado") != "rechazado":
                yield os.path.relpath(f, RAIZ), r


# ------------------------------------------------------------------ correcciones de texto (regex → reemplazo)
def _coma(m):
    return m.group(1) + "{,}" + m.group(2)


def coma_decimal(s):
    """0,625 → 0{,}625 dentro de las fórmulas (sin tocar pares (x,y), intervalos ]a,b] ni listas)."""
    def en_formula(mm):
        f = mm.group(1)
        # pares (8-3,11-9) o (2,5): la coma separa coordenadas (error de la 1.ª revisión, corregido en la 2.ª)
        if re.search(r"\\\{|\\left[\]\[(]|\\right[\]\[)]|\{1,", f) or re.search(r"\([^()]*\d,\d[^()]*\)", f):
            return mm.group(0)
        f2 = re.sub(r"(?<![{\d,(\[\]])(\d+),(\d+)(?![\d},)\]])", _coma, f)
        return "$" + f2 + "$"
    return re.sub(r"(?<!\\)\$([^$]+?)(?<!\\)\$", en_formula, s)


SINGULAR = {"cuadras": "cuadra", "personas": "persona", "años": "año", "metros": "metro", "veces": "vez",
            "libros": "libro", "horas": "hora", "días": "día", "minutos": "minuto", "kilómetros": "kilómetro",
            "positivos": "positivo", "bolitas": "bolita", "fichas": "ficha"}

TEXTO = [  # (código, problema, patrón, reemplazo)
    ("de_el", "«de el» y «a el» deben ser «del» y «al»", r"\b([Dd])e el\b", r"\1el"),
    ("de_el", "«de el» y «a el» deben ser «del» y «al»", r"(?<=[\s)])a el\b", "al"),
    ("azule", "falta de ortografía: «azule»", r"\bazule\b(?!s)", "azul"),
    ("cuantos", "concordancia: «¿Cuántos cajas…»", r"¿Cuántos (cajas|personas|bolitas|fichas|cartas|monedas|semanas|horas|baldosas)",
     r"¿Cuántas \1"),
    ("uno_plural", "concordancia: «$1$ cuadras» debe ir en singular", r"(?<!\$ y )(?<!, )\$1\$ (" + "|".join(SINGULAR) + r")\b",
     lambda m: "$1$ " + SINGULAR[m.group(1)]),
    ("mascotas", "redacción: «practican perro y/o gato»", r"practican (perro|gato) y/o (perro|gato)", r"tienen \1 y/o \2"),
    ("mascotas", "redacción: «practican perro y/o gato»", r"practique (perro|gato) o (perro|gato)", r"tenga \1 o \2"),
]


def doble_signo(s):
    """x--3 → x+3 y +-3 → -3 dentro de las fórmulas."""
    def en_formula(mm):
        f = re.sub(r"--\s*(?=[\d(\\a-z])", "+", mm.group(1))
        f = re.sub(r"\+-\s*(?=[\d(\\a-z])", "-", f)
        return "$" + f + "$"
    return re.sub(r"(?<!\\)\$([^$]+?)(?<!\\)\$", en_formula, s)


def aplicar_texto(s, cod):
    for c, _, pat, rep in TEXTO:
        if c == cod:
            s = re.sub(pat, rep, s)
    return s


def cambiar(r, fn):
    """Aplica fn a cada campo de texto; devuelve {campo: (actual, propuesto)} con lo que cambia."""
    out = {}
    for k in CAMPOS:
        v = r.get(k)
        if isinstance(v, str):
            n = fn(v)
            if n != v:
                out[k] = (v, n)
        elif isinstance(v, list) and all(isinstance(x, str) for x in v):
            n = [fn(x) for x in v]
            if n != v:
                out[k] = (v, n)
    return out


# ------------------------------------------------------------------ casos puntuales
RECHAZAR = {
    "7B-ALG-PROP-SM15": "Dos alternativas dicen lo mismo en distinto orden («28 y 21» y «21 y 28»).",
}
MENCION = re.compile(r"(en la figura|de la figura|figura del reloj|figura de (Tales|Thales|Arquímedes|las tangentes|la tangente|tangentes)|"
                     r"ejercicio anterior|pregunta anterior)", re.I)


def principal():
    props = []
    por_sub = collections.defaultdict(list)
    for f, r in registros():
        if "ejercicios.json" in f:
            por_sub[(r["subtema"], r.get("actividad"))].append(r)
    for f, r in registros():
        base = {"k": r["id"], "archivo": f, "enunciado": r.get("enunciado", ""), "alternativas": r.get("alternativas"),
                "clave": r.get("clave"), "solucion": r.get("solucion")}
        # 1. textos con errores de redacción
        for cod in dict.fromkeys(c for c, *_ in TEXTO):
            ch = cambiar(r, lambda s: aplicar_texto(s, cod))
            if ch:
                prob = next(p for c, p, *_ in TEXTO if c == cod)
                props.append(dict(base, grupo=cod, problema=prob, accion="corregir", cambios=ch))
        ch = cambiar(r, doble_signo)
        if ch:
            props.append(dict(base, grupo="doble_signo", problema="Doble signo en la solución («x--3» debe ser «x+3»).",
                              accion="corregir", cambios=ch))
        ch = cambiar(r, coma_decimal)
        if ch:
            props.append(dict(base, grupo="coma", problema="Coma decimal sin llaves: en la fórmula se ve «0, 625» con un espacio.",
                              accion="corregir", cambios=ch))
        # 2. decimales periódicos cortados en las alternativas
        if r.get("tipo") == "seleccion_multiple" and any(re.search(r"\{,\}\d*([1-8])\1\1\d?(?!\d)", a) for a in r["alternativas"]) \
                and not any(re.fullmatch(r"\d{3,}", dd) and not re.fullmatch(r"\d*([1-8])\1\1\d?", dd)
                            for a in r["alternativas"] for dd in re.findall(r"\{,\}(\d+)", a)):
            def redondea(m):
                if not re.fullmatch(r"\d*([1-8])\1\1\d?", m.group(2)):
                    return m.group(0)  # solo decimales periódicos cortados (233,333; 6,66667), no 0,144
                v = f"{round(float(m.group(1) + '.' + m.group(2)), 2):.2f}".rstrip("0").rstrip(".")
                e, _, dd = v.partition(".")
                return e + ("{,}" + dd if dd else "")
            nuevas = [re.sub(r"(\d+)\{,\}(\d+)", redondea, a) for a in r["alternativas"]]
            if len(set(nuevas)) == 4:
                props.append(dict(base, grupo="decimales", problema="Alternativa con decimales cortados a la fuerza (por ejemplo 233,333): se propone aproximar a la centésima.",
                                  accion="corregir", cambios={"alternativas": (r["alternativas"], nuevas)}))
        # 3. factorización que no es completa
        m = re.search(r"^¿Cuál es la factorización de (\$\d*x\^2-\d+\$)\?$", r.get("enunciado", ""))
        if m:
            a, b = re.findall(r"\d+", m.group(1).replace("x^2", "x"))[-2:] if re.match(r"\$\d", m.group(1)) else ("1",) + tuple(re.findall(r"\d+", m.group(1))[-1:])
            import math
            if math.gcd(int(int(a) ** .5), int(int(b) ** .5)) > 1:
                props.append(dict(base, grupo="factorizacion", problema="La clave no es la factorización completa (falta sacar el factor común), y en las guías se pide factorizar completamente.",
                                  accion="corregir", cambios={"enunciado": (r["enunciado"], f"¿Cuál de las siguientes expresiones es igual a {m.group(1)}?")}))
        # 4. rechazos
        if r["id"] in RECHAZAR:
            props.append(dict(base, grupo="ambigua", problema=RECHAZAR[r["id"]], accion="rechazar", cambios={}))
        if "ejercicios.json" in f and MENCION.search(r.get("enunciado", "")) and "[[fig:" not in r.get("enunciado", "") and not r.get("figura"):
            props.append(dict(base, grupo="sin_figura", problema="Menciona una figura o un ejercicio anterior que no aparece en la guía: no se puede resolver.",
                              accion="rechazar", cambios={}))
        # 5. ejercicios sin ninguna instrucción
        if "ejercicios.json" in f and not (r.get("instruccion") or r.get("instruccion_original")):
            hermanos = [x.get("instruccion") for x in por_sub[(r["subtema"], r.get("actividad"))] if x.get("instruccion")]
            en = r.get("enunciado", "")
            if "\\square" in en:
                ins = "Encuentra el valor que falta para que la igualdad sea correcta."
            elif "¿" in en:
                ins = "Lee el problema, resuélvelo mostrando tus cálculos y responde la pregunta."
            elif re.match(r"^[A-ZÁÉÍÓÚÑ][a-záéíóúñ]+", en):
                ins = "Desarrolla lo que se pide, mostrando tus cálculos."
            else:
                ins = collections.Counter(hermanos).most_common(1)[0][0] if hermanos else "Calcula y simplifica el resultado."
            ins = {"8B-NUM-POT-E297": "Calcula el valor de la potencia.", "8B-NUM-POT-E298": "Calcula el valor de la potencia.",
                   "8B-NUM-RAIZ-E303": "Comprueba la afirmación y explica por qué es verdadera.",
                   "8B-NUM-RAIZ-E304": "Comprueba la afirmación y explica por qué es verdadera."}.get(r["id"], ins)
            if ins:
                props.append(dict(base, grupo="instruccion", problema="No tiene instrucción: en la guía aparece sin indicar qué hacer. Se propone una instrucción general según el tipo de enunciado.",
                                  accion="corregir", cambios={"instruccion": ("", ins)}))
    os.makedirs(os.path.join(RAIZ, "salida", "revision"), exist_ok=True)
    dest = os.path.join(RAIZ, "salida", "revision", "auditoria.json")
    json.dump(props, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    c = collections.Counter(p["grupo"] for p in props)
    print(f"{len(props)} propuestas → {os.path.relpath(dest, RAIZ)}")
    for g, n in c.most_common():
        print(f"  {g}: {n}")


if __name__ == "__main__":
    principal()
