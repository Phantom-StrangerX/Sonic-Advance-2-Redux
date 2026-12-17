# Optional: made the artwork in this folder (original, no game assets). Needs Windows fonts and Pillow.
# Images that already exist are kept and only converted to the size and 8-bit format the Vita needs,
# so you can replace icon0, pic0, bg or startup .png with your own and run this before building.
import os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUT = os.path.dirname(os.path.abspath(__file__))
S = 3  # drawn large, then scaled down
def mix(a, b, t): return tuple(int(x + (y - x) * t) for x, y in zip(a, b))
def scene(w, h, text=None, sub=None, seed=7):
    W, H = w * S, h * S; rnd = random.Random(seed)
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=mix((38, 18, 74), (226, 84, 92), t * 2) if t < .5 else mix((226, 84, 92), (255, 190, 96), t * 2 - 1))
    r = int(H * .30); cx, cy = int(W * .68), int(H * .56)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 226, 150))
    hz = int(H * .70); d.rectangle([0, hz, W, H], fill=(30, 18, 58))
    for i in range(-14, 15):  # road lines running to the horizon
        d.line([(cx, hz), (cx + i * W * .16, H)], fill=(120, 60, 130), width=max(1, S))
    for i in range(1, 7):
        y = hz + (H - hz) * (i / 6) ** 2; d.line([(0, y), (W, y)], fill=(120, 60, 130), width=max(1, S))
    glow = Image.new('RGBA', (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    for _ in range(26):  # slanted speed streaks
        x, y = rnd.uniform(-.2, .9) * W, rnd.uniform(.08, .92) * H; n = rnd.uniform(.15, .5) * W; t = rnd.uniform(.004, .016) * H
        c = rnd.choice([(255, 255, 255), (120, 240, 224), (255, 170, 90)])
        g.polygon([(x, y), (x + n, y - n * .10 - t), (x + n, y - n * .10 + t)], fill=c + (rnd.randint(70, 170),))
    im = Image.alpha_composite(im.convert('RGBA'), glow)
    if text:
        size = int(H * .24)
        while True:
            f = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', size); box = f.getbbox(text)
            if box[2] - box[0] <= W * .86: break
            size -= 2
        x, y = (W - box[2] + box[0]) // 2 - box[0], int(H * .40) - (box[1] + box[3]) // 2
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((x, y + size * .06), text, font=f, fill=(20, 8, 44, 230))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(size * .05)))
        d = ImageDraw.Draw(im); d.text((x, y), text, font=f, fill=(255, 255, 255, 255), stroke_width=max(1, size // 24), stroke_fill=(38, 18, 74, 255))
        if sub:
            f2 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', int(size * .30)); b = f2.getbbox(sub)
            d.text(((W - b[2]) // 2, y + size * 1.22), sub, font=f2, fill=(255, 255, 255, 255), stroke_width=max(1, size // 30), stroke_fill=(38, 18, 74, 255))
    return im.convert('RGB').resize((w, h), Image.LANCZOS)
for name, size, text, sub in (('icon0.png', (128, 128), 'RDX', None), ('pic0.png', (960, 544), 'REDUX', 'PS VITA PORT'),
                              ('bg.png', (840, 500), None, None), ('startup.png', (280, 158), 'START', None)):
    path = os.path.join(OUT, name)
    if os.path.exists(path): im = Image.open(path).convert('RGB'); note = 'kept yours'
    else: im = scene(*size, text, sub); note = 'made'
    if im.size != size or note == 'made' or Image.open(path).mode != 'P':  # the Vita only installs 8-bit PNGs of the exact size
        if im.size != size: im = im.resize(size, Image.LANCZOS)
        im.quantize(256, dither=Image.FLOYDSTEINBERG).save(path, optimize=True)
    print(name, note, size, os.path.getsize(path))
