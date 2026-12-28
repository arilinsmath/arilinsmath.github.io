---
unidad: 7
titulo: Polinomios
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define polinomio con coeficientes en un campo y su grado. (4 puntos)

**(b)** Enuncia el algoritmo de la división para polinomios. (4 puntos)

**(c)** Enuncia el teorema del residuo y el teorema del factor. (4 puntos)

**(d)** ¿Cuántas raíces puede tener un polinomio no nulo de grado \(n\)? (4 puntos)

**(e)** Define raíz de multiplicidad \(m\). (4 puntos)

## Problema 2 (20 puntos)

**(a)** Divide \(2x^3-3x^2+x-5\) entre \(x-2\) con división sintética y da cociente y residuo. (6 puntos)

**(b)** Divide \(x^4+x^2+1\) entre \(x^2+x+1\). (6 puntos)

**(c)** Comprueba que \(1\), \(2\) y \(3\) son raíces de \(x^3-6x^2+11x-6\) y factoriza el polinomio. (8 puntos)

## Problema 3 (20 puntos)

**(a)** Un polinomio \(p\) de grado \(\le2\) cumple \(p(0)=1\), \(p(1)=3\) y \(p(2)=7\). Encuéntralo. (10 puntos)

**(b)** La gráfica de un polinomio cúbico \(p\) cruza el eje \(x\) en \(x=-1\), toca el eje sin cruzarlo en \(x=2\) y corta el eje \(y\) en \(8\). Encuentra \(p\). (10 puntos)

## Problema 4 (20 puntos)

**(a)** Halla \(k\) para que \(x+2\) divida a \(x^3+kx^2-x-6\) y factoriza completamente el polinomio resultante sobre \(\mathbb R\). (10 puntos)

**(b)** La posición de una partícula es \(s(t)=t^3-t^2-4t+4\) (en metros, \(t\ge0\) en segundos). ¿En qué instantes pasa por el origen? (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(p(a)=0\), \(p(b)=0\) y \(a\ne b\), entonces \((x-a)(x-b)\) divide a \(p\). (10 puntos)

**(b)** Un estudiante afirma: «si \(p(a)=0\), entonces \((x-a)^2\) divide a \(p\)». Evalúa la afirmación y di qué condición adicional la hace verdadera. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Un polinomio es \(p(x)=a_nx^n+\cdots+a_1x+a_0\) con coeficientes \(a_i\) en un campo (\(\mathbb Q,\mathbb R,\mathbb C\)). Su grado es el mayor \(n\) con \(a_n\ne0\).

**(b) 4 puntos.** {{Conocimiento factual}} Para \(p\) y \(d\ne0\) existen únicos \(q\) y \(r\) con \(p=dq+r\) y \(r=0\) o \(\operatorname{gr}r<\operatorname{gr}d\).

**(c) 4 puntos.** {{Conocimiento factual}} Residuo: el residuo de dividir \(p\) entre \(x-a\) es \(p(a)\). Factor: \(x-a\) divide a \(p\) si y solo si \(p(a)=0\).

**(d) 4 puntos.** {{Conocimiento factual}} A lo más \(n\) raíces.

**(e) 4 puntos.** {{Conocimiento factual}} \(a\) es raíz de multiplicidad \(m\) si \((x-a)^m\) divide a \(p\) pero \((x-a)^{m+1}\) no.

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} Coeficientes \(2,-3,1,-5\) y \(a=2\): se baja \(2\); \(2\cdot2=4\), \(-3+4=1\); \(1\cdot2=2\), \(1+2=3\); \(3\cdot2=6\), \(-5+6=1\). (4 puntos)
2. {{Evaluación: revisar el propio resultado}} Cociente \(2x^2+x+3\), residuo \(1\), y \(p(2)=16-12+2-5=1\), como indica el teorema del residuo. (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(x^4\div x^2=x^2\); \(x^2(x^2+x+1)=x^4+x^3+x^2\); queda \(-x^3+1\). (2 puntos)
2. {{Uso rutinario}} \(-x^3\div x^2=-x\); \(-x(x^2+x+1)=-x^3-x^2-x\); queda \(x^2+x+1\). (2 puntos)
3. {{Uso rutinario}} El siguiente término es \(1\) y el residuo es \(0\): cociente \(x^2-x+1\). (2 puntos)

**(c) 8 puntos.**

1. {{Uso rutinario}} \(p(1)=1-6+11-6=0\); \(p(2)=8-24+22-6=0\); \(p(3)=27-54+33-6=0\). (3 puntos)
2. {{Comprensión}} Por el teorema del factor, \((x-1)\), \((x-2)\) y \((x-3)\) dividen a \(p\). (2 puntos)
3. {{Justificar e interpretar}} Como \(p\) es de grado \(3\) y mónico, \(p=(x-1)(x-2)(x-3)\). (3 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de lo tabular a lo simbólico}} Se escribe \(p(x)=ax^2+bx+c\); \(p(0)=1\) da \(c=1\). (3 puntos)
2. {{Transferencia de información: de lo tabular a lo simbólico}} \(p(1)=3\): \(a+b=2\). \(p(2)=7\): \(4a+2b=6\), es decir, \(2a+b=3\). (3 puntos)
3. {{Uso rutinario}} Al restar, \(a=1\) y \(b=1\): \(p(x)=x^2+x+1\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} \(p(0)=1\), \(p(1)=3\), \(p(2)=7\). (2 puntos)

