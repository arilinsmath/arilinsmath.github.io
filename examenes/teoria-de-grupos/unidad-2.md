---
unidad: 2
titulo: Grupos, subgrupos y el teorema de Lagrange
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Define grupo. (4 puntos)

**(b)** Enuncia el criterio de subgrupo (con \(ab^{-1}\)). (4 puntos)

**(c)** Define homomorfismo de grupos y demuestra que \(f(e)=e\). (4 puntos)

**(d)** Define las clases laterales izquierdas de \(H\le G\) y enuncia el teorema de Lagrange. (4 puntos)

**(e)** Define el orden de un elemento y el subgrupo cíclico \(\langle a\rangle\). (4 puntos)

## Problema 2 (20 puntos)

En \(\mathbb Z_{12}\) (con la suma):

**(a)** Calcula el orden de \(8\) y el subgrupo \(\langle8\rangle\). (6 puntos)

**(b)** Encuentra todos los generadores de \(\mathbb Z_{12}\). (6 puntos)

**(c)** Calcula las clases laterales de \(H=\langle4\rangle\) en \(\mathbb Z_{12}\). (8 puntos)

## Problema 3 (20 puntos)

**(a)** El grupo de Klein \(V=\{e,a,b,c\}\) tiene la tabla

\(\begin{array}{c|cccc}\cdot&e&a&b&c\\\hline e&e&a&b&c\\a&a&e&c&b\\b&b&c&e&a\\c&c&b&a&e\end{array}\)

Con la tabla, decide si \(V\) es abeliano, da el orden de cada elemento, lista todos sus subgrupos y decide si es cíclico. (10 puntos)

**(b)** Las simetrías de un triángulo equilátero forman un grupo \(D_3\) generado por una rotación \(r\) de \(120^\circ\) y una reflexión \(s\), con \(r^3=e\), \(s^2=e\) y \(srs=r^{-1}\). Lista sus elementos, da su orden y demuestra que no es abeliano. (10 puntos)

## Problema 4 (20 puntos)

**(a)** Demuestra que un grupo de orden primo \(p\) es cíclico y que sus únicos subgrupos son el trivial y él mismo. (10 puntos)

**(b)** ¿Cuántos elementos de cada orden tiene \(\mathbb Z_{18}\)? Comprueba que suman \(18\). (10 puntos)

## Problema 5 (20 puntos)

**(a)** Demuestra el criterio de subgrupo: si \(H\ne\varnothing\) y \(ab^{-1}\in H\) para todos \(a,b\in H\), entonces \(H\le G\). (10 puntos)

**(b)** Un estudiante afirma: «si \(H\) y \(K\) son subgrupos de \(G\), entonces \(H\cup K\) es subgrupo». Evalúa la afirmación y di cuándo sí es cierta. (10 puntos)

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

**(a) 4 puntos.** {{Conocimiento factual}} Un grupo es un conjunto \(G\) con una operación asociativa, con elemento neutro \(e\) y en el que todo elemento tiene inverso.

**(b) 4 puntos.** {{Conocimiento factual}} \(H\subseteq G\) es subgrupo si \(H\ne\varnothing\) y \(ab^{-1}\in H\) para todos \(a,b\in H\).

**(c) 4 puntos.** {{Conocimiento factual}} \(f\colon G\to H\) es homomorfismo si \(f(ab)=f(a)f(b)\). Como \(f(e)=f(ee)=f(e)f(e)\), al multiplicar por \(f(e)^{-1}\) se obtiene \(f(e)=e\).

**(d) 4 puntos.** {{Conocimiento factual}} Las clases laterales izquierdas son \(gH=\{gh:h\in H\}\). Lagrange: si \(G\) es finito y \(H\le G\), entonces \(|H|\) divide a \(|G|\) y \(|G|=[G:H]\,|H|\).

**(e) 4 puntos.** {{Conocimiento factual}} El orden de \(a\) es el menor \(n\ge1\) con \(a^n=e\). \(\langle a\rangle=\{a^k:k\in\mathbb Z\}\).

## Problema 2

**(a) 6 puntos.**

1. {{Uso rutinario}} El orden de \(k\) en \(\mathbb Z_{12}\) es \(12/\gcd(k,12)\): \(\gcd(8,12)=4\), así que el orden es \(3\). (3 puntos)
2. {{Uso rutinario}} \(\langle8\rangle=\{0,8,16\equiv4\}=\{0,4,8\}\). (3 puntos)

**(b) 6 puntos.**

1. {{Comprensión}} \(k\) genera \(\mathbb Z_{12}\) si y solo si \(\gcd(k,12)=1\). (3 puntos)
2. {{Uso rutinario}} Generadores: \(1,5,7,11\) (\(\varphi(12)=4\)). (3 puntos)

**(c) 8 puntos.**

