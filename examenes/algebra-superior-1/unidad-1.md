---
unidad: 1
titulo: Lógica y demostraciones
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define qué es una proposición. (4 puntos)

**(b)** ¿En qué caso es falsa la proposición \(p\Rightarrow q\)? (4 puntos)

**(c)** Enuncia las leyes de De Morgan. (4 puntos)

**(d)** Escribe la negación de \(\forall x\,P(x)\) y de \(\exists x\,P(x)\). (4 puntos)

**(e)** Define la contrapositiva y la recíproca de \(p\Rightarrow q\). (4 puntos)

## Problema 2 (20 puntos)

**(a)** Construye la tabla de verdad de \((p\lor q)\land\lnot(p\land q)\). (8 puntos)

**(b)** Escribe la negación de «para todo entero \(n\), si \(n\) es par entonces \(n^2\) es par». (6 puntos)

**(c)** Escribe la contrapositiva y la recíproca de «si \(x>2\), entonces \(x^2>4\)». (6 puntos)

## Problema 3 (20 puntos)

**(a)** Escribe con cuantificadores y decide si es verdadera en \(\mathbb R\): (i) «para cada \(x\) existe \(y\) tal que \(x+y=0\)»; (ii) «existe \(y\) tal que para todo \(x\), \(x+y=0\)». (12 puntos)

**(b)** Con una tabla de verdad, muestra que \((p\Rightarrow q)\) y \((\lnot p\lor q)\) son equivalentes. (8 puntos)

## Problema 4 (20 puntos)

**(a)** Demuestra por contrapositiva: si \(n^2\) es par, entonces \(n\) es par. (10 puntos)

**(b)** Demuestra por contrapositiva: si \(a,b\in\mathbb Z\) y \(a+b\ge20\), entonces \(a\ge10\) o \(b\ge10\). (10 puntos)

## Problema 5 (20 puntos)

**(a)** Un estudiante «demuestra» que si \(n^2\) es par entonces \(n\) es par así: «Supongamos que \(n\) es par, \(n=2k\). Entonces \(n^2=4k^2=2(2k^2)\) es par. Por lo tanto, si \(n^2\) es par, \(n\) es par». Evalúa la demostración. (10 puntos)

**(b)** Demuestra por contradicción que \(\sqrt2\) es irracional. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una proposición es una oración declarativa que es verdadera o falsa, pero no ambas cosas a la vez.

**(b) 4 puntos.** {{Conocimiento factual}} \(p\Rightarrow q\) es falsa únicamente cuando \(p\) es verdadera y \(q\) es falsa.

**(c) 4 puntos.** {{Conocimiento factual}} \(\lnot(p\land q)\equiv\lnot p\lor\lnot q\) y \(\lnot(p\lor q)\equiv\lnot p\land\lnot q\).

**(d) 4 puntos.** {{Conocimiento factual}} \(\lnot\forall x\,P(x)\equiv\exists x\,\lnot P(x)\) y \(\lnot\exists x\,P(x)\equiv\forall x\,\lnot P(x)\).

**(e) 4 puntos.** {{Conocimiento factual}} La contrapositiva de \(p\Rightarrow q\) es \(\lnot q\Rightarrow\lnot p\) (equivalente a la original); la recíproca es \(q\Rightarrow p\) (no equivalente).

## Problema 2

**(a) 8 puntos.**

