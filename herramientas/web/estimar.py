"""estimar.py · Tiempo y espacio de respuesta estimados de cada ejercicio, para el generador de guías.

    minutos   tiempo que toma a un estudiante promedio del nivel (múltiplos de 0,5; mínimo 0,5)
    espacio   espacio de respuesta en la versión del estudiante:
              linea (solo el resultado) · corto (unas 3 líneas) · medio (unas 6) · largo (media página)
              · grafico (plano cartesiano con cuadrícula) · recta (recta numérica en blanco)

La estimación parte del tipo de actividad, sube con la dificultad, el largo del enunciado y algunas tareas que piden
más trabajo (sistemas, gráficos, justificar). Después se corrige por sección con curriculo/app/estimaciones.json,
que guarda los ajustes que aprobó el docente: {"<contenido>-Snn": {"factor": 1.5, "espacio": "medio"}}."""
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
RUTA_AJUSTES = os.path.join(RAIZ, "curriculo", "app", "estimaciones.json")

BASE = {"calculo_mental": 0.5, "numero_que_falta": 1, "practica": 1, "representacion": 2, "detecta_el_error": 2.5,
        "problema_rutinario": 3, "problema_no_rutinario": 5, "desafio": 6}
DIF = {"B": 1.0, "M": 1.4, "A": 2.0}
ESPACIO_BASE = {"calculo_mental": "linea", "numero_que_falta": "linea", "practica": "corto", "representacion": "medio",
                "detecta_el_error": "medio", "problema_rutinario": "medio", "problema_no_rutinario": "largo",
                "desafio": "largo"}
ORDEN = ["linea", "corto", "medio", "largo", "recta", "grafico"]
LINEAS = {"linea": 1, "corto": 3, "medio": 6, "largo": 12, "recta": 4, "grafico": 12}
RECTA = re.compile(r"recta num[ée]rica|en la recta\b(?! de)|\bubica\b", re.I)

GRAFICO = re.compile(r"\bgrafica\b|\bgrafique|construye (la|el) gráfic|dibuja|represent\w* en (la recta|el plano)|"
                     r"en el plano cartesiano|\bubica\b(?!\s+bien)|para graficar|represent\w*( o \w+)? el complejo|marca en la recta|traza (la|el|una|un) (recta|gráfic|parábola)", re.I)
SISTEMA = re.compile(r"\\begin\{cases\}|sistema", re.I)
JUSTIFICA = re.compile(r"justific|explica|argument|demuestr|muestra que|¿por qué", re.I)
SOLO_RESULTADO = re.compile(r"^(calcula|escribe|completa|responde|indica|reduce|simplifica|evalúa|aproxima|"
                            r"ordena|compara|determina|expresa|identifica|clasifica)\b", re.I)

_AJ = None


def ajustes():
    global _AJ
    if _AJ is None:
        _AJ = json.load(open(RUTA_AJUSTES, encoding="utf-8")) if os.path.exists(RUTA_AJUSTES) else {}
    return _AJ


def _redondear(m):
    return max(0.5, min(10.0, round(m * 2) / 2))


def estimar(e, instruccion="", seccion=None):
    """{"minutos", "espacio"} de un ejercicio. instruccion: la de su sección (o la propia). seccion: <cont>-Snn."""
    act = e.get("actividad") or "practica"
    texto = (instruccion or "") + " " + (e.get("instruccion") or "") + " " + e["enunciado"]
    m = BASE.get(act, 1.5) * DIF.get(e["dificultad"], 1.4)
    m += max(0, len(e["enunciado"]) - 80) / 120          # leer un enunciado largo
    esp = ESPACIO_BASE.get(act, "corto")
    if SISTEMA.search(texto):
        m += 2
        esp = max(esp, "medio", key=ORDEN.index)
    if GRAFICO.search(texto):
        m += 2
        esp = "recta" if RECTA.search(texto) and not re.search(r"plano|cartesian|\(\s*-?\d+\s*,", texto) else "grafico"
    if JUSTIFICA.search(texto):
        m += 1
        esp = max(esp, "medio", key=ORDEN.index)
    if act == "practica" and e["dificultad"] == "A" and esp == "corto":
        esp = "medio"
    corta = len(e.get("solucion", "")) < 60 and not JUSTIFICA.search(texto)
    if corta and esp in ("corto", "medio") and act not in ("problema_rutinario", "problema_no_rutinario", "desafio") \
            and (SOLO_RESULTADO.search((instruccion or "").strip()) or SOLO_RESULTADO.search(e["enunciado"].strip())
                 or e["enunciado"].strip().startswith("¿")):
        esp = ORDEN[ORDEN.index(esp) - 1]      # la respuesta es un solo resultado: un escalón menos
    aj = ajustes().get(seccion or "", {})
    m *= aj.get("factor", 1.0)
    esp = aj.get("espacio", esp)
    return {"minutos": _redondear(m), "espacio": esp}


def secciones_de(ej_json):
    """{n: instrucción} de las secciones de un ejercicios.json."""
    return {s["n"]: s.get("instruccion", "") for s in ej_json.get("banco", {}).get("secciones", [])}
