---
unidad: 5
titulo: Rango, matrices invertibles y determinantes
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define el rango de una matriz. (4 puntos)

**(b)** Define matriz elemental y matriz invertible. (4 puntos)

**(c)** Enuncia tres propiedades de los determinantes: \(\det(AB)\), \(\det(A^T)\) y el efecto de intercambiar dos renglones. (4 puntos)

**(d)** ¿Qué relación hay entre \(\det A\) y la invertibilidad de \(A\)? (4 puntos)

**(e)** ¿Cuál es el rango de una matriz \(n\times n\) invertible? (4 puntos)

## Problema 2 (20 puntos)

**(a)** Calcula el rango de \(\begin{pmatrix}1&2&3\\2&4&6\\1&0&1\end{pmatrix}\). (6 puntos)

**(b)** Calcula \(\det\begin{pmatrix}2&0&1\\1&3&2\\0&1&4\end{pmatrix}\). (6 puntos)

**(c)** Calcula con Gauss-Jordan la inversa de \(\begin{pmatrix}2&1\\5&3\end{pmatrix}\). (8 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe la matriz elemental \(E\) de \(3\times3\) que realiza \(R_2\leftarrow R_2-2R_1\), su inversa, y calcula \(E\begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}\). (8 puntos)

**(b)** Sea \(A_t=\begin{pmatrix}1&t\\t&4\end{pmatrix}\). Halla los valores de \(t\) para los que \(A_t\) es invertible e interpreta geométricamente el caso contrario con las columnas. (12 puntos)

## Problema 4 (20 puntos)

**(a)** Resuelve \(\begin{pmatrix}2&1\\5&3\end{pmatrix}\binom xy=\binom37\) usando la inversa. (8 puntos)

**(b)** Sea \(A\) de \(3\times3\) con \(\det A=3\). Calcula \(\det(2A)\), \(\det(A^{-1})\), \(\det(A^TA)\) y \(\det B\), donde \(B\) resulta de intercambiar dos renglones de \(A\) y multiplicar un renglón por \(4\). (12 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si una matriz cuadrada tiene dos renglones iguales, su determinante es \(0\) y no es invertible. (10 puntos)

**(b)** Un estudiante afirma: «\(\det(A+B)=\det A+\det B\)». Evalúa la afirmación y di qué propiedad sí es cierta. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} El rango es el número de renglones no nulos de una forma escalonada de la matriz.

**(b) 4 puntos.** {{Conocimiento factual}} Una matriz elemental es la que se obtiene de la identidad con una operación elemental por renglón. \(A\) es invertible si existe \(A^{-1}\) con \(AA^{-1}=A^{-1}A=I\).

**(c) 4 puntos.** {{Conocimiento factual}} \(\det(AB)=\det A\det B\); \(\det(A^T)=\det A\); intercambiar dos renglones cambia el signo del determinante.

**(d) 4 puntos.** {{Conocimiento factual}} \(A\) es invertible si y solo si \(\det A\ne0\).

**(e) 4 puntos.** {{Conocimiento factual}} El rango es \(n\).

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\) da \((0,0,0)\); \(R_3\leftarrow R_3-R_1\) da \((0,-2,-2)\). (3 puntos)
2. {{Uso rutinario}} Quedan dos renglones no nulos independientes (\((1,2,3)\) y \((0,-2,-2)\)): rango \(=2\). (3 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} Desarrollo por el primer renglón: \(2\,(3\cdot4-2\cdot1)-0+1\,(1\cdot1-3\cdot0)\). (3 puntos)
2. {{Uso rutinario}} \(=2\cdot10+1=21\). (3 puntos)

**(c) 8 puntos.**

1. {{Comprensión}} Se parte de \(\left(\begin{array}{cc|cc}2&1&1&0\\5&3&0&1\end{array}\right)\). (2 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\): \((1,1\mid-2,1)\). (2 puntos)
3. {{Uso rutinario}} \(R_1\leftarrow R_1-R_2\): \((1,0\mid3,-1)\); \(R_2\leftarrow R_2-R_1\): \((0,1\mid-5,2)\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} \(A^{-1}=\begin{pmatrix}3&-1\\-5&2\end{pmatrix}\); comprobación: \(2\cdot3+1\cdot(-5)=1\) y \(5\cdot(-1)+3\cdot2=1\). (2 puntos)

## Problema 3

**(a) 8 puntos.**

1. {{Transferencia de información: de la operación a la matriz}} Se aplica la operación a \(I_3\): \(E=\begin{pmatrix}1&0&0\\-2&1&0\\0&0&1\end{pmatrix}\). (3 puntos)
2. {{Transferencia de información: de la operación a la matriz}} La operación contraria es \(R_2\leftarrow R_2+2R_1\): \(E^{-1}=\begin{pmatrix}1&0&0\\2&1&0\\0&0&1\end{pmatrix}\). (2 puntos)
3. {{Uso rutinario}} \(E\begin{pmatrix}1&2\\3&4\\5&6\end{pmatrix}=\begin{pmatrix}1&2\\1&0\\5&6\end{pmatrix}\): multiplicar por \(E\) aplica la operación a la matriz. (3 puntos)

**(b) 12 puntos.**

1. {{Transferencia de información: del criterio al cálculo}} \(A_t\) es invertible si y solo si \(\det A_t\ne0\). (3 puntos)
2. {{Uso rutinario}} \(\det A_t=4-t^2=(2-t)(2+t)\). (3 puntos)
3. {{Justificar e interpretar}} Es invertible si y solo si \(t\ne2\) y \(t\ne-2\). (3 puntos)
4. {{Transferencia de información: de lo simbólico a lo gráfico}} Para \(t=\pm2\), las columnas \((1,t)\) y \((t,4)\) son paralelas: \((t,4)=t\,(1,t)\) con \(t^2=4\). Las columnas no generan el plano y la matriz no es invertible. (3 puntos)

## Problema 4

**(a) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} \(Ax=b\) con \(A\) invertible implica \(x=A^{-1}b\). (2 puntos)
2. {{Uso rutinario}} \(\binom xy=\begin{pmatrix}3&-1\\-5&2\end{pmatrix}\binom37=\binom{9-7}{-15+14}=\binom2{-1}\). (4 puntos)
3. {{Evaluación: revisar el propio resultado}} \(2\cdot2+(-1)=3\) y \(5\cdot2+3\cdot(-1)=7\). (2 puntos)

**(b) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} \(\det(2A)=2^3\det A=24\) (se multiplican los tres renglones por \(2\)). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(\det(A^{-1})=1/\det A=1/3\). (3 puntos)
3. {{Aplicación en situaciones nuevas}} \(\det(A^TA)=\det A^T\det A=9\). (3 puntos)
4. {{Aplicación en situaciones nuevas}} El intercambio cambia el signo y multiplicar un renglón por \(4\) multiplica por \(4\): \(\det B=-4\cdot3=-12\). (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sea \(A\) con dos renglones iguales. Al intercambiarlos, la matriz no cambia. (3 puntos)
2. {{Justificar e interpretar}} Pero el intercambio cambia el signo del determinante: \(\det A=-\det A\), así que \(2\det A=0\) y \(\det A=0\). (4 puntos)
3. {{Justificar e interpretar}} Como \(\det A=0\), \(A\) no es invertible. (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: el determinante no es lineal respecto de la suma de matrices. (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(A=B=I_2\). Entonces \(\det(A+B)=\det(2I_2)=4\), pero \(\det A+\det B=2\). (4 puntos)
3. {{Justificar e interpretar}} Lo que sí vale es la multiplicatividad: \(\det(AB)=\det A\,\det B\). (3 puntos)
