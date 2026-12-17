#!/usr/bin/env python3
# Converts your own images to what the Vita accepts: exact sizes, 8-bit PNG.
# Usage: icons.py <folder with icon0, pic0, bg, startup as .png or .jpg> <output folder>
import os, sys
try:
    from PIL import Image, ImageOps
except ImportError:
    sys.exit("Custom icons need Pillow. In WSL or Debian/Ubuntu: sudo apt install python3-pil")
src, out = sys.argv[1:3]
SIZES = {'icon0': (128, 128), 'pic0': (960, 544), 'bg': (840, 500), 'startup': (280, 158)}
for name, size in SIZES.items():
    path = next((p for e in ('png', 'PNG', 'jpg', 'JPG', 'jpeg') for p in [os.path.join(src, f'{name}.{e}')] if os.path.exists(p)), None)
    if path is None:
        print(f'{name}: not supplied, keeping the default'); continue
    im = ImageOps.fit(Image.open(path).convert('RGBA'), size, Image.LANCZOS)  # fills the frame, crops the rest
    if name == 'startup':  # the start button may be see-through
        im = im.quantize(256, method=2)
    else:
        bg = Image.new('RGBA', size, 'white'); bg.alpha_composite(im)
        im = bg.convert('RGB').quantize(256)
    im.save(os.path.join(out, name + '.png'), optimize=True)
    print(f'{name}: {os.path.basename(path)} -> {size[0]}x{size[1]}')
