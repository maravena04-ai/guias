# CLAUDE.md · instrucciones para Claude en este repositorio

Proyecto de **marcelo** (docente de matemática, Liceo Bicentenario de Temuco): plataforma ModoPAESMate, que genera
guías de matemática imprimibles (7° básico a 4° medio) desde un banco de contenidos en JSON, más juegos web de práctica.

**Si es tu primera sesión aquí, lee primero [`TRASPASO.md`](TRASPASO.md)**: explica de dónde viene el proyecto, qué
está pendiente y qué sigue. El proyecto se trabajó antes desde otra cuenta de Claude cuyo historial
ya no existe: todo lo que importa está en este repositorio.

## Idioma y trato

- Escribe a marcelo en **español de Chile**, en frases completas y simples. Él es docente, no programador: explica
  resultados, no el código.
- Los textos para docentes y estudiantes (guías, enunciados, documentos) van en español, con la terminología del
  currículum chileno (OA, niveles 7B, 8B, 1M… 4M, PAES).

## Reglas que no se rompen

1. **El contenido es datos.** Ejercicios, ítems y teoría viven en `contenido/<eje>/<nivel>/<contenido>/*.json`, y las
   figuras de esa unidad en su subcarpeta `figuras/` (ruta con `herramientas/rutas.py`; nunca una carpeta aparte).
   Nunca se edita un PDF ni un `.tex` generado: se corrige el JSON y se regenera.
2. **Validar siempre:** `python3 herramientas/validar.py` debe terminar en `ERRORES: 0` antes de hacer commit.
3. **Huellas:** lo aprobado por el docente está protegido en `curriculo/huellas.json`. Si `validar.py` reclama una
   huella, no la borres: cambia solo lo que marcelo pidió y libera ese código con
   `python3 herramientas/huellas.py --liberar ID`, explicándolo en el PR.
4. **Reglas de formato de las guías:** todas están en [`docs/REGLAS_GUIAS.md`](docs/REGLAS_GUIAS.md). Una regla
   nueva se escribe ahí y se aplica a todas las guías, no a una sola.
5. **Calidad de ejercicios e ítems:** [`docs/ESPECIFICACION_MAESTRA.md`](docs/ESPECIFICACION_MAESTRA.md) y
   [`docs/ESTANDAR.md`](docs/ESTANDAR.md). Contenido nuevo escrito a mano queda con `verificado: false`; el
   generado con la respuesta calculada por código lleva `verificado: true`. En ambos casos `revision.estado` queda
   `pendiente` hasta que marcelo lo revise.
6. **Figuras en geometría, funciones y gráficos:** en esas unidades, entre 40 % y 60 % de las preguntas de una guía de
   alternativas deben llevar figura (pedido explícito de marcelo).
7. **Cantidad de ejercicios por temática:** número par de 6 a 20, elegido por el docente, en dos columnas.
8. Nada generado va a Git (`salida/`, `web/juegos/fig/`, auxiliares de LaTeX).

- **Ampliar bancos sin tocar lo existente:** las preguntas nuevas se agregan con una fábrica (plantillas con la
   respuesta calculada por código, origen propio y `revision.estado: pendiente`), nunca editando ítems aprobados.
   Las fábricas están agrupadas en `herramientas/fabricas/<grupo>/` (ver su `LEEME.md`). Las últimas son
   `ampliacion/graficos_complemento.py`, `ampliacion/ampliacion_120.py`, `figuras/figuras_ejercicios.py` (ejercicios
   de desarrollo con figura en funciones, geometría y datos) y `ampliacion/equilibrio_geo.py` (ver `docs/LEEME.md`).
   Las preguntas de Modelar y Argumentar vienen de `habilidades/modelar_argumentar.py` (plantillas `mod_*.py`);
   después corre `habilidades/dificultad.py` para rehacer la mezcla B/M/A;
   después de correrlas: `figuras_svg.py <contenido>-P <contenido>-Q` y `validar.py`.
   Si a una temática le falta un tipo de ejercicio de los 6 puestos (instrucción maestra del 13-12-2026), corre
   `habilidades/puestos.py <nivel>`: lo arma desde un ítem verificado de la misma temática.

