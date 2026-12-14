# Índice del repositorio

Generado por `python3 herramientas/indice.py`. Cada unidad tiene todo en su carpeta: no hay que ir a otra
carpeta para encontrar sus ejercicios, ítems, teoría o figuras.

## Carpetas

| Carpeta | Qué contiene |
|---|---|
| `contenido/<eje>/<nivel>/<unidad>/` | Todo lo de una unidad: `teoria.json`, `ejercicios.json`, `items.json` (alternativas), `graficas.json` y la carpeta `figuras/` con cada figura en `.tex` (fuente) y `.svg` (web). |
| `curriculo/` | Catálogos por eje (unidades, OA, temáticas), listas cerradas, progresión y huellas de lo aprobado. |
| `recetas/` | Recetas de guías: ejemplos de cada tipo y, en `plataforma/usuario/`, las que pidió el docente. |
| `plantillas/` | Estilo LaTeX de las guías (`modopaes.sty`, `editorial.sty`) y logos. |
| `herramientas/` | El motor: `armar_guia.py` (guías), `validar.py`, `rutas.py` (dónde vive cada cosa), `figuras_svg.py`, exportadores web (`web/`) y revisión (`aprobacion/`). |
| `herramientas/fabricas/` | Fábricas de contenido agrupadas por función (ver `herramientas/fabricas/LEEME.md`). |
| `web/` | Diseñador de guías (`prototipo/generador.html`) y juegos (`juegos/`). |
| `docs/` | Reglas de las guías, especificaciones, este índice y el plan de negocio (`negocio/`). |
| `material_original/` | Fichas y PDF que entregó el docente, referencias y material pendiente de pasar a datos. |
| `salida/` | Lo generado (PDF, datos web). No va a Git: se regenera. |

## Números

| Nivel | Unidad | Carpeta | Temáticas | Ejercicios | Alternativas | Figuras | Pendientes de revisión |
|---|---|---|---:|---:|---:|---:|---:|
| 7B | Divisibilidad, MCD y m.c.m. | `contenido/numeros/7B/divisibilidad/` | 12 | 397 | 223 | 23 | 232 |
| 7B | Números enteros: adición y sustracción | `contenido/numeros/7B/enteros/` | 13 | 349 | 241 | 39 | 130 |
| 7B | Fracciones y decimales positivos | `contenido/numeros/7B/fracciones/` | 13 | 425 | 233 | 35 | 165 |
| 7B | Porcentajes | `contenido/numeros/7B/porcentajes/` | 13 | 455 | 237 | 44 | 218 |
| 7B | Potencias de base 10 | `contenido/numeros/7B/potencias/` | 12 | 390 | 233 | 2 | 145 |
| 8B | Números enteros: multiplicación y división | `contenido/numeros/8B/enteros/` | 13 | 352 | 253 | 19 | 190 |
| 8B | Variaciones porcentuales | `contenido/numeros/8B/variacion_porcentual/` | 12 | 402 | 228 | 14 | 162 |
| 8B | Potencias de base y exponente natural | `contenido/numeros/8B/potencias/` | 11 | 360 | 212 | 5 | 113 |
| 8B | Números racionales: multiplicación y división | `contenido/numeros/8B/racionales/` | 8 | 264 | 198 | 18 | 71 |
| 8B | Raíz cuadrada | `contenido/numeros/8B/raiz_cuadrada/` | 12 | 391 | 235 | 17 | 170 |
| 1M | Potencias de base racional y exponente entero | `contenido/numeros/1M/potencias/` | 13 | 435 | 259 | 1 | 0 |
| 1M | Números racionales: operatoria y representación decimal | `contenido/numeros/1M/racionales/` | 7 | 254 | 196 | 0 | 0 |
| 2M | Logaritmos | `contenido/numeros/2M/logaritmos/` | 12 | 388 | 236 | 1 | 0 |
| 2M | Potencias de exponente racional | `contenido/numeros/2M/potencias_racionales/` | 11 | 357 | 225 | 1 | 0 |
| 2M | Raíces enésimas | `contenido/numeros/2M/raices/` | 13 | 402 | 261 | 6 | 0 |
| 2M | Números irracionales y reales | `contenido/numeros/2M/reales/` | 13 | 384 | 228 | 10 | 0 |
| 3M | Números complejos | `contenido/numeros/3M/complejos/` | 14 | 359 | 226 | 15 | 147 |
| 4M | Matemática financiera | `contenido/numeros/4M/financiera/` | 14 | 419 | 240 | 10 | 167 |

