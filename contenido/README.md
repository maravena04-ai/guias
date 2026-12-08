# contenido/

**Los datos del banco.** Todo lo demás (PDF, web, juegos) se genera desde aquí: se corrige el dato y se vuelve a generar.

Una carpeta por contenido: `contenido/<eje>/<nivel>/<contenido>/`, con:

| Archivo | Qué tiene |
|---|---|
| `teoria.json` | Explicaciones y ejemplos de cada subtema (fichas y guías teórico-prácticas). |
| `teoria_ampliada.json` | Teoría en estilo ficha de trabajo, para la guía teórico-práctica editorial (no todos los contenidos). |
| `ejercicios.json` | Banco de desarrollo, por secciones, con solución. |
| `items.json` | Alternativas (120 por contenido), verdadero o falso y términos pareados. |
| `graficas.json` | Construcción de gráficas o figuras de cada subtema (funciones y geometría). |
| `figuras/` | Las figuras de la unidad: `<código>.tex` (TikZ, fuente para el PDF) y `<código>.svg` (web y app). Detalle en [`FIGURAS.md`](FIGURAS.md). |

Cada registro tiene un código único (`7B-NUM-FRAC-SM03`), subtema, dificultad (B, M, A) y, en los ítems, habilidad y el
error de cada distractor. El campo `origen` dice qué fábrica lo agregó (sin `origen`: original del docente) y
`revision.estado` si el docente ya lo revisó. Lo aprobado está congelado con huellas (`curriculo/huellas.json`).
Antes de subir cambios: `python3 herramientas/validar.py` (debe decir ERRORES: 0).
