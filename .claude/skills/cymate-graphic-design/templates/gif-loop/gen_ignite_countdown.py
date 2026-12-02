"""IG1 to IG3: minimal looping LinkedIn GIFs for an IGNITE countdown ("2 days away from IGNITE").

IGNITE has its own campaign look (clients/cymate/ignite.md): near-black #07070B or deep purple, cream type, the
blue-to-purple gradient, a yellow accent, JetBrains Mono labels, the "HOSTED BY CYMATE." pill and the official
IGNITE logo (assets/brand/ignite-season-2.png). Blue is allowed here because it is IGNITE's own look; never use
this look for non-IGNITE Cymate posts.

  IG1 countdown ring: a spark sweeps a 60-tick dial around a giant "2 DAYS" (4 s loop)
  IG2 light it up:    one lit match, four flame drawings cycled with steps(1) (3 s loop)
  IG3 loading:        "// loading_season_2" with a terminal spinner and a seven-day bar (3 s loop)

Writes the HTML scenes to the current folder; change the copy and dates at the top of each block. Render with
  python3 ../../scripts/make_gif.py IG1-countdown-ring.html out/IG1.gif --fps 15 --mp4
  python3 ../../scripts/make_gif.py IG2-light-it-up.html out/IG2.gif --fps 16 --mp4
  python3 ../../scripts/make_gif.py IG3-loading.html out/IG3.gif --fps 16 --mp4
(QA flags the blue on IG1 to IG3: expected for IGNITE.)
"""
import base64, math, pathlib

HERE = pathlib.Path(__file__).resolve().parent
SKILL = HERE.parent.parent
OUT = pathlib.Path.cwd()
W, H = 1080, 1350

IGNITE = "data:image/png;base64," + base64.b64encode((SKILL / "assets/brand/ignite-season-2.png").read_bytes()).decode()
LOGO_RATIO = 1000 / 284

CREAM, YEL, BLUE, PURP, VIOLET = "#FEF7EA", "#FFD54A", "#2E7BFF", "#A855F7", "#6A4BFF"
INK, MUTED, LINE = "#07070B", "#9C9AB0", "#2A2A40"

COMMON_CSS = f"""
.cm{{font-family:Poppins,sans-serif;color:{CREAM}}}
.mono{{font-family:'JetBrains Mono','IBM Plex Mono',monospace}}
.host{{position:absolute;left:84px;top:84px;height:56px;display:flex;align-items:center;gap:14px;padding:0 24px;box-sizing:border-box;
  border-radius:999px;border:2px solid transparent;z-index:6;
  background:linear-gradient(var(--pill,#0B0B12),var(--pill,#0B0B12)) padding-box,
             linear-gradient(90deg,#14B8E6 0%,#5B5BF0 35%,#E5484D 70%,#F2A900 100%) border-box}}
.host span{{font-family:'JetBrains Mono',monospace;font-weight:600;font-size:18px;letter-spacing:3px;color:#CFCBE0}}
.host img{{height:21px;display:block}}
.tag{{position:absolute;right:84px;top:84px;height:56px;display:flex;align-items:center;z-index:6;
  font-family:'JetBrains Mono',monospace;font-weight:600;font-size:18px;letter-spacing:4px;color:{MUTED}}}
.foot{{position:absolute;left:84px;right:84px;bottom:84px;display:flex;justify-content:center;gap:22px;z-index:6;
  font-family:'JetBrains Mono',monospace;font-weight:500;font-size:22px;letter-spacing:3px;color:{MUTED};text-transform:uppercase}}
.foot b{{color:{CREAM};font-weight:600}}
.foot i{{font-style:normal;color:#4A4864}}
.logo{{position:absolute;left:50%;display:block;z-index:4}}
"""

HEADER = """<div class="host"><span>HOSTED BY</span><img src="{{LOGO}}" alt="Cymate"></div>
<div class="tag">THE ANNUAL GTM HACKATHON</div>"""