## Comandos

```bash
python3 herramientas/validar.py                                         # revisa todo (ERRORES: 0)
python3 herramientas/armar_guia.py receta recetas/ejemplo_prueba.json --pdf   # guía → salida/guias/ (estudiante y docente)
python3 herramientas/armar_guia.py nivel 7B --pdf                       # fichas, bancos e ítems de un nivel
python3 herramientas/figuras_svg.py                                     # tras agregar o cambiar una figura
python3 herramientas/web/actualizar_conteos_generador.py                # conteos del generador web
python3 herramientas/web/exportar_previa.py                            # datos de la vista previa del generador (previa/)
python3 herramientas/web/exportar_app.py && python3 herramientas/web/exportar_juegos.py   # datos de la app y los juegos
python3 herramientas/publicar_biblioteca.py --destino <carpeta>         # arma la carpeta «vigente» de entrega
python3 herramientas/calibrar.py respuestas.csv [--aplicar]            # dificultad medida con las respuestas de los estudiantes
python3 herramientas/indice.py                                          # actualiza docs/INDICE.md (qué hay en cada carpeta)
```

Requisitos: Python 3 (las fábricas de contenido usan además `sympy`) y LaTeX con `pdflatex`, TikZ/pgfplots e idioma español. En un entorno nuevo de
Claude Code en la web hay que instalarlo (por ejemplo `apt-get install -y texlive-latex-extra texlive-pictures
texlive-lang-spanish texlive-fonts-extra`), idealmente en el script de configuración del entorno.

## Dónde está cada cosa

Mapa completo en [`docs/INDICE.md`](docs/INDICE.md), [`README.md`](README.md) y [`docs/LEEME.md`](docs/LEEME.md). Lo esencial:

- `curriculo/`: catálogos por eje (contenidos, OA, subtemas con código `7B-ALG-EXPR-03`), listas cerradas, huellas.
- `contenido/<eje>/<nivel>/<unidad>/`: todo lo de una unidad (`teoria.json`, `ejercicios.json`, `items.json`,
  `graficas.json` y `figuras/` con cada figura en `.tex` y `.svg`). Desde el 07-12-2026 no existe la carpeta raíz `figuras/`.
- `herramientas/`: motor (`armar_guia.py`, `latex.py`, `editorial.py`, `guia_tp.py`), validador, `rutas.py` y
  `fabricas/` agrupadas en `base/`, `figuras/`, `ampliacion/`, `habilidades/`, `evaluaciones/` y `contenidos_nuevos/`.
- `plantillas/`: `modopaes.sty` y `editorial.sty` (el estilo LaTeX), logos en `plantillas/logos/`.
- `recetas/`: ejemplos de cada tipo de guía; `recetas/plataforma/usuario/` son las que pidió marcelo.
- `web/prototipo/generador.html`: el diseñador de guías (exporta una receta JSON).
- `web/juegos/`: Sala de juegos y Duelo en clase.
- `docs/`: reglas y especificaciones; `docs/negocio/` tiene la propuesta de planes y precios.
  Lo ya usado (menús ya respondidos, migración, fábricas antiguas, `docs/historico/`) se retiró el 01-12-2026 y
  sigue en la historia de Git (ver «Limpieza del repositorio» en `docs/LEEME.md`).
- `material_original/`: fichas `.tex` y PDF que entregó marcelo, referencias y pendientes, incluido el banco de enteros
  de 1° medio escrito a mano que antes estaba en `legado/` (índice en su `LEEME.md`).

## Forma de trabajo con git

- `main` es la versión estable. Trabaja en una rama y abre un PR; marcelo fusiona. No existe rama `develop`

- Antes de empezar algo nuevo, revisa los PR abiertos (ver `TRASPASO.md`): varios tocan los mismos archivos
  (`docs/REGLAS_GUIAS.md`, `herramientas/armar_guia.py`, `herramientas/latex.py`).