**(b) 10 puntos.**

1. {{Transferencia de información: de lo gráfico a lo simbólico}} Cruce simple en \(-1\): factor \((x+1)\). Toque sin cruce en \(2\): raíz de multiplicidad par, factor \((x-2)^2\). Como el grado es \(3\), \(p(x)=c(x+1)(x-2)^2\). (4 puntos)
2. {{Transferencia de información: de lo gráfico a lo simbólico}} \(p(0)=c\cdot1\cdot4=8\), así que \(c=2\). (3 puntos)
3. {{Uso rutinario}} \(p(x)=2(x+1)(x^2-4x+4)=2x^3-6x^2+8\). (3 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} Por el teorema del factor, \(p(-2)=0\): \(-8+4k+2-6=4k-12=0\), así que \(k=3\). (4 puntos)
2. {{Aplicación en situaciones nuevas}} División sintética de \(x^3+3x^2-x-6\) entre \(x+2\) (con \(-2\)): \(1\); \(3-2=1\); \(-1-2=-3\); \(-6+6=0\). Cociente \(x^2+x-3\). (3 puntos)
3. {{Justificar e interpretar}} \(x^2+x-3\) tiene discriminante \(13>0\) y raíces \(\frac{-1\pm\sqrt{13}}2\): \(p=(x+2)\left(x-\frac{-1+\sqrt{13}}2\right)\left(x-\frac{-1-\sqrt{13}}2\right)\). (3 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} Pasa por el origen cuando \(s(t)=0\). (2 puntos)
2. {{Uso rutinario}} Se agrupa: \(t^2(t-1)-4(t-1)=(t-1)(t^2-4)=(t-1)(t-2)(t+2)\). (4 puntos)
3. {{Justificar e interpretar}} Las raíces son \(1\), \(2\) y \(-2\); como \(t\ge0\), se descarta \(-2\). (2 puntos)
4. {{Justificar e interpretar}} Pasa por el origen en \(t=1\) s y en \(t=2\) s. (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Por el teorema del factor, \(p=(x-a)q\) para algún polinomio \(q\). (3 puntos)
2. {{Justificar e interpretar}} Evaluando en \(b\): \(0=p(b)=(b-a)q(b)\). Como \(b-a\ne0\) en un campo, \(q(b)=0\). (4 puntos)
3. {{Justificar e interpretar}} Por el teorema del factor, \(q=(x-b)r\). Entonces \(p=(x-a)(x-b)r\). (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: tener una raíz no implica que sea doble. (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(p(x)=x^2-1\) y \(a=1\). \(p(1)=0\), pero \(p=(x-1)(x+1)\) y \((x-1)^2\) no divide a \(p\), porque \(x+1\) no es múltiplo de \(x-1\). (4 puntos)
3. {{Justificar e interpretar}} Si \(p=(x-a)q\), entonces \((x-a)^2\) divide a \(p\) si y solo si además \(q(a)=0\), por el teorema del factor aplicado a \(q\). (3 puntos)
