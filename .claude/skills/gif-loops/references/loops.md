# Loops: specs, maths, layering, checks

## Specs
- 1080 × 1350 (4:5) for the LinkedIn feed; 1080 × 1080 also works (`<meta name="gif-size" content="1080x1080">`).
- Loop 3 to 6 s at 12 to 20 fps, at most 250 frames, under 5 MB (`make_gif.py` steps the width or fps down if needed).
- Text never moves, and moving parts never cover it. Keep text 56 px or more from the edges and 18 px or larger.
- Flat illustration compresses best: solid fills, line art, small glows. Photos, film grain and big soft gradients balloon the file.

## Seamless loops
Every animation's period must divide the loop (`<meta name="gif-loop" content="6">`). Frame 0 and frame N are then the same moment.
- **Phase with negative delays.** To start an animation at second `s` of the loop, give it `animation-delay: (s mod P) - P` with period `P`. A negative delay means it is already running at frame 0, so the cycle is the same at both ends. (`cycle()` in `road_carts.py` does this.)
- **Moving things exactly one slot.** A belt slides one dash period per loop (or an exact number of periods); a list moves one row and is duplicated so the end matches the start; a dial turns exactly 360°.
- **N travellers on one path.** For N carts (or envelopes) on a path of length L: give each one the whole trip in N × loop seconds and start cart k at `-k × loop`. After one loop every cart is exactly where the next one started, so stations, stops and state changes stay seamless. A station at distance `s` along the path fires at `(N × loop × s / L) mod loop`; `road_carts.py --phases` prints these.
- **Per-traveller state** (cargo, facing direction, a happy face) runs on the traveller's own N × loop track with paired keyframes at the same position (`40%{opacity:0} 40.02%{opacity:1}`), so it switches exactly where the traveller is.
- **Boil and flicker.** Cycle 3 or 4 drawings with `animation-timing-function: steps(1)` and staggered negative delays; keep the period a divisor of the loop.
- **Sweeps.** A rotating conic-gradient mask needs a registered custom property: `@property --ang {syntax:'<angle>'; inherits:false; initial-value:0deg}`, then animate `--ang` from 0 to 360deg.
- **Stripes.** 45° stripes tile seamlessly only in a square tile (`background-size: 34px 34px`); slide `background-position` by one tile.

## Layering
- Paths: `offset-path: path('...')` with `offset-rotate: 0deg` keeps travellers upright; flip them with `scaleX(-1)` on an inner wrapper for the leftward rows.
- Things travellers pass by (buildings, booths, posts, raised barriers) sit behind them; anything that drops into a traveller (a card into a cart) sits in front of it.
- One global clock: every animation is seeked to the same time per frame, so never rely on JavaScript timers for motion.

## File size
- Default palette 192 colours with bayer dithering for glows and gradients.
- Big flat moving areas (marquees, kinetic type): `--dither none --colors 48`.
- Over 5 MB: fewer moving areas, a shorter loop, or 12 fps.

## Before you deliver
- `--check` says "seamless" (the change from the last frame to the first is no bigger than an ordinary step).
- The contact sheet shows the story at 0, ¼, ½, ¾: every station gets its moment, nothing collides, labels stay readable.
- Fonts are the brand's (make_gif warns when a font fails to load), the logo is the official file, colours come from the theme only.
- Copy: real terms, no invented numbers, the client's voice rules.
- Under 5 MB, under 250 frames.
