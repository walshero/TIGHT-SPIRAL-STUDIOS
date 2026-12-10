# v0.21 blockout (World Bible 2026-12-10): squares first, then the buildings that frame them, then dressing at the edges.
# Replaces the accreted place.py packer. Every district is an open square; tall buildings stand on its north arc
# (their sprites rise away from the square), kiosks face in, low things take the south arc.
import json, math
from shapely.geometry import Polygon, Point, LineString, box
from shapely.ops import unary_union
from shapely import affinity
I = json.load(open('isle.json')); D = json.load(open('props.json'))
DC = I['districts']; Y = 0.75                     # screen ellipse ratio for rings
R_SQ = {'Market': 200, 'Lobby': 180, 'University': 185, 'Pier': 170, 'Palace gardens': 180, 'Windmill Hill': 170}

# district sheet: (kind, angle deg, ring radius, role)  angle -90 = north (up the screen)
# v0.21 designed positions (footprint centres, world px), authored on the plan; the solver only nudges within 140 px
SHEET = {
 'Market':        [('pagoda', 2160, 470), ('crates', 2420, 570), ('maildrop', 2410, 780), ('train', 1860, 540), ('loteria', 1880, 880), ('emptyH', 2330, 1000)],
 'Lobby':         [('snail', 1300, 530)],
 'University':    [('clock', 770, 420), ('news', 1010, 460), ('glyphs', 1060, 760), ('planter', 560, 830)],
 'Pier':          [('fishhouse', 360, 1180), ('aquarium', 760, 1000), ('iowcart', 790, 1230)],
 'Palace gardens':[('palace', 2570, 1250), ('fort', 1700, 1790), ('planter', 2070, 1520), ('planter', 2590, 1500)],
 'Windmill Hill': [('windmill', 1560, 300), ('turbine', 1800, 230), ('turbine', 1870, 270), ('turbine', 1940, 315)],
}
land = unary_union([Polygon(p).buffer(0) for p in I['land']])
inland = land.buffer(-30)
LANE = unary_union([LineString(r).buffer(34) for r in I['roads'] if len(r) > 1])
SQ = {k: affinity.scale(Point(*DC[k]).buffer(R_SQ[k]), 1, Y) for k in DC}
SQU = unary_union(list(SQ.values()))

def fpc(k):
    f = D[k]['fp']; return sum(p[0] for p in f) / len(f), sum(p[1] for p in f) / len(f)
def at(k, cx, cy, flip=False):
    fx, fy = fpc(k); w = D[k]['w']
    if flip: fx = w - fx
    x, y = cx - fx, cy - fy
    fp = [[round(x + ((w - a) if flip else a), 1), round(y + b, 1)] for a, b in D[k]['fp']]
    return dict(p=k, x=round(x, 1), y=round(y, 1), fp=fp, **({'flip': 1} if flip else {}))
def sbox(i): d = D[i['p']]; return box(i['x'], i['y'], i['x'] + d['w'], i['y'] + d['h'])

props = []; bld = []; log = []
for dist, rows in SHEET.items():
    c = DC[dist]
    for k, tx0, ty0 in rows:
        best = None; WHY = {}
        OKLAND = land.buffer(50) if k == 'fishhouse' else inland   # the fish house stands on the shore, half on piles
        TRY = [(0, 0)] + [(r * math.cos(t), r * math.sin(t) * .8) for r in range(10, 150, 10) for t in [n * math.pi / 8 for n in range(16)]]
        for dx, dy in TRY:
            if True:
                i = at(k, tx0 + dx, ty0 + dy)
                P = Polygon(i['fp'])
                sb = sbox(i)
                why = ('top' if i['y'] < 4 else 'land' if not OKLAND.contains(P) else 'square' if P.intersects(SQU) else 'lane' if P.buffer(10).intersects(LANE)
                       else 'footprint' if any(P.buffer(26).intersects(Polygon(q['fp'])) for q in bld)
                       else 'sprite:' + next((q['p'] for q in bld if sb.intersection(sbox(q)).area / min(sb.area, sbox(q).area) > .12), '') )
                if why != 'sprite:': WHY[why] = WHY.get(why, 0) + 1; continue
                best = (math.hypot(dx, dy), i); break
        if not best: log.append(('NO SLOT', dist, k, tx0, ty0, dict(sorted(WHY.items(), key=lambda t: -t[1])[:4]))); continue
        i = best[1]; i['fixed'] = 1; props.append(i); bld.append(i)

# stilt huts stand in the water off the Pier
pc = DC['Pier']
for k, dx, dy in (('stilt1', -330, 120), ('stilt2', -420, 30), ('stilt1', -300, 230)):
    for s in range(0, 400, 12):
        cx, cy = pc[0] + dx - s * .7, pc[1] + dy + s * .3
        i = at(k, cx, cy); P = Polygon(i['fp'])
        if not P.intersects(land.buffer(30)) and not any(P.buffer(20).intersects(Polygon(q['fp'])) for q in props) and all(sbox(i).intersection(sbox(q)).area / sbox(i).area < .1 for q in bld):
            props.append(i); break

