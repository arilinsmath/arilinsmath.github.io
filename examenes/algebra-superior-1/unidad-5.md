---
unidad: 5
titulo: Sistemas de ecuaciones, determinantes y espacios vectoriales
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** ¿Qué casos hay para las soluciones de un sistema de ecuaciones lineales? (4 puntos)

**(b)** Enuncia las tres operaciones elementales por renglón. (4 puntos)

**(c)** ¿Cuándo está definido el producto \(AB\) y de qué tamaño es? (4 puntos)

**(d)** Enuncia tres propiedades de los determinantes: \(\det(AB)\), \(\det(A^T)\) y el efecto de intercambiar dos renglones. (4 puntos)

**(e)** Define combinación lineal y dependencia lineal de vectores de \(\mathbb R^n\). (4 puntos)

## Problema 2 (20 puntos)

**(a)** Resuelve con Gauss-Jordan: \(x+y+z=6,\ 2x-y+z=3,\ x+2y-z=2\). (10 puntos)

**(b)** Calcula \(\det\begin{pmatrix}1&2&3\\0&1&4\\5&6&0\end{pmatrix}\). (5 puntos)

**(c)** Con \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\) y \(B=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), calcula \(AB\) y \(BA\). (5 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe la matriz aumentada de \(x+y=3,\ 2x+2y=6\), redúcela, describe geométricamente el sistema y da todas sus soluciones. (10 puntos)

**(b)** En \(\mathbb R^2\), con \(u=(3,2)\) y \(v=(-1,4)\), calcula \(u+v\) y \(2u\), y represéntalos gráficamente. (5 puntos)

**(c)** En \(\mathbb R^3\), decide si \(w=(5,7,9)\) es combinación lineal de \(u=(1,2,3)\) y \(v=(4,5,6)\). (5 puntos)

## Problema 4 (20 puntos)

**(a)** Una taquilla vende boletos de adulto (\(\$5\)), niño (\(\$3\)) y jubilado (\(\$4\)). Se vendieron \(100\) boletos por \(\$405\), y hubo \(15\) boletos de adulto más que de jubilado. ¿Cuántos boletos de cada tipo se vendieron? (12 puntos)

**(b)** Calcula el área del paralelogramo generado por \((3,1)\) y \((1,2)\) con un determinante. (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(A\) es invertible, entonces \(\det A\ne0\) y \(\det(A^{-1})=\dfrac1{\det A}\). (10 puntos)

**(b)** Un estudiante afirma: «dos vectores no nulos de \(\mathbb R^3\) siempre son linealmente independientes, porque ninguno es el vector cero». Evalúa la afirmación. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Un sistema lineal puede no tener solución (inconsistente), tener exactamente una o tener infinitas.

**(b) 4 puntos.** {{Conocimiento factual}} (1) Intercambiar dos renglones. (2) Multiplicar un renglón por un número distinto de cero. (3) Sumar a un renglón un múltiplo de otro.

**(c) 4 puntos.** {{Conocimiento factual}} \(AB\) está definido cuando el número de columnas de \(A\) es igual al de renglones de \(B\); si \(A\) es \(m\times n\) y \(B\) es \(n\times p\), \(AB\) es \(m\times p\).

**(d) 4 puntos.** {{Conocimiento factual}} \(\det(AB)=\det A\cdot\det B\); \(\det(A^T)=\det A\); intercambiar dos renglones cambia el signo del determinante.

**(e) 4 puntos.** {{Conocimiento factual}} Una combinación lineal de \(v_1,\dots,v_k\) es \(c_1v_1+\cdots+c_kv_k\) con \(c_i\in\mathbb R\). Los vectores son linealmente dependientes si alguna combinación lineal con coeficientes no todos cero es el vector cero; si solo la trivial lo da, son independientes.

## Problema 2

**(a) 10 puntos.**

1. {{Comprensión}} Matriz aumentada \(\left(\begin{array}{ccc|c}1&1&1&6\\2&-1&1&3\\1&2&-1&2\end{array}\right)\); el pivote del primer renglón es \(1\). (2 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\) da \((0,-3,-1\mid-9)\) y \(R_3\leftarrow R_3-R_1\) da \((0,1,-2\mid-4)\). (3 puntos)
3. {{Uso rutinario}} Se intercambian \(R_2\) y \(R_3\) para tener pivote \(1\) en la segunda columna, y \(R_3\leftarrow R_3+3R_2\) da \((0,0,-7\mid-21)\), es decir, \(z=3\). (3 puntos)
4. {{Uso rutinario}} Se hacen ceros arriba: \(y=-4+2z=2\) y \(x=6-y-z=1\). Solución: \((1,2,3)\). (2 puntos)

**(b) 5 puntos.**

1. {{Uso rutinario}} Desarrollo por el primer renglón: \(1\cdot(0-24)-2\cdot(0-20)+3\cdot(0-5)\). (3 puntos)
2. {{Uso rutinario}} \(=-24+40-15=1\). (2 puntos)

**(c) 5 puntos.**

1. {{Uso rutinario}} \(AB=\begin{pmatrix}2&1\\4&3\end{pmatrix}\) (intercambia las columnas de \(A\)). (2 puntos)
2. {{Uso rutinario}} \(BA=\begin{pmatrix}3&4\\1&2\end{pmatrix}\) (intercambia los renglones de \(A\)). (2 puntos)
3. {{Comprensión}} \(AB\ne BA\): el producto de matrices no es conmutativo. (1 punto)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de las ecuaciones a la matriz aumentada}} \(\left(\begin{array}{cc|c}1&1&3\\2&2&6\end{array}\right)\). (2 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\) da \(\left(\begin{array}{cc|c}1&1&3\\0&0&0\end{array}\right)\). (2 puntos)
3. {{Transferencia de información: de lo simbólico a lo geométrico}} Las dos ecuaciones son la misma recta \(x+y=3\) en \(\mathbb R^2\): las rectas coinciden. (3 puntos)
4. {{Transferencia de información: de la matriz al conjunto solución}} Con \(y=t\) libre, \(x=3-t\): \(\{(3-t,\,t):t\in\mathbb R\}\), infinitas soluciones. (3 puntos)

