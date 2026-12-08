# Eje Datos y Azar · estructura y estándar de tablas y gráficos

Estado: propuesta del 17-11-2026, por aprobar. El catálogo está en `curriculo/datos.json` (eje `EST`).

## Orden
Se sigue `curriculo/progresion.json` y las Bases Curriculares (`referencia/progresion_matematica.pdf`). Hay 14 contenidos y 95 subtemas:

| Nivel | Contenido | OA | Fábrica (ya retirada) |
|---|---|---|---|
| 7° básico | 7B-EST-TABL Tablas de frecuencia y gráficos | 15 | `est_7b.py` |
| 7° básico | 7B-EST-MTC Medidas de tendencia central y rango | 16 | `est_7b.py` |
| 7° básico | 7B-EST-PROB Probabilidad experimental y teórica | 17 y 18 | `est_7b.py` |
| 8° básico | 8B-EST-POS Medidas de posición y diagrama de cajón | 15 y 16 | `est_8b.py` |
| 8° básico | 8B-EST-COMB Principio multiplicativo | 17 | `est_8b.py` |
| 1° medio | 1M-EST-PROB Reglas de la probabilidad y azar (Galton, paseos aleatorios) | 14 y 15 | `est_1m.py` |
| 1° medio | 1M-EST-DOS Tablas de doble entrada y nubes de puntos | 12 y 13 | `est_1m.py` |
| 1° medio | 1M-EST-AGRU Datos agrupados en intervalos (ampliación PAES) | — | `est_1m.py` |
| 2° medio | 2M-EST-COMB Permutaciones y combinatoria | 11 | `est_2m.py` |
| 2° medio | 2M-EST-VAD Variables aleatorias finitas | 10 y 12 | `est_2m.py` |
| 3° medio | 3M-EST-DISP Medidas de dispersión | FG 2 | `est_3m.py` |
| 3° medio | 3M-EST-COND Probabilidad condicional | FG 2 | `est_3m.py` |
| 4° medio | 4M-EST-BIN Distribución binomial | FG 2 | `est_4m.py` |
| 4° medio | 4M-EST-NORM Distribución normal e intervalos de confianza | FG 2 | `est_4m.py` |

Fuentes: las 16 fichas del docente (en `/mnt/project-files/datos_azar/fuentes/`) y «Tipos de gráficos». No hubo ficha de medidas de dispersión: 3M-EST-DISP se redactó con el mismo formato.

## Convenciones de cálculo (las de las fichas)
- Medidas de posición con datos sueltos: posición $\frac{i(n+1)}{k}$ e interpolación lineal.
- Datos agrupados: $Mo=L+\frac{f_m-f_a}{(f_m-f_a)+(f_m-f_b)}A$, $Me=L+\frac{n/2-F_a}{f_m}A$ y $P=L+\frac{k\,n/K-F_a}{f_i}A$ (posición $k\,n/K$, sin $+1$).
- Varianza poblacional (se divide por $n$), la que usa la PAES.
- En normal, los valores de la tabla Z se dan en el enunciado.

## Estándar de tablas y gráficos
1. **Las tablas** se escriben como `\begin{array}` en modo matemático (funcionan igual en el PDF y en KaTeX). Las construye `tabla()` de `herramientas/fabricas/base/est.py`.
2. **El gráfico es el dato.** A diferencia de Geometría, en Datos y Azar el ejercicio consiste en leer el gráfico: los valores se calculan con los mismos datos del enunciado, así que gráfico y solución coinciden.
3. **Tipos** (todos en TikZ, en `est.py`): barras simples, horizontales y dobles; circular; histograma, polígono de frecuencias y ojiva; líneas; puntos; diagrama de cajón; nube de puntos (uno o dos colores, con recta); árbol de probabilidades; tabla de Galton; ruleta; bastones; escalera $F(x)$; curva normal con área sombreada.
4. Ejes con rejilla gris, marcas «redondas» (1, 2, 5, 10…) y título en cada eje.

## Volumen
Base: unas 90 preguntas por contenido. La ampliación (`datos_ampliacion.py`, con las plantillas de cada fábrica y las de `est_extra.py`) lleva cada contenido al triple: 3.699 ejercicios en total. `datos_items.py` agrega 606 ítems de alternativas y verdadero o falso (824 ítems en total).

## Gráficos en 7B-EST-TABL (encargo del 19-11-2026)
`datos_graficos_7b.py` (con los dibujos de `est_graficos.py`) agrega al contenido de tablas y gráficos de 7° básico:
- 42 ítems de selección múltiple con gráfico o tabla dibujada (SM51 a SM92): barras simples, horizontales y dobles, pictograma, circular, líneas de una y dos series, histograma, polígono de frecuencias y tablas. Piden leer, comparar, calcular desde el gráfico, elegir el gráfico que corresponde a una tabla (I a IV) y detectar gráficos engañosos.
- 35 ejercicios en 10 secciones nuevas: desarrollo con gráfico (varias preguntas sobre el mismo gráfico) y preguntas abiertas para construir el gráfico (la solución trae el gráfico correcto) o interpretarlo (con respuesta modelo).
- `teoria_ampliada.json` con un gráfico de cada tipo para la guía teórico-práctica.

Reglas de dibujo (pedidas por el docente): ningún texto tapa el gráfico. Las barras no llevan su valor encima, porque se lee en el eje, y los datos son múltiplos del paso, así que caen en una línea de la rejilla. La leyenda va a la derecha, fuera del gráfico. El eje deja una línea libre sobre el valor más alto y se alarga si hay muchas marcas. En el circular, el porcentaje va dentro solo en sectores de 10 % o más (los datos usan siempre 10 % o más). El enunciado no repite los datos que se leen en el gráfico.

Lo agregado lleva `"origen": "graficos"`, figuras `-Hnnn` y `verificado: true` (el docente pidió agregarlo directo; las respuestas son calculadas). `datos_items.py` y la ampliación lo apartan y lo devuelven al final, así que no cambian su numeración.

## Regenerar
Las fábricas de cada nivel (`est_7b.py` a `est_4m.py`), `datos_items.py`, `datos_ampliacion.py` y
`datos_graficos_7b.py` ya se aplicaron y se retiraron el 01-12-2026 (siguen en la historia de Git): la fuente es
`contenido/datos/`. Las preguntas nuevas con gráficos se agregan con `graficos_complemento.py` (plantillas en
`graficos_complemento_datos.py`) y `ampliacion_120.py` (`amp120_dat.py`); los dibujos siguen en `est.py` y
`est_graficos.py`. Después:
```
python3 herramientas/figuras_svg.py
python3 herramientas/validar.py
python3 herramientas/armar_guia.py banco 3M-EST-DISP --pdf
```
