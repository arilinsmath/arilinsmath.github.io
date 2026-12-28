---
unidad: 2
titulo: Divisibilidad
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define qué significa que \(a\) divide a \(b\) en \(\mathbb Z\). (4 puntos)

**(b)** Enuncia el algoritmo de la división en \(\mathbb Z\). (5 puntos)

**(c)** Enuncia la identidad de Bézout. (5 puntos)

**(d)** Enuncia el teorema fundamental de la aritmética. (6 puntos)

## Problema 2 (20 puntos)

**(a)** Calcula \(\operatorname{mcd}(252,198)\) con el algoritmo de Euclides. (8 puntos)

**(b)** Escribe el mcd como combinación lineal de \(252\) y \(198\). (6 puntos)

**(c)** Calcula \(\operatorname{mcm}(252,198)\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** Sean \(a=2^3\cdot3\cdot5^2\) y \(b=2^2\cdot3^2\cdot5\cdot7\). Calcula \(\operatorname{mcd}(a,b)\) y \(\operatorname{mcm}(a,b)\) a partir de sus factorizaciones, y comprueba que \(\operatorname{mcd}(a,b)\cdot\operatorname{mcm}(a,b)=ab\). (10 puntos)

**(b)** Describe todas las soluciones enteras de \(14x+21y=35\). (6 puntos)

**(c)** ¿Cuáles de ellas cumplen \(x>0\) y \(y>0\)? (4 puntos)

## Problema 4 (20 puntos)

**(a)** Un piso rectangular de \(360\) cm por \(504\) cm se quiere cubrir con losetas cuadradas iguales, sin cortar ninguna, y lo más grandes posible. ¿Cuánto mide el lado de la loseta y cuántas losetas se necesitan? (12 puntos)

**(b)** Dos luces parpadean, una cada \(12\) s y otra cada \(18\) s, y acaban de parpadear juntas. ¿Cuándo volverán a coincidir por primera vez? (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(a\mid bc\) y \(\operatorname{mcd}(a,b)=1\), entonces \(a\mid c\). (10 puntos)

**(b)** Un estudiante afirma que si \(a\mid bc\), entonces \(a\mid b\) o \(a\mid c\). Evalúa la afirmación. (10 puntos)

<!-- RESPUESTAS -->

En cada paso se indica entre corchetes la categoría de la taxonomía MATH que se pone en juego. **Grupo A:** conocimiento factual, comprensión, uso rutinario de procedimientos. **Grupo B:** transferencia de información, aplicación en situaciones nuevas. **Grupo C:** justificar e interpretar, implicaciones, conjeturas y comparaciones, evaluación.

| Problema | Categoría predominante | Grupo | Puntos |
|---|---|---|---|
| 1 | Conocimiento factual | A | 20 |
| 2 | Uso rutinario de procedimientos | A | 20 |
| 3 | Transferencia de información | B | 20 |
| 4 | Aplicación en situaciones nuevas | B | 20 |
| 5 | Justificar y evaluar | C | 20 |

La categoría de un problema depende de lo practicado en clase: si un problema idéntico se resolvió en el aula, baja a uso rutinario.

## Problema 1

**(a) 4 puntos.** {{Conocimiento factual}} \(a\mid b\) si existe \(k\in\mathbb Z\) tal que \(b=ak\).

**(b) 5 puntos.** {{Conocimiento factual}} Si \(a,b\in\mathbb Z\) y \(b>0\), existen enteros únicos \(q,r\) tales que \(a=bq+r\) con \(0\le r<b\).

**(c) 5 puntos.** {{Conocimiento factual}} Si \(d=\operatorname{mcd}(a,b)\), existen enteros \(x,y\) con \(ax+by=d\).

**(d) 6 puntos.** {{Conocimiento factual}} Todo entero mayor que \(1\) es producto de primos, y esa factorización es única salvo el orden de los factores.

## Problema 2

**(a) 8 puntos.**

1. {{Uso rutinario}} \(252=1\cdot198+54\). (2 puntos)
2. {{Uso rutinario}} \(198=3\cdot54+36\). (2 puntos)
3. {{Uso rutinario}} \(54=1\cdot36+18\) y \(36=2\cdot18+0\). (2 puntos)
4. {{Comprensión}} El último residuo distinto de cero es \(18\): \(\operatorname{mcd}(252,198)=18\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} Se despeja hacia atrás: \(18=54-36\). (2 puntos)
2. {{Uso rutinario}} Como \(36=198-3\cdot54\), \(18=54-(198-3\cdot54)=4\cdot54-198\). (2 puntos)
3. {{Uso rutinario}} Como \(54=252-198\), \(18=4(252-198)-198=4\cdot252-5\cdot198\). (1 punto)
4. {{Evaluación: revisar el propio resultado}} \(1008-990=18\). (1 punto)

**(c) 6 puntos.**

1. {{Comprensión}} Se usa \(\operatorname{mcd}(a,b)\cdot\operatorname{mcm}(a,b)=ab\). (2 puntos)
2. {{Uso rutinario}} \(\operatorname{mcm}=\tfrac{252\cdot198}{18}=14\cdot198=2772\). (4 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de la factorización al mcd}} El mcd toma cada primo con el menor exponente: \(2^2\cdot3\cdot5=60\). (3 puntos)
2. {{Transferencia de información: de la factorización al mcm}} El mcm toma cada primo con el mayor exponente: \(2^3\cdot3^2\cdot5^2\cdot7=12600\). (3 puntos)
3. {{Evaluación: revisar el propio resultado}} \(60\cdot12600=756000\) y \(ab=600\cdot1260=756000\). (4 puntos)

**(b) 6 puntos.**

1. {{Comprensión}} \(\operatorname{mcd}(14,21)=7\) divide a \(35\), así que hay soluciones. Se divide entre \(7\): \(2x+3y=5\). (2 puntos)
2. {{Uso rutinario}} Una solución particular es \((1,1)\). (1 punto)
3. {{Transferencia de información: de la ecuación a la familia de soluciones}} La solución general es \(x=1+3t\), \(y=1-2t\), con \(t\in\mathbb Z\). (3 puntos)

**(c) 4 puntos.** {{Justificar e interpretar}} \(1+3t>0\) da \(t\ge0\), y \(1-2t>0\) da \(t\le0\). Entonces \(t=0\) y la única solución positiva es \((1,1)\).

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} El lado debe dividir a \(360\) y a \(504\), y ser lo mayor posible: es el \(\operatorname{mcd}(360,504)\). (3 puntos)
2. {{Uso rutinario}} \(504=1\cdot360+144\), \(360=2\cdot144+72\) y \(144=2\cdot72\). Entonces el mcd es \(72\). (4 puntos)
3. {{Aplicación en situaciones nuevas}} Caben \(360/72=5\) losetas a lo ancho y \(504/72=7\) a lo largo: \(35\) losetas. (3 puntos)
4. {{Evaluación: revisar el propio resultado}} Área del piso: \(360\cdot504=181\,440\); área total de las losetas: \(35\cdot72^2=181\,440\). (2 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} Coinciden en los tiempos que son múltiplos de \(12\) y de \(18\) a la vez; la primera vez es el mínimo común múltiplo. (4 puntos)
2. {{Uso rutinario}} \(12=2^2\cdot3\) y \(18=2\cdot3^2\), así que \(\operatorname{mcm}=2^2\cdot3^2=36\). Coinciden a los \(36\) s. (4 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Por la identidad de Bézout, existen \(x,y\) con \(ax+by=1\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} Se multiplica por \(c\): \(c=acx+bcy\). (3 puntos)
3. {{Justificar e interpretar}} \(a\) divide a \(acx\) y, por hipótesis, a \(bcy\). Entonces \(a\) divide a la suma, que es \(c\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa en general. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(a=6\), \(b=2\), \(c=3\). Se tiene \(6\mid bc=6\), pero \(6\nmid2\) y \(6\nmid3\). (4 puntos)
3. {{Justificar e interpretar}} La afirmación sí es cierta si \(a\) es primo: si \(a\nmid b\), entonces \(\operatorname{mcd}(a,b)=1\) (los únicos divisores positivos de \(a\) son \(1\) y \(a\)) y por el inciso (a), \(a\mid c\). Con \(a=6\) el contraejemplo funciona justo porque \(6\) no es primo. (4 puntos)
