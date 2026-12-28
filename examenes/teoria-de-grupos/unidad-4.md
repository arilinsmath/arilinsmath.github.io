---
unidad: 4
titulo: Acciones de grupos
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define acción de un grupo \(G\) sobre un conjunto \(X\). (4 puntos)

**(b)** Define órbita y estabilizador de \(x\in X\). (4 puntos)

**(c)** Enuncia el teorema órbita-estabilizador. (4 puntos)

**(d)** Define la clase de conjugación y el centralizador de \(a\in G\), y relaciona sus tamaños. (4 puntos)

**(e)** Enuncia el teorema de Cayley. (4 puntos)

## Problema 2 (20 puntos)

**(a)** En \(S_5\), sean \(\sigma=(1\ 2\ 3\ 4\ 5)\) y \(\tau=(1\ 2)(3\ 4\ 5)\). Calcula \(\sigma\tau\sigma^{-1}\). (8 puntos)

**(b)** ¿Cuántos elementos tiene la clase de conjugación de \((1\ 2\ 3)\) en \(S_4\) y cuál es el orden de su centralizador? (6 puntos)

**(c)** En \(S_4\), ¿son conjugados \((1\ 2)(3\ 4)\) y \((1\ 3)(2\ 4)\)? ¿Y \((1\ 2)(3\ 4)\) con \((1\ 2\ 3)\)? Justifica. (6 puntos)

## Problema 3 (20 puntos)

**(a)** Se pintan las \(4\) cuentas de un collar con \(2\) colores y dos collares se consideran iguales si uno se obtiene del otro con una rotación de \(0^\circ,90^\circ,180^\circ,270^\circ\). Cuenta los collares distintos con el conteo de órbitas (lema de Burnside). (12 puntos)

**(b)** El grupo \(G=\langle\pi\rangle\), con \(\pi=(1\ 2\ 3)(4\ 5\ 6)\), actúa sobre \(X=\{1,\dots,6\}\). Calcula las órbitas, los estabilizadores y comprueba el teorema órbita-estabilizador. (8 puntos)

## Problema 4 (20 puntos)

**(a)** Con el teorema de Cayley, representa \(\mathbb Z_3\) como subgrupo de \(S_3\) y el grupo de Klein \(V=\{e,a,b,c\}\) (con \(ab=c\), \(a^2=b^2=c^2=e\)) como subgrupo de \(S_4\). (10 puntos)

**(b)** Los vértices de un triángulo equilátero se pintan con \(3\) colores y se consideran iguales dos coloraciones que difieren por una simetría del triángulo (\(6\) simetrías: la identidad, \(2\) rotaciones y \(3\) reflexiones). Cuenta las coloraciones distintas. (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra el teorema órbita-estabilizador: para \(G\) finito, \(|G\cdot x|=[G:G_x]\). (10 puntos)

**(b)** Un estudiante afirma: «\(A_n\) es simple para todo \(n\)». Evalúa la afirmación. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Una acción es una operación \(G\times X\to X\), \((g,x)\mapsto g\cdot x\), con \(e\cdot x=x\) y \(g\cdot(h\cdot x)=(gh)\cdot x\).

**(b) 4 puntos.** {{Conocimiento factual}} Órbita: \(G\cdot x=\{g\cdot x:g\in G\}\). Estabilizador: \(G_x=\{g\in G:g\cdot x=x\}\), un subgrupo de \(G\).

**(c) 4 puntos.** {{Conocimiento factual}} Si \(G\) es finito, \(|G\cdot x|=[G:G_x]=|G|/|G_x|\).

**(d) 4 puntos.** {{Conocimiento factual}} Clase: \(\operatorname{cl}(a)=\{gag^{-1}:g\in G\}\). Centralizador: \(C_G(a)=\{g:ga=ag\}\). Se tiene \(|\operatorname{cl}(a)|=[G:C_G(a)]\).

**(e) 4 puntos.** {{Conocimiento factual}} Todo grupo \(G\) es isomorfo a un subgrupo de \(\operatorname{Sym}(G)\); si \(|G|=n\), a un subgrupo de \(S_n\).

## Problema 2

**(a) 8 puntos.**

1. {{Comprensión}} La conjugación cambia las etiquetas: \(\sigma\tau\sigma^{-1}=(\sigma1\ \sigma2)(\sigma3\ \sigma4\ \sigma5)\). (3 puntos)
2. {{Uso rutinario}} \(\sigma1=2\), \(\sigma2=3\), \(\sigma3=4\), \(\sigma4=5\), \(\sigma5=1\). (3 puntos)
3. {{Uso rutinario}} \(\sigma\tau\sigma^{-1}=(2\ 3)(4\ 5\ 1)\). (2 puntos)

**(b) 6 puntos.**

1. {{Uso rutinario}} La clase de conjugación es el conjunto de elementos con la misma estructura de ciclos: los \(3\)-ciclos de \(S_4\), que son \(8\). (3 puntos)
2. {{Uso rutinario}} \(|C(a)|=24/8=3\): el centralizador de \((1\ 2\ 3)\) es \(\langle(1\ 2\ 3)\rangle\). (3 puntos)

**(c) 6 puntos.**

1. {{Justificar e interpretar}} Sí: con \(\sigma=(2\ 3)\), \(\sigma(1\ 2)(3\ 4)\sigma^{-1}=(1\ 3)(2\ 4)\), porque \(\sigma\) manda \(1\to1\), \(2\to3\), \(3\to2\), \(4\to4\). (3 puntos)
2. {{Justificar e interpretar}} No: dos permutaciones son conjugadas en \(S_n\) si y solo si tienen la misma estructura de ciclos, y \((1\ 2)(3\ 4)\) es de tipo \(2+2\), mientras que \((1\ 2\ 3)\) es de tipo \(3+1\). (3 puntos)

## Problema 3

**(a) 12 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} \(G=\{e,\rho,\rho^2,\rho^3\}\) (rotaciones) actúa sobre las \(2^4=16\) coloraciones. Burnside: número de órbitas \(=\frac1{|G|}\sum_{g}|\mathrm{Fix}(g)|\). (3 puntos)
2. {{Transferencia de información: de las rotaciones a los puntos fijos}} \(\mathrm{Fix}(e)=16\). (1 punto)
3. {{Transferencia de información: de las rotaciones a los puntos fijos}} \(\rho\) y \(\rho^3\) fijan solo las coloraciones constantes: \(2\) cada una. (3 puntos)
4. {{Transferencia de información: de las rotaciones a los puntos fijos}} \(\rho^2\) fija las coloraciones con cuentas opuestas iguales: \(2^2=4\). (2 puntos)
5. {{Justificar e interpretar}} Órbitas: \(\frac{16+2+4+2}4=6\) collares distintos. (3 puntos)

