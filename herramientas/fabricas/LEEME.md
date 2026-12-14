# herramientas/fabricas/

Las fábricas generan contenido (ejercicios, ítems, teoría, figuras) con la respuesta calculada por código. Están
agrupadas por función:

| Carpeta | Qué hace | Principales |
|---|---|---|
| `base/` | Bibliotecas de dibujo y cálculo que usan todas las demás (no se corren solas) | `est.py`, `est_graficos.py`, `geo.py`, `geo_dibujo.py`, `alg_graficos.py`, `algebra_graficos.py`, `nuevos_base.py` |
| `figuras/` | Figuras y gráficas: construcción de gráficas, corrección de figuras y ejercicios de desarrollo con figura | `figuras_ejercicios.py` (+ `figej/`), `graficas_funciones.py`, `graficas_geometria.py`, `corregir_figuras.py`, `blanco_negro.py`, `verificar_graficos.py` |
| `ampliacion/` | Amplían los bancos sin tocar lo aprobado | `graficos_complemento.py`, `ampliacion_120.py` (+ `amp120_*`), `ampliar_r30.py` (+ `r30/`), `completar_20.py`, `variedad.py` (+ `variedad_*`), `equilibrio_geo.py` |
| `habilidades/` | Habilidades, dificultad y lecturas de fórmulas | `modelar_argumentar.py` (+ `mod_*`), `habilidades.py`, `dificultad.py`, `lecturas_formulas.py` (+ `.json`), `puestos.py` (completa los 6 puestos de cada tema desde ítems verificados) |
| `evaluaciones/` | Evaluaciones de los docentes pasadas a datos | `evaluaciones_docente.py` (+ `evaluaciones_docente_*`) |
| `contenidos_nuevos/` | Contenidos creados desde cero | `nuevo_7b_ecu.py`, `nuevo_8b_oper.py`, `nuevo_4m_recta.py`, `nuevo_4m_ftrig.py`, `algebra_2m.py` |

Todas se corren desde la raíz del repositorio, por ejemplo
`python3 herramientas/fabricas/figuras/figuras_ejercicios.py 7B-GEO-ANG`. Cada archivo agrega al comienzo las
seis carpetas a la ruta de Python, así que una fábrica puede importar módulos de otra carpeta (`import est`) sin
cambios. Las figuras que generan van a la carpeta `figuras/` de su unidad (`herramientas/rutas.py`).

Ojo: las de `contenidos_nuevos/` rehacen el contenido base de su unidad. Si se corren solas, borran lo que otras
fábricas le agregaron después; hay que volver a correr también la cadena de ampliación (ver `docs/LEEME.md`).

## Revisión del 08-12-2026 (guía de 2° medio de álgebra)

- `contenidos_nuevos/fcuad_tabla_oferta.py`: ejercicios de tabla de valores con gráfico a mano y de oferta y demanda
  (2M-ALG-FCUAD-01 y 11), con la respuesta calculada por código y revisión pendiente.
- `figuras/arreglar_trazos.py`: corrige en su lugar la leyenda y los trazos de figuras antiguas (regla 45) que ya no
  se pueden rehacer volviendo a correr su fábrica.
- `figuras/figuras_ejercicios.py` se puede volver a correr: es determinista y no cambia ningún enunciado, solo
  redibuja las figuras (después, `python3 herramientas/figuras_svg.py`).
