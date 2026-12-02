"""A01 "Teach the agent one job": road-and-carts LinkedIn GIF (Wesley's post on teaching an AI agent one workflow).

Three little Cymate agent bots drive carts along one winding road: they get loaded with CONTEXT, then
RESEARCH, a review gate, LIST, a review gate, DRAFT, a review gate, and SEND (the email leaves as a paper plane).
At every gate the barrier lifts and the mascot nods from the booth ("that's you").

Look: cymate.io (black, orange #FD5E02, Mohave uppercase headline, Satoshi labels, Rock Salt orange notes,
orange hand-drawn underline). Cream line-art illustration so it reads like a little machine, not a flowchart.

Seamless loop: each cart takes T = 18 s for the whole road; carts start 6 s apart, the GIF loop is 6 s, so after
one loop every cart sits exactly where the next one started. Every station animation repeats in 6 s or a divisor.

Fonts (Mohave, Satoshi, Rock Salt: the cymate.io type in clients/cymate/brand.md) are loaded by scripts/render.py.
Writes A01-teach-the-agent.html to the current folder. Render with
  python3 ../../scripts/make_gif.py A01-teach-the-agent.html out/A01.gif --fps 15 --mp4
  python3 gen_agent_road.py --phases   prints when a cart passes each station (to time new station animations)
"""
import math, pathlib

OUT = pathlib.Path.cwd()
W, H = 1080, 1350

# ---- palette -------------------------------------------------------------------------------------
OR, OR2, ORL = "#FD5E02", "#C24600", "#FFB27A"
INK = "#EFE6DA"          # cream line art
PAPER = "#F4ECE1"
DARK, DARK2, DARK3 = "#141210", "#201C19", "#2A2622"
TXT, MUTED = "#EEEEEE", "#A4A4A4"

# ---- timing --------------------------------------------------------------------------------------
LOOP = 6.0               # GIF loop
N = 3                    # carts on the road
T = LOOP * N             # one cart's full trip

# ---- road geometry -------------------------------------------------------------------------------
Y1, Y2, Y3 = 690, 915, 1140
R = (Y2 - Y1) / 2
XR, XL = 930, 150
X0, X9 = -90, 1170
PATH = f"M{X0} {Y1} H{XR} A{R} {R} 0 0 1 {XR} {Y2} H{XL} A{R} {R} 0 0 0 {XL} {Y3} H{X9}"
SEG1 = XR - X0
ARC = math.pi * R
SEG2 = XR - XL
SEG3 = X9 - XL
L = SEG1 + ARC + SEG2 + ARC + SEG3


def s_row1(x): return x - X0
def s_row2(x): return SEG1 + ARC + (XR - x)
def s_row3(x): return SEG1 + 2 * ARC + SEG2 + (x - XL)
def tpass(s): return T * s / L            # time cart 0 passes s
def phase(s): return tpass(s) % LOOP       # time (mod loop) any cart passes s
def pct(s): return 100 * s / L


# station positions (x on their row)
HOP_X, RES_X, GA_X = 175, 515, 790
LIST_X, GB_X = 625, 350
DRAFT_X, GC_X, SEND_X = 420, 730, 935
CARGO_OFF = 22   # cargo rides 22 px behind the cart centre

S_HOP = s_row1(HOP_X + CARGO_OFF)
S_RES, S_GA = s_row1(RES_X), s_row1(GA_X)
S_LIST, S_GB = s_row2(LIST_X), s_row2(GB_X)
S_DRAFT, S_GC, S_SEND = s_row3(DRAFT_X), s_row3(GC_X), s_row3(SEND_X)
S_FLIP1, S_FLIP2 = SEG1 + ARC / 2, SEG1 + ARC + SEG2 + ARC / 2   # turn the bot round mid-bend



# ---- keyframe helpers ----------------------------------------------------------------------------
KF = []


def cycle(name, start, frames, period=LOOP, ease="linear"):
    """Keyframes on a `period` cycle whose local 0 is absolute time `start`. frames: [(sec, css)]."""
    body = "".join(f"{100 * t / period:.3f}%{{{css}}}" for t, css in frames)
    if frames[-1][0] < period:
        body += f"100%{{{frames[0][1]}}}"
    KF.append(f"@keyframes {name}{{{body}}}")
    delay = (start % period) - period
    return f"animation:{name} {period}s {ease} {delay:.3f}s infinite"


