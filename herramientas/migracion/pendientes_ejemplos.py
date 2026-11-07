"""Tarea 6.3 (apoyo técnico): docs/PENDIENTES_EJEMPLOS_7B.md con los ejemplos de teoría que tienen todo en
enunciado. Propone un corte solo con separador claro y NO cambia los datos:
  - "Sí:", "No:", "Respuesta:"  -> corte antes del separador;
  - un solo cálculo $A=B=...$   -> enunciado $A$, resolución $=B=...$ (primer = fuera de llaves)."""
import glob
import json
import re


def primer_igual(m):
    prof = 0
    for i, c in enumerate(m):
        prof += (c == "{") - (c == "}")
        if c == "=" and prof == 0:
            return i
    return -1


def corte(t):
    m = re.search(r"\s(Sí:|No:|Respuesta:)", t)
    if m:
        return t[:m.start()].strip(), t[m.start():].strip(), m.group(1)
    mm = re.fullmatch(r"\$([^$]*)\$", t.strip())
    if mm:
        i = primer_igual(mm.group(1))
        if i > 0:
            return f"${mm.group(1)[:i]}$", f"${mm.group(1)[i:]}$", "="
    return None


filas, n, prop = [], 0, 0
for ruta in sorted(glob.glob("contenido/numeros/7B/*/teoria.json")):
    for b in json.load(open(ruta))["bloques"]:
        for k, e in enumerate(b["ejemplos"], 1):
            if e.get("resolucion"):
                continue
            n += 1
            c = corte(e["enunciado"])
            prop += bool(c)
            esc = lambda s: s.replace("|", "\\|")  # noqa: E731
            filas.append(f"| {b['subtema']} | {k} | {esc(e['enunciado'])} | "
                         + (f"{esc(c[0])} | {esc(c[1])} | {c[2]} |" if c else " |  | sin separador claro |"))
out = ["# Ejemplos por separar · 7° básico (tarea 6.3)", "",
       f"{n} ejemplos tienen todo el texto en `enunciado` y `resolucion` vacía. Hay propuesta de corte en {prop} "
       "(separador «Sí:», «No:», «Respuesta:» o un cálculo $A=B$). Nada se aplica a los datos hasta que lo apruebes;",
       "en los demás, decide tú dónde termina la pregunta.", "",
       "| Subtema | Ejemplo | Texto actual | Enunciado propuesto | Resolución propuesta | Separador |", "|---|---|---|---|---|---|"] + filas
open("docs/PENDIENTES_EJEMPLOS_7B.md", "w").write("\n".join(out) + "\n")
print(n, "ejemplos,", prop, "con propuesta")
