"""Genera herramientas/migracion/mapeo_7B.json: la PROPUESTA de las tareas 1.1 a 1.5 para 7° básico.
  - catálogo de subtemas (1.1 y 1.4): un subtema por cada subtema de la ficha, con código;
  - sección de banco -> subtema y actividad (1.2 y 1.3), con excepciones por ejercicio en las secciones mezcladas;
  - etiquetas de ítems que no calzan con el catálogo (1.5).
El archivo resultante es dato: el docente lo corrige a mano y migrar.py lo lee. Este script solo sirvió para
escribir la primera versión (reglas por palabras clave), y no debe volver a ejecutarse después de editar el JSON,
porque lo sobrescribiría.
Uso (desde la raíz):  python3 herramientas/migracion/propuesta_mapeo_7B.py"""
import json
import os
import sys

CRUDO = "salida/fabricas/crudo"
CONT = {  # código -> (archivo crudo, prefijo antiguo de ítems)
    "7B-NUM-ENT": ("7b_enteros", "7B-ENT"),
    "7B-NUM-DIV": ("7b_divisibilidad", "7B-DIV"),
    "7B-NUM-FRAC": ("7b_racionales", "7B-RAC"),
    "7B-NUM-PORC": ("7b_porcentajes", "7B-PORC"),
    "7B-NUM-POT": ("7b_potencias10", "7B-P10"),
}

# ----------------------------------------------------------------- sección -> (subtema, actividad)
# subtema = número del subtema en la ficha (01, 02, ...); "*" = se decide ejercicio por ejercicio (ver abajo).
SECCIONES = {
    "7B-NUM-FRAC": {
        "Concepto de fracción y representaciones": ("01", "representacion"),
        "Fracciones equivalentes": ("*", "practica"),
        "Comparación y orden": ("04", "practica"),
        "Fracciones impropias y números mixtos": ("05", "practica"),
        "Fracciones en la recta numérica": ("06", "representacion"),
        "Adición y sustracción de fracciones": ("07", "practica"),
        "Multiplicación de fracciones": ("08", "practica"),
        "División de fracciones": ("09", "practica"),
        "Fracciones y decimales finitos": ("10", "practica"),
        "Operaciones con decimales": ("11", "practica"),
        "Operaciones combinadas": ("12", "practica"),
        "Problemas rutinarios": ("13", "problema_rutinario"),
        "Problemas no rutinarios y desafíos": ("13", "problema_no_rutinario"),
    },
    "7B-NUM-PORC": {
        "Representación de porcentajes": ("01", "representacion"),
        "Porcentaje, fracción y decimal": ("02", "practica"),
        "Porcentaje de una cantidad": ("05", "practica"),
        "¿Qué porcentaje representa?": ("07", "practica"),
        "Cálculo del total": ("08", "practica"),
        "Cálculo mental": ("04", "calculo_mental"),
        "Comparación de porcentajes": ("10", "practica"),
        "Porcentajes en gráficos circulares": ("11", "representacion"),
        "Problemas en contexto": ("13", "problema_rutinario"),
        "Desafíos": ("13", "desafio"),
        r"Porcentajes mayores que 100\% y menores que 1\%": ("09", "practica"),
        "Aumentos y descuentos": ("12", "practica"),
        "Porcentajes con tabla de proporcionalidad": ("06", "practica"),
        "Número que falta en porcentajes": ("*", "numero_que_falta"),
        "Detecta y corrige el error": ("*", "detecta_el_error"),
        "Problemas de varios pasos": ("13", "problema_no_rutinario"),
    },
    "7B-NUM-POT": {
        "Potencias de base 10": ("02", "practica"),
        "Descomposición y composición": ("*", "practica"),
        "Multiplicación y división por potencias de 10": ("*", "practica"),
        "Notación científica": ("10", "practica"),
        "Comparación": ("*", "practica"),
        "Problemas en contexto": ("12", "problema_rutinario"),
        "Lectura y escritura de potencias de 10": ("02", "representacion"),
        "Valor posicional": ("04", "practica"),
        "Más multiplicaciones y divisiones por potencias de 10": ("*", "practica"),
        "Comparación y producto en notación científica": ("*", "practica"),
        "Número que falta": ("*", "numero_que_falta"),
        "Unidades de medida y potencias de 10": ("*", "problema_rutinario"),
        "Desafíos": ("12", "desafio"),
        "Exponente cero": ("03", "practica"),
        "Multiplicación y división de potencias de base 10": ("09", "practica"),
        "Notación científica en contexto": ("10", "problema_rutinario"),
        "Detecta y corrige el error": ("*", "detecta_el_error"),
    },
}

