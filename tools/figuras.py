"""Mini biblioteca para dibujar figuras de las notas una sola vez y obtener
el código TikZ (para el PDF) y el SVG (para la página).

Uso:  f = Fig(xmin, xmax, ymin, ymax, ux=1.0, uy=None)   # ux, uy: cm por unidad
      f.line((0,0),(1,1)); f.text((0,0), ('$\\theta$','θ'), 'ar'); ...
      f.tikz()  /  f.svg(alt)

Los textos son una cadena (igual en TikZ y SVG) o una pareja (tex, svg).
Anclas de texto: c, r (a la derecha del punto), l, a (arriba), b (abajo),
ar, al, br, bl.
"""
import math
from xml.sax.saxutils import escape

COL = {
    'tinta': ('tinta', '#1c1a27'),
    'oro': ('oro', '#d9601a'),
    'verdeazul': ('verdeazul', '#0e86a5'),
    'rosa': ('rosa', '#d3217c'),
    'gris': ('tinta!45', '#8e8c97'),
    'blanco': ('white', '#ffffff'),
}
ANC = {'c': '', 'r': 'right', 'l': 'left', 'a': 'above', 'b': 'below',
       'ar': 'above right', 'al': 'above left', 'br': 'below right', 'bl': 'below left'}


def plano(t):
    """Versión en texto plano (para SVG) de una etiqueta escrita en TeX simple."""
    for a, b in (('\\operatorname{sen}', 'sen'), ('\\cos', 'cos'), ('\\theta', 'θ'), ('\\Omega', 'Ω'), ('\\mathbf ', ''),
                 ('\\mathbf', ''), ('\\sqrt', '√'), ('^\\circ', '°'), ('\\pi', 'π'), ('\\ ', ' '), ('{,}', ','), ('$', '')):
        t = t.replace(a, b)
    return t


def g(v):
    s = '%.4f' % v
    s = s.rstrip('0').rstrip('.')
    return '0' if s in ('-0', '') else s


