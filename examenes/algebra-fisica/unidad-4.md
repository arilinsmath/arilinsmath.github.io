---
unidad: 4
titulo: Sistemas de ecuaciones lineales
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define sistema de ecuaciones lineales y solución de un sistema. (4 puntos)

**(b)** ¿Cuántas soluciones puede tener un sistema lineal? Menciona los casos. (4 puntos)

**(c)** Enuncia las operaciones elementales por renglón. (4 puntos)

**(d)** ¿Cuándo una matriz está en forma escalonada reducida? (4 puntos)

**(e)** ¿Qué es un sistema homogéneo y qué solución tiene siempre? (4 puntos)

## Problema 2 (20 puntos)

**(a)** Resuelve con Gauss-Jordan: \(x+2y-z=3\), \(2x+y+z=6\), \(x+y+z=4\). (12 puntos)

**(b)** Resuelve \(x+y=3\), \(2x+2y=7\). (8 puntos)

## Problema 3 (20 puntos)

**(a)** Analiza según \(a\) y \(b\): \(x+y+z=2\), \(x+2y+3z=3\), \(x+3y+az=b\). Indica cuándo no hay solución, cuándo hay una y cuándo hay infinitas. (12 puntos)

**(b)** Describe geométricamente cada sistema en el plano: (i) \(x+y=1,\ x-y=3\); (ii) \(x+y=1,\ 2x+2y=2\); (iii) \(x+y=1,\ x+y=3\). (8 puntos)

## Problema 4 (20 puntos)

**(a)** En un circuito con resistencias en ohmios, las corrientes \(I_1,I_2,I_3\) (en amperes) cumplen: \(I_1=I_2+I_3\) (nodo), \(2I_1+3I_2=9\) (malla 1) y \(3I_2-I_3=1\) (malla 2). Encuentra las corrientes. (12 puntos)

