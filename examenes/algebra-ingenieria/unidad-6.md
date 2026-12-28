---
unidad: 6
titulo: Matrices y determinantes
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** ¿Cuándo está definido el producto \(AB\) de dos matrices y de qué tamaño es? (7 puntos)

**(b)** Escribe \(\det(AB)\) y \(\det(A^T)\) en términos de \(\det A\) y \(\det B\). (6 puntos)

**(c)** Escribe la fórmula de la inversa de una matriz con la adjunta. (7 puntos)

## Problema 2 (20 puntos)

Sea \(A=\begin{pmatrix}2&0&1\\1&1&0\\0&1&2\end{pmatrix}\).

**(a)** Calcula \(\det A\) con la regla de Sarrus. (6 puntos)

**(b)** Calcula \(A^{-1}\) con la adjunta. (10 puntos)

**(c)** Calcula la traza de \(A\). (4 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe el sistema \(2x+y+z=4,\ x+3y+2z=5,\ x=1\) en la forma \(AX=B\). (6 puntos)

**(b)** Resuélvelo con la regla de Cramer. (14 puntos)

## Problema 4 (20 puntos)

Un punto \(P=(3,1)\) del plano se gira \(90^\circ\) en sentido contrario al de las manecillas del reloj, con la matriz \(J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\), y luego se refleja respecto al eje \(x\), con la matriz \(F=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\).

**(a)** Escribe la matriz \(M\) de la transformación compuesta. (8 puntos)

**(b)** Calcula la imagen de \(P\). (6 puntos)

**(c)** ¿Es \(M\) ortogonal? ¿Cuánto vale su determinante y qué significa geométricamente? (6 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que \(\operatorname{tr}(AB)=\operatorname{tr}(BA)\) para matrices cuadradas \(A,B\) del mismo tamaño. (10 puntos)

**(b)** Un estudiante afirma que \((A+B)^2=A^2+2AB+B^2\) para cualesquiera matrices cuadradas. Evalúa la afirmación con un contraejemplo de \(2\times2\). (10 puntos)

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

**(a) 7 puntos.** {{Conocimiento factual}} \(AB\) está definido cuando el número de columnas de \(A\) es igual al número de renglones de \(B\). Si \(A\) es de \(m\times n\) y \(B\) de \(n\times p\), entonces \(AB\) es de \(m\times p\).

**(b) 6 puntos.** {{Conocimiento factual}} \(\det(AB)=\det A\cdot\det B\) y \(\det(A^T)=\det A\).

**(c) 7 puntos.** {{Conocimiento factual}} Si \(\det A\ne0\), \(A^{-1}=\dfrac1{\det A}\operatorname{adj}A\), donde \(\operatorname{adj}A\) es la transpuesta de la matriz de cofactores.

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} Diagonales que bajan: \(2\cdot1\cdot2+0\cdot0\cdot0+1\cdot1\cdot1=5\). (3 puntos)
2. {{Uso rutinario}} Diagonales que suben: \(1\cdot1\cdot0+2\cdot0\cdot1+0\cdot1\cdot2=0\). Entonces \(\det A=5-0=5\). (3 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} Como \(\det A=5\ne0\), \(A\) es invertible y \(A^{-1}=\tfrac15\operatorname{adj}A\). (2 puntos)
2. {{Uso rutinario}} Cofactores: \(C_{11}=2\), \(C_{12}=-2\), \(C_{13}=1\); \(C_{21}=1\), \(C_{22}=4\), \(C_{23}=-2\); \(C_{31}=-1\), \(C_{32}=1\), \(C_{33}=2\). (5 puntos)
3. {{Uso rutinario}} La adjunta es la transpuesta de la matriz de cofactores:
\[
A^{-1}=\frac15\begin{pmatrix}2&1&-1\\-2&4&1\\1&-2&2\end{pmatrix}.
\]
(2 puntos)
4. {{Evaluación: revisar el propio resultado}} Se verifica una entrada del producto: renglón 1 de \(A\) por columna 1 de la adjunta, \(2\cdot2+0\cdot(-2)+1\cdot1=5\), que dividido entre \(5\) da \(1\). (1 punto)

**(c) 4 puntos.** {{Uso rutinario}} \(\operatorname{tr}A=2+1+2=5\).

## Problema 3

**(a) 6 puntos.** {{Transferencia de información: de las ecuaciones a la forma matricial}}
\[
\begin{pmatrix}2&1&1\\1&3&2\\1&0&0\end{pmatrix}\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}4\\5\\1\end{pmatrix}.
\]

