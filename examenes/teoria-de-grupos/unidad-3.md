---
unidad: 3
titulo: Los teoremas de isomorfismo
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define subgrupo normal. (4 puntos)

**(b)** Define el grupo cociente \(G/N\) y su operación. (4 puntos)

**(c)** Demuestra que el núcleo de un homomorfismo es un subgrupo normal. (4 puntos)

**(d)** Enuncia el primer teorema de isomorfismo. (4 puntos)

**(e)** Define el producto directo \(G\times H\) y da su orden si \(G\) y \(H\) son finitos. (4 puntos)

## Problema 2 (20 puntos)

**(a)** Describe \(\mathbb Z_{12}/\langle4\rangle\): lista sus elementos y decide a qué grupo cíclico es isomorfo. (8 puntos)

**(b)** Muestra que \(A_3\) es normal en \(S_3\) y describe \(S_3/A_3\). (6 puntos)

**(c)** Calcula el orden de \((1,2)\in\mathbb Z_4\times\mathbb Z_6\). (6 puntos)

## Problema 3 (20 puntos)

**(a)** Sea \(f\colon\mathbb Z_{12}\to\mathbb Z_{18}\), \(f(x)=3x\). Muestra que está bien definida y es homomorfismo, calcula su núcleo y su imagen y usa el primer teorema de isomorfismo. (12 puntos)

**(b)** Con el isomorfismo \(\mathbb Z_{12}/\langle6\rangle\cong\mathbb Z_6\) y el teorema de la correspondencia, ¿cuántos subgrupos de \(\mathbb Z_{12}\) contienen a \(\langle6\rangle\)? Compáralos con los subgrupos de \(\mathbb Z_6\). (8 puntos)

## Problema 4 (20 puntos)

**(a)** Decide si son isomorfos: (i) \(\mathbb Z_3\times\mathbb Z_4\) y \(\mathbb Z_{12}\); (ii) \(\mathbb Z_2\times\mathbb Z_6\) y \(\mathbb Z_{12}\). (10 puntos)

