#!/usr/bin/env python3
"""World Layout: arithmetic for iso world composition (Xenos and any TSP iso world).

Founder verdicts it encodes:
  2026-11-25 v0.13  "a shadow of the original" (sparse, empty grass)
  2026-12-10 v0.20  "too compact and there's too much overlap"
So the world has a floor AND a ceiling: open squares, not packed lots; dense edges, not empty fields.

Reads the live build through its debug hook (?debug=2 exposes window.__xen: OBJS, DIST, findPath).
Checks
  L-OVERLAP  building sprites overlapping each other by more than 15% of the smaller one
             (small dressing excluded: lights, lamps, palms, carts, beds, trees count only against buildings)
  L-COVER    share of land covered by building sprites, whole island (target 30 to 45%)
  L-SQUARE   open square at each district centre: radius with no building footprint (target >= 170 px)
  L-WALK     walk time between neighbouring districts at the build's walk speed (target 4 to 9 s)
  L-RING     each district has 3 or more buildings on the ring 170 to 420 px from its centre (edges, not fields)
Exit 1 on any HALT. Usage: world-layout.py <build.html> [--speed px_per_s]
"""
import asyncio, json, math, sys, itertools

SMALL = ('lightpost', 'palm', 'lampX', 'cartM')
DRESS = ('bed', 'tree')

JS = """() => {
  const X = window.__xen; if (!X) return null;
  const O = X.OBJS.map(o => ({k: o.kind, x: o.x, y: o.y, w: o.w, h: o.h, cx: o.cx, cy: o.cy,
     fx0: o.fx0, fx1: o.fx1, front: o.front}));
  const D = {}; for (const k in X.DIST) D[k] = [X.DIST[k].x, X.DIST[k].y];
  const names = Object.keys(D), walks = {};
  for (const a of names) for (const b of names) if (a < b) {
    const p = X.findPath([D[a][0], D[a][1] + 30], [D[b][0], D[b][1] + 30]);
    let L = 0; if (p && p.length) L = Math.hypot(p[0][0] - D[a][0], p[0][1] - D[a][1] - 30); if (p) for (let i = 1; i < p.length; i++)   /* findPath omits the start point */ L += Math.hypot(p[i][0] - p[i-1][0], p[i][1] - p[i-1][1]);
    walks[a + '|' + b] = p ? Math.round(L) : -1;
  }
  let land = 0, cov = 0; const S = 16;
  const W = X.W || 2250, H = X.H || 1500;
  const bld = O.filter(o => !/^(lightpost|palm|lampX|cartM|bed|tree)/.test(o.k));
  for (let y = 0; y < H; y += S) for (let x = 0; x < W; x += S) {
    if (!X.walkPt(x, y) && !bld.some(o => x > o.x && x < o.x + o.w && y > o.y && y < o.y + o.h)) continue;
    land++; if (bld.some(o => x > o.x && x < o.x + o.w && y > o.y && y < o.y + o.h)) cov++;
  }
  return {O, D, walks, cover: land ? cov / land : 0, speed: X.SPEED || null};
}"""


async def grab(path):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome')
        pg = await b.new_page(viewport={'width': 1280, 'height': 800})
        await pg.goto('file://' + path + '?debug=2'); await pg.wait_for_timeout(2500)
        r = await pg.evaluate(JS); await b.close(); return r


def main():
    path = sys.argv[1]; speed = 147.0   # engine: SPEED 115*CH(0.8), x1.6 on paths over 3 nodes
    if '--speed' in sys.argv: speed = float(sys.argv[sys.argv.index('--speed') + 1])
    import os; r = asyncio.run(grab(os.path.abspath(path)))
    if not r: print('HALT  L-HOOK  no window.__xen; build exposes no debug hook (NOT ARMED)'); sys.exit(1)
    O = r['O']; halts = []; warns = []
    kind = lambda o: o['k']
    bld = [o for o in O if not kind(o).startswith(SMALL + DRESS)]
    dress = [o for o in O if kind(o).startswith(DRESS)]

    def ov(a, b):
        ix = max(0, min(a['x'] + a['w'], b['x'] + b['w']) - max(a['x'], b['x']))
        iy = max(0, min(a['y'] + a['h'], b['y'] + b['h']) - max(a['y'], b['y']))
        return ix * iy / min(a['w'] * a['h'], b['w'] * b['h'])
    pairs = [(round(ov(a, b), 2), kind(a), kind(b)) for a, b in itertools.combinations(bld, 2) if ov(a, b) > .15]
    pairs += [(round(ov(a, b), 2), kind(a), kind(b)) for a in dress for b in bld if ov(a, b) > .35]
    pairs.sort(reverse=True)
    (halts if pairs else []).append(f'L-OVERLAP  {len(pairs)} overlapping pairs; worst {pairs[:6]}')

    c = r['cover']
    if c > .45: halts.append(f'L-COVER  buildings cover {c:.0%} of land (ceiling 45%: too compact)')
    elif c < .30: halts.append(f'L-COVER  buildings cover {c:.0%} of land (floor 30%: too sparse)')

    for n, (x, y) in r['D'].items():
        rad = min([math.hypot(o['cx'] - x, o['cy'] - y) for o in bld] or [9e9])
        if rad < 170: halts.append(f'L-SQUARE  {n}: nearest building footprint {rad:.0f} px from centre (want >= 170)')
        ring = sum(1 for o in bld if 170 <= math.hypot(o['cx'] - x, o['cy'] - y) <= 420)
        if ring < 3: warns.append(f'L-RING  {n}: {ring} buildings frame the square (want 3+)')

    D = r['D']; names = list(D)
    for a in names:  # neighbour = nearest other district
        b = min((m for m in names if m != a), key=lambda m: math.hypot(D[m][0] - D[a][0], D[m][1] - D[a][1]))
        L = r['walks'].get('|'.join(sorted([a, b])), -1)
        if L < 0: halts.append(f'L-WALK  {a} to {b}: no path'); continue
        t = L / speed
        if t > 9: halts.append(f'L-WALK  {a} to {b}: {t:.1f} s (ceiling 9)')
        if t < 4: warns.append(f'L-WALK  {a} to {b}: {t:.1f} s (floor 4: districts run together)')

    print(f'=== World Layout: {path}')
    print(f'    buildings {len(bld)}, dressing {len(dress)}, land covered {c:.0%}')
    for h in halts: print('HALT  ' + h)
    for w in warns: print('WARN  ' + w)
    print('=== ' + ('HALT' if halts else 'SHIP'))
    sys.exit(1 if halts else 0)


if __name__ == '__main__':
    main()
