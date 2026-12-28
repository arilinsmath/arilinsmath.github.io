---
unidad: 3
titulo: Matrices y sus operaciones
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define una matriz de \(m\times n\) y su entrada \(a_{ij}\). (4 puntos)

**(b)** Define matriz cuadrada, diagonal, identidad y simétrica. (4 puntos)

**(c)** ¿Cuándo está definido el producto \(AB\) y de qué tamaño es? (4 puntos)

**(d)** Enuncia la fórmula de \((AB)^T\). (4 puntos)

**(e)** ¿Es el producto de matrices conmutativo? Enuncia la respuesta general. (4 puntos)

## Problema 2 (20 puntos)

Sean \(A=\begin{pmatrix}1&2\\0&-1\end{pmatrix}\) y \(B=\begin{pmatrix}3&0\\1&4\end{pmatrix}\).

**(a)** Calcula \(A+B\) y \(2A-B\). (6 puntos)

**(b)** Calcula \(AB\) y \(BA\). (8 puntos)

**(c)** Calcula \(A^T\) y \((AB)^T\), y comprueba que \((AB)^T=B^TA^T\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** Una máquina \(1\) usa \(2\), \(1\) y \(3\) horas por unidad de los productos \(P_1,P_2,P_3\), y una máquina \(2\) usa \(1\), \(4\) y \(2\) horas. Se fabrican \(10\), \(20\) y \(5\) unidades. Escribe la situación como producto de una matriz por un vector y calcula las horas que usa cada máquina. (10 puntos)

**(b)** Escribe la matriz \(A\) de \(3\times3\) con \(a_{ij}=i-j\) y muestra que \(A^T=-A\). (10 puntos)

## Problema 4 (20 puntos)

**(a)** La matriz \(R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\) rota los vectores del plano \(90^\circ\) en sentido antihorario. Calcula \(R\binom32\), \(R^2\) y \(R^4\), e interprétalos. (10 puntos)

**(b)** Sean \(\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix}\) y \(\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix}\) (matrices de Pauli). Calcula el conmutador \(\sigma_x\sigma_z-\sigma_z\sigma_x\) y concluye si \(\sigma_x\) y \(\sigma_z\) conmutan. (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que \((AB)^T=B^TA^T\) comparando entradas. (10 puntos)

**(b)** Un estudiante afirma: «\((A+B)^2=A^2+2AB+B^2\) para matrices cuadradas». Evalúa la afirmación y di cuándo sí es cierta. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una matriz de \(m\times n\) es un arreglo rectangular de \(m\) renglones y \(n\) columnas; \(a_{ij}\) es la entrada del renglón \(i\) y la columna \(j\).

**(b) 4 puntos.** {{Conocimiento factual}} Cuadrada: \(m=n\). Diagonal: \(a_{ij}=0\) si \(i\ne j\). Identidad: diagonal con unos. Simétrica: \(A^T=A\).

**(c) 4 puntos.** {{Conocimiento factual}} \(AB\) está definido cuando el número de columnas de \(A\) es igual al de renglones de \(B\); si \(A\) es \(m\times n\) y \(B\) es \(n\times p\), \(AB\) es \(m\times p\).

**(d) 4 puntos.** {{Conocimiento factual}} \((AB)^T=B^TA^T\).

**(e) 4 puntos.** {{Conocimiento factual}} No: en general \(AB\ne BA\).

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} \(A+B=\begin{pmatrix}4&2\\1&3\end{pmatrix}\). (3 puntos)
2. {{Uso rutinario}} \(2A-B=\begin{pmatrix}2-3&4-0\\0-1&-2-4\end{pmatrix}=\begin{pmatrix}-1&4\\-1&-6\end{pmatrix}\). (3 puntos)

**(b) 8 puntos.**

1. {{Uso rutinario}} \(AB=\begin{pmatrix}1\cdot3+2\cdot1&1\cdot0+2\cdot4\\0\cdot3+(-1)\cdot1&0\cdot0+(-1)\cdot4\end{pmatrix}=\begin{pmatrix}5&8\\-1&-4\end{pmatrix}\). (3 puntos)
2. {{Uso rutinario}} \(BA=\begin{pmatrix}3\cdot1+0&3\cdot2+0\\1\cdot1+4\cdot0&1\cdot2+4\cdot(-1)\end{pmatrix}=\begin{pmatrix}3&6\\1&-2\end{pmatrix}\). (3 puntos)
3. {{Comprensión}} \(AB\ne BA\): el producto no conmuta. (2 puntos)

