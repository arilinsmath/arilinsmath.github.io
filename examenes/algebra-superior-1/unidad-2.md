---
unidad: 2
titulo: Conjuntos y relaciones
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define \(A\subseteq B\) y \(A=B\). (4 puntos)

**(b)** Define \(A\cup B\), \(A\cap B\), \(A\setminus B\) y el complemento \(A^c\) respecto de un universo \(U\). (6 puntos)

**(c)** Define relación de equivalencia. (5 puntos)

**(d)** Define partición de un conjunto \(X\). (5 puntos)

## Problema 2 (20 puntos)

Sean \(U=\{1,2,\dots,10\}\), \(A=\{1,2,3,4,5\}\) y \(B=\{4,5,6,7\}\).

**(a)** Calcula \(A\cup B\), \(A\cap B\), \(A\setminus B\) y \(A^c\). (8 puntos)

**(b)** Escribe \(\mathcal P(\{a,b,c\})\) y su número de elementos. (6 puntos)

**(c)** Escribe \(\{1,2\}\times\{x,y\}\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** En \(X=\{1,2,3\}\) sea \(R=\{(1,1),(2,2),(3,3),(1,2),(2,1)\}\). Representa \(R\) con una tabla de \(0\) y \(1\) y con un diagrama de flechas, y decide si es reflexiva, simétrica y transitiva. (12 puntos)

**(b)** En \(\mathbb Z\) sea \(a\sim b\) si \(3\mid(a-b)\). Describe sus clases de equivalencia como una partición de \(\mathbb Z\). (8 puntos)

## Problema 4 (20 puntos)

**(a)** En un grupo de \(40\) estudiantes, \(25\) estudian álgebra, \(18\) estudian geometría y \(8\) estudian ambas. ¿Cuántos no estudian ninguna de las dos? (8 puntos)

**(b)** En \(\mathbb R\) sea \(xRy\) si \(x^2=y^2\). Demuestra que \(R\) es una relación de equivalencia y describe la clase de \(x\). (12 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que \(A\cap(B\cup C)=(A\cap B)\cup(A\cap C)\). (10 puntos)

**(b)** Un estudiante afirma: «si una relación es simétrica y transitiva, entonces es reflexiva, porque \(aRb\) implica \(bRa\), y de \(aRb\) y \(bRa\) se obtiene \(aRa\)». Evalúa la afirmación. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} \(A\subseteq B\) si todo elemento de \(A\) es elemento de \(B\). \(A=B\) si \(A\subseteq B\) y \(B\subseteq A\).

**(b) 6 puntos.** {{Conocimiento factual}} \(A\cup B=\{x:x\in A\lor x\in B\}\); \(A\cap B=\{x:x\in A\land x\in B\}\); \(A\setminus B=\{x:x\in A\land x\notin B\}\); \(A^c=U\setminus A\).

**(c) 5 puntos.** {{Conocimiento factual}} Una relación \(R\) en \(X\) es de equivalencia si es reflexiva (\(aRa\) para todo \(a\)), simétrica (\(aRb\Rightarrow bRa\)) y transitiva (\(aRb\) y \(bRc\Rightarrow aRc\)).

**(d) 5 puntos.** {{Conocimiento factual}} Una partición de \(X\) es una familia de subconjuntos no vacíos, disjuntos dos a dos, cuya unión es \(X\).

## Problema 2

**(a) 8 puntos.**

1. {{Uso rutinario}} \(A\cup B=\{1,2,3,4,5,6,7\}\). (2 puntos)
2. {{Uso rutinario}} \(A\cap B=\{4,5\}\). (2 puntos)
3. {{Uso rutinario}} \(A\setminus B=\{1,2,3\}\). (2 puntos)
4. {{Uso rutinario}} \(A^c=\{6,7,8,9,10\}\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(\mathcal P(\{a,b,c\})=\{\varnothing,\{a\},\{b\},\{c\},\{a,b\},\{a,c\},\{b,c\},\{a,b,c\}\}\). (4 puntos)
2. {{Comprensión}} Tiene \(8=2^3\) elementos: cada elemento está o no en el subconjunto. (2 puntos)

**(c) 6 puntos.** {{Uso rutinario}} \(\{1,2\}\times\{x,y\}=\{(1,x),(1,y),(2,x),(2,y)\}\), con \(2\cdot2=4\) pares.

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de lo simbólico a lo tabular}} La tabla (fila \(i\), columna \(j\), con \(1\) si \(iRj\)) es \(\begin{pmatrix}1&1&0\\1&1&0\\0&0&1\end{pmatrix}\). (3 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} Diagrama: un lazo en cada uno de \(1\), \(2\), \(3\) y flechas en ambos sentidos entre \(1\) y \(2\). El \(3\) no se conecta con otro. (3 puntos)
3. {{Justificar e interpretar}} Es reflexiva: los tres lazos están. Es simétrica: \((1,2)\) y \((2,1)\) están y los demás pares son lazos. (3 puntos)
4. {{Justificar e interpretar}} Es transitiva: los únicos casos con \(aRb\), \(bRc\), \(a\ne c\) son \(1R2,2R1\) y \(2R1,1R2\), que dan \(1R1\) y \(2R2\); los otros son lazos. (3 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de la relación a las clases}} \([0]=\{\dots,-6,-3,0,3,6,\dots\}\), \([1]=\{\dots,-5,-2,1,4,7,\dots\}\) y \([2]=\{\dots,-4,-1,2,5,8,\dots\}\). (4 puntos)
2. {{Justificar e interpretar}} Son no vacías, disjuntas dos a dos y su unión es \(\mathbb Z\), porque cada entero tiene residuo \(0\), \(1\) o \(2\) al dividir entre \(3\) y solo uno. Forman una partición de \(\mathbb Z\). (4 puntos)

