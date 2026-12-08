#!/usr/bin/env python3
"""Revisión de la habilidad de ejercicios e ítems con los criterios de docs/ESPECIFICACION_MAESTRA.md §3 (06-12-2026).

Debilidad 1 de la auditoría: la habilidad la había puesto el programa por palabras clave y por tipo de actividad
(por ejemplo, todo V/F quedaba como «Argumentar» y todo problema con contexto como «Modelar»). Este script aplica la
definición de la especificación: la habilidad principal es la exigencia cognitiva sin la cual no se puede responder.

  Argumentar         juzgar afirmaciones, detectar errores, decidir y justificar, propiedades generales (V/F general).
  Modelar            traducir una situación a expresión, ecuación, función o sistema, o elegir el modelo.
  Representar        cambiar de registro: leer o construir gráficos y tablas, notación, ubicar en la recta, pareados.
  Resolver problemas elegir y ejecutar una estrategia para llegar a un resultado (incluye los problemas con
                     contexto que solo piden calcular, y los V/F de un cálculo concreto).

Si los datos vienen en un gráfico o una tabla, se anota «Representar» como habilidad secundaria; si se pide
justificar un cálculo, «Argumentar».

Cada registro queda con habilidad_revision = {estado: "revisada", criterio, fecha, anterior}. habilidad_verificada
sigue en false: la confirmación es del docente (pedido de marcelo: «revisada, falta tu visto bueno»).
La habilidad no forma parte de la huella, así que no toca lo aprobado. Es idempotente.

Uso: python3 herramientas/fabricas/habilidades/habilidades.py [--informe]
     python3 herramientas/fabricas/habilidades/habilidades.py --confirmar 7B-NUM-ENT [8B-ALG-FUN ...]
       marca habilidad_verificada: true en los contenidos que el docente revisó y aprobó.
"""
import os as _os  # noqa: E402
import sys as _sys  # noqa: E402
_F = _os.path.join(_os.path.abspath(__file__).split(_os.sep + "herramientas" + _os.sep)[0], "herramientas")
for _d in ("", "web", "fabricas/base", "fabricas/figuras", "fabricas/ampliacion", "fabricas/habilidades", "fabricas/evaluaciones", "fabricas/contenidos_nuevos"):
    if _os.path.join(_F, _d).rstrip(_os.sep) not in _sys.path:
        _sys.path.append(_os.path.join(_F, _d).rstrip(_os.sep))  # las fábricas se importan entre carpetas (ver fabricas/LEEME.md)
import glob
import json
import os
import sys
import collections

RAIZ = os.path.abspath(__file__).split(os.sep + "herramientas" + os.sep)[0]
FECHA = "2026-12-06"
CRITERIO = "ESPECIFICACION_MAESTRA §3"
ESCRITAS = {"modelar_argumentar"}  # fábricas que escriben cada pregunta para una habilidad dada

import re,unicodedata
def n(s):
    s=unicodedata.normalize('NFD',str(s or '').lower()); return ''.join(c for c in s if unicodedata.category(c)!='Mn')
def limpio(s): return re.sub(r'\[\[fig:[^\]]*\]\]','',str(s or ''))
FIG=lambda raw: '[[fig:' in str(raw)
DATOS=r"(el|la|los|las) (grafico|grafica|tabla|diagrama|histograma|figura|nube)|\b(segun|observa|muestra)\b.*\b(grafic|tabla|diagrama|figura)"
ARG=(r"afirmacion|\bi\)|\bii\)|\biii\)|solo i\b|\bi y ii\b|cual(es)? (de las siguientes )?(es|son) (verdadera|falsa|correcta|incorrecta)|"
     r"(el|un|su|algun) error|cometi|en que paso|detecta|corrige|equivoc|justifica (si|que|por)|\bpor que\b|argument|explica (por|como|si)|conclu|es correct|razonamiento|demuestr|"
     r"se puede (afirmar|asegurar|deducir)|es posible (afirmar|asegurar)|tiene razon|quien tiene razon|decide si|"
     r"es (siempre|verdad|cierto)|verifica que|comprueba que|contraejemplo|que conviene mas|cual conviene|cual es mas conveniente|\bbasta\b|es suficiente|condicion suficiente")
MOD=(r"(que|cual|cuales|escribe|plantea|determina|encuentra)\b[^?]{0,40}\b(expresion|ecuacion|inecuacion|funcion|sistema|modelo|formula|regla)\b[^?]{0,80}\b(representa|modela|permite|corresponde|describe|plantea|expresa|traduce|relaciona)\b|"
     r"\bmodel(a|e|ar|o que)\b|(expresion|ecuacion|funcion|inecuacion)[^?]{0,30}(para|de) (cada|la|esta) situacion|situacion[^?]{0,40}(expresion|ecuacion)|\bplante(a|ar)\b|\btraduc|(que|cual) (tecnica|formula|metodo|modelo|distribucion) (se usa|corresponde|conviene|permite)|\bse usa:|"
     r"que (tipo de )?(funcion|modelo) (describe|representa|modela|corresponde)")
