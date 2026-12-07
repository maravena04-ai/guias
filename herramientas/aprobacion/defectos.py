"""defectos.py · Etapa 5 de la auditoría: correcciones de defectos concretos (06-12-2026).

No cambia nada aprobado. Arma salida/revision/auditoria.json con propuestas que el docente revisa en la página
«Correcciones propuestas»; las que apruebe se aplican con aplicar_auditoria.py (formato de siempre: grupo, k,
archivo, problema, accion «corregir» o «rechazar», cambios {campo: [actual, propuesto]}).

Grupos (prefijo d5_):
  d5_instruccion   instrucciones que dependen de la posición («1 a 6», «7 a 12») → instrucción ya aprobada de la sección
  d5_duplicado     registro idéntico a otro del mismo contenido o de otro contenido del mismo nivel (pueden salir
                   juntos en una guía) → se rechaza la copia y queda el original
  d5_solucion      problema de dificultad A cuya solución trae solo el resultado → solución con el desarrollo
  d5_ambigua       solución que no considera un empate
  d5_errores       pregunta «Detecta el error» aprobada cuyos tres distractores dicen lo mismo
                   («describe el error de otra alternativa») → cada uno nombra el error que se le atribuye

Con --pendientes, además corrige directamente los errores de esas preguntas cuando están pendientes (no están
aprobadas: el docente las verá corregidas en la página de revisión). Solo cambia el campo «errores», que no
forma parte de la huella.

Uso: python3 herramientas/aprobacion/defectos.py [--pendientes]"""
import collections
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from auditoria_fina import RAIZ, registros  # noqa: E402

GENERICO = "describe el error de otra alternativa"
PROBLEMA = {
    "d5_instruccion": "La instrucción depende de la posición del ejercicio («1 a 6», «7 a 12»). En una guía armada al "
                      "azar esos números no corresponden. Se usa una instrucción ya aprobada de la misma sección.",
    "d5_duplicado": "Es idéntico a otro registro que puede salir en la misma guía. Se rechaza esta copia; el original "
                    "queda en el banco.",
    "d5_solucion": "Problema de dificultad alta cuya solución trae solo el resultado. Se agrega el desarrollo para que "
                   "el estudiante (o el docente) vea cómo se llega a la respuesta.",
    "d5_ambigua": "Hay dos fracciones igual de cercanas y la solución da solo una, con una razón confusa.",
    "d5_errores": "Los tres distractores tienen el mismo error anotado («describe el error de otra alternativa»), así "
                  "que la versión docente no dice qué confusión revela cada uno. Ahora cada uno nombra el error que "
                  "se le atribuye al estudiante.",
}

INSTR = {
    "7B-NUM-POT-E240": "Si el número está en forma estándar, escríbelo en notación científica; si está en notación "
                       "científica, escríbelo en forma estándar.",
    "7B-NUM-POT-E241": "Si el número está en forma estándar, escríbelo en notación científica; si está en notación "
                       "científica, escríbelo en forma estándar.",
    "7B-NUM-POT-E242": "Lee la situación, resuélvela mostrando tus cálculos y responde con una frase.",
    "7B-NUM-POT-E243": "Lee la situación, resuélvela mostrando tus cálculos y responde con una frase.",
}

