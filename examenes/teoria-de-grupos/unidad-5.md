---
unidad: 5
titulo: Los teoremas de Sylow
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define \(p\)-grupo. (4 puntos)

**(b)** Define \(p\)-subgrupo de Sylow. (4 puntos)

**(c)** Enuncia los teoremas de existencia y de conjugación de Sylow. (4 puntos)

**(d)** Enuncia las condiciones que cumple el número \(n_p\) de \(p\)-subgrupos de Sylow. (4 puntos)

**(e)** ¿Qué se sabe del centro de un \(p\)-grupo no trivial? (4 puntos)

## Problema 2 (20 puntos)

**(a)** Para un grupo de orden \(12\), ¿qué valores pueden tomar \(n_2\) y \(n_3\)? (6 puntos)

**(b)** Para un grupo de orden \(15\), calcula \(n_3\) y \(n_5\) y concluye. (8 puntos)

**(c)** Para un grupo de orden \(56\), ¿qué valores pueden tomar \(n_7\) y \(n_2\)? (6 puntos)

## Problema 3 (20 puntos)

**(a)** En \(S_3\), halla los subgrupos de Sylow para \(p=3\) y \(p=2\). Comprueba las condiciones sobre \(n_p\) y verifica que los \(2\)-subgrupos son conjugados. (10 puntos)

**(b)** Sea \(|G|=21\). Demuestra que su subgrupo de Sylow para \(p=7\) es normal y lista los valores posibles de \(n_3\). (10 puntos)

## Problema 4 (20 puntos)

**(a)** Demuestra que todo grupo de orden \(99\) es abeliano y da, salvo isomorfismo, los grupos de orden \(99\). (12 puntos)

**(b)** Demuestra que ningún grupo de orden \(20\) es simple. (8 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que todo grupo de orden \(p^2\) es abeliano (puedes suponer que el centro de un \(p\)-grupo no trivial es no trivial). (10 puntos)

**(b)** Un estudiante argumenta: «un grupo de orden \(30\) tiene un único subgrupo de Sylow para \(p=5\), porque \(n_5\equiv1\pmod5\)». Evalúa el razonamiento. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Un \(p\)-grupo es un grupo cuyo orden es una potencia de \(p\), con \(p\) primo.

**(b) 4 puntos.** {{Conocimiento factual}} Si \(|G|=p^am\) con \(p\nmid m\), un \(p\)-subgrupo de Sylow es un subgrupo de orden \(p^a\).

**(c) 4 puntos.** {{Conocimiento factual}} Existencia: \(G\) tiene al menos un \(p\)-subgrupo de Sylow. Conjugación: dos \(p\)-subgrupos de Sylow cualesquiera son conjugados.

**(d) 4 puntos.** {{Conocimiento factual}} \(n_p\equiv1\pmod p\) y \(n_p\mid m\). Además, \(n_p=1\) si y solo si el subgrupo de Sylow es normal.

**(e) 4 puntos.** {{Conocimiento factual}} El centro \(Z(G)\) de un \(p\)-grupo no trivial es no trivial.

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} \(12=4\cdot3\). \(n_2\mid3\) y \(n_2\equiv1\pmod2\): \(n_2\in\{1,3\}\). (3 puntos)
2. {{Uso rutinario}} \(n_3\mid4\) y \(n_3\equiv1\pmod3\): \(n_3\in\{1,4\}\). (3 puntos)

**(b) 8 puntos.**

1. {{Uso rutinario}} \(n_3\mid5\) y \(n_3\equiv1\pmod3\): los divisores de \(5\) son \(1\) y \(5\), y \(5\equiv2\pmod3\); entonces \(n_3=1\). (3 puntos)
2. {{Uso rutinario}} \(n_5\mid3\) y \(n_5\equiv1\pmod5\): \(3\not\equiv1\); entonces \(n_5=1\). (3 puntos)
3. {{Justificar e interpretar}} Ambos subgrupos de Sylow son normales, de órdenes \(3\) y \(5\), con intersección trivial: \(G\cong\mathbb Z_3\times\mathbb Z_5\cong\mathbb Z_{15}\). (2 puntos)

**(c) 6 puntos.**

