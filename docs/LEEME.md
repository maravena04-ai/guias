# @modopaesmate · Guía técnica (los 4 ejes)

La progresión manda, el contenido es datos y todo lo demás (PDF, web, app) se genera a partir de ellos.

## Carpetas

| Carpeta | Qué tiene |
|---|---|
| `curriculo/progresion.json` | La progresión 7° básico a 4° medio en datos: ejes, líneas, celdas (nivel, fase I/P/C/A, descripción). |
| `curriculo/numeros.json` | Catálogo del eje Números: contenidos con código (`7B-NUM-FRAC`), OA, fase, prerrequisitos y subtemas con código (`7B-NUM-FRAC-03`). |
| `curriculo/listas.json` | Listas cerradas: dificultad, actividades, tipos de ítem, fases y comandos LaTeX permitidos. |
| `contenido/numeros/<nivel>/<tema>/` | `teoria.json` (un bloque por subtema), `ejercicios.json` (banco con solución), `items.json` (SM, V o F, pareados) y `figuras/` (cada figura: `<código>.tex`, fuente TikZ para el PDF, y `<código>.svg` para la web). |
| `curriculo/{algebra,geometria,datos}.json` | Los otros ejes siguen el mismo modelo (`contenido/<eje>/...`). Ver `docs/GEOMETRIA.md` y `docs/DATOS.md` (Datos y Azar). |
| `plantillas/` | La única copia de `modopaes.sty` y las plantillas base. |
| `recetas/` | Recetas de ejemplo de los cinco tipos de guía. |
| `herramientas/` | `validar.py`, `armar_guia.py`, `figuras_svg.py`, `latex.py`; `fabricas/` (las fábricas que se siguen usando para ampliar bancos); `web/` (app, diseñador y juegos). |
| `docs/` | Este archivo, `ESTANDAR.md`, `FORMATO_APP.md` (exportación para la página y reglas del generador) y la progresión en .tex. |
| `salida/` | Todo lo generado (.tex, .pdf). No va a Git. |

Los cuatro ejes y los seis niveles (7° básico a 4° medio) están migrados a datos. La portada del repositorio es `README.md`.

## Uso diario

```bash
python3 herramientas/validar.py                         # revisa todo; código 1 si hay errores
python3 herramientas/armar_guia.py nivel 7B --pdf       # fichas, bancos e ítems de 7° en salida/7B/
# Niveles migrados: 7B, 8B, 1M, 2M, 3M, 4M
python3 herramientas/armar_guia.py ficha 7B-NUM-FRAC --pdf
python3 herramientas/armar_guia.py receta recetas/ejemplo_prueba.json --pdf
python3 herramientas/armar_guia.py cambiar 7B-NUM-FRAC-E120 recetas/ejemplo_prueba.json
python3 herramientas/figuras_svg.py                     # después de agregar o cambiar una figura
```

**Reglas de formato de las guías de la plataforma:** ver `docs/REGLAS_GUIAS.md` (encabezado, objetivo breve, espacio de respuesta anticipado, ajuste al pie). Toda regla nueva se agrega ahí.

Al compilar, `herramientas/ajuste_paginas.py` reduce el blanco al pie en todas las guías con espacio de respuesta: si una pregunta salta de página, achica su cuadrícula (hasta la mitad, mínimo 1 cm) para que quepa; si no alcanza, también ceden las cuadrículas de las demás preguntas de la página anterior; si lo que saltó es un bloque que no se achica (título de tema, apartado de construcción, ejercicio de dibujo), se achican las preguntas de la página anterior hasta que suba. Solo si nada de eso alcanza, la cuadrícula de la pregunta anterior se extiende hasta el pie (el espacio libre queda cuadriculado, no en blanco). `SIN_AJUSTE=1` lo desactiva.

**Gráficas obligatorias.** Un contenido con `"graficos": true` en el catálogo (funciones, rectas, sistemas, cambio exponencial) lleva en cada tema de la guía teórico-práctica el apartado «Construcción de gráficas»: pasos, un ejemplo con tabla de valores y la gráfica dibujada, y un ejercicio con tabla por completar y plano vacío (en la versión docente, el solucionario trae la tabla y la gráfica). Los datos están en `graficas.json` de cada contenido, generados por `herramientas/fabricas/figuras/graficas_funciones.py` (los valores de las tablas se calculan desde la regla). Si falta la construcción de un tema, la guía no se arma y `validar.py` marca ERROR (regla 14). Para sumar otro contenido: marcarlo en el catálogo y agregar sus temas a la fábrica. En geometría (todos sus contenidos marcados) el apartado se llama «Construcción de figuras»: pasos de construcción con el dibujo terminado al lado y un ejercicio con cuadrícula para dibujar; los dibujos están en `herramientas/fabricas/figuras/graficas_geometria.py` (ayudas TikZ en `figuras_geo.py`).

