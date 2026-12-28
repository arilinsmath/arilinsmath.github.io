---
unidad: 5
titulo: Polinomios
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Enuncia el algoritmo de la división para polinomios con coeficientes en un campo \(K\). (5 puntos)

**(b)** Enuncia el teorema del residuo y el teorema del factor. (5 puntos)

**(c)** Enuncia el teorema fundamental del álgebra. (5 puntos)

**(d)** Define polinomio irreducible. (5 puntos)

## Problema 2 (20 puntos)

**(a)** Divide \(x^4-3x^2+2x-1\) entre \(x^2-x+1\) y da el cociente y el residuo. (10 puntos)

**(b)** Usa la división sintética para dividir \(2x^3-5x^2+x+6\) entre \(x-2\). (10 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe el polinomio mónico real de grado \(4\) cuyas raíces son \(1\) (con multiplicidad \(2\)), \(2+i\) y \(2-i\). (10 puntos)

**(b)** Factoriza \(x^4+4\) en factores irreducibles sobre \(\mathbb R\), y después sobre \(\mathbb C\). (10 puntos)

## Problema 4 (20 puntos)

**(a)** Encuentra todas las raíces racionales de \(2x^3-3x^2-11x+6\) y factorízalo. (12 puntos)

**(b)** Halla el valor de \(k\) para que \(1\) sea raíz de multiplicidad al menos \(2\) de \(f(x)=x^3-3x+k\), usando derivadas. (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que un polinomio no nulo de grado \(n\) con coeficientes en un campo tiene a lo más \(n\) raíces en ese campo. (10 puntos)

**(b)** Un estudiante afirma: «\(x^4+1\) no tiene raíces reales, así que es irreducible sobre \(\mathbb R\)». Evalúa la afirmación. (10 puntos)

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

**(a) 5 puntos.** {{Conocimiento factual}} Si \(f,g\in K[x]\) con \(g\ne0\), existen polinomios únicos \(q,r\in K[x]\) tales que \(f=gq+r\), con \(r=0\) o \(\operatorname{gr}r<\operatorname{gr}g\).

**(b) 5 puntos.** {{Conocimiento factual}} Teorema del residuo: el residuo de dividir \(f\) entre \(x-a\) es \(f(a)\). Teorema del factor: \(x-a\) divide a \(f\) si y solo si \(f(a)=0\).

**(c) 5 puntos.** {{Conocimiento factual}} Todo polinomio no constante con coeficientes complejos tiene al menos una raíz en \(\mathbb C\).

**(d) 5 puntos.** {{Conocimiento factual}} Un polinomio no constante \(p\in K[x]\) es irreducible sobre \(K\) si no se puede escribir como producto de dos polinomios de grado menor, ambos en \(K[x]\).

## Problema 2

**(a) 10 puntos.**

1. {{Uso rutinario}} \(x^4\div x^2=x^2\); se resta \(x^2(x^2-x+1)=x^4-x^3+x^2\) y queda \(x^3-4x^2+2x-1\). (3 puntos)
2. {{Uso rutinario}} \(x^3\div x^2=x\); se resta \(x(x^2-x+1)=x^3-x^2+x\) y queda \(-3x^2+x-1\). (3 puntos)
3. {{Uso rutinario}} \(-3x^2\div x^2=-3\); se resta \(-3(x^2-x+1)\) y queda \(-2x+2\), de grado menor que \(2\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} Cociente \(x^2+x-3\) y residuo \(-2x+2\). Se comprueba que \((x^2-x+1)(x^2+x-3)=x^4-3x^2+4x-3\) y al sumar \(-2x+2\) resulta \(x^4-3x^2+2x-1\). (2 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} El divisor es \(x-2\), así que \(a=2\); los coeficientes son \(2,-5,1,6\). (3 puntos)
2. {{Uso rutinario}} Se baja el \(2\); \(-5+2\cdot2=-1\); \(1+2\cdot(-1)=-1\); \(6+2\cdot(-1)=4\). (4 puntos)
3. {{Comprensión}} Cociente \(2x^2-x-1\) y residuo \(4\), que coincide con \(f(2)=16-20+2+6=4\) por el teorema del residuo. (3 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de las raíces al polinomio}} \(f=(x-1)^2(x-(2+i))(x-(2-i))\). (3 puntos)
2. {{Uso rutinario}} \((x-2-i)(x-2+i)=(x-2)^2+1=x^2-4x+5\) y \((x-1)^2=x^2-2x+1\). (3 puntos)
3. {{Uso rutinario}} \((x^2-2x+1)(x^2-4x+5)=x^4-6x^3+14x^2-14x+5\). (3 puntos)
4. {{Evaluación: revisar el propio resultado}} Se verifica \(f(1)=1-6+14-14+5=0\). (1 punto)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} Se completa un cuadrado: \(x^4+4=(x^2+2)^2-4x^2\). (3 puntos)
2. {{Uso rutinario}} Es una diferencia de cuadrados: \((x^2+2-2x)(x^2+2+2x)=(x^2-2x+2)(x^2+2x+2)\). (3 puntos)
3. {{Justificar e interpretar}} Ambos factores tienen discriminante \(4-8=-4<0\), así que no tienen raíces reales y son irreducibles sobre \(\mathbb R\). (2 puntos)
4. {{Transferencia de información: de los reales a los complejos}} Sobre \(\mathbb C\), las raíces son \(\pm1\pm i\), y \(x^4+4=(x-1-i)(x-1+i)(x+1-i)(x+1+i)\). (2 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} Por el teorema de las raíces racionales, las raíces \(p/q\) cumplen \(p\mid6\) y \(q\mid2\): \(\pm1,\pm2,\pm3,\pm6,\pm\tfrac12,\pm\tfrac32\). (3 puntos)
2. {{Uso rutinario}} \(f(3)=54-27-33+6=0\), así que \(x-3\) es factor. (3 puntos)
3. {{Uso rutinario}} División sintética con \(3\): coeficientes \(2,-3,-11,6\) dan \(2,3,-2,0\). El cociente es \(2x^2+3x-2=(2x-1)(x+2)\). (4 puntos)
4. {{Comprensión}} Entonces \(f=(x-3)(2x-1)(x+2)\) y las raíces racionales son \(3\), \(\tfrac12\) y \(-2\). (2 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} \(1\) es raíz de multiplicidad al menos \(2\) si \(f(1)=0\) y \(f'(1)=0\). (3 puntos)
2. {{Uso rutinario}} \(f(1)=1-3+k=0\) da \(k=2\). (2 puntos)
3. {{Justificar e interpretar}} \(f'(x)=3x^2-3\) y \(f'(1)=0\), que se cumple sin importar \(k\). Con \(k=2\): \(f(x)=x^3-3x+2=(x-1)^2(x+2)\), así que \(1\) es raíz doble. (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se hace inducción sobre \(n\). Si \(n=0\), \(f\) es una constante no nula y no tiene raíces. (2 puntos)
2. {{Aplicación en situaciones nuevas}} Para \(n\ge1\), si \(f\) no tiene raíces, ya terminamos. Si \(a\) es una raíz, por el teorema del factor \(f=(x-a)g\) con \(\operatorname{gr}g=n-1\). (3 puntos)
3. {{Justificar e interpretar}} Si \(b\) es otra raíz, \(0=f(b)=(b-a)g(b)\). Como \(K\) es campo (no tiene divisores de cero) y \(b\ne a\), \(g(b)=0\). (3 puntos)
4. {{Justificar e interpretar}} Por hipótesis de inducción \(g\) tiene a lo más \(n-1\) raíces; entonces \(f\) tiene a lo más \(1+(n-1)=n\). (2 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. Que no tenga raíces reales basta para que un polinomio de grado \(2\) o \(3\) sea irreducible, pero no para grado \(4\): puede factorizarse en dos cuadráticas sin tener factores lineales. (4 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} \(x^4+1=(x^2+1)^2-2x^2=(x^2+\sqrt2x+1)(x^2-\sqrt2x+1)\), con coeficientes reales. (4 puntos)
3. {{Justificar e interpretar}} Cada factor es irreducible sobre \(\mathbb R\) (discriminante \(2-4<0\)); por el teorema fundamental del álgebra, los irreducibles sobre \(\mathbb R\) tienen grado \(1\) o \(2\), de modo que ningún polinomio de grado \(\ge3\) lo es. (2 puntos)