1. {{Uso rutinario}} \(56=8\cdot7\). \(n_7\mid8\), \(n_7\equiv1\pmod7\): \(n_7\in\{1,8\}\). (3 puntos)
2. {{Uso rutinario}} \(n_2\mid7\), \(n_2\) impar: \(n_2\in\{1,7\}\). (3 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de las condiciones a los subgrupos}} \(|S_3|=6=2\cdot3\). \(p=3\): \(n_3\mid2\) y \(n_3\equiv1\pmod3\), así \(n_3=1\): el único es \(A_3\), normal. (3 puntos)
2. {{Transferencia de información: de las condiciones a los subgrupos}} \(p=2\): \(n_2\in\{1,3\}\); los subgrupos de orden \(2\) son \(\langle(1\ 2)\rangle,\langle(1\ 3)\rangle,\langle(2\ 3)\rangle\), así \(n_2=3\) (que cumple \(3\equiv1\pmod2\), \(3\mid3\)). (4 puntos)
3. {{Justificar e interpretar}} Conjugados: con \(\sigma=(1\ 2\ 3)\), \(\sigma(1\ 2)\sigma^{-1}=(2\ 3)\) y \(\sigma(2\ 3)\sigma^{-1}=(3\ 1)\). (3 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(21=3\cdot7\). \(n_7\mid3\) y \(n_7\equiv1\pmod7\): \(3\not\equiv1\pmod 7\), entonces \(n_7=1\). (4 puntos)
2. {{Justificar e interpretar}} Con \(n_7=1\), el subgrupo de Sylow para \(7\) es único y por tanto normal (todo conjugado suyo es de Sylow). (3 puntos)
3. {{Uso rutinario}} \(n_3\mid7\) y \(n_3\equiv1\pmod3\): \(n_3\in\{1,7\}\). (3 puntos)

## Problema 4

**(a) 12 puntos.**

1. {{Aplicación en situaciones nuevas}} \(99=9\cdot11\). \(n_{11}\mid9\), \(n_{11}\equiv1\pmod{11}\): los divisores son \(1,3,9\) y solo \(1\) cumple; \(n_{11}=1\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(n_3\mid11\), \(n_3\equiv1\pmod3\): \(11\equiv2\pmod3\); entonces \(n_3=1\). (3 puntos)
3. {{Justificar e interpretar}} Ambos subgrupos de Sylow, \(P\) (orden \(9\)) y \(Q\) (orden \(11\)), son normales, con \(P\cap Q=\{e\}\) y \(|PQ|=99\): \(G\cong P\times Q\). (3 puntos)
4. {{Justificar e interpretar}} \(Q\cong\mathbb Z_{11}\) y \(P\) tiene orden \(p^2\), así que es abeliano (problema 5(a)): \(P\cong\mathbb Z_9\) o \(\mathbb Z_3\times\mathbb Z_3\). Entonces \(G\) es abeliano y, salvo isomorfismo, es \(\mathbb Z_{99}\) o \(\mathbb Z_3\times\mathbb Z_{33}\). (3 puntos)

**(b) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} \(20=4\cdot5\). \(n_5\mid4\) y \(n_5\equiv1\pmod5\): \(n_5=1\) (los divisores \(1,2,4\) solo cumplen con \(1\)). (4 puntos)
2. {{Justificar e interpretar}} El subgrupo de Sylow para \(5\) es normal, tiene orden \(5\) y no es \(1\) ni \(G\): \(G\) no es simple. (4 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sea \(|G|=p^2\). Por el dato, \(Z(G)\) no es trivial: \(|Z|=p\) o \(p^2\). Si \(|Z|=p^2\), \(G=Z\) es abeliano. (2 puntos)
2. {{Justificar e interpretar}} Supóngase \(|Z|=p\). Entonces \(G/Z\) tiene orden \(p\) y es cíclico: \(G/Z=\langle gZ\rangle\). (3 puntos)
3. {{Justificar e interpretar}} Todo \(x\in G\) es \(g^iz\) con \(z\in Z\); entonces, para \(x=g^iz\), \(y=g^jz'\): \(xy=g^{i+j}zz'=yx\), porque \(z,z'\) son centrales. Entonces \(G\) es abeliano y \(Z=G\), lo que contradice \(|Z|=p\). (5 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} El razonamiento no es válido: la congruencia \(n_5\equiv1\pmod5\) no obliga a \(n_5=1\). (3 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} En orden \(30\), \(n_5\mid6\) y \(n_5\equiv1\pmod5\): \(n_5\in\{1,6\}\), pues \(6\equiv1\pmod5\). En \(A_5\) (orden \(60\)) hay \(24\) elementos de orden \(5\), es decir, \(n_5=6\). (4 puntos)
3. {{Justificar e interpretar}} Hace falta un argumento adicional. Si \(n_5=6\) hay \(24\) elementos de orden \(5\); si además \(n_3=10\), hay \(20\) de orden \(3\) y \(24+20>30\), absurdo. Entonces \(n_5=1\) o \(n_3=1\): hay un subgrupo de Sylow normal. (3 puntos)
