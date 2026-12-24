#!/usr/bin/env python3
"""portrait.py SRC OUT --focus x,y
Same treatment for every candidate: crop to 4:5 head and shoulders, one warm tone over the whole
picture (no retouching of face or setting), 360x450 JPEG. The paper frame is drawn by the game."""
import sys, argparse
from PIL import Image, ImageOps
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('out'); ap.add_argument('--focus', default='0.5,0.3'); ap.add_argument('--zoom', type=float, default=1.0)
a = ap.parse_args(); fx, fy = map(float, a.focus.split(','))
im = Image.open(a.src).convert('L')
W, H = 360, 450
r = max(W / im.width, H / im.height) * a.zoom
im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
x0 = int(min(max(fx * im.width - W / 2, 0), im.width - W)); y0 = int(min(max(fy * im.height - H / 2, 0), im.height - H))
im = im.crop((x0, y0, x0 + W, y0 + H))
im = ImageOps.autocontrast(im, cutoff=0.5)
tone = ImageOps.colorize(im, black=(29, 24, 18), white=(246, 238, 222))
tone.save(a.out, 'JPEG', quality=78, optimize=True, progressive=True)
print(a.out)
