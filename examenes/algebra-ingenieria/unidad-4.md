---
unidad: 4
titulo: Polinomios
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Enuncia el teorema del residuo. (7 puntos)

**(b)** Enuncia el teorema del factor. (6 puntos)

**(c)** Enuncia el teorema fundamental del álgebra. (7 puntos)

## Problema 2 (20 puntos)

**(a)** Divide \(x^4+3x^2-2x+1\) entre \(x^2+x+1\) y da el cociente y el residuo. (10 puntos)

**(b)** Usa la división sintética para dividir \(2x^3-3x^2+4x-5\) entre \(x-2\). (10 puntos)

## Problema 3 (20 puntos)

**(a)** Un polinomio real mónico de grado \(3\) tiene como raíces \(2\) y \(1+i\). Escríbelo en forma desarrollada. (10 puntos)

**(b)** Factoriza \(x^4-1\) sobre los reales y sobre los complejos. (10 puntos)

## Problema 4 (20 puntos)

De una lámina rectangular de \(10\) dm por \(16\) dm se recorta un cuadrado de lado \(x\) en cada esquina y se doblan los bordes para formar una caja sin tapa. Se quiere una caja de volumen \(144\) dm\(^3\).

**(a)** Escribe el volumen \(V(x)\) y el intervalo de valores posibles de \(x\). (6 puntos)

**(b)** Plantea la ecuación \(V(x)=144\) y encuentra todas sus raíces. (10 puntos)

**(c)** Decide qué raíces tienen sentido para el problema. (4 puntos)

## Problema 5 (20 puntos)

**(a)** Usa el teorema de las raíces racionales para demostrar que \(\sqrt[3]2\) es irracional. (8 puntos)

**(b)** Un estudiante afirma que \(x^4+x^2+1\) tiene al menos una raíz real. Evalúa la afirmación con la regla de los signos de Descartes y justifica. (12 puntos)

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

**(a) 7 puntos.** {{Conocimiento factual}} El residuo de dividir un polinomio \(f\) entre \(x-k\) es \(f(k)\).

**(b) 6 puntos.** {{Conocimiento factual}} \(x-k\) es factor de \(f\) si y solo si \(f(k)=0\).

**(c) 7 puntos.** {{Conocimiento factual}} Todo polinomio de grado \(n\ge1\) con coeficientes complejos tiene al menos una raíz en \(\mathbb C\) (y, por tanto, exactamente \(n\) raíces contando multiplicidades).

## Problema 2

**(a) 10 puntos.**

1. {{Uso rutinario}} Se divide el término principal: \(x^4\div x^2=x^2\); se resta \(x^2(x^2+x+1)\) y queda \(-x^3+2x^2-2x+1\). (4 puntos)
2. {{Uso rutinario}} \(-x^3\div x^2=-x\); se resta \(-x(x^2+x+1)\) y queda \(3x^2-x+1\). (3 puntos)
3. {{Uso rutinario}} \(3x^2\div x^2=3\); se resta \(3(x^2+x+1)\) y queda \(-4x-2\), de grado menor que \(2\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} Cociente \(x^2-x+3\), residuo \(-4x-2\). Se comprueba que \((x^2+x+1)(x^2-x+3)-4x-2=x^4+3x^2+2x+3-4x-2=x^4+3x^2-2x+1\). (1 punto)

**(b) 10 puntos.**

1. {{Comprensión}} El divisor es \(x-2\), así que \(k=2\); los coeficientes son \(2,-3,4,-5\). (3 puntos)
2. {{Uso rutinario}} Se baja el \(2\); \(-3+2\cdot2=1\); \(4+2\cdot1=6\); \(-5+2\cdot6=7\). (5 puntos)
3. {{Comprensión}} Cociente \(2x^2+x+6\) y residuo \(7\), que coincide con \(f(2)=16-12+8-5=7\) por el teorema del residuo. (2 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Implicaciones, conjeturas y comparaciones}} Como los coeficientes son reales, las raíces complejas vienen en pares conjugados: \(1-i\) también es raíz. (3 puntos)
2. {{Transferencia de información: de las raíces al polinomio}} Se escribe \(f=(x-2)\big(x-(1+i)\big)\big(x-(1-i)\big)\). (3 puntos)
3. {{Uso rutinario}} \((x-1-i)(x-1+i)=(x-1)^2+1=x^2-2x+2\), y \((x-2)(x^2-2x+2)=x^3-4x^2+6x-4\). (4 puntos)