**(b) 14 puntos.**

1. {{Uso rutinario}} \(\det A\): se desarrolla por el tercer renglón, \(\det A=1\cdot\begin{vmatrix}1&1\\3&2\end{vmatrix}=2-3=-1\). Como no es cero, la regla de Cramer es aplicable. (4 puntos)
2. {{Uso rutinario}} \(\det A_1=\begin{vmatrix}4&1&1\\5&3&2\\1&0&0\end{vmatrix}=1\cdot(2-3)=-1\), \(\det A_2=\begin{vmatrix}2&4&1\\1&5&2\\1&1&0\end{vmatrix}=2(0-2)-4(0-2)+1(1-5)=0\) y \(\det A_3=\begin{vmatrix}2&1&4\\1&3&5\\1&0&1\end{vmatrix}=2(3-0)-1(1-5)+4(0-3)=-2\). (7 puntos)
3. {{Uso rutinario}} \(x=\dfrac{-1}{-1}=1\), \(y=\dfrac0{-1}=0\), \(z=\dfrac{-2}{-1}=2\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} Se comprueba: \(2+0+2=4\), \(1+0+4=5\), \(x=1\). (1 punto)

## Problema 4

**(a) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} Se aplica primero \(J\) y después \(F\); como las matrices actúan por la izquierda, \(M=FJ\). (3 puntos)
2. {{Uso rutinario}} \(M=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\begin{pmatrix}0&-1\\1&0\end{pmatrix}=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\). (5 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(MP=\begin{pmatrix}0&-1\\-1&0\end{pmatrix}\begin{pmatrix}3\\1\end{pmatrix}=\begin{pmatrix}-1\\-3\end{pmatrix}\). (3 puntos)
2. {{Evaluación: revisar el propio resultado}} Se comprueba por pasos: \(JP=(-1,3)\) y reflejar respecto al eje \(x\) da \((-1,-3)\). Coincide. (3 puntos)

**(c) 6 puntos.**

1. {{Comprensión}} \(M^TM=M^2=\begin{pmatrix}1&0\\0&1\end{pmatrix}\) porque \(M\) es simétrica, así que \(M\) es ortogonal. (2 puntos)
2. {{Uso rutinario}} \(\det M=0\cdot0-(-1)(-1)=-1\). (2 puntos)
3. {{Justificar e interpretar}} Como \(\det M=-1\), la transformación conserva distancias y ángulos pero invierte la orientación: es una reflexión, en este caso respecto a la recta \(y=-x\). Tiene sentido: el giro tiene determinante \(1\), la reflexión \(-1\), y el determinante del producto es \(-1\). (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se escribe la traza con la definición del producto: \((AB)_{ii}=\sum_ka_{ik}b_{ki}\), así que \(\operatorname{tr}(AB)=\sum_i\sum_ka_{ik}b_{ki}\). (3 puntos)
2. {{Comprensión}} De igual manera, \(\operatorname{tr}(BA)=\sum_k\sum_ib_{ki}a_{ik}\). (3 puntos)
3. {{Justificar e interpretar}} Ambas son la misma suma doble de los productos \(a_{ik}b_{ki}\), con el orden de los sumandos intercambiado y la multiplicación de números conmutativa. Por tanto, \(\operatorname{tr}(AB)=\operatorname{tr}(BA)\), aunque \(AB\ne BA\) en general. (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa en general: \((A+B)^2=A^2+AB+BA+B^2\) y solo es igual a \(A^2+2AB+B^2\) si \(AB=BA\). (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(A=\begin{pmatrix}0&1\\0&0\end{pmatrix}\), \(B=\begin{pmatrix}0&0\\1&0\end{pmatrix}\). Entonces \(AB=\begin{pmatrix}1&0\\0&0\end{pmatrix}\) y \(BA=\begin{pmatrix}0&0\\0&1\end{pmatrix}\), que son distintas. (4 puntos)
3. {{Justificar e interpretar}} \(A+B=\begin{pmatrix}0&1\\1&0\end{pmatrix}\), así que \((A+B)^2=I\), mientras que \(A^2=B^2=0\) y \(A^2+2AB+B^2=\begin{pmatrix}2&0\\0&0\end{pmatrix}\ne I\). (3 puntos)
