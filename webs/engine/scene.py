"""Draws the paper-cut garden behind the web: forking branches in three depths of paper."""
import math, random
def tree(rnd, x, y, ang, length, width, depth, out, leaves, bend):
    if depth == 0 or length < 9: 
        leaves.append((x, y, ang)); return
    x2, y2 = x + math.cos(ang) * length, y + math.sin(ang) * length
    w2 = width * .7
    nx, ny = -math.sin(ang), math.cos(ang)
    mx, my = (x + x2) / 2 + nx * length * .08 * bend, (y + y2) / 2 + ny * length * .08 * bend
    f = lambda v: format(v, '.0f')
    out.append(f"M{f(x+nx*width)} {f(y+ny*width)}Q{f(mx+nx*width*.85)} {f(my+ny*width*.85)} {f(x2+nx*w2)} {f(y2+ny*w2)}L{f(x2-nx*w2)} {f(y2-ny*w2)}Q{f(mx-nx*width*.85)} {f(my-ny*width*.85)} {f(x-nx*width)} {f(y-ny*width)}Z")
    n = 2 if depth > 1 else 1
    for i in range(n):
        spread = rnd.uniform(.28, .62) * (1 if i == 0 else -1)
        tree(rnd, x2, y2, ang + spread, length * rnd.uniform(.7, .86), w2 * .92, depth - 1, out, leaves, -bend)
    if depth in (2, 3): leaves.append(((x + x2) / 2, (y + y2) / 2, ang + 1.1 * bend))
def leaf(x, y, a, s):
    c, d = math.cos(a), math.sin(a); f = lambda v: format(v, '.0f')
    p = lambda u, v: f"{f(x+c*u*s-d*v*s)} {f(y+d*u*s+c*v*s)}"
    return f"M{p(0,0)}Q{p(.5,-.45)} {p(1.3,0)} {p(.5,.45)} {p(0,0)}Z"
def layer(cls, seed, roots, depth, leafsize):
    rnd = random.Random(seed); out, leaves = [], []
    for (x, y, a, l, w) in roots: tree(rnd, x, y, a, l, w, depth, out, leaves, 1)
    return f'<g class="{cls}"><path d="{"".join(out)}"/></g><g class="{cls} lf"><path d="{"".join(leaf(x, y, a, leafsize) for x, y, a in leaves)}"/></g>'
def scene():
    up = -math.pi / 2
    return ('<svg class="scene" data-art-class="studio-cut" viewBox="0 0 1200 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">'
      '<path class="s1" d="M0 0H1200V800H0Z"/><path class="s2" d="M150 800Q90 420 330 190 600 -20 870 190 1110 420 1050 800Z"/><path class="s3" d="M270 800Q230 470 410 300 600 150 790 300 970 470 930 800Z"/>'
      + layer('s4', 7, [(330, 830, up - .12, 170, 13), (900, 830, up + .16, 160, 12)], 6, 30)
      + '<path class="s5" d="M0 700Q200 640 420 700 640 756 860 700 1040 650 1200 706V800H0Z"/>'
      + layer('s6', 21, [(70, 840, up + .2, 220, 22), (1130, 840, up - .2, 220, 22), (-10, 250, -.35, 120, 13), (1210, 250, math.pi + .35, 120, 13)], 6, 38)
      + '<path class="s7" d="M0 752Q260 700 600 752 940 800 1200 744V800H0Z"/></svg>')