**(b) 5 puntos.**

1. {{Uso rutinario}} \(u+v=(2,6)\) y \(2u=(6,4)\). (2 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} Se dibujan \(u\) y \(v\) desde el origen; \(u+v\) es la diagonal del paralelogramo que ellos forman, y \(2u\) es el vector con la misma dirección que \(u\) y doble longitud. (3 puntos)

**(c) 5 puntos.**

1. {{Transferencia de información: de la pregunta a un sistema}} Se busca \(a,b\) con \(a(1,2,3)+b(4,5,6)=(5,7,9)\): \(a+4b=5\), \(2a+5b=7\), \(3a+6b=9\). (2 puntos)
2. {{Uso rutinario}} De las dos primeras, \(a=5-4b\) y \(10-8b+5b=7\), así que \(b=1\) y \(a=1\). Con la tercera: \(3+6=9\). (3 puntos)

Entonces \(w=u+v\) y sí es combinación lineal.

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Sean \(a,n,j\) los boletos de adulto, niño y jubilado. \(a+n+j=100\); \(5a+3n+4j=405\); \(a-j=15\). (4 puntos)
2. {{Uso rutinario}} De la tercera, \(j=a-15\). En la primera: \(2a+n=115\). En la segunda: \(9a+3n=465\), es decir, \(3a+n=155\). (4 puntos)
3. {{Uso rutinario}} Al restar, \(a=40\); entonces \(n=35\) y \(j=25\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} \(40+35+25=100\); \(200+105+100=405\); \(40-25=15\). (2 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} El área del paralelogramo generado por \(u\) y \(v\) es el valor absoluto del determinante de la matriz que tiene a \(u\) y \(v\) como renglones. (4 puntos)
2. {{Uso rutinario}} \(\left|\det\begin{pmatrix}3&1\\1&2\end{pmatrix}\right|=|6-1|=5\). (2 puntos)
3. {{Justificar e interpretar}} El área es \(5\). Si el determinante fuera \(0\), los vectores serían paralelos y el «paralelogramo» tendría área \(0\). (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Si \(A\) es invertible, existe \(A^{-1}\) con \(AA^{-1}=I\). (2 puntos)
2. {{Justificar e interpretar}} Se toma el determinante: \(\det A\cdot\det(A^{-1})=\det(AA^{-1})=\det I=1\). (4 puntos)
3. {{Justificar e interpretar}} Como el producto es \(1\), ningún factor es \(0\): \(\det A\ne0\), y \(\det(A^{-1})=\tfrac1{\det A}\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: que ningún vector sea el cero no basta para la independencia. (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \((1,2,3)\) y \((2,4,6)\) son no nulos, pero \(2(1,2,3)-(2,4,6)=(0,0,0)\), así que son linealmente dependientes. (4 puntos)
3. {{Justificar e interpretar}} Dos vectores no nulos son independientes si y solo si ninguno es múltiplo del otro (en \(\mathbb R^3\), si no son paralelos). (3 puntos)
