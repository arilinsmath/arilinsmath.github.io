#!/usr/bin/env python3
"""Genera la guía de colores de la taxonomía MATH: guia-colores-taxonomia-math.{tex,pdf,html}.
Usa la paleta de paleta.py. Uso: python3 examenes/guia-colores.py"""
import os, subprocess, html, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from paleta import CATS, COHERENCIA

LINEAS = {'factual': 'línea continua fina', 'comprension': 'línea punteada', 'rutinario': 'línea continua gruesa',
          'transferencia': 'línea discontinua (guiones)', 'aplicacion': 'línea doble', 'justificacion': 'guion y punto alternados',
          'implicaciones': 'línea ondulada', 'evaluacion': 'línea en zigzag', 'coherencia': 'subrayado de dos trazos cortos'}
GRUPOS = [('A', 'Conocimiento factual, comprensión y uso rutinario de procedimientos.'),
          ('B', 'Transferencia de información y aplicación en situaciones nuevas.'),
          ('C', 'Justificación e interpretación; implicaciones, conjeturas y comparaciones; evaluación.')]
SECUENCIA = [
 'Lee esta guía y, en cada problema del examen, piensa qué categorías debería mostrar una respuesta completa (el examen tiene un problema de cada tipo).',
 'Resuelve el examen por tu cuenta, sin ver las respuestas.',
 'Abre las respuestas. Cada paso está en un recuadro del color de su categoría y lleva su nombre entre corchetes.',
 'En tu propia hoja, colorea los pasos que coinciden con los de la solución modelo.',
 'Compara: los colores presentes son las categorías que tu respuesta pone en juego; los que faltan son las que debes hacer explícitas.',
 'Clasifica tu respuesta. Completa y correcta: muestra las categorías esperadas y llega al resultado. Incompleta: llega al resultado, pero le faltan categorías. Incorrecta: el resultado es erróneo o el procedimiento no es adecuado.',
 'Escribe una reflexión breve: ¿qué categorías estaban presentes y cuáles faltaron?, ¿cómo mejorarías la respuesta?',
]
NOTAS = [
 'Esta actividad no se califica: sirve para que juzgues la calidad de tu solución con criterios matemáticos, y no solo por si el resultado coincide.',
 'Un mismo paso puede mezclar más de una categoría; se colorea por la que predomina. La categoría depende de lo que hayas practicado: si el problema se parece a uno resuelto en clase, es uso rutinario; si no se parece a ninguno, es aplicación en situaciones nuevas.',
 'No dependas solo del color: cada recuadro lleva el nombre de la categoría. Si no distingues bien algunos colores, escribe el nombre o marca cada categoría con un tipo de línea distinto (última columna de la tabla).',
 'El color verde olivo no es una categoría de la taxonomía: se usa en tu propia hoja para el texto que da orden y sentido a la respuesta («Primero calculemos…», «Por lo tanto…»).',
]
# ejemplo breve (de la unidad 2 de Álgebra para Ingeniería)
EJEMPLO_ENUNCIADO = 'Resuelve \\(|x-2|\\ge3\\), expresa el conjunto solución con intervalos y represéntalo en la recta numérica.'
EJEMPLO = [
 ('comprension', 'Comprensión', '\\(|X|\\ge k\\) equivale a \\(X\\le-k\\) o \\(X\\ge k\\). Se escribe \\(x-2\\le-3\\) o \\(x-2\\ge3\\).'),
 ('rutinario', 'Uso rutinario', 'Se obtiene \\(x\\le-1\\) o \\(x\\ge5\\): el conjunto es \\((-\\infty,-1]\\cup[5,\\infty)\\).'),
 ('transferencia', 'Transferencia de información: de lo simbólico a lo gráfico', 'En la recta se marcan \\(-1\\) y \\(5\\) con círculos rellenos y se sombrean las semirrectas hacia la izquierda de \\(-1\\) y hacia la derecha de \\(5\\).'),
]
EJEMPLO_OBS = 'Un estudiante que solo escribiera «\\(x\\le-1\\) o \\(x\\ge5\\)» tendría el azul, pero no el rosa ni el morado: llegó al resultado sin explicar el paso de la desigualdad y sin la representación en la recta.'


