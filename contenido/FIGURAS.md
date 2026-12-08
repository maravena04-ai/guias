# Figuras (carpeta `figuras/` de cada unidad)

Cada unidad guarda sus figuras en `contenido/<eje>/<nivel>/<unidad>/figuras/`. `herramientas/rutas.py` encuentra la
carpeta a partir del código (`7B-GEO-ANG-F001` es de `7B-GEO-ANG`).

**Una figura por archivo**, con dos versiones del mismo dibujo:

- `<código>.tex`: TikZ, la fuente. `armar_guia.py` la inserta en el PDF donde un texto dice `[[fig:<código>]]`.
- `<código>.svg`: lo que muestran la web y la app. Se genera con `python3 herramientas/figuras_svg.py`.

El código empieza con el del contenido y una letra según quién la hizo: `-F` y `-FSM` (fábricas de figuras), `-G`
(ampliaciones), `-H` (gráficos de datos y funciones), `-P` (`graficos_complemento.py`) y `-Q` (`ampliacion_120.py`).
Nunca se edita un `.svg` a mano: se corrige el `.tex` (o la fábrica que lo genera) y se regenera.
