---
unidad: 4
titulo: Inducción y combinatoria
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Enuncia el principio de inducción matemática. (4 puntos)

**(b)** Escribe las fórmulas de \(P(n,r)\) y de \(\binom nr\). (4 puntos)

**(c)** ¿Cuántas ordenaciones con repetición de longitud \(r\) hay con \(n\) símbolos? (4 puntos)

**(d)** Enuncia el teorema del binomio. (4 puntos)

**(e)** Enuncia la identidad de Pascal. (4 puntos)

## Problema 2 (20 puntos)

**(a)** Demuestra por inducción que \(1+2+\cdots+n=\dfrac{n(n+1)}2\) para todo \(n\ge1\). (10 puntos)

**(b)** Calcula \(5!\), \(P(8,3)\) y \(\binom83\). (6 puntos)

**(c)** Calcula el coeficiente de \(x^3\) en \((1+x)^6\). (4 puntos)

## Problema 3 (20 puntos)

**(a)** De \(10\) estudiantes: (i) ¿de cuántas formas se elige un comité de \(3\)? (ii) ¿de cuántas formas se eligen presidente, secretario y tesorero? Explica por qué los resultados difieren. (10 puntos)

**(b)** Escribe las filas \(0\) a \(5\) del triángulo de Pascal, lee \(\binom52\) y desarrolla \((a+b)^4\). (10 puntos)

## Problema 4 (20 puntos)

**(a)** Una placa tiene \(3\) letras (de \(26\)) seguidas de \(2\) dígitos. ¿Cuántas placas distintas hay si se permiten repeticiones? (6 puntos)

**(b)** Demuestra por inducción que \(\sum_{k=1}^{n}k\cdot k!=(n+1)!-1\) para todo \(n\ge1\). (14 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra algebraicamente que \(\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}\) para \(1\le k\le n-1\). (10 puntos)

**(b)** Considera esta «demostración» de que en cualquier conjunto de \(n\) caballos todos tienen el mismo color. Base: \(n=1\), trivial. Paso: se supone cierto para \(n\) caballos; en un conjunto de \(n+1\) caballos, quitar uno deja \(n\) del mismo color; quitar otro también; como los dos grupos comparten caballos, los \(n+1\) son del mismo color. Evalúa la demostración. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Si \(P(1)\) es cierta y \(P(n)\Rightarrow P(n+1)\) para todo \(n\ge1\), entonces \(P(n)\) es cierta para todo \(n\in\mathbb N\).

**(b) 4 puntos.** {{Conocimiento factual}} \(P(n,r)=\dfrac{n!}{(n-r)!}\) y \(\dbinom nr=\dfrac{n!}{r!(n-r)!}\).

**(c) 4 puntos.** {{Conocimiento factual}} \(n^r\).

**(d) 4 puntos.** {{Conocimiento factual}} \((a+b)^n=\sum_{k=0}^{n}\binom nk a^{n-k}b^k\).

**(e) 4 puntos.** {{Conocimiento factual}} \(\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}\) para \(1\le k\le n-1\).

## Problema 2

**(a) 10 puntos.**

1. {{Comprensión}} Caso base: para \(n=1\), \(1=\tfrac{1\cdot2}2\). (2 puntos)
2. {{Comprensión}} Hipótesis de inducción: \(1+\cdots+n=\tfrac{n(n+1)}2\). (2 puntos)
3. {{Uso rutinario}} Paso: \(1+\cdots+n+(n+1)=\tfrac{n(n+1)}2+(n+1)=\tfrac{(n+1)(n+2)}2\). (4 puntos)
4. {{Justificar e interpretar}} Esta es la fórmula para \(n+1\); por el principio de inducción vale para todo \(n\ge1\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(5!=120\). (2 puntos)
2. {{Uso rutinario}} \(P(8,3)=8\cdot7\cdot6=336\). (2 puntos)
3. {{Uso rutinario}} \(\binom83=\tfrac{8\cdot7\cdot6}{3\cdot2\cdot1}=56\). (2 puntos)

**(c) 4 puntos.** {{Comprensión}} Por el teorema del binomio, el coeficiente de \(x^3\) en \((1+x)^6\) es \(\binom63=20\).

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} Un comité no distingue orden: son combinaciones, \(\binom{10}3=\tfrac{10\cdot9\cdot8}6=120\). (4 puntos)
2. {{Transferencia de información: de lo verbal a lo simbólico}} Los cargos sí distinguen orden: son ordenaciones, \(P(10,3)=10\cdot9\cdot8=720\). (4 puntos)
3. {{Justificar e interpretar}} Difieren por el factor \(3!=6\): cada comité de \(3\) personas se puede asignar a los cargos de \(6\) maneras (\(720=6\cdot120\)). (2 puntos)

