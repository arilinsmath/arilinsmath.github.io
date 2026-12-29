# Convenciones de las notas de los videos

Notas escritas de los videos de los cursos de Arilín Haro que aparecen en su página personal (https://arilinsmath.github.io/#cursos): Álgebra Superior I y II, Álgebra para Física, Geometría Analítica I, Teoría de grupos, LaTeX en Overleaf y Evaluación (curso de matemática educativa, sin videos: sus notas parten del temario y llevan explicaciones y ejemplos). Este archivo es la referencia para que todas las notas sean consistentes; léelo, y lee las notas ya hechas del mismo curso, antes de escribir una nueva.

## Archivos de cada nota

Cada nota vive en `notas/<curso>/`, donde `<curso>` es el identificador del curso en la página (`algebra-superior-1`, `algebra-superior-2`, `algebra-fisica`, `geometria-analitica-1`, `teoria-de-grupos`, `latex-en-overleaf`, `evaluacion`; `python3 tools/nueva-nota.py cursos` los lista con sus unidades, temas y videos). Todos los archivos de una nota comparten el nombre base (el *slug*: minúsculas, sin acentos, con guiones):

- `<slug>.tex`: fuente en LaTeX. Empieza con `\documentclass[11pt]{article}`, define `\videoid{...}` (identificador del video de YouTube), hace `\input{../preambulo}` y declara `\curso{<curso>}` y `\unidad{u}{n}`.
- `<slug>.pdf`: PDF compilado con LuaLaTeX (`latexmk -lualatex <slug>.tex`, desde `notas/<curso>/`).
- `<slug>.html`: fragmento HTML que la página carga al desplegar las notas.
- Si un tema tiene varios videos con notas, el segundo lleva el sufijo `-2`, el tercero `-3`, etc.
- `notas/preambulo.tex`: paquetes, colores, entornos de enunciados (`defn`, `prop`, `teo`, `lema`, `cor`, `ejem`) y entorno `erratas`, compartidos por todas las notas. Un cambio de estilo se hace ahí, una sola vez.

Un mismo video puede aparecer en dos cursos (por ejemplo, Álgebra Superior I y Álgebra para Física comparten videos). La nota se escribe una vez, en el curso donde se pidió; si se quiere también en el otro, se copia a la otra carpeta con su propia numeración.

## Notas de temas sin video (curso Evaluación)

El curso `evaluacion` no tiene videos: las notas se escriben desde el temario, con explicaciones y ejemplos, y las ideas son de la autora (no se marcan «Comentario» ni hay erratas). `crear` sin `--video-id` (pero con `--unidad`) usa las plantillas `nota-sin-video.*`; `enganchar` sin `\videoid` exige `--tema` y registra la nota con `"video": 0` (en la página: botón «Notas del tema»). Las referencias bibliográficas van al final de la nota.

**Ejemplos y fuentes.** Cada nota procura incluir todas las definiciones y referencias pertinentes (verificadas en la web cuando se puede). Los ejemplos pueden venir de los temas y materiales de Arilín o de las propias fuentes citadas, aunque sean de otro grado escolar o de otra materia. Siempre que se pueda, la nota lleva al menos un ejemplo de matemáticas, además de los de otras materias.

## Cómo se engancha una nota a la página

La página se genera con `fuente/build.py` a partir de `fuente/courses.json`. Las notas publicadas se registran en `notas/notas.json`:

```
{"curso": "algebra-superior-1", "unidad": 1, "tema": "Proposiciones, conectores y cuantificadores.", "video": 1, "slug": "proposiciones"}
```

`tema` es el título exacto del tema en el curso y `video` el número del video dentro del tema (en el orden de los botones de video). `build.py` agrega al tema el botón desplegable «Notas del video» con la etiqueta del video correspondiente y el botón «PDF». Las fórmulas del fragmento HTML usan `\( ... \)` y `\[ ... \]` y se dibujan con KaTeX al abrir las notas. `tools/nueva-nota.py enganchar` hace todo esto (deduce el tema y el número de video a partir del `\videoid`) y reconstruye `index.html`.

## Pasos para una nota nueva

1. Leer este archivo y las notas ya hechas del curso (`.tex`) para reutilizar notación y estilo.
2. Obtener del video la transcripción y capturas de lo que se escribe o dibuja en pantalla. `python3 tools/nueva-nota.py buscar --video-id ID` dice en qué curso, unidad y tema está.
3. `python3 tools/nueva-nota.py crear --curso ... --slug ... --titulo ... --video-id ...` crea el `.tex` y el `.html` desde `tools/plantillas/` con el número de enunciado que toca. Si el video no es de Arilín, usar `--credito "video de Nombre Apellido, "`.
4. Escribir el contenido del `.tex` y del `.html` (las figuras en TikZ y en SVG) y compilar el PDF con LuaLaTeX.
5. `python3 tools/verificar-notas.py --compilar` debe terminar sin errores.
6. **Borrador:** mostrar a Arilín el PDF y una captura de cómo se ve en la página, y esperar su aprobación. Nada se sube a `main` antes.
7. Con la aprobación: `python3 tools/nueva-nota.py enganchar --curso ... --slug ...`, verificar de nuevo, subir a `main` y comprobar la página en línea.

## Figuras

Las figuras de las notas de Álgebra para Ingeniería se definen una sola vez en `tools/figuras-aing.py` (con la biblioteca `tools/figuras.py`), que escribe el TikZ en el `.tex` y el SVG en el `.html` entre marcas `% <fig:id>` y `<!-- fig:id -->`. Para cambiar una figura se edita ahí y se vuelve a ejecutar `python3 tools/figuras-aing.py` (o `--solo id`) y se recompila el PDF.

## Numeración de enunciados por unidad

Definiciones, proposiciones, teoremas, lemas y corolarios comparten **un solo contador por curso y unidad** (1.1, 1.2, ...), para poder hacer referencias cruzadas. La unidad es la del curso en la página (Unidad 1, 2, ... en el orden en que aparecen). `crear` calcula el primer número libre; las notas de una unidad deben escribirse en el orden del curso, y si se escribe una nota intermedia después, hay que renumerar las que le siguen. Los ejemplos (`ejem`) no usan este contador.

Tabla generada por `crear` y `enganchar` (no editar a mano; las notas sin enganchar aparecen como «borrador»):

<!-- tabla-numeracion -->
| Curso | Unidad | Notas (en orden) | Siguiente libre |
|---|---|---|---|
| Álgebra para Ingeniería | 1. Trigonometría | `funciones-angulo-cualquiera` (Video 0; 1.1 a 1.6), `signos-cuadrantes` (Video 0; 1.7 a 1.10), `identidades-trigonometricas` (Video 0; 1.11 a 1.17), `teorema-de-pitagoras` (Video 0; 1.18 a 1.21), `ecuaciones-trigonometricas` (Video 0; 1.22), `trigonometria-triangulos-rectangulos` (Video 0; 1.23 a 1.25), `angulos-notables` (Video 0; 1.26), `leyes-senos-cosenos` (Video 0; 1.27 a 1.29) | 1.30 |
| Álgebra para Ingeniería | 2. Números reales | `numeros-naturales` (Video 0; 2.1 a 2.4), `numeros-enteros` (Video 0; 2.5 a 2.8), `numeros-racionales` (Video 0; 2.9 a 2.12), `numeros-reales` (Video 0; 2.13 a 2.19) | 2.20 |
| Álgebra para Ingeniería | 3. Números complejos | `complejos-rectangular` (Video 0; 3.1 a 3.4), `complejos-polar` (Video 0; 3.5 a 3.8), `complejos-exponencial` (Video 0; 3.9 a 3.11), `complejos-ecuaciones` (Video 0; 3.12) | 3.13 |
| Álgebra para Ingeniería | 4. Polinomios | `polinomios-definicion` (Video 0; 4.1 a 4.3), `polinomios-division` (Video 0; 4.4 a 4.6), `polinomios-raices` (Video 0; 4.7 a 4.10), `polinomios-metodos` (Video 0; 4.11 a 4.12) | 4.13 |
| Álgebra para Ingeniería | 5. Sistemas de ecuaciones | `sistemas-lineales-clasificacion` (Video 0; 5.1 a 5.6), `sistemas-gauss` (Video 0; 5.7 a 5.10), `sistemas-aplicaciones` (Video 0; sin enunciados) | 5.11 |
| Álgebra para Ingeniería | 6. Matrices y determinantes | `matrices-definicion` (Video 0; 6.1 a 6.5), `matrices-inversa` (Video 0; 6.6 a 6.7), `matrices-ecuaciones` (Video 0; 6.8), `matrices-triangulares-traza` (Video 0; 6.9 a 6.12), `matrices-transpuesta-potencias` (Video 0; 6.13 a 6.20), `determinantes` (Video 0; 6.21 a 6.23), `matrices-adjunta-cramer` (Video 0; 6.24 a 6.26) | 6.27 |
| Evaluación en la enseñanza de las matemáticas | 1. Tipos de evaluación | `evaluacion-diagnostica` (Video 0; 1.1 a 1.3), `evaluacion-formativa-sumativa` (Video 0; 1.4 a 1.8), `evaluacion-para-el-aprendizaje` (Video 0; 1.9 a 1.13), `evaluacion-autentica-desempeno` (Video 0; 1.14 a 1.19) | 1.20 |
| Evaluación en la enseñanza de las matemáticas | 2. Teorías para identificar niveles de aprendizaje en matemáticas | `taxonomia-bloom-revisada` (Video 0; 2.1 a 2.5), `taxonomia-math` (Video 0; 2.6 a 2.9), `teoria-apoe` (Video 0; 2.10 a 2.15) | 2.16 |
| Evaluación en la enseñanza de las matemáticas | 3. Autoevaluación como herramienta metacognitiva | `principios-autoevaluacion` (Video 0; 3.1 a 3.5), `instrumentos-autorreflexion` (Video 0; 3.6 a 3.11), `autoevaluacion-resolucion-problemas` (Video 0; 3.12 a 3.16), `autonomia-agencia-estudiantil` (Video 0; 3.17 a 3.22) | 3.23 |
| Evaluación en la enseñanza de las matemáticas | 4. Diseño de actividades evaluativas alineadas al currículo y contexto | `criterios-instrumentos-coherentes` (Video 0; 4.1 a 4.7), `evaluacion-secuencias-didacticas` (Video 0; 4.8 a 4.12), `evaluacion-ejes-articuladores-nem` (Video 0; 4.13 a 4.18) | 4.19 |
| Fundamentos de la matemática educativa | 1. La matemática educativa como disciplina científica | `que-es-matematica-educativa` (Video 0; 1.1 a 1.2), `diferencias-disciplinas` (Video 0; 1.3 a 1.5), `objeto-estudio` (Video 0; 1.6 a 1.7), `campo-interdisciplinario` (Video 0; 1.8), `origen-desarrollo-historico` (Video 0; sin enunciados), `investigacion-ensenanza-aprendizaje` (Video 0; 1.9 a 1.10), `comunidades-revistas-asociaciones` (Video 0; 1.11) | 1.12 |
| Fundamentos de la matemática educativa | 2. Fundamentos epistemológicos y filosóficos | `naturaleza-conocimiento-matematico` (Video 0; 2.1 a 2.3), `hacer-matematicas` (Video 0; 2.4 a 2.6), `epistemologia-matematica-educativa` (Video 0; 2.7 a 2.12), `conocimiento-escolar-ensenado` (Video 0; 2.13 a 2.15), `problemas-transposicion` (Video 0; 2.16 a 2.18), `concepciones-construccion-conocimiento` (Video 0; 2.19 a 2.21), `epistemologia-genetica-piaget` (Video 0; 2.22 a 2.26), `conductismo` (Video 0; 2.27 a 2.31), `constructivismo` (Video 0; 2.32 a 2.35), `aprendizaje-significativo` (Video 0; 2.36 a 2.39), `epistemologia-ensenanza-aprendizaje` (Video 0; 2.40 a 2.41) | 2.42 |
| Fundamentos de la matemática educativa | 3. Principales teorías de la matemática educativa | `teoria-situaciones-didacticas` (Video 0; 3.1 a 3.7), `contrato-didactico` (Video 0; 3.8 a 3.11), `teoria-antropologica-didactico` (Video 0; 3.12 a 3.15), `campos-conceptuales-vergnaud` (Video 0; 3.16 a 3.19), `educacion-matematica-realista` (Video 0; 3.20 a 3.25), `enfoque-ontosemiotico` (Video 0; 3.26 a 3.32), `socioepistemologia` (Video 0; 3.33 a 3.39), `teoria-actividad` (Video 0; 3.40 a 3.43) | 3.44 |
| Fundamentos de la matemática educativa | 4. Procesos cognitivos y aprendizaje matemático | `formacion-conceptos-matematicos` (Video 0; 4.1 a 4.4), `imagen-conceptual` (Video 0; 4.5 a 4.8), `representaciones-registros-duval` (Video 0; 4.9 a 4.13), `semiotica-educacion-matematica` (Video 0; 4.14 a 4.18), `visualizacion` (Video 0; 4.19 a 4.20), `razonamiento-argumentacion` (Video 0; 4.21 a 4.24), `resolucion-problemas` (Video 0; 4.25 a 4.28), `obstaculos-epistemologicos-didacticos` (Video 0; 4.29 a 4.32), `errores-concepciones-erroneas` (Video 0; 4.33 a 4.34), `concepciones-conocimientos-previos` (Video 0; 4.35 a 4.37), `conflictos-cognitivos` (Video 0; 4.38 a 4.40), `desarrollo-pensamiento-matematico` (Video 0; 4.41 a 4.43), `afecto-creencias-ansiedad` (Video 0; 4.44 a 4.48), `identidad-matematica` (Video 0; 4.49 a 4.52) | 4.53 |
| Fundamentos de la matemática educativa | 5. El conocimiento matemático en los procesos de enseñanza | `conocimiento-matematico-ensenanza` (Video 0; 5.1 a 5.4), `conocimiento-contenido-pck` (Video 0; 5.5 a 5.7), `mtsk` (Video 0; 5.8 a 5.10), `diseno-analisis-tareas` (Video 0; 5.11 a 5.14), `interacciones-aula` (Video 0; 5.15 a 5.17), `discurso-argumentacion` (Video 0; 5.18 a 5.20), `evaluacion-aprendizajes` (Video 0; 5.21 a 5.23), `tecnologias-ensenanza` (Video 0; 5.24 a 5.26) | 5.27 |
| Fundamentos de la matemática educativa | 6. Metodología de investigación en matemática educativa | `que-es-investigar` (Video 0; 6.1 a 6.2), `problemas-preguntas-investigacion` (Video 0; 6.3 a 6.5), `problema-marco-metodologia` (Video 0; 6.6 a 6.8), `enfoques-cualitativo-cuantitativo-mixto` (Video 0; 6.9 a 6.11), `estudios-de-caso` (Video 0; 6.12 a 6.14), `experimentacion-disenos-didacticos` (Video 0; 6.15 a 6.17), `entrevistas-cuestionarios-observacion` (Video 0; 6.18 a 6.20), `analisis-producciones-estudiantes` (Video 0; 6.21 a 6.22), `analisis-libros-texto-curriculares` (Video 0; 6.23 a 6.25), `validez-confiabilidad-rigor` (Video 0; 6.26 a 6.29) | 6.30 |
| Fundamentos de la matemática educativa | 7. Tendencias y perspectivas contemporáneas | `educacion-matematica-critica` (Video 0; 7.1 a 7.3), `perspectivas-socioculturales` (Video 0; 7.4 a 7.5), `educacion-matematica-inclusiva` (Video 0; 7.6 a 7.7), `genero-matematicas` (Video 0; 7.8 a 7.10), `etnomatematica` (Video 0; 7.11 a 7.12), `justicia-social` (Video 0; 7.13 a 7.14), `divulgacion-cpc` (Video 0; 7.15 a 7.17), `entornos-digitales` (Video 0; 7.18 a 7.19), `inteligencia-artificial` (Video 0; 7.20 a 7.21) | 7.22 |
| Introducción a la investigación en matemática educativa | 1. ¿Qué es la Matemática Educativa como campo de investigación? | `naturaleza-matematica-educativa` (Video 0; 1.1 a 1.2), `ensenar-vs-investigar` (Video 0; 1.3 a 1.5), `problemas-centrales-campo` (Video 0; 1.6 a 1.7), `relacion-otras-disciplinas` (Video 0; 1.8 a 1.9) | 1.10 |
| Introducción a la investigación en matemática educativa | 2. Líneas de investigación en matemática educativa | `lineas-investigacion` (Video 0; 2.1 a 2.2), `tendencias-actuales` (Video 0; 2.3 a 2.4) | 2.5 |
| Introducción a la investigación en matemática educativa | 3. Ecosistema de publicación académica | `revistas-espanol` (Video 0; 3.1 a 3.2), `revistas-ingles` (Video 0; 3.3 a 3.4), `indices-bases-datos` (Video 0; 3.5 a 3.6) | 3.7 |
| Introducción a la investigación en matemática educativa | 4. Tipos de investigación: teórica y empírica | `investigacion-teorica` (Video 0; 4.1 a 4.2), `investigacion-empirica` (Video 0; 4.3 a 4.4), `diferencias-alcances-limitaciones` (Video 0; 4.5 a 4.6) | 4.7 |
| Introducción a la investigación en matemática educativa | 5. Preguntas de investigación | `caracteristicas-buena-pregunta` (Video 0; 5.1 a 5.2), `tipos-de-preguntas` (Video 0; 5.3 a 5.5), `problema-objetivos-preguntas` (Video 0; 5.6 a 5.7) | 5.8 |
| Introducción a la investigación en matemática educativa | 6. ¿Cómo responder preguntas de investigación? | `diseno-metodologico` (Video 0; 6.1 a 6.2), `pregunta-metodo-evidencia` (Video 0; 6.3 a 6.4), `validez-confiabilidad-basicas` (Video 0; 6.5 a 6.6) | 6.7 |
| Introducción a la investigación en matemática educativa | 7. Revisión bibliográfica | `tipos-de-revision` (Video 0; 7.1 a 7.2), `estrategias-de-busqueda` (Video 0; 7.3 a 7.4), `lectura-critica-articulos` (Video 0; 7.5 a 7.6), `gestion-referencias` (Video 0; 7.7 a 7.8) | 7.9 |
| Introducción a la investigación en matemática educativa | 8. Estructura de un artículo de investigación | `introduccion-articulo` (Video 0; 8.1 a 8.2), `marco-teorico-articulo` (Video 0; 8.3 a 8.4), `metodo-articulo` (Video 0; 8.5 a 8.6), `resultados-articulo` (Video 0; 8.7), `discusion-articulo` (Video 0; 8.8 a 8.9), `funcion-secciones` (Video 0; 8.10), `coherencia-interna` (Video 0; 8.11 a 8.12) | 8.13 |
| Introducción a la investigación en matemática educativa | 9. Método, implementación y evidencias | `diseno-intervencion` (Video 0; 9.1 a 9.2), `implementacion-evidencias` (Video 0; 9.3 a 9.4) | 9.5 |
| LaTeX en Overleaf | 2. Por temas | `documentos-largos` (Video 0; 2.1 a 2.4) | 2.5 |
<!-- /tabla-numeracion -->

## Notación

- Conjuntos de números: \(\mathbb{N}\) (naturales, empezando en 0 o en 1 según lo diga el video; aclararlo en la nota), \(\mathbb{Z}\), \(\mathbb{Q}\), \(\mathbb{R}\), \(\mathbb{C}\).
- Lógica: conectores \(\neg\), \(\wedge\), \(\vee\), \(\Rightarrow\), \(\Leftrightarrow\); cuantificadores \(\forall\), \(\exists\).
- Conjuntos: complemento \(A^c\), diferencia \(A\setminus B\), conjunto potencia \(\mathcal{P}(A)\), producto cartesiano \(A\times B\).
- Funciones: \(f\colon A\to B\); imagen \(f(A)\), preimagen \(f^{-1}(B)\); composición \(g\circ f\).
- Congruencias: \(a\equiv b \pmod n\); enteros módulo \(n\): \(\mathbb{Z}_n\).
- Geometría analítica: vectores en negrita en el PDF (\(\mathbf{v}\)) y en el HTML; producto punto \(\mathbf{u}\cdot\mathbf{v}\), producto cruz \(\mathbf{u}\times\mathbf{v}\).
- Se usa la notación del video. Cuando una nota introduzca notación nueva, agregarla aquí.

## Estilo

- Las notas siguen el video: no agregan resultados ni demostraciones que no estén en él. Si se agrega un comentario propio, se marca como «Comentario» (`\paragraph{Comentario.}` en el `.tex`, `<p class="com"><b>Comentario.</b> ...</p>` en el `.html`).
- Enunciados numerados: en el `.tex` con `defn`, `prop`, `teo`, `lema`, `cor` (se numeran solos, `u.n`; se pueden etiquetar con `\label` y citar con `\ref`). En el `.html` la etiqueta se escribe a mano: `<div class="def"><b>Definición 1.5 (nombre).</b> ...</div>` y `<div class="thm"><b>Proposición 1.6.</b> <i>enunciado</i></div>`. Tipos y números deben coincidir en PDF y HTML. Las demostraciones usan `proof` en el `.tex` y `<p><i>Demostración.</i> ... ∎</p>` en el `.html`.
- Ejemplos: `\begin{ejem}` en el `.tex` y `<div class="ej"><b>Ejemplo.</b> ...</div>` en el `.html`.
- Figuras: TikZ en el PDF y SVG en el HTML, con los mismos colores de la página: `tinta`, `oro`, `verdeazul` y `rosa` (en SVG, clases `s-...` para trazos y `t-...` para texto o relleno).
- En el `.tex`, el signo ¿ se escribe con la ligadura `?``, y las comillas latinas con `\guillemotleft{}` y `\guillemotright{}` (escritos directamente salen mal en el PDF). En el `.html` se escriben ¿ « » normales.
- `verificar-notas.py --compilar` compila en una copia aparte y **no** actualiza el `.pdf` del repositorio: después de cualquier cambio al `.tex` hay que recompilar el PDF (`latexmk -lualatex <slug>.tex` en `notas/<curso>/`) antes de subirlo.
- Las notas están en español (también en la versión en inglés de la página).

## Observaciones y erratas del video

La sección «Observaciones y erratas del video» **solo aparece si hay algún error que señalar**; si no hay, no se agrega nada ni se deja el título vacío.

- La transcripción automática de YouTube se equivoca con los términos matemáticos. Lo que parezca un error de la explicación se confirma con Arilín antes de publicarlo como errata.
- En LaTeX:

  ```
  \begin{erratas}
    \errata{203}{3:23}{Se dice ..., pero debe decir ...}
  \end{erratas}
  ```

  El primer argumento son los segundos (el enlace lleva al minuto exacto del video), el segundo es la marca visible y el tercero es el texto.
- En HTML, al final del fragmento:

  ```
  <div class="erratas"><h4>Observaciones y erratas del video</h4><ul>
    <li><a href="https://www.youtube.com/watch?v=ID&amp;t=203" target="_blank" rel="noopener">3:23</a> Se dice ..., pero debe decir ...</li>
  </ul></div>
  ```

## Encabezado y pie de los imprimibles
Todo PDF que sale de `notas/preambulo.tex` (notas, exámenes, guía de colores) lleva en el encabezado el logo de la página (`notas/logo-pdf.png`) y «Arilín Haro · Arilín's Math World», y en el pie `arilinsmath.github.io` y el número de página. No hay que hacer nada en cada nota: viene del preámbulo. Los PDF de `recursos/` que no se generan aquí se sellan con el mismo encabezado (se reduce la página al 88 % y se superpone la marca). Los juegos imprimibles de la página (`printGame` en `fuente/template.html`) usan el mismo encabezado.
