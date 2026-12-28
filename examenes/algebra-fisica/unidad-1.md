---
unidad: 1
titulo: Conjuntos y relaciones
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define \(A\subseteq B\) y \(A=B\). (4 puntos)

**(b)** Define \(A\cup B\), \(A\cap B\) y \(A\setminus B\). (4 puntos)

**(c)** Enuncia las leyes de De Morgan para conjuntos. (4 puntos)

**(d)** Si \(|A|=n\) y \(|B|=m\), ¿cuántos elementos tienen \(\mathcal P(A)\) y \(A\times B\)? (4 puntos)

**(e)** Define relación de equivalencia y clase de equivalencia. (4 puntos)

## Problema 2 (20 puntos)

**(a)** Sean \(A=\{x\in\mathbb Z:-2\le x\le3\}\) y \(B=\{x\in\mathbb Z: x\text{ es par y }|x|\le4\}\). Calcula \(A\cup B\), \(A\cap B\), \(A\setminus B\) y \(B\setminus A\). (8 puntos)

**(b)** Escribe \(\{a,b\}\times\{1,2,3\}\) y cuenta sus elementos. (6 puntos)

**(c)** Sean \(R=\{(1,a),(2,a),(3,b)\}\) de \(\{1,2,3,4\}\) a \(\{a,b,c\}\) y \(S=\{(a,x),(b,y),(c,z)\}\). Da el dominio y la imagen de \(R\) y calcula \(S\circ R\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** En \(\{1,2,3,4\}\) sea \(xRy\) si \(x-y\) es par. Representa \(R\) con una tabla de \(0\) y \(1\) y con un diagrama de flechas, y da sus clases de equivalencia. (12 puntos)

**(b)** Sean \(M\) el conjunto de estudiantes que cursan mecánica y \(E\) los que cursan electromagnetismo. Expresa con operaciones de conjuntos: (i) los que cursan al menos una; (ii) los que cursan exactamente una; (iii) los que no cursan ninguna (respecto del universo \(U\) de estudiantes). (8 puntos)

## Problema 4 (20 puntos)

**(a)** De \(60\) estudiantes de física, \(35\) programan en Python, \(28\) en C y \(12\) en ambos. ¿Cuántos no programan en ninguno de los dos? ¿Cuántos programan solo en Python? (8 puntos)

**(b)** En \(\mathbb R^2\) sea \((x_1,y_1)\sim(x_2,y_2)\) si \(x_1^2+y_1^2=x_2^2+y_2^2\). Demuestra que es una relación de equivalencia y describe geométricamente sus clases. (12 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que \(A\setminus(B\cup C)=(A\setminus B)\cap(A\setminus C)\). (10 puntos)

**(b)** Un estudiante afirma: «si \(A\cup B=A\cup C\), entonces \(B=C\)». Evalúa la afirmación y di qué condición adicional la hace verdadera. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} \(A\subseteq B\) si todo elemento de \(A\) está en \(B\). \(A=B\) si \(A\subseteq B\) y \(B\subseteq A\).

**(b) 4 puntos.** {{Conocimiento factual}} \(A\cup B\): elementos de \(A\) o de \(B\); \(A\cap B\): elementos de ambos; \(A\setminus B\): elementos de \(A\) que no están en \(B\).

**(c) 4 puntos.** {{Conocimiento factual}} \((A\cup B)^c=A^c\cap B^c\) y \((A\cap B)^c=A^c\cup B^c\).

**(d) 4 puntos.** {{Conocimiento factual}} \(|\mathcal P(A)|=2^n\) y \(|A\times B|=nm\).

**(e) 4 puntos.** {{Conocimiento factual}} Una relación es de equivalencia si es reflexiva, simétrica y transitiva. La clase de \(a\) es \([a]=\{x:xRa\}\).

## Problema 2

**(a) 8 puntos.**

1. {{Comprensión}} \(A=\{-2,-1,0,1,2,3\}\) y \(B=\{-4,-2,0,2,4\}\). (2 puntos)
2. {{Uso rutinario}} \(A\cup B=\{-4,-2,-1,0,1,2,3,4\}\) y \(A\cap B=\{-2,0,2\}\). (3 puntos)
3. {{Uso rutinario}} \(A\setminus B=\{-1,1,3\}\) y \(B\setminus A=\{-4,4\}\). (3 puntos)

**(b) 6 puntos.** {{Uso rutinario}} \(\{(a,1),(a,2),(a,3),(b,1),(b,2),(b,3)\}\), con \(2\cdot3=6\) elementos.

**(c) 6 puntos.**

1. {{Uso rutinario}} Dominio de \(R\): \(\{1,2,3\}\). Imagen: \(\{a,b\}\). (3 puntos)
2. {{Uso rutinario}} \(S\circ R=\{(1,x),(2,x),(3,y)\}\) (primero \(R\), luego \(S\)). (3 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de lo simbólico a lo tabular}} \(xRy\) vale cuando \(x\) y \(y\) tienen la misma paridad: la tabla es \(\begin{pmatrix}1&0&1&0\\0&1&0&1\\1&0&1&0\\0&1&0&1\end{pmatrix}\). (4 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} Diagrama: un lazo en cada punto, flechas en ambos sentidos entre \(1\) y \(3\), y entre \(2\) y \(4\); ninguna entre los dos grupos. (4 puntos)
3. {{Justificar e interpretar}} Las clases son \([1]=[3]=\{1,3\}\) y \([2]=[4]=\{2,4\}\); forman una partición de \(\{1,2,3,4\}\). (4 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} (i) \(M\cup E\). (2 puntos)
2. {{Transferencia de información: de lo verbal a lo simbólico}} (ii) \((M\setminus E)\cup(E\setminus M)\), o bien \((M\cup E)\setminus(M\cap E)\). (3 puntos)
3. {{Transferencia de información: de lo verbal a lo simbólico}} (iii) \(U\setminus(M\cup E)=M^c\cap E^c\), por De Morgan. (3 puntos)