1. {{Comprensión}} Se listan los cuatro casos de \((p,q)\) y las columnas intermedias \(p\lor q\), \(p\land q\), \(\lnot(p\land q)\). (3 puntos)
2. {{Uso rutinario}} Para \((V,V)\): \(V,\ V,\ F\to F\). Para \((V,F)\): \(V,\ F,\ V\to V\). Para \((F,V)\): \(V,\ F,\ V\to V\). Para \((F,F)\): \(F,\ F,\ V\to F\). (3 puntos)
3. {{Comprensión}} La proposición es verdadera cuando \(p\) y \(q\) tienen valores distintos: es la disyunción exclusiva. (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(\lnot\forall\) se vuelve \(\exists\) y \(\lnot(p\Rightarrow q)\) equivale a \(p\land\lnot q\). (3 puntos)
2. {{Uso rutinario}} Negación: existe un entero \(n\) tal que \(n\) es par y \(n^2\) no es par (es impar). (3 puntos)

**(c) 6 puntos.**

1. {{Uso rutinario}} Contrapositiva: si \(x^2\le4\), entonces \(x\le2\). (3 puntos)
2. {{Uso rutinario}} Recíproca: si \(x^2>4\), entonces \(x>2\). (3 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} (i) \(\forall x\in\mathbb R\ \exists y\in\mathbb R\ (x+y=0)\). (ii) \(\exists y\in\mathbb R\ \forall x\in\mathbb R\ (x+y=0)\). (4 puntos)
2. {{Justificar e interpretar}} (i) es verdadera: para cada \(x\) se toma \(y=-x\); aquí \(y\) depende de \(x\). (4 puntos)
3. {{Justificar e interpretar}} (ii) es falsa: si existiera ese \(y\), con \(x=0\) se tendría \(y=0\), y con \(x=1\) se tendría \(1+0=0\), absurdo. El orden de los cuantificadores cambia el significado. (4 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de lo simbólico a lo tabular}} Se arma la tabla con \(p,q\), \(p\Rightarrow q\), \(\lnot p\) y \(\lnot p\lor q\). (3 puntos)
2. {{Uso rutinario}} Para \((V,V)\): \(V\) y \(V\). Para \((V,F)\): \(F\) y \(F\). Para \((F,V)\): \(V\) y \(V\). Para \((F,F)\): \(V\) y \(V\). (3 puntos)
3. {{Justificar e interpretar}} Las dos columnas coinciden en los cuatro renglones, así que son equivalentes. (2 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} La contrapositiva es: si \(n\) es impar, entonces \(n^2\) es impar. Se demuestra esa. (3 puntos)
2. {{Uso rutinario}} Sea \(n=2k+1\). Entonces \(n^2=4k^2+4k+1=2(2k^2+2k)+1\). (4 puntos)
3. {{Justificar e interpretar}} Como \(2k^2+2k\) es entero, \(n^2\) es impar. Por la equivalencia entre una implicación y su contrapositiva, queda probado el enunciado original. (3 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} La contrapositiva es: si \(a<10\) y \(b<10\), entonces \(a+b<20\). (3 puntos)
2. {{Justificar e interpretar}} Como \(a,b\) son enteros, \(a<10\) implica \(a\le9\), y \(b\le9\). Entonces \(a+b\le18<20\). (5 puntos)
3. {{Justificar e interpretar}} Esto prueba la contrapositiva y, por tanto, el enunciado. (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Evaluación}} La demostración es incorrecta: prueba que \(n\) par implica \(n^2\) par, que es la recíproca de lo que se pedía. (4 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Probar \(q\Rightarrow p\) no prueba \(p\Rightarrow q\). Por ejemplo, «si \(x>2\), entonces \(x^2>4\)» es verdadera, pero su recíproca «si \(x^2>4\), entonces \(x>2\)» es falsa con \(x=-3\). (3 puntos)
3. {{Justificar e interpretar}} Una demostración correcta sería la del problema 4(a), por contrapositiva: si \(n\) es impar, \(n^2\) es impar. (3 puntos)

**(b) 10 puntos.**

1. {{Comprensión}} Se supone, por contradicción, que \(\sqrt2=p/q\) con \(p,q\) enteros, \(q\ne0\), sin factores comunes. (2 puntos)
2. {{Uso rutinario}} Elevando al cuadrado, \(p^2=2q^2\), así que \(p^2\) es par. (2 puntos)
3. {{Justificar e interpretar}} Por el problema 4(a), \(p\) es par: \(p=2k\). Entonces \(4k^2=2q^2\), es decir, \(q^2=2k^2\), así que \(q^2\) es par y \(q\) es par. (4 puntos)
4. {{Justificar e interpretar}} Entonces \(p\) y \(q\) son pares, lo que contradice que no tengan factores comunes. Por tanto, \(\sqrt2\) es irracional. (2 puntos)