**(b) 10 puntos.**

1. {{Transferencia de información: de lo simbólico a lo tabular}} Filas: \(1\); \(1,1\); \(1,2,1\); \(1,3,3,1\); \(1,4,6,4,1\); \(1,5,10,10,5,1\). Cada número es la suma de los dos de arriba. (4 puntos)
2. {{Uso rutinario}} \(\binom52\) es el tercer número de la fila \(5\): \(10\). (2 puntos)
3. {{Transferencia de información: de la fila a la expansión}} Con la fila \(4\): \((a+b)^4=a^4+4a^3b+6a^2b^2+4ab^3+b^4\). (4 puntos)

## Problema 4

**(a) 6 puntos.**

1. {{Aplicación en situaciones nuevas}} Son \(5\) posiciones independientes: cada letra tiene \(26\) opciones y cada dígito, \(10\). (3 puntos)
2. {{Uso rutinario}} \(26^3\cdot10^2=17\,576\cdot100=1\,757\,600\) placas. (3 puntos)

**(b) 14 puntos.**

1. {{Comprensión}} Caso base: \(n=1\): \(1\cdot1!=1\) y \((1+1)!-1=1\). (3 puntos)
2. {{Comprensión}} Hipótesis: \(\sum_{k=1}^{n}k\cdot k!=(n+1)!-1\). (2 puntos)
3. {{Aplicación en situaciones nuevas}} Paso: \(\sum_{k=1}^{n+1}k\cdot k!=(n+1)!-1+(n+1)(n+1)!\). (4 puntos)
4. {{Justificar e interpretar}} \((n+1)!\,[1+(n+1)]-1=(n+1)!(n+2)-1=(n+2)!-1\), que es la fórmula para \(n+1\). Por inducción, vale para todo \(n\ge1\). (5 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se escribe el lado derecho con factoriales: \(\tfrac{(n-1)!}{(k-1)!(n-k)!}+\tfrac{(n-1)!}{k!(n-1-k)!}\). (3 puntos)
2. {{Uso rutinario}} Denominador común \(k!(n-k)!\): el primer sumando queda \(\tfrac{k(n-1)!}{k!(n-k)!}\) y el segundo \(\tfrac{(n-k)(n-1)!}{k!(n-k)!}\). (4 puntos)
3. {{Justificar e interpretar}} Su suma es \(\tfrac{(n-1)!\,[k+(n-k)]}{k!(n-k)!}=\tfrac{n!}{k!(n-k)!}=\binom nk\). (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La conclusión es absurda, así que hay un error en el argumento. El caso base y la estructura del paso inductivo están bien planteados; el fallo está en el paso. (3 puntos)
2. {{Justificar e interpretar}} El paso supone que los dos grupos de \(n\) caballos comparten algún caballo. Para \(n+1\ge3\) sí comparten (\(n-1\ge1\)), pero para \(n=1\) (de \(1\) a \(2\) caballos) cada grupo tiene un solo caballo y no comparten ninguno. (4 puntos)
3. {{Implicaciones, conjeturas y comparaciones}} Así \(P(1)\Rightarrow P(2)\) es falsa, y la cadena de implicaciones no arranca. Una inducción exige que el paso \(P(n)\Rightarrow P(n+1)\) valga para *todo* \(n\) desde la base, incluido el primero. (3 puntos)
