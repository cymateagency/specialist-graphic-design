#!/usr/bin/env python3
"""Countdown dial: "N DAYS away from <event>" in any brand's look (4 s seamless loop, 1080 x 1350).

A spark sweeps a 60-tick stopwatch dial once per loop and lights the ticks behind it, around a giant number
and its unit. Below: a short line ("away from"), the event logo (or its name), and a footer of facts.
Fits launch, webinar, event and deadline countdowns.

  python3 templates/countdown_dial.py --theme theme.json --spec spec.json --out scene.html
  python3 scripts/make_gif.py scene.html out/name.gif --fps 15 --mp4 --check

spec.json: see templates/countdown_dial.spec.example.json. Paths in the spec are relative to the spec file.
The sweep is a conic-gradient mask driven by a registered @property (--ang), one turn per loop, so it is periodic.
"""
import argparse, html as _html, json, math, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
from theme import load_theme, font_head, font_stack, mix, data_uri  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--theme", required=True)
ap.add_argument("--spec", required=True)
ap.add_argument("--out", default="countdown-dial.html")
a = ap.parse_args()
TH = load_theme(a.theme)
spec_path = pathlib.Path(a.spec).resolve()
S = json.loads(spec_path.read_text())
C, F = TH["colors"], TH["fonts"]
esc = lambda s: _html.escape(str(s), quote=True)

W, H = 1080, 1350
LOOP = float(S.get("loop", 4))
CX, CY, R = 540, 560, 282          # dial centre and outer tick radius
SZ = 2 * (R + 40)
G1 = C.get("gradient_from", C["accent"])
G2 = C.get("gradient_to", C["accent3"])
HI = C["highlight"]


def ticks(color, wmaj=5, wmin=3):
    out = []
    for i in range(60):
        ang = math.radians(i * 6)
        major = i % 5 == 0
        r1, r2 = R, R - (34 if major else 18)
        c = SZ / 2
        out.append(f'<line x1="{c + r1 * math.sin(ang):.1f}" y1="{c - r1 * math.cos(ang):.1f}" x2="{c + r2 * math.sin(ang):.1f}" '
                   f'y2="{c - r2 * math.cos(ang):.1f}" stroke="{color}" stroke-width="{wmaj if major else wmin}" stroke-linecap="round"/>')
    return "".join(out)


mask = ("conic-gradient(from var(--ang),rgba(0,0,0,0) 0deg,rgba(0,0,0,0) 200deg,rgba(0,0,0,.35) 300deg,"
        "#000 359deg,rgba(0,0,0,0) 360deg)")
grad = f'<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></linearGradient></defs>'
dial = f"""<div class="dial">
  <svg width="{SZ}" height="{SZ}" style="position:absolute;inset:0">
    <circle cx="{SZ/2}" cy="{SZ/2}" r="{R + 22}" fill="none" stroke="{C['line']}" stroke-width="2"/>{ticks(C['line'])}</svg>
  <svg class="lit" width="{SZ}" height="{SZ}">{grad}{ticks('url(#lg)', 6, 4)}
    <circle cx="{SZ/2}" cy="{SZ/2}" r="{R + 22}" fill="none" stroke="url(#lg)" stroke-width="4"/></svg>
  <div class="hand"><svg width="{SZ}" height="{SZ}">
    <circle cx="{SZ/2}" cy="{SZ/2 - R - 22}" r="22" fill="{HI}" fill-opacity=".2"/>
    <circle cx="{SZ/2}" cy="{SZ/2 - R - 22}" r="11" fill="{C['text']}"/></svg></div>
</div>"""

# event logo (spec path) or the event name in the display face
event_html = f'<div class="event-name">{esc(S.get("event_name", ""))}</div>'
if S.get("event_logo"):
    lp = (spec_path.parent / S["event_logo"]).resolve()
    event_html = f'<img class="event" src="{data_uri(lp)}" alt="{esc(S.get("event_name", "event logo"))}">'

brand = (f'<img src="{TH["logo"]["uri"]}" alt="{esc(TH.get("name", ""))}">' if TH.get("logo", {}).get("uri")
         else f'<b>{esc(TH.get("name", ""))}</b>')
pill = f'<div class="pill"><span>{esc(S["pill"])}</span>{brand}</div>' if S.get("pill") else f'<div class="pill bare">{brand}</div>'
foot = " <i>/</i> ".join(f'<span>{esc(x)}</span>' for x in S.get("footer", []))
foot = foot.replace("<span>", "<span><b>", 1).replace("</span>", "</b></span>", 1) if foot else ""

