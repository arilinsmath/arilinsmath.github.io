---
unidad: 3
titulo: Congruencias
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define \(a\equiv b\pmod n\). (4 puntos)

**(b)** Enuncia el teorema de Euler. (5 puntos)

**(c)** Enuncia el pequeño teorema de Fermat. (5 puntos)

**(d)** ¿Cuándo tiene solución la congruencia \(ax\equiv b\pmod n\)? (6 puntos)

## Problema 2 (20 puntos)

**(a)** Resuelve \(7x\equiv3\pmod{11}\). (8 puntos)

**(b)** Calcula \(3^{100}\bmod7\). (7 puntos)

**(c)** Calcula \(2^{10}\bmod11\). (5 puntos)

## Problema 3 (20 puntos)

**(a)** Encuentra todos los enteros \(x\) que cumplen simultáneamente \(x\equiv2\pmod5\) y \(x\equiv3\pmod7\), y expresa el resultado como una sola congruencia. (12 puntos)

**(b)** Escribe las unidades de \(\mathbb Z_6\) y los divisores de cero. (8 puntos)

## Problema 4 (20 puntos)

**(a)** ¿Cuál es la última cifra de \(7^{2026}\)? (10 puntos)

**(b)** Hoy es lunes. ¿Qué día de la semana será dentro de \(10^{100}\) días? (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que si \(a\equiv b\pmod n\) y \(c\equiv d\pmod n\), entonces \(ac\equiv bd\pmod n\). (10 puntos)

**(b)** Un estudiante afirma que si \(ac\equiv bc\pmod n\), entonces \(a\equiv b\pmod n\). Evalúa la afirmación y corrígela. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} \(a\equiv b\pmod n\) si \(n\mid(a-b)\).

**(b) 5 puntos.** {{Conocimiento factual}} Si \(\operatorname{mcd}(a,n)=1\), entonces \(a^{\varphi(n)}\equiv1\pmod n\), donde \(\varphi(n)\) es el número de enteros entre \(1\) y \(n\) que son primos relativos con \(n\).

**(c) 5 puntos.** {{Conocimiento factual}} Si \(p\) es primo y \(p\nmid a\), entonces \(a^{p-1}\equiv1\pmod p\).

**(d) 6 puntos.** {{Conocimiento factual}} Tiene solución si y solo si \(\operatorname{mcd}(a,n)\) divide a \(b\).

## Problema 2

**(a) 8 puntos.**

1. {{Comprensión}} \(\operatorname{mcd}(7,11)=1\), así que \(7\) tiene inverso módulo \(11\) y hay una única solución módulo \(11\). (2 puntos)
2. {{Uso rutinario}} \(7\cdot8=56=5\cdot11+1\), así que \(7^{-1}\equiv8\). (3 puntos)
3. {{Uso rutinario}} \(x\equiv8\cdot3=24\equiv2\pmod{11}\). (2 puntos)
4. {{Evaluación: revisar el propio resultado}} \(7\cdot2=14\equiv3\pmod{11}\). (1 punto)

**(b) 7 puntos.**

1. {{Comprensión}} \(\operatorname{mcd}(3,7)=1\) y \(\varphi(7)=6\), así que \(3^6\equiv1\pmod7\). (2 puntos)
2. {{Uso rutinario}} \(100=6\cdot16+4\), por lo que \(3^{100}=(3^6)^{16}\cdot3^4\equiv3^4\). (3 puntos)
3. {{Uso rutinario}} \(3^4=81=11\cdot7+4\equiv4\pmod7\). (2 puntos)

**(c) 5 puntos.**

1. {{Uso rutinario}} \(11\) es primo y \(11\nmid2\), así que por Fermat \(2^{10}\equiv1\pmod{11}\). (3 puntos)
2. {{Evaluación: revisar el propio resultado}} \(2^{10}=1024=93\cdot11+1\). (2 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de un sistema a una ecuación}} De la primera congruencia, \(x=5k+2\) con \(k\in\mathbb Z\). (3 puntos)
2. {{Uso rutinario}} Se sustituye en la segunda: \(5k+2\equiv3\pmod7\), es decir, \(5k\equiv1\pmod7\). Como \(5\cdot3=15\equiv1\), se tiene \(k\equiv3\pmod7\). (5 puntos)
3. {{Transferencia de información: de la solución a una sola congruencia}} \(k=3+7m\), así que \(x=5(3+7m)+2=17+35m\). Entonces \(x\equiv17\pmod{35}\). (3 puntos)
4. {{Evaluación: revisar el propio resultado}} \(17=3\cdot5+2\) y \(17=2\cdot7+3\). (1 punto)

**(b) 8 puntos.**

1. {{Transferencia de información: de enteros a clases}} Una clase \([a]\) es unidad en \(\mathbb Z_6\) si \(\operatorname{mcd}(a,6)=1\): son \([1]\) y \([5]\), y \(5\cdot5=25\equiv1\). (4 puntos)
2. {{Comprensión}} Los divisores de cero son las clases distintas de cero que no son unidades: \([2]\), \([3]\) y \([4]\). Por ejemplo, \(2\cdot3\equiv0\) y \(4\cdot3=12\equiv0\). (4 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} La última cifra es el residuo módulo \(10\). Se busca el periodo de las potencias de \(7\): \(7^1\equiv7\), \(7^2=49\equiv9\), \(7^3\equiv63\equiv3\), \(7^4\equiv21\equiv1\pmod{10}\). (5 puntos)
2. {{Uso rutinario}} \(2026=4\cdot506+2\), así que \(7^{2026}\equiv(7^4)^{506}\cdot7^2\equiv49\equiv9\pmod{10}\). La última cifra es \(9\). (5 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} El día de la semana depende del residuo módulo \(7\): se busca \(10^{100}\bmod7\). Como \(10\equiv3\pmod7\), es \(3^{100}\). (4 puntos)
2. {{Uso rutinario}} Del inciso 2(b), \(3^{100}\equiv4\pmod7\). (3 puntos)
3. {{Justificar e interpretar}} Dentro de \(10^{100}\) días serán \(4\) días después de un lunes, es decir, un viernes. (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Por hipótesis, \(a-b=nk\) y \(c-d=n\ell\) para ciertos enteros \(k,\ell\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(ac-bd=ac-bc+bc-bd=c(a-b)+b(c-d)=cnk+bn\ell\). (4 puntos)
3. {{Justificar e interpretar}} \(ac-bd=n(ck+b\ell)\), así que \(n\mid(ac-bd)\) y \(ac\equiv bd\pmod n\). (3 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa en general: en las congruencias no siempre se puede cancelar. (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(2\cdot3=6\equiv0\) y \(4\cdot3=12\equiv0\pmod6\), así que \(2\cdot3\equiv4\cdot3\pmod6\), pero \(2\not\equiv4\pmod6\). (3 puntos)
3. {{Justificar e interpretar}} Corrección: si \(\operatorname{mcd}(c,n)=1\), \(c\) tiene inverso módulo \(n\) y sí se cancela. En general, si \(d=\operatorname{mcd}(c,n)\), entonces \(ac\equiv bc\pmod n\) implica \(a\equiv b\pmod{n/d}\). En el contraejemplo, \(d=3\) y \(2\equiv4\pmod2\). (4 puntos)
