#!/usr/bin/env python3
"""Genera, a partir de examenes/<curso>/unidad-N.md, las dos versiones de cada examen:
  unidad-N-examen.{tex,pdf,html}  y  unidad-N-respuestas.{tex,pdf,html}
Mismo estilo que las notas de los cursos (usa notas/preambulo.tex).
El .md tiene un encabezado (unidad, titulo), el examen, la línea  <!-- RESPUESTAS -->  y la clave.
Math: \\( ... \\) y \\[ ... \\] (igual que las notas). Nivel MATH de un paso: {{Comprensión}}.
Uso:  python3 examenes/construir.py geometria-analitica-1 [N ...]
Se compila con xelatex si LuaLaTeX no está disponible (el PDF sale igual con lmodern)."""
import os, re, subprocess, sys, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CURSOS = {'geometria-analitica-1': 'Geometría analítica 1', 'algebra-ingenieria': 'Álgebra para Ingeniería', 'algebra-superior-2': 'Álgebra Superior II'}
FM = '-f markdown+tex_math_single_backslash-smart'


def pandoc(texto, fmt, extra=()):
    p = subprocess.run(['pandoc', *FM.split(), '-t', fmt, *extra], input=texto, capture_output=True, text=True)
    if p.returncode:
        raise SystemExit(p.stderr)
    return p.stdout


def partir(ruta):
    s = open(ruta, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', s, re.S)
    meta = dict(l.split(': ', 1) for l in m.group(1).split('\n'))
    ex, rs = s[m.end():].split('<!-- RESPUESTAS -->')
    return meta, ex.strip() + '\n', rs.strip() + '\n'


def a_tex(md):
    md = re.sub(r'\{\{(.+?)\}\}', r'\\nivel{\1}', md)
    t = pandoc(md, 'latex', ['--shift-heading-level-by=-1'])
    return (t.replace('«', r'\guillemotleft{}').replace('»', r'\guillemotright{}')
             .replace('¿', '?`').replace('¡', '!`'))


def a_html(md):
    md = re.sub(r'\{\{(.+?)\}\}', r'<span class="nivel">[\1]</span>', md)
    h = pandoc(md, 'html', ['--shift-heading-level-by=2', '--wrap=none', '--mathjax'])
    h = re.sub(r'<colgroup>.*?</colgroup>\s*', '', h, flags=re.S)
    h = re.sub(r' style="[^"]*"', '', h)
    return h


WRAP = r'''\documentclass[11pt]{article}
\input{../../notas/preambulo}
\usepackage{longtable,booktabs,calc}
\providecommand{\tightlist}{\setlength{\itemsep}{2pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
\setcounter{secnumdepth}{0}
\newcommand{\nivel}[1]{\textbf{\textcolor{verdeazul}{[#1]}}\,}
\curso{%(curso)s}
\title{%(titulo)s}
\author{Arilín Haro\\[2pt]\small %(fac)s, UNAM}
\date{}
\begin{document}
\maketitle
{\small\noindent %(nota)s\par}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
%(nombre)s
%(cuerpo)s
\end{document}
'''
NOMBRE = (r'\bigskip\par\noindent Nombre: \underline{\hspace{6cm}}\quad Grupo: \underline{\hspace{1.6cm}}'
          r'\quad Fecha: \underline{\hspace{2.2cm}}\par\medskip' + '\n')


def construir(curso, n):
    d = os.path.join(HERE, curso)
    meta, ex, rs = partir(os.path.join(d, 'unidad-%d.md' % n))
    uni = 'Unidad %d. %s' % (n, meta['titulo'])
    for clave, titulo, md, nombre, nota in (
        ('examen', 'Examen de la Unidad %d' % n, ex, NOMBRE,
         '%s, %s. Examen de la unidad, con cinco problemas que cubren categorías distintas de la taxonomía MATH.' % (CURSOS[curso], uni)),
        ('respuestas', 'Respuestas del examen de la Unidad %d' % n, rs, '',
         '%s, %s. Clave con procedimientos completos; cada paso indica la categoría de la taxonomía MATH que se alcanza.' % (CURSOS[curso], uni))):
        base = os.path.join(d, 'unidad-%d-%s' % (n, clave))
        tex = WRAP % dict(curso=curso, titulo=titulo, nota=nota, nombre=nombre, fac=('Facultad de Ingeniería' if 'ingenieria' in curso else 'Facultad de Ciencias'), cuerpo=a_tex(md))
        open(base + '.tex', 'w', encoding='utf-8').write(tex)
        motor = 'lualatex' if subprocess.run(['kpsewhich', 'luaotfload-main.lua'], capture_output=True, text=True).stdout.strip() else 'xelatex'
        for _ in range(2):
            p = subprocess.run([motor, '-interaction=nonstopmode', '-halt-on-error', os.path.basename(base) + '.tex'],
                               cwd=d, capture_output=True, text=True)
            if p.returncode:
                print(p.stdout[-1500:]); raise SystemExit('Falló la compilación de ' + base)
        for ext in ('aux', 'log', 'out', 'toc'):
            f = base + '.' + ext
            if os.path.exists(f): os.remove(f)
        h = '<!-- Fragmento de %s (curso %s). Mismo contenido que el .tex. -->\n' % (os.path.basename(base), curso) + a_html(md)
        open(base + '.html', 'w', encoding='utf-8').write(h)
        print('ok', os.path.relpath(base, HERE), motor)


if __name__ == '__main__':
    curso = sys.argv[1]
    ns = [int(x) for x in sys.argv[2:]] or [1, 2, 3, 4, 5]
    for n in ns:
        construir(curso, n)
