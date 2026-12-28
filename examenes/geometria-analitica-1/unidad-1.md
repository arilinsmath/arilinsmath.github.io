---
unidad: 1
titulo: El plano y el espacio cartesiano
---

**Duración:** 120 minutos. **Valor:** 5 problemas de 20 puntos (100 puntos). Justifica cada procedimiento; una respuesta sin desarrollo no recibe puntaje completo. No se permite calculadora.

## Problema 1 (20 puntos)

**(a)** Escribe la fórmula de la distancia entre dos puntos \(P=(x_1,y_1,z_1)\) y \(Q=(x_2,y_2,z_2)\) de \(\mathbb{R}^3\). (10 puntos)

**(b)** Escribe las coordenadas del simétrico del punto \((x,y,z)\) respecto al plano \(xz\) y respecto al origen. (10 puntos)

## Problema 2 (20 puntos)

Sean \(A=(-1,2)\) y \(B=(5,-2)\) en el plano.

**(a)** Calcula la distancia entre \(A\) y \(B\). (5 puntos)

**(b)** Calcula el punto medio del segmento \(AB\). (5 puntos)

**(c)** Encuentra la ecuación del lugar geométrico de los puntos del plano que equidistan de \(A\) y de \(B\), y comprueba que contiene al punto medio. (10 puntos)

## Problema 3 (20 puntos)

Sea \(S=\{(x,y)\in\mathbb{R}^2 : x^2+y^2\le 9 \text{ y } y>x\}\).

**(a)** Describe \(S\) con palabras: qué figura es, qué parte de su frontera pertenece a \(S\) y cuál no. (8 puntos)

**(b)** Bosqueja \(S\) en el plano cartesiano. (6 puntos)

**(c)** Calcula el área de \(S\). (6 puntos)

## Problema 4 (20 puntos)

Una cúpula tiene la forma de una esfera de centro \(C=(1,-2,3)\) y radio \(5\) (medidas en metros). Un dron está en el punto \(Q=(4,2,15)\).

**(a)** ¿El dron está dentro de la esfera, sobre ella o fuera? Justifica. (5 puntos)

**(b)** ¿Cuál es la distancia mínima del dron a la cúpula? (7 puntos)

**(c)** ¿Cuáles son las coordenadas del punto de la cúpula más cercano al dron? (8 puntos)

## Problema 5 (20 puntos)

Sea \(f\colon\mathbb{R}\to\mathbb{R}\) una función y sea \(G=\{(x,f(x)) : x\in\mathbb{R}\}\) su gráfica.

**(a)** Demuestra que si \(G\) es simétrica respecto al eje \(y\), entonces \(f(-x)=f(x)\) para todo \(x\). (10 puntos)

**(b)** ¿Puede \(G\) ser simétrica respecto al eje \(x\)? Justifica tu respuesta e interprétala geométricamente. (10 puntos)

<!-- RESPUESTAS -->

En cada paso se indica entre corchetes la categoría de la taxonomía MATH que se pone en juego. **Grupo A:** conocimiento factual, comprensión, uso rutinario de procedimientos. **Grupo B:** transferencia de información, aplicación en situaciones nuevas. **Grupo C:** justificar e interpretar, implicaciones, conjeturas y comparaciones, evaluación.

| Problema | Categoría predominante | Grupo | Puntos |
|---|---|---|---|
| 1 | Conocimiento factual | A | 20 |
| 2 | Uso rutinario de procedimientos | A | 20 |
| 3 | Transferencia de información | B | 20 |
| 4 | Aplicación en situaciones nuevas | B | 20 |
| 5 | Justificar e interpretar | C | 20 |

La categoría de un problema depende de lo practicado en clase: si un problema idéntico se resolvió en el aula, baja a uso rutinario.

## Problema 1

**(a) 10 puntos.** {{Conocimiento factual}} Recordar la fórmula:

\[
d(P,Q)=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2+(z_2-z_1)^2}
\]

**(b) 10 puntos.**

- {{Conocimiento factual}} El plano \(xz\) es el plano \(y=0\); reflejar respecto a él cambia el signo de la coordenada \(y\). El simétrico es \((x,-y,z)\). (5 puntos)
- {{Comprensión}} El origen es el punto donde las tres coordenadas son cero; la simetría respecto a él cambia el signo de las tres. El simétrico es \((-x,-y,-z)\). Se puede explicar que el origen es el punto medio entre cada punto y su simétrico. (5 puntos)

## Problema 2

**(a) 5 puntos.** {{Uso rutinario}} Se sustituye en la fórmula:
\[
d(A,B)=\sqrt{(5-(-1))^2+(-2-2)^2}=\sqrt{36+16}=\sqrt{52}=2\sqrt{13}.
\]

**(b) 5 puntos.** {{Uso rutinario}} Punto medio \(=\left(\tfrac{-1+5}{2},\tfrac{2+(-2)}{2}\right)=(2,0)\).

**(c) 10 puntos.**

1. {{Comprensión}} «Equidistar» se traduce en \(d(P,A)=d(P,B)\) para \(P=(x,y)\). Se igualan los cuadrados para evitar raíces:
\[
(x+1)^2+(y-2)^2=(x-5)^2+(y+2)^2.
\]
2. {{Uso rutinario}} Se desarrolla: \(x^2+2x+1+y^2-4y+4=x^2-10x+25+y^2+4y+4\). Se cancelan \(x^2\) y \(y^2\) y se agrupa: \(12x-8y-24=0\), es decir, \(3x-2y-6=0\).
3. {{Comprensión}} Se interpreta: es la recta mediatriz del segmento \(AB\). Su pendiente es \(3/2\), y es perpendicular a \(AB\), cuya pendiente es \(\frac{-2-2}{5+1}=-\frac23\), porque \(\frac32\cdot\left(-\frac23\right)=-1\).
4. {{Uso rutinario}} Comprobación con el punto medio: \(3(2)-2(0)-6=0\). Se cumple.