**(b)** En \(\mathbb Z\) sean \(H=4\mathbb Z\) y \(K=6\mathbb Z\). Calcula \(H+K\) y \(H\cap K\) y comprueba con el segundo teorema de isomorfismo que \((H+K)/H\cong K/(H\cap K)\). (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra que un subgrupo de índice \(2\) es normal. (10 puntos)

**(b)** Un estudiante afirma: «si \(N\trianglelefteq H\) y \(H\trianglelefteq G\), entonces \(N\trianglelefteq G\)». Evalúa la afirmación con \(K=\{e,(1\ 2)(3\ 4)\}\), \(V=\{e,(1\ 2)(3\ 4),(1\ 3)(2\ 4),(1\ 4)(2\ 3)\}\) y \(G=A_4\). (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} \(N\le G\) es normal si \(gNg^{-1}=N\) para todo \(g\in G\); equivalentemente, \(gN=Ng\) para todo \(g\).

**(b) 4 puntos.** {{Conocimiento factual}} \(G/N=\{gN:g\in G\}\) con \((aN)(bN)=(ab)N\), que está bien definida porque \(N\) es normal.

**(c) 4 puntos.** {{Conocimiento factual}} Sea \(f\colon G\to H\) y \(g\in G\), \(n\in\ker f\). Entonces \(f(gng^{-1})=f(g)f(n)f(g)^{-1}=f(g)f(g)^{-1}=e\), así que \(gng^{-1}\in\ker f\).

**(d) 4 puntos.** {{Conocimiento factual}} Si \(f\colon G\to H\) es homomorfismo, \(G/\ker f\cong f(G)\) mediante \(g\ker f\mapsto f(g)\).

**(e) 4 puntos.** {{Conocimiento factual}} \(G\times H\) con \((g,h)(g',h')=(gg',hh')\). Su orden es \(|G||H|\).

## Problema 2

**(a) 8 puntos.**

1. {{Uso rutinario}} \(H=\langle4\rangle=\{0,4,8\}\) tiene índice \(4\), así que el cociente tiene \(4\) elementos: \(H,\ 1+H,\ 2+H,\ 3+H\). (3 puntos)
2. {{Comprensión}} \(1+H\) tiene orden \(4\): \(k(1+H)=k+H\) es \(H\) solo si \(4\mid k\). (3 puntos)
3. {{Justificar e interpretar}} Entonces el cociente es cíclico de orden \(4\): \(\mathbb Z_{12}/\langle4\rangle\cong\mathbb Z_4\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} \(|S_3:A_3|=2\), y un subgrupo de índice \(2\) es normal. (3 puntos)
2. {{Uso rutinario}} \(S_3/A_3\) tiene \(2\) elementos: \(A_3\) (pares) y las transposiciones. Es \(\cong\mathbb Z_2\). (3 puntos)

**(c) 6 puntos.**

1. {{Uso rutinario}} El orden de \(1\) en \(\mathbb Z_4\) es \(4\). El orden de \(2\) en \(\mathbb Z_6\) es \(6/\gcd(2,6)=3\). (3 puntos)
2. {{Uso rutinario}} El orden de \((1,2)\) es \(\operatorname{mcm}(4,3)=12\). (3 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de la regla a la buena definición}} Si \(x\equiv x'\pmod{12}\), entonces \(3x-3x'=3(x-x')\) es múltiplo de \(36\), y \(36\) es múltiplo de \(18\): \(3x\equiv3x'\pmod{18}\). (3 puntos)
2. {{Uso rutinario}} \(f(x+y)=3(x+y)=3x+3y=f(x)+f(y)\): es homomorfismo. (2 puntos)
3. {{Uso rutinario}} Núcleo: \(3x\equiv0\pmod{18}\) si y solo si \(6\mid x\): \(\ker f=\{0,6\}\). (3 puntos)
4. {{Uso rutinario}} Imagen: \(\{0,3,6,9,12,15\}=\langle3\rangle\), de orden \(6\). (2 puntos)
5. {{Justificar e interpretar}} Por el primer teorema, \(\mathbb Z_{12}/\{0,6\}\cong\langle3\rangle\cong\mathbb Z_6\). (2 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: del cociente a los subgrupos}} Los subgrupos de \(\mathbb Z_{12}\) son \(\langle1\rangle,\langle2\rangle,\langle3\rangle,\langle4\rangle,\langle6\rangle,\langle12\rangle=\{0\}\). Contienen a \(\langle6\rangle\) los que cumplen \(6\in\langle d\rangle\), es decir, \(d\mid6\): \(\langle1\rangle,\langle2\rangle,\langle3\rangle,\langle6\rangle\). (4 puntos)
2. {{Justificar e interpretar}} Son \(4\), y \(\mathbb Z_6\) tiene \(4\) subgrupos (de órdenes \(1,2,3,6\)): corresponden \(\langle6\rangle\leftrightarrow1\), \(\langle3\rangle\leftrightarrow2\), \(\langle2\rangle\leftrightarrow3\), \(\langle1\rangle\leftrightarrow6\). (4 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} (i) \((1,1)\) tiene orden \(\operatorname{mcm}(3,4)=12\) en un grupo de orden \(12\): genera todo, así que es cíclico y \(\mathbb Z_3\times\mathbb Z_4\cong\mathbb Z_{12}\). (5 puntos)
2. {{Aplicación en situaciones nuevas}} (ii) El orden de \((a,b)\in\mathbb Z_2\times\mathbb Z_6\) divide a \(\operatorname{mcm}(2,6)=6\), así que ningún elemento tiene orden \(12\). \(\mathbb Z_{12}\) sí tiene uno. No son isomorfos. (5 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(H+K=4\mathbb Z+6\mathbb Z=\gcd(4,6)\mathbb Z=2\mathbb Z\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} \(H\cap K=\operatorname{mcm}(4,6)\mathbb Z=12\mathbb Z\). (3 puntos)
3. {{Justificar e interpretar}} \((H+K)/H=2\mathbb Z/4\mathbb Z\) tiene \(2\) elementos. \(K/(H\cap K)=6\mathbb Z/12\mathbb Z\) también: ambos \(\cong\mathbb Z_2\). (4 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Sea \([G:H]=2\) y \(g\in G\). Si \(g\in H\), entonces \(gH=H=Hg\). (3 puntos)
2. {{Justificar e interpretar}} Si \(g\notin H\), las clases izquierdas son \(H\) y \(gH\), que son disjuntas y cubren \(G\); así \(gH=G\setminus H\). (3 puntos)
3. {{Justificar e interpretar}} Igualmente las clases derechas son \(H\) y \(Hg=G\setminus H\). Entonces \(gH=Hg\) para todo \(g\), y \(H\) es normal. (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa: la normalidad no es transitiva. (2 puntos)
2. {{Justificar e interpretar}} \(K\trianglelefteq V\): \(V\) es abeliano (sus elementos son \(e\) y los tres productos de transposiciones disjuntas), y en un grupo abeliano todo subgrupo es normal. (3 puntos)
3. {{Justificar e interpretar}} \(V\trianglelefteq A_4\): \(V\) es un subgrupo formado por \(e\) y todos los elementos de tipo \((a\ b)(c\ d)\); la conjugación conserva el tipo de ciclos. (2 puntos)
4. {{Implicaciones, conjeturas y comparaciones}} Pero \(K\) no es normal en \(A_4\): con \(\sigma=(1\ 2\ 3)\in A_4\), \(\sigma(1\ 2)(3\ 4)\sigma^{-1}=(\sigma1\ \sigma2)(\sigma3\ \sigma4)=(2\ 3)(1\ 4)\notin K\). (3 puntos)
