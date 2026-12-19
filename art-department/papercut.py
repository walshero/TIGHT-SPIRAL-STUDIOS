#!/usr/bin/env python3
"""papercut.py SRC OUT [--w 880] [--h 560] [--colors 6] [--ground #rrggbb] [--seed N] [--focus x,y]
Turn a photo into a cut-paper print: flat colour layers (each a sheet of paper),
a faint grain, a hand-torn white margin and a soft drop shadow on the stage ground.
Same treatment for every plate, so licensed photos and studio plates read as one set."""
import sys, random, argparse
from PIL import Image, ImageFilter, ImageOps, ImageDraw, ImageChops

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--w', type=int, default=880); ap.add_argument('--h', type=int, default=560)
ap.add_argument('--colors', type=int, default=6)
ap.add_argument('--ground', default='#2b2620')
ap.add_argument('--seed', type=int, default=7)
ap.add_argument('--focus', default='0.5,0.5')
a = ap.parse_args()
random.seed(a.seed)

W, H = a.w, a.h
M = 26                     # margin of stage ground around the sheet
fx, fy = [float(v) for v in a.focus.split(',')]

im = Image.open(a.src).convert('RGB')
iw, ih = W - 2 * M, H - 2 * M
# cover-crop to the inner box around the focus point
r = max(iw / im.width, ih / im.height)
im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
x0 = int(min(max(fx * im.width - iw / 2, 0), im.width - iw))
y0 = int(min(max(fy * im.height - ih / 2, 0), im.height - ih))
im = im.crop((x0, y0, x0 + iw, y0 + ih))

# flatten: smooth, then cut into a few paper colours
im = im.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.SMOOTH_MORE)
im = ImageOps.autocontrast(im, cutoff=1)
q = im.quantize(colors=a.colors, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
q = q.convert('RGB').filter(ImageFilter.ModeFilter(9))

# a thin dark cut line where two paper colours meet (the edge of a sheet)
edges = q.convert('L').filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 18 else 0)
edges = edges.filter(ImageFilter.MaxFilter(3))
shade = Image.new('RGB', q.size, (30, 24, 18))
q = Image.composite(shade, q, edges.point(lambda v: 70 if v else 0))

# paper grain
grain = Image.effect_noise(q.size, 22).convert('RGB')
q = ImageChops.blend(q, ImageChops.multiply(q, ImageOps.autocontrast(grain, cutoff=2).point(lambda v: 205 + v // 5)), 0.55)

# torn white margin: a jagged polygon a few px outside the print
def torn(w, h, pad, jag):
    pts = []
    def edge(xa, ya, xb, yb, n):
        for i in range(n):
            t = i / n
            pts.append((xa + (xb - xa) * t + random.uniform(-jag, jag), ya + (yb - ya) * t + random.uniform(-jag, jag)))
    edge(-pad, -pad, w + pad, -pad, 60); edge(w + pad, -pad, w + pad, h + pad, 40)
    edge(w + pad, h + pad, -pad, h + pad, 60); edge(-pad, h + pad, -pad, -pad, 40)
    return pts

g = tuple(int(a.ground[i:i + 2], 16) for i in (1, 3, 5))
out = Image.new('RGB', (W, H), g)
sheet = Image.new('L', (W, H), 0)
ImageDraw.Draw(sheet).polygon([(x + M, y + M) for x, y in torn(iw, ih, 9, 2.6)], fill=255)
shadow = sheet.filter(ImageFilter.GaussianBlur(7)).point(lambda v: v * 0.55)
out.paste(Image.new('RGB', (W, H), (0, 0, 0)), (5, 7), shadow)
out.paste(Image.new('RGB', (W, H), (246, 240, 228)), (0, 0), sheet)
inner = Image.new('L', (iw, ih), 0)
ImageDraw.Draw(inner).polygon(torn(iw - 12, ih - 12, 0, 1.6), fill=255)
inner = inner.transform((iw, ih), Image.AFFINE, (1, 0, -6, 0, 1, -6))
out.paste(q, (M, M), inner)
out.save(a.out, 'JPEG', quality=74, optimize=True, progressive=True)
print(a.out, out.size)