REPq=(r"\bcomo se (escribe|expresa|lee|llama|denomina)\b|\bse llama\b|\bnombre\b|notacion cientifica\b(?!.*resultado)|escrib\w* (en|como) (notacion|forma|potencia|fraccion|decimal|porcentaje|intervalo|palabras|lenguaje)|"
     r"forma (estandar|decimal|fraccionaria|canonica|factorizada|general|explicita|de potencia|de intervalo)|como intervalo|en (la )?recta numerica|\bubica\b|"
     r"que numero representa|que punto|que (grafico|grafica|diagrama|tabla)|cual (grafico|grafica|diagrama|tabla)|representad[ao]|representa (graficamente|en)|"
     r"par ordenado|cuadrante|en palabras|simbol|(lee|leer) |valor (que )?(muestra|indica)|"
     r"expresion de la funcion|ecuacion de la recta (graficada|del grafico|de la figura)|"
     r"lenguaje algebraico|lenguaje natural|expresion algebraica|como conjunto|escrib\w* el evento|la union, la interseccion|por extension|cual de los graficos|cual de las graficas|clasifica|cambia la forma|forma de escribir|\bcompon|corresponde a cada|relaciona cada|como fraccion|como decimal|como porcentaje|como raiz")
GENVF=(r"\bsiempre\b|\btodo\b|\btoda\b|\btodos\b|\btodas\b|cualquier|\bnunca\b|ningun|\bsi\b.*\bentonces\b|\bes posible\b|basta\b|"
       r"\bsolo si\b|para todo|se cumple|propiedad|implica|\bpuede\b|\bno puede\b|\bdepende\b")
def nums(s):
    t=re.sub(r'\\[a-zA-Z]+','',limpio(s)); return bool(re.search(r'\d',t))
def propone(x):
    t=x.get('tipo'); raw=x.get('enunciado','')
    e=n(limpio(raw)); ins=n(x.get('instruccion','')); s=ins+' || '+e
    act=x.get('actividad')
    datos= FIG(raw) and bool(re.search(DATOS,s)) or bool(re.search(r"\b(el|la) (grafico|grafica|tabla|histograma|diagrama)\b",s))
    if t=='terminos_pareados': return 'Representar',None
    if t=='verdadero_falso':
        if re.search(GENVF,e) or not nums(raw): return 'Argumentar',None
        if datos: return 'Representar','Resolver problemas'
        return 'Resolver problemas',None
    if act=='detecta_el_error' or re.search(ARG,s): return 'Argumentar',None
    if re.search(MOD,s): return 'Modelar',('Argumentar' if 'justific' in s else None)
    calc=re.match(r"\s*(calcula|resuelve|reduce|simplifica|desarrolla|factoriza|determina|encuentra|halla|valoriza|aplica|traslada|refleja|rota)",ins) or re.match(r"\s*(calcula|resuelve|reduce|simplifica|desarrolla|factoriza|valoriza)",e)
    if re.search(r"\b(construye|dibuja|grafica|traza|marca|representa en|ubica en)\b",s):
        if re.search(r"¿\s*(cuanto|cuantos|cuantas|cual es (el|la) (valor|medida|area|perimetro|longitud|distancia))", e):
            return 'Resolver problemas','Representar'
        return 'Representar',None
    if not calc and re.search(REPq,s): return 'Representar',None
    if FIG(raw) and re.search(r"(eje de simetria|vertice|concavidad|ceros|raices|dominio|recorrido|pendiente|intercepto)[^?]*(parabola|grafic|recta|funcion)", e) and not re.search(r"\$[^$]*[=]", limpio(raw)):
        return 'Representar',None
    sec='Representar' if datos else ('Argumentar' if 'justific' in s else None)
    return 'Resolver problemas',sec


def confirmar(codigos):
    n = 0
    for p in glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "*.json")):
        if not p.endswith(("items.json", "ejercicios.json")):
            continue
        d = json.load(open(p, encoding="utf-8"))
        if d.get("contenido") not in codigos:
            continue
        for x in d.get("items", d.get("ejercicios", [])):
            if not x.get("habilidad_verificada"):
                x["habilidad_verificada"] = True
                x.setdefault("habilidad_revision", {})["estado"] = "confirmada"
                n += 1
        with open(p, "w", encoding="utf-8") as f:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write("\n")
    print(f"{n} habilidades confirmadas por el docente en {', '.join(codigos)}")


def main():
    if "--confirmar" in sys.argv:
        return confirmar(sys.argv[sys.argv.index("--confirmar") + 1:])
    informe = "--informe" in sys.argv
    cambios = collections.Counter()
    total = 0
    for clave, rel in (("ejercicios", "ejercicios.json"), ("items", "items.json")):
        for p in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", rel))):
            d = json.load(open(p, encoding="utf-8"))
            regs = d.get(clave, []) if isinstance(d, dict) else d
            mod = False
            for x in regs:
                total += 1
                if x.get("origen") in ESCRITAS or x.get("habilidad_verificada"):  # escrita para esa habilidad, o confirmada por el docente
                    continue
                hab, sec = propone(x)
                rv = x.get("habilidad_revision") or {}
                anterior = rv.get("anterior", x.get("habilidad"))
                if x.get("habilidad") != hab:
                    cambios[(anterior, hab)] += 1
                nuevo = {"estado": "revisada", "criterio": CRITERIO, "fecha": rv.get("fecha", FECHA)}
                if anterior != hab:
                    nuevo["anterior"] = anterior
                if x.get("habilidad") != hab or rv != nuevo or x.get("habilidad_secundaria") != sec:
                    mod = True
                    x["habilidad"] = hab
                    if sec:
                        x["habilidad_secundaria"] = sec
                    else:
                        x.pop("habilidad_secundaria", None)
                    x["habilidad_revision"] = nuevo
                    x.setdefault("habilidad_verificada", False)
            if mod and not informe:
                with open(p, "w", encoding="utf-8") as f:
                    json.dump(d, f, ensure_ascii=False, indent=1)
                    f.write("\n")
    print(f"{total} registros revisados; {sum(cambios.values())} cambian de habilidad")
    for (a, b), n in cambios.most_common():
        print(f"  {a} → {b}: {n}")


if __name__ == "__main__":
    main()
