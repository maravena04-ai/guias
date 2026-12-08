# Eje Geometría · estructura y estándar de figuras

Estado: propuesta del 16-11-2026, por aprobar. El catálogo está en `curriculo/geometria.json` y el muestrario en `plantillas/muestrario_geometria.tex`.

## Orden
Se sigue `curriculo/progresion.json` (línea × nivel). Hay 17 contenidos y 115 subtemas: 6 en 7° básico, 3 en 8°, 3 en 1° medio, 3 en 2° medio, 1 en 3° medio y 1 en 4° medio. Cada contenido indica de qué ficha o guía sale (`fuentes`). Cuando una ficha cubre temas de varios niveles, se reparte:

| Ficha | Va a |
|---|---|
| 01 Ángulos | 7B-GEO-ANG |
| 02 Triángulos | 7B-GEO-TRI (sin Pitágoras) y 8B-GEO-PIT |
| 03 Elementos secundarios | 7B-GEO-SEC |
| 04 Área y perímetro | 7B-GEO-AREA (los ángulos de polígonos van a 7B-GEO-ANG) |
| 05 Círculo | 7B-GEO-CIRC (los ángulos inscritos van a 3M-GEO-CIRC) |
| 06 Cuerpos | 8B-GEO-PRIS (prismas y cilindro), 1M-GEO-CONO (pirámide y cono) y 2M-GEO-ESF (esfera) |
| 07 Plano cartesiano | 7B-GEO-CART (puntos) y 4M-GEO-ANAL (distancia, punto medio y área) |
| 08 Isometrías | 8B-GEO-ISO |
| 09 Homotecia y semejanza | 1M-GEO-HOM y 1M-GEO-SEM |
| 10 Vectores | 7B-GEO-CART (componentes), 8B-GEO-ISO (traslación) y 2M-GEO-VEC |

## Estándar de figuras
Las figuras se dibujan en TikZ con los estilos de `plantillas/modopaes.sty` (bloque "Figuras de geometría"), los mismos de las fichas del docente:

1. **Trazo.** La figura va en negro con trazo de 0,8 pt (`geo`). Las líneas auxiliares van discontinuas y en naranjo (`aux`). Las aristas ocultas van discontinuas y en negro (`oculta`).
2. **Relleno.** Se rellena solo la región que se pregunta: `somb` para un área sombreada, `fig` y `img` para una figura y su imagen.
3. **Ángulos.** Cada ángulo dato o incógnita lleva un arco delgado y su rótulo fuera del trazo (`angx`). El ángulo recto se marca con un cuadrado (`\recto`). Los ángulos iguales llevan el mismo arco coloreado (`angf`).
4. **Marcas.** Los lados iguales llevan una, dos o tres rayitas (`l1`, `l2`, `l3`). Las paralelas llevan una flecha (`paralela`).
5. **Las medidas van en el enunciado.** La figura lleva solo los nombres (vértices, lados, ángulos como $\alpha$ o $\beta'$), las marcas (ángulo recto, rayitas, flechas de paralelas) y la incógnita $x$. Todo valor numérico se escribe en el enunciado: «$\overline{AB}=8$ cm», «$\alpha=130^\circ$». Así la figura no admite dos lecturas.
   - Excepción: cuando el ejercicio consiste en leer la figura (cuadrícula, plano cartesiano), la figura es el dato.
   - Si un nombre de lado o de segmento va en la figura, se ubica junto al punto medio y por fuera (`\med{P}{Q}{texto}`, con el polígono recorrido en sentido antihorario). Si lo que se nombra no es un lado completo, va con línea de cota (`\cota{P}{Q}{texto}`).
   - Un ángulo lleva un arco y su nombre dentro de la abertura, justo después del arco (`angx`, radio 6 mm).
   - Vértices en mayúscula cursiva, por fuera. Ningún rótulo toca un trazo.
6. **Proporción.** La figura respeta las medidas del enunciado: un ángulo de 52° se ve de 52°. Si no se puede, va `\noescala`.
7. **Plano cartesiano.** Se dibuja con `\plano{xmin}{xmax}{ymin}{ymax}`. La unidad mínima es 0,5 cm (`scale=0.5`) y el 0 no se rotula.
8. **Tamaño.** Una figura de ejercicio cabe en 6 × 4,5 cm. Si un ejercicio pide dibujar, se entrega la cuadrícula vacía.

Cada ejercicio con figura la guarda como `<código>.tex` + `.svg` en la carpeta `figuras/` de su unidad. Las figuras de los ejercicios generados se calculan con los mismos datos del enunciado, así que la figura y la solución siempre coinciden.

## Vacíos de material
- 2M-GEO-TRIG (razones trigonométricas): sin material.
- 2M-GEO-VEC: falta la composición y descomposición de vectores con trigonometría.
- 4M-GEO-ANAL: falta la ecuación de la circunferencia.
- 3M (construcciones con software): no se arma banco; es trabajo con software.

## Decisiones del docente pendientes
- Congruencia de triángulos (7B-GEO-TRI) y Teorema de Euclides (1M-GEO-SEM) no están en la progresión: ¿se incluyen como ampliación?
- Números de OA y texto oficial de cada contenido: por contrastar.
