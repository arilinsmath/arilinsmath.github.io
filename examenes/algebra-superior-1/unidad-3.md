---
unidad: 3
titulo: Funciones y cardinalidad
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define función \(f\colon A\to B\). (4 puntos)

**(b)** Define función inyectiva, suprayectiva y biyectiva. (6 puntos)

**(c)** Define la imagen \(f(S)\) y la preimagen \(f^{-1}(T)\). (5 puntos)

**(d)** Define cuándo dos conjuntos tienen la misma cardinalidad y cuándo un conjunto es numerable. (5 puntos)

## Problema 2 (20 puntos)

Sean \(f,g\colon\mathbb R\to\mathbb R\) dadas por \(f(x)=2x+3\) y \(g(x)=x^2\).

**(a)** Calcula \(f\circ g\) y \(g\circ f\). (6 puntos)

**(b)** Calcula \(f^{-1}\). (6 puntos)

**(c)** Calcula \(f([0,2])\) y \(g^{-1}([1,4])\). (8 puntos)

## Problema 3 (20 puntos)

**(a)** Sea \(h\colon\{1,2,3,4\}\to\{a,b,c\}\) con \(h(1)=a\), \(h(2)=b\), \(h(3)=a\), \(h(4)=c\). Escribe \(h\) como conjunto de pares ordenados, dibuja su diagrama de flechas y decide si es inyectiva y si es suprayectiva. (8 puntos)

**(b)** Con la gráfica de \(g(x)=x^2\) y la prueba de la recta horizontal, decide si \(g\colon\mathbb R\to\mathbb R\) es inyectiva. ¿Qué dominio y codominio la hacen biyectiva? (6 puntos)

**(c)** Muestra que \(\mathbb N=\{0,1,2,\dots\}\) y el conjunto \(P\) de los números pares no negativos tienen la misma cardinalidad. (6 puntos)

## Problema 4 (20 puntos)

**(a)** Sean \(f,g\colon\mathbb Z\to\mathbb Z\), \(f(n)=n+1\) y \(g(n)=2n\). Decide si cada una es inyectiva, suprayectiva y biyectiva; si alguna es biyectiva, da su inversa. (10 puntos)