**(b) 10 puntos.**

1. {{Uso rutinario}} Sobre \(\mathbb R\): \(x^4-1=(x^2-1)(x^2+1)=(x-1)(x+1)(x^2+1)\), y \(x^2+1\) no tiene raíces reales. (5 puntos)
2. {{Transferencia de información: de los reales a los complejos}} Sobre \(\mathbb C\), \(x^2+1=(x-i)(x+i)\), así que \(x^4-1=(x-1)(x+1)(x-i)(x+i)\). Hay cuatro raíces simples, como indica el grado. (5 puntos)

## Problema 4

**(a) 6 puntos.**

1. {{Aplicación en situaciones nuevas}} Al recortar \(x\), la base mide \(10-2x\) por \(16-2x\) y la altura es \(x\). Entonces \(V(x)=x(10-2x)(16-2x)=4x^3-52x^2+160x\). (4 puntos)
2. {{Comprensión}} Se necesita \(x>0\) y \(10-2x>0\); entonces \(0<x<5\). (2 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(4x^3-52x^2+160x=144\) equivale a \(x^3-13x^2+40x-36=0\). (2 puntos)
2. {{Aplicación en situaciones nuevas}} Por el teorema de las raíces racionales, los candidatos son los divisores de \(36\). Con \(x=2\): \(8-52+80-36=0\), así que \(2\) es raíz. (3 puntos)
3. {{Uso rutinario}} División sintética con \(k=2\): coeficientes \(1,-13,40,-36\) dan \(1,-11,18,0\). El cociente es \(x^2-11x+18=(x-2)(x-9)\). (3 puntos)
4. {{Comprensión}} Entonces \((x-2)^2(x-9)=0\): las raíces son \(x=2\) (doble) y \(x=9\). (2 puntos)

**(c) 4 puntos.** {{Justificar e interpretar}} Solo \(x=2\) está en el intervalo \((0,5)\). Con \(x=9\) las medidas \(10-2x\) y \(16-2x\) serían negativas, lo que es imposible. La caja mide \(6\) dm por \(12\) dm por \(2\) dm, y su volumen es \(144\) dm\(^3\).

## Problema 5

**(a) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} \(\sqrt[3]2\) es raíz de \(x^3-2\), que tiene coeficientes enteros. (2 puntos)
2. {{Uso rutinario}} Las posibles raíces racionales \(p/q\) cumplen que \(p\) divide a \(2\) y \(q\) divide a \(1\): \(\pm1,\pm2\). (2 puntos)
3. {{Justificar e interpretar}} Se evalúa: \(1^3-2=-1\), \((-1)^3-2=-3\), \(2^3-2=6\) y \((-2)^3-2=-10\); ninguno es cero. Como \(\sqrt[3]2\) es raíz y no es ninguno de esos números, no es racional. (4 puntos)

**(b) 12 puntos.**

1. {{Comprensión}} Se cuentan los cambios de signo de \(f(x)=x^4+x^2+1\): los signos son \(+,+,+\) y no hay ninguno, así que no hay raíces positivas. (4 puntos)
2. {{Uso rutinario}} \(f(-x)=x^4+x^2+1\) tampoco tiene cambios de signo: no hay raíces negativas. (3 puntos)
3. {{Justificar e interpretar}} Además \(f(0)=1\ne0\). Entonces \(f\) no tiene raíces reales y la afirmación del estudiante es falsa. (3 puntos)
4. {{Justificar e interpretar}} Se comprueba que las cuatro raíces son complejas: \(x^4+x^2+1=(x^2+x+1)(x^2-x+1)\) y los dos factores tienen discriminante \(-3<0\). (2 puntos)
