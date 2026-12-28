---
unidad: 1
titulo: Permutaciones
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

En este examen las permutaciones se componen de derecha a izquierda: \((\sigma\tau)(x)=\sigma(\tau(x))\).

## Problema 1 (20 puntos)

**(a)** Define permutación de un conjunto \(X\) y el grupo \(S_n\). ¿Cuántos elementos tiene? (4 puntos)

**(b)** Define ciclo de longitud \(k\) y transposición. (4 puntos)

**(c)** ¿Qué se puede decir del producto de dos ciclos disjuntos? (4 puntos)

**(d)** Define permutación par y permutación impar. (4 puntos)

**(e)** ¿Cuántas transposiciones se necesitan para escribir un ciclo de longitud \(k\)? ¿Qué signo tiene? (4 puntos)

## Problema 2 (20 puntos)

Sean \(\sigma=(1\ 3\ 5)(2\ 4)\) y \(\tau=(1\ 2)(3\ 4\ 5)\) en \(S_5\).

**(a)** Calcula \(\sigma\tau\) y escríbela como producto de ciclos disjuntos. (8 puntos)

**(b)** Calcula \(\sigma^{-1}\), el orden de \(\sigma\) y su signo. (6 puntos)

**(c)** Calcula \(\sigma^{100}\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** La permutación \(\pi\in S_7\) está dada por \(\begin{pmatrix}1&2&3&4&5&6&7\\3&1&2&5&4&7&6\end{pmatrix}\). Escríbela como producto de ciclos disjuntos, luego como producto de transposiciones y decide si es par. (12 puntos)

**(b)** Se tiene una baraja de \(5\) cartas en las posiciones \(1,\dots,5\). Un movimiento intercambia las posiciones \(1\) y \(2\) y, a la vez, rota cíclicamente las posiciones \(3\to4\to5\to3\). Escribe el movimiento como permutación y calcula cuántas veces hay que repetirlo para recuperar el orden original. (8 puntos)

## Problema 4 (20 puntos)

**(a)** Clasifica los elementos de \(S_4\) según su estructura de ciclos y su orden, y di cuántos hay de cada tipo. Comprueba que suman \(24\). (12 puntos)

**(b)** ¿Cuál es el máximo orden de un elemento de \(S_7\)? Justifícalo. (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que \((a_1\ a_2\ \cdots\ a_k)=(a_1\ a_2\ \cdots\ a_{k-1})(a_{k-1}\ a_k)\) y concluye que un ciclo de longitud \(k\) es producto de \(k-1\) transposiciones. (10 puntos)

**(b)** Un estudiante afirma: «una permutación es par si y solo si su orden es impar». Evalúa la afirmación y di qué parte sí es cierta. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una permutación de \(X\) es una función biyectiva \(X\to X\). \(S_n\) es el grupo de permutaciones de \(\{1,\dots,n\}\) con la composición, y tiene \(n!\) elementos.

**(b) 4 puntos.** {{Conocimiento factual}} Un ciclo \((a_1\ a_2\ \cdots\ a_k)\) manda \(a_i\mapsto a_{i+1}\), \(a_k\mapsto a_1\) y fija los demás elementos. Una transposición es un ciclo de longitud \(2\).

**(c) 4 puntos.** {{Conocimiento factual}} Los ciclos disjuntos conmutan.

**(d) 4 puntos.** {{Conocimiento factual}} Es par si se puede escribir como producto de un número par de transposiciones; es impar si se escribe con un número impar (y no puede ser ambas cosas).

**(e) 4 puntos.** {{Conocimiento factual}} Se necesitan \(k-1\) transposiciones, así que el signo del ciclo es \((-1)^{k-1}\).

## Problema 2

**(a) 8 puntos.**

1. {{Comprensión}} Se aplica primero \(\tau\) y luego \(\sigma\). Se tiene \(\tau\): \(1\to2\), \(2\to1\), \(3\to4\), \(4\to5\), \(5\to3\); y \(\sigma\): \(1\to3\), \(3\to5\), \(5\to1\), \(2\to4\), \(4\to2\). (2 puntos)
2. {{Uso rutinario}} \(1\to2\to4\); \(4\to5\to1\). (2 puntos)
3. {{Uso rutinario}} \(2\to1\to3\); \(3\to4\to2\). (2 puntos)
4. {{Uso rutinario}} \(5\to3\to5\): queda fijo. Entonces \(\sigma\tau=(1\ 4)(2\ 3)\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(\sigma^{-1}=(1\ 5\ 3)(2\ 4)\) (se invierte cada ciclo). (2 puntos)
2. {{Uso rutinario}} El orden es el mínimo común múltiplo de las longitudes: \(\operatorname{mcm}(3,2)=6\). (2 puntos)
3. {{Uso rutinario}} Un \(3\)-ciclo es par y una transposición es impar, así que \(\sigma\) es impar. (2 puntos)

**(c) 6 puntos.**

1. {{Aplicación en situaciones nuevas}} Como \(\sigma^6=e\) y \(100=6\cdot16+4\), se tiene \(\sigma^{100}=\sigma^4\). (3 puntos)
2. {{Uso rutinario}} Los ciclos disjuntos conmutan, así que \(\sigma^4=(1\ 3\ 5)^4(2\ 4)^4=(1\ 3\ 5)\cdot e\), pues \((1\ 3\ 5)^3=e\) y \((2\ 4)^2=e\). Entonces \(\sigma^{100}=(1\ 3\ 5)\). (3 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de la tabla a los ciclos}} \(1\to3\to2\to1\); \(4\to5\to4\); \(6\to7\to6\). Entonces \(\pi=(1\ 3\ 2)(4\ 5)(6\ 7)\). (4 puntos)
2. {{Transferencia de información: de los ciclos a las transposiciones}} \((1\ 3\ 2)=(1\ 2)(1\ 3)\), así que \(\pi=(1\ 2)(1\ 3)(4\ 5)(6\ 7)\), cuatro transposiciones. (4 puntos)
3. {{Justificar e interpretar}} Un número par de transposiciones: \(\pi\) es par. Se confirma con ciclos: \((-1)^{2}(-1)^{1}(-1)^{1}=1\). (4 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} El movimiento es \(\mu=(1\ 2)(3\ 4\ 5)\). (4 puntos)
2. {{Justificar e interpretar}} El orden es \(\operatorname{mcm}(2,3)=6\): hay que repetirlo \(6\) veces, y no antes. (4 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Comprensión}} Los tipos de ciclos corresponden a las particiones de \(4\): \(1+1+1+1\), \(2+1+1\), \(2+2\), \(3+1\), \(4\). (3 puntos)
2. {{Uso rutinario}} Identidad: \(1\) elemento, orden \(1\). Transposiciones: \(\binom42=6\), orden \(2\). Productos \((a\ b)(c\ d)\): \(3\), orden \(2\). (4 puntos)
3. {{Uso rutinario}} \(3\)-ciclos: \(4\cdot2=8\) (se eligen \(3\) elementos y hay \(2\) ciclos distintos), orden \(3\). \(4\)-ciclos: \(3!=6\), orden \(4\). (3 puntos)
4. {{Evaluación: revisar el propio resultado}} \(1+6+3+8+6=24=4!\). (2 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} El orden es el mcm de las longitudes de ciclos disjuntos, que forman una partición de \(7\) (o menos). (2 puntos)
2. {{Aplicación en situaciones nuevas}} Se comparan: \(7\to7\); \(6+1\to6\); \(5+2\to10\); \(4+3\to12\); \(3+2+2\to6\); \(4+2+1\to4\); \(3+3+1\to3\); \(5+1+1\to5\). (4 puntos)
3. {{Justificar e interpretar}} El máximo es \(12\), con un \(4\)-ciclo y un \(3\)-ciclo disjuntos, por ejemplo \((1\ 2\ 3\ 4)(5\ 6\ 7)\). (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se aplica primero \((a_{k-1}\ a_k)\) y luego el ciclo corto. Para \(a_k\): \(a_k\to a_{k-1}\to a_1\). (3 puntos)
2. {{Justificar e interpretar}} Para \(a_{k-1}\): \(a_{k-1}\to a_k\), que el ciclo corto deja fijo. Para \(i<k-1\): \(a_i\to a_i\to a_{i+1}\). Así coincide con \((a_1\ \cdots\ a_k)\). (4 puntos)
3. {{Justificar e interpretar}} Por inducción en \(k\): un \(2\)-ciclo es una transposición (\(1\) transposición); si un \((k-1)\)-ciclo es producto de \(k-2\) transposiciones, el \(k\)-ciclo es producto de \(k-2+1=k-1\). (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \((1\ 2)(3\ 4)\) es par (dos transposiciones) y tiene orden \(2\), que es par. (3 puntos)
3. {{Implicaciones, conjeturas y comparaciones}} La paridad depende de las longitudes de los ciclos, \((-1)^{\sum(k_i-1)}\), no de la paridad del orden: \((1\ 2\ 3\ 4)\) tiene orden \(4\) y es impar, mientras que \((1\ 2)(3\ 4)\) tiene orden \(2\) y es par. (2 puntos)
4. {{Justificar e interpretar}} Lo que sí es cierto es: si el orden de \(\sigma\) es impar, entonces \(\sigma\) es par. Todas las longitudes de ciclos dividen al orden, así que son impares; cada ciclo de longitud impar es par (\(k-1\) par) y el producto de permutaciones pares es par. (3 puntos)