def windows(name, spans, on, off):
    """18 s per-cart track: `on` while the cart is inside any (s_from, s_to) span, `off` elsewhere."""
    pts = [(0, off)]
    for a, b in spans:
        pa, pb = pct(a), pct(b)
        pts += [(pa, off), (pa + 0.02, on), (pb, on), (pb + 0.02, off)]
    pts.append((100, off))
    KF.append(f"@keyframes {name}{{" + "".join(f"{p:.3f}%{{{c}}}" for p, c in pts) + "}")
    return name


# ---- the cart (agent bot + cargo) ----------------------------------------------------------------
def cargo_items():
    ln = lambda x1, y, x2, c="#8E857B", w=3: f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    brief = (f'<g class="cg c-brief"><rect x="18" y="20" width="30" height="30" rx="4" fill="{OR}" stroke="{INK}" stroke-width="2.5" transform="rotate(-10 33 35)"/>'
             f'<rect x="24" y="23" width="30" height="29" rx="4" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>'
             f'{ln(30, 31, 48)}{ln(30, 38, 44)}{ln(30, 45, 46)}</g>')
    notes = (f'<g class="cg c-notes"><rect x="20" y="21" width="34" height="31" rx="4" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>'
             f'<rect x="25" y="27" width="18" height="6" rx="2" fill="{ORL}"/>{ln(26, 39, 48)}{ln(26, 46, 42)}'
             f'<circle cx="47" cy="22" r="7" fill="{DARK2}" stroke="{OR}" stroke-width="3"/><line x1="52" y1="27" x2="57" y2="32" stroke="{OR}" stroke-width="4" stroke-linecap="round"/></g>')
    rows = "".join(f'<rect x="25" y="{y}" width="6" height="6" rx="1.5" fill="{OR}"/>{ln(35, y + 3, 49)}' for y in (25, 33, 41))
    lst = f'<g class="cg c-list"><rect x="20" y="20" width="34" height="32" rx="4" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>{rows}</g>'
    env = (f'<g class="cg c-env"><rect x="17" y="25" width="40" height="27" rx="4" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>'
           f'<path d="M19 27 L37 41 L55 27" fill="none" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/>'
           f'<circle cx="37" cy="41" r="4" fill="{OR}"/></g>')
    return brief + notes + lst + env


def cart_svg():
    return f"""<svg width="120" height="114" viewBox="0 -14 120 114" style="overflow:visible">
  <ellipse cx="60" cy="97" rx="50" ry="5" fill="#000" fill-opacity=".45"/>
  {cargo_items()}
  <rect x="64" y="38" width="36" height="16" rx="4" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>
  <line x1="82" y1="6" x2="82" y2="-4" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>
  <circle class="ant" cx="82" cy="-7" r="5" fill="{OR}"/>
  <rect x="55" y="16" width="6" height="14" rx="2" fill="{DARK3}" stroke="{INK}" stroke-width="2"/>
  <rect x="103" y="16" width="6" height="14" rx="2" fill="{DARK3}" stroke="{INK}" stroke-width="2"/>
  <rect x="59" y="5" width="46" height="37" rx="13" fill="{PAPER}" stroke="{DARK}" stroke-width="3"/>
  <rect x="65" y="12" width="34" height="21" rx="8" fill="#1A1714"/>
  <g class="eyes-n"><g class="blink"><rect x="77" y="17" width="7" height="11" rx="3" fill="{OR}"/><rect x="89" y="17" width="7" height="11" rx="3" fill="{OR}"/></g></g>
  <g class="eyes-h"><path d="M76 26 l4.5 -6 l4.5 6 M88 26 l4.5 -6 l4.5 6" fill="none" stroke="{OR}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>
  <rect x="12" y="50" width="98" height="32" rx="9" fill="{OR}" stroke="{INK}" stroke-width="3"/>
  <rect x="15" y="70" width="92" height="9" rx="4" fill="{OR2}"/>
  <line x1="20" y1="57" x2="44" y2="57" stroke="{ORL}" stroke-width="3" stroke-linecap="round"/>
  <circle cx="108" cy="61" r="3.5" fill="{PAPER}"/>
  <circle cx="34" cy="85" r="11" fill="{DARK}" stroke="{INK}" stroke-width="3"/><circle cx="34" cy="85" r="3.5" fill="{INK}"/>
  <circle cx="88" cy="85" r="11" fill="{DARK}" stroke="{INK}" stroke-width="3"/><circle cx="88" cy="85" r="3.5" fill="{INK}"/>
</svg>"""


