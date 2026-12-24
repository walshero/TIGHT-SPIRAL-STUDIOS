# recut.py: one framing rule for every reveal photo (director condition 1, 2026-12-24).
# Each source gets measured eye line, chin and face centre (fractions of the fetched image).
# Output 360x450: eyes at EYE_Y, eye-to-chin = EC of the height, face centred. Crop and one warm tone only.
import json, sys
from PIL import Image, ImageOps, ImageStat
import os
SRCS=['/home/claude/tight-spiral-studios/art-department/commons-scout/cyl-family-v3b-fetch/','/home/claude/tight-spiral-studios/art-department/commons-scout/cyl-family-v3c-kennedy-fetch/']
EYE_Y, EC, OW, OH = 0.44, 0.27, 360, 450
M = json.load(open('src/face-marks.json'))
MAT=(246,238,222)
def duo(im):
    g = ImageOps.autocontrast(im.convert('L'), cutoff=1)
    # equalise overall brightness: shift so the mean lands at 128
    m = ImageStat.Stat(g).mean[0]; g = g.point(lambda v: max(0, min(255, round(v + (128 - m)*0.8))))
    return ImageOps.colorize(g, (29,24,18), (246,238,222))
out={}
for k,(eye,chin,cx) in M.items():
    im = Image.open([d for d in SRCS if os.path.exists(d+k+'.jpg')][0]+k+'.jpg').convert('RGB'); W,H = im.size
    ec = (chin-eye)*H; ch = ec/EC; cw = ch*OW/OH
    top = eye*H - EYE_Y*ch; left = cx*W - cw/2
    box = [round(left), round(top), round(left+cw), round(top+ch)]
    pad = max(0,-box[0], -box[1], box[2]-W, box[3]-H)
    canvas = Image.new('RGB',(W+2*int(pad)+2, H+2*int(pad)+2), MAT); canvas.paste(im,(int(pad)+1,int(pad)+1))
    b = [x+int(pad)+1 for x in box]
    c = duo(canvas.crop(b).resize((OW,OH), Image.LANCZOS))
    # every photo sits as a pasted print on the same paper mat: at least MATW of mat on each side,
    # more where the source frame ends. Same rule for all, so no photo reads as lesser.
    from PIL import ImageDraw
    MATW = 14; sx = OW/cw
    r = [(-box[0])*sx, (-box[1])*sx, (W-box[0])*sx, (H-box[1])*sx]
    r = [round(max(MATW,r[0])), round(max(MATW,r[1])), round(min(OW-MATW,r[2])), round(min(OH-MATW,r[3]))]
    framed = Image.new('RGB',(OW,OH),MAT); framed.paste(c.crop(r),(r[0],r[1]))
    ImageDraw.Draw(framed).rectangle([r[0]-1,r[1]-1,r[2],r[3]], outline=(29,24,18), width=3)
    c = framed
    c.save('portraits3/'+k+'.jpg', quality=82, optimize=True)
    out[k]={'pad_px':round(pad), 'mean':round(ImageStat.Stat(c.convert('L')).mean[0])}
print(json.dumps(out))