**(b)** Halla la parábola \(y=ax^2+bx+c\) que pasa por \((0,1)\), \((1,2)\) y \((2,5)\). (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que un sistema homogéneo \(Ax=0\) siempre tiene solución, y que si \(u\) y \(v\) son soluciones, también lo son \(u+v\) y \(cu\) para \(c\in\mathbb R\). (10 puntos)

**(b)** Un estudiante afirma: «un sistema con menos ecuaciones que incógnitas siempre tiene infinitas soluciones». Evalúa la afirmación y corrígela. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Un sistema lineal es una colección finita de ecuaciones lineales en las mismas incógnitas. Una solución es una asignación de valores que satisface todas las ecuaciones a la vez.

**(b) 4 puntos.** {{Conocimiento factual}} Ninguna solución (inconsistente), exactamente una, o infinitas.

**(c) 4 puntos.** {{Conocimiento factual}} (1) Intercambiar dos renglones; (2) multiplicar un renglón por un número distinto de cero; (3) sumar a un renglón un múltiplo de otro.

**(d) 4 puntos.** {{Conocimiento factual}} Cuando el primer elemento no nulo de cada renglón no nulo es \(1\) (pivote), cada pivote está a la derecha del anterior, es el único no nulo de su columna y los renglones de ceros quedan abajo.

**(e) 4 puntos.** {{Conocimiento factual}} Es un sistema con todos los términos independientes iguales a cero, \(Ax=0\). Siempre tiene la solución trivial \(x=0\).

## Problema 2

**(a) 12 puntos.**

1. {{Comprensión}} Matriz aumentada \(\left(\begin{array}{ccc|c}1&2&-1&3\\2&1&1&6\\1&1&1&4\end{array}\right)\). (2 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\): \((0,-3,3\mid0)\); \(R_3\leftarrow R_3-R_1\): \((0,-1,2\mid1)\). (3 puntos)
3. {{Uso rutinario}} \(R_2\leftarrow-\tfrac13R_2\): \((0,1,-1\mid0)\); \(R_3\leftarrow R_3+R_2\): \((0,0,1\mid1)\). (3 puntos)
4. {{Uso rutinario}} Hacia arriba: \(R_2\leftarrow R_2+R_3\): \((0,1,0\mid1)\); \(R_1\leftarrow R_1-2R_2\): \((1,0,1\mid3)\); \(R_1\leftarrow R_1-R_3\): \((1,0,0\mid2)\). (3 puntos)
5. {{Evaluación: revisar el propio resultado}} Solución \((2,1,1)\): \(2+2-1=3\); \(4+1+1=6\); \(2+1+1=4\). (1 punto)

**(b) 8 puntos.**

1. {{Uso rutinario}} \(\left(\begin{array}{cc|c}1&1&3\\2&2&7\end{array}\right)\); \(R_2\leftarrow R_2-2R_1\) da \((0,0\mid1)\). (4 puntos)
2. {{Justificar e interpretar}} El renglón \(0=1\) es imposible: el sistema es inconsistente, no tiene solución. (4 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Comprensión}} \(R_2\leftarrow R_2-R_1\): \((0,1,2\mid1)\); \(R_3\leftarrow R_3-R_1\): \((0,2,a-1\mid b-2)\). (3 puntos)
2. {{Uso rutinario}} \(R_3\leftarrow R_3-2R_2\): \((0,0,a-5\mid b-4)\). (3 puntos)
3. {{Justificar e interpretar}} Si \(a\ne5\), hay solución única (cualquier \(b\)). (2 puntos)
4. {{Justificar e interpretar}} Si \(a=5\) y \(b\ne4\), queda \(0=b-4\ne0\): no hay solución. (2 puntos)
5. {{Justificar e interpretar}} Si \(a=5\) y \(b=4\), la última ecuación es \(0=0\) y una incógnita queda libre: hay infinitas soluciones. (2 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de lo simbólico a lo gráfico}} (i) Dos rectas con pendientes distintas (\(-1\) y \(1\)) se cortan en un solo punto: \((2,-1)\). (3 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} (ii) La segunda ecuación es el doble de la primera: las rectas coinciden, infinitos puntos. (3 puntos)
3. {{Transferencia de información: de lo simbólico a lo gráfico}} (iii) Rectas paralelas distintas: no se cortan, sin solución. (2 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Se ordena: \(I_1-I_2-I_3=0\), \(2I_1+3I_2=9\), \(3I_2-I_3=1\). (3 puntos)
2. {{Uso rutinario}} De la tercera, \(I_3=3I_2-1\). De la primera, \(I_1=I_2+I_3=4I_2-1\). (3 puntos)
3. {{Uso rutinario}} En la segunda: \(2(4I_2-1)+3I_2=9\Rightarrow11I_2=11\), así que \(I_2=1\), \(I_3=2\), \(I_1=3\). (4 puntos)
4. {{Evaluación: revisar el propio resultado}} \(3-1-2=0\); \(6+3=9\); \(3-2=1\). Corrientes: \(I_1=3\) A, \(I_2=1\) A, \(I_3=2\) A. (2 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} \(c=1\); \(a+b+1=2\); \(4a+2b+1=5\). (3 puntos)
2. {{Uso rutinario}} \(a+b=1\) y \(2a+b=2\); restando, \(a=1\), \(b=0\). (3 puntos)
3. {{Evaluación: revisar el propio resultado}} \(y=x^2+1\): \(1\), \(2\) y \(5\) en \(x=0,1,2\). (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} \(A\cdot0=0\), así que \(x=0\) es solución. (2 puntos)
2. {{Justificar e interpretar}} Si \(Au=0\) y \(Av=0\), entonces \(A(u+v)=Au+Av=0\). (4 puntos)
3. {{Justificar e interpretar}} Si \(Au=0\), entonces \(A(cu)=c\,Au=0\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: el sistema puede ser inconsistente. (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(x+y+z=1\), \(x+y+z=2\) tiene \(2\) ecuaciones y \(3\) incógnitas y no tiene solución. (3 puntos)
3. {{Justificar e interpretar}} Corrección: si el sistema es consistente y tiene menos ecuaciones que incógnitas, hay al menos una incógnita libre y por tanto infinitas soluciones. En un sistema homogéneo siempre se cumple, pues es consistente. (4 puntos)