class Fig:
    def __init__(self, xmin, xmax, ymin, ymax, ux=1.0, uy=None, k=38):
        self.xmin, self.xmax, self.ymin, self.ymax = xmin, xmax, ymin, ymax
        self.ux = ux
        self.uy = uy if uy is not None else ux
        self.kx, self.ky = ux * k, self.uy * k  # px por unidad
        self.W = (xmax - xmin) * self.kx
        self.H = (ymax - ymin) * self.ky
        self.t, self.v = [], []

    def px(self, p):
        return ((p[0] - self.xmin) * self.kx, (self.ymax - p[1]) * self.ky)

    def _pt(self, p):
        return '(%s,%s)' % (g(p[0] - self.xmin), g(p[1] - self.ymin))

    # ---------- primitivas ----------
    def line(self, p, q, c='tinta', w=1.0, dash=False, arrow=False, both=False):
        tc, hc = COL[c]
        opts = [tc, 'line width=%spt' % g(0.8 * w)]
        if dash:
            opts.append('dash pattern=on 3pt off 2.5pt')
        if both:
            opts.append('{Stealth[length=2mm,width=1.5mm]}-{Stealth[length=2mm,width=1.5mm]}')
        elif arrow:
            opts.append('-{Stealth[length=2.2mm,width=1.6mm]}')
        self.t.append('\\draw[%s] %s -- %s;' % (','.join(opts), self._pt(p), self._pt(q)))
        a, b = self.px(p), self.px(q)
        da = ' stroke-dasharray="5 4"' if dash else ''
        # acortar el trazo para que la flecha no sobresalga
        a2, b2 = a, b
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        ux_, uy_ = (b[0] - a[0]) / L, (b[1] - a[1]) / L
        if arrow or both:
            b2 = (b[0] - ux_ * 6, b[1] - uy_ * 6)
        if both:
            a2 = (a[0] + ux_ * 6, a[1] + uy_ * 6)
        self.v.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (
            g(a2[0]), g(a2[1]), g(b2[0]), g(b2[1]), hc, g(1.2 * w), da))
        if arrow or both:
            self.v.append(self._head(a, b, hc))
        if both:
            self.v.append(self._head(b, a, hc))

    def _head(self, a, b, hc, L=8.0, Wd=3.6):
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        ux_, uy_ = (b[0] - a[0]) / d, (b[1] - a[1]) / d
        bx, by = b[0] - ux_ * L, b[1] - uy_ * L
        p1 = (bx - uy_ * Wd, by + ux_ * Wd)
        p2 = (bx + uy_ * Wd, by - ux_ * Wd)
        return '<polygon points="%s,%s %s,%s %s,%s" fill="%s"/>' % (
            g(b[0]), g(b[1]), g(p1[0]), g(p1[1]), g(p2[0]), g(p2[1]), hc)

    def poly(self, pts, fill=None, op=1.0, c='tinta', w=1.0, dash=False, close=True, stroke=True):
        if fill:
            fc, fh = COL[fill]
            self.t.append('\\fill[%s,opacity=%s] %s -- cycle;' % (fc, g(op), ' -- '.join(map(self._pt, pts))))
        if stroke:
            tc, hc = COL[c]
            opts = [tc, 'line width=%spt' % g(0.8 * w)]
            if dash:
                opts.append('dash pattern=on 3pt off 2.5pt')
            self.t.append('\\draw[%s] %s%s;' % (','.join(opts), ' -- '.join(map(self._pt, pts)), ' -- cycle' if close else ''))
        P = ' '.join('%s,%s' % tuple(map(g, self.px(p))) for p in pts)
        tag = 'polygon' if close else 'polyline'
        fl = ('fill="%s" fill-opacity="%s"' % (COL[fill][1], g(op))) if fill else 'fill="none"'
        st = ('stroke="%s" stroke-width="%s"' % (COL[c][1], g(1.2 * w))) if stroke else 'stroke="none"'
        da = ' stroke-dasharray="5 4"' if dash else ''
        self.v.append('<%s points="%s" %s %s%s/>' % (tag, P, fl, st, da))

    def circle(self, ctr, r, fill=None, op=1.0, c='tinta', w=1.0, dash=False, stroke=True):
        if fill:
            self.t.append('\\fill[%s,opacity=%s] %s circle (%s);' % (COL[fill][0], g(op), self._pt(ctr), g(r)))
        if stroke:
            opts = [COL[c][0], 'line width=%spt' % g(0.8 * w)]
            if dash:
                opts.append('dash pattern=on 3pt off 2.5pt')
            self.t.append('\\draw[%s] %s circle (%s);' % (','.join(opts), self._pt(ctr), g(r)))
        x, y = self.px(ctr)
        fl = ('fill="%s" fill-opacity="%s"' % (COL[fill][1], g(op))) if fill else 'fill="none"'
        st = ('stroke="%s" stroke-width="%s"' % (COL[c][1], g(1.2 * w))) if stroke else 'stroke="none"'
        da = ' stroke-dasharray="5 4"' if dash else ''
        self.v.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" %s %s%s/>' % (g(x), g(y), g(r * self.kx), g(r * self.ky), fl, st, da))

    def dot(self, p, c='tinta', r=0.05):
        self.t.append('\\fill[%s] %s circle (%spt);' % (COL[c][0], self._pt(p), g(2.3)))
        x, y = self.px(p)
        self.v.append('<circle cx="%s" cy="%s" r="3.2" fill="%s"/>' % (g(x), g(y), COL[c][1]))

    def arc(self, ctr, r, a0, a1, c='tinta', w=1.0, arrow=False, dash=False):
        tc, hc = COL[c]
        opts = [tc, 'line width=%spt' % g(0.8 * w)]
        if arrow:
            opts.append('-{Stealth[length=2mm,width=1.4mm]}')
        if dash:
            opts.append('dash pattern=on 3pt off 2.5pt')
        sx = ctr[0] + r * math.cos(math.radians(a0))
        sy = ctr[1] + r * math.sin(math.radians(a0))
        self.t.append('\\draw[%s] %s arc (%s:%s:%s);' % (','.join(opts), self._pt((sx, sy)), g(a0), g(a1), g(r)))
        n = max(8, int(abs(a1 - a0) / 4))
        pts = [(ctr[0] + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
                ctr[1] + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
        P = [self.px(p) for p in pts]
        end = P[-1]
        if arrow:
            P2 = P[:-1]
            prev = P[-3] if len(P) > 3 else P[-2]
            # acortar un poco el final
            P2 = P[:-2] if len(P) > 4 else P[:-1]
            Pd = ' '.join('%s,%s' % (g(x), g(y)) for x, y in P2)
            self.v.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (Pd, hc, g(1.2 * w)))
            self.v.append(self._head(P[-3] if len(P) > 4 else P[-2], end, hc, L=7, Wd=3.2))
        else:
            Pd = ' '.join('%s,%s' % (g(x), g(y)) for x, y in P)
            da = ' stroke-dasharray="5 4"' if dash else ''
            self.v.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"%s/>' % (Pd, hc, g(1.2 * w), da))

    def curve(self, fn, x0, x1, n=90, c='verdeazul', w=1.3, dash=False):
        pts = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n
            pts.append((x, fn(x)))
        tc, hc = COL[c]
        self.t.append('\\draw[%s,line width=%spt] %s;' % (tc, g(0.8 * w), ' -- '.join(map(self._pt, pts))))
        P = ' '.join('%s,%s' % tuple(map(g, self.px(p))) for p in pts)
        self.v.append('<polyline points="%s" fill="none" stroke="%s" stroke-width="%s"/>' % (P, hc, g(1.2 * w)))

    def text(self, p, label, anc='c', c='tinta', size=13):
        tex, sv = label if isinstance(label, tuple) else (label, plano(label))
        tc, hc = COL[c]
        a = ANC[anc]
        opts = ([a] if a else []) + ['text=%s' % tc, 'inner sep=2pt']
        self.t.append('\\node[%s] at %s {\\small %s};' % (','.join(opts), self._pt(p), tex))
        x, y = self.px(p)
        dx = dy = 0
        ta = 'middle'
        if anc == 'r':
            dx, ta, dy = 5, 'start', size * 0.35
        elif anc == 'l':
            dx, ta, dy = -5, 'end', size * 0.35
        elif anc == 'a':
            dy = -6
        elif anc == 'b':
            dy = size + 1
        elif anc == 'ar':
            dx, ta, dy = 4, 'start', -5
        elif anc == 'al':
            dx, ta, dy = -4, 'end', -5
        elif anc == 'br':
            dx, ta, dy = 4, 'start', size + 1
        elif anc == 'bl':
            dx, ta, dy = -4, 'end', size + 1
        else:
            dy = size * 0.35
        self.v.append('<text x="%s" y="%s" text-anchor="%s" font-size="%s" fill="%s" font-family="serif">%s</text>' % (
            g(x + dx), g(y + dy), ta, size, hc, escape(sv)))

    # ---------- piezas de uso frecuente ----------
    def axes(self, x0, x1, y0, y1, xl=None, yl=None, c='tinta'):
        self.line((x0, 0), (x1, 0), c=c, arrow=True)
        self.line((0, y0), (0, y1), c=c, arrow=True)
        if xl:
            self.text((x1, 0), xl, 'br')
        if yl:
            self.text((0, y1), yl, 'ar')

    def resistor(self, p, q, n=6, amp=0.14, c='tinta'):
        """Resistencia en zigzag entre p y q (segmento horizontal o vertical)."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy)
        ux_, uy_ = dx / L, dy / L
        nx, ny = -uy_, ux_
        lead = 0.14 * L
        a = (p[0] + ux_ * lead, p[1] + uy_ * lead)
        b = (q[0] - ux_ * lead, q[1] - uy_ * lead)
        pts = [p, a]
        m = 2 * n
        for i in range(1, m):
            s = i / m
            side = 1 if i % 2 else -1
            pts.append((a[0] + (b[0] - a[0]) * s + nx * amp * side, a[1] + (b[1] - a[1]) * s + ny * amp * side))
        pts += [b, q]
        self.poly(pts, c=c, close=False)

    def battery(self, ctr, horizontal=False, c='tinta'):
        x, y = ctr
        if horizontal:
            self.line((x - 0.12, y - 0.3), (x - 0.12, y + 0.3), c=c, w=1.6)
            self.line((x + 0.12, y - 0.18), (x + 0.12, y + 0.18), c=c, w=1.6)
        else:
            self.line((x - 0.3, y + 0.12), (x + 0.3, y + 0.12), c=c, w=1.6)
            self.line((x - 0.18, y - 0.12), (x + 0.18, y - 0.12), c=c, w=1.6)

    # ---------- salida ----------
    def tikz(self):
        head = '\\begin{tikzpicture}[x=%scm,y=%scm]' % (g(self.ux), g(self.uy))
        return head + '\n' + '\n'.join(self.t) + '\n\\end{tikzpicture}'

    def svg(self, alt):
        return '<svg viewBox="0 0 %s %s" width="%s" style="overflow:visible" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="%s">%s</svg>' % (
            g(self.W), g(self.H), g(self.W), escape(alt, {'"': '&quot;'}), ''.join(self.v))