**(b)** Demuestra que \(\mathbb N\) y \(\mathbb Z\) tienen la misma cardinalidad, con la función \(h(n)=n/2\) si \(n\) es par y \(h(n)=-(n+1)/2\) si \(n\) es impar. (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(f\colon A\to B\) y \(g\colon B\to C\) son inyectivas, entonces \(g\circ f\) es inyectiva. (10 puntos)

**(b)** Un estudiante afirma: «si \(g\circ f\) es inyectiva, entonces \(g\) es inyectiva». Evalúa la afirmación y di qué sí se puede concluir. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una función \(f\colon A\to B\) es una regla que a cada \(a\in A\) le asigna exactamente un elemento \(f(a)\in B\).

**(b) 6 puntos.** {{Conocimiento factual}} Inyectiva: \(f(a)=f(a')\Rightarrow a=a'\). Suprayectiva: para todo \(b\in B\) existe \(a\in A\) con \(f(a)=b\). Biyectiva: inyectiva y suprayectiva.

**(c) 5 puntos.** {{Conocimiento factual}} \(f(S)=\{f(s):s\in S\}\) para \(S\subseteq A\), y \(f^{-1}(T)=\{a\in A:f(a)\in T\}\) para \(T\subseteq B\).

**(d) 5 puntos.** {{Conocimiento factual}} \(A\) y \(B\) tienen la misma cardinalidad si existe una biyección \(A\to B\). \(A\) es numerable si tiene la misma cardinalidad que \(\mathbb N\).

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} \((f\circ g)(x)=f(x^2)=2x^2+3\). (3 puntos)
2. {{Uso rutinario}} \((g\circ f)(x)=(2x+3)^2=4x^2+12x+9\). (3 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} Se despeja \(x\) en \(y=2x+3\): \(x=\frac{y-3}2\). (4 puntos)
2. {{Evaluación: revisar el propio resultado}} \(f^{-1}(x)=\frac{x-3}2\) y \(f\left(\frac{x-3}2\right)=x\). (2 puntos)

**(c) 8 puntos.**

1. {{Uso rutinario}} \(f\) es creciente: \(f([0,2])=[f(0),f(2)]=[3,7]\). (3 puntos)
2. {{Comprensión}} \(g^{-1}([1,4])=\{x:1\le x^2\le4\}\). (2 puntos)
3. {{Uso rutinario}} \(1\le x^2\le4\) equivale a \(1\le|x|\le2\): \(g^{-1}([1,4])=[-2,-1]\cup[1,2]\). (3 puntos)

## Problema 3

**(a) 8 puntos.**

1. {{Transferencia de información: de lo tabular a los pares ordenados}} \(h=\{(1,a),(2,b),(3,a),(4,c)\}\). (2 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} Diagrama: flechas \(1\to a\), \(2\to b\), \(3\to a\), \(4\to c\); a \(a\) llegan dos flechas. (2 puntos)
3. {{Justificar e interpretar}} No es inyectiva: \(h(1)=h(3)=a\) con \(1\ne3\). Sí es suprayectiva: \(a\), \(b\) y \(c\) tienen preimagen. (4 puntos)

**(b) 6 puntos.**

1. {{Transferencia de información: de la gráfica a la propiedad}} La recta horizontal \(y=4\) corta la parábola en dos puntos, \((-2,4)\) y \((2,4)\); entonces \(g\) no es inyectiva. (3 puntos)
2. {{Justificar e interpretar}} Con dominio \([0,\infty)\) cada recta horizontal \(y=c\ge0\) corta una sola vez; con codominio \([0,\infty)\) todo valor se alcanza. Así \(g\colon[0,\infty)\to[0,\infty)\) es biyectiva. (3 puntos)

**(c) 6 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} Se define \(\varphi\colon\mathbb N\to P\), \(\varphi(n)=2n\). (2 puntos)
2. {{Justificar e interpretar}} Es inyectiva: \(2n=2m\Rightarrow n=m\). Es suprayectiva: todo par no negativo \(p\) es \(\varphi(p/2)\). (4 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(f(n)=f(m)\Rightarrow n+1=m+1\Rightarrow n=m\): \(f\) es inyectiva. (2 puntos)
2. {{Aplicación en situaciones nuevas}} Dado \(m\in\mathbb Z\), \(f(m-1)=m\): \(f\) es suprayectiva, luego biyectiva, con \(f^{-1}(m)=m-1\). (3 puntos)
3. {{Aplicación en situaciones nuevas}} \(g(n)=g(m)\Rightarrow2n=2m\Rightarrow n=m\): \(g\) es inyectiva. (2 puntos)
4. {{Justificar e interpretar}} \(g\) no es suprayectiva: \(1\) no es imagen de ningún entero, pues \(2n=1\) no tiene solución entera. Por tanto no es biyectiva. (3 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} \(h\) lleva los pares \(0,2,4,\dots\) a \(0,1,2,\dots\) y los impares \(1,3,5,\dots\) a \(-1,-2,-3,\dots\). (3 puntos)
2. {{Justificar e interpretar}} Inyectiva: si \(h(n)=h(m)\) y ambos son pares, \(n/2=m/2\); si ambos son impares, \(-(n+1)/2=-(m+1)/2\); si uno es par y otro impar, \(h\) da un entero \(\ge0\) y otro \(<0\), así que no pueden coincidir. (4 puntos)
3. {{Justificar e interpretar}} Suprayectiva: si \(z\ge0\), \(h(2z)=z\); si \(z<0\), \(h(-2z-1)=-(-2z-1+1)/2=z\) y \(-2z-1\) es impar. (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se supone \((g\circ f)(a)=(g\circ f)(a')\), es decir, \(g(f(a))=g(f(a'))\). (3 puntos)
2. {{Justificar e interpretar}} Como \(g\) es inyectiva, \(f(a)=f(a')\). (3 puntos)
3. {{Justificar e interpretar}} Como \(f\) es inyectiva, \(a=a'\). Entonces \(g\circ f\) es inyectiva. (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(f\colon\{1\}\to\{1,2\}\), \(f(1)=1\), y \(g\colon\{1,2\}\to\{x\}\), \(g(1)=g(2)=x\). \(g\circ f\) es inyectiva (el dominio tiene un solo elemento) y \(g\) no lo es. (4 puntos)
3. {{Justificar e interpretar}} Lo que sí se concluye es que \(f\) es inyectiva: si \(f(a)=f(a')\), entonces \(g(f(a))=g(f(a'))\), es decir, \((g\circ f)(a)=(g\circ f)(a')\), y de \(g\circ f\) inyectiva se obtiene \(a=a'\). (4 puntos)
