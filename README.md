# ModoPAESMate · guías de matemática 7° básico a 4° medio

Plataforma que arma guías de matemática listas para imprimir (teórico-prácticas, guías de ejercicios, alternativas, evaluaciones,
tickets de salida y talleres) a partir de un banco de contenidos. Cada guía sale en dos PDF: versión del estudiante
y versión del docente con respuestas.

**Idea central:** el contenido es datos (JSON) y todo lo demás (PDF, página web, app) se genera desde esos datos.
Nunca se edita un PDF ni un `.tex`: se corrige el dato y se vuelve a generar.

## Qué hay hoy

- **4 ejes** (Números, Álgebra, Geometría, Datos y Azar) y **6 niveles** (7° y 8° básico, 1° a 4° medio): 66 contenidos.
- Unos 18.200 ejercicios con solución y unos 11.100 ítems (ver «Ampliación de los bancos» en docs/LEEME.md). Cada banco tiene 120 de alternativas,
  20 de verdadero o falso y 10 de términos pareados.
- Un **generador web** (`web/prototipo/generador.html`) donde el docente elige nivel, contenidos, tipo de guía,
  dificultad y colores, y exporta una especificación (receta JSON).
- Un **motor** (`herramientas/armar_guia.py`) que convierte esa receta en los dos PDF.

## Por dónde empezar

| Si quieres… | Lee |
|---|---|
| Retomar el proyecto desde una cuenta nueva (estado, PR pendientes, próximos pasos) | [`TRASPASO.md`](TRASPASO.md) y [`CLAUDE.md`](CLAUDE.md) |
| Entender las carpetas, comandos y recetas | [`docs/LEEME.md`](docs/LEEME.md) |
| Saber cómo se ve y se arma cada guía (encabezado, objetivo, espacios, puntaje) | [`docs/REGLAS_GUIAS.md`](docs/REGLAS_GUIAS.md) |
| Saber qué calidad debe tener un ejercicio o ítem | [`docs/ESPECIFICACION_MAESTRA.md`](docs/ESPECIFICACION_MAESTRA.md) y [`docs/ESTANDAR.md`](docs/ESTANDAR.md) |
| Conectar con la app o la web (formato de exportación) | [`docs/FORMATO_APP.md`](docs/FORMATO_APP.md) |
| Ver el estado del banco en números | [`docs/DIAGNOSTICO_BANCO.md`](docs/DIAGNOSTICO_BANCO.md) |
| Particularidades de Geometría o de Datos y Azar | [`docs/GEOMETRIA.md`](docs/GEOMETRIA.md), [`docs/DATOS.md`](docs/DATOS.md) |

## Carpetas principales

Cada carpeta tiene su propio `README.md` con el detalle. El índice completo, con cuánto contenido tiene cada unidad, está en [`docs/INDICE.md`](docs/INDICE.md) (`python3 herramientas/indice.py` lo actualiza).

| Carpeta | Qué tiene |
|---|---|
| `curriculo/` | Catálogo de cada eje (contenidos, OA, subtemas con código como `7B-ALG-EXPR-03`) y listas cerradas. |
| `contenido/<eje>/<nivel>/<contenido>/` | Todo lo de una unidad: `teoria.json`, `ejercicios.json`, `items.json`, `graficas.json` y `figuras/` (cada figura en TikZ para el PDF y SVG para la web). |
| `herramientas/` | El motor (`armar_guia.py`), el validador (`validar.py`) y utilidades; `web/` exporta para la app, el diseñador y los juegos. |
| `herramientas/fabricas/` | Las fábricas de contenido, agrupadas por función (`base/`, `figuras/`, `ampliacion/`, `habilidades/`, `evaluaciones/`, `contenidos_nuevos/`; ver su `LEEME.md`). |
| `plantillas/` | Estilos LaTeX: `modopaes.sty` (todas las guías), `editorial.sty` y `guiatp.sty` (teórico-práctica); logos. |
| `recetas/` | Ejemplos de receta de cada tipo de guía. |
| `web/prototipo/` | El generador web y su catálogo. |
| `salida/` | Lo generado. No va a Git. |
| `material_original/` | Fichas `.tex` y PDF que entregó el docente, referencias y pendientes por revisar (índice en su `LEEME.md`). |

## Uso rápido

Requiere Python 3 y una instalación de LaTeX con `pdflatex`.

```bash
python3 herramientas/validar.py                                   # revisa todo el contenido; debe decir ERRORES: 0
python3 herramientas/armar_guia.py receta recetas/ejemplo_prueba.json --pdf   # arma una guía (estudiante y docente)
python3 herramientas/web/actualizar_conteos_generador.py          # actualiza los conteos del generador web
```

Los PDF quedan en `salida/guias/`.

## Forma de trabajo

1. Corregir o agregar contenido siempre en los JSON de `contenido/`.
2. Correr `validar.py` (debe quedar en 0 errores) y regenerar.
3. Lo ya aprobado por el docente está protegido con huellas (`curriculo/huellas.json`): cambiarlo da error a
   propósito. Para liberar un cambio: `python3 herramientas/huellas.py --liberar ID`.
4. Una regla nueva de formato se agrega en `docs/REGLAS_GUIAS.md` y se aplica a todas las guías, no a una sola.
5. Ramas: `main` es la versión estable.