1. {{Uso rutinario}} \(H=\langle4\rangle=\{0,4,8\}\). (2 puntos)
2. {{Uso rutinario}} \(0+H=\{0,4,8\}\); \(1+H=\{1,5,9\}\); \(2+H=\{2,6,10\}\); \(3+H=\{3,7,11\}\). (4 puntos)
3. {{Comprensión}} Son \(4\) clases disjuntas que cubren \(\mathbb Z_{12}\), y \(12=4\cdot3\) concuerda con Lagrange. (2 puntos)

## Problema 3

**(a) 10 puntos.**

1. {{Transferencia de información: de la tabla a las propiedades}} La tabla es simétrica respecto de la diagonal: \(V\) es abeliano. (3 puntos)
2. {{Transferencia de información: de la tabla a las propiedades}} La diagonal es \(e\): \(a^2=b^2=c^2=e\), así que \(a,b,c\) tienen orden \(2\) y \(e\) orden \(1\). (3 puntos)
3. {{Transferencia de información: de la tabla a las propiedades}} Subgrupos: \(\{e\}\), \(\{e,a\}\), \(\{e,b\}\), \(\{e,c\}\) y \(V\). (2 puntos)
4. {{Justificar e interpretar}} No es cíclico: ningún elemento tiene orden \(4\). (2 puntos)

**(b) 10 puntos.**

1. {{Transferencia de información: de lo verbal a lo simbólico}} Elementos: \(e,r,r^2,s,rs,r^2s\). Son \(6\): orden \(6\). (4 puntos)
2. {{Justificar e interpretar}} Si \(rs=sr\), entonces \(srs=r\,ss=r\). Pero \(srs=r^{-1}=r^2\), y \(r\ne r^2\) porque \(r\) tiene orden \(3\). (4 puntos)
3. {{Justificar e interpretar}} Esa contradicción muestra que \(rs\ne sr\) y \(D_3\) no es abeliano. (2 puntos)

## Problema 4

**(a) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} Sea \(|G|=p\) y \(a\ne e\). Por Lagrange, el orden de \(a\) divide a \(p\) y no es \(1\). (3 puntos)
2. {{Aplicación en situaciones nuevas}} Así el orden de \(a\) es \(p\) y \(\langle a\rangle\) tiene \(p\) elementos: \(\langle a\rangle=G\). Entonces \(G\) es cíclico. (4 puntos)
3. {{Justificar e interpretar}} Un subgrupo \(H\) tiene orden que divide a \(p\): es \(1\) (trivial) o \(p\) (todo \(G\)). (3 puntos)

**(b) 10 puntos.**

1. {{Aplicación en situaciones nuevas}} En un grupo cíclico de orden \(n\), para cada \(d\mid n\) hay exactamente \(\varphi(d)\) elementos de orden \(d\). (3 puntos)
2. {{Uso rutinario}} Divisores de \(18\): \(1,2,3,6,9,18\). \(\varphi\): \(1,1,2,2,6,6\). (4 puntos)
3. {{Evaluación: revisar el propio resultado}} \(1+1+2+2+6+6=18\). Por ejemplo, los elementos de orden \(6\) son \(3\) y \(15\). (3 puntos)

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} Como \(H\ne\varnothing\), existe \(a\in H\). Con \(b=a\): \(e=aa^{-1}\in H\). (3 puntos)
2. {{Justificar e interpretar}} Si \(b\in H\), con \(a=e\): \(b^{-1}=eb^{-1}\in H\). (3 puntos)
3. {{Justificar e interpretar}} Si \(a,b\in H\), entonces \(b^{-1}\in H\) y \(ab=a(b^{-1})^{-1}\in H\). Así \(H\) es cerrado, tiene neutro e inversos; la asociatividad se hereda. (4 puntos)

**(b) 10 puntos.**

1. {{Evaluación}} La afirmación es falsa en general. (2 puntos)
2. {{Implicaciones, conjeturas y comparaciones}} Contraejemplo: en \(\mathbb Z\), \(2\mathbb Z\) y \(3\mathbb Z\) son subgrupos, pero \(2+3=5\notin2\mathbb Z\cup3\mathbb Z\). (3 puntos)
3. {{Implicaciones, conjeturas y comparaciones}} Es cierta si y solo si \(H\subseteq K\) o \(K\subseteq H\). Si uno contiene al otro, la unión es el mayor. (2 puntos)
4. {{Justificar e interpretar}} Recíprocamente, si ninguno contiene al otro, sean \(h\in H\setminus K\) y \(k\in K\setminus H\). Si \(hk\in H\), entonces \(k=h^{-1}(hk)\in H\), absurdo. Si \(hk\in K\), entonces \(h=(hk)k^{-1}\in K\), absurdo. Entonces \(hk\notin H\cup K\) y la unión no es subgrupo. (3 puntos)
