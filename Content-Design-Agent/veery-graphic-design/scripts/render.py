#!/usr/bin/env python3
"""Render a Veery poster HTML file to a 1080x1350 PNG.

Usage: python3 scripts/render.py poster.html out.png [--width 1080 --height 1350]
       [--photo path.jpg] [--photo2 path.jpg] [--photo3 path.jpg]

- Downloads the brand fonts from the Google Fonts GitHub repo on first run.
- Replaces {{LOGO}} (lime), {{LOGO_GREEN}} (deep green, for cream backgrounds) and
  {{AVATAR}} in the HTML with the bundled assets, {{PHOTO}}, {{PHOTO2}}, {{PHOTO3}}
  with the photos passed on the command line (real photos only; see references/imagery.md),
  and {{BG_MOOD_n}} / {{BG_SPACE_n}} with the rotation backgrounds (references/backgrounds.md).
- Prints warnings for elements that spill outside the poster or overflow their box,
  so layout problems are caught before anyone sees the poster.
"""
import argparse, base64, os, re, pathlib, subprocess, sys, urllib.request

SKILL = pathlib.Path(__file__).resolve().parent.parent
FONT_DIR = pathlib.Path.home() / ".fonts"
GF = "https://raw.githubusercontent.com/google/fonts/main/"
FONTS = {
    "PT_Serif-Web-Regular.ttf": ("ofl/ptserif/PT_Serif-Web-Regular.ttf", "PT Serif", "normal", "400"),
    "PT_Serif-Web-Italic.ttf": ("ofl/ptserif/PT_Serif-Web-Italic.ttf", "PT Serif", "italic", "400"),
    "PT_Serif-Web-Bold.ttf": ("ofl/ptserif/PT_Serif-Web-Bold.ttf", "PT Serif", "normal", "700"),
    "PT_Serif-Web-BoldItalic.ttf": ("ofl/ptserif/PT_Serif-Web-BoldItalic.ttf", "PT Serif", "italic", "700"),
    "Inter.ttf": ("ofl/inter/Inter%5Bopsz,wght%5D.ttf", "Inter", "normal", "100 900"),
    "Caveat.ttf": ("ofl/caveat/Caveat%5Bwght%5D.ttf", "Caveat", "normal", "400 700"),
    "NanumPenScript-Regular.ttf": ("ofl/nanumpenscript/NanumPenScript-Regular.ttf", "Nanum Pen Script", "normal", "400"),
    "PermanentMarker-Regular.ttf": ("apache/permanentmarker/PermanentMarker-Regular.ttf", "Permanent Marker", "normal", "400"),
    "SpecialElite-Regular.ttf": ("apache/specialelite/SpecialElite-Regular.ttf", "Special Elite", "normal", "400"),
    "IBMPlexMono-Regular.ttf": ("ofl/ibmplexmono/IBMPlexMono-Regular.ttf", "IBM Plex Mono", "normal", "400"),
    "IBMPlexMono-SemiBold.ttf": ("ofl/ibmplexmono/IBMPlexMono-SemiBold.ttf", "IBM Plex Mono", "normal", "600"),
    "Poppins-ExtraBold.ttf": ("ofl/poppins/Poppins-ExtraBold.ttf", "Poppins", "normal", "800"),
}


def bg_uri(kind, n):
    folder = {"mood": "mood", "space": "spaces"}[kind]
    f = SKILL / "assets/backgrounds" / folder / f"{kind}-{int(n):02d}.jpg"
    return data_uri(f, "image/jpeg") if f.exists() else None


def prepare_html(html, photo=None, photo2=None, photo3=None):
    """Swap every asset token for an embedded data URI. Shared by render.py and make_gif.py."""
    html = html.replace("{{LOGO}}", data_uri(SKILL / "assets/veery-logo-lime.png", "image/png"))
    html = html.replace("{{LOGO_GREEN}}", data_uri(SKILL / "assets/veery-logo-green.png", "image/png"))
    html = html.replace("{{AVATAR}}", data_uri(SKILL / "assets/vickey-headshot.jpg", "image/jpeg"))
    for key, val in (("{{PHOTO}}", photo), ("{{PHOTO2}}", photo2), ("{{PHOTO3}}", photo3)):
        if val:
            pth = pathlib.Path(val)
            mime = "image/png" if pth.suffix.lower() == ".png" else "image/jpeg"
            html = html.replace(key, data_uri(pth, mime))
        elif re.search(r'src="' + re.escape(key), re.sub(r"<!--.*?-->", "", html, flags=re.S)):
            print(f"WARN {key} is in the HTML but no photo was passed; the image will be empty")

    def bg(m):
        uri = bg_uri(m.group(1).lower(), m.group(2))
        if not uri:
            print(f"WARN background not found: {m.group(0)}")
            return ""
        return uri
    return re.sub(r"\{\{BG_(MOOD|SPACE)_(\d+)\}\}", bg, html)


def ensure_fonts():
    FONT_DIR.mkdir(parents=True, exist_ok=True)
    faces = []
    for fname, (path, family, style, weight) in FONTS.items():
        dest = FONT_DIR / fname
        if not dest.exists():
            try:
                urllib.request.urlretrieve(GF + path, dest)
            except Exception as e:  # keep going; the check below reports it
                print(f"WARN font download failed: {fname} ({e})")
                continue
        faces.append(
            f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};src:url('file://{dest}')}}"
        )
    return "\n".join(faces)


def data_uri(p, mime):
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def ensure_playwright():
    try:
        import playwright  # noqa: F401
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "playwright", "--break-system-packages", "-q"], check=False)
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            p.chromium.launch().close()
    except Exception:
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=False)


CHECK_JS = """
() => {
  const root = document.body.firstElementChild;
  const R = root.getBoundingClientRect();
  const out = [];
  for (const el of root.querySelectorAll('*')) {
    if (el.closest('svg') && el.tagName.toLowerCase() !== 'svg') continue;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) continue;
    const txt = (el.innerText || el.getAttribute('aria-label') || el.tagName).trim().slice(0, 40);
    const isText = el.childNodes && [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (isText && (r.left < R.left - 1 || r.right > R.right + 1 || r.top < R.top - 1 || r.bottom > R.bottom + 1))
      out.push('outside poster: ' + txt);
    if (isText && el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflow !== 'visible')
      out.push('text overflows its box: ' + txt);
  }
  return out;
}
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("out")
    ap.add_argument("--width", type=int, default=1080)
    ap.add_argument("--height", type=int, default=1350)
    ap.add_argument("--photo")
    ap.add_argument("--photo2")
    ap.add_argument("--photo3")
    a = ap.parse_args()

    faces = ensure_fonts()
    ensure_playwright()
    from playwright.sync_api import sync_playwright

    html = pathlib.Path(a.html).read_text()
    html = prepare_html(html, a.photo, a.photo2, a.photo3)
    html = html.replace("</head>", f"<style>{faces}\nbody{{margin:0}}</style></head>", 1)
    tmp = pathlib.Path("/tmp/_veery_render.html")
    tmp.write_text(html)

    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page(viewport={"width": a.width, "height": a.height})
        pg.goto(f"file://{tmp}")
        pg.wait_for_timeout(500)
        for w in pg.evaluate(CHECK_JS):
            print("WARN", w)
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        pg.screenshot(path=a.out, clip={"x": 0, "y": 0, "width": a.width, "height": a.height})
        b.close()
    print("saved", a.out)


if __name__ == "__main__":
    main()