# dressing at the edges: lantern posts on the south rim of the busy squares, palms by building corners, trees on the outer ring
def free(i, pad=14, vs_bld=.10):
    P = Polygon(i['fp'])
    if not inland.contains(P) or P.buffer(pad).intersects(LANE.buffer(-12)): return False
    if any(P.buffer(pad).intersects(Polygon(q['fp'])) for q in props): return False
    sb = sbox(i)
    return all(sb.intersection(sbox(q)).area / sb.area <= vs_bld for q in bld)
for dist, n, angs in (('Market', 6, (20, 48, 76, 104, 132, 160)), ('Lobby', 3, (40, 90, 140))):
    c = DC[dist]; r = R_SQ[dist] + 26
    for a in angs:
        for da in (0, 6, -6, 12, -12):
            i = at('lightpost', c[0] + r * math.cos(math.radians(a + da)), c[1] + r * math.sin(math.radians(a + da)) * Y)
            P = Polygon(i['fp'])
            if inland.contains(P) and not P.intersects(LANE.buffer(-14)) and not any(P.buffer(8).intersects(Polygon(q['fp'])) for q in props):
                i['fixed'] = 1; props.append(i); break
palms = 0
for q in list(bld):
    if palms >= 8: break
    x0, y0, x1, y1 = Polygon(q['fp']).bounds
    for cx, cy in ((x1 + 40, y1 + 6), (x0 - 40, y1 + 6)):
        k = 'palmA' if palms % 2 == 0 else 'palmB'; i = at(k, cx, cy)
        if free(i, 10, .25) and not Polygon(i['fp']).intersects(SQU): i['fixed'] = 1; props.append(i); palms += 1; break
trees = 0; T = ['treeX1', 'treeX2']
for dist in DC:
    c = DC[dist]; got = 0
    for a in range(-170, 190, 23):
        for r in (470, 540, 610):
            cx, cy = c[0] + r * math.cos(math.radians(a)), c[1] + r * math.sin(math.radians(a)) * Y
            i = at(T[trees % 2], cx, cy, flip=bool(trees % 3 == 1)); P = Polygon(i['fp']); w, h = D[i['p']]['w'], D[i['p']]['h']
            can = box(i['x'] + w * .1, i['y'], i['x'] + w * .9, i['y'] + h * .7)
            if not free(i, 30, .05) or can.intersects(SQU) or can.intersects(LANE): continue
            if any(math.hypot(DC[o][0] - cx, DC[o][1] - cy) < 330 for o in DC): continue
            props.append(i); trees += 1; got += 1; break
        if got >= 3: break

import random
random.seed(21); groves = 0; LAND_PTS = []; GR = {}
x0_, y0_, x1_, y1_ = inland.bounds
for _ in range(9000):
    if groves >= 24: break
    cx, cy = random.uniform(x0_, x1_), random.uniform(y0_, y1_)
    if not inland.contains(Point(cx, cy)) or any(math.hypot(DC[o][0] - cx, DC[o][1] - cy) < 380 for o in DC): continue
    if any(math.hypot(t[0] - cx, t[1] - cy) < 150 for t in LAND_PTS): continue
    i = at(T[groves % 2], cx, cy, flip=bool(random.random() < .5)); w, h = D[i['p']]['w'], D[i['p']]['h']
    can = box(i['x'] + w * .1, i['y'], i['x'] + w * .9, i['y'] + h * .7)
    r_ = 'top' if i['y'] < 4 else 'free' if not free(i, 30, .25) else 'sq' if can.intersects(SQU) else 'lane' if can.intersects(LANE.buffer(20)) else ''
    GR[r_] = GR.get(r_, 0) + 1
    if r_: continue
    props.append(i); LAND_PTS.append((cx, cy)); groves += 1
print('groves', groves, GR)
DIS = {}
for i in props:
    fx, fy = Polygon(i['fp']).centroid.coords[0]
    DIS[id(i)] = min(DC, key=lambda k: math.hypot(DC[k][0] - fx, DC[k][1] - fy))
# paving: each square plus a skirt that reaches its buildings' fronts; Pier is deck, University flag
KIND = {'University': 'flag', 'Pier': 'deck'}
plazas = []
for k in DC:
    if k == 'Windmill Hill': continue
    g = affinity.scale(Point(*DC[k]).buffer(R_SQ[k] + 90), 1, Y)
    aprons = [Polygon(q['fp']).buffer(46) for q in bld if DIS[id(q)] == k and q['p'] in ('maildrop', 'loteria', 'glyphs', 'aquarium', 'clock')]
    g = unary_union([g] + aprons).buffer(24).buffer(-24)
    g = g.intersection(land.buffer(-26))
    for gg in getattr(g, 'geoms', [g]):
        plazas.append(dict(kind=KIND.get(k, 'brick'), p=[[round(x, 1), round(y, 1)] for x, y in gg.exterior.coords]))
I.update(props=props, plazas=plazas, districts=DC)
json.dump(I, open('isle_world.json', 'w'))
print('buildings', len(bld), 'props', len(props), 'palms', palms, 'trees', trees, 'plazas', len(plazas))
for l in log: print(*l)
