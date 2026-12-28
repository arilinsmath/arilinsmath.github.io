---
unidad: 2
titulo: Funciones, cardinalidad e inducción
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define función \(f\colon A\to B\) y la igualdad de dos funciones. (4 puntos)

**(b)** Define función inyectiva y suprayectiva. (4 puntos)

**(c)** ¿Cuándo una función tiene inversa? (4 puntos)

**(d)** Define cuándo dos conjuntos tienen la misma cardinalidad y qué es un conjunto numerable. (4 puntos)

**(e)** Enuncia el principio de inducción matemática. (4 puntos)

## Problema 2 (20 puntos)

Sean \(f(x)=3x-2\) y \(g(x)=x^2+1\), ambas de \(\mathbb R\) en \(\mathbb R\).

**(a)** Calcula \(f\circ g\) y \(g\circ f\). (6 puntos)

**(b)** Calcula \(f^{-1}\). (6 puntos)

**(c)** Calcula \(f([1,4])\) y \(g^{-1}([1,5])\). (8 puntos)

## Problema 3 (20 puntos)

**(a)** Sea \(h\colon\{1,2,3\}\to\{a,b,c,d\}\) con \(h(1)=a\), \(h(2)=c\), \(h(3)=d\). Escríbela como conjunto de pares, dibuja su diagrama de flechas y decide si es inyectiva y si es suprayectiva. (8 puntos)

**(b)** Con la gráfica de \(f(x)=x^3-x\) y la prueba de la recta horizontal, decide si \(f\colon\mathbb R\to\mathbb R\) es inyectiva. (6 puntos)

**(c)** Muestra que \(\mathbb N=\{0,1,2,\dots\}\) y el conjunto de los números impares positivos tienen la misma cardinalidad. (6 puntos)

## Problema 4 (20 puntos)

**(a)** Demuestra por inducción que \(1+3+5+\cdots+(2n-1)=n^2\) para todo \(n\ge1\). (10 puntos)