## Álgebra y funciones

| Nivel | Unidad | Carpeta | Temáticas | Ejercicios | Alternativas | Figuras | Pendientes de revisión |
|---|---|---|---:|---:|---:|---:|---:|
| 7B | Ecuaciones e inecuaciones lineales | `contenido/algebra/7B/ecuaciones/` | 9 | 224 | 114 | 0 | 338 |
| 7B | Expresiones algebraicas | `contenido/algebra/7B/expresiones/` | 7 | 275 | 183 | 27 | 29 |
| 7B | Razones y proporciones | `contenido/algebra/7B/razones_proporciones/` | 7 | 294 | 221 | 17 | 61 |
| 8B | Función afín, lineal y constante | `contenido/algebra/8B/funcion_afin/` | 8 | 332 | 211 | 161 | 133 |
| 8B | Ecuaciones de primer grado | `contenido/algebra/8B/ecuaciones/` | 5 | 252 | 203 | 8 | 63 |
| 8B | Relaciones y funciones | `contenido/algebra/8B/relaciones_funciones/` | 6 | 303 | 202 | 146 | 98 |
| 8B | Inecuaciones lineales | `contenido/algebra/8B/inecuaciones/` | 5 | 243 | 210 | 15 | 55 |
| 8B | Operatoria de expresiones algebraicas | `contenido/algebra/8B/operatoria/` | 8 | 194 | 104 | 0 | 298 |
| 1M | Factorización | `contenido/algebra/1M/factorizacion/` | 9 | 258 | 208 | 9 | 0 |
| 1M | Productos notables | `contenido/algebra/1M/productos_notables/` | 8 | 244 | 212 | 5 | 0 |
| 1M | Ecuación de la recta | `contenido/algebra/1M/ecuacion_recta/` | 9 | 338 | 207 | 182 | 0 |
| 1M | Sistemas de ecuaciones lineales | `contenido/algebra/1M/sistemas_ecuaciones/` | 7 | 311 | 201 | 118 | 0 |
| 2M | Ecuación cuadrática | `contenido/algebra/2M/ecuacion_cuadratica/` | 10 | 272 | 224 | 14 | 0 |
| 2M | Cambio porcentual constante | `contenido/algebra/2M/cambio_porcentual/` | 6 | 310 | 155 | 102 | 0 |
| 2M | Función cuadrática | `contenido/algebra/2M/funcion_cuadratica/` | 11 | 432 | 256 | 196 | 0 |
| 2M | Función inversa | `contenido/algebra/2M/funcion_inversa/` | 8 | 341 | 211 | 161 | 0 |
| 3M | Función exponencial | `contenido/algebra/3M/funcion_exponencial/` | 7 | 307 | 206 | 131 | 98 |
| 3M | Función logarítmica | `contenido/algebra/3M/funcion_logaritmica/` | 8 | 328 | 225 | 122 | 134 |
| 4M | Funciones potencia | `contenido/algebra/4M/funcion_potencia/` | 8 | 301 | 188 | 160 | 122 |

## Geometría

