"""Exporta el banco de contenidos a MySQL para la plataforma PHP (repositorio modopaes-plataforma).

Genera en salida/mysql/:
- banco_datos.sql.gz: los INSERT de niveles, ejes, contenidos, subtemas, teoría, ejercicios, ítems y figuras.
  Se importa en phpMyAdmin (cPanel) DESPUÉS de database/01_esquema.sql de la plataforma; antes borra los datos
  del banco, así que sirve también para actualizar.
- figuras.zip: las figuras SVG ordenadas como <contenido>/<figura>.svg, para subirlas a public/figuras/ de la plataforma.

Uso (desde la raíz del repositorio guias): python3 herramientas/web/exportar_mysql.py
"""
import glob
import gzip
import json
import os
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SAL = os.path.join(RAIZ, "salida", "mysql")
NIVELES = [("7B", "7° básico"), ("8B", "8° básico"), ("1M", "1° medio"), ("2M", "2° medio"), ("3M", "3° medio"), ("4M", "4° medio")]
EJES = {"numeros": ("NUM", "Números"), "algebra": ("ALG", "Álgebra y funciones"), "geometria": ("GEO", "Geometría"),
        "datos": ("EST", "Probabilidad y estadística")}
LOTE = 200


def q(v):
    """Valor SQL seguro para MySQL/MariaDB (texto con comillas y barras escapadas, NULL, números, JSON)."""
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dict, list)):
        v = json.dumps(v, ensure_ascii=False)
    s = str(v).replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n").replace("\r", "\\r").replace("\x00", "")
    return "'" + s + "'"


def inserts(f, tabla, cols, filas):
    for k in range(0, len(filas), LOTE):
        valores = ",\n".join("(" + ",".join(q(x) for x in fila) + ")" for fila in filas[k:k + LOTE])
        f.write(f"INSERT INTO `{tabla}` (`" + "`,`".join(cols) + f"`) VALUES\n{valores};\n")


def _vigente(x):
    return x.get("revision", {}).get("estado") != "rechazado"


def main():
    os.makedirs(SAL, exist_ok=True)
    contenidos, subtemas, teoria, ejercicios, items, figuras = [], [], [], [], [], []
    carpeta_de = {}
    for archivo, (eje, _) in EJES.items():
        cat = json.load(open(os.path.join(RAIZ, "curriculo", archivo + ".json"), encoding="utf-8"))
        for orden, c in enumerate(cat["contenidos"]):
            contenidos.append((c["id"], c["nivel"], eje, c["titulo"], c.get("oa_numero"), c.get("oa_oficial"), orden))
            for k, s in enumerate(c.get("subtemas", [])):
                subtemas.append((s["id"], c["id"], s["nombre"], k + 1))
    ids_sub = {s[0] for s in subtemas}
    for d in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*"))):
        if not os.path.isdir(d):
            continue
        for tipo, nom in (("basica", "teoria.json"), ("ampliada", "teoria_ampliada.json")):
            p = os.path.join(d, nom)
            if os.path.exists(p):
                for b in json.load(open(p, encoding="utf-8")).get("bloques", []):
                    if b.get("subtema") in ids_sub:
                        teoria.append((b["subtema"], tipo, b.get("titulo"), b))
        p = os.path.join(d, "ejercicios.json")
        if os.path.exists(p):
            for e in json.load(open(p, encoding="utf-8"))["ejercicios"]:
                if e.get("subtema") in ids_sub:
                    rev = e.get("revision", {})
                    ejercicios.append((e["id"], e["subtema"], e.get("dificultad"), e.get("actividad"), e.get("habilidad"),
                                       e.get("instruccion") or e.get("instruccion_original"), e["enunciado"], e.get("solucion"),
                                       bool(e.get("verificado")), rev.get("estado", "pendiente"), e.get("origen"), e))
                    carpeta_de.setdefault(e["subtema"].rsplit("-", 1)[0], d)
        p = os.path.join(d, "items.json")
        if os.path.exists(p):
            for i in json.load(open(p, encoding="utf-8"))["items"]:
                if i.get("subtema") in ids_sub:
                    rev = i.get("revision", {})
                    items.append((i["id"], i["subtema"], i.get("tipo"), i.get("dificultad"), i.get("habilidad"), i["enunciado"],
                                  i.get("alternativas"), i.get("clave"), i.get("justificacion") or i.get("resolucion_completa"),
                                  bool(i.get("verificado")), rev.get("estado", "pendiente"), i))
    ids_cont = {c[0] for c in contenidos}
    zpath = os.path.join(SAL, "figuras.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for svg in sorted(glob.glob(os.path.join(RAIZ, "contenido", "*", "*", "*", "figuras", "*.svg"))):
            fid = os.path.splitext(os.path.basename(svg))[0]
            cont = fid.rsplit("-", 1)[0]
            if cont not in ids_cont:
                continue
            ruta = f"{cont}/{fid}.svg"
            z.write(svg, ruta)
            figuras.append((fid, cont, ruta))
    spath = os.path.join(SAL, "banco_datos.sql.gz")
    with gzip.open(spath, "wt", encoding="utf-8") as f:
        f.write("-- ModoPAESMate: datos del banco (generado por herramientas/web/exportar_mysql.py del repositorio guias)\n")
        f.write("SET NAMES utf8mb4;\nSET FOREIGN_KEY_CHECKS=0;\nSTART TRANSACTION;\n")
        for t in ("figuras", "items", "ejercicios", "teoria", "subtemas", "contenidos", "ejes", "niveles"):
            f.write(f"DELETE FROM `{t}`;\n")
        inserts(f, "niveles", ["codigo", "nombre", "orden"], [(c, n, k + 1) for k, (c, n) in enumerate(NIVELES)])
        inserts(f, "ejes", ["codigo", "nombre"], list(EJES.values()))
        inserts(f, "contenidos", ["id", "nivel", "eje", "titulo", "oa_numero", "oa_oficial", "orden"], contenidos)
        inserts(f, "subtemas", ["id", "contenido_id", "nombre", "orden"], subtemas)
        inserts(f, "teoria", ["subtema_id", "tipo", "titulo", "datos"], teoria)
        inserts(f, "ejercicios", ["id", "subtema_id", "dificultad", "actividad", "habilidad", "instruccion", "enunciado",
                                  "solucion", "verificado", "estado_revision", "origen", "datos"], ejercicios)
        inserts(f, "items", ["id", "subtema_id", "tipo", "dificultad", "habilidad", "enunciado", "alternativas", "clave",
                             "justificacion", "verificado", "estado_revision", "datos"], items)
        inserts(f, "figuras", ["id", "contenido_id", "ruta"], figuras)
        f.write("COMMIT;\nSET FOREIGN_KEY_CHECKS=1;\n")
    print(f"{len(contenidos)} contenidos, {len(subtemas)} subtemas, {len(teoria)} bloques de teoría, "
          f"{len(ejercicios)} ejercicios, {len(items)} ítems, {len(figuras)} figuras")
    for p in (spath, zpath):
        print(os.path.relpath(p, RAIZ), f"{os.path.getsize(p) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