## Problema 4

**(a) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} Sean \(A\) los de álgebra y \(G\) los de geometría. Quienes estudian al menos una son \(|A\cup G|\). (2 puntos)
2. {{Aplicación en situaciones nuevas}} \(|A\cup G|=|A|+|G|-|A\cap G|=25+18-8=35\), porque los \(8\) se contaron dos veces. (4 puntos)
3. {{Justificar e interpretar}} No estudian ninguna: \(40-35=5\) estudiantes. (2 puntos)

**(b) 12 puntos.**

1. {{Comprensión}} Reflexiva: \(x^2=x^2\), así que \(xRx\). (3 puntos)
2. {{Comprensión}} Simétrica: si \(x^2=y^2\), entonces \(y^2=x^2\). (3 puntos)
3. {{Justificar e interpretar}} Transitiva: si \(x^2=y^2\) y \(y^2=z^2\), entonces \(x^2=z^2\). (3 puntos)
4. {{Justificar e interpretar}} Clase de \(x\): \(y\in[x]\) si y solo si \(y^2=x^2\), es decir, \(y=x\) o \(y=-x\). Entonces \([x]=\{x,-x\}\) (y \([0]=\{0\}\)). (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se prueba la doble inclusión. Sea \(x\in A\cap(B\cup C)\): \(x\in A\) y \(x\in B\cup C\). (3 puntos)
2. {{Justificar e interpretar}} Si \(x\in B\), entonces \(x\in A\cap B\); si \(x\in C\), entonces \(x\in A\cap C\). En ambos casos \(x\in(A\cap B)\cup(A\cap C)\). (3 puntos)
3. {{Justificar e interpretar}} Recíprocamente, si \(x\in(A\cap B)\cup(A\cap C)\), entonces \(x\in A\) y además \(x\in B\) o \(x\in C\); es decir, \(x\in A\cap(B\cup C)\). (3 puntos)
4. {{Justificar e interpretar}} Las dos inclusiones prueban la igualdad. (1 punto)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. El argumento supone que para cada \(a\) existe algún \(b\) con \(aRb\), cosa que la hipótesis no garantiza. (4 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: en \(X=\{1,2\}\), sea \(R=\{(1,1)\}\). Es simétrica y transitiva, pero no reflexiva porque \((2,2)\notin R\). (4 puntos)
3. {{Justificar e interpretar}} El argumento sí funciona para los elementos \(a\) que están relacionados con algo: en ese caso \(aRa\). (2 puntos)