# per-cart tracks (same for every cart; carts differ only by delay)
cargo_spans = {
    "c-brief": [(S_HOP, S_RES)], "c-notes": [(S_RES, S_LIST)],
    "c-list": [(S_LIST, S_DRAFT)], "c-env": [(S_DRAFT, S_SEND)],
}
for cls, sp in cargo_spans.items():
    windows("k-" + cls, sp, "opacity:1", "opacity:0")
HAPPY = 0.9 * L / T   # happy eyes for 0.9 s after each gate
windows("k-happy", [(S_GA, S_GA + HAPPY), (S_GB, S_GB + HAPPY), (S_GC, S_GC + HAPPY)], "opacity:1", "opacity:0")
windows("k-norm", [(S_GA, S_GA + HAPPY), (S_GB, S_GB + HAPPY), (S_GC, S_GC + HAPPY)], "opacity:0", "opacity:1")
windows("k-flip", [(S_FLIP1, S_FLIP2)], "transform:scaleX(-1)", "transform:scaleX(1)")
KF.append(f"@keyframes k-drive{{from{{offset-distance:0%}}to{{offset-distance:100%}}}}")
KF.append("@keyframes k-bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-3px)}}")
KF.append("@keyframes k-blink{0%,92%,100%{transform:scaleY(1)}95%{transform:scaleY(.12)}}")

carts = ""
for k in range(N):
    d = -k * LOOP
    carts += f"""<div class="cart" style="animation-delay:{d}s"><div class="flip" style="animation-delay:{d}s">
<div class="bob" style="animation-delay:{-k * 0.17:.2f}s">{cart_svg().replace('class="cg c-', f'style="animation-delay:{d}s" class="cg c-').replace('class="eyes-n"', f'class="eyes-n" style="animation-delay:{d}s"').replace('class="eyes-h"', f'class="eyes-h" style="animation-delay:{d}s"').replace('class="blink"', f'class="blink" style="animation-delay:{-k * 0.6:.1f}s"')}</div></div></div>"""


# ---- static scene + animated stations (one SVG) ---------------------------------------------------
def road():
    return (f'<path d="{PATH}" fill="none" stroke="#2E2924" stroke-width="62" stroke-linejoin="round"/>'
            f'<path d="{PATH}" fill="none" stroke="#181513" stroke-width="56" stroke-linejoin="round"/>'
            f'<path d="{PATH}" fill="none" stroke="#3A332C" stroke-width="3" stroke-dasharray="16 20"/>')