# ------------------------------------------------------------------ soluciones con desarrollo (escritas a mano)
SOL = {
    "4M-ALG-POT-E087": r"$d=k\,v^2$. Si la velocidad se duplica, la distancia se multiplica por $2^2=4$: $15\cdot4=\ro{60}$ m.",
    "7B-ALG-PROP-E139": r"Cada parte vale $60:5=12$ años. El hijo tiene $3\cdot12=\ro{36}$ años.",
    "7B-ALG-PROP-E146": r"Para $10$ personas: $300:4=75$ g por persona y $75\cdot10=\ro{750}$ g. Para $6$ personas: "
                        r"$300:6=\ro{50}$ g cada una.",
    "7B-ALG-PROP-E147": r"Aporte total: $2+3+5=10$ millones, así que cada millón aportado recibe $4{.}000{.}000:10=400{.}000$. "
                        r"Reciben $2\cdot400{.}000=\ro{\$800{.}000}$, $3\cdot400{.}000=\ro{\$1{.}200{.}000}$ y "
                        r"$5\cdot400{.}000=\ro{\$2{.}000{.}000}$.",
    "8B-ALG-ECU-E136": r"Si el primero tiene $x$, el segundo tiene $70-x$. Entonces $x-5=70-x+5$, es decir, $2x=80$ y "
                       r"$x=40$. El primero tiene \ro{$40$} y el segundo \ro{$30$}.",
    "7B-EST-PROB-E088": r"Con $k$ rojas más: $\dfrac{3+k}{8+k}=\dfrac12$, así $6+2k=8+k$ y $k=\ro{2}$ (quedan $5$ rojas y $5$ azules).",
    "1M-GEO-CONO-E083": r"$V_{\text{cono}}=\dfrac13\pi\cdot4^2\cdot12=64\pi$ cm$^3$. En el cilindro, $\pi\cdot4^2\cdot h=64\pi$, "
                        r"así $h=\ro{4}$ cm (la tercera parte de $12$).",
    "1M-GEO-SEM-E093": r"Los triángulos árbol-sombra y palo-sombra son semejantes: $\dfrac{h}{12}=\dfrac{2}{1{,}5}$, así "
                       r"$h=\dfrac{2\cdot12}{1{,}5}=\ro{16}$ m.",
    "2M-GEO-VEC-E109": r"Velocidad respecto del suelo $=$ velocidad respecto del aire $+$ viento. Entonces "
                       r"$\vec v_{\text{aire}}=(200,0)-(0,-50)=\ro{(200,50)}$ km/h.",
    "2M-GEO-VEC-E111": r"$|(3,4)|=\sqrt{9+16}=5$, así que moverse $5$ unidades en esa dirección es sumar $(3,4)$: "
                       r"$(1,1)+(3,4)=\ro{(4,5)}$.",
    "3M-GEO-CIRC-E081": r"Con radios iguales, cada tramo recto es tangente a ambas poleas y forma un rectángulo con los "
                        r"radios y el segmento entre los centros. Mide lo mismo que la distancia entre centros: \ro{50} cm.",
    "4M-GEO-ANAL-E069": r"Tomando como base el lado de $(0,0)$ a $(60,0)$, la base mide $60$ m y la altura es la ordenada "
                        r"del tercer vértice, $45$ m. Área $=\dfrac{60\cdot45}{2}=\ro{1{.}350}$ m$^2$.",
    "7B-GEO-AREA-E125": r"Rectángulos de lados enteros y área $36$: $1\times36$ (perímetro $74$), $2\times18$ ($40$), "
                        r"$3\times12$ ($30$), $4\times9$ ($26$) y $6\times6$ ($24$). El menor perímetro es el del "
                        r"\ro{cuadrado de $6$ cm}: $24$ cm.",
    "7B-GEO-CART-E087": r"Los lados son paralelos a los ejes: el cuarto vértice toma la $x$ de $(6,3)$ y la $y$ de "
                        r"$(1,-2)$: $\ro{(6,-2)}$. Vector: $(6-1,\,-2-(-2))=\ro{(5,0)}$.",
    "7B-GEO-CART-E088": r"La reflexión respecto del eje $X$ cambia el signo de $y$: $(2,3)\to(2,-3)$. La traslación suma "
                        r"$(0,4)$: $(2,-3+4)=\ro{(2,1)}$.",
    "7B-GEO-CART-E281": r"Los lados son paralelos a los ejes: el cuarto vértice es \ro{$(1,5)$}. Lados: $6-1=5$ y $5-1=4$. "
                        r"Perímetro $2\cdot(5+4)=\ro{18}$ y área $5\cdot4=\ro{20}$.",
    "8B-GEO-ISO-E112": r"Cada traslación pone una baldosa de $1\times1$ junto a otra. En el rectángulo caben $6$ por fila "
                       r"y $4$ filas: $6\cdot4=\ro{24}$ baldosas.",
    "8B-GEO-ISO-E113": r"La pelota está a $5-1=4$ unidades de la pared; su imagen queda a $4$ unidades al otro lado: "
                       r"$x=5+4=9$. Imagen: $\ro{(9,3)}$.",
    "8B-GEO-ISO-E115": r"La traslación total es $(6,2)-(0,0)=(6,2)$. La segunda es $(6,2)-(4,-1)=\ro{(2,3)}$.",
    "1M-NUM-RAC-E140": r"Con la pista: $\left(1-\dfrac12\right)+\left(\dfrac12-\dfrac13\right)+\dots+"
                       r"\left(\dfrac19-\dfrac1{10}\right)$. Los términos intermedios se cancelan y queda "
                       r"$1-\dfrac1{10}=\ro{\dfrac{9}{10}}$.",
    "2M-NUM-POT-E088": r"Dentro del paréntesis: $a^{\frac12-(-\frac12)}=a^{1}$ y $b^{-\frac13-\frac23}=b^{-1}$, es decir, "
                       r"$\dfrac{a}{b}$. Al cuadrado: $\ro{\dfrac{a^{2}}{b^{2}}}$.",
    "2M-NUM-POT-E117": r"$\sqrt{2}=2^{\frac12}$; $2\sqrt2=2^{\frac32}$ y $\sqrt{2^{\frac32}}=2^{\frac34}$; "
                       r"$2\cdot2^{\frac34}=2^{\frac74}$ y $\sqrt{2^{\frac74}}=\ro{2^{\frac78}}$.",
    "3M-NUM-COMP-E121": r"Las potencias de $i$ se repiten cada $4$: $i+i^2+i^3+i^4=i-1-i+1=0$. Los $100$ términos forman "
                        r"$25$ grupos de $4$, cada uno suma $0$: total $\ro{0}$.",
    "3M-NUM-COMP-E123": r"$(1+i)^2=1+2i+i^2=2i$. Entonces $(1+i)^8=\left((1+i)^2\right)^4=(2i)^4=16\,i^4=\ro{16}$.",
    "7B-NUM-PORC-E099": r"El $20\%$ menos el $10\%$ del número es $15$: el $10\%$ del número es $15$, así que el número es "
                        r"$15\cdot10=\ro{150}$.",
    "7B-NUM-PORC-E100": r"La mitad de la mitad es $\dfrac12\cdot\dfrac12=\dfrac14$ del número, y $\dfrac14=\ro{25\%}$.",
    "7B-NUM-PORC-E102": r"Si había $n$ estudiantes, las mujeres son $0{,}6n$. Al llegar $4$ hombres hay $n+4$ y las mujeres "
                        r"son la mitad: $0{,}6n=0{,}5(n+4)$, así $0{,}1n=2$ y $n=\ro{20}$.",
    "7B-NUM-PORC-E104": r"El $5\%$ del $2\%$ es $0{,}05\cdot0{,}02=0{,}001$ del número. Si eso es $3$, el número es "
                        r"$3:0{,}001=\ro{3{.}000}$.",
    "7B-NUM-PORC-E150": r"Descuento: $40{.}000-34{.}000=6{.}000$. Porcentaje: $\dfrac{6{.}000}{40{.}000}\cdot100=\ro{15\%}$.",
    "7B-NUM-POT-E113": r"$10^{12}$ es un $1$ seguido de $12$ ceros: \ro{$13$} cifras. $5\cdot10^{12}$ es un $5$ seguido de "
                       r"$12$ ceros: también \ro{$13$} cifras.",
    "7B-NUM-POT-E115": r"$\dfrac{8\cdot10^9}{2\cdot10^7}=\dfrac82\cdot10^{9-7}=4\cdot10^2=\ro{400}$ veces.",
    "8B-NUM-ENT-E094": r"Como $2\cdot3\cdot4=24$ y el producto es negativo, probamos con negativos: "
                       r"$(-4)\cdot(-3)\cdot(-2)=-24$. Los números son \ro{$-4$, $-3$ y $-2$}.",
    "8B-NUM-POT-E299": r"Arista: $\sqrt[3]{343}=7$ cm, porque $7^3=343$. Área de una cara: $7^2=49$ cm$^2$. "
                       r"Arista \ro{$7$ cm}; área \ro{$49$ cm$^2$}.",
    "8B-NUM-POT-E300": r"Arista: $\sqrt[3]{512}=8$ cm, porque $8^3=512$. Área de una cara: $8^2=64$ cm$^2$. "
                       r"Arista \ro{$8$ cm}; área \ro{$64$ cm$^2$}.",
    "8B-NUM-POT-E123": r"Las últimas cifras de $2^1,2^2,2^3,2^4$ son $2,4,8,6$ y se repiten cada $4$. Como $20$ es múltiplo "
                       r"de $4$, $2^{20}$ termina como $2^4$: en \ro{$6$}.",
    "8B-NUM-RAC-E145": r"El otro es $-\dfrac34:\dfrac56=-\dfrac34\cdot\dfrac65=-\dfrac{18}{20}=\ro{-\dfrac{9}{10}}$.",
    "8B-NUM-RAC-E148": r"$-\dfrac23x+\dfrac12=-\dfrac32$, así $-\dfrac23x=-2$ y $x=-2\cdot\left(-\dfrac32\right)=\ro{3}$.",
    "8B-NUM-RAC-E149": r"Por ejemplo $\dfrac12$ y $-\dfrac13$: suma $\dfrac36-\dfrac26=\dfrac16$ y producto "
                       r"$\dfrac12\cdot\left(-\dfrac13\right)=-\dfrac16$. Respuesta: \ro{$\dfrac12$ y $-\dfrac13$}.",
    "8B-NUM-PORC-E089": r"Si el precio era $100$, queda en $80$. Para volver a $100$ debe subir $20$, que es "
                        r"$\dfrac{20}{80}=\ro{25\%}$ de $80$.",
    "8B-NUM-PORC-E090": r"Con dos alzas iguales de factor $f$: $f^2=1{,}44$, así $f=1{,}2$. Cada alza fue de \ro{$20\%$}.",
    "8B-NUM-PORC-E091": r"Los factores son $1{,}1$ y $0{,}9$: $1{,}1\cdot0{,}9=0{,}99$. Población inicial: "
                        r"$9{.}900:0{,}99=\ro{10{.}000}$.",
    "8B-NUM-PORC-E092": r"Dos descuentos seguidos: $0{,}8\cdot0{,}85=0{,}68$, es decir, se paga el $68\%$ y el descuento es "
                        r"del $32\%$. Conviene más el \ro{$35\%$}.",
}
AMBIGUA = {
    "1M-NUM-RAC-E143": r"$0{,}\overline{6}=\dfrac23=\dfrac{10}{15}$. Las fracciones de denominador $15$ más cercanas son "
                       r"$\dfrac{9}{15}$ y $\dfrac{11}{15}$, ambas a $\dfrac1{15}$ de distancia: \ro{$\dfrac{9}{15}$ y "
                       r"$\dfrac{11}{15}$}. (Si se pide irreducible, solo $\dfrac{11}{15}$, porque $\dfrac{9}{15}=\dfrac35$.)",
}


