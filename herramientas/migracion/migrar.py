"""migrar.py · Migración de 7° básico a datos (fase 2 del plan de mejoras).

Lee:
  salida/fabricas/crudo/*.json            contenido completo exportado por las fábricas (python3 construir.py)
  herramientas/fabricas/destacados.py      recuadros ¡Importante! y Observación (tarea 2.4)
  herramientas/migracion/mapeo_7B.json     catálogo de subtemas y asignación sección -> subtema y actividad (propuesta docente)
  herramientas/migracion/numeros_v06_original.json
Escribe:
  curriculo/numeros.json                   catálogo con códigos nuevos (subtemas con código en 7°)
  contenido/numeros/7B/<tema>/{teoria,ejercicios,items}.json
  figuras/<código>.tex                     fuente TikZ/LaTeX de cada figura (el .svg lo produce figuras_svg.py)
  herramientas/migracion/equivalencias_7B.json   códigos antiguos -> nuevos (tarea 2.6)

Después de migrar, los JSON son la fuente: este script no se vuelve a ejecutar para 7°, salvo que se quiera rehacer
la migración desde cero (sobrescribe los JSON, incluidas las correcciones hechas a mano). Para los otros niveles se
copia el método: se agrega su mapeo y su entrada en CONTENIDOS.
Uso (desde la raíz):  python3 herramientas/migracion/migrar.py [--forzar]"""
import json
import os
import re
import sys

CRUDO = "salida/fabricas/crudo"
MIG = "herramientas/migracion"

# Códigos nuevos de los 18 contenidos (tarea 2.6). Tema en 2 a 4 letras.
CODIGOS = {
    "7B-enteros-adicion": "7B-NUM-ENT", "7B-divisibilidad": "7B-NUM-DIV", "7B-fracciones-positivas": "7B-NUM-FRAC",
    "7B-porcentajes": "7B-NUM-PORC", "7B-potencias-base10": "7B-NUM-POT",
    "8B-enteros-multiplicacion": "8B-NUM-ENT", "8B-racionales": "8B-NUM-RAC", "8B-potencias": "8B-NUM-POT",
    "8B-raiz-cuadrada": "8B-NUM-RAIZ", "8B-variacion-porcentual": "8B-NUM-PORC",
    "1M-racionales": "1M-NUM-RAC", "1M-potencias": "1M-NUM-POT",
    "2M-reales": "2M-NUM-REAL", "2M-raices": "2M-NUM-RAIZ", "2M-potencias-racionales": "2M-NUM-POT", "2M-logaritmos": "2M-NUM-LOG",
    "3M-complejos": "3M-NUM-COMP", "4M-financiera": "4M-NUM-FIN",
}
# Contenidos migrados: código -> (carpeta, nombre en las fábricas, prefijo antiguo de ítems)
CONTENIDOS = {
    "7B-NUM-ENT": ("enteros", "7b_enteros", "7B-ENT"),
    "7B-NUM-DIV": ("divisibilidad", "7b_divisibilidad", "7B-DIV"),
    "7B-NUM-FRAC": ("fracciones", "7b_racionales", "7B-RAC"),
    "7B-NUM-PORC": ("porcentajes", "7b_porcentajes", "7B-PORC"),
    "7B-NUM-POT": ("potencias", "7b_potencias10", "7B-P10"),
    "8B-NUM-ENT": ("enteros", "8b_enteros", "8B-ENT"),
    "8B-NUM-RAC": ("racionales", "8b_racionales", "8B-RAC"),
    "8B-NUM-POT": ("potencias", "8b_potencias", "8B-POT"),
    "8B-NUM-RAIZ": ("raiz_cuadrada", "8b_raiz_cuadrada", "8B-RAIZ"),
    "8B-NUM-PORC": ("variacion_porcentual", "8b_variacion_porcentual", "8B-VAR"),
    "1M-NUM-RAC": ("racionales", "1m_racionales", "1M-RAC"),
    "1M-NUM-POT": ("potencias", "1m_potencias", "1M-POT"),
    "2M-NUM-REAL": ("reales", "2m_reales", "2M-REAL"),
    "2M-NUM-RAIZ": ("raices", "2m_raices", "2M-RAIZ"),
    "2M-NUM-POT": ("potencias_racionales", "2m_potencias_racionales", "2M-PRA"),
    "2M-NUM-LOG": ("logaritmos", "2m_logaritmos", "2M-LOG"),
    "3M-NUM-COMP": ("complejos", "3m_complejos", "3M-COMP"),
    "4M-NUM-FIN": ("financiera", "4m_financiera", "4M-FIN"),
}
# Texto de nivel que usan las plantillas; se deriva del código (tarea 2.5). armar_guia.py usa la misma tabla.
NIVEL_TEXTO = {"7B": r"7.\textsuperscript{o} básico", "8B": r"8.\textsuperscript{o} básico",
               "1M": r"1.\textsuperscript{o} medio", "2M": r"2.\textsuperscript{o} medio",
               "3M": r"3.\textsuperscript{o} medio", "4M": r"4.\textsuperscript{o} medio"}
