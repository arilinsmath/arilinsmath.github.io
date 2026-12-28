#!/usr/bin/env python3
"""Figuras de las notas de Álgebra para Ingeniería (una sola definición para TikZ y SVG).

  python3 tools/figuras-aing.py            # inserta o actualiza las figuras en los .tex y .html
  python3 tools/figuras-aing.py --solo id  # solo una figura

Cada figura queda entre marcas  % <fig:id> ... % </fig:id>  (tex)  y  <!-- fig:id --> ... <!-- /fig:id -->  (html),
así que volver a ejecutar el script la reemplaza sin duplicarla.
"""
import math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from figuras import Fig

RAIZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'notas', 'algebra-ingenieria')
R = math.radians
FIGS = []


def figura(id, nota, antes, alt, cap):
    def deco(fn):
        FIGS.append((id, nota, antes, alt, cap, fn))
        return fn
    return deco


# ---------------------------------------------------------------- Unidad 1
@figura('circulo-identidad', 'identidades-trigonometricas', None,
        'Círculo unitario con el triángulo rectángulo de catetos coseno y seno e hipotenusa 1',
        'En el círculo unitario, el triángulo de catetos cos θ y sen θ e hipotenusa 1 da cos² θ + sen² θ = 1.')
def _():
    f = Fig(-1.45, 1.6, -1.3, 1.3, ux=1.6)
    f.line((-1.3, 0), (1.35, 0), arrow=True); f.line((0, -1.25), (0, 1.25), arrow=True)
    f.circle((0, 0), 1, c='gris')
    t = R(35); P = (math.cos(t), math.sin(t))
    f.poly([(0, 0), (P[0], 0), P], fill='verdeazul', op=0.12, stroke=False)
    f.line((0, 0), (P[0], 0), c='verdeazul', w=1.8); f.line((P[0], 0), P, c='rosa', w=1.8); f.line((0, 0), P, c='oro', w=1.8)
    f.arc((0, 0), 0.28, 0, 35, c='tinta')
    f.dot(P, 'oro')
    f.text((P[0] / 2, 0), ('$\\cos\\theta$', 'cos θ'), 'b', 'verdeazul')
    f.text((P[0], P[1] / 2), ('$\\operatorname{sen}\\theta$', 'sen θ'), 'r', 'rosa')
    f.text((P[0] / 2 - 0.02, P[1] / 2), '1', 'al', 'oro')
    f.text((0.36, 0.1), ('$\\theta$', 'θ'), 'ar')
    f.text(P, '$P$', 'ar')
    return f


@figura('ecuacion-seno', 'ecuaciones-trigonometricas', 'Aplicación: Instantes',
        'Gráfica de la función seno con la recta y = 1/2 que la corta en π/6 y 5π/6',
        'La recta y = 1/2 corta la gráfica de y = sen x en dos puntos del primer ciclo: x = π/6 y x = 5π/6.')
def _():
    f = Fig(-0.9, 6.9, -1.45, 1.45, ux=0.85, uy=1.0)
    f.axes(-0.2, 6.6, -1.3, 1.3, 'x', 'y')
    f.curve(math.sin, 0, 2 * math.pi, 120)
    f.line((0, 0.5), (6.3, 0.5), c='gris', dash=True)
    for x in (math.pi / 6, 5 * math.pi / 6):
        f.line((x, 0.5), (x, 0), c='gris', dash=True); f.dot((x, 0.5), 'rosa')
    f.text((math.pi / 6, 0), ('$\\pi/6$', 'π/6'), 'b', 'rosa')
    f.text((5 * math.pi / 6 + 0.05, 0), ('$5\\pi/6$', '5π/6'), 'b', 'rosa')
    f.text((2 * math.pi, 0), ('$2\\pi$', '2π'), 'b')
    f.text((0, 0.5), ('$\\frac12$', '1/2'), 'l'); f.text((0, 1), '1', 'l')
    f.text((4.6, -1.05), ('$y=\\operatorname{sen}x$', 'y = sen x'), 'c', 'verdeazul')
    return f


@figura('triangulo-rectangulo', 'trigonometria-triangulos-rectangulos', None,
        'Triángulo rectángulo con el ángulo θ, cateto opuesto, cateto adyacente e hipotenusa',
        'Lados de un triángulo rectángulo respecto del ángulo θ: sen θ = opuesto/hipotenusa, cos θ = adyacente/hipotenusa, tan θ = opuesto/adyacente.')
def _():
    f = Fig(-0.6, 7.6, -0.8, 3.4, ux=0.85)
    A, B, C = (0, 0), (4, 0), (4, 2.6)
    f.poly([A, B, C], fill='verdeazul', op=0.1, c='tinta', w=1.3)
    f.poly([(3.7, 0), (3.7, 0.3), (4, 0.3)], c='tinta', close=False)
    f.arc(A, 0.7, 0, 33, c='rosa', w=1.2)
    f.text((0.95, 0.2), ('$\\theta$', 'θ'), 'c', 'rosa')
    f.text((1.9, 1.35), 'hipotenusa', 'al', 'oro')
    f.text((4.1, 1.3), 'cateto opuesto', 'r', 'verdeazul')
    f.text((2, 0), 'cateto adyacente', 'b', 'rosa')
    return f


@figura('torre-elevacion', 'trigonometria-triangulos-rectangulos', 'Aplicación: Altura de una torre',
        'Observador a 40 m de una torre que mira su punta con un ángulo de elevación de 35 grados',
        'Esquema de la medición (no está a escala vertical).')