## Problema 3

**(a) 8 puntos.** {{Transferencia de información: de lo simbólico a lo verbal}}

- La desigualdad \(x^2+y^2\le 9\) describe el disco cerrado de centro \((0,0)\) y radio \(3\), con todo su borde (la circunferencia).
- La desigualdad \(y>x\) describe el semiplano que queda arriba de la recta \(y=x\). La recta no pertenece al conjunto porque la desigualdad es estricta.
- \(S\) es la intersección: la mitad del disco que queda sobre la diagonal. Su arco de circunferencia sí pertenece a \(S\), salvo los dos extremos, que están sobre la recta; el diámetro sobre \(y=x\) no pertenece a \(S\). Por ejemplo, \((0,1)\in S\) y \((1,0)\notin S\).

**(b) 6 puntos.** {{Transferencia de información: de lo simbólico a lo gráfico}} El bosquejo muestra el disco de radio \(3\), la recta \(y=x\) trazada con línea punteada (no incluida) y sombreada la mitad superior izquierda. El arco se traza con línea continua y el diámetro con línea punteada.

**(c) 6 puntos.**

1. {{Comprensión}} La recta \(y=x\) pasa por el centro \((0,0)\), por lo que es un diámetro del disco y lo divide en dos mitades de la misma área.
2. {{Uso rutinario}} Área de \(S=\tfrac12\left(\pi\cdot 3^2\right)=\tfrac{9\pi}{2}\). Que la recta sea punteada no cambia el área, porque una recta tiene área cero.

## Problema 4

**(a) 5 puntos.**

1. {{Uso rutinario}} \(Q-C=(3,4,12)\). Entonces \(d(C,Q)=\sqrt{9+16+144}=\sqrt{169}=13\).
2. {{Comprensión}} Como \(13>5\) (el radio), el dron está fuera de la esfera.

**(b) 7 puntos.**

1. {{Aplicación en situaciones nuevas}} Se decide la estrategia: el punto de la esfera más cercano a un punto exterior está sobre el segmento \(CQ\).
2. {{Justificar e interpretar}} Se fundamenta con la desigualdad del triángulo: para cualquier punto \(R\) de la esfera, \(d(Q,R)\ge d(C,Q)-d(C,R)=13-5=8\), y la igualdad se da cuando \(R\) está sobre el segmento \(CQ\).
3. {{Aplicación en situaciones nuevas}} La distancia mínima es \(13-5=8\) metros.

**(c) 8 puntos.**

1. {{Aplicación en situaciones nuevas}} El punto buscado es el que está a distancia \(5\) de \(C\) en dirección de \(Q\):
\[
R=C+\tfrac{5}{13}(Q-C)=(1,-2,3)+\tfrac{5}{13}(3,4,12).
\]
2. {{Uso rutinario}} Se calcula: \(R=\left(1+\tfrac{15}{13},\,-2+\tfrac{20}{13},\,3+\tfrac{60}{13}\right)=\left(\tfrac{28}{13},-\tfrac{6}{13},\tfrac{99}{13}\right)\).
3. {{Evaluación: revisar el propio resultado}} Verificación: \(R-C=\left(\tfrac{15}{13},\tfrac{20}{13},\tfrac{60}{13}\right)\) tiene longitud \(\tfrac{\sqrt{225+400+3600}}{13}=\tfrac{65}{13}=5\), y \(Q-R=\left(\tfrac{24}{13},\tfrac{32}{13},\tfrac{96}{13}\right)\) tiene longitud \(\tfrac{\sqrt{576+1024+9216}}{13}=\tfrac{104}{13}=8\). Suman \(13\), así que \(R\) está sobre el segmento y sobre la esfera.

## Problema 5

**(a) 10 puntos.**

1. {{Comprensión}} «\(G\) simétrica respecto al eje \(y\)» significa: si \((x,y)\in G\), entonces \((-x,y)\in G\).
2. {{Justificar e interpretar}} Sea \(x\) cualquiera. Como \((x,f(x))\in G\), también \((-x,f(x))\in G\).
3. {{Justificar e interpretar}} Como \(f\) es una función, el único punto de \(G\) con primera coordenada \(-x\) es \((-x,f(-x))\). Por lo tanto \((-x,f(x))=(-x,f(-x))\), es decir, \(f(-x)=f(x)\). Esto vale para todo \(x\). \(\blacksquare\)

**(b) 10 puntos.**

1. {{Comprensión}} «\(G\) simétrica respecto al eje \(x\)» significa: si \((x,y)\in G\), entonces \((x,-y)\in G\).
2. {{Justificar e interpretar}} Para cualquier \(x\), los puntos \((x,f(x))\) y \((x,-f(x))\) están en \(G\) y tienen la misma primera coordenada. Como \(f\) es función, ambos son el mismo punto: \(f(x)=-f(x)\), de donde \(f(x)=0\).
3. {{Justificar e interpretar}} Respuesta: sí, pero solo la función constante cero, cuya gráfica es el propio eje \(x\).
4. {{Justificar e interpretar}} Interpretación geométrica: una función asigna un único valor a cada \(x\), así que toda recta vertical corta su gráfica en a lo más un punto. Una gráfica simétrica respecto al eje \(x\) tendría dos puntos \((x,y)\) y \((x,-y)\) sobre la misma recta vertical, salvo que \(y=0\).