NIVEL_FICHA = {"7B": (r"$7^\circ$ Básico", r"$7^\circ$ básico"), "8B": (r"$8^\circ$ Básico", r"$8^\circ$ básico"),
               "1M": (r"$1^\circ$ Medio", r"$1^\circ$ medio"), "2M": (r"$2^\circ$ Medio", r"$2^\circ$ medio"),
               "3M": (r"$3^\circ$ Medio", r"$3^\circ$ medio"), "4M": (r"$4^\circ$ Medio", r"$4^\circ$ medio")}

# ----------------------------------------------------------------------------------------- figuras
FIG_ENTORNO = re.compile(r"\\begin\{(center|tikzpicture|tabular)\}")


def _grupo(s, i):
    """s[i] == '{' -> índice después de la llave que la cierra."""
    assert s[i] == "{", s[i:i + 30]
    prof = 0
    for j in range(i, len(s)):
        if s[j] == "{" and s[j - 1] != "\\":
            prof += 1
        elif s[j] == "}" and s[j - 1] != "\\":
            prof -= 1
            if prof == 0:
                return j + 1
    raise ValueError("llave sin cerrar: " + s[i:i + 60])


def _opcional(s, i):
    if i < len(s) and s[i] == "[":
        return s.index("]", i) + 1
    return i


class Figuras:
    """Saca las figuras del texto y deja en su lugar la marca [[fig:CÓDIGO]].
    Figuras: entornos center/tikzpicture/tabular completos, \\tikz[...]{...}, \\fcirc, \\fbarra, \\rectafrac, \\fp, \\fn."""

    def __init__(self, contenido, desde_disco=False):
        self.contenido, self.fuentes, self.usos = contenido, {}, {}
        if desde_disco:  # continúa la numeración de las figuras ya migradas de este contenido
            import glob
            for f in sorted(glob.glob(f"figuras/{contenido}-F*.tex")):
                self.fuentes[open(f).read().rstrip("\n")] = os.path.basename(f)[:-4]

    def codigo(self, fuente):
        if fuente not in self.fuentes:
            self.fuentes[fuente] = f"{self.contenido}-F{len(self.fuentes) + 1:03d}"
        return self.fuentes[fuente]

    def extraer(self, s):
        if not isinstance(s, str) or "\\" not in s:
            return s
        out, i = [], 0
        while i < len(s):
            m = None
            if s.startswith("\\begin{", i):
                m = FIG_ENTORNO.match(s, i)
            if m:
                fin = s.index(f"\\end{{{m.group(1)}}}", i) + len(f"\\end{{{m.group(1)}}}")
                out.append(f"[[fig:{self.codigo(s[i:fin])}]]"); i = fin; continue
            if s.startswith("{\\renewcommand", i):  # tabla con \arraystretch propio: el grupo completo es la figura
                fin = _grupo(s, i)
                out.append(f"[[fig:{self.codigo(s[i:fin])}]]"); i = fin; continue
            if s.startswith("\\tikz", i) and not s.startswith("\\tikzpicture", i):
                j = _opcional(s, i + 5)
                fin = _grupo(s, j)
                out.append(f"[[fig:{self.codigo(s[i:fin])}]]"); i = fin; continue
            hecho = False
            for mac, nargs in (("\\fcirc", 2), ("\\fbarra", 2), ("\\rectafrac", 5)):
                if s.startswith(mac + "{", i):
                    j = i + len(mac)
                    for _ in range(nargs):
                        j = _grupo(s, j)
                    out.append(f"[[fig:{self.codigo(s[i:j])}]]"); i = j; hecho = True; break
            if hecho:
                continue
            m = re.compile(r"\\f[pn](?![A-Za-z])").match(s, i)
            if m:
                out.append(f"[[fig:{self.codigo(m.group(0))}]]"); i = m.end(); continue
            out.append(s[i]); i += 1
        return "".join(out)

    def guardar(self):
        os.makedirs("figuras", exist_ok=True)
        for fuente, cod in self.fuentes.items():
            open(f"figuras/{cod}.tex", "w").write(fuente + "\n")