def hopper():
    x, y = HOP_X, Y1
    icons = [  # person, bolt, building, star
        '<circle cx="0" cy="-6" r="5" fill="none" stroke="#141210" stroke-width="2.5"/><path d="M-9 8 C-9 0 9 0 9 8" fill="none" stroke="#141210" stroke-width="2.5"/>',
        '<path d="M2 -12 L-6 2 L0 2 L-2 12 L7 -3 L1 -3 Z" fill="#141210"/>',
        '<rect x="-8" y="-10" width="16" height="20" fill="none" stroke="#141210" stroke-width="2.5"/><path d="M-3 -4h2M2 -4h2M-3 2h2M2 2h2" stroke="#141210" stroke-width="2.5"/>',
        '<path d="M0 -11 L3 -3 L11 -3 L5 2 L7 10 L0 5 L-7 10 L-5 2 L-11 -3 L-3 -3 Z" fill="#141210"/>',
    ]
    fills = [PAPER, OR, PAPER, ORL]
    cards = ""
    for i, (cx, rot) in enumerate(zip((136, 163, 190, 216), (-12, -4, 5, 13))):
        cards += (f'<g style="{cycle(f"k-card{i}", i * 0.37, [(0, "transform:translateY(0)"), (0.75, "transform:translateY(-7px)")], 1.5, "ease-in-out")}">'
                  f'<g transform="translate({cx} {y - 184}) rotate({rot})"><rect x="-18" y="-24" width="36" height="46" rx="5" fill="{fills[i]}" stroke="{INK if fills[i] == OR else DARK}" stroke-width="2.5"/>'
                  f'<g transform="translate(0 -3)">{icons[i]}</g></g></g>')
    drop_start = phase(S_HOP) - 0.42
    drop = (f'<g style="{cycle("k-drop", drop_start, [(0, "transform:translateY(0);opacity:0"), (0.05, "transform:translateY(0);opacity:1"), (0.42, "transform:translateY(52px);opacity:1"), (0.48, "transform:translateY(54px);opacity:0"), (6, "transform:translateY(0);opacity:0")])}">'
            f'<rect x="{x - 12}" y="{y - 124}" width="24" height="30" rx="4" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>'
            f'<rect x="{x - 7}" y="{y - 118}" width="14" height="5" rx="2" fill="{OR}"/></g>')
    body = (f'<line x1="{x - 44}" y1="{y - 126}" x2="{x - 44}" y2="{y - 32}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x + 44}" y1="{y - 126}" x2="{x + 44}" y2="{y - 32}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x - 44}" y1="{y - 60}" x2="{x - 26}" y2="{y - 60}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x + 44}" y1="{y - 60}" x2="{x + 26}" y2="{y - 60}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x - 62} {y - 176} H{x + 62} V{y - 146} L{x + 24} {y - 118} H{x - 24} L{x - 62} {y - 146} Z" fill="{DARK3}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
            f'<rect x="{x - 48}" y="{y - 168}" width="96" height="16" rx="3" fill="{OR}"/>'
            f'<path d="M{x - 30} {y - 160} h60" stroke="{DARK}" stroke-width="3" stroke-dasharray="6 5"/>'
            f'<rect x="{x - 15}" y="{y - 120}" width="30" height="20" rx="3" fill="{DARK2}" stroke="{INK}" stroke-width="3"/>')
    spout = f'<rect x="{x - 15}" y="{y - 120}" width="30" height="20" rx="3" fill="{DARK2}" stroke="{INK}" stroke-width="3"/>'
    return cards + body, drop + spout   # front layer: the card slides out of the spout and over the cart


def research():
    x, y = RES_X, Y1 - 30
    def bld(x1, w, h, wins):
        out = f'<rect x="{x1}" y="{y - h}" width="{w}" height="{h}" rx="3" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>'
        for i, (wx, wy) in enumerate(wins):
            out += f'<rect x="{x1 + wx}" y="{y - h + wy}" width="7" height="7" rx="1.5" fill="{OR if i % 3 == 0 else "#5A5047"}"/>'
        return out
    city = (bld(x - 62, 36, 58, [(8, 10), (21, 10), (8, 24), (21, 24), (8, 38)]) +
            bld(x - 20, 44, 90, [(9, 10), (27, 10), (9, 25), (27, 25), (9, 40), (27, 40), (9, 55), (27, 55)]) +
            bld(x + 30, 34, 48, [(8, 10), (19, 10), (8, 24), (19, 24)]))
    mag = (f'<g style="{cycle("k-mag", 0, [(0, "transform:translate(-50px,4px) rotate(-6deg)"), (1.5, "transform:translate(50px,-4px) rotate(6deg)")], 3, "ease-in-out")};transform-box:view-box;transform-origin:{x}px {y - 92}px">'
           f'<line x1="{x + 22}" y1="{y - 70}" x2="{x + 46}" y2="{y - 46}" stroke="{OR}" stroke-width="11" stroke-linecap="round"/>'
           f'<circle cx="{x}" cy="{y - 92}" r="31" fill="{INK}" fill-opacity=".12" stroke="{INK}" stroke-width="6"/>'
           f'<path d="M{x - 17} {y - 101} A20 20 0 0 1 {x - 4} {y - 113}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>')
    return city + mag