def _():
    f = Fig(-1.3, 6.4, -0.8, 3.4, ux=1.0)
    f.line((-0.3, 0), (4.9, 0), c='gris', w=1.2)
    f.poly([(3.88, 0), (4.12, 0), (4.12, 2.96), (3.88, 2.96)], fill='gris', op=0.3, c='tinta')
    f.line((0, 0), (0, 0.16), w=1.5); f.circle((0, 0.2), 0.04, fill='tinta')
    f.line((0, 0.16), (4, 2.96), c='oro', w=1.3); f.line((0, 0.16), (4, 0.16), c='gris', dash=True)
    f.arc((0, 0.16), 1.0, 0, 35, c='rosa')
    f.text((1.15, 0.33), ('$35^\\circ$', '35°'), 'c', 'rosa')
    f.line((0.05, -0.2), (3.95, -0.2), both=True); f.text((2, -0.2), '40 m', 'b')
    f.line((4.5, 0.16), (4.5, 2.96), both=True); f.text((4.5, 1.6), ('$\\approx 28{,}0$ m', '≈ 28,0 m'), 'r')
    f.text((-0.1, 0.1), '1,6 m', 'l', size=11)
    return f


@figura('triangulos-notables', 'angulos-notables', None,
        'Triángulos de 30, 60 y 90 grados y de 45, 45 y 90 grados con sus lados',
        'Los dos triángulos que dan los valores exactos de las funciones para 30°, 45° y 60°.')
def _():
    f = Fig(-0.4, 6.0, -0.55, 2.0, ux=1.05)
    s = 1.4
    A, B, C = (0, 0), (math.sqrt(3) * s, 0), (math.sqrt(3) * s, s)
    f.poly([A, B, C], fill='verdeazul', op=0.1, w=1.2); f.poly([(B[0] - 0.22, 0), (B[0] - 0.22, 0.22), (B[0], 0.22)], close=False)
    f.text((0.62, 0.11), ('$30^\\circ$', '30°'), 'c', 'rosa', 11); f.text((B[0] - 0.12, C[1] - 0.38), ('$60^\\circ$', '60°'), 'c', 'rosa', 11)
    f.text((B[0] / 2, 0), ('$\\sqrt3$', '√3'), 'b'); f.text((B[0], s / 2), '1', 'r'); f.text((B[0] / 2, s / 2), '2', 'al', 'oro')
    o = 3.4; k = 1.8
    D, E, F = (o, 0), (o + k, 0), (o + k, k)
    f.poly([D, E, F], fill='oro', op=0.1, w=1.2); f.poly([(E[0] - 0.22, 0), (E[0] - 0.22, 0.22), (E[0], 0.22)], close=False)
    f.text((o + 0.45, 0.12), ('$45^\\circ$', '45°'), 'c', 'rosa', 11); f.text((E[0] - 0.12, k - 0.4), ('$45^\\circ$', '45°'), 'c', 'rosa', 11)
    f.text((o + k / 2, 0), '1', 'b'); f.text((E[0], k / 2), '1', 'r'); f.text((o + k / 2, k / 2), ('$\\sqrt2$', '√2'), 'al', 'oro')
    return f


@figura('triangulo-general', 'leyes-senos-cosenos', None,
        'Triángulo cualquiera ABC con lados a, b y c opuestos a los vértices A, B y C',
        'Ley de los senos: a/sen A = b/sen B = c/sen C. Ley de los cosenos: c² = a² + b² − 2ab cos C.')
def _():
    f = Fig(-0.7, 5.9, -0.7, 2.9, ux=0.95)
    A, B, C = (0, 0), (5, 0), (3.4, 2.4)
    f.poly([A, B, C], fill='verdeazul', op=0.1, w=1.3)
    f.text(A, '$A$', 'bl'); f.text(B, '$B$', 'br'); f.text(C, '$C$', 'a')
    f.text((4.35, 1.3), '$a$', 'ar', 'oro'); f.text((1.55, 1.3), '$b$', 'al', 'oro'); f.text((2.5, 0), '$c$', 'b', 'oro')
    f.arc(A, 0.6, 0, 35, c='rosa'); f.arc(B, 0.6, 180 - 56, 180, c='rosa')
    return f


@figura('rio', 'leyes-senos-cosenos', 'Aplicación: Ancho de un río',
        'Dos puntos A y B en una orilla y un punto C en la otra, con ángulos de 40 y 65 grados',
        'Esquema del ejemplo (cada unidad del dibujo equivale a 25 m).')
def _():
    f = Fig(-0.9, 4.9, -0.7, 3.3, ux=1.05)
    A, B = (0, 0), (4, 0)
    AC = 100 * math.sin(R(65)) / math.sin(R(75)) / 25
    C = (AC * math.cos(R(40)), AC * math.sin(R(40)))
    f.poly([(-0.4, 0), (4.5, 0), (4.5, C[1]), (-0.4, C[1])], fill='verdeazul', op=0.12, stroke=False)
    f.line((-0.4, 0), (4.5, 0), c='tinta', w=1.2); f.line((-0.4, C[1]), (4.5, C[1]), c='gris', w=1.0, dash=True)
    f.poly([A, B, C], c='oro', w=1.3)
    f.line(C, (C[0], 0), c='rosa', dash=True, w=1.2)
    f.text(A, '$A$', 'bl'); f.text(B, '$B$', 'br'); f.text(C, '$C$', 'a')
    f.text((0.85, 0.18), ('$40^\\circ$', '40°'), 'c', 'rosa', 11); f.text((3.4, 0.17), ('$65^\\circ$', '65°'), 'c', 'rosa', 11)
    f.text((2, 0), '100 m', 'b'); f.text((C[0] + 0.05, C[1] / 2), 'ancho', 'r', 'rosa')
    f.text((0.35, 2.7), 'río', 'c', 'verdeazul')
    return f


# ---------------------------------------------------------------- Unidad 2
@figura('capas-impares', 'numeros-naturales', 'Aplicación: Capas',
        'Cuadrícula de 4 por 4 formada por capas en forma de L con 1, 3, 5 y 7 cuadros',
        'Cada capa en L agrega un número impar de cuadros: 1 + 3 + 5 + 7 = 16 = 4².')
