#!/usr/bin/env python3
"""Render an animated Veery post to a LinkedIn-safe GIF plus a full-quality MP4.

Usage:
  python3 scripts/make_gif.py templates/gif-company.html out/name --ids r1,r2,r3,r4,r5
         [--photo file.jpg] [--hold 2800] [--gap 480] [--enter 420] [--clear 320]
         [--gif-width 720] [--colors 255]

How the loop runs (Ken's standing rules: a background on every GIF, the background stays STILL,
clean motion that never feels stagnant):
  1. The full design holds (--hold ms). This is frame 1, so the GIF reads even as a still image.
  2. Every element listed in --ids fades out together (--clear ms).
  3. The elements come back one at a time, each fading and rising 14 px (--enter ms, ease-out),
     with --gap ms between them. Then the loop restarts on the full design.

Only elements with those ids change between frames; the background never moves.

Output:
  name.gif  default 720 x 900 (4:5). LinkedIn caps animated GIFs at 250 frames and about
            36.15 million total pixels (width x height x frames), so full 1080 x 1350 would allow
            only ~24 frames. Brand colours are locked into one shared palette, no dithering, and
            identical consecutive frames are merged into longer holds. Prints the frame count,
            pixel total and size.
  name.mp4  1080 x 1350, 30 fps, H.264. The cleanest version; LinkedIn loops short videos.
"""
import argparse, importlib.util, json, pathlib, subprocess, sys
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("render", HERE / "render.py")
R = importlib.util.module_from_spec(spec); spec.loader.exec_module(R)

BRAND = [(0x1D, 0x2A, 0x25), (0x14, 0x1C, 0x18), (0xF2, 0xEF, 0xE4), (0xCE, 0xEA, 0x86), (0x72, 0x4C, 0x1A),
         (0xA9, 0xB5, 0xAE), (0xE4, 0xED, 0xCF), (0x2F, 0x4A, 0x1E), (0xFB, 0xF9, 0xF3)]
STATE_JS = """<script>window.setState=function(s){for(const [id,v] of Object.entries(s)){const e=document.getElementById(id);
if(!e)continue;e.style.opacity=v;e.style.transform='translateY('+((1-v)*14).toFixed(2)+'px)';}}</script>"""
LIMIT_PIXELS, LIMIT_FRAMES = 36_152_320, 250


def ease(t):
    return 1 - (1 - t) ** 3


def timeline(ids, hold, gap, enter, clear):
    t = [("hold", hold), ("to", {i: 0 for i in ids}, clear), ("hold", 450)]
    for k, i in enumerate(ids):
        t.append(("to", {i: 1}, enter))
        if k < len(ids) - 1:
            t.append(("hold", gap))
    return t


