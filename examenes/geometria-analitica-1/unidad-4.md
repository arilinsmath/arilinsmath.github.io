---
unidad: 4
titulo: Rectas y planos
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

Sea \(L\) la recta de \(\mathbb{R}^3\) dada por \((x,y,z)=(1,2,-1)+t(2,-1,3)\), con \(t\in\mathbb{R}\).

**(a)** Indica un punto de \(L\) y un vector director de \(L\). (6 puntos)

**(b)** Decide si el punto \((5,0,5)\) pertenece a \(L\) y explica cómo lo decidiste. (8 puntos)

**(c)** Escribe las ecuaciones simétricas de \(L\). (6 puntos)

## Problema 2 (20 puntos)

Sean \(A=(1,0,0)\), \(B=(0,2,0)\) y \(C=(0,0,3)\).

**(a)** Encuentra una ecuación del plano que pasa por \(A\), \(B\) y \(C\). (12 puntos)

**(b)** Calcula la distancia del punto \(P=(1,1,1)\) a ese plano. (8 puntos)

## Problema 3 (20 puntos)

La recta \(L\) está dada como la intersección de los planos \(x+y+z=3\) y \(x-y+2z=0\).

**(a)** Encuentra un vector director de \(L\). (8 puntos)

**(b)** Escribe ecuaciones paramétricas de \(L\). (8 puntos)

**(c)** Comprueba que tu parametrización satisface las dos ecuaciones. (4 puntos)

## Problema 4 (20 puntos)

Dos drones vuelan en línea recta. El dron 1 sigue la trayectoria \(L_1\colon (x,y,z)=t(1,1,0)\). El dron 2 sigue la trayectoria \(L_2\colon (x,y,z)=(0,0,2)+s(0,1,1)\).

**(a)** Demuestra que las trayectorias no se cortan y no son paralelas. (8 puntos)

**(b)** Calcula la distancia mínima entre las dos trayectorias. (12 puntos)

## Problema 5 (20 puntos)

Sean los planos \(\pi_1\colon x+2y-z=3\) y \(\pi_2\colon 2x+4y-2z=k\), donde \(k\) es un número real.

**(a)** Determina para qué valores de \(k\) los planos tienen puntos en común. (10 puntos)

**(b)** Interpreta geométricamente cada caso y, cuando proceda, calcula la distancia entre los planos. (10 puntos)

<!-- RESPUESTAS -->

En cada paso se indica entre corchetes la categoría de la taxonomía MATH que se pone en juego. **Grupo A:** conocimiento factual, comprensión, uso rutinario de procedimientos. **Grupo B:** transferencia de información, aplicación en situaciones nuevas. **Grupo C:** justificar e interpretar, implicaciones, conjeturas y comparaciones, evaluación.

| Problema | Categoría predominante | Grupo | Puntos |
|---|---|---|---|
| 1 | Comprensión | A | 20 |
| 2 | Uso rutinario de procedimientos | A | 20 |
| 3 | Transferencia de información | B | 20 |
| 4 | Aplicación en situaciones nuevas | B | 20 |
| 5 | Justificar e interpretar | C | 20 |

La categoría de un problema depende de lo practicado en clase: si un problema idéntico se resolvió en el aula, baja a uso rutinario.

## Problema 1

**(a) 6 puntos.** {{Comprensión}} En la forma \(P_0+t\,d\), el punto \(P_0\) corresponde a \(t=0\) y \(d\) es el vector director. Un punto de \(L\) es \((1,2,-1)\) y un vector director es \((2,-1,3)\).

**(b) 8 puntos.**

1. {{Comprensión}} \((5,0,5)\) pertenece a \(L\) si existe un valor de \(t\) que cumple las tres coordenadas a la vez: \(1+2t=5\), \(2-t=0\), \(-1+3t=5\). (4 puntos)
2. {{Uso rutinario}} De la primera, \(t=2\). De la segunda, \(t=2\). De la tercera, \(t=2\). Es el mismo valor en las tres. (3 puntos)
3. {{Comprensión}} Por lo tanto el punto pertenece a \(L\) (es el punto con \(t=2\)). Si los valores de \(t\) hubieran sido distintos, no pertenecería. (1 punto)

**(c) 6 puntos.** {{Uso rutinario}} Se despeja \(t\) en cada coordenada y se iguala:
\[
\frac{x-1}{2}=\frac{y-2}{-1}=\frac{z+1}{3}.
\]

## Problema 2

**(a) 12 puntos.**

1. {{Uso rutinario}} Se forman dos vectores del plano: \(AB=(-1,2,0)\) y \(AC=(-1,0,3)\). (3 puntos)
2. {{Uso rutinario}} Un vector normal es el producto cruz:
\[
AB\times AC=\left(2\cdot3-0\cdot0,\;0\cdot(-1)-(-1)\cdot3,\;(-1)\cdot0-2\cdot(-1)\right)=(6,3,2).
\]
(5 puntos)
3. {{Uso rutinario}} La ecuación es \(6(x-1)+3y+2z=0\), es decir, \(6x+3y+2z=6\). (2 puntos)
4. {{Comprensión}} Comprobación: \(A\) da \(6\), \(B\) da \(6\) y \(C\) da \(6\). Equivale a la forma segmentaria \(\frac{x}{1}+\frac{y}{2}+\frac{z}{3}=1\). (2 puntos)

