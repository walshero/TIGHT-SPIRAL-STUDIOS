# Top-down blockout plan for founder review: land, lanes, squares, building footprints and sprite boxes, labels.
import json, sys
from PIL import Image, ImageDraw, ImageFont
W = json.load(open('isle_world.json')); D = json.load(open('props.json'))
s = 0.5; out = sys.argv[1] if len(sys.argv) > 1 else 'plan.png'
im = Image.new('RGB', (int(W['W'] * s), int(W['H'] * s)), (24, 70, 110)); d = ImageDraw.Draw(im)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 12)
for p in W['land']: d.polygon([(x * s, y * s) for x, y in p], fill=(120, 170, 90))
for p in W.get('pave', []): d.polygon([(x * s, y * s) for x, y in p], fill=(205, 180, 130))
for r in W['roads']: d.line([(x * s, y * s) for x, y in r], fill=(150, 120, 80), width=3)
SMALL = ('lightpost', 'palm', 'lampX', 'cartM')
for i in W['props']:
    k = i['p']; w, h = D[k]['w'], D[k]['h']
    if k.startswith(SMALL): d.ellipse([i['fp'][0][0] * s - 3, i['fp'][0][1] * s - 3, i['fp'][0][0] * s + 3, i['fp'][0][1] * s + 3], fill=(250, 230, 120)); continue
    col = (40, 110, 50) if k.startswith('tree') else (120, 90, 60) if k.startswith('bed') else (60, 60, 90)
    if not k.startswith(('tree', 'bed')): d.rectangle([i['x'] * s, i['y'] * s, (i['x'] + w) * s, (i['y'] + h) * s], outline=(230, 230, 250), width=1)
    d.polygon([(x * s, y * s) for x, y in i['fp']], fill=col, outline=(20, 20, 20))
    if not k.startswith(('tree', 'bed', 'stilt')):
        cx = sum(x for x, y in i['fp']) / len(i['fp']) * s; cy = max(y for x, y in i['fp']) * s + 2
        d.text((cx, cy), k, fill=(255, 255, 255), font=f, anchor='mt', stroke_width=2, stroke_fill=(0, 0, 0))
for n, (x, y) in W['districts'].items():
    d.ellipse([(x - 170) * s, (y - 170 * .75) * s, (x + 170) * s, (y + 170 * .75) * s], outline=(255, 255, 255), width=2)
    d.text((x * s, y * s), n, fill=(255, 255, 255), font=F, anchor='mm', stroke_width=3, stroke_fill=(0, 0, 0))
im.save(out); print(out, im.size)
