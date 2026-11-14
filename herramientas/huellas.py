"""huellas.py · Congela el contenido de lo aprobado (regla 13 del validador).

Guarda en curriculo/huellas.json una huella (sha1 corta) del contenido de cada ejercicio e ítem con
verificado: true. Un id aprobado no puede cambiar de contenido: si un generador se vuelve a ejecutar y cambia un
ejercicio aprobado, el validador da error. Para cambiar algo aprobado se usa un id nuevo (y se aprueba de nuevo),
o se libera el id a propósito con --liberar ID.

    huellas_actuales()   {id: huella} de todo lo verificado en contenido/
    revisar(inf)         agrega a un Informe del validador los errores y avisos de la regla 13
Uso (desde la raíz):
    python3 herramientas/huellas.py              agrega las huellas de lo aprobado que aún no está congelado
    python3 herramientas/huellas.py --liberar ID [ID ...]   vuelve a congelar esos ids con su contenido actual"""
import glob
import hashlib
import json
import os
import sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RUTA = os.path.join(RAIZ, "curriculo", "huellas.json")
CAMPOS_EJ = ("instruccion", "enunciado", "solucion")
CAMPOS_IT = ("enunciado", "alternativas", "clave", "afirmaciones", "columna_a", "columna_b", "pares", "valor", "respuesta")


def huella(reg, campos):
    txt = json.dumps([reg.get(k) for k in campos], ensure_ascii=False, sort_keys=True)
    return hashlib.sha1(txt.encode("utf-8")).hexdigest()[:12]


def registros():
    """(id, huella, verificado) de todos los ejercicios e ítems."""
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "ejercicios.json"))):
        for e in json.load(open(f, encoding="utf-8"))["ejercicios"]:
            yield e["id"], huella(e, CAMPOS_EJ), bool(e.get("verificado"))
    for f in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "items.json"))):
        for i in json.load(open(f, encoding="utf-8"))["items"]:
            yield i["id"], huella(i, CAMPOS_IT), bool(i.get("verificado"))


def cargar():
    return json.load(open(RUTA, encoding="utf-8")) if os.path.exists(RUTA) else {}


def guardar(h):
    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(h.items())), f, ensure_ascii=False, indent=0)


def revisar(inf):
    h = cargar()
    if not h:
        inf.aviso(13, "huellas", "no hay huellas guardadas: ejecuta python3 herramientas/huellas.py")
        return
    vistos = {}
    for id_, hu, ver in registros():
        vistos[id_] = hu
    for id_, hu in h.items():
        if id_ not in vistos:
            inf.error(13, id_, "un ejercicio o ítem aprobado desapareció (su id ya no existe)")
        elif vistos[id_] != hu:
            inf.error(13, id_, "un ejercicio o ítem aprobado cambió de contenido: usa un id nuevo o libéralo con huellas.py --liberar")


def main():
    h = cargar()
    actuales = {id_: (hu, ver) for id_, hu, ver in registros()}
    if "--liberar" in sys.argv:
        ids = sys.argv[sys.argv.index("--liberar") + 1:]
        for id_ in ids:
            if id_ in actuales:
                h[id_] = actuales[id_][0]
            else:
                h.pop(id_, None)
        guardar(h)
        print(f"liberados y vueltos a congelar: {len(ids)}")
        return
    nuevos = 0
    for id_, (hu, ver) in actuales.items():
        if ver and id_ not in h:
            h[id_] = hu
            nuevos += 1
    guardar(h)
    print(f"huellas nuevas: {nuevos} · total congelado: {len(h)}")


if __name__ == "__main__":
    main()