Para corregir una pregunta: se edita el JSON, se corre `validar.py` y se regenera. Nunca se edita un .tex.

## Recetas (tipos de guía)

Una receta es un JSON con `tipo`, `titulo`, `subtemas`, `semilla` y lo propio de cada tipo. La misma semilla da la misma guía. Cada receta produce versión docente (claves, soluciones, distractores, tabla de especificaciones) y estudiante.

| tipo | campos propios |
|---|---|
| `alternativas` | `cantidad`, `dificultad` (lista `["B","M"]` o cantidades `{"B":3,"M":5,"A":2}`) |
| `teoria` | `ejercicios_por_subtema`, `dificultad` |
| `ejercicios` | guía de ejercicios sin teoría (solo con `hoja`): `ejercicios_por_subtema`, `desarrollo_tipo` (`problemas`, `ejercicios`, `mixto`), `dificultad`, `ponte_a_prueba` (opcional) |
| `taller` | `actividades`, `cantidad`, `items_sm` (opcional) |
| `prueba` | `cantidad_por_tipo`: `seleccion_multiple`, `verdadero_falso`, `terminos_pareados`, `desarrollo`; `dificultad`; `desarrollo_tipo`: `problemas` (por defecto: problemas rutinarios, no rutinarios y desafíos), `ejercicios` o `mixto` |
| `ticket` | un solo subtema, `cantidad` de 3 a 5, `tipos` (`SM`, `VF`) |

En alternativas, ticket y prueba las preguntas van de la primera temática a la última, según la temática del banco; el desarrollo de la prueba también.

Opcionales en todas: `fijos` (códigos que deben ir) y `excluir` (códigos que no). `cambiar` lista los reemplazos de una pregunta: mismo subtema, tipo y dificultad, que no estén en la guía; si no hay, ofrece el mismo subtema con otra dificultad.

## Texto con LaTeX compatible con la web

- Fórmulas entre `$...$` con comandos estándar (KaTeX). Colores `\ro`, `\az`, `\ci`.
- Comandos propios permitidos (deben definirse igual en la web): `\desafio` (marca de desafío) y `\cuadrorespuesta` (recuadro de respuesta). Cualquier otro se agrega antes en `curriculo/listas.json`.
- Una figura va como `[[fig:7B-NUM-FRAC-F003]]` en el lugar donde se dibuja, y su código queda también en el campo `figura` o `figuras`.

## Fábricas

Desde que los cuatro ejes están en datos, la fuente es `contenido/`; las fábricas que crearon el banco original ya se
retiraron (ver «Limpieza del repositorio»). En `herramientas/fabricas/` (agrupadas por función desde el 07-12-2026, ver `herramientas/fabricas/LEEME.md`) quedan solo las que se siguen usando:
`graficos_complemento.py` y `ampliacion_120.py` (amplían los bancos de alternativas, ver más abajo),
`evaluaciones_docente.py` (preguntas de las evaluaciones del docente), `equilibrio_geo.py` (equilibra
dificultad y habilidades en geometría), `graficas_funciones.py` y
`graficas_geometria.py` (arman `graficas.json`), `verificar_graficos.py` (revisa lo agregado con gráficos) y los
módulos que ellas usan (`alg_graficos.py`, `algebra_graficos.py`, `algebra_2m.py`, `est.py`, `est_graficos.py`,
`geo.py`, `figuras_geo.py`, `geo_dibujo.py`, `mp.py` y las plantillas `amp120_*.py`, `graficos_complemento_*.py`).

Contenidos nuevos (etapa 6 de la auditoría, 07-12-2026; cada fábrica regenera su contenido completo y es idempotente):
`nuevo_7b_ecu.py` (7B-ALG-ECU), `nuevo_8b_oper.py` (8B-ALG-OPER), `nuevo_4m_ftrig.py` (4M-GEO-FTRIG, figuras `-Fnnn`)
y `nuevo_4m_recta.py` (subtema 4M-GEO-ANAL-06, figuras `-Rnnn`; solo agrega, sin tocar lo existente). Usan
`nuevos_base.py` (clase `Contenido`: ejercicios, ítems, lecturas de fórmulas, catálogo y enlaces) y `polis.py`
(polinomios pequeños sin dependencias). Después de correrlas: `figuras_svg.py` y `validar.py`.