def _():
    f = Fig(-0.3, 7.3, -0.3, 4.3, ux=0.62)
    cols = ['oro', 'verdeazul', 'rosa', 'gris']
    for i in range(1, 5):
        for j in range(1, 5):
            k = max(i, j)
            f.poly([(i - 1, j - 1), (i, j - 1), (i, j), (i - 1, j)], fill=cols[k - 1], op=0.38, w=0.8)
    for k in range(1, 5):
        f.text((4.25, k - 0.5), ('capa %d: %d' % (k, 2 * k - 1), 'capa %d: %d' % (k, 2 * k - 1)), 'r', cols[k - 1])
    return f


@figura('recta-racionales', 'numeros-racionales', None,
        'Recta numérica con fracciones entre 0 y 1 y una ampliación del intervalo entre 1/3 y 1/2',
        'Entre dos racionales siempre hay otro: el punto medio de 1/3 y 1/2 es 5/12, y el proceso nunca termina.')
def _():
    f = Fig(-0.06, 1.06, -1.6, 0.9, ux=7.2, uy=2.0)
    f.line((0, 0), (1, 0), w=1.2)
    for p, tx in ((0, '0'), (0.25, ('$\\frac14$', '1/4')), (0.5, ('$\\frac12$', '1/2')), (0.75, ('$\\frac34$', '3/4')), (1, '1')):
        f.line((p, -0.06), (p, 0.06)); f.text((p, -0.07), tx, 'b')
    f.dot((1 / 3, 0), 'rosa'); f.text((1 / 3 - 0.005, 0.07), ('$\\frac13$', '1/3'), 'al', 'rosa')
    f.dot((5 / 12, 0), 'verdeazul'); f.text((5 / 12 + 0.005, 0.07), ('$\\frac5{12}$', '5/12'), 'ar', 'verdeazul')
    f.line((1 / 3, 0), (0.06, -1.0), c='gris', dash=True); f.line((0.5, 0), (0.94, -1.0), c='gris', dash=True)
    f.line((0.06, -1.0), (0.94, -1.0), w=1.2)
    f.dot((0.06, -1.0), 'rosa'); f.dot((0.5, -1.0), 'verdeazul'); f.dot((0.94, -1.0), 'tinta')
    f.text((0.06, -1.05), ('$\\frac13$', '1/3'), 'b', 'rosa'); f.text((0.5, -1.05), ('$\\frac5{12}$', '5/12'), 'b', 'verdeazul'); f.text((0.94, -1.05), ('$\\frac12$', '1/2'), 'b')
    f.text((0.5, -0.5), 'ampliación', 'c', 'gris', 11)
    return f


@figura('raiz-dos', 'numeros-reales', None,
        'Cuadrado de lado 1 con su diagonal trasladada a la recta numérica en el punto raíz de 2',
        'La diagonal del cuadrado de lado 1 mide √2; con un compás se traslada a la recta numérica.')
def _():
    f = Fig(-0.4, 2.3, -0.5, 1.5, ux=2.3)
    f.line((-0.3, 0), (2.15, 0), arrow=True)
    f.poly([(0, 0), (1, 0), (1, 1), (0, 1)], fill='verdeazul', op=0.12, w=1.0)
    f.line((0, 0), (1, 1), c='oro', w=1.5)
    f.arc((0, 0), math.sqrt(2), 45, 0, c='rosa', dash=True)
    f.dot((math.sqrt(2), 0), 'rosa')
    for x, t in ((0, '0'), (1, '1'), (2, '2')):
        f.line((x, -0.03), (x, 0.03)); f.text((x, -0.04), t, 'b')
    f.text((math.sqrt(2), -0.04), ('$\\sqrt2$', '√2'), 'b', 'rosa')
    f.text((0.5, 0.5), ('$\\sqrt2$', '√2'), 'br', 'oro', 12)
    f.text((0.5, 1.0), '1', 'a'); f.text((0, 0.5), '1', 'l')
    return f


@figura('tolerancia', 'numeros-reales', 'Aplicación: Tolerancia',
        'Recta numérica con el intervalo de aceptación de 24,95 a 25,05 milímetros y dos piezas medidas',
        'Intervalo |d − 25| ≤ 0,05 (en mm): la pieza de 24,96 se acepta y la de 25,062 se rechaza.')
def _():
    f = Fig(24.935, 25.085, -0.75, 0.95, ux=52.0, uy=2.0)
    f.poly([(24.95, -0.12), (25.05, -0.12), (25.05, 0.12), (24.95, 0.12)], fill='verdeazul', op=0.22, stroke=False)
    f.line((24.94, 0), (25.075, 0), arrow=True)
    for x, t in ((24.95, '24,95'), (25.0, '25'), (25.05, '25,05')):
        f.line((x, -0.06), (x, 0.06)); f.text((x, -0.08), t, 'b')
    f.dot((24.96, 0), 'verdeazul'); f.text((24.96, 0.1), '24,96', 'a', 'verdeazul')
    f.dot((25.062, 0), 'rosa'); f.text((25.062, 0.1), '25,062', 'a', 'rosa')
    f.text((25.0, 0.62), 'se acepta', 'c', 'verdeazul', 12)
    return f


# ---------------------------------------------------------------- Unidad 3
@figura('plano-polar', 'complejos-polar', None,
        'Plano complejo con un número z, su módulo r, su argumento θ y sus proyecciones',
        'Forma polar: z = r(cos θ + i sen θ), con r = |z| y θ el ángulo con el eje real positivo.')
