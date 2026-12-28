---
unidad: 3
titulo: Espacios vectoriales
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Enuncia la definición de conjunto linealmente independiente de vectores de un espacio vectorial \(V\). (10 puntos)

**(b)** Enuncia la definición de base de \(V\) y la de dimensión de \(V\). (10 puntos)

## Problema 2 (20 puntos)

**(a)** Calcula el determinante de la matriz
\[
A=\begin{pmatrix}1&2&0\\3&-1&2\\0&4&1\end{pmatrix}.
\]
(8 puntos)

**(b)** Sean \(u=(1,2,3)\) y \(v=(0,1,-1)\). Calcula \(u\times v\) y comprueba que es ortogonal a \(u\) y a \(v\). (12 puntos)

## Problema 3 (20 puntos)

Un tetraedro tiene vértices \(O=(0,0,0)\), \(A=(1,2,0)\), \(B=(0,1,3)\) y \(C=(2,0,1)\).

**(a)** Calcula su volumen. (12 puntos)

**(b)** Calcula el área de la cara \(OAB\). (8 puntos)

## Problema 4 (20 puntos)

Supón que \(\{u,v,w\}\) es un conjunto linealmente independiente en \(\mathbb{R}^3\). Demuestra que \(\{u+v,\;v+w,\;u+w\}\) también es linealmente independiente.

## Problema 5 (20 puntos)

Dos estudiantes quieren probar que \(\mathcal{B}=\{(1,1,0),(0,1,1),(1,0,1)\}\) es una base de \(\mathbb{R}^3\).

- Ana calcula el determinante de la matriz cuyas filas son los tres vectores y obtiene un número distinto de cero.
- Beto resuelve el sistema \(c_1(1,1,0)+c_2(0,1,1)+c_3(1,0,1)=(x,y,z)\) para \(c_1,c_2,c_3\) en términos de \(x,y,z\).

**(a)** Realiza ambos procedimientos. (10 puntos)

**(b)** Evalúa los dos métodos: ¿son correctos?, ¿qué información adicional da cada uno? Argumenta cuál usarías si además necesitas escribir un vector arbitrario en esa base. (10 puntos)

<!-- RESPUESTAS -->

En cada paso se indica entre corchetes la categoría de la taxonomía MATH que se pone en juego. **Grupo A:** conocimiento factual, comprensión, uso rutinario de procedimientos. **Grupo B:** transferencia de información, aplicación en situaciones nuevas. **Grupo C:** justificar e interpretar, implicaciones, conjeturas y comparaciones, evaluación.

| Problema | Categoría predominante | Grupo | Puntos |
|---|---|---|---|
| 1 | Conocimiento factual | A | 20 |
| 2 | Uso rutinario de procedimientos | A | 20 |
| 3 | Aplicación en situaciones nuevas | B | 20 |
| 4 | Justificar e interpretar | C | 20 |
| 5 | Evaluación | C | 20 |

La categoría de un problema depende de lo practicado en clase: si un problema idéntico se resolvió en el aula, baja a uso rutinario.

## Problema 1

**(a) 10 puntos.** {{Conocimiento factual}} Un conjunto \(\{v_1,\dots,v_n\}\) es linealmente independiente si la única combinación lineal que da el vector cero es la trivial: \(c_1v_1+\dots+c_nv_n=0\) implica \(c_1=\dots=c_n=0\).

**(b) 10 puntos.**

1. {{Conocimiento factual}} Una base de \(V\) es un conjunto linealmente independiente que genera a \(V\), es decir, todo vector de \(V\) es combinación lineal de sus elementos. (5 puntos)
2. {{Conocimiento factual}} La dimensión de \(V\) es el número de elementos de una base (es el mismo para todas las bases). (5 puntos)

## Problema 2

**(a) 8 puntos.** {{Uso rutinario}} Se desarrolla por la primera fila:
\[
\det A=1\begin{vmatrix}-1&2\\4&1\end{vmatrix}-2\begin{vmatrix}3&2\\0&1\end{vmatrix}+0=1(-1-8)-2(3-0)=-9-6=-15.
\]

**(b) 12 puntos.**

