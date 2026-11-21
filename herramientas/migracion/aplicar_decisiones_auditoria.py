"""Aplica las decisiones estructurales de la auditoría del banco (aprobadas por el docente el 13-11-2026).

D02  verificado (sí/no) -> revision {estado: pendiente|revisado|corregir|aprobado, fecha, obs}.
     Ejercicios con verificado: true -> revisado; con false -> pendiente. Ítems -> pendiente (se revisan en D08).
D03  habilidad SOLO en ítems de selección múltiple (comentario del docente): propuesta automática, queda pendiente.
Idempotente: si un registro ya tiene revision, no lo toca.
Uso (desde la raíz):  python3 herramientas/migracion/aplicar_decisiones_auditoria.py"""
import glob
import json
import re

CONTEXTO = re.compile(r"\$\\?\\\$|pesos|\bprecio|\bcuesta|\bpaga|\bcompra|\bvende|\btienda|\bsueldo|\bahorr|\bcapital|\binterés|"
                      r"\bcrédito|\bdeuda|\btemperatura|\bmetros?\b|\bkm\b|\bkg\b|\blitros?\b|\bhoras?\b|\bminutos?\b|"
                      r"\bpoblación|\bpersonas|\bestudiantes|\balumnos|\bcurso\b|\bterreno|\bcolonia|\bbacteria|\bedificio|\bpiso\b", re.I)
ARGUMENTO = re.compile(r"\bafirmaci|\baseveraci|¿cuál\(es\)|\bes\(son\)|\bverdader|\bfals[oa]s?\b|\bsiempre\b|\bjustific|"
                       r"\bpor qué\b|\bincorrect|\berror\b|\bcorrect[oa]\b|\bnecesariamente", re.I)
REPRESENTA = re.compile(r"\brecta numérica|\bgráfic|\bfigura|\[\[fig:|\btabla\b|\bse representa|\bequivale a\b|\bescrit[oa] como|"
                        r"\bnotación|\bforma (decimal|fraccionaria|exponencial|logarítmica|binomial|polar)|\bexpresión equivalente|"
                        r"\bplano\b|\bpunto\b", re.I)


def habilidad_sm(i):
    e = i["enunciado"] + " " + " ".join(i["alternativas"])
    if CONTEXTO.search(i["enunciado"]):
        return "Modelar"
    if ARGUMENTO.search(e):
        return "Argumentar"
    if REPRESENTA.search(e):
        return "Representar"
    return "Resolver problemas"


def main():
    n_ej = n_it = n_hab = 0
    for f in sorted(glob.glob("contenido/*/*/*/ejercicios.json")):
        d = json.load(open(f, encoding="utf-8"))
        for e in d["ejercicios"]:
            if "revision" in e:
                continue
            v = e.pop("verificado", False)
            e["revision"] = {"estado": "revisado" if v is True else "pendiente", "fecha": "", "obs": ""}
            n_ej += 1
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(f, "a").write("\n")
    for f in sorted(glob.glob("contenido/*/*/*/items.json")):
        d = json.load(open(f, encoding="utf-8"))
        for i in d["items"]:
            if "revision" not in i:
                i["revision"] = {"estado": "pendiente", "fecha": "", "obs": ""}
                n_it += 1
            if i["tipo"] == "seleccion_multiple" and not i.get("habilidad"):
                i["habilidad"] = habilidad_sm(i)
                n_hab += 1
        json.dump(d, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(f, "a").write("\n")
    print(f"{n_ej} ejercicios con revision; {n_it} ítems con revision; {n_hab} habilidades propuestas")


if __name__ == "__main__":
    main()