def figuras_en(*textos):
    cods = []
    for t in textos:
        for c in re.findall(r"\[\[fig:([A-Z0-9-]+)\]\]", t or ""):
            if c not in cods:
                cods.append(c)
    return cods


# ----------------------------------------------------------------------------------------- destacados
def leer_destacados():
    src = open("herramientas/fabricas/destacados.py").read().split("\ntotal = 0")[0]
    ns = {}
    exec(src, ns)
    return ns["N"]


# ----------------------------------------------------------------------------------------- migración
def cargar(nombre):
    p = f"{CRUDO}/{nombre}.json"
    return json.load(open(p))["datos"] if os.path.exists(p) else None


def migrar_teoria(cod, crudo, cat, dest, fig, avisos):
    ficha = cargar("ficha_" + crudo)
    nivel = cod[:2]
    assert ficha["curso"] == NIVEL_FICHA[nivel][0], ficha["curso"]
    por_titulo = {s["nombre"]: s["id"] for s in cat}
    # recuadros: igual que destacados.py, solo el primero por subtema y solo si el subtema existe
    recuadros = {}
    for titulo, tipo, texto in dest.get("ficha_" + crudo, []):
        if titulo not in por_titulo:
            avisos.append(f"destacados.py: '{titulo}' no es un subtema de la ficha {crudo} (el recuadro nunca se imprimió)")
            continue
        if titulo in recuadros:
            avisos.append(f"destacados.py: segundo recuadro para '{titulo}' en {crudo} (nunca se imprimió)")
            continue
        recuadros[titulo] = (tipo, texto)
    bloques = []
    for b in ficha["bloques"]:
        imp = [recuadros[b["titulo"]][1]] if recuadros.get(b["titulo"], ("",))[0] == "importante" else []
        obs = [recuadros[b["titulo"]][1]] if recuadros.get(b["titulo"], ("",))[0] == "observacion" else []
        x = fig.extraer
        if b["tipo"] == "sub":
            bl = dict(subtema=por_titulo[b["titulo"]], titulo=b["titulo"], explicacion=x(b["explicacion"]),
                      definicion=x(b["formula"]) or "", recordemos=x(b["recordemos"]) or "",
                      recuadro=dict(titulo=b["recuadro"][0], contenido=x(b["recuadro"][1])) if b["recuadro"] else None,
                      importante=[x(t) for t in imp], observacion=[x(t) for t in obs],
                      ejemplos=[dict(enunciado=x(e), resolucion="") for e in b["ejemplos"]],
                      ilustracion=x(b["extra"]) or "",
                      ejercicios=dict(instruccion=x(b["instr"]), columnas=b["cols"], numeracion=b["lista_ej"],
                                      lista=[dict(enunciado=x(e["enunciado"]), solucion=x(e["solucion"])) for e in b["ejercicios"]]))
        else:
            bl = dict(subtema=por_titulo[b["titulo"]], titulo=b["titulo"], tipo="problemas",
                      explicacion=x(b["explicacion"]), explicacion_estandar=b["intro_por_defecto"],
                      definicion="", recordemos="", recuadro=None, importante=[x(t) for t in imp], observacion=[x(t) for t in obs],
                      ejemplos=[dict(enunciado=x(b["ejemplo"]), resolucion="", pasos=[x(p) for p in b["pasos"]])],
                      ilustracion="",
                      ejercicios=dict(instruccion="", columnas=1, numeracion="Alph",
                                      lista=[dict(enunciado=x(e["enunciado"]), solucion=None) for e in b["ejercicios"]]))
        bl["figuras"] = figuras_en(json.dumps(bl, ensure_ascii=False))
        bloques.append(bl)
    cab = dict(numero=ficha["numero"], titulo=fig.extraer(ficha["tema"]), oa=dict(numero=ficha["oa_num"], texto=ficha["oa_texto"]),
               objetivo=ficha["oa_guia"], indicadores=ficha["indicadores"], definicion=fig.extraer(ficha["definicion"]),
               ejemplo=fig.extraer(ficha["ejemplo"]))
    if ficha["oa_nivel"] != NIVEL_FICHA[nivel][1]:  # p. ej. ficha de nivelación con OA de otro curso
        cab["oa"]["nivel_texto"] = ficha["oa_nivel"]
    cab["figuras"] = figuras_en(cab["definicion"], cab["ejemplo"])
    return dict(contenido=cod, ficha=cab, bloques=bloques)