1. {{Uso rutinario}} \(u\times v=(2\cdot(-1)-3\cdot1,\;3\cdot0-1\cdot(-1),\;1\cdot1-2\cdot0)=(-5,1,1)\). (6 puntos)
2. {{Comprensión}} Dos vectores son ortogonales si su producto punto es cero. \((u\times v)\cdot u=-5+2+3=0\) y \((u\times v)\cdot v=0+1-1=0\). Se cumple, como debe ser: el producto cruz es perpendicular a ambos factores. (6 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Se identifica la estrategia: el volumen del tetraedro es un sexto del volumen del paralelepípedo formado por los vectores \(OA\), \(OB\) y \(OC\), que es el valor absoluto del producto triple. (4 puntos)
2. {{Uso rutinario}} Se calcula el determinante de las filas \(A\), \(B\), \(C\):
\[
\begin{vmatrix}1&2&0\\0&1&3\\2&0&1\end{vmatrix}=1(1-0)-2(0-6)+0=1+12=13.
\]
(5 puntos)
3. {{Aplicación en situaciones nuevas}} \(V=\frac{13}{6}\approx2.17\) unidades cúbicas. (3 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} La cara \(OAB\) es la mitad de un paralelogramo, así que su área es \(\frac12\|A\times B\|\). (3 puntos)
2. {{Uso rutinario}} \(A\times B=(2\cdot3-0\cdot1,\;0\cdot0-1\cdot3,\;1\cdot1-2\cdot0)=(6,-3,1)\), con \(\|A\times B\|=\sqrt{36+9+1}=\sqrt{46}\). (3 puntos)
3. {{Uso rutinario}} Área \(=\frac{\sqrt{46}}{2}\approx3.39\) unidades cuadradas. (2 puntos)

## Problema 4

1. {{Comprensión}} Se traduce lo que hay que demostrar: si \(a(u+v)+b(v+w)+c(u+w)=0\), hay que concluir que \(a=b=c=0\). (4 puntos)
2. {{Justificar e interpretar}} Se reagrupa en la base original: \((a+c)u+(a+b)v+(b+c)w=0\). (4 puntos)
3. {{Justificar e interpretar}} Como \(\{u,v,w\}\) es linealmente independiente, los tres coeficientes son cero: \(a+c=0\), \(a+b=0\), \(b+c=0\). (4 puntos)
4. {{Justificar e interpretar}} Se restan las dos últimas ecuaciones: \((a+b)-(b+c)=a-c=0\), así que \(a=c\). Con \(a+c=0\) se obtiene \(2a=0\), luego \(a=0\), \(c=0\) y, de \(a+b=0\), \(b=0\). (6 puntos)
5. {{Justificar e interpretar}} Se concluye que la única combinación lineal nula es la trivial, por lo que \(\{u+v,\,v+w,\,u+w\}\) es linealmente independiente. \(\blacksquare\) (2 puntos)

Nota: la división entre 2 usa que en \(\mathbb{R}\), \(2\ne0\).

## Problema 5

**(a) 10 puntos.**

1. {{Uso rutinario}} Ana: el determinante de las filas \((1,1,0)\), \((0,1,1)\), \((1,0,1)\) es \(1(1\cdot1-1\cdot0)-1(0\cdot1-1\cdot1)+0=1+1=2\ne0\). (5 puntos)
2. {{Uso rutinario}} Beto: el sistema es \(c_1+c_3=x\), \(c_1+c_2=y\), \(c_2+c_3=z\). Sumando las tres ecuaciones, \(c_1+c_2+c_3=\frac{x+y+z}{2}\). Restando cada ecuación de esa suma:
\[
c_1=\frac{x+y-z}{2},\qquad c_2=\frac{y+z-x}{2},\qquad c_3=\frac{x+z-y}{2}.
\]
(5 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} Ambos métodos son correctos. Tres vectores de \(\mathbb{R}^3\) con determinante distinto de cero son linealmente independientes, y como la dimensión de \(\mathbb{R}^3\) es \(3\), forman una base. El método de Beto también prueba que \(\mathcal{B}\) es base: para cada \((x,y,z)\) existe una única solución, es decir, \(\mathcal{B}\) genera \(\mathbb{R}^3\) y es independiente (con \((x,y,z)=0\) sale \(c=0\)). (4 puntos)
2. {{Evaluación}} Comparación: el método de Ana es más corto y solo responde si es base. El de Beto es más largo, pero da además las coordenadas de cualquier vector en la base \(\mathcal{B}\). (3 puntos)
3. {{Evaluación}} Criterio: para escribir un vector arbitrario en la base, el resultado de Beto sirve de fórmula general (por ejemplo, para \((1,2,3)\) se obtiene \(c_1=0\), \(c_2=2\), \(c_3=1\), y en efecto \(0(1,1,0)+2(0,1,1)+1(1,0,1)=(1,2,3)\)); con Ana habría que resolver un sistema para cada vector. Si solo se pide verificar que es base, se prefiere el determinante por su rapidez. (3 puntos)
