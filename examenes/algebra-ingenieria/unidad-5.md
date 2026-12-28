---
unidad: 5
titulo: Sistemas de ecuaciones lineales
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Nombra los tres casos posibles para el conjunto de soluciones de un sistema de ecuaciones lineales y di cómo se llama el sistema en cada caso. (10 puntos)

**(b)** Enuncia las tres operaciones elementales por renglón. (10 puntos)

## Problema 2 (20 puntos)

Resuelve con la eliminación de Gauss el sistema
\[
\begin{cases}x+2y+3z=14\\2x-y+z=3\\3x+y-2z=-1.\end{cases}
\]

## Problema 3 (20 puntos)

**(a)** Escribe la matriz aumentada del sistema \(x-y+2z=1,\ 2x-2y+5z=4\), redúcela y escribe su conjunto solución. (10 puntos)

**(b)** Describe geométricamente el sistema \(x+y=2,\ 2x+2y=5\) y di cuántas soluciones tiene. (10 puntos)

## Problema 4 (20 puntos)

**(a)** Un circuito tiene una fuente de \(10\) V conectada a una resistencia de \(1\ \Omega\) en serie con dos ramas en paralelo, de \(2\ \Omega\) y \(1\ \Omega\). Sean \(I_1\) la corriente total e \(I_2\), \(I_3\) las corrientes de las ramas de \(2\ \Omega\) y \(1\ \Omega\). Plantea con las leyes de Kirchhoff un sistema para \(I_1,I_2,I_3\) y resuélvelo. (12 puntos)

**(b)** Balancea la reacción \(a\,\mathrm{Al}+b\,\mathrm{HCl}\to c\,\mathrm{AlCl_3}+d\,\mathrm{H_2}\) con coeficientes enteros mínimos. (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si un sistema lineal tiene dos soluciones distintas, entonces tiene una infinidad de soluciones. (10 puntos)

**(b)** Un estudiante afirma que un sistema homogéneo de \(2\) ecuaciones con \(3\) incógnitas solo tiene la solución trivial. Evalúa la afirmación y justifica con un ejemplo. (10 puntos)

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

**(a) 10 puntos.**

- {{Conocimiento factual}} Sin solución: el sistema es inconsistente. (3 puntos)
- {{Conocimiento factual}} Una única solución: es consistente independiente. (3 puntos)
- {{Conocimiento factual}} Infinitas soluciones: es consistente dependiente. (4 puntos)

**(b) 10 puntos.** {{Conocimiento factual}} (1) Intercambiar dos renglones. (2) Multiplicar un renglón por un número distinto de cero. (3) Sumar a un renglón un múltiplo de otro.

## Problema 2

1. {{Comprensión}} Se forma la matriz aumentada y se elige el pivote \(1\) del primer renglón. (3 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\) da \(-5y-5z=-25\), es decir, \(y+z=5\). \(R_3\leftarrow R_3-3R_1\) da \(-5y-11z=-43\). (6 puntos)
3. {{Uso rutinario}} Se elimina \(y\) de la tercera ecuación: \(R_3\leftarrow R_3+5(y+z=5)\) da \(-6z=-18\), así que \(z=3\). (5 puntos)
4. {{Uso rutinario}} Sustitución hacia atrás: \(y=5-3=2\) y \(x=14-2(2)-3(3)=1\). (3 puntos)
5. {{Evaluación: revisar el propio resultado}} Se verifica \((1,2,3)\) en las tres ecuaciones: \(1+4+9=14\), \(2-2+3=3\), \(3+2-6=-1\). Se cumplen. (3 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de las ecuaciones a la matriz aumentada}} \(\left(\begin{array}{ccc|c}1&-1&2&1\\2&-2&5&4\end{array}\right)\). (3 puntos)
2. {{Uso rutinario}} \(R_2\leftarrow R_2-2R_1\) da \(\left(\begin{array}{ccc|c}1&-1&2&1\\0&0&1&2\end{array}\right)\). (3 puntos)
3. {{Comprensión}} Entonces \(z=2\) y \(x-y=1-4=-3\). La incógnita \(y\) es libre. (2 puntos)
4. {{Transferencia de información: de la matriz al conjunto solución}} Con \(y=t\): \(\{(t-3,\,t,\,2):t\in\mathbb R\}\). Hay infinitas soluciones, el sistema es consistente dependiente. (2 puntos)