def _():
    f = Fig(-0.5, 5.6, -0.5, 3.6, ux=1.15)
    f.line((-0.3, 0), (4.6, 0), arrow=True); f.line((0, -0.3), (0, 3.0), arrow=True)
    f.text((4.6, 0), 'Re', 'br'); f.text((0, 3.0), 'Im', 'ar')
    z = (3, 2)
    f.line((z[0], 0), z, c='gris', dash=True); f.line((0, z[1]), z, c='gris', dash=True)
    f.line((0, 0), z, c='oro', w=1.6)
    th = math.degrees(math.atan2(2, 3))
    f.arc((0, 0), 0.8, 0, th, c='rosa'); f.text((1.1, 0.27), ('$\\theta$', 'θ'), 'c', 'rosa')
    f.dot(z, 'oro'); f.text((z[0] + 0.3, z[1] + 0.12), ('$z=r(\\cos\\theta+i\\operatorname{sen}\\theta)$', 'z = r(cos θ + i sen θ)'), 'a')
    f.text((1.4, 1.0), '$r$', 'al', 'oro')
    f.text((1.5, 0), ('$r\\cos\\theta$', 'r cos θ'), 'b'); f.text((3.05, 1.0), ('$r\\operatorname{sen}\\theta$', 'r sen θ'), 'r')
    return f


@figura('fasores', 'complejos-polar', 'Aplicación: Corriente y desfase',
        'Diagrama de fasores del voltaje de 120 voltios y la corriente de 2,4 amperes atrasada 53,13 grados',
        'Diagrama de fasores: la corriente está atrasada 53,13° respecto del voltaje (las longitudes no usan la misma escala).')
def _():
    f = Fig(-0.3, 8.0, -2.9, 0.8, ux=0.95)
    f.line((-0.2, 0), (4.4, 0), c='gris', w=0.8)
    f.line((0, 0), (4.5, 0), c='rosa', w=1.6, arrow=True)
    I = (2.7 * math.cos(R(-53.13)), 2.7 * math.sin(R(-53.13)))
    f.line((0, 0), I, c='verdeazul', w=1.6, arrow=True)
    f.arc((0, 0), 1.2, 0, -53.13, c='tinta')
    f.text((1.5, -0.4), ('$53{,}13^\\circ$', '53,13°'), 'c', 'tinta', 11)
    f.text((4.5, 0), ('$V=120\\angle0^\\circ$ V', 'V = 120∠0° V'), 'ar', 'rosa')
    f.text(I, ('$I=2{,}4\\angle-53{,}13^\\circ$ A', 'I = 2,4∠−53,13° A'), 'br', 'verdeazul')
    return f


@figura('raices-unidad', 'complejos-exponencial', 'Aplicación: Sistema trifásico',
        'Las tres raíces cúbicas de 1 sobre la circunferencia unitaria del plano complejo, separadas 120 grados',
        'Las tres tensiones de un sistema trifásico están a 120° una de otra y son los vértices de un triángulo equilátero.')
def _():
    f = Fig(-1.9, 2.9, -1.4, 1.7, ux=1.4)
    f.line((-1.3, 0), (1.5, 0), arrow=True); f.line((0, -1.25), (0, 1.25), arrow=True)
    f.circle((0, 0), 1, c='gris')
    P = [(math.cos(R(a)), math.sin(R(a))) for a in (0, 120, 240)]
    f.poly(P, fill='verdeazul', op=0.1, c='gris', dash=True)
    for p, c in zip(P, ('oro', 'rosa', 'verdeazul')):
        f.line((0, 0), p, c=c, w=1.3); f.dot(p, c)
    f.text(P[0], '$1$', 'ar', 'oro')
    f.text(P[1], ('$e^{j2\\pi/3}$', 'e^(j2π/3)'), 'al', 'rosa'); f.text(P[2], ('$e^{j4\\pi/3}$', 'e^(j4π/3)'), 'bl', 'verdeazul')
    f.arc((0, 0), 0.35, 0, 120, c='tinta'); f.text((0.55, 0.42), ('$120^\\circ$', '120°'), 'c', 'tinta', 10)
    f.text((1.5, 0), 'Re', 'br'); f.text((0, 1.25), 'Im', 'ar')
    return f


@figura('plano-s', 'complejos-ecuaciones', 'Aplicación: Oscilación amortiguada',
        'Plano complejo con los polos menos 1 más menos 2j en el semiplano izquierdo, la zona estable',
        'Raíces de s² + 2s + 5 = 0: están en el semiplano izquierdo (parte real negativa), así que la oscilación se apaga.')
def _():
    f = Fig(-3.3, 3.3, -3.1, 3.1, ux=0.85)
    f.poly([(-3.2, -3), (0, -3), (0, 3), (-3.2, 3)], fill='verdeazul', op=0.12, stroke=False)
    f.poly([(0, -3), (3.2, -3), (3.2, 3), (0, 3)], fill='rosa', op=0.1, stroke=False)
    f.line((-3.2, 0), (3.2, 0), arrow=True); f.line((0, -3), (0, 3), arrow=True)
    f.text((3.2, 0), 'Re', 'br'); f.text((0, 3), 'Im', 'ar')
    for y in (2, -2):
        f.line((-1.15, y - 0.15), (-0.85, y + 0.15), c='oro', w=1.5); f.line((-1.15, y + 0.15), (-0.85, y - 0.15), c='oro', w=1.5)
    f.text((-1.2, 2), ('$-1+2j$', '−1 + 2j'), 'l', 'oro'); f.text((-1.2, -2), ('$-1-2j$', '−1 − 2j'), 'l', 'oro')
    f.text((-1.7, 2.7), 'estable', 'c', 'verdeazul', 12); f.text((1.7, 2.7), 'inestable', 'c', 'rosa', 12)
    return f


# ---------------------------------------------------------------- Unidad 4
@figura('lamina-caja', 'polinomios-definicion', 'Aplicación: Volumen de una caja',
        'Lámina rectangular de 30 por 20 centímetros con un cuadrado de lado x recortado en cada esquina',
        'Se recortan cuadrados de lado x en las esquinas de la lámina de 30 × 20 cm y se doblan los lados por las líneas punteadas.')