**(c) 6 puntos.**

1. {{Uso rutinario}} \(A^T=\begin{pmatrix}1&0\\2&-1\end{pmatrix}\) y \((AB)^T=\begin{pmatrix}5&-1\\8&-4\end{pmatrix}\). (2 puntos)
2. {{Uso rutinario}} \(B^T=\begin{pmatrix}3&1\\0&4\end{pmatrix}\) y \(B^TA^T=\begin{pmatrix}3+2&0-1\\0+8&0-4\end{pmatrix}=\begin{pmatrix}5&-1\\8&-4\end{pmatrix}\). (3 puntos)
3. {{Justificar e interpretar}} Coincide con \((AB)^T\). (1 punto)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de lo verbal a lo matricial}} \(M=\begin{pmatrix}2&1&3\\1&4&2\end{pmatrix}\) (renglón = máquina, columna = producto) y \(x=\begin{pmatrix}10\\20\\5\end{pmatrix}\). (4 puntos)
2. {{Uso rutinario}} \(Mx=\begin{pmatrix}20+20+15\\10+80+10\end{pmatrix}=\begin{pmatrix}55\\100\end{pmatrix}\). (4 puntos)
3. {{Justificar e interpretar}} La máquina \(1\) trabaja \(55\) horas y la máquina \(2\), \(100\) horas: cada renglón del resultado es el total de horas de una máquina. (2 puntos)

**(b) 10 puntos.**

1. {{Transferencia de información: de la regla a la tabla}} \(A=\begin{pmatrix}0&-1&-2\\1&0&-1\\2&1&0\end{pmatrix}\). (4 puntos)
2. {{Uso rutinario}} \(A^T=\begin{pmatrix}0&1&2\\-1&0&1\\-2&-1&0\end{pmatrix}=-A\). (3 puntos)
3. {{Justificar e interpretar}} En general, \((A^T)_{ij}=a_{ji}=j-i=-(i-j)=-a_{ij}\); por eso \(A^T=-A\) (antisimétrica). (3 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(R\binom32=\binom{0\cdot3-1\cdot2}{1\cdot3+0\cdot2}=\binom{-2}3\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(R^2=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}=-I\), y \(R^4=(R^2)^2=I\). (4 puntos)
3. {{Justificar e interpretar}} Dos rotaciones de \(90^\circ\) dan una de \(180^\circ\), que cambia el signo de cada vector. Cuatro rotaciones dan una vuelta completa: la identidad. (3 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(\sigma_x\sigma_z=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(\sigma_z\sigma_x=\begin{pmatrix}0&1\\-1&0\end{pmatrix}\). (3 puntos)
3. {{Uso rutinario}} Conmutador: \(\begin{pmatrix}0&-2\\2&0\end{pmatrix}\). (2 puntos)
4. {{Justificar e interpretar}} Es distinto de la matriz cero, así que \(\sigma_x\) y \(\sigma_z\) no conmutan. (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sean \(A\) de \(m\times n\) y \(B\) de \(n\times p\). La entrada \((i,j)\) de \((AB)^T\) es la entrada \((j,i)\) de \(AB\). (3 puntos)
2. {{Justificar e interpretar}} \((AB)_{ji}=\sum_{k=1}^{n}a_{jk}b_{ki}\). (3 puntos)
3. {{Justificar e interpretar}} \((B^TA^T)_{ij}=\sum_k(B^T)_{ik}(A^T)_{kj}=\sum_k b_{ki}a_{jk}\), que es la misma suma. Entonces \((AB)^T=B^TA^T\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa en general: \((A+B)^2=A^2+AB+BA+B^2\), y \(AB\) no tiene por qué ser igual a \(BA\). (4 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: con \(A=\sigma_x\), \(B=\sigma_z\) se tiene \(A+B=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) y \((A+B)^2=2I\). Pero \(A^2=B^2=I\) y \(2AB=\begin{pmatrix}0&-2\\2&0\end{pmatrix}\), así que \(A^2+2AB+B^2=\begin{pmatrix}2&-2\\2&2\end{pmatrix}\ne2I\). (4 puntos)
3. {{Justificar e interpretar}} La fórmula es cierta si y solo si \(AB=BA\), porque entonces \(AB+BA=2AB\). (2 puntos)