def page(name, loop, body, css, bg_css, pill="#0B0B12"):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{name}</title>
<meta name="gif-loop" content="{loop}"><meta name="still-time" content="0">{{{{BASE_CSS}}}}
<style>{COMMON_CSS}{css}</style></head><body>
<div class="cm" style="--pill:{pill};width:{W}px;height:{H}px;background:{bg_css}">{HEADER}{body}</div></body></html>"""


def logo(width, top):
    h = width / LOGO_RATIO
    return f'<img class="logo" src="{IGNITE}" alt="IGNITE Season 2" style="width:{width}px;height:{h:.0f}px;margin-left:{-width/2:.0f}px;top:{top}px">'


# Site background: near-black with a faint dot grid and soft blue / purple glows in opposite corners.
SITE_BG = (f"radial-gradient(60% 40% at 0% 30%,rgba(46,123,255,.10),rgba(0,0,0,0) 70%),"
           f"radial-gradient(55% 38% at 100% 70%,rgba(168,85,247,.10),rgba(0,0,0,0) 70%),{INK}")
DOTS = '<div style="position:absolute;inset:0;background-image:radial-gradient(#1C1C2C 1.6px,transparent 1.8px);background-size:28px 28px;-webkit-mask-image:radial-gradient(75% 60% at 50% 45%,#000 30%,transparent 100%);z-index:0"></div>'


# ---------------------------------------------------------------------------------------------------
# IG1  Countdown ring: a spark sweeps a stopwatch dial around a giant "2 DAYS"; reads "2 DAYS / away from / IGNITE".
# ---------------------------------------------------------------------------------------------------
L1 = 4.0
CX, CY, R = 540, 560, 282          # dial centre and tick radius (outer end of each tick)
S = 2 * (R + 40)                    # svg box size


def ticks(color, width_major=5, width_minor=3, grad=False):
    out = []
    for i in range(60):
        a = math.radians(i * 6)
        major = i % 5 == 0
        r1, r2 = R, R - (34 if major else 18)
        c = S / 2
        x1, y1 = c + r1 * math.sin(a), c - r1 * math.cos(a)
        x2, y2 = c + r2 * math.sin(a), c - r2 * math.cos(a)
        out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" '
                   f'stroke-width="{width_major if major else width_minor}" stroke-linecap="round"/>')
    return "".join(out)


css1 = f"""
@property --ang{{syntax:'<angle>';inherits:false;initial-value:0deg}}
.dial{{position:absolute;left:{CX - S/2}px;top:{CY - S/2}px;width:{S}px;height:{S}px;z-index:2}}
.lit{{position:absolute;inset:0;animation:sweep {L1}s linear infinite;
  -webkit-mask-image:conic-gradient(from var(--ang),rgba(0,0,0,0) 0deg,rgba(0,0,0,0) 200deg,rgba(0,0,0,.35) 300deg,#000 359deg,rgba(0,0,0,0) 360deg);
          mask-image:conic-gradient(from var(--ang),rgba(0,0,0,0) 0deg,rgba(0,0,0,0) 200deg,rgba(0,0,0,.35) 300deg,#000 359deg,rgba(0,0,0,0) 360deg)}}
@keyframes sweep{{from{{--ang:0deg}}to{{--ang:360deg}}}}
.hand{{position:absolute;inset:0;animation:spin {L1}s linear infinite}}
@keyframes spin{{from{{transform:rotate(0deg)}}to{{transform:rotate(360deg)}}}}
.num{{position:absolute;left:{CX - 240}px;top:{CY - 240}px;width:480px;height:480px;display:flex;flex-direction:column;align-items:center;justify-content:center;z-index:3}}
.num .n{{font-weight:900;font-size:330px;line-height:.74;letter-spacing:-12px;color:{CREAM};margin-top:22px}}
.num .d{{margin-top:34px;font-family:'JetBrains Mono',monospace;font-weight:700;font-size:34px;letter-spacing:14px;padding-left:14px;color:{YEL}}}
.away{{position:absolute;left:0;right:0;top:{CY + R + 66}px;text-align:center;font-weight:500;font-size:44px;letter-spacing:-.5px;color:rgba(254,247,234,.78);z-index:3}}
"""
grad_defs = f'<defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{PURP}"/></linearGradient></defs>'
head_x = S / 2
body1 = f"""{DOTS}
<div class="dial">
  <svg width="{S}" height="{S}" style="position:absolute;inset:0">
    <circle cx="{S/2}" cy="{S/2}" r="{R + 22}" fill="none" stroke="#14141F" stroke-width="2"/>
    {ticks(LINE)}
  </svg>
  <svg class="lit" width="{S}" height="{S}">{grad_defs}{ticks('url(#lg)', 6, 4)}
    <circle cx="{S/2}" cy="{S/2}" r="{R + 22}" fill="none" stroke="url(#lg)" stroke-width="4"/></svg>
  <div class="hand"><svg width="{S}" height="{S}">
    <circle cx="{head_x}" cy="{S/2 - R - 22}" r="22" fill="{YEL}" fill-opacity=".18"/>
    <circle cx="{head_x}" cy="{S/2 - R - 22}" r="11" fill="{CREAM}"/>
  </svg></div>
</div>
<div class="num"><div class="n">2</div><div class="d">DAYS</div></div>
<div class="away">away from</div>
{logo(700, CY + R + 140)}
<div class="foot"><span><b>Kickoff</b></span><i>/</i><span>Wed, Dec 2</span><i>/</i><span>9:00 AM PT</span></div>"""
(OUT / "IG1-countdown-ring.html").write_text(page("IG1", L1, body1, css1, SITE_BG))


# ---------------------------------------------------------------------------------------------------
# IG2  Light it up: one lit match on the deep purple of the recent IGNITE posts; the flame flickers.
# ---------------------------------------------------------------------------------------------------
L2 = 3.0
MX, HEAD_Y = 540, 392   # match centre x, top of the match head


def flame(dx, h, w, lean):
    """Teardrop flame standing on (0,0); dx moves the tip sideways, lean bends the body."""
    t = -h
    return (f"M0 0 C{w*0.95:.1f} {-h*0.05:.1f} {w*1.05 + lean:.1f} {-h*0.42:.1f} {w*0.42 + lean + dx*0.4:.1f} {-h*0.70:.1f} "
            f"C{w*0.20 + dx*0.7:.1f} {-h*0.82:.1f} {dx:.1f} {-h*0.90:.1f} {dx:.1f} {t:.1f} "
            f"C{dx - w*0.18:.1f} {-h*0.84:.1f} {-w*0.55 + lean:.1f} {-h*0.66:.1f} {-w*0.88 + lean:.1f} {-h*0.40:.1f} "
            f"C{-w*1.05 + lean*0.5:.1f} {-h*0.12:.1f} {-w*0.60:.1f} {h*0.02:.1f} 0 0 Z")


variants = [(-6, 178, 52, 0), (8, 190, 50, 4), (-2, 170, 55, -3), (12, 184, 49, 6)]
flames = ""
for k, (dx, h, w, lean) in enumerate(variants):
    flames += (f'<g class="fl" style="animation-delay:{-k * 0.125:.3f}s">'
               f'<path d="{flame(dx, h, w, lean)}" fill="#FF6A1A"/>'
               f'<path d="{flame(dx*0.7, h*0.74, w*0.70, lean*0.6)}" fill="#FFB238"/>'
               f'<path d="{flame(dx*0.4, h*0.46, w*0.42, lean*0.3)}" fill="#FFF1C2"/>'
               '</g>')
embers = "".join(
    f'<circle class="em" cx="{x}" cy="0" r="{r}" fill="{YEL}" style="animation-delay:{d:.2f}s"/>'
    for x, r, d in [(-14, 5, 0.0), (18, 4, -0.5), (2, 4.5, -1.0)])
css2 = f"""
.fl{{opacity:0;animation:fl .5s steps(1) infinite}}
@keyframes fl{{0%{{opacity:1}}25%,100%{{opacity:0}}}}
.glow{{position:absolute;display:block;left:{MX - 330}px;top:{HEAD_Y - 432}px;width:660px;height:660px;border-radius:50%;z-index:1;
  background:radial-gradient(closest-side,rgba(255,154,60,.30),rgba(255,120,40,.10) 45%,rgba(255,120,40,0));animation:gl 1.5s ease-in-out infinite}}
@keyframes gl{{0%,100%{{opacity:.85;transform:scale(1)}}50%{{opacity:1;transform:scale(1.05)}}}}
.em{{animation:em 1.5s linear infinite;opacity:0}}
@keyframes em{{0%{{transform:translate(0,-150px);opacity:0}}12%{{opacity:1}}100%{{transform:translate(10px,-250px);opacity:0}}}}
.hl{{position:absolute;left:0;right:0;top:{HEAD_Y + 380}px;text-align:center;font-weight:800;font-size:66px;letter-spacing:-1.5px;word-spacing:6px;line-height:1;color:{CREAM};z-index:4}}
.hl em{{font-style:normal;color:{YEL}}}
"""
match_svg = f"""<svg width="220" height="700" viewBox="-110 -330 220 700" style="position:absolute;left:{MX - 110}px;top:{HEAD_Y - 330}px;z-index:3;overflow:visible">
  {embers}
  {flames}
  <rect x="-13" y="34" width="26" height="260" rx="9" fill="#E9C98F"/>
  <rect x="3" y="34" width="10" height="260" rx="5" fill="#D2AC6C"/>
  <path d="M-28 30 C-30 6 -18 -10 0 -10 C18 -10 30 6 28 30 C26 50 14 58 0 58 C-14 58 -26 50 -28 30 Z" fill="#E5484D"/>
  <path d="M6 -8 C20 -4 29 10 28 30 C26 50 14 58 0 58 C12 50 18 36 16 18 C15 6 11 -2 6 -8 Z" fill="#B8323A"/>
  <ellipse cx="-12" cy="10" rx="6" ry="10" fill="#FF8A8E" transform="rotate(20 -12 10)"/>
</svg>"""
PURPLE_BG = ("radial-gradient(70% 52% at 50% 36%,#3A2384 0%,#28165F 42%,#160C38 76%,#0C0720 100%)")
body2 = f"""<span class="glow"></span>
{match_svg}
<div class="hl">We’re <em>2 days</em> away from</div>
{logo(880, HEAD_Y + 476)}
<div class="foot"><span><b>Dec 2–4, 2026</b></span><i>/</i><span>Online</span><i>/</i><span>Free to compete</span></div>"""
(OUT / "IG2-light-it-up.html").write_text(page("IG2", L2, body2, css2, PURPLE_BG, pill="#1A0F3E"))


# ---------------------------------------------------------------------------------------------------
# IG3  Loading Season 2: seven-day bar, five days done, day six charging, day seven to go. Dev-console tone.
# ---------------------------------------------------------------------------------------------------
L3 = 3.0
BX, BY, BW, BH, GAP = 130, 760, 820, 66, 14
SEG = (BW - GAP * 6) / 7


def mix(a, b, t):
    a, b = int(a[1:], 16), int(b[1:], 16)
    ch = [round(((a >> s) & 255) * (1 - t) + ((b >> s) & 255) * t) for s in (16, 8, 0)]
    return "#" + "".join(f"{c:02X}" for c in ch)


segs = ""
for i in range(7):
    x = BX + i * (SEG + GAP)
    col = mix(BLUE, PURP, i / 6)
    if i < 5:
        segs += f'<div class="seg on" style="left:{x:.1f}px;background-color:{col}"></div>'
    elif i == 5:
        segs += (f'<div class="seg" style="left:{x:.1f}px"></div>'
                 f'<div class="seg pulse" style="left:{x:.1f}px;background-color:{col}"></div>')
    else:
        segs += f'<div class="seg" style="left:{x:.1f}px"></div>'
SPIN = "|/-\\"   # classic terminal spinner, JetBrains Mono glyphs
spin_col = "".join(f"<div>{c}</div>" for c in SPIN)
css3 = f"""
.seg{{position:absolute;top:{BY}px;width:{SEG:.1f}px;height:{BH}px;border-radius:14px;background:#11111B;box-shadow:inset 0 0 0 2px {LINE};z-index:3}}
.seg.on{{box-shadow:none;background-image:linear-gradient(135deg,rgba(255,255,255,.14) 25%,rgba(255,255,255,0) 25%,rgba(255,255,255,0) 50%,rgba(255,255,255,.14) 50%,rgba(255,255,255,.14) 75%,rgba(255,255,255,0) 75%);
  background-size:34px 34px;animation:stripe 1s linear infinite}}
@keyframes stripe{{from{{background-position:0 0}}to{{background-position:34px 0}}}}
.seg.pulse{{box-shadow:none;animation:pulse 1.5s ease-in-out infinite;z-index:4}}
@keyframes pulse{{0%,100%{{opacity:.18}}50%{{opacity:.95}}}}
.row{{position:absolute;left:{BX}px;width:{BW}px;display:flex;justify-content:space-between;align-items:center;z-index:4;
  font-family:'JetBrains Mono',monospace;font-weight:600;font-size:26px;letter-spacing:1px}}
.cmd{{color:{MUTED};display:flex;align-items:center;gap:14px}}
.cmd .c{{color:{CREAM}}}
.spin{{display:inline-block;width:22px;height:36px;overflow:hidden;color:{YEL};font-size:28px;font-weight:700}}
.spin > div{{animation:sp .5s steps(4) infinite}}
.spin > div > div{{height:36px;line-height:36px;text-align:center}}
@keyframes sp{{from{{transform:translateY(0)}}to{{transform:translateY(-144px)}}}}
.left{{color:{YEL}}}
.days{{position:absolute;top:{BY + BH + 22}px;left:{BX}px;width:{BW}px;display:grid;grid-template-columns:repeat(7,1fr);column-gap:{GAP}px;z-index:4;
  font-family:'JetBrains Mono',monospace;font-weight:500;font-size:20px;letter-spacing:2px;color:#5E5C78;text-align:center}}
.days span:nth-child(6),.days span:nth-child(7){{color:{CREAM}}}
.hl{{position:absolute;left:0;right:0;top:{BY + 175}px;text-align:center;font-weight:800;font-size:72px;letter-spacing:-2px;word-spacing:6px;line-height:1.04;color:{CREAM};z-index:4}}
.hl span{{background:linear-gradient(90deg,{VIOLET},{BLUE});-webkit-background-clip:text;background-clip:text;color:transparent}}
.glow3{{position:absolute;left:-120px;right:-120px;bottom:-420px;height:760px;border-radius:50%;z-index:0;
  background:radial-gradient(closest-side,rgba(106,75,255,.22),rgba(46,123,255,.08) 55%,rgba(0,0,0,0))}}
"""
body3 = f"""{DOTS}<div class="glow3"></div>
{logo(900, 300)}
<div class="row" style="top:{BY - 64}px"><span class="cmd"><span>//</span><span class="c">loading_season_2</span><span class="spin"><div>{spin_col}</div></span></span><span class="left">2 days left</span></div>
{segs}
<div class="hl">We’re <span>2 days</span> away.</div>
<div class="foot"><span><b>Kickoff</b></span><i>/</i><span>Wed, Dec 2</span><i>/</i><span>cymate.io/ignite</span></div>"""
(OUT / "IG3-loading.html").write_text(page("IG3", L3, body3, css3, SITE_BG))
print("built", *sorted(p.name for p in OUT.glob("*.html")))