def migrar_ejercicios(cod, crudo, mapeo, fig, equiv):
    banco = cargar("banco_" + crudo)
    if banco is None:
        return None
    assert banco["nivel"] == NIVEL_TEXTO[cod[:2]]
    secs, ejs, n = [], [], 0
    for k, s in enumerate(banco["secciones"], 1):
        ms = mapeo["secciones"][cod][s["titulo"]]
        secs.append(dict(n=k, titulo=s["titulo"], instruccion=s["instr"], columnas=s["cols"], columnas_solucion=s["cols_sol"],
                         nota=fig.extraer(s["nota"]), subtema=ms["subtema"], actividad=ms["actividad"]))
        for enun, sol, dif in s["items"]:
            n += 1
            me = mapeo["ejercicios"].get(cod, {}).get(str(n), ms)
            e = dict(id=f"{cod}-E{n:03d}", subtema=me["subtema"], actividad=me["actividad"], dificultad=dif,
                     instruccion="", instruccion_original=s["instr"],  # 6.1: el docente aprueba cada instrucción
                     enunciado=fig.extraer(enun), solucion=fig.extraer(sol))
            f = figuras_en(e["enunciado"], e["solucion"])
            if f:
                e["figura"] = f[0] if len(f) == 1 else f
            e["verificado"] = True
            e["seccion"] = k
            ejs.append(e)
            equiv[f"banco_{crudo}#{n}"] = e["id"]
    return dict(contenido=cod, banco=dict(titulo=banco["tema"], tema_corto=banco["tema_corto"], subtitulo=banco["subtitulo"],
                                          oa=banco["oa"], secciones=secs), ejercicios=ejs)