## Ramas

`main` es la versión estable. Cada cambio va en una rama `claude/...` con su PR; el docente fusiona.

## Campos de cada ejercicio (ejercicios.json)

`id`, `subtema`, `actividad`, `dificultad`, `instruccion`, `instruccion_original`, `enunciado`, `solucion`, `figura` (opcional), `ayuda` (opcional), `verificado`, `seccion`.

- `instruccion`: la instrucción aprobada por el docente, completa y que se entiende sola (criterio en `docs/ESTANDAR.md`, «Instrucción completa»). Mientras esté vacía, las guías usan `instruccion_original` (la de la sección del banco) y la versión docente la marca como pendiente.
- `ayuda` (opcional): estrategia o recordatorio ("Simplifica antes de multiplicar"). Se imprime en cursiva bajo la instrucción.

## Campos de teoría en modo matemático (teoria.json)

`definicion`, `recordemos` y `recuadro.contenido` son **fórmulas destacadas, siempre en modo matemático**: se guardan sin `$` (por ejemplo `\dfrac{a}{b}=\dfrac{a:c}{b:c}`), el PDF las pone en un recuadro en modo display y la web debe mostrarlas con KaTeX en `displayMode`. Para escribir texto dentro de ellas se usa `\text{...}`. El resto de los campos es texto con fórmulas entre `$...$`. La misma regla está en `curriculo/listas.json` (`formato_campos`).


### Saltos de página: reglas generales del motor (editorial.sty, ajuste_paginas.py)

- `\edneed` primero resuelve un salto pendiente (si lo anterior ya se pasó del pie) y recién después mide: antes,
  tras una caja grande que no cabía, se forzaba un segundo salto y quedaba una página casi vacía.
- Los títulos («Construcción de…», «Ejercicios», instrucciones) piden solo 2-3 cm; la caja que sigue va pegada al
  título y se mueve con él solo si de verdad no cabe.
- `\edcabe{...}`: ejemplos de construcción, prácticas de gráficas y preguntas con plano o figura grande achican su
  dibujo de a 0,5 cm (hasta 4 cm) antes de saltar de página.
- Un cuadro de respuesta agrandado para llenar un hueco se vuelve a medir al final; si quedó empujado a la página
  siguiente, recupera su tamaño anterior.
- `python3 herramientas/huecos.py guia.pdf [...] --min 4` lista las páginas con blanco al pie sin explicación
  (las que van antes de «Ponte a prueba», hoja de respuestas o solucionario se marcan como esperadas).

### Guía teórico-práctica: «Ponte a prueba» opcional
La sección final de selección múltiple («Ponte a prueba», con hoja de respuestas y solucionario) solo se agrega si la
receta trae `"ponte_a_prueba": n` (n preguntas, las que elija el docente). Sin el campo, o con 0, la guía termina en los
ejercicios. En el diseñador web es la casilla «Ponte a prueba» del paso «Tipo de guía», con su cantidad. Bajo el título
ya no va la línea «nivel · OA · n ejercicios y n preguntas».


## Ejercicios de desarrollo con figura en funciones (07-12-2026)

`herramientas/fabricas/figuras/figuras_ejercicios.py` (origen `figuras_ejercicios`, figuras `-Jnnn`) agrega a las 10 unidades
de funciones de Álgebra (8B-ALG-FUN, 8B-ALG-AFIN, 1M-ALG-RECTA, 1M-ALG-SIST, 2M-ALG-FCUAD, 2M-ALG-INV, 2M-ALG-EXP,
3M-ALG-FEXP, 3M-ALG-LOG y 4M-ALG-POT; desde el 07-12-2026 también todas las unidades de Geometría y las 11 de Datos
y azar de `contenidos_con_figuras`, en las temáticas que tenían menos de 3 problemas distintos con figura) ejercicios de desarrollo que se responden mirando una figura, para que las
guías teórico-prácticas cumplan la regla 18 (antes entre 0 % y 3 % de sus ejercicios traían figura). Cada temática
recibe 3 o 4 plantillas (cada una es un problema distinto para la regla 30), con 3 versiones de cada una en
dificultades B, M y A. Plantillas en `herramientas/fabricas/figuras/figej/<contenido>.py` (por ejemplo `m2_alg_fcuad.py`) y
herramientas comunes en `figej/comun.py`. No modifica ningún ejercicio existente; lo agregado queda con
`verificado: true` (respuesta calculada) y `revision.estado: pendiente`. Después de correrla:
`python3 herramientas/figuras_svg.py <contenido>-J` y `python3 herramientas/validar.py`.

