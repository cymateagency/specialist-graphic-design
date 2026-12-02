"""Brand themes for the gif-loops templates: one JSON file per brand (see references/theme.md).

A theme holds only what the brand's own rules say: colours, fonts, logo, mascot. Templates read it through
load_theme(), so the same scene renders in any client's look and never borrows another brand's.
"""
import base64, json, pathlib, urllib.parse

MIME = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp",
        ".svg": "image/svg+xml", ".woff2": "font/woff2", ".woff": "font/woff", ".ttf": "font/ttf", ".otf": "font/otf"}

REQUIRED_COLORS = ("bg", "text", "muted", "accent")
# Everything else is derived when the brand doesn't name it.
DEFAULT_FONTS = {"display": {"family": "Inter", "weight": 800, "source": "google"},
                 "body": {"family": "Inter", "weight": 500, "bold": 700, "source": "google"}}


def _hex(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mix(a, b, t):
    """Blend two hex colours: t=0 gives a, t=1 gives b."""
    ra, rb = _hex(a), _hex(b)
    return "#" + "".join(f"{round(x * (1 - t) + y * t):02X}" for x, y in zip(ra, rb))


def luminance(c):
    r, g, b = (v / 255 for v in _hex(c))
    lin = [v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4 for v in (r, g, b)]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def data_uri(path):
    p = pathlib.Path(path)
    return f"data:{MIME.get(p.suffix.lower(), 'application/octet-stream')};base64," + base64.b64encode(p.read_bytes()).decode()


def load_theme(path):
    """Read a theme file, check it, fill derived colours, resolve logo/mascot/font paths (relative to the file)."""
    path = pathlib.Path(path).resolve()
    t = json.loads(path.read_text())
    c = t.setdefault("colors", {})
    missing = [k for k in REQUIRED_COLORS if k not in c]
    if missing:
        raise SystemExit(f"{path.name}: colors needs {', '.join(missing)} (see references/theme.md)")
    dark = luminance(c["bg"]) < 0.25
    t["mode"] = t.get("mode") or ("dark" if dark else "light")
    c.setdefault("accent2", mix(c["accent"], "#000000", 0.25))           # deeper accent (shadows, stripes)
    c.setdefault("accent3", mix(c["accent"], "#FFFFFF", 0.45))           # lighter accent (highlights)
    c.setdefault("ink", c["text"] if dark else mix(c["text"], c["bg"], 0.05))  # line-art outline colour
    c.setdefault("paper", "#F4EEE4" if dark else "#FFFFFF")              # cards, documents, envelopes
    c.setdefault("dark", "#141210")                                      # outline drawn on paper
    c.setdefault("surface", mix(c["bg"], c["text"], 0.07))               # station walls, booths
    c.setdefault("surface2", mix(c["bg"], c["text"], 0.12))
    c.setdefault("line", mix(c["bg"], c["text"], 0.18))
    c.setdefault("road", mix(c["bg"], c["text"], 0.05 if dark else 0.10))
    c.setdefault("road_edge", mix(c["bg"], c["text"], 0.14 if dark else 0.22))
    c.setdefault("grid", mix(c["bg"], c["text"], 0.06))
    c.setdefault("highlight", c["accent3"])
    fonts = t.setdefault("fonts", {})
    for role, f in DEFAULT_FONTS.items():
        fonts.setdefault(role, dict(f))
    fonts.setdefault("label", dict(fonts["body"], weight=fonts["body"].get("bold", 700)))
    for key in ("logo", "mascot"):
        if t.get(key, {}).get("file"):
            f = (path.parent / t[key]["file"]).resolve()
            if not f.is_file():
                raise SystemExit(f"{path.name}: {key} file not found: {f}")
            t[key]["uri"] = data_uri(f)
    t["_dir"] = str(path.parent)
    return t


def _weights(f):
    return sorted({int(w) for w in (f.get("weight", 400), f.get("bold", f.get("weight", 400)))})


def font_head(theme):
    """<link>/<style> tags that load every theme font, plus a script that resolves window.__fontsReady once they
    have loaded (make_gif.py waits for it before taking frames)."""
    google, fontshare, faces, probes = {}, {}, [], []
    for role, f in theme["fonts"].items():
        fam, src = f["family"], f.get("source", "google")
        ws = _weights(f)
        probes += [f"{w} 40px \"{fam}\"" for w in ws]
        if src == "google":
            google.setdefault(fam, set()).update(ws)
        elif src == "fontshare":
            fontshare.setdefault(f.get("slug", fam.lower().replace(" ", "-")), set()).update(ws)
        elif src == "file":
            for w, rel in f["files"].items():
                uri = data_uri(pathlib.Path(theme["_dir"]) / rel)
                faces.append(f"@font-face{{font-family:'{fam}';font-weight:{w};src:url({uri})}}")
        elif src != "system":
            raise SystemExit(f"font {fam}: unknown source {src!r} (google, fontshare, file or system)")
    tags = []
    if google:
        parts = []
        for fam, ws in sorted(google.items()):
            q = urllib.parse.quote_plus(fam)
            parts.append(f"family={q}" if ws == {400} else f"family={q}:wght@{';'.join(map(str, sorted(ws)))}")
        tags.append(f'<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{"&".join(parts)}&display=block">')
    for slug, ws in sorted(fontshare.items()):
        tags.append(f'<link rel="stylesheet" href="https://api.fontshare.com/v2/css?f[]={slug}@{",".join(map(str, sorted(ws)))}&display=block">')
    if faces:
        tags.append("<style>" + "".join(faces) + "</style>")
    tags.append("<script>window.__fontsReady = Promise.all(" + json.dumps(sorted(set(probes)))
                + ".map(f => document.fonts.load(f))).then(() => document.fonts.ready);</script>")
    return "\n".join(tags)


def font_stack(theme, role, fallback="system-ui, sans-serif"):
    f = theme["fonts"].get(role) or theme["fonts"]["body"]
    return f"'{f['family']}', {fallback}"