def frames(steps, ids, fps):
    state = {i: 1.0 for i in ids}
    out = []
    for step in steps:
        if step[0] == "hold":
            out.append((dict(state), step[1]))
            continue
        _, target, ms = step
        n = max(2, round(ms / 1000 * fps))
        start = dict(state)
        for k in range(1, n + 1):
            e = ease(k / n)
            s = dict(start)
            s.update({i: start[i] + (v - start[i]) * e for i, v in target.items()})
            out.append((s, ms / n))
        state.update(target)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("out_stem")
    ap.add_argument("--ids", required=True, help="comma-separated element ids, in entry order")
    ap.add_argument("--photo")
    ap.add_argument("--hold", type=int, default=2800)
    ap.add_argument("--gap", type=int, default=480)
    ap.add_argument("--enter", type=int, default=420)
    ap.add_argument("--clear", type=int, default=320)
    ap.add_argument("--gif-width", type=int, default=720)
    ap.add_argument("--gif-fps", type=int, default=16)
    ap.add_argument("--colors", type=int, default=255)
    a = ap.parse_args()
    ids = [i.strip() for i in a.ids.split(",") if i.strip()]

    faces = R.ensure_fonts(); R.ensure_playwright()
    from playwright.sync_api import sync_playwright
    html = R.prepare_html(pathlib.Path(a.html).read_text(), a.photo)
    html = html.replace("</head>", f"<style>{faces}\nbody{{margin:0}}</style></head>", 1)
    html = html.replace("</body>", STATE_JS + "</body>", 1)
    tmp = pathlib.Path("/tmp/_veery_gif.html"); tmp.write_text(html)
    out = pathlib.Path(a.out_stem); out.parent.mkdir(parents=True, exist_ok=True)
    work = pathlib.Path("/tmp/_veery_gif_frames"); work.mkdir(exist_ok=True)
    for f in work.glob("*.png"):
        f.unlink()

    steps = timeline(ids, a.hold, a.gap, a.enter, a.clear)
    res = {}
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(f"file://{tmp}"); pg.wait_for_timeout(700)
        for w in pg.evaluate(R.CHECK_JS):
            print("WARN", w)
        missing = pg.evaluate("ids=>ids.filter(i=>!document.getElementById(i))", ids)
        if missing:
            sys.exit(f"no element with id: {', '.join(missing)}")
        cache = {}
        for kind, fps in (("gif", a.gif_fps), ("mp4", 30)):
            seq = []
            for s, ms in frames(steps, ids, fps):
                key = json.dumps({k: round(v, 4) for k, v in s.items()}, sort_keys=True)
                if key not in cache:
                    pg.evaluate("s=>setState(s)", s); pg.wait_for_timeout(30)
                    path = work / f"{len(cache):04d}.png"; pg.screenshot(path=str(path)); cache[key] = path
                seq.append((cache[key], ms))
            res[kind] = seq
        b.close()

    # GIF
    w = a.gif_width; h = round(w * 1350 / 1080)
    fr, du = [], []
    for path, ms in res["gif"]:
        im = Image.open(path).convert("RGB").resize((w, h), Image.LANCZOS)
        if fr and im.tobytes() == fr[-1].tobytes():
            du[-1] += ms; continue
        fr.append(im); du.append(ms)
    strip = Image.new("RGB", (w, h * len(fr) + 40 * len(BRAND)))
    for i, im in enumerate(fr):
        strip.paste(im, (0, i * h))
    for j, c in enumerate(BRAND):
        strip.paste(Image.new("RGB", (w, 40), c), (0, h * len(fr) + 40 * j))
    pal = strip.quantize(colors=a.colors, method=Image.Quantize.MEDIANCUT, kmeans=2)
    q = [im.quantize(palette=pal, dither=Image.Dither.NONE) for im in fr]
    du = [max(20, round(d / 10) * 10) for d in du]
    gif = out.with_suffix(".gif")
    q[0].save(gif, save_all=True, append_images=q[1:], duration=du, loop=0, optimize=False, disposal=1)

    # MP4
    lst = work / "concat.txt"
    lines = []
    for path, ms in res["mp4"]:
        lines += [f"file '{path}'", f"duration {ms / 1000:.4f}"]
    lines.append(f"file '{res['mp4'][-1][0]}'")
    lst.write_text("\n".join(lines))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lst),
                    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "16", "-preset", "slow",
                    "-movflags", "+faststart", str(out.with_suffix(".mp4"))], check=True)

    px = w * h * len(q)
    print(f"saved {gif}: {w}x{h}, {len(q)} frames, {sum(du) / 1000:.1f}s loop, "
          f"{gif.stat().st_size / 1e6:.2f} MB, {px / 1e6:.1f}M pixels")
    if px > LIMIT_PIXELS or len(q) > LIMIT_FRAMES:
        print("WARN over LinkedIn's GIF limit (250 frames, 36.15M pixels): lower --gif-width or shorten the loop")
    print(f"saved {out.with_suffix('.mp4')}")
    print("Now view frame 1, a mid-entry frame and the last frame of the GIF (PIL seek) before delivering.")


if __name__ == "__main__":
    main()