disp, lab = F["display"], F["label"]
CSS = f"""
*{{box-sizing:border-box}}body{{margin:0}}
@property --ang{{syntax:'<angle>';inherits:false;initial-value:0deg}}
.cm{{position:relative;overflow:hidden;width:{W}px;height:{H}px;color:{C['text']};font-family:{font_stack(TH, 'body')};
  background:radial-gradient(60% 40% at 0% 30%,{G1}1A,transparent 70%),radial-gradient(55% 38% at 100% 70%,{G2}1A,transparent 70%),{C['bg']}}}
.dots{{position:absolute;inset:0;background-image:radial-gradient({C['grid']} 1.6px,transparent 1.8px);background-size:28px 28px;
  -webkit-mask-image:radial-gradient(75% 60% at 50% 45%,#000 30%,transparent 100%)}}
.pill{{position:absolute;left:84px;top:84px;height:56px;display:flex;align-items:center;gap:14px;padding:0 24px;border-radius:999px;z-index:6;
  border:2px solid transparent;background:linear-gradient({C['bg']},{C['bg']}) padding-box,linear-gradient(90deg,{G1},{G2}) border-box}}
.pill.bare{{border:0;background:none;padding:0}}
.pill span{{font-family:{font_stack(TH, 'label')};font-weight:{lab.get('weight', 700)};font-size:18px;letter-spacing:3px;color:{C['muted']}}}
.pill img{{height:{TH.get('logo', {}).get('height', 24) * 0.8:.0f}px;display:block}}
.pill b{{font-family:{font_stack(TH, 'display')};font-size:22px}}
.tag{{position:absolute;right:84px;top:84px;height:56px;display:flex;align-items:center;z-index:6;white-space:nowrap;
  font-family:{font_stack(TH, 'label')};font-weight:{lab.get('weight', 700)};font-size:18px;letter-spacing:4px;color:{C['muted']};text-transform:uppercase}}
.dial{{position:absolute;left:{CX - SZ/2}px;top:{CY - SZ/2}px;width:{SZ}px;height:{SZ}px;z-index:2}}
.lit{{position:absolute;inset:0;animation:sweep {LOOP}s linear infinite;-webkit-mask-image:{mask};mask-image:{mask}}}
@keyframes sweep{{from{{--ang:0deg}}to{{--ang:360deg}}}}
.hand{{position:absolute;inset:0;animation:spin {LOOP}s linear infinite}}
@keyframes spin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}
.num{{position:absolute;left:{CX - 240}px;top:{CY - 240}px;width:480px;height:480px;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:3}}
.num .n{{font-family:{font_stack(TH, 'display')};font-weight:{disp.get('weight', 800)};font-size:330px;line-height:.74;letter-spacing:-8px;margin-top:22px;white-space:nowrap}}
.num .d{{margin-top:34px;font-family:{font_stack(TH, 'label')};font-weight:{lab.get('weight', 700)};font-size:34px;letter-spacing:14px;padding-left:14px;color:{HI};text-transform:uppercase}}
.away{{position:absolute;left:0;right:0;top:{CY + R + 66}px;text-align:center;font-weight:{F['body'].get('weight', 500)};font-size:44px;color:{mix(C['text'], C['bg'], 0.22)};z-index:3}}
.event{{position:absolute;left:50%;top:{CY + R + 140}px;width:700px;max-height:210px;object-fit:contain;margin-left:-350px;z-index:4}}
.event-name{{position:absolute;left:50%;transform:translateX(-50%);width:max-content;top:{CY + R + 130}px;text-align:center;font-family:{font_stack(TH, 'display')};font-weight:{disp.get('weight', 800)};
  font-size:150px;line-height:1;color:{C['accent']};z-index:4;{'text-transform:uppercase;' if disp.get('uppercase') else ''}white-space:nowrap}}
.foot{{position:absolute;left:84px;right:84px;bottom:84px;display:flex;justify-content:center;gap:22px;z-index:6;padding-top:28px;border-top:1px solid {C['line']};
  font-family:{font_stack(TH, 'label')};font-weight:500;font-size:22px;letter-spacing:3px;color:{C['muted']};text-transform:uppercase;white-space:nowrap}}
.foot b{{color:{C['text']};font-weight:{lab.get('weight', 700)}}}
.foot i{{font-style:normal;color:{C['line']}}}
"""
FIT = """<script>
(function () {
  function fit(el, max) { if (!el) return; let fs = parseFloat(getComputedStyle(el).fontSize);
    while (el.scrollWidth > max && fs > 10) { fs -= 1; el.style.fontSize = fs + 'px'; } }
  window.__fontsReady = (window.__fontsReady || Promise.resolve()).then(() => {
    fit(document.querySelector('.num .n'), 470); fit(document.querySelector('.event-name'), 912); fit(document.querySelector('.foot'), 912); });
})();
</script>"""
BODY = f"""<div class="dots"></div>{pill}{f'<div class="tag">{esc(S["tag"])}</div>' if S.get("tag") else ''}
{dial}
<div class="num"><div class="n">{esc(S.get("number", "2"))}</div><div class="d">{esc(S.get("unit", "DAYS"))}</div></div>
{f'<div class="away">{esc(S["line"])}</div>' if S.get("line") else ''}
{event_html}
{f'<div class="foot">{foot}</div>' if foot else ''}"""
html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{esc(S.get("number", ""))} {esc(S.get("unit", ""))}</title>
<meta name="gif-loop" content="{LOOP:g}"><meta name="gif-size" content="{W}x{H}">
{font_head(TH)}
{FIT}
<style>{CSS}</style></head><body><div class="cm">{BODY}</div></body></html>"""
pathlib.Path(a.out).write_text(html)
print(f"built {a.out}  ({LOOP:g} s loop)")