# Excepciones por ejercicio en secciones mezcladas: (sección, posición dentro de la sección desde 0) -> subtema.
POR_EJERCICIO = {
    "7B-NUM-PORC": {
        "Número que falta en porcentajes": {0: "07", 1: "08", 2: "05", 3: "07", 4: "08", 5: "07"},
        "Detecta y corrige el error": {0: "05", 1: "05", 2: "08", 3: "07", 4: "02", 5: "09"},
    },
    "7B-NUM-POT": {
        "Comparación": {0: "11", 1: "09", 2: "11", 3: "10"},
        "Comparación y producto en notación científica": {**{k: "11" for k in range(6)}, **{k: "09" for k in range(6, 12)}},
        "Número que falta": {0: "02", 1: "07", 2: "07", 3: "07", 4: "08", 5: "07", 6: "10", 7: "09"},
        "Unidades de medida y potencias de 10": {0: "07", 1: "07", 2: "07", 3: "08", 4: "08", 5: "07", 6: "08", 7: "07"},
        "Detecta y corrige el error": {0: "01", 1: "03", 2: "10", 3: "09", 4: "08", 5: "11", 6: "05", 7: "10"},
    },
}

# Etiquetas de ítems que no son subtemas de la ficha (tarea 1.5).
ETIQUETAS = {"7B-NUM-FRAC": {"Fracciones y decimales": "10"}}
ITEMS_POR_ID = {  # "Amplificación y simplificación" se separa ítem por ítem
    "7B-RAC-SM04": "02", "7B-RAC-SM05": "03", "7B-RAC-SM06": "02", "7B-RAC-SM07": "02",
    "7B-RAC-VF02": "02", "7B-RAC-VF03": "03", "7B-RAC-TP01": "03",
}


def regla(cont, seccion, pos, enunciado):
    """Subtema de un ejercicio en una sección marcada con '*' (reglas por palabras clave)."""
    if seccion in POR_EJERCICIO.get(cont, {}):
        return POR_EJERCICIO[cont][seccion][pos]
    if cont == "7B-NUM-FRAC" and seccion == "Fracciones equivalentes":
        return "03" if enunciado.startswith("Simplifica") else "02"
    if cont == "7B-NUM-POT" and seccion == "Descomposición y composición":
        return "05" if enunciado.startswith("Descomp") else "06"
    if cont == "7B-NUM-POT" and ("multiplicaciones y divisiones" in seccion.lower()
                                 or seccion == "Multiplicación y división por potencias de 10"):
        return "08" if ":" in enunciado else "07"
    raise ValueError((cont, seccion, pos, enunciado))


def actividad(sec_act, enunciado):
    if r"\desafio" in enunciado:
        return "desafio"
    if sec_act in ("practica",) and r"\square" in enunciado and "$<$" not in enunciado:
        return "numero_que_falta"
    return sec_act


def main():
    if os.path.exists("herramientas/migracion/mapeo_7B.json") and "--forzar" not in sys.argv:
        sys.exit("mapeo_7B.json ya existe (puede tener correcciones del docente). Usa --forzar para sobrescribirlo.")
    out = {"_nota": "Propuesta para revisión docente (tareas 1.1 a 1.5). Corrige aquí y vuelve a ejecutar migrar.py.",
           "catalogo": {}, "secciones": {}, "ejercicios": {}, "etiquetas_items": {}, "items_por_id": {}}
    for cont, (arch, pref) in CONT.items():
        ficha = json.load(open(f"{CRUDO}/ficha_{arch}.json"))["datos"]
        subs = [dict(id=f"{cont}-{i:02d}", nombre=b["titulo"]) for i, b in enumerate(ficha["bloques"], 1)]
        out["catalogo"][cont] = subs
        pb = f"{CRUDO}/banco_{arch}.json"
        if not os.path.exists(pb):
            continue
        banco = json.load(open(pb))["datos"]
        out["secciones"][cont], out["ejercicios"][cont] = {}, {}
        n = 0
        for s in banco["secciones"]:
            sub, act = SECCIONES[cont][s["titulo"]]
            out["secciones"][cont][s["titulo"]] = dict(subtema=None if sub == "*" else f"{cont}-{sub}", actividad=act)
            for pos, it in enumerate(s["items"]):
                n += 1
                st = regla(cont, s["titulo"], pos, it[0]) if sub == "*" else sub
                ac = actividad(act, it[0])
                if sub == "*" or ac != act:
                    out["ejercicios"][cont][str(n)] = dict(subtema=f"{cont}-{st}", actividad=ac, enunciado=it[0][:90])
    for cont, m in ETIQUETAS.items():
        out["etiquetas_items"][cont] = {k: f"{cont}-{v}" for k, v in m.items()}
    out["items_por_id"] = {k: f"7B-NUM-FRAC-{v}" for k, v in ITEMS_POR_ID.items()}
    json.dump(out, open("herramientas/migracion/mapeo_7B.json", "w"), ensure_ascii=False, indent=1)
    print("mapeo_7B.json:", sum(len(v) for v in out["ejercicios"].values()), "excepciones por ejercicio")


if __name__ == "__main__":
    main()