def gate(xg, y, direction, idx, s_gate):
    """Review checkpoint: barrier arm, booth with the mascot, check badge. direction +1 = cart moves right."""
    base = y - 30
    px = xg
    bx = px + 16 if direction > 0 else px - 82
    arm_x = px - 120 if direction > 0 else px
    ph = phase(s_gate)
    ang = 80 if direction > 0 else -80
    arm = (f'<g style="{cycle(f"k-arm{idx}", ph - 1.6, [(0, "transform:rotate(0deg)"), (0.2, "transform:rotate(0deg)"), (0.6, f"transform:rotate({ang}deg)"), (2.0, f"transform:rotate({ang}deg)"), (2.4, "transform:rotate(0deg)")], ease="ease-in-out")};transform-box:view-box;transform-origin:{px}px {base - 50}px">'
           f'<rect x="{arm_x}" y="{base - 56}" width="120" height="12" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>'
           f'<line x1="{arm_x + 8}" y1="{base - 50}" x2="{arm_x + 112}" y2="{base - 50}" stroke="{OR}" stroke-width="12" stroke-dasharray="13 13"/></g>')
    post = (f'<rect x="{px - 6}" y="{base - 60}" width="12" height="60" rx="3" fill="{DARK3}" stroke="{INK}" stroke-width="2.5"/>'
            f'<circle cx="{px}" cy="{base - 50}" r="5" fill="{OR}"/>')
    cx = bx + 33
    booth = (f'<rect x="{bx}" y="{base - 84}" width="66" height="84" rx="4" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{bx - 6}" y="{base - 94}" width="78" height="14" rx="4" fill="{OR}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{bx + 9}" y="{base - 70}" width="48" height="38" rx="5" fill="#0E0C0B" stroke="{INK}" stroke-width="2.5"/>'
             f'<clipPath id="win{idx}"><rect x="{bx + 10}" y="{base - 69}" width="46" height="36" rx="4"/></clipPath>'
             f'<g clip-path="url(#win{idx})"><g style="{cycle(f"k-nod{idx}", ph - 0.25, [(0, "transform:translateY(4px)"), (0.15, "transform:translateY(-4px)"), (0.3, "transform:translateY(4px)"), (0.45, "transform:translateY(-2px)"), (0.6, "transform:translateY(4px)")])}">'
             f'<image href="{{{{ICON}}}}" x="{cx - 21}" y="{base - 66}" width="42" height="36"/></g></g>'
             f'<rect x="{bx + 14}" y="{base - 22}" width="38" height="8" rx="2" fill="#4A423A"/>')
    badge = (f'<g style="{cycle(f"k-badge{idx}", ph, [(0, "transform:scale(0);opacity:0"), (0.15, "transform:scale(1.25);opacity:1"), (0.3, "transform:scale(1);opacity:1"), (1.7, "transform:scale(1);opacity:1"), (2.0, "transform:scale(.6);opacity:0"), (6, "transform:scale(0);opacity:0")])};transform-box:view-box;transform-origin:{cx}px {base - 118}px">'
             f'<circle cx="{cx}" cy="{base - 118}" r="17" fill="{OR}" stroke="{INK}" stroke-width="2.5"/>'
             f'<path d="M{cx - 8} {base - 118} l5 6 l11 -12" fill="none" stroke="{PAPER}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return booth + badge + post + arm, ""


def listboard():
    x, y = LIST_X, Y2 - 30
    legs = (f'<line x1="{x - 40}" y1="{y}" x2="{x - 22}" y2="{y - 40}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x + 40}" y1="{y}" x2="{x + 22}" y2="{y - 40}" stroke="{INK}" stroke-width="3"/>')
    board = (f'<rect x="{x - 56}" y="{y - 132}" width="112" height="104" rx="8" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="{x - 46}" y="{y - 120}" width="92" height="84" rx="3" fill="{PAPER}"/>')
    rh, nrows = 21, 4
    rows = ""
    for i in range(nrows * 2):
        ry = y - 120 + 4 + i * rh
        checked = i % nrows != nrows - 1
        rows += (f'<rect x="{x - 38}" y="{ry + 3}" width="11" height="11" rx="2.5" fill="{OR if checked else "none"}" stroke="{OR if checked else "#8E857B"}" stroke-width="2"/>'
                 f'<line x1="{x - 20}" y1="{ry + 8.5}" x2="{x + (34 if i % 2 else 22)}" y2="{ry + 8.5}" stroke="#7A7168" stroke-width="4" stroke-linecap="round"/>')
    frames = []
    for k in range(nrows + 1):
        frames += [(k * 1.5, f"transform:translateY({-k * rh}px)")]
        if k < nrows:
            frames += [(k * 1.5 + 1.0, f"transform:translateY({-k * rh}px)")]
    KF.append("@keyframes k-rows{" + "".join(f"{100 * t / LOOP:.3f}%{{{c}}}" for t, c in frames) + "}")
    lst = (f'<clipPath id="paper"><rect x="{x - 46}" y="{y - 120}" width="92" height="84" rx="3"/></clipPath>'
           f'<g clip-path="url(#paper)"><g style="animation:k-rows {LOOP}s cubic-bezier(.4,0,.2,1) infinite">{rows}</g></g>')
    clip = f'<rect x="{x - 18}" y="{y - 140}" width="36" height="16" rx="4" fill="{OR}" stroke="{INK}" stroke-width="2.5"/>'
    return legs + board + lst + clip


def typewriter():
    x, y = DRAFT_X, Y3 - 30
    desk = (f'<rect x="{x - 84}" y="{y - 34}" width="168" height="10" rx="3" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x - 70}" y1="{y - 24}" x2="{x - 70}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="{x + 70}" y1="{y - 24}" x2="{x + 70}" y2="{y}" stroke="{INK}" stroke-width="3"/>')
    paper_lines = "".join(f'<line x1="{x - 18}" y1="{y - 126 + i * 10}" x2="{x + (20 if i % 2 else 12)}" y2="{y - 126 + i * 10}" stroke="#8E857B" stroke-width="3" stroke-linecap="round"/>' for i in range(4))
    carriage = (f'<g style="{cycle("k-type", 0, [(0, "transform:translateX(0);animation-timing-function:steps(8,end)"), (1.6, "transform:translateX(-30px);animation-timing-function:cubic-bezier(.3,1.4,.6,1)"), (2.0, "transform:translateX(0)")], 2.0)}">'
                f'<rect x="{x - 28}" y="{y - 136}" width="56" height="64" rx="3" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5"/>{paper_lines}'
                f'<rect x="{x - 52}" y="{y - 80}" width="104" height="12" rx="6" fill="{DARK3}" stroke="{INK}" stroke-width="2.5"/>'
                f'<circle cx="{x - 58}" cy="{y - 74}" r="6" fill="{OR}" stroke="{INK}" stroke-width="2"/></g>')
    keys = "".join(f'<circle cx="{x - 36 + j * 12 + (6 if r else 0)}" cy="{y - 54 + r * 10}" r="3.6" fill="{PAPER}"/>' for r in range(2) for j in range(7 - r))
    body = (f'<path d="M{x - 52} {y - 66} H{x + 52} L{x + 60} {y - 36} H{x - 60} Z" fill="{OR}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>{keys}')
    ding = (f'<g style="{cycle("k-ding", 1.6, [(0, "opacity:0;transform:scale(.4)"), (0.08, "opacity:1;transform:scale(1.1)"), (0.35, "opacity:0;transform:scale(1)"), (2.0, "opacity:0;transform:scale(.4)")], 2.0)};transform-box:view-box;transform-origin:{x + 70}px {y - 104}px">'
            f'<path d="M{x + 70} {y - 118} V{y - 110} M{x + 70} {y - 98} V{y - 90} M{x + 56} {y - 104} H{x + 64} M{x + 76} {y - 104} H{x + 84}" stroke="{OR}" stroke-width="3.5" stroke-linecap="round"/></g>')
    return desk + carriage + body + ding


def mailbox():
    x, y = SEND_X, Y3 - 30
    ph = phase(S_SEND)
    post = f'<rect x="{x - 6}" y="{y - 56}" width="12" height="56" fill="{DARK3}" stroke="{INK}" stroke-width="2.5"/>'
    box = (f'<path d="M{x - 42} {y - 56} V{y - 92} A22 22 0 0 1 {x - 20} {y - 114} H{x + 20} A22 22 0 0 1 {x + 42} {y - 92} V{y - 56} Z" fill="{DARK3}" stroke="{INK}" stroke-width="3"/>'
           f'<rect x="{x - 42}" y="{y - 80}" width="84" height="12" fill="{OR}" stroke="{INK}" stroke-width="2.5"/>'
           f'<rect x="{x - 26}" y="{y - 100}" width="40" height="7" rx="3" fill="#0E0C0B"/>')
    flag = (f'<g style="{cycle("k-flag", ph - 0.6, [(0, "transform:rotate(90deg)"), (0.3, "transform:rotate(0deg)"), (2.2, "transform:rotate(0deg)"), (2.6, "transform:rotate(90deg)")], ease="ease-out")};transform-box:view-box;transform-origin:{x + 42}px {y - 64}px">'
            f'<line x1="{x + 42}" y1="{y - 64}" x2="{x + 42}" y2="{y - 116}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x + 42} {y - 116} h24 l-6 8 l6 8 h-24 Z" fill="{OR}" stroke="{INK}" stroke-width="2"/></g>')
    plane = (f'<g style="{cycle("k-plane", ph, [(0, "transform:translate(0,0) scale(.5);opacity:0"), (0.12, "transform:translate(6px,-8px) scale(1);opacity:1"), (1.3, "transform:translate(120px,-150px) scale(1);opacity:1"), (1.6, "transform:translate(150px,-190px) scale(1);opacity:0"), (6, "transform:translate(0,0) scale(.5);opacity:0")], ease="ease-in")};transform-box:view-box;transform-origin:{x}px {y - 120}px">'
             f'<path d="M{x - 18} {y - 116} L{x + 22} {y - 136} L{x + 6} {y - 100} L{x - 2} {y - 112} Z" fill="{PAPER}" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/>'
             f'<path d="M{x + 22} {y - 136} L{x - 2} {y - 112} L{x - 4} {y - 102}" fill="none" stroke="{DARK}" stroke-width="2.5" stroke-linejoin="round"/></g>')
    return post + box + flag + plane


HOP_BACK, HOP_FRONT = hopper()
gA_back, gA_front = gate(GA_X, Y1, +1, 0, S_GA)
gB_back, gB_front = gate(GB_X, Y2, -1, 1, S_GB)
gC_back, gC_front = gate(GC_X, Y3, +1, 2, S_GC)

dots = '<pattern id="dots" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="15" cy="15" r="1.6" fill="#1A1816"/></pattern>'
scene_back = f"""<svg class="layer" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>{dots}</defs><rect x="0" y="470" width="{W}" height="720" fill="url(#dots)"/>
{road()}
{HOP_BACK}{research()}{listboard()}{typewriter()}{mailbox()}
{gA_back}{gB_back}{gC_back}
</svg>"""
scene_front = f"""<svg class="layer" style="z-index:5" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
{HOP_FRONT}
</svg>"""


# ---- labels (HTML so QA can read them) -----------------------------------------------------------
def label(x, y, num, word, review=False):
    if review:
        inner = (f'<svg width="16" height="14" viewBox="0 0 16 14" style="margin-right:8px"><path d="M2 7 l4 5 l8 -10" fill="none" stroke="{OR}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'
                 f'<span style="color:{MUTED}">{word}</span>')
    else:
        inner = f'<span style="color:{OR}">{num}</span><span style="color:#5E5750;margin:0 8px">·</span><span>{word}</span>'
    return f'<div class="lbl" style="left:{x - 150}px;top:{y + 38}px">{inner}</div>'


labels = (label(HOP_X, Y1, "01", "CONTEXT") + label(RES_X, Y1, "02", "RESEARCH") + label(GA_X + 30, Y1, "", "REVIEW", True) +
          label(LIST_X, Y2, "03", "LIST") + label(GB_X - 30, Y2, "", "REVIEW", True) +
          label(DRAFT_X, Y3, "04", "DRAFT") + label(GC_X + 30, Y3, "", "REVIEW", True) + label(SEND_X - 20, Y3, "05", "SEND"))

note_arrow = (f'<svg class="layer" style="z-index:6" width="{W}" height="{H}"><path d="M926 552 C 922 588, 902 600, 884 606" fill="none" stroke="{OR}" stroke-width="3" stroke-linecap="round"/>'
              f'<path d="M893 596 L882 607 L896 612" fill="none" stroke="{OR}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>')
underline = (f'<svg viewBox="0 0 200 16" preserveAspectRatio="none" style="position:absolute;left:-2%;bottom:-13px;width:104%;height:14px;overflow:visible">'
             f'<path d="M2 10 C 34 4, 70 13, 104 7 S 168 3, 198 9" fill="none" stroke="{OR}" stroke-width="3.2" stroke-linecap="round"/></svg>')

CSS = f"""
.cm{{font-family:Satoshi,sans-serif;color:{TXT};background:#0A0908}}
.layer{{position:absolute;left:0;top:0;z-index:1}}
.wm{{position:absolute;left:84px;top:84px;height:30px;z-index:6}}
.tag{{position:absolute;right:84px;top:84px;height:30px;display:flex;align-items:center;font-weight:700;font-size:18px;letter-spacing:3px;color:{OR};z-index:6}}
.kick{{position:absolute;left:84px;top:138px;font-family:'Rock Salt',cursive;font-size:30px;line-height:1.5;color:{OR};transform:rotate(-2deg);transform-origin:0 50%;z-index:6}}
.hd{{position:absolute;left:80px;top:196px;font-family:Mohave,sans-serif;font-weight:600;font-size:118px;line-height:.9;letter-spacing:.5px;text-transform:uppercase;color:{TXT};z-index:6}}
.hd span{{color:{OR}}}
.sub{{position:absolute;left:84px;top:428px;font-weight:500;font-size:25px;color:{MUTED};z-index:6}}
.sub .ul{{position:relative;display:inline-block;color:{OR};font-weight:700}}
.lbl{{position:absolute;width:300px;display:flex;justify-content:center;align-items:center;font-weight:700;font-size:18px;letter-spacing:2.5px;color:{TXT};z-index:6}}
.note{{position:absolute;font-family:'Rock Salt',cursive;color:{OR};z-index:6}}
.cart{{position:absolute;left:0;top:0;width:120px;height:114px;offset-path:path('{PATH}');offset-rotate:0deg;offset-anchor:50% 87.7%;
  animation:k-drive {T}s linear infinite;z-index:3}}
.flip{{width:120px;height:114px;animation:k-flip {T}s linear infinite}}
.bob{{width:120px;height:114px;animation:k-bob .5s ease-in-out infinite}}
.cg{{opacity:0}}
.c-brief{{animation:k-c-brief {T}s linear infinite}}.c-notes{{animation:k-c-notes {T}s linear infinite}}
.c-list{{animation:k-c-list {T}s linear infinite}}.c-env{{animation:k-c-env {T}s linear infinite}}
.eyes-n{{animation:k-norm {T}s linear infinite}}.eyes-h{{opacity:0;animation:k-happy {T}s linear infinite}}
.blink{{transform-box:fill-box;transform-origin:50% 50%;animation:k-blink 2s linear infinite}}
"""

BODY = f"""
<img class="wm" src="{{{{LOGO}}}}" alt="Cymate">
<div class="tag">AI AGENTS · FOR FOUNDERS</div>
<div class="kick">founders, start here</div>
<div class="hd">Teach the agent<br><span>one job.</span></div>
<div class="sub">Pick work you know well. Then teach the agent <span class="ul">how you do it.{underline}</span></div>
{scene_back}
{carts}
{scene_front}
{labels}
<div class="note" style="left:880px;top:498px;font-size:21px;transform:rotate(-6deg)">that’s you</div>
{note_arrow}
<div class="note" style="left:84px;top:1226px;font-size:25px;transform:rotate(-1.5deg);transform-origin:0 50%">wrong? add context. don’t just regenerate.</div>
"""

html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>A01 Teach the agent one job</title>
<meta name="gif-loop" content="{LOOP:g}"><meta name="still-time" content="2.2">{{{{BASE_CSS}}}}
<style>{CSS}{''.join(KF)}</style></head><body>
<div class="cm" style="width:{W}px;height:{H}px">{BODY}</div></body></html>"""
(OUT / "A01-teach-the-agent.html").write_text(html)
print(f"built A01-teach-the-agent.html  road {L:.0f}px, cart speed {L / T:.0f}px/s, "
      f"gate phases A {phase(S_GA):.2f}s B {phase(S_GB):.2f}s C {phase(S_GC):.2f}s")
if __name__ == "__main__":
    import sys
    if "--phases" in sys.argv:
        for n, sv in [("hop", S_HOP), ("res", S_RES), ("gA", S_GA), ("list", S_LIST), ("gB", S_GB), ("draft", S_DRAFT), ("gC", S_GC), ("send", S_SEND)]:
            print(f"{n:6s} phase {phase(sv):.2f}s  frame@15fps {round(phase(sv) * 15)}")