Dibujos comunes: `figej/datos_comun.py` (gráficos de Datos, urna, Venn, tablas dibujadas) y `figej/geo_comun.py`
(rayos, cotas, cuadrículas, reloj, paneles). Alcance comprobado al 07-12-2026 simulando una guía por temática: con
hasta 12 ejercicios por temática todas las unidades con gráficos llegan al 40 % de figuras sin romper la regla 30;
con 16 o 20 de una sola temática, muchas necesitarían 5 o más problemas distintos con figura (hoy tienen 3 o 4).

## Ampliación de los bancos de alternativas (30-11-2026)

Dos fábricas, que corren en este orden y **después** de todas las demás, agregan preguntas de selección múltiple
sin modificar ninguna existente (cada una quita lo suyo y lo vuelve a generar igual, con semilla fija):

1. `herramientas/fabricas/ampliacion/graficos_complemento.py` (origen `graficos_complemento`, figuras `-Pnnn`): preguntas de
   «leer la figura» hasta que las unidades con gráficos tengan al menos 40 % de alternativas con figura. Plantillas
   en `graficos_complemento_datos.py` y `graficos_complemento_geo.py`; en funciones reutiliza `algebra_graficos.py`.
2. `herramientas/fabricas/ampliacion/ampliacion_120.py` (origen `ampliacion_120`, figuras `-Qnnn`): completa cada banco hasta
   **120 alternativas**. Plantillas por eje en `amp120_num.py`, `amp120_alg.py`, `amp120_geo.py` y `amp120_dat.py`
   (más las plantillas con figura de las fábricas anteriores).

Cada plantilla calcula la respuesta con fracciones exactas, escribe el error de cada distractor y asigna dificultad y
habilidad; todo lo agregado queda con `revision.estado: pendiente` para la revisión del docente. Después de correrlas:
`python3 herramientas/figuras_svg.py <contenido>-P <contenido>-Q` y `python3 herramientas/validar.py`.

La regla 18 (40–60 % de preguntas con figura en una guía) se activa en todo Geometría, en los contenidos con
`graficas.json` y en los de la lista `contenidos_con_figuras` de `curriculo/listas.json`. `validar.py` avisa cuando
una de esas unidades baja del 40 % (regla 16) y cuando un enunciado menciona una figura que no trae (regla 15).

## Preguntas de las evaluaciones del docente (30-11-2026)

`herramientas/fabricas/evaluaciones/evaluaciones_docente.py` agrega 846 preguntas de alternativas tomadas de las evaluaciones,
fichas y guías de marcelo: 213 de Números (datos en `evaluaciones_docente_datos.py`), 420 de Álgebra y de la recta
en el plano (`evaluaciones_docente_alg1.py` a `alg4.py`) y 213 de Geometría (`evaluaciones_docente_geo1.py` a `geo3.py`:
163 de seis guías de geometría y 50 nuevas inspiradas en el material de referencia; figuras con `geo_dibujo.py`). Quedaron con 4 alternativas, sin repetidas, corregidas cuando
la original tenía un error (anotado en `revision.obs`) y clasificadas por contenido, subtema, dificultad y habilidad.
Llevan `origen: evaluaciones_docente`, `fuente` (la evaluación de donde salen) y códigos `SM201` en adelante. Las
gráficas se dibujan con `alg_graficos.py` o en TikZ y se guardan como `<contenido>-DOCnnn` en la carpeta `figuras/` de su unidad. La respuesta se
comprueba con cálculo numérico al correr el script (`verificado: true`); las conceptuales se revisaron a mano
(`verificado: false`). Las fábricas de ampliación no las cuentan (`NO_CUENTAN` en `graficos_complemento.py`), así que
volver a correrlas no cambia nada.

## Vista previa real del generador (01-12-2026)

Al presionar «Generar», el generador web arma la guía en el navegador con las preguntas reales del banco y la muestra
página por página (carta u oficio, colores, logo, versión docente con respuestas y «Otras preguntas» para barajar).
«Descargar para imprimir» entrega un HTML que abre el cuadro de impresión (imprimir o guardar como PDF), sin copiar
la receta. Reglas de página: ningún salto deja más de 2,5 cm en blanco al pie (se adelanta una pregunta de la misma
sección que quepa, se achica la figura hasta 60 %, se agranda el cuadro de respuesta o se reparte el espacio entre los
bloques) y ningún título queda solo al final de una página o columna; las dos columnas terminan a la misma altura.
Los datos salen de `python3 herramientas/web/exportar_previa.py` (`web/prototipo/previa/`, uno comprimido por
contenido más KaTeX; es generado y no va a Git). El código está en `generador_plantilla.html` (sección «Vista previa
real»). El PDF con LaTeX (`armar_guia.py receta`) sigue siendo la versión de referencia.

