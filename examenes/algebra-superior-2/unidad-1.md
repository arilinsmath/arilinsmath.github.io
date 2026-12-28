---
unidad: 1
titulo: Números enteros
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define qué es un dominio entero. (6 puntos)

**(b)** Enuncia el principio de inducción matemática. (7 puntos)

**(c)** Enuncia el principio del buen orden para \(\mathbb N\). (7 puntos)

## Problema 2 (20 puntos)

**(a)** Demuestra por inducción que \(1^2+2^2+\cdots+n^2=\dfrac{n(n+1)(2n+1)}6\) para todo \(n\ge1\). (14 puntos)

**(b)** Evalúa la suma para \(n=10\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe con cuantificadores: «\(\mathbb Z\) es un dominio entero» y «todo subconjunto no vacío de \(\mathbb N\) tiene un mínimo». (8 puntos)

**(b)** Resuelve en \(\mathbb Z\) la ecuación \(x^2-x-6=0\) e indica qué propiedad de \(\mathbb Z\) usas para concluir. (6 puntos)

**(c)** En \(\mathbb Z_6\) (los enteros módulo \(6\)) se tiene \(2\cdot3=0\). ¿Qué dice esto sobre \(\mathbb Z_6\) como dominio entero? (6 puntos)

## Problema 4 (20 puntos)

**(a)** Demuestra que \(2^n>n^2\) para todo entero \(n\ge5\). (12 puntos)

**(b)** Usa el principio del buen orden para demostrar que no existe ningún entero \(x\) con \(0<x<1\). (8 puntos)

## Problema 5 (20 puntos)

**(a)** Un estudiante observa que \(n^2+n+41\) es primo para \(n=0,1,2,3,4,5\) y concluye que es primo para todo \(n\ge0\). Evalúa su razonamiento. (10 puntos)

**(b)** Demuestra que un entero \(u\) es una unidad de \(\mathbb Z\) (existe \(v\in\mathbb Z\) con \(uv=1\)) si y solo si \(u=1\) o \(u=-1\). (10 puntos)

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

**(a) 6 puntos.** {{Conocimiento factual}} Un dominio entero es un anillo conmutativo con unidad \(1\ne0\) sin divisores de cero: si \(ab=0\), entonces \(a=0\) o \(b=0\).

**(b) 7 puntos.** {{Conocimiento factual}} Si \(P(n)\) es una afirmación sobre los naturales, \(P(1)\) es cierta y para todo \(n\) se cumple \(P(n)\Rightarrow P(n+1)\), entonces \(P(n)\) es cierta para todo \(n\in\mathbb N\).

**(c) 7 puntos.** {{Conocimiento factual}} Todo subconjunto no vacío de \(\mathbb N\) tiene un elemento mínimo.

## Problema 2

**(a) 14 puntos.**

1. {{Comprensión}} Caso base: para \(n=1\), el lado izquierdo es \(1\) y el derecho es \(\tfrac{1\cdot2\cdot3}6=1\). (3 puntos)
2. {{Comprensión}} Hipótesis de inducción: \(\sum_{k=1}^{n}k^2=\tfrac{n(n+1)(2n+1)}6\). (2 puntos)
3. {{Uso rutinario}} Paso inductivo: \(\sum_{k=1}^{n+1}k^2=\tfrac{n(n+1)(2n+1)}6+(n+1)^2=\tfrac{(n+1)\left[n(2n+1)+6(n+1)\right]}6=\tfrac{(n+1)(2n^2+7n+6)}6\). (6 puntos)
4. {{Uso rutinario}} Como \(2n^2+7n+6=(n+2)(2n+3)\), se obtiene \(\tfrac{(n+1)(n+2)(2n+3)}6\), que es la fórmula para \(n+1\). Por el principio de inducción, es válida para todo \(n\ge1\). (3 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(\tfrac{10\cdot11\cdot21}6=\tfrac{2310}6=385\). (4 puntos)
2. {{Evaluación: revisar el propio resultado}} Se verifica sumando: \(1+4+9+16+25+36+49+64+81+100=385\). (2 puntos)

## Problema 3

**(a) 8 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} \(\forall a,b\in\mathbb Z\ (ab=0\Rightarrow a=0\ \lor\ b=0)\), junto con que \(\mathbb Z\) es un anillo conmutativo con \(1\ne0\). (4 puntos)
2. {{Transferencia de información: de lo verbal a lo simbólico}} \(\forall S\subseteq\mathbb N\ (S\ne\varnothing\Rightarrow\exists m\in S\ \forall s\in S\ (m\le s))\). (4 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} Se factoriza: \((x-3)(x+2)=0\). (2 puntos)
2. {{Comprensión}} Como \(\mathbb Z\) es dominio entero, el producto es cero solo si algún factor es cero: \(x=3\) o \(x=-2\). (4 puntos)

**(c) 6 puntos.**

1. {{Transferencia de información: de \(\mathbb Z\) a \(\mathbb Z_6\)}} \(2\) y \(3\) son distintos de cero en \(\mathbb Z_6\), pero su producto es \(0\): son divisores de cero. (3 puntos)
2. {{Justificar e interpretar}} Por lo tanto, \(\mathbb Z_6\) no es un dominio entero. La propiedad que usamos en (b) no se puede usar ahí: la ecuación \((x-3)(x+2)=0\) tendría más soluciones. (3 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Se adapta la inducción para empezar en \(5\). Caso base: \(2^5=32>25=5^2\). (3 puntos)
2. {{Comprensión}} Hipótesis: para algún \(n\ge5\), \(2^n>n^2\). (2 puntos)
3. {{Aplicación en situaciones nuevas}} Paso: \(2^{n+1}=2\cdot2^n>2n^2\). (3 puntos)
4. {{Justificar e interpretar}} Falta ver que \(2n^2\ge(n+1)^2\), es decir, \(n^2\ge2n+1\). Para \(n\ge5\): \(n^2=n\cdot n\ge5n=2n+3n\ge2n+15>2n+1\). Entonces \(2^{n+1}>(n+1)^2\). (4 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} Se supone, por contradicción, que \(S=\{x\in\mathbb Z:0<x<1\}\) no es vacío. Como \(S\subseteq\mathbb N\), por el buen orden tiene un mínimo \(m\). (3 puntos)
2. {{Justificar e interpretar}} Como \(0<m<1\), al multiplicar por \(m>0\) se tiene \(0<m^2<m\), y \(m^2\) es entero. Entonces \(m^2\in S\) y \(m^2<m\), lo que contradice que \(m\) sea el mínimo. Por tanto, \(S=\varnothing\). (5 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Evaluación}} El razonamiento es incorrecto: verificar algunos casos no demuestra una afirmación para todos los naturales; sirve para formular una conjetura, no para probarla. (4 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Para refutarla basta un contraejemplo. Con \(n=40\): \(40^2+40+41=1681=41^2\), que no es primo. (4 puntos)
3. {{Justificar e interpretar}} De hecho, para \(n=41\) el valor \(41(41+1+1)\) también es compuesto. Una prueba por inducción requeriría un paso \(P(n)\Rightarrow P(n+1)\) válido, y aquí no existe. (2 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} Si \(u=\pm1\), entonces \(u\cdot u=1\), así que \(u\) es unidad. (2 puntos)
2. {{Aplicación en situaciones nuevas}} Recíprocamente, si \(uv=1\), entonces \(u\ne0\) y \(v\ne0\), así que \(|u|\ge1\) y \(|v|\ge1\). (3 puntos)
3. {{Justificar e interpretar}} Entonces \(1=|u||v|\ge|u|\cdot1\), de donde \(|u|\le1\). Junto con \(|u|\ge1\) se tiene \(|u|=1\), es decir, \(u=1\) o \(u=-1\). (5 puntos)