def _():
    f = Fig(-1.7, 6.5, -0.7, 4.5, ux=0.95)
    f.poly([(0, 0), (6, 0), (6, 4), (0, 4)], fill='verdeazul', op=0.1, w=1.2)
    a = 0.6
    for (x, y) in ((0, 0), (6 - a, 0), (0, 4 - a), (6 - a, 4 - a)):
        f.poly([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill='rosa', op=0.35, c='rosa')
    f.poly([(a, a), (6 - a, a), (6 - a, 4 - a), (a, 4 - a)], c='tinta', dash=True)
    f.text((0.3, 0.3), '$x$', 'c', 'rosa', 11)
    f.text((3, 0), '30 cm', 'b'); f.text((0, 2), '20 cm', 'l')
    f.text((3, 2), ('$V=x(30-2x)(20-2x)$', 'V = x(30 − 2x)(20 − 2x)'), 'c', 'tinta', 12)
    return f


@figura('residuo-grafica', 'polinomios-division', 'Aplicación: Evaluar un polinomio',
        'Gráfica del polinomio 2x³ − 6x² + 2x − 1 con el punto (3, 5) marcado',
        'El residuo de dividir p(x) entre x − 3 es p(3) = 5: la altura de la gráfica en x = 3.')
def _():
    p = lambda x: 2 * x ** 3 - 6 * x ** 2 + 2 * x - 1
    f = Fig(-0.8, 4.5, -5.2, 16.5, ux=1.3, uy=0.2)
    f.axes(-0.5, 4.1, -4.8, 15.6, 'x', 'y')
    f.curve(p, -0.45, 3.4, 90)
    f.line((3, 0), (3, 5), c='gris', dash=True); f.line((0, 5), (3, 5), c='gris', dash=True)
    f.dot((3, 5), 'rosa'); f.text((3, 5), ('$p(3)=5$', 'p(3) = 5'), 'al', 'rosa')
    f.text((3, 0), '3', 'b'); f.text((0, 5), '5', 'l')
    return f


@figura('raices-cubica', 'polinomios-raices', 'Aplicación: Estabilidad',
        'Gráfica de la cúbica (x+1)(x+2)(x+3) que corta el eje horizontal en menos 3, menos 2 y menos 1',
        'La gráfica de (x+1)(x+2)(x+3) corta el eje x exactamente en sus tres raíces: −3, −2 y −1.')
def _():
    p = lambda x: (x + 1) * (x + 2) * (x + 3)
    f = Fig(-3.9, 1.0, -1.7, 4.4, ux=1.35, uy=0.8)
    f.axes(-3.7, 0.7, -1.5, 4.1, 'x', 'y')
    f.curve(p, -3.4, -0.2, 90)
    for r in (-3, -2, -1):
        f.dot((r, 0), 'rosa'); f.text((r, 0), str(r).replace('-', '−'), 'b' if r != -2 else 'a', 'rosa')
    return f


@figura('volumen-caja', 'polinomios-metodos', 'Aplicación: Dimensiones de una caja',
        'Gráfica del volumen de la caja en función de x y la recta horizontal en 1008 que la corta en x = 3 y x ≈ 4,92',
        'V(x) = 4x³ − 100x² + 600x alcanza 1008 cm³ en x = 3 y en x ≈ 4,92 (para 0 < x < 10).')
def _():
    V = lambda x: 4 * x ** 3 - 100 * x ** 2 + 600 * x
    f = Fig(-2.3, 10.9, -110, 1330, ux=0.62, uy=0.0032)
    f.axes(-0.3, 10.3, -80, 1200, ('$x$ (cm)', 'x (cm)'), ('$V$ (cm$^3$)', 'V (cm³)'))
    f.curve(V, 0, 10, 100)
    f.line((0, 1008), (10, 1008), c='gris', dash=True)
    for x in (3, 11 - math.sqrt(37)):
        f.line((x, 1008), (x, 0), c='gris', dash=True); f.dot((x, 1008), 'rosa')
    f.text((3, 0), '3', 'b', 'rosa'); f.text((11 - math.sqrt(37), 0), ('$4{,}92$', '4,92'), 'b', 'rosa')
    f.text((0, 1008), '1008', 'l')
    return f


# ---------------------------------------------------------------- Unidad 5
@figura('flujo-gauss', 'sistemas-gauss', None,
        'Esquema del proceso de eliminación de Gauss: sistema, matriz aumentada, forma escalonada y sustitución hacia atrás',
        'Etapas de la eliminación de Gauss.')
def _():
    f = Fig(0, 8.2, -0.7, 6.6, ux=0.85)
    labels = ['Sistema de ecuaciones', 'Matriz aumentada', 'Forma escalonada\n(operaciones elementales)', 'Sustitución hacia atrás']
    labels = ['Sistema de ecuaciones', 'Matriz aumentada', 'Forma escalonada', 'Sustitución hacia atrás']
    notas = ['', 'coeficientes y constantes', 'operaciones elementales', 'de abajo hacia arriba']
    cols = ['verdeazul', 'oro', 'rosa', 'verdeazul']
    for i, (lab, c) in enumerate(zip(labels, cols)):
        y = 5.7 - i * 1.85
        f.poly([(0.2, y - 0.5), (4.6, y - 0.5), (4.6, y + 0.5), (0.2, y + 0.5)], fill=c, op=0.15, c=c, w=1.2)
        f.text((2.4, y), lab, 'c', 'tinta')
        if i < 3:
            f.line((2.4, y - 0.55), (2.4, y - 1.3), arrow=True)
            f.text((2.55, y - 0.92), notas[i + 1], 'r', 'gris', 10)
    return f


@figura('parabola-tres-puntos', 'sistemas-aplicaciones', 'Parábola por tres puntos',
        'Parábola y = x² − 2x + 3 que pasa por los puntos (1, 2), (2, 3) y (3, 6)',
        'La parábola y = x² − 2x + 3 pasa por los tres puntos dados.')
def _():
    f = Fig(-0.9, 4.6, -0.7, 9.4, ux=1.1, uy=0.5)
    f.axes(-0.5, 4.1, -0.5, 9.0, 'x', 'y')
    f.curve(lambda x: x * x - 2 * x + 3, -0.35, 3.7, 80)
    for p in ((1, 2), (2, 3), (3, 6)):
        f.dot(p, 'rosa'); f.text(p, '(%d, %d)' % p, 'br' if p[0] == 1 else 'r' if p[0] == 2 else 'bl', 'rosa')
    return f


@figura('circuito-paralelo', 'sistemas-aplicaciones', 'Circuito con resistencias',
        'Circuito con una fuente de 12 voltios, una resistencia de 2 ohms en serie y dos ramas en paralelo de 3 y 6 ohms',
        'Fuente de 12 V, resistencia de 2 Ω en serie y dos ramas en paralelo (3 Ω y 6 Ω); I₁ es la corriente total.')
def _():
    f = Fig(-1.2, 7.4, -0.1, 4.4, ux=0.9)
    f.line((0.5, 0.4), (0.5, 1.8)); f.line((0.5, 2.1), (0.5, 3.4)); f.battery((0.5, 1.95))
    f.line((0.5, 3.4), (1.9, 3.4)); f.resistor((1.9, 3.4), (3.5, 3.4)); f.line((3.5, 3.4), (6.2, 3.4))
    f.line((4.2, 3.4), (4.2, 2.8)); f.resistor((4.2, 2.8), (4.2, 1.0)); f.line((4.2, 1.0), (4.2, 0.4))
    f.line((6.2, 3.4), (6.2, 2.8)); f.resistor((6.2, 2.8), (6.2, 1.0)); f.line((6.2, 1.0), (6.2, 0.4))
    f.line((0.5, 0.4), (6.2, 0.4)); f.dot((4.2, 3.4), 'tinta'); f.dot((4.2, 0.4), 'tinta')
    f.text((0.3, 1.95), '12 V', 'l'); f.text((2.7, 3.55), ('$2\\ \\Omega$', '2 Ω'), 'a'); f.text((3.95, 1.9), ('$3\\ \\Omega$', '3 Ω'), 'l'); f.text((5.95, 1.9), ('$6\\ \\Omega$', '6 Ω'), 'l')
    f.line((0.9, 3.7), (1.5, 3.7), c='oro', arrow=True); f.text((1.2, 3.75), ('$I_1$', 'I₁'), 'a', 'oro')
    f.line((4.5, 3.1), (4.5, 2.55), c='oro', arrow=True); f.text((4.55, 2.85), ('$I_2$', 'I₂'), 'r', 'oro')
    f.line((6.5, 3.1), (6.5, 2.55), c='oro', arrow=True); f.text((6.55, 2.85), ('$I_3$', 'I₃'), 'r', 'oro')
    return f


# ---------------------------------------------------------------- Unidad 6
@figura('matriz-esquema', 'matrices-definicion', None,
        'Matriz de 3 renglones y 4 columnas con la entrada a_ij resaltada',
        'Una matriz de m × n tiene m renglones y n columnas; la entrada resaltada está en el renglón 2 y la columna 3.')
def _():
    f = Fig(-2.6, 5.3, -3.9, 1.3, ux=0.95)
    for j in range(4):
        pass
    f.poly([(2, -1), (3, -1), (3, -2), (2, -2)], fill='oro', op=0.28, stroke=False)
    for i in range(3):
        for j in range(4):
            f.text((j + 0.5, -i - 0.5), ('$a_{%d%d}$' % (i + 1, j + 1), 'a%s%s' % ('₁₂₃'[i], '₁₂₃₄'[j])), 'c', 'oro' if (i, j) == (1, 2) else 'tinta')
    f.line((-0.05, 0.1), (-0.05, -3.1), w=1.3); f.line((-0.05, 0.1), (0.2, 0.1), w=1.3); f.line((-0.05, -3.1), (0.2, -3.1), w=1.3)
    f.line((4.05, 0.1), (4.05, -3.1), w=1.3); f.line((4.05, 0.1), (3.8, 0.1), w=1.3); f.line((4.05, -3.1), (3.8, -3.1), w=1.3)
    f.text((-0.25, -1.5), 'renglón 2', 'l', 'rosa'); f.text((2.5, 0.2), 'columna 3', 'a', 'verdeazul')
    f.text((2, -3.4), ('matriz de $3\\times4$: $m=3$, $n=4$', 'matriz de 3 × 4: m = 3, n = 4'), 'c', 'gris', 11)
    return f


@figura('caja-inversa', 'matrices-inversa', None,
        'Esquema: la matriz A transforma x en y y la inversa de A regresa y a x',
        'La inversa deshace la transformación: A lleva x a y y A⁻¹ lleva y de vuelta a x.')
def _():
    f = Fig(-0.3, 6.8, -0.1, 3.3, ux=0.9)
    def fila(y, a, b, caja, col):
        f.text((0.3, y), a, 'c'); f.line((0.65, y), (1.9, y), arrow=True)
        f.poly([(1.95, y - 0.4), (3.55, y - 0.4), (3.55, y + 0.4), (1.95, y + 0.4)], fill=col, op=0.18, c=col, w=1.2)
        f.text((2.75, y), caja, 'c'); f.line((3.6, y), (4.85, y), arrow=True); f.text((5.2, y), b, 'c')
    fila(2.5, '$\\mathbf x$', '$\\mathbf y$', '$A$', 'oro')
    fila(0.7, '$\\mathbf y$', '$\\mathbf x$', ('$A^{-1}$', 'A⁻¹'), 'verdeazul')
    return f


@figura('viga-reacciones', 'matrices-ecuaciones', 'Aplicación: Reacciones de una viga',
        'Viga de 6 metros apoyada en sus extremos con una carga de 12 kilonewtons a 2 metros del apoyo A y reacciones de 8 y 4 kilonewtons',
        'Viga apoyada con una carga de 12 kN a 2 m del apoyo A; las reacciones en A y en B son de 8 kN y 4 kN.')
def _():
    f = Fig(-1.0, 10.4, -1.9, 2.4, ux=0.95)
    f.poly([(0, 0.45), (6, 0.45), (6, 0.7), (0, 0.7)], fill='gris', op=0.35, w=1.2)
    for x in (0, 6):
        f.poly([(x, 0.45), (x - 0.25, 0), (x + 0.25, 0)], fill='verdeazul', op=0.25, c='verdeazul', w=1.1)
        f.line((x - 0.4, 0), (x + 0.4, 0), w=1.1)
    f.line((2, 1.75), (2, 0.75), c='oro', w=1.6, arrow=True); f.text((2.1, 1.65), '12 kN', 'r', 'oro')
    for x, t in ((0, 'reacción en A: 8 kN'), (6, 'reacción en B: 4 kN')):
        f.line((x, -1.0), (x, -0.05), c='rosa', w=1.6, arrow=True); f.text((x + 0.1, -0.95), t, 'r', 'rosa')
    f.line((0.02, 1.15), (1.98, 1.15), both=True); f.text((1, 1.2), '2 m', 'a', 'tinta', 11)
    f.line((0.02, -1.45), (5.98, -1.45), both=True); f.text((3, -1.5), '6 m', 'b', 'tinta', 11)
    return f


@figura('patrones-matrices', 'matrices-triangulares-traza', None,
        'Cuatro cuadrículas de 4 por 4 que muestran matrices triangular superior, triangular inferior, diagonal y la traza',
        'Zonas posiblemente no nulas de una matriz triangular superior, triangular inferior y diagonal; la traza es la suma de la diagonal.')
def _():
    f = Fig(-0.3, 10.0, -1.1, 2.2, ux=0.95)
    cs = 0.5
    tipos = [('superior', lambda i, j: j >= i, 'verdeazul'), ('inferior', lambda i, j: j <= i, 'rosa'),
             ('diagonal', lambda i, j: i == j, 'oro'), ('traza', lambda i, j: i == j, 'oro')]
    for g, (nom, cond, col) in enumerate(tipos):
        x0 = g * 2.5
        for i in range(4):
            for j in range(4):
                xs, ys = x0 + j * cs, 2 - i * cs
                on = cond(i, j)
                f.poly([(xs, ys), (xs + cs, ys), (xs + cs, ys - cs), (xs, ys - cs)], fill=col if on else None, op=0.4, c='gris', w=0.7)
        f.text((x0 + 1.0, 0), nom, 'b', 'tinta', 12)
    f.text((5.0, -0.45), ('$\\operatorname{tr}A=a_{11}+\\cdots+a_{nn}$', 'tr A = a₁₁ + ⋯ + aₙₙ'), 'b', 'oro', 11)
    return f


@figura('giro-30', 'matrices-transpuesta-potencias', 'Aplicación: Giro como matriz ortogonal',
        'El vector (2, 0) girado 30 grados queda en (√3, 1) con la misma longitud',
        'La matriz de giro R de 30° lleva (2, 0) a (√3, 1); la longitud se conserva.')
def _():
    f = Fig(-0.5, 3.4, -0.5, 1.8, ux=1.6)
    f.line((-0.3, 0), (2.6, 0), c='gris', w=0.8); f.line((0, -0.3), (0, 1.5), c='gris', w=0.8)
    f.line((0, 0), (2, 0), c='verdeazul', w=1.6, arrow=True)
    f.line((0, 0), (math.sqrt(3), 1), c='oro', w=1.6, arrow=True)
    f.arc((0, 0), 0.9, 0, 30, c='rosa'); f.text((1.05, 0.2), ('$30^\\circ$', '30°'), 'c', 'rosa', 11)
    f.text((2, -0.02), '$(2,0)$', 'br', 'verdeazul'); f.text((math.sqrt(3), 1), ('$(\\sqrt3,1)$', '(√3, 1)'), 'r', 'oro')
    return f


@figura('markov-maquina', 'matrices-transpuesta-potencias', 'Aplicación: Una máquina que pasa',
        'Diagrama de dos estados, funciona y en reparación, con las probabilidades de transición diarias',
        'Cada día la máquina cambia de estado con las probabilidades indicadas; las columnas de la matriz P suman 1.')
def _():
    f = Fig(-2.4, 6.9, -1.2, 1.4, ux=0.95)
    for x, t, c in ((0, 'funciona', 'verdeazul'), (4, 'reparación', 'rosa')):
        f.circle((x, 0), 0.85, fill=c, op=0.15, c=c, w=1.3); f.text((x, 0), t, 'c', 'tinta', 10)
    f.circle((-1.1, 0), 0.3, c='verdeazul'); f.text((-1.5, 0), '0,9', 'l', 'verdeazul')
    f.circle((5.15, 0), 0.3, c='rosa'); f.text((5.55, 0), '0,4', 'r', 'rosa')
    f.line((0.85, 0.3), (3.15, 0.3), arrow=True); f.text((2, 0.32), '0,1', 'a')
    f.line((3.15, -0.3), (0.85, -0.3), arrow=True); f.text((2, -0.32), '0,6', 'b')
    return f


@figura('triangulo-terreno', 'determinantes', 'Aplicación: Área de un terreno',
        'Triángulo con vértices en (0,0), (4,1) y (2,5) que es la mitad del paralelogramo formado por esos dos vectores',
        'El área del triángulo es la mitad del valor absoluto del determinante: 9 m².')
def _():
    f = Fig(-1.5, 7.2, -0.6, 6.5, ux=0.85)
    f.line((-0.4, 0), (6.6, 0), c='gris', w=0.8); f.line((0, -0.4), (0, 6.2), c='gris', w=0.8)
    f.poly([(0, 0), (4, 1), (6, 6), (2, 5)], c='gris', dash=True)
    f.poly([(0, 0), (4, 1), (2, 5)], fill='verdeazul', op=0.2, c='verdeazul', w=1.3)
    f.line((0, 0), (4, 1), c='rosa', w=1.6, arrow=True); f.line((0, 0), (2, 5), c='oro', w=1.6, arrow=True)
    f.text((4, 1), '$(4,1)$', 'r', 'rosa'); f.text((2, 5), '$(2,5)$', 'al', 'oro'); f.text((0, 0), '$(0,0)$', 'bl')
    f.text((2.0, 2.0), '9 m²', 'c', 'verdeazul')
    return f


@figura('circuito-mallas', 'matrices-adjunta-cramer', 'Aplicación: Corrientes de un circuito',
        'Circuito de dos mallas con una fuente de 12 voltios y resistencias de 3, 2 y 4 ohms, con corrientes de malla I1 e I2',
        'Dos mallas con corrientes I₁ e I₂ y una resistencia de 2 Ω compartida: 5I₁ − 2I₂ = 12 y −2I₁ + 6I₂ = 0.')
def _():
    f = Fig(-1.2, 8.0, -0.1, 4.4, ux=0.9)
    f.line((0.5, 0.4), (0.5, 1.8)); f.line((0.5, 2.1), (0.5, 3.6)); f.battery((0.5, 1.95))
    f.line((0.5, 3.6), (1.3, 3.6)); f.resistor((1.3, 3.6), (2.9, 3.6)); f.line((2.9, 3.6), (4.0, 3.6))
    f.line((4.0, 3.6), (5.2, 3.6)); f.resistor((5.2, 3.6), (6.8, 3.6)); f.line((6.8, 3.6), (7.5, 3.6))
    f.line((7.5, 3.6), (7.5, 0.4)); f.line((0.5, 0.4), (7.5, 0.4))
    f.line((4.0, 3.6), (4.0, 2.9)); f.resistor((4.0, 2.9), (4.0, 1.1)); f.line((4.0, 1.1), (4.0, 0.4))
    f.dot((4.0, 3.6), 'tinta'); f.dot((4.0, 0.4), 'tinta')
    f.text((0.3, 1.95), '12 V', 'l'); f.text((2.1, 3.75), ('$3\\ \\Omega$', '3 Ω'), 'a'); f.text((6.0, 3.75), ('$4\\ \\Omega$', '4 Ω'), 'a'); f.text((4.2, 2.0), ('$2\\ \\Omega$', '2 Ω'), 'r')
    f.arc((2.2, 2.0), 0.6, 120, -170, c='oro', arrow=True); f.text((2.2, 2.0), ('$I_1$', 'I₁'), 'c', 'oro')
    f.arc((5.8, 2.0), 0.6, 120, -170, c='verdeazul', arrow=True); f.text((5.8, 2.0), ('$I_2$', 'I₂'), 'c', 'verdeazul')
    return f


# ---------------------------------------------------------------- inserción
def bloque_tex(id, cap, f):
    return '%% <fig:%s>\n\\begin{center}\n%s\n\\\\[2pt]{\\small\\emph{%s}}\n\\end{center}\n%% </fig:%s>\n\n' % (id, f.tikz(), cap_tex(cap), id)


def cap_tex(c):
    c = c.replace('²', '$^2$').replace('³', '$^3$').replace('⁻¹', '$^{-1}$').replace('₁', '$_1$').replace('₂', '$_2$').replace('₃', '$_3$')
    c = c.replace('θ', '$\\theta$').replace('π', '$\\pi$').replace('√', '$\\sqrt{}$').replace('Ω', '$\\Omega$').replace('°', '$^\\circ$')
    c = c.replace('−', '$-$').replace('≈', '$\\approx$').replace('×', '$\\times$').replace('≤', '$\\le$').replace('|d $-$ 25|', '$|d-25|$')
    c = c.replace('$$', '')
    return c


def bloque_html(id, alt, cap, f):
    return '<!-- fig:%s --><figure>%s<figcaption>%s</figcaption></figure><!-- /fig:%s -->\n' % (id, f.svg(alt), cap.replace('&', '&amp;').replace('<', '&lt;'), id)


def aplicar(id, nota, antes, alt, cap, fn):
    f = fn()
    ruta = os.path.join(RAIZ, nota)
    t = open(ruta + '.tex', encoding='utf-8').read()
    t = re.sub(r'%% <fig:%s>.*?%% </fig:%s>\n\n' % (id, id), '', t, flags=re.S)
    pat = '\\begin{ejem}[' + antes if antes else '\\begin{ejem}'
    i = t.index(pat)
    t = t[:i] + bloque_tex(id, cap, f) + t[i:]
    open(ruta + '.tex', 'w', encoding='utf-8').write(t)
    h = open(ruta + '.html', encoding='utf-8').read()
    h = re.sub(r'<!-- fig:%s -->.*?<!-- /fig:%s -->\n' % (id, id), '', h, flags=re.S)
    if antes:
        m = re.search(r'<div class="ej"><b>Ejemplo \d+ \(' + re.escape(antes), h)
    else:
        m = re.search(r'<div class="ej">', h)
    i = m.start()
    h = h[:i] + bloque_html(id, alt, cap, f) + h[i:]
    open(ruta + '.html', 'w', encoding='utf-8').write(h)


if __name__ == '__main__':
    solo = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == '--solo' else None
    for fg in FIGS:
        if solo and fg[0] != solo:
            continue
        aplicar(*fg)
        print('ok', fg[0], '->', fg[1])
