#!/usr/bin/env python3
"""Prepare a real photo for a Veery graphic: crop and light grading only.

Usage:
  python3 scripts/prep_photo.py in.jpg out.jpg [--crop-bottom 0.10] [--crop-top 0]
         [--crop-left 0] [--crop-right 0] [--warm 0.03] [--sat 0.95] [--max 2000]

- Crops are fractions of the frame (0.10 = trim 10%). Use --crop-bottom 0.10 to remove
  the CRETECH New York watermark from the three stage photos (pre-cropped copies are
  already in assets/photos/).
- --warm nudges white balance slightly warmer (0 to 0.06 is the sensible range).
- --sat scales saturation (0.9 to 1.0); use it to calm loud backdrops, never to restyle.
- Never retouches, reshapes, blurs, clones or extends anything. Prints the output size and
  warns when it is too small for the target format (see references/imagery.md).
"""
import argparse
from PIL import Image, ImageEnhance


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out")
    for side in ("top", "bottom", "left", "right"):
        ap.add_argument(f"--crop-{side}", type=float, default=0.0)
    ap.add_argument("--warm", type=float, default=0.0)
    ap.add_argument("--sat", type=float, default=1.0)
    ap.add_argument("--max", type=int, default=2000, help="longest edge after prep")
    a = ap.parse_args()

    im = Image.open(a.src).convert("RGB")
    w, h = im.size
    box = (round(w * a.crop_left), round(h * a.crop_top), round(w * (1 - a.crop_right)), round(h * (1 - a.crop_bottom)))
    im = im.crop(box)
    if a.sat != 1.0:
        im = ImageEnhance.Color(im).enhance(a.sat)
    if a.warm:
        r, g, b = im.split()
        r = r.point(lambda v: min(255, round(v * (1 + a.warm))))
        b = b.point(lambda v: round(v * (1 - a.warm)))
        im = Image.merge("RGB", (r, g, b))
    if max(im.size) > a.max:
        im.thumbnail((a.max, a.max), Image.LANCZOS)
    im.save(a.out, quality=92)
    W, H = im.size
    print(f"saved {a.out} ({W} x {H})")
    if W < 1080:
        print("WARN narrower than 1080 px: fine as an inset or half-frame, soft if used full-bleed")
    if W < 1584:
        print("WARN too small for a full-width banner or 1600 x 900 cover: use it as an inset")


if __name__ == "__main__":
    main()
