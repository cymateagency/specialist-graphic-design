#!/usr/bin/env python3
"""Render a looping HTML scene (from templates/) to a LinkedIn-ready GIF, an MP4 twin and a loop check.

Usage:
  python3 scripts/make_gif.py scene.html out/name.gif [--fps 15] [--loop 6] [--width 1080 --height 1350]
         [--max-mb 5] [--colors 192] [--dither bayer|none] [--mp4] [--check]

- Every CSS animation in the scene must repeat with a period that divides the loop
  (<meta name="gif-loop" content="6">). Frames are taken at t = i / fps by seeking every animation, so frame 0
  and frame N are the same moment and the GIF never jumps.
- Fonts: the scene's window.__fontsReady (written by scripts/theme.py) is awaited before the first frame.
- File size: LinkedIn takes GIFs up to 5 MB and 250 frames. One palette is built for the whole loop; if the file
  is still too big the width steps down (1080, 960, 864, 720), then the frame rate drops to 10.
- --check writes <name>-sheet.png (frames at 0, 1/4, 1/2, 3/4) and prints the seam: the change from the last
  frame back to the first should be no bigger than an ordinary frame-to-frame change.
- --mp4 writes <name>.mp4 (the loop repeated to about 9 s); a <name>-still.png of frame 0 is always saved.
Needs: python3 with playwright (+ `python3 -m playwright install chromium`) and pillow, and ffmpeg on the PATH.
"""
import argparse, os, pathlib, re, shutil, subprocess, sys, tempfile

SEEK_JS = ("async (t) => { for (const an of document.getAnimations()) { an.pause(); an.currentTime = t * 1000; } "
           "await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))); }")


def encode(frames, fps, out, width, colors, dither):
    pal = frames / "palette.png"
    dmode = "bayer:bayer_scale=4" if dither == "bayer" else dither
    scale = f"scale={width}:-1:flags=lanczos"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(frames / "%04d.png"),
                    "-vf", f"{scale},palettegen=max_colors={colors}:stats_mode=full", str(pal)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", str(frames / "%04d.png"),
                    "-i", str(pal), "-lavfi", f"{scale}[x];[x][1:v]paletteuse=dither={dmode}:diff_mode=rectangle",
                    "-loop", "0", str(out)], check=True)
    return os.path.getsize(out) / 1e6


def shoot(html, frames, w, h, loop, fps):
    from playwright.sync_api import sync_playwright
    for f in frames.glob("*.png"):
        f.unlink()
    n = int(round(loop * fps))
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--disable-threaded-animation", "--disable-gpu-compositing"])
        pg = b.new_page(viewport={"width": w, "height": h})
        pg.goto(html.resolve().as_uri())
        pg.evaluate("async () => { if (window.__fontsReady) await Promise.race([window.__fontsReady, new Promise(r => setTimeout(r, 15000))]); }")
        missing = pg.evaluate("() => [...document.fonts].filter(f => f.status === 'error').map(f => f.family)")
        if missing:
            print("WARN fonts failed to load:", ", ".join(sorted(set(missing))))
        pg.wait_for_timeout(300)
        clip = {"x": 0, "y": 0, "width": w, "height": h}
        for i in range(n):
            pg.evaluate(SEEK_JS, i / fps)
            pg.screenshot(path=str(frames / f"{i:04d}.png"), clip=clip)
        b.close()
    return n


def check(frames, n, out):
    from PIL import Image, ImageChops, ImageStat
    imgs = [Image.open(frames / f"{i:04d}.png").convert("RGB") for i in range(n)]
    diff = lambda a, b: sum(ImageStat.Stat(ImageChops.difference(a, b)).mean) / 3
    steps = [diff(imgs[i], imgs[i + 1]) for i in range(n - 1)]
    seam = diff(imgs[-1], imgs[0])
    avg, mx = sum(steps) / len(steps), max(steps)
    w, h = imgs[0].size
    s = 0.42
    tw, th = int(w * s), int(h * s)
    sheet = Image.new("RGB", (tw * 4 + 30, th), "white")
    for k, i in enumerate((0, n // 4, n // 2, 3 * n // 4)):
        sheet.paste(imgs[i].resize((tw, th), Image.LANCZOS), (k * (tw + 10), 0))
    sheet_path = out.with_name(out.stem + "-sheet.png")
    sheet.save(sheet_path)
    verdict = "seamless" if seam <= mx * 1.05 + 0.01 else "JUMP at the loop point: an animation's period does not divide the loop"
    print(f"loop check: frame-to-frame change avg {avg:.3f}, max {mx:.3f}; last->first {seam:.3f} ({verdict})")
    print("saved", sheet_path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("out")
    ap.add_argument("--fps", type=int, default=15)
    ap.add_argument("--loop", type=float)
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int)
    ap.add_argument("--max-mb", type=float, default=5.0)
    ap.add_argument("--colors", type=int, default=192, help="palette size; 32-64 for flat two/three-colour art")
    ap.add_argument("--dither", default="bayer", help="bayer (gradients, glows) or none (flat art, smaller files)")
    ap.add_argument("--mp4", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    html = pathlib.Path(a.html)
    src = html.read_text()
    m = re.search(r'<meta\s+name="gif-loop"\s+content="([\d.]+)"', src)
    loop = a.loop or (float(m.group(1)) if m else 3.0)
    mh = re.search(r'<meta\s+name="gif-size"\s+content="(\d+)x(\d+)"', src)
    w = a.width if not mh else int(mh.group(1))
    h = a.height or (int(mh.group(2)) if mh else 1350)
    out = pathlib.Path(a.out); out.parent.mkdir(parents=True, exist_ok=True)
    frames = pathlib.Path(tempfile.mkdtemp(prefix="gifloop_"))
    try:
        fps = a.fps
        n = shoot(html, frames, w, h, loop, fps)
        if n > 250:
            sys.exit(f"{n} frames: LinkedIn GIFs allow 250 at most; shorten the loop or lower --fps")
        widths = [x for x in (w, 960, 864, 720) if x <= w]
        size = None
        for x in widths:
            size = encode(frames, fps, out, x, a.colors, a.dither)
            print(f"GIF {x}px wide, {n} frames @ {fps} fps, loop {loop:g}s: {size:.2f} MB")
            if size <= a.max_mb:
                break
        if size > a.max_mb and fps > 10:
            fps = 10
            n = shoot(html, frames, w, h, loop, fps)
            for x in widths:
                size = encode(frames, fps, out, x, a.colors, a.dither)
                print(f"GIF {x}px wide, {n} frames @ {fps} fps: {size:.2f} MB")
                if size <= a.max_mb:
                    break
        if size > a.max_mb:
            print(f"WARN still {size:.2f} MB (limit {a.max_mb} MB): fewer gradients, smaller moving areas, or --dither none")
        if a.check:
            check(frames, n, out)
        if a.mp4:
            mp4 = out.with_suffix(".mp4")
            reps = max(1, round(9 / loop))
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", str(reps - 1), "-framerate", str(fps),
                            "-i", str(frames / "%04d.png"), "-vf", "format=yuv420p,setsar=1", "-c:v", "libx264",
                            "-crf", "18", "-movflags", "+faststart", str(mp4)], check=True)
            print("saved", mp4)
        shutil.copy(frames / "0000.png", out.with_name(out.stem + "-still.png"))
        print("saved", out)
    finally:
        shutil.rmtree(frames, ignore_errors=True)


if __name__ == "__main__":
    main()