**(b) 8 puntos.**

1. {{Transferencia de información: de la permutación a las órbitas}} Órbitas: \(\{1,2,3\}\) y \(\{4,5,6\}\). (3 puntos)
2. {{Transferencia de información: de la permutación a los estabilizadores}} \(G=\{e,\pi,\pi^2\}\), y \(\pi\), \(\pi^2\) no fijan ningún punto, así que cada estabilizador es \(\{e\}\). (3 puntos)
3. {{Justificar e interpretar}} \(|G\cdot x|=3=|G|/|G_x|=3/1\). (2 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} Cayley: \(g\mapsto\lambda_g\) con \(\lambda_g(x)=gx\), un homomorfismo inyectivo. Para \(\mathbb Z_3=\{0,1,2\}\): \(\lambda_0=e\), \(\lambda_1=(0\ 1\ 2)\), \(\lambda_2=(0\ 2\ 1)\); el subgrupo \(A_3\) de \(S_3\) es la imagen. (4 puntos)
2. {{Aplicación en situaciones nuevas}} Para \(V\): \(\lambda_a\): \(e\to a\), \(a\to e\), \(b\to c\), \(c\to b\), es decir, \((e\ a)(b\ c)\). (2 puntos)
3. {{Aplicación en situaciones nuevas}} Igualmente \(\lambda_b=(e\ b)(a\ c)\) y \(\lambda_c=(e\ c)(a\ b)\). (2 puntos)
4. {{Justificar e interpretar}} Así \(V\) es isomorfo a \(\{e,(e\ a)(b\ c),(e\ b)(a\ c),(e\ c)(a\ b)\}\le S_4\). (2 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} \(G=D_3\) actúa sobre las \(3^3=27\) coloraciones. (2 puntos)
2. {{Aplicación en situaciones nuevas}} \(\mathrm{Fix}(e)=27\). Cada rotación no trivial fija solo las coloraciones constantes: \(3\). (3 puntos)
3. {{Aplicación en situaciones nuevas}} Cada reflexión fija un vértice y cambia los otros dos: fija las coloraciones con esos dos vértices iguales, \(3\cdot3=9\). (3 puntos)
4. {{Justificar e interpretar}} Órbitas: \(\frac{27+3+3+9+9+9}6=\frac{60}6=10\) coloraciones distintas. (2 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Se define \(\varphi\colon G/G_x\to G\cdot x\), \(gG_x\mapsto g\cdot x\) (clases laterales izquierdas). (2 puntos)
2. {{Justificar e interpretar}} Está bien definida e inyectiva: \(g\cdot x=h\cdot x\) si y solo si \(h^{-1}g\cdot x=x\), es decir, \(h^{-1}g\in G_x\), es decir, \(gG_x=hG_x\). (4 puntos)
3. {{Justificar e interpretar}} Es suprayectiva por definición de órbita. Entonces \(|G\cdot x|=[G:G_x]\), y por Lagrange es \(|G|/|G_x|\). (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: \(A_4\) tiene el subgrupo normal propio \(V=\{e,(1\ 2)(3\ 4),(1\ 3)(2\ 4),(1\ 4)(2\ 3)\}\) (la conjugación preserva el tipo de ciclos y \(V\) es \(e\) más todos los productos de dos transposiciones disjuntas). (4 puntos)
3. {{Justificar e interpretar}} Lo que sí se cumple es que \(A_n\) es simple para \(n\ge5\). Para \(n=3\), \(A_3\cong\mathbb Z_3\) es simple (orden primo), pero para \(n=4\) no. (4 puntos)