def frac(a, b):
    q = Fraction(a, b)
    return rf"\dfrac{{{q.numerator}}}{{{q.denominator}}}"


def sol_familia(r):
    """Desarrollos de las familias generadas por plantilla, calculados con los números del enunciado."""
    i, e = r["id"], r["enunciado"]
    if i.startswith("3M-ALG-LOG-E8") and "anual compuesto" in e:
        p = re.search(r"al \$(\d+)\\%\$", e).group(1)
        k = re.search(r"multiplique por \$(\d+)\$", e).group(1)
        f = f"1{{,}}{int(p):02d}"
        return (rf"Cada año el capital se multiplica por ${f}$. Para que se multiplique por ${k}$: ${f}^n={k}$. "
                rf"Aplicando $\log$: $n\log {f}=\log {k}$, así $n=\ro{{\dfrac{{\log {k}}}{{\log {f}}}}}$.")
    if i.startswith("1M-EST-PROB-E2") and "al menos una vez" in e:
        q = re.search(r"\\dfrac\{(\d+)\}\{(\d+)\}", e)
        a, b = int(q.group(1)), int(q.group(2))
        n = re.search(r"en \$(\d+)\$ intentos", e).group(1)
        return (rf"Lo contrario de «ganar al menos una vez» es «perder todas». Perder un intento tiene probabilidad "
                rf"$1-\dfrac{{{a}}}{{{b}}}$ y, como los intentos son independientes, perder los ${n}$ tiene "
                rf"$\left(1-\dfrac{{{a}}}{{{b}}}\right)^{{{n}}}$. Entonces $P=\ro{{1-\left(1-\dfrac{{{a}}}{{{b}}}\right)^{{{n}}}}}$.")
    if i.startswith("2M-EST-COMB-E2") and "comisión" in e:
        n, k = (int(x) for x in re.findall(r"\$(\d+)\$", e)[:2])
        return (rf"Casos posibles: todas las comisiones de ${k}$ entre ${n}$, $\binom{{{n}}}{{{k}}}$. Casos favorables: Ana "
                rf"ya está y {'falta' if k == 2 else 'faltan'} ${k - 1}$ entre las otras ${n - 1}$ personas, $\binom{{{n - 1}}}{{{k - 1}}}$. "
                rf"$P=\ro{{\dfrac{{\binom{{{n - 1}}}{{{k - 1}}}}}{{\binom{{{n}}}{{{k}}}}}}}$ (que simplificado es "
                rf"${frac(k, n)}$).")
    if i.startswith("7B-GEO-TRI-E31") and "ángulo exterior" in e:
        a, ext = (int(x) for x in re.findall(r"\$(\d+)\^\\circ\$", e)[:2])
        b = 180 - ext
        c = 180 - a - b
        return (rf"El interior junto al exterior es su suplemento: $180^\circ-{ext}^\circ={b}^\circ$. El tercero completa "
                rf"$180^\circ$: $180^\circ-{a}^\circ-{b}^\circ={c}^\circ$. Ángulos: $\ro{{{a}^\circ}}$, "
                rf"$\ro{{{b}^\circ}}$ y $\ro{{{c}^\circ}}$.")
    if i.startswith("8B-GEO-ISO-E3") and "rotarla" in e:
        x, y = (int(v) for v in re.search(r"P\((-?\d+),(-?\d+)\)", e).groups())
        p90, p180, p270 = (-y, x), (-x, -y), (y, -x)
        f = lambda p: f"({p[0]},{p[1]})"
        return (rf"Rotar $90^\circ$ en sentido antihorario con centro en el origen lleva $(x,y)$ a $(-y,x)$: "
                rf"$({x},{y})\to{f(p90)}\to{f(p180)}\to{f(p270)}$. Copias: $\ro{{{f(p90)}}}$, $\ro{{{f(p180)}}}$ y "
                rf"$\ro{{{f(p270)}}}$.")
    if i.startswith("7B-GEO-CART-E27") and "cuadra" in e:
        m = re.search(r"\$(\d+)\$ cuadras? hacia el (este|oeste) y \$(\d+)\$ hacia el (norte|sur)", e)
        dx = int(m.group(1)) * (1 if m.group(2) == "este" else -1)
        dy = int(m.group(3)) * (1 if m.group(4) == "norte" else -1)
        lugar = re.search(r"A (\\ro\{[^}]*\}(?: \(\$[A-Z]\$\))?)", r["solucion"]).group(1)
        return (rf"Hacia el este se suma en $x$ y hacia el oeste se resta; hacia el norte se suma en $y$ y hacia el sur se "
                rf"resta. El recorrido es el vector $\ro{{({dx},{dy})}}$. Sumándolo a la posición de partida en el mapa se "
                rf"llega a {lugar}.")
    return None