## Problema 4

**(a) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} Quienes programan en alguno: \(35+28-12=51\), porque los \(12\) se cuentan dos veces. (3 puntos)
2. {{Aplicación en situaciones nuevas}} Ninguno: \(60-51=9\). (2 puntos)
3. {{Aplicación en situaciones nuevas}} Solo Python: \(35-12=23\). (3 puntos)

**(b) 12 puntos.**

1. {{Comprensión}} Reflexiva y simétrica: \(x^2+y^2=x^2+y^2\), y la igualdad se puede leer en ambos sentidos. (3 puntos)
2. {{Justificar e interpretar}} Transitiva: si \(x_1^2+y_1^2=x_2^2+y_2^2\) y \(x_2^2+y_2^2=x_3^2+y_3^2\), entonces \(x_1^2+y_1^2=x_3^2+y_3^2\). (3 puntos)
3. {{Transferencia de información: de lo simbólico a lo gráfico}} \(x^2+y^2=r^2\) es la circunferencia de radio \(r\) con centro en el origen. (3 puntos)
4. {{Justificar e interpretar}} Las clases son las circunferencias con centro en el origen (y \([(0,0)]=\{(0,0)\}\)): puntos a la misma distancia del origen. Forman una partición del plano. (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se prueba la doble inclusión. Si \(x\in A\setminus(B\cup C)\), entonces \(x\in A\), \(x\notin B\) y \(x\notin C\). (3 puntos)
2. {{Justificar e interpretar}} Así \(x\in A\setminus B\) y \(x\in A\setminus C\), es decir, \(x\in(A\setminus B)\cap(A\setminus C)\). (3 puntos)
3. {{Justificar e interpretar}} Recíprocamente, si \(x\in A\), \(x\notin B\) y \(x\notin C\), entonces \(x\notin B\cup C\), luego \(x\in A\setminus(B\cup C)\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(A=\{1,2\}\), \(B=\{1,2\}\), \(C=\{2\}\). Entonces \(A\cup B=A\cup C=\{1,2\}\), pero \(B\ne C\). (3 puntos)
3. {{Implicaciones, conjeturas y comparaciones}} Si además \(A\cap B=A\cap C\), entonces \(B=C\). Sea \(x\in B\). Si \(x\in A\), entonces \(x\in A\cap B=A\cap C\), así que \(x\in C\). Si \(x\notin A\), entonces \(x\in A\cup B=A\cup C\) y \(x\notin A\) obliga a \(x\in C\). (4 puntos)
4. {{Justificar e interpretar}} Por simetría \(C\subseteq B\); luego \(B=C\). (1 punto)