**(b) 8 puntos.**

1. {{Conocimiento factual}} La distancia de \(P=(x_0,y_0,z_0)\) al plano \(ax+by+cz+d=0\) es \(\frac{|ax_0+by_0+cz_0+d|}{\sqrt{a^2+b^2+c^2}}\). (3 puntos)
2. {{Uso rutinario}} Con \(6x+3y+2z-6=0\): \(\frac{|6+3+2-6|}{\sqrt{36+9+4}}=\frac57\). (5 puntos)

## Problema 3

**(a) 8 puntos.**

1. {{Transferencia de información: de planos a recta}} La recta está en ambos planos, así que su dirección es perpendicular a las dos normales \(n_1=(1,1,1)\) y \(n_2=(1,-1,2)\). (3 puntos)
2. {{Uso rutinario}} \(d=n_1\times n_2=(1\cdot2-1\cdot(-1),\;1\cdot1-1\cdot2,\;1\cdot(-1)-1\cdot1)=(3,-1,-2)\). (5 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información}} Se necesita un punto de \(L\): se fija \(z=0\) y se resuelve \(x+y=3\), \(x-y=0\), lo que da \(x=y=\frac32\). El punto es \(\left(\frac32,\frac32,0\right)\). (4 puntos)
2. {{Transferencia de información: de la forma implícita a la paramétrica}} \((x,y,z)=\left(\tfrac32,\tfrac32,0\right)+t(3,-1,-2)\), es decir, \(x=\frac32+3t\), \(y=\frac32-t\), \(z=-2t\). (4 puntos)

**(c) 4 puntos.** {{Uso rutinario}} Primer plano: \(\left(\frac32+3t\right)+\left(\frac32-t\right)+(-2t)=3\). Segundo plano: \(\left(\frac32+3t\right)-\left(\frac32-t\right)+2(-2t)=4t-4t=0\). Ambas se cumplen para todo \(t\).

## Problema 4

**(a) 8 puntos.**

1. {{Comprensión}} Paralelas significaría que los vectores directores son múltiplos. \(d_1=(1,1,0)\) y \(d_2=(0,1,1)\) no lo son (si \(d_2=\lambda d_1\), la primera coordenada obliga a \(\lambda=0\) y entonces la segunda sería \(0\), pero vale \(1\)). No son paralelas. (4 puntos)
2. {{Uso rutinario}} Si se cortaran, existirían \(t,s\) con \(t(1,1,0)=(0,0,2)+s(0,1,1)\). De la primera coordenada \(t=0\); de la segunda \(t=s\), así que \(s=0\); de la tercera \(0=2+s=2\), que es una contradicción. No se cortan. (4 puntos)

**(b) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Se decide la estrategia: para rectas que se cruzan, la distancia mínima es la longitud de la proyección del vector que une un punto de cada recta sobre la dirección perpendicular a ambas. (4 puntos)
2. {{Uso rutinario}} \(n=d_1\times d_2=(1\cdot1-0\cdot1,\;0\cdot0-1\cdot1,\;1\cdot1-1\cdot0)=(1,-1,1)\), con \(\|n\|=\sqrt3\). Se toma \(w=(0,0,2)-(0,0,0)=(0,0,2)\). (4 puntos)
3. {{Aplicación en situaciones nuevas}} Se calcula:
\[
d=\frac{|w\cdot n|}{\|n\|}=\frac{|0+0+2|}{\sqrt3}=\frac{2}{\sqrt3}=\frac{2\sqrt3}{3}\approx1.15.
\]
(4 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Los vectores normales son \((1,2,-1)\) y \((2,4,-2)=2(1,2,-1)\): los planos son paralelos o coincidentes. (3 puntos)
2. {{Justificar e interpretar}} Se divide la ecuación de \(\pi_2\) entre \(2\): \(x+2y-z=\frac{k}{2}\). Dos planos con el mismo lado izquierdo tienen puntos en común solo si los lados derechos coinciden, es decir, \(3=\frac{k}{2}\). (4 puntos)
3. {{Justificar e interpretar}} Respuesta: tienen puntos en común si y solo si \(k=6\). Si \(k\ne6\), la expresión \(x+2y-z\) tomaría dos valores distintos a la vez, lo que es imposible. (3 puntos)

**(b) 10 puntos.**

1. {{Justificar e interpretar}} Si \(k=6\), \(\pi_1\) y \(\pi_2\) son el mismo plano (coincidentes), por lo que tienen infinitos puntos en común. (3 puntos)
2. {{Justificar e interpretar}} Si \(k\ne6\), son planos paralelos distintos, sin puntos en común. (3 puntos)
3. {{Uso rutinario}} La distancia entre ellos es la distancia de un punto de uno al otro. Con \(x+2y-z=3\) y \(x+2y-z=\frac{k}{2}\), la distancia es:
\[
d=\frac{|3-k/2|}{\sqrt{1+4+1}}=\frac{|6-k|}{2\sqrt6}.
\]
(4 puntos)