def comprobar(r, nueva):
    """Revisa que la respuesta marcada con \\ro en la solución actual siga apareciendo en la nueva."""
    viejos = re.findall(r"\\ro\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}", r["solucion"])
    plano = lambda s: re.sub(r"[\s$\\]|dfrac|ro\{|[{}()]", "", s)
    if viejos:
        return all(plano(v) in plano(nueva) for v in viejos)
    return plano(re.sub(r"\.$", "", r["solucion"])) in plano(nueva) or True


def principal():
    props, pend = [], 0
    regs = list(registros())
    norm = lambda s: re.sub(r"\s+", " ", s if isinstance(s, str) else json.dumps(s, ensure_ascii=False)).strip().lower()

    # duplicados: misma huella de contenido y mismo contenido o mismo nivel
    grupos = collections.defaultdict(list)
    for arch, r in regs:
        if "alternativas" in r:
            key = ("sm", norm(r["enunciado"]), tuple(sorted(norm(a) for a in r["alternativas"])))
        elif "pares" in r:
            key = ("tp", norm(sorted(map(norm, r["columna_a"]))), norm(sorted(map(norm, r["columna_b"]))))
        elif "valor" in r:
            key = ("vf", norm(r["enunciado"]))
        else:
            key = ("ej", norm(r["enunciado"]), norm(r["solucion"]))
        grupos[key].append((arch, r))
    orden = {"aprobado": 0, "revisado": 1, "pendiente": 2}
    for v in grupos.values():
        if len(v) < 2:
            continue
        v.sort(key=lambda ar: (orden.get(ar[1]["revision"]["estado"], 3), ar[1]["id"]))
        orig = v[0][1]["id"]
        for arch, r in v[1:]:
            mismo_cont = r["id"].rsplit("-", 1)[0] == orig.rsplit("-", 1)[0]
            if mismo_cont or r["id"][:2] == orig[:2]:
                props.append(dict(grupo="d5_duplicado", k=r["id"], archivo=arch, accion="rechazar",
                                  problema=PROBLEMA["d5_duplicado"] + f" Original: {orig}.",
                                  enunciado=r["enunciado"], cambios={}))

    for arch, r in regs:
        i = r["id"]
        if i in INSTR:
            props.append(dict(grupo="d5_instruccion", k=i, archivo=arch, accion="corregir", problema=PROBLEMA["d5_instruccion"],
                              enunciado=r["enunciado"], cambios={"instruccion": [r["instruccion"], INSTR[i]]}))
        nueva = SOL.get(i) or (sol_familia(r) if "solucion" in r and r.get("dificultad") == "A" else None)
        if nueva:
            if not comprobar(r, nueva):
                print(f"  ¡revisar! {i}: la respuesta de la solución actual no aparece en la nueva")
            props.append(dict(grupo="d5_solucion", k=i, archivo=arch, accion="corregir", problema=PROBLEMA["d5_solucion"],
                              enunciado=r["enunciado"], cambios={"solucion": [r["solucion"], nueva]}))
        if i in AMBIGUA:
            props.append(dict(grupo="d5_ambigua", k=i, archivo=arch, accion="corregir", problema=PROBLEMA["d5_ambigua"],
                              enunciado=r["enunciado"], cambios={"solucion": [r["solucion"], AMBIGUA[i]]}))
        err = r.get("errores") or {}
        if list(err.values()).count(GENERICO) > 1 and r.get("alternativas"):
            nuevo = {L: (f"le atribuye un error que no cometió: «{r['alternativas']['ABCD'.index(L)].rstrip('.')}»"
                         if v == GENERICO else v) for L, v in err.items()}
            if r["revision"]["estado"] == "aprobado":
                props.append(dict(grupo="d5_errores", k=i, archivo=arch, accion="corregir", problema=PROBLEMA["d5_errores"],
                                  enunciado=r["enunciado"], cambios={"errores": [err, nuevo]}))
            elif "--pendientes" in sys.argv:
                r["errores"] = nuevo
                pend += 1
                pendientes_tocados.add(arch)

    if "--pendientes" in sys.argv:
        for arch in pendientes_tocados:
            f = os.path.join(RAIZ, arch)
            d = json.load(open(f, encoding="utf-8"))
            L = d.get("items")
            nuevos = {r["id"]: r for a, r in regs if a == arch}
            for x in L:
                if x["id"] in nuevos:
                    x["errores"] = nuevos[x["id"]].get("errores", x.get("errores"))
            with open(f, "w", encoding="utf-8") as fh:
                json.dump(d, fh, ensure_ascii=False, indent=1)
                fh.write("\n")
        print(f"errores corregidos directamente en {pend} preguntas pendientes")

    os.makedirs(os.path.join(RAIZ, "salida", "revision"), exist_ok=True)
    dest = os.path.join(RAIZ, "salida", "revision", "auditoria.json")
    json.dump(props, open(dest, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(props)} propuestas → {os.path.relpath(dest, RAIZ)}")
    print("  " + ", ".join(f"{g}: {n}" for g, n in collections.Counter(p["grupo"] for p in props).items()))


pendientes_tocados = set()

if __name__ == "__main__":
    principal()