def migrar_items(cod, crudo, pref, cat, mapeo, fig, equiv):
    d = cargar("items_" + crudo)
    assert d["nivel"] == NIVEL_TEXTO[cod[:2]] and d["nivel_corto"] == cod[:2] and d["prefijo"] == pref
    por_nombre = {s["nombre"]: s["id"] for s in cat}
    etiq = mapeo["etiquetas_items"].get(cod, {})
    x = fig.extraer

    def subtema(viejo, nombre):
        return mapeo["items_por_id"].get(viejo) or por_nombre.get(nombre) or etiq[nombre]

    items = []
    for tipo, lista, sigla in (("seleccion_multiple", d["sm"], "SM"), ("verdadero_falso", d["vf"], "VF"),
                               ("terminos_pareados", d["tp"], "TP")):
        for i, it in enumerate(lista, 1):
            viejo, nuevo = f"{pref}-{sigla}{i:02d}", f"{cod}-{sigla}{i:02d}"
            base = dict(id=nuevo, subtema=subtema(viejo, it["contenido"]), tipo=tipo, dificultad=it["dif"])
            if sigla == "SM":
                base.update(enunciado=x(it["enunciado"]))
                if it["extra"]:
                    base["complemento"] = x(it["extra"])
                base.update(alternativas=[x(a[0]) for a in it["alts"]], clave=it["clave"],
                            errores={"ABCD"[k]: x(a[1]) for k, a in enumerate(it["alts"]) if a[1]})
            elif sigla == "VF":
                base.update(enunciado=x(it["afirmacion"]), valor=it["valor"], justificacion=x(it["justificacion"]))
            else:
                base.update(enunciado=x(it["instr"]), columna_a=[x(t) for t in it["a"]], columna_b=[x(t) for t in it["b"]],
                            pares={str(k + 1): c for k, c in enumerate(it["clave"])})
            f = figuras_en(json.dumps(base, ensure_ascii=False))
            if f:
                base["figura"] = f[0] if len(f) == 1 else f
            items.append(base)
            equiv[viejo] = nuevo
    return dict(contenido=cod, banco_items=dict(titulo=d["tema"], tema_corto=d["tema_corto"], oa=d["oa"]), items=items)


def catalogo(mapeo, viejo):
    """curriculo/numeros.json con códigos nuevos. Los niveles no migrados conservan sus subtemas sin código."""
    lineas_corr = {"2M-reales": "reales"}  # propuesta tarea 1.7: línea principal "Irracionales y reales", fase C
    out = dict(eje="NUM", nombre="Números", version="1.0", fuentes=viejo["fuentes"],
               nota=("Catálogo del eje Números. Cada contenido corresponde a una celda de curriculo/progresion.json "
                     "(misma línea, nivel y fase), salvo los marcados como nivelación. Los subtemas con código son los "
                     "que usan teoria.json, ejercicios.json e items.json. Los contenidos con estado 'por_migrar' "
                     "conservan sus subtemas sin código hasta que se migre su nivel."),
               contenidos=[])
    for c in viejo["contenidos"]:
        cod = CODIGOS[c["id"]]
        n = dict(id=cod, nivel=c["nivel"], eje="NUM", linea=lineas_corr.get(c["id"], c["linea"]), fase=c["fase"],
                 titulo=c["titulo"], oa_numero=c["oa_numero"], oa_oficial=c["oa_oficial"], oa_resumen=c["oa_resumen"],
                 oa_verificado=c["oa_verificado"])
        if c.get("oa_nota"):
            n["oa_nota"] = c["oa_nota"]
        if c["id"] == "7B-divisibilidad":
            n["nivelacion"] = True
            n["nota"] = "Ficha de nivelación con OA de 6° básico; no tiene celda propia en la progresión."
        if c.get("ampliacion"):
            n["ampliacion"] = c["ampliacion"]
        n["prerrequisitos"] = [CODIGOS[p] for p in c["prerrequisitos"]]
        n["continua_en"] = [CODIGOS[p] for p in c["continua_en"]]
        if cod in CONTENIDOS:
            n["estado"] = "migrado"
            n["carpeta"] = f"contenido/numeros/{cod[:2]}/{CONTENIDOS[cod][0]}"
            n["subtemas"] = mapeo["catalogo"][cod]
        else:
            n["estado"] = "por_migrar"
            n["subtemas_sin_codigo"] = c["subtemas"]
        n["id_v06"] = c["id"]
        out["contenidos"].append(n)
    return out


