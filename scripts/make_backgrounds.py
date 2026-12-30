#!/usr/bin/env python3
"""Make BECon 2027 slide backgrounds (1920x1080 JPG). Needs Pillow.

  make_backgrounds.py --photo stage.jpg --preset left --out assets/bg/left.jpg

Presets: cover, left (text left), right (text right), center,
         veil (blurred, for contents and costing), closing (darkened photo).
"""
import argparse
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageOps, ImageStat

W, H = 1920, 1080
PAPER, GLOW, BLUE = (240, 237, 231), (182, 200, 240), (74, 104, 205)

# photo strength, glows (x, y, radius, opacity 0-255), top of the dot grid or None, arcs
PRESETS = {
    "cover":  (.33, [(330, 150, 420, 125), (1650, 800, 420, 100)], 200, True),
    "left":   (.18, [(330, 190, 400, 125), (700, 960, 360, 65)], None, True),
    "right":  (.18, [(1620, 850, 440, 125), (1000, 1000, 320, 55)], 70, False),
    "center": (.18, [(330, 140, 400, 125), (1500, 900, 480, 105)], 70, True),
}


def fit(photo, focus):
    im = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    return ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(.5, focus))


def lift(im, target):
    """Shift the average colour to target, so dark photos still give light paper."""
    bands = zip(im.split(), ImageStat.Stat(im).mean, target)
    return Image.merge("RGB", [b.point(lambda v, d=t - m: v + d) for b, m, t in bands])


def add_glows(im, spots):
    s = 8
    mask = Image.new("L", (W // s, H // s), 0)
    for x, y, r, v in spots:
        spot = Image.new("L", mask.size, 0)
        box = [(x - r) / s, (y - r) / s, (x + r) / s, (y + r) / s]
        ImageDraw.Draw(spot).ellipse(box, fill=v)
        mask = ImageChops.lighter(mask, spot.filter(ImageFilter.GaussianBlur(r / s * .5)))
    return Image.composite(Image.new("RGB", (W, H), GLOW), im, mask.resize((W, H), Image.BICUBIC))


def add_marks(im, dots, arcs):
    s = 2
    layer = Image.new("RGBA", (W * s, H * s), BLUE + (0,))
    d = ImageDraw.Draw(layer)
    if dots:
        for row in range(6):
            for col in range(11):
                x, y = 1605 + col * 21.5, dots + row * 21.5
                d.ellipse([(x - 1.6) * s, (y - 1.6) * s, (x + 1.6) * s, (y + 1.6) * s], fill=BLUE + (125,))
    if arcs:
        for r in (258, 366, 474):
            d.ellipse([-r * s, (H - r) * s, r * s, (H + r) * s], outline=BLUE + (82,), width=3)
    im = im.convert("RGBA")
    im.alpha_composite(layer.resize((W, H), Image.LANCZOS))
    return im.convert("RGB")


def make(preset, photo, strength=None, focus=.5):
    if preset == "veil":
        im = fit(photo, focus).filter(ImageFilter.GaussianBlur(16))
        im = Image.blend(im, Image.new("RGB", (W, H), (216, 215, 211)), 1 - (strength or .28))
        return lift(im, (205, 204, 201))
    if preset == "closing":
        return Image.blend(fit(photo, focus), Image.new("RGB", (W, H), (60, 64, 78)), 1 - (strength or .65))
    default, glows, dots, arcs = PRESETS[preset]
    src = fit(photo, focus)
    grey = ImageOps.autocontrast(ImageOps.grayscale(src), cutoff=1)
    warm = ImageOps.colorize(grey, (150, 149, 142), (255, 251, 240))
    src = Image.blend(src, warm, 1 if preset == "cover" else .5)
    im = Image.blend(Image.new("RGB", (W, H), PAPER), src.filter(ImageFilter.GaussianBlur(1.2)), strength or default)
    im = lift(im, (233, 230, 224))
    return add_marks(add_glows(im, glows), dots, arcs)


def main():
    names = [*PRESETS, "veil", "closing"]
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--photo", required=True)
    p.add_argument("--preset", choices=names, default="center")
    p.add_argument("--strength", type=float, help="how visible the photo is, 0 to 1")
    p.add_argument("--focus", type=float, default=.5, help="vertical crop: 0 top, 1 bottom")
    p.add_argument("--out", required=True)
    a = p.parse_args()
    make(a.preset, a.photo, a.strength, a.focus).save(a.out, quality=90)


if __name__ == "__main__":
    main()