**(b) 10 puntos.**

1. {{Transferencia de información: de lo simbólico a lo geométrico}} Cada ecuación es una recta del plano. La primera tiene pendiente \(-1\) y la segunda también, porque equivale a \(x+y=\tfrac52\). (5 puntos)
2. {{Justificar e interpretar}} Las rectas son paralelas y distintas (\(2\ne\tfrac52\)), por lo que no se cortan: el sistema no tiene solución. Al eliminar, \(R_2\leftarrow R_2-2R_1\) da \(0=1\). (5 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Ley de nodos: \(I_1=I_2+I_3\). (2 puntos)
2. {{Aplicación en situaciones nuevas}} Malla de la fuente con la rama de \(2\ \Omega\): \(1\cdot I_1+2I_2=10\). (3 puntos)
3. {{Aplicación en situaciones nuevas}} Malla entre las dos ramas: \(2I_2-1\cdot I_3=0\). (3 puntos)
4. {{Uso rutinario}} De la tercera, \(I_3=2I_2\); de la primera, \(I_1=3I_2\); en la segunda, \(3I_2+2I_2=10\), así que \(I_2=2\) A, \(I_3=4\) A e \(I_1=6\) A. (3 puntos)
5. {{Evaluación: revisar el propio resultado}} Se verifica: \(6=2+4\) y \(6+2(2)=10\). (1 punto)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas: plantear el sistema}} Se iguala cada elemento: Al, \(a=c\); H, \(b=2d\); Cl, \(b=3c\). (4 puntos)
2. {{Uso rutinario}} Con \(c=2\): \(a=2\), \(b=6\) y \(d=3\). Son los menores enteros, porque con \(c=1\) saldría \(d=\tfrac32\). (3 puntos)
3. {{Evaluación: revisar el propio resultado}} \(2\,\mathrm{Al}+6\,\mathrm{HCl}\to2\,\mathrm{AlCl_3}+3\,\mathrm{H_2}\) tiene \(2\) Al, \(6\) H y \(6\) Cl a cada lado. (1 punto)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sean \(s\) y \(t\) dos soluciones distintas; cada ecuación es \(a\cdot x=b\). (2 puntos)
2. {{Justificar e interpretar}} Para cualquier número \(\lambda\), el punto \(u=\lambda s+(1-\lambda)t\) cumple \(a\cdot u=\lambda(a\cdot s)+(1-\lambda)(a\cdot t)=\lambda b+(1-\lambda)b=b\). Entonces \(u\) también es solución. (5 puntos)
3. {{Implicaciones, conjeturas y comparaciones}} Valores distintos de \(\lambda\) dan puntos distintos, porque \(u=t+\lambda(s-t)\) y \(s\ne t\). Por tanto, hay infinitas soluciones: un sistema lineal tiene cero, una o infinitas. (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: un sistema homogéneo con más incógnitas que ecuaciones siempre tiene soluciones no triviales. (3 puntos)
2. {{Justificar e interpretar}} En la forma escalonada hay a lo sumo \(2\) pivotes y \(3\) columnas, así que alguna incógnita queda libre y se le puede asignar un valor distinto de cero. (4 puntos)
3. {{Justificar e interpretar}} Ejemplo: \(x+y+z=0,\ x-y+z=0\). Al restar, \(2y=0\), así que \(y=0\) y \(x=-z\). Las soluciones son \((-t,0,t)\), con \(t\) libre; para \(t=1\) se tiene la solución no trivial \((-1,0,1)\). (3 puntos)