**(b)** Demuestra que \((0,1)\) y \((0,3)\) tienen la misma cardinalidad, con la función \(f(x)=3x\). (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(f\colon A\to B\) y \(g\colon B\to C\) son suprayectivas, entonces \(g\circ f\) es suprayectiva. (10 puntos)

**(b)** Un estudiante afirma: «si \(g\circ f\) es suprayectiva, entonces \(f\) es suprayectiva». Evalúa la afirmación y di qué sí se puede concluir. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una función \(f\colon A\to B\) asigna a cada \(a\in A\) exactamente un \(f(a)\in B\). Dos funciones son iguales si tienen el mismo dominio, el mismo codominio y \(f(x)=g(x)\) para todo \(x\).

**(b) 4 puntos.** {{Conocimiento factual}} Inyectiva: \(f(a)=f(a')\Rightarrow a=a'\). Suprayectiva: todo \(b\in B\) es \(f(a)\) para algún \(a\in A\).

**(c) 4 puntos.** {{Conocimiento factual}} Tiene inversa si y solo si es biyectiva.

**(d) 4 puntos.** {{Conocimiento factual}} Misma cardinalidad: existe una biyección entre ellos. Numerable: misma cardinalidad que \(\mathbb N\).

**(e) 4 puntos.** {{Conocimiento factual}} Si \(P(1)\) es cierta y \(P(n)\Rightarrow P(n+1)\) para todo \(n\ge1\), entonces \(P(n)\) es cierta para todo \(n\ge1\).

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} \((f\circ g)(x)=f(x^2+1)=3x^2+1\). (3 puntos)
2. {{Uso rutinario}} \((g\circ f)(x)=(3x-2)^2+1=9x^2-12x+5\). (3 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} De \(y=3x-2\) se despeja \(x=\frac{y+2}3\), así que \(f^{-1}(x)=\frac{x+2}3\). (4 puntos)
2. {{Evaluación: revisar el propio resultado}} \(f\left(\frac{x+2}3\right)=x+2-2=x\). (2 puntos)

**(c) 8 puntos.**

1. {{Uso rutinario}} \(f\) es creciente: \(f([1,4])=[f(1),f(4)]=[1,10]\). (3 puntos)
2. {{Comprensión}} \(g^{-1}([1,5])=\{x:1\le x^2+1\le5\}=\{x:0\le x^2\le4\}\). (2 puntos)
3. {{Uso rutinario}} \(x^2\le4\) equivale a \(-2\le x\le2\): \(g^{-1}([1,5])=[-2,2]\). (3 puntos)

## Problema 3

**(a) 8 puntos.**

1. {{Transferencia de información: de lo verbal a los pares ordenados}} \(h=\{(1,a),(2,c),(3,d)\}\). (2 puntos)
2. {{Transferencia de información: de lo simbólico a lo gráfico}} Diagrama: tres flechas \(1\to a\), \(2\to c\), \(3\to d\); cada elemento de llegada recibe a lo más una flecha y \(b\) no recibe ninguna. (3 puntos)
3. {{Justificar e interpretar}} Es inyectiva (no hay dos flechas al mismo punto). No es suprayectiva: \(b\) no tiene preimagen. (3 puntos)

**(b) 6 puntos.**

1. {{Transferencia de información: de la gráfica a la propiedad}} \(f(x)=x(x-1)(x+1)\) corta el eje \(x\) en \(-1\), \(0\) y \(1\). (3 puntos)
2. {{Justificar e interpretar}} La recta horizontal \(y=0\) corta la gráfica en tres puntos, así que \(f(-1)=f(0)=f(1)=0\) y \(f\) no es inyectiva. (3 puntos)

**(c) 6 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} Se define \(\varphi\colon\mathbb N\to\{1,3,5,\dots\}\), \(\varphi(n)=2n+1\). (2 puntos)
2. {{Justificar e interpretar}} Inyectiva: \(2n+1=2m+1\Rightarrow n=m\). Suprayectiva: un impar positivo \(k\) es \(\varphi\left(\frac{k-1}2\right)\). (4 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Comprensión}} Base: \(n=1\): \(1=1^2\). (2 puntos)
2. {{Comprensión}} Hipótesis: \(1+3+\cdots+(2n-1)=n^2\). (2 puntos)
3. {{Aplicación en situaciones nuevas}} Paso: \(1+\cdots+(2n-1)+(2n+1)=n^2+2n+1=(n+1)^2\). (4 puntos)
4. {{Justificar e interpretar}} Es la fórmula para \(n+1\); por inducción vale para todo \(n\ge1\). (2 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} \(f\colon(0,1)\to(0,3)\): si \(0<x<1\), entonces \(0<3x<3\), así que está bien definida. (2 puntos)
2. {{Aplicación en situaciones nuevas}} Inyectiva: \(3x=3x'\Rightarrow x=x'\). (3 puntos)
3. {{Aplicación en situaciones nuevas}} Suprayectiva: si \(y\in(0,3)\), entonces \(y/3\in(0,1)\) y \(f(y/3)=y\). (3 puntos)
4. {{Justificar e interpretar}} \(f\) es biyectiva, así que los dos intervalos tienen la misma cardinalidad (aunque uno sea «más largo»). (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sea \(c\in C\). Se busca \(a\in A\) con \(g(f(a))=c\). (2 puntos)
2. {{Justificar e interpretar}} Como \(g\) es suprayectiva, existe \(b\in B\) con \(g(b)=c\). (3 puntos)
3. {{Justificar e interpretar}} Como \(f\) es suprayectiva, existe \(a\in A\) con \(f(a)=b\). Entonces \((g\circ f)(a)=g(b)=c\). (5 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(f\colon\{1\}\to\{1,2\}\), \(f(1)=1\), y \(g\colon\{1,2\}\to\{x\}\) constante. \(g\circ f\) es suprayectiva, pero \(f\) no lo es (el \(2\) no tiene preimagen). (4 puntos)
3. {{Justificar e interpretar}} Lo que sí se concluye es que \(g\) es suprayectiva: para \(c\in C\), existe \(a\) con \(g(f(a))=c\), y \(f(a)\in B\) es una preimagen de \(c\) bajo \(g\). (4 puntos)
