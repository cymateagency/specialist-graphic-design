# Theme files

A theme is one JSON file that turns a brand's rules into the values the scenes use. Build it from the client's `brand.md` (and its logo files), never from memory or another client.

```json
{
  "name": "Brand name (shown in text when there is no logo file)",
  "colors": {
    "bg": "#0A0908",        "text": "#EEEEEE",      "muted": "#A4A4A4",     "accent": "#FD5E02",
    "accent2": "optional",  "accent3": "optional",  "ink": "optional",      "paper": "optional",
    "dark": "optional",     "surface": "optional",  "surface2": "optional", "line": "optional",
    "road": "optional",     "road_edge": "optional","grid": "optional",     "highlight": "optional",
    "gradient_from": "optional", "gradient_to": "optional"
  },
  "fonts": {
    "display": {"family": "Mohave", "weight": 600, "source": "google", "uppercase": true},
    "body":    {"family": "Satoshi", "weight": 500, "bold": 700, "source": "fontshare"},
    "label":   {"family": "Satoshi", "weight": 700, "source": "fontshare"},
    "script":  {"family": "Rock Salt", "weight": 400, "source": "google"}
  },
  "logo":   {"file": "path/to/logo-for-dark-or-light-ground.png", "height": 30},
  "mascot": {"file": "path/to/mascot.png"}
}
```

## Colours
All six-digit hex (`#RRGGBB`). Four are required; the rest are derived when left out (`scripts/theme.py`).

| Key | What it paints | Derived default |
|---|---|---|
| `bg` | the ground | required |
| `text` | headlines and labels | required |
| `muted` | subheads, secondary labels | required |
| `accent` | the brand colour: carts, roofs, key words, the lit dial | required |
| `accent2` / `accent3` | deeper and lighter accent (stripes, highlights) | accent mixed with black / white |
| `ink` | line-art outlines | `text` on dark grounds |
| `paper` | documents, envelopes, robot faces | warm off-white on dark, white on light |
| `dark` | outlines drawn on paper, robot visors | near-black |
| `surface` / `surface2` | station walls, booths, cards | `bg` lifted toward `text` |
| `line`, `grid` | borders, dial track, dot grid | `bg` lifted toward `text` |
| `road` / `road_edge` | the road in `road_carts.py` | `bg` lifted toward `text` |
| `highlight` | small accents: the dial's unit, sparks | `accent3` |
| `gradient_from` / `gradient_to` | two-colour gradients (dial, pills) | `accent` / `accent3` |

`mode` (dark or light) is worked out from `bg`.

## Fonts
- Roles: `display` (headlines; add `"uppercase": true` if the brand sets them in caps), `body` (subheads, body; `bold` is its strong weight), `label` (small tracked labels, times, chips), `script` (optional handwritten notes; without it the scenes use bold italic body).
- `source`: `google` (Google Fonts, loaded at render time), `fontshare` (Fontshare; add `"slug"` if it isn't the lower-case family name), `file` (local files: `"files": {"400": "fonts/brand.woff2"}`, paths relative to the theme file), or `system`.
- Licensed brand fonts: use `file` with the client's own font files, and never commit them to the public repo.

## Logo and mascot
- `logo.file`: the version for this ground (white on dark, dark on light). Paths are relative to the theme file. Without it the brand name is set in the display face.
- `mascot.file`: optional supplied artwork; `road_carts.py` puts it in the review booths. Without it a simple person stands in. Never redraw or restyle a brand's mascot.

## From brand.md to a theme
1. Ground and text colours: the brand's default background and text. If it allows a light and a dark version, pick the one its rules prefer for social posts.
2. Accent: the main brand colour. Only add `accent2`, `accent3`, `highlight` or a gradient when the brand names them.
3. Fonts: the brand's headline, body and label faces, with the weights its rules use.
4. Logo: the official file for that ground, from the client folder's `examples/` or the brand's skill assets.
5. Save it as `gif-theme.json` beside the client's `brand.md` only when the repo's logging rule allows (it is off while the repo is public), and list it in the client's `INDEX.md`.
