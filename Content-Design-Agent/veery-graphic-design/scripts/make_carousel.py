#!/usr/bin/env python3
"""Render a folder of carousel slide HTML files and join them into one LinkedIn-ready PDF.

Usage: python3 scripts/make_carousel.py slides_dir/ out/carousel-name.pdf

- Renders every *.html in slides_dir in name order (01.html, 02.html, ...) with render.py,
  so fonts, logo, avatar and the overflow warnings work exactly as for posters.
- If a slide uses {{PHOTO}}, put its photo beside it with the same name (03.html + 03.jpg
  or 03.png); it is passed to render.py automatically.
- Saves each slide PNG next to the PDF (carousel-name-01.png, ...) so you can view and fix them.
"""
import pathlib, subprocess, sys
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    slides = sorted(src.glob("*.html"))
    if not slides:
        sys.exit(f"no .html slides in {src}")
    out.parent.mkdir(parents=True, exist_ok=True)
    pngs = []
    for i, s in enumerate(slides, 1):
        png = out.with_name(f"{out.stem}-{i:02d}.png")
        print(f"slide {i}: {s.name}")
        cmd = [sys.executable, str(HERE / "render.py"), str(s), str(png)]
        for ext in (".jpg", ".jpeg", ".png"):
            ph = s.with_suffix(ext)
            if ph.exists():
                cmd += ["--photo", str(ph)]
                break
        subprocess.run(cmd, check=True)
        pngs.append(png)
    imgs = [Image.open(p).convert("RGB") for p in pngs]
    imgs[0].save(out, save_all=True, append_images=imgs[1:], resolution=144)
    print(f"saved {out} ({len(imgs)} slides)")


if __name__ == "__main__":
    main()
