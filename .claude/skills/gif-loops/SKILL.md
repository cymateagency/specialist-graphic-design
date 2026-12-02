---
name: "gif-loops"
description: "Makes looping LinkedIn GIFs for any brand: illustrated little machines and explainers (a road of agent carts through a workflow, a countdown dial, stations on a belt, a radar sweep, a loading bar) that loop seamlessly, stay under LinkedIn's 5 MB, and render in the client's own colours, fonts, logo and mascot from a theme file. Brand-neutral: works for Cymate, Agency Workplaces, Veery or any client with a clients/<slug>/ folder or a brand the user describes. Use whenever someone asks for a GIF, an animated LinkedIn graphic, a looping explainer, a countdown GIF or 'something like these GIFs' with reference posts, for any client. Each brand's own design skill still owns its statics, carousels and Reels."
---

# GIF loops (any brand)

Short, seamless loops (3 to 6 s) for the LinkedIn feed: one illustrated scene where small things keep moving, so the idea reads in two seconds and the motion is fun to watch. The engine and the scenes are brand-neutral; the brand comes from a **theme file**, so the same scene renders in any client's look and never borrows another brand's.

## 1. Know whose GIF it is
- The client comes from `CLIENT=<slug>` or the request. Read that client's folder: `clients/<slug>/` inside this skill folder (an upload bundle) or at the repo root (`../../../clients/<slug>/`, a repo checkout). Read `INDEX.md`, `brand.md` and `standing-requests.md` first.
- Only that client's folder. Never use another client's colours, fonts, logo or copy, and never put Cymate's look on client work (the repo's `CLAUDE.md`).
- No client folder (a one-off brand): take the colours, fonts and logo from the user's files or words, or ask. Never guess a brand.

## 2. Make or reuse the theme
- If the client folder has `gif-theme.json`, use it. Otherwise write one from `brand.md` (`references/theme.md` has the format and how to map a brand onto it): only values the brand rules give, with its real logo and mascot files.
- While the repo is public, client logging is off (`CLAUDE.md`): keep a new theme in the job's working folder and list it under `CLIENT-FACTS:` instead of committing it, unless the user asks you to add it.
- `themes/example-dark.json` and `themes/example-light.json` are made-up brands for testing only.

## 3. Pick the scene
Read `references/concepts.md`: what makes a good explainer GIF (lessons from the reference posts the team liked), the scenes that exist and when each fits, and ideas for new ones. Rotate: check the client's content log, if it has one, so the feed doesn't repeat a scene. Reference posts are for the idea only: redesign everything in the client's brand, never copy their characters, buildings, layout or wording.

Ready-made scenes in `templates/` (each takes `--theme` and `--spec`; the `*.spec.example.json` next to each shows the words it needs):
- `road_carts.py`: agent bots drive carts along an S-shaped road through five stages with three review gates (6 s). For any process, workflow or "how we do X" post.
- `countdown_dial.py`: a spark sweeps a dial around "N DAYS" above the event logo or name (4 s). For launch, event and deadline countdowns.

A new scene: build it as HTML with CSS animations in the same pattern (read `references/loops.md` first), load the theme with `scripts/theme.py`, and keep every period a divisor of the loop.

## 4. Write the words
Put the copy in a spec file: the post's own hook, the client's real terms and real numbers only. Never invent a stat, a client result or a quote; leave a bracketed placeholder and flag it. Follow the client's voice rules if the folder has them (no em dashes in Cymate's).

## 5. Render and check
```bash
python3 templates/road_carts.py --theme theme.json --spec spec.json --out scene.html
python3 scripts/make_gif.py scene.html out/name.gif --fps 15 --mp4 --check
```
`make_gif.py` waits for the brand fonts, takes every frame by seeking the animations, keeps the GIF under 5 MB and 250 frames, writes an MP4 twin and a still, and with `--check` a contact sheet (frames at 0, ¼, ½, ¾) plus a seam report. Open the contact sheet and the still, then check against `references/loops.md` ("Before you deliver"): the seam says "seamless", text never overlaps moving parts, labels and fonts are the brand's, the file is under 5 MB. Fix and re-render until it passes.

## 6. Deliver
The GIF (LinkedIn), the MP4 (backup, other platforms), one plain sentence of alt text, and a note only if needed (placeholders to fill, a scene choice to confirm). Then give the client's content-log line if it keeps one, or a `CLIENT-FACTS:` block in a headless run.

## Files
- `scripts/make_gif.py`: HTML scene to GIF + MP4 + loop check. Needs Python with `playwright` (and `python3 -m playwright install chromium`), `pillow`, and `ffmpeg`.
- `scripts/theme.py`: loads a theme, derives the missing colours, loads Google Fonts, Fontshare or local font files.
- `templates/`: the scenes and their example specs.
- `themes/`: the two made-up test brands.
- `references/theme.md`: the theme format and how to build one from `brand.md`.
- `references/concepts.md`: what makes these GIFs work, the scene library, ideas.
- `references/loops.md`: specs, loop maths, layering, file size, the pre-delivery checklist.
