#!/usr/bin/env python3
"""Bookmark-tag overlay.
Usage: python3 -I bookmark_tag.py photo.jpg out.jpg config.json

Faithful to the photo-bookmark-tag skill spec: photo kept whole (no crop),
a slightly tilted hanging tag pasted in one corner. Paper off-white, black
text + gold title, red "网红打卡点" pill, red location pin.

Two local adaptations (noted, behaviour unchanged):
- Font paths point at fonts/ next to this script (Anton / Montserrat /
  Cardo, free OFL fonts) and the system Noto Sans CJK SC Bold
  (the spec asked for Black; this machine has Bold, index 2 = SC).
- The photo is converted to RGBA before alpha_composite (PIL requires
  RGBA for that call; the original would raise on an RGB photo).
"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
photo, out, cfgp = sys.argv[1:4]; C = json.load(open(cfgp))
BASE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(BASE, 'fonts') + os.sep
ANTON = G + 'Anton-Regular.ttf'; CI = G + 'Cardo-Italic.ttf'
CJK = os.environ.get('BOOKMARK_CJK_FONT', '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc')
def mont(s, w):
    f = ImageFont.truetype(G + 'Montserrat[wght].ttf', s); f.set_variation_by_axes([w]); return f
PAPER = (246, 238, 222); INK = (16, 14, 14); GOLD = (200, 152, 52); RED = (228, 48, 34)
src = Image.open(photo).convert('RGB')
W = C.get('width', 1500); H = round(src.height * W / src.width)
im = src.resize((W, H), Image.LANCZOS)
im = ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.08)).enhance(1.12).convert('RGBA')
TW, TH, oy = 420, 640, 90
t = Image.new('RGBA', (TW, TH + oy), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
d.rounded_rectangle((0, oy, TW - 1, oy + TH - 1), 20, fill=PAPER)
x = 16
while x < TW - 16:
    d.line((x, oy + 16, min(x + 12, TW - 16), oy + 16), fill=INK, width=2)
    d.line((x, oy + TH - 17, min(x + 12, TW - 16), oy + TH - 17), fill=INK, width=2); x += 20
y = oy + 16
while y < oy + TH - 16:
    d.line((16, y, 16, min(y + 12, oy + TH - 16)), fill=INK, width=2)
    d.line((TW - 17, y, TW - 17, min(y + 12, oy + TH - 16)), fill=INK, width=2); y += 20
d.ellipse((TW / 2 - 15, oy + 34, TW / 2 + 15, oy + 64), fill=(255, 255, 255), outline=INK, width=3)
d.line([(TW / 2, oy + 49), (TW / 2 + 30, oy + 10), (TW / 2 + 60, 0)], fill=RED, width=7, joint='curve')
d.line([(TW / 2, oy + 49), (TW / 2 - 26, oy + 20), (TW / 2 - 34, oy - 8)], fill=RED, width=7, joint='curve')
def width(s, f, tr=0): return sum(f.getlength(ch) for ch in s) + tr * (len(s) - 1)
def line(s, f, x, y, fill, tr=0):
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill, anchor='ls'); x += f.getlength(ch) + tr
def fit(s, target, maxh=None):
    f = ImageFont.truetype(ANTON, 100); return ImageFont.truetype(ANTON, min(int(100 * target / width(s, f)), maxh or 999))
P = 34; iw = TW - 2 * P
if C.get('kicker'):
    line(C['kicker'].upper(), mont(15, 800), P, oy + 112, INK, 4)
if C.get('title1'):
    d.text((P - 2, oy + 220), C['title1'].upper(), font=fit(C['title1'].upper(), iw, 125), fill=INK, anchor='ls')
if C.get('title2'):
    d.text((P - 2, oy + 336), C['title2'].upper(), font=fit(C['title2'].upper(), iw, 125), fill=GOLD, anchor='ls')
d.rectangle((P, oy + 348, TW - P, oy + 351), fill=INK)
cjk = lambda s: ImageFont.truetype(CJK, s, index=2)
w = 0
if C.get('pill1'):
    fp = cjk(26); w = width(C['pill1'], fp, 2) + 40
    d.rounded_rectangle((P, oy + 372, P + w, oy + 420), 24, fill=RED)
    line(C['pill1'], fp, P + 20, oy + 407, (255, 255, 255), 2)
if C.get('pill2'):
    f2 = mont(15, 800); w2 = width(C['pill2'].upper(), f2, 2) + 36
    d.rounded_rectangle((P + w + 10, oy + 372, P + w + 10 + w2, oy + 420), 24, outline=INK, width=3)
    line(C['pill2'].upper(), f2, P + w + 28, oy + 402, INK, 2)
if C.get('address1'):
    px, py = P + 16, oy + 478
    d.ellipse((px - 16, py - 16, px + 16, py + 16), fill=RED)
    d.polygon([(px - 12, py + 7), (px + 12, py + 7), (px, py + 34)], fill=RED)
    d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=PAPER)
    d.text((P + 50, oy + 490), C['address1'], font=fit(C['address1'], iw - 50, 40), fill=INK, anchor='ls')
if C.get('address2'):
    d.text((P + 50, oy + 524), C['address2'], font=ImageFont.truetype(CI, 28), fill=INK, anchor='ls')
d.rectangle((P, oy + 554, TW - P, oy + 556), fill=INK)
if C.get('credit'):
    d.text((P, oy + 588), C['credit'], font=ImageFont.truetype(CI, 20), fill=INK, anchor='ls')
if C.get('footer'):
    d.text((P, oy + 616), C['footer'], font=cjk(16), fill=INK, anchor='ls')
t = t.rotate(C.get('angle', 5), resample=Image.BICUBIC, expand=True)
sh = Image.new('RGBA', t.size, (0, 0, 0, 255))
sh.putalpha(t.getchannel('A').point(lambda v: int(v * .55)))
sh = sh.filter(ImageFilter.GaussianBlur(10))
if len(sys.argv) > 4 and sys.argv[4] == '--tag-only':
    m = 28
    canvas = Image.new('RGBA', (t.width + 2 * m, t.height + 2 * m), (0, 0, 0, 0))
    canvas.alpha_composite(sh, (m + 8, m + 12))
    canvas.alpha_composite(t, (m, m))
    canvas.save(out)
    sys.exit(0)
cx = {'br': (W - t.width - 30, H - t.height - 20), 'bl': (30, H - t.height - 20), 'tr': (W - t.width - 30, 20), 'tl': (30, 20)}[C.get('corner', 'br')]
im.alpha_composite(sh, (cx[0] + 8, cx[1] + 12))
im.alpha_composite(t, cx)
im.convert('RGB').save(out, quality=95)