def esc(s):
    return html.escape(s, quote=False)


def tex():
    L = []
    L.append(r'''\documentclass[11pt]{article}
\input{../notas/preambulo}
\usepackage{longtable,booktabs,calc}
\usepackage[most]{tcolorbox}
''')
    for k, n, g, c, b, f, *_ in list(CATS) + [COHERENCIA]:
        L.append('\\definecolor{lv%s}{HTML}{%s}\\definecolor{lv%sf}{HTML}{%s}\n' % (k, b, k, f))
    L.append(r'''\newtcolorbox{paso}[1]{enhanced jigsaw,breakable,sharp corners,boxrule=0.4pt,colframe=lv#1,colback=lv#1f,
  borderline west={2.4pt}{0pt}{lv#1},left=5pt,right=4pt,top=2pt,bottom=2pt,before skip=3pt,after skip=3pt}
\newcommand{\muestra}[1]{\fcolorbox{black!55}{lv#1}{\rule{0pt}{2.6ex}\hspace{2.2em}}}
\setcounter{secnumdepth}{0}
\curso{guia-colores}
\title{Guía de colores de la taxonomía MATH}
\author{Arilín Haro\\[2pt]\small Respuestas de los exámenes de unidad}
\date{}
\begin{document}
\maketitle
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}

En las respuestas de los exámenes, cada paso va en un recuadro del color de la categoría de la taxonomía MATH que pone en juego. Esta guía explica el código y cómo usarlo para autoevaluar tu propia solución.

\section*{1. Cómo se usa}
\begin{enumerate}
''')
    for s in SECUENCIA:
        L.append('\\item ' + s.replace('«', '\\guillemotleft{}').replace('»', '\\guillemotright{}') + '\n')
    L.append('\\end{enumerate}\n\n\\newpage\n\\section*{2. Los colores}\n')
    L.append('{\\small\\renewcommand{\\arraystretch}{1.35}\\begin{longtable}{@{}c>{\\raggedright\\arraybackslash}p{3.1cm}c>{\\raggedright\\arraybackslash}p{4.4cm}>{\\raggedright\\arraybackslash}p{2.6cm}@{}}\n')
    L.append('\\textbf{Color} & \\textbf{Categoría} & \\textbf{Grupo} & \\textbf{Qué haces} & \\textbf{Si no distingues colores}\\\\\\hline\\endhead\n')
    for k, n, g, c, b, f, que, ej in list(CATS) + [COHERENCIA]:
        L.append('\\muestra{%s} & \\textbf{%s}\\newline{\\scriptsize %s} & %s & %s\\newline{\\scriptsize\\emph{Ejemplo:} %s} & %s\\\\\\hline\n' % (k, n, c, g, que, ej, LINEAS[k]))
    L.append('\\end{longtable}}\n\n\\textbf{Los grupos.} ')
    L.append(' '.join('\\textbf{%s:} %s' % (g, d) for g, d in GRUPOS))
    L.append('\n\nLa taxonomía ordena las actividades por su naturaleza, no por su dificultad: en un extremo están las que admiten un enfoque superficial y en el otro las que exigen uno profundo.\n\n\\section*{3. Qué debes tener presente}\n\\begin{itemize}\n')
    for s in NOTAS:
        L.append('\\item ' + s.replace('«', '\\guillemotleft{}').replace('»', '\\guillemotright{}') + '\n')
    L.append('\\end{itemize}\n\n\\section*{4. Un ejemplo}\n\\textbf{Ejercicio.} ' + EJEMPLO_ENUNCIADO + '\n\n')
    for k, n, t in EJEMPLO:
        L.append('\\begin{paso}{%s}\n\\textbf{[%s]} %s\n\\end{paso}\n' % (k, n, t))
    L.append('\n' + EJEMPLO_OBS.replace('«', '\\guillemotleft{}').replace('»', '\\guillemotright{}') + '\n\n')
    L.append('\\section*{Referencia}\nSmith, G., Wood, L., Coupland, M., Stephenson, B., Crawford, K. y Ball, G. (1996). Constructing mathematical examinations to assess a range of knowledge and skills. \\emph{International Journal of Mathematical Education in Science and Technology, 27}(1), 65--77. \\url{https://doi.org/10.1080/0020739960270109}\n\n')
    L.append('Colores: paleta del material de Geometría Analítica I, usada igual en todos los cursos.\n\\end{document}\n')
    return ''.join(L).replace('¿', '?`').replace('¡', '!`')