def actualizar_catalogo(nivel, mapeo):
    """Marca como migrados los contenidos de un nivel en curriculo/numeros.json, sin tocar los demás niveles."""
    cat = json.load(open("curriculo/numeros.json"))
    nuevos = []
    for c in cat["contenidos"]:
        if c["id"][:2] == nivel and c["id"] in CONTENIDOS:
            n = {k: v for k, v in c.items() if k not in ("estado", "subtemas_sin_codigo", "id_v06", "carpeta", "subtemas")}
            n["estado"] = "migrado"
            n["carpeta"] = f"contenido/numeros/{nivel}/{CONTENIDOS[c['id']][0]}"
            n["subtemas"] = mapeo["catalogo"][c["id"]]
            n["subtemas_v06"] = c.get("subtemas_sin_codigo", c.get("subtemas_v06", []))
            n["id_v06"] = c["id_v06"]
            c = n
        nuevos.append(c)
    cat["contenidos"] = nuevos
    json.dump(cat, open("curriculo/numeros.json", "w"), ensure_ascii=False, indent=1)


def main():
    """Uso: python3 herramientas/migracion/migrar.py NIVEL [--forzar]   (NIVEL = 7B, 8B, 1M, 2M, 3M, 4M)"""
    nivel = next((a for a in sys.argv[1:] if not a.startswith("--")), "7B")
    cods = [c for c in CONTENIDOS if c[:2] == nivel]
    hecho = [c for c in cods if os.path.exists(f"contenido/numeros/{nivel}/{CONTENIDOS[c][0]}/teoria.json")]
    if hecho and "--forzar" not in sys.argv:
        sys.exit(f"{nivel} ya está migrado ({', '.join(hecho)}); los JSON de contenido/ son la fuente. "
                 "Usa --forzar para rehacer la migración desde cero (se pierden las correcciones hechas en los JSON).")
    mapeo = json.load(open(f"{MIG}/mapeo_{nivel}.json"))
    dest = leer_destacados()
    if nivel == "7B":  # primera migración: arma el catálogo completo desde la v0.6
        json.dump(catalogo(mapeo, json.load(open(f"{MIG}/numeros_v06_original.json"))),
                  open("curriculo/numeros.json", "w"), ensure_ascii=False, indent=1)
    else:
        actualizar_catalogo(nivel, mapeo)
    equiv = {"contenidos": {k: v for k, v in CODIGOS.items() if v[:2] == nivel}, "subtemas": {}, "ejercicios": {}, "items": {}}
    avisos = []
    for cod in cods:
        carpeta, crudo, pref = CONTENIDOS[cod]
        fig = Figuras(cod)
        subs = mapeo["catalogo"][cod]
        for s in subs:
            equiv["subtemas"][f"{cod}|{s['nombre']}"] = s["id"]
        d = f"contenido/numeros/{nivel}/{carpeta}"
        os.makedirs(d, exist_ok=True)
        t = migrar_teoria(cod, crudo, subs, dest, fig, avisos)
        e = migrar_ejercicios(cod, crudo, mapeo, fig, equiv["ejercicios"])
        i = migrar_items(cod, crudo, pref, subs, mapeo, fig, equiv["items"])
        json.dump(t, open(f"{d}/teoria.json", "w"), ensure_ascii=False, indent=1)
        if e is None:
            e = dict(contenido=cod, banco=None, ejercicios=[])
            avisos.append(f"{cod}: sin banco generado por las fábricas (ejercicios.json queda vacío)")
        json.dump(e, open(f"{d}/ejercicios.json", "w"), ensure_ascii=False, indent=1)
        json.dump(i, open(f"{d}/items.json", "w"), ensure_ascii=False, indent=1)
        fig.guardar()
        print(f"{cod}: {len(t['bloques'])} bloques, {len(e['ejercicios'])} ejercicios, {len(i['items'])} ítems, {len(fig.fuentes)} figuras")
    json.dump(equiv, open(f"{MIG}/equivalencias_{nivel}.json", "w"), ensure_ascii=False, indent=1)
    for a in avisos:
        print("aviso:", a)


if __name__ == "__main__":
    main()