## Equilibrio de los bancos de geometría (01-12-2026)

`herramientas/fabricas/ampliacion/equilibrio_geo.py` (datos en `equilibrio_geo_datos.py`) agrega preguntas escritas para corregir
desequilibrios de dificultad y habilidad: fáciles en Semejanza, Isometrías, Circunferencia de 3° medio (sin figura) y
Cono; difíciles en Ángulos y Triángulos; más Representar y Argumentar (parte 1: 72 preguntas). Origen `equilibrio_geo`,
códigos `SM501` en adelante, figuras `-EQnnn`, clave comprobada con código y `revision.estado: pendiente`. Corre después
de `evaluaciones_docente.py`; las fábricas de ampliación no la cuentan y no cambia las claves de las preguntas del docente.

## Reordenamiento: todo de una unidad en su carpeta (07-12-2026)

- Las 6.674 figuras (`.tex` y `.svg`) dejaron la carpeta raíz `figuras/` y viven en `contenido/<eje>/<nivel>/<unidad>/figuras/`.
  Todas las herramientas encuentran una figura con `herramientas/rutas.py` (`rutas.figura(código, ".svg")`).
- Las fábricas se agruparon en `herramientas/fabricas/<grupo>/` (ver `herramientas/fabricas/LEEME.md`). Cada una
  agrega las seis carpetas a la ruta de Python y calcula la raíz del repositorio sin contar carpetas.
- `legado/` se retiró: su único archivo, el banco de enteros de 1° medio escrito a mano, pasó a `material_original/pendientes/`.
- Nuevo `docs/INDICE.md` (lo escribe `herramientas/indice.py`): carpetas y cuánto contenido tiene cada unidad.

## Limpieza del repositorio (01-12-2026)

El 14-12-2026 se retiraron además tres programas de una sola vez que ya no usaba nadie: `aprobacion/auditoria_fina2.py`,
`aprobacion/errores_distractores.py` (revisiones del 02 y del 06-12-2026, ya aplicadas) y `web/extraer_tex.py`.
Siguen en la historia de Git.

Se revisó que cada contenido esté en su carpeta (los 66 coinciden con el catálogo, en su eje y nivel, y todos los
códigos y subtemas tienen el prefijo de su contenido) y se ordenaron los bancos: cada `items.json` va por tipo
(alternativas, V o F, pareados), subtema y dificultad, y cada `ejercicios.json` por sección. Se retiró lo que ya se
había usado y nada lee:

- `herramientas/auditoria/`, `migracion/` y `validacion/`, y los menús de aprobación ya respondidos: auditorías,
  validación de instrucciones y migración a datos, ya aplicadas. En `herramientas/aprobacion/` quedan solo los dos
  menús que siguen pendientes (pistas y errores de la app, tiempo y espacio del generador).
- Las fábricas que crearon el banco original y sus ampliaciones antiguas (`fabricas/bancos/`, `fabricas/ampliada/`,
  `construir.py` y otros 96 scripts): su resultado ya está en `contenido/` y volver a correrlas lo pisaría.
- `curriculo/aprobaciones/`: respuestas del docente a los menús, ya aplicadas y protegidas con huellas (la de la app
  pasó a `curriculo/app/aprobacion_etapa2.json`, que sí se usa).
- `docs/historico/` (el criterio de instrucción completa pasó a `docs/ESTANDAR.md`), las plantillas `banco.tex` y
  `ficha.tex` (el motor ya no las usa), los bancos a mano de 7° y 8° (ya en datos) y 8 figuras que ninguna pregunta usa.
- En `material_original/`: 23 archivos repetidos (copias exactas de las fichas de `fuentes_tex/`), las capturas de
  pantalla de los chats, la instrucción técnica de la fase 6 y la tabla de instrucciones SM ya aplicada. Lo demás se
  ordenó en carpetas con nombres que dicen qué es (ver `material_original/LEEME.md`).

Nada se pierde: todo sigue en la historia de Git. Para recuperar un archivo:
`git checkout 443d208 -- <ruta>` (el último estado antes de la limpieza).