def html_frag():
    H = ['<!-- Fragmento de la guía de colores de la taxonomía MATH. Mismo contenido que el .tex. -->\n']
    H.append('<p>En las respuestas de los exámenes, cada paso va en un recuadro del color de la categoría de la taxonomía MATH que pone en juego. Esta guía explica el código y cómo usarlo para autoevaluar tu propia solución.</p>\n')
    H.append('<h4>1. Cómo se usa</h4>\n<ol>\n' + ''.join('<li>%s</li>\n' % esc(s) for s in SECUENCIA) + '</ol>\n')
    H.append('<h4>2. Los colores</h4>\n<table>\n<tr><th>Color</th><th>Categoría</th><th>Grupo</th><th>Qué haces</th><th>Si no distingues colores</th></tr>\n')
    for k, n, g, c, b, f, que, ej in list(CATS) + [COHERENCIA]:
        H.append('<tr><td class="lvb-%s"><b>%s</b></td><td><b>%s</b></td><td>%s</td><td>%s<br><small><i>Ejemplo:</i> %s</small></td><td>%s</td></tr>\n' % (k, c, esc(n), g, esc(que), esc(ej), esc(LINEAS[k])))
    H.append('</table>\n<p><b>Los grupos.</b> ' + ' '.join('<b>%s:</b> %s' % (g, esc(d)) for g, d in GRUPOS) + '</p>\n')
    H.append('<p>La taxonomía ordena las actividades por su naturaleza, no por su dificultad: en un extremo están las que admiten un enfoque superficial y en el otro las que exigen uno profundo.</p>\n')
    H.append('<h4>3. Qué debes tener presente</h4>\n<ul>\n' + ''.join('<li>%s</li>\n' % esc(s) for s in NOTAS) + '</ul>\n')
    H.append('<h4>4. Un ejemplo</h4>\n<p><b>Ejercicio.</b> ' + EJEMPLO_ENUNCIADO + '</p>\n<ul class="lvlist">\n')
    for k, n, t in EJEMPLO:
        H.append('<li class="lv lv-%s"><span class="nivel">[%s]</span> %s</li>\n' % (k, esc(n), t))
    H.append('</ul>\n<p>' + EJEMPLO_OBS + '</p>\n')
    H.append('<h4>Referencia</h4>\n<ul>\n<li>Smith, G., Wood, L., Coupland, M., Stephenson, B., Crawford, K. y Ball, G. (1996). Constructing mathematical examinations to assess a range of knowledge and skills. <i>International Journal of Mathematical Education in Science and Technology, 27</i>(1), 65–77. <a href="https://doi.org/10.1080/0020739960270109" target="_blank" rel="noopener">doi.org/10.1080/0020739960270109</a></li>\n</ul>\n')
    H.append('<p class="nbsrc">Colores: paleta del material de Geometría Analítica I, usada igual en todos los cursos.</p>\n')
    return ''.join(H)


if __name__ == '__main__':
    base = os.path.join(HERE, 'guia-colores-taxonomia-math')
    open(base + '.tex', 'w', encoding='utf-8').write(tex())
    motor = 'lualatex' if subprocess.run(['kpsewhich', 'luaotfload-main.lua'], capture_output=True, text=True).stdout.strip() else 'xelatex'
    for _ in range(2):
        p = subprocess.run([motor, '-interaction=nonstopmode', '-halt-on-error', os.path.basename(base) + '.tex'], cwd=HERE, capture_output=True, text=True)
        if p.returncode:
            print(p.stdout[-2000:]); raise SystemExit('Falló la compilación')
    for ext in ('aux', 'log', 'out', 'toc'):
        f = base + '.' + ext
        if os.path.exists(f): os.remove(f)
    open(base + '.html', 'w', encoding='utf-8').write(html_frag())
    print('ok guia-colores-taxonomia-math', motor)