| Nivel | Unidad | Carpeta | Temáticas | Ejercicios | Alternativas | Figuras | Pendientes de revisión |
|---|---|---|---:|---:|---:|---:|---:|
| 7B | Ángulos, rectas paralelas y polígonos | `contenido/geometria/7B/ang/` | 9 | 572 | 227 | 352 | 72 |
| 7B | Área y perímetro de figuras planas | `contenido/geometria/7B/area/` | 10 | 474 | 208 | 181 | 70 |
| 7B | Plano cartesiano y vectores | `contenido/geometria/7B/cart/` | 6 | 320 | 176 | 205 | 43 |
| 7B | Círculo y circunferencia: perímetro y área | `contenido/geometria/7B/circ/` | 8 | 395 | 203 | 151 | 56 |
| 7B | Construcciones y elementos secundarios del triángulo | `contenido/geometria/7B/sec/` | 9 | 418 | 178 | 255 | 65 |
| 7B | Triángulos: clasificación, ángulos y congruencia | `contenido/geometria/7B/tri/` | 7 | 369 | 193 | 238 | 58 |
| 8B | Vectores y transformaciones isométricas | `contenido/geometria/8B/iso/` | 8 | 400 | 232 | 209 | 72 |
| 8B | Teorema de Pitágoras | `contenido/geometria/8B/pit/` | 7 | 338 | 194 | 167 | 57 |
| 8B | Área y volumen de prismas y cilindros | `contenido/geometria/8B/pris/` | 8 | 385 | 204 | 106 | 78 |
| 1M | Pirámide y cono | `contenido/geometria/1M/cono/` | 6 | 282 | 191 | 61 | 0 |
| 1M | Homotecia | `contenido/geometria/1M/hom/` | 6 | 312 | 175 | 170 | 0 |
| 1M | Semejanza y Teorema de Tales | `contenido/geometria/1M/sem/` | 7 | 340 | 224 | 73 | 0 |
| 2M | Esfera | `contenido/geometria/2M/esf/` | 5 | 232 | 173 | 47 | 0 |
| 2M | Razones trigonométricas | `contenido/geometria/2M/trig/` | 7 | 335 | 172 | 96 | 0 |
| 2M | Vectores: operaciones y combinación lineal | `contenido/geometria/2M/vec/` | 8 | 396 | 178 | 175 | 0 |
| 3M | Ángulos y relaciones métricas en la circunferencia | `contenido/geometria/3M/circ/` | 6 | 279 | 206 | 213 | 48 |
| 4M | Geometría analítica: distancia, punto medio, recta y circunferencia | `contenido/geometria/4M/anal/` | 6 | 289 | 193 | 181 | 117 |
| 4M | Funciones seno y coseno | `contenido/geometria/4M/funciones_trigonometricas/` | 9 | 281 | 114 | 97 | 395 |

## Probabilidad y estadística

| Nivel | Unidad | Carpeta | Temáticas | Ejercicios | Alternativas | Figuras | Pendientes de revisión |
|---|---|---|---:|---:|---:|---:|---:|
| 7B | Medidas de tendencia central y rango | `contenido/datos/7B/tendencia/` | 7 | 347 | 190 | 135 | 84 |
| 7B | Probabilidad experimental y teórica | `contenido/datos/7B/probabilidad/` | 7 | 354 | 191 | 115 | 92 |
| 7B | Tablas de frecuencia y gráficos | `contenido/datos/7B/tablas/` | 9 | 450 | 207 | 319 | 87 |
| 8B | Principio multiplicativo | `contenido/datos/8B/conteo/` | 6 | 333 | 202 | 101 | 114 |
| 8B | Medidas de posición y diagrama de cajón | `contenido/datos/8B/posicion/` | 6 | 315 | 203 | 170 | 99 |
| 1M | Datos agrupados en intervalos | `contenido/datos/1M/agrupados/` | 6 | 295 | 185 | 150 | 0 |
| 1M | Tablas de doble entrada y nubes de puntos | `contenido/datos/1M/dos_variables/` | 6 | 300 | 179 | 208 | 0 |
| 1M | Reglas de la probabilidad y azar | `contenido/datos/1M/probabilidad/` | 7 | 355 | 197 | 147 | 0 |
| 2M | Permutaciones y combinaciones | `contenido/datos/2M/conteo/` | 7 | 308 | 220 | 0 | 0 |
| 2M | Variable aleatoria discreta | `contenido/datos/2M/aleatoria/` | 6 | 256 | 198 | 66 | 0 |
| 3M | Probabilidad condicional | `contenido/datos/3M/condicional/` | 7 | 360 | 187 | 146 | 133 |
| 3M | Medidas de dispersión | `contenido/datos/3M/dispersion/` | 7 | 347 | 210 | 138 | 108 |
| 4M | Distribución binomial | `contenido/datos/4M/binomial/` | 6 | 282 | 209 | 21 | 81 |
| 4M | Distribución normal | `contenido/datos/4M/normal/` | 8 | 387 | 217 | 147 | 123 |

**Total:** 69 unidades, 589 temáticas, 23448 ejercicios, 14141 alternativas, 6674 figuras; 5391 preguntas pendientes de revisión.
