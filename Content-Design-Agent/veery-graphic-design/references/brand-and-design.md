# Brand and design

The brand target (Vickey, Nov 2026): **a premium hospitality and technology company defining a new category**, not a creative studio talking about office management. Keep the visual DNA (deep green, warm cream, editorial type, paper objects, handwritten notes, subtle humour) and make the system more **editorial, architectural and hospitality-led**: more space, fewer words, stronger type, real imagery, one consistent frame. Read `content-system.md` for chapters, `imagery.md` for photos and `backgrounds.md` for the rotation backgrounds.

## Format
Sizes and safe zones for every format live in `references/formats.md`. The brand rules below apply to all of them.
- One idea per graphic, carried by one hero: an object, a photo, a product visual or the headline itself. A carousel is one idea told across slides, not several ideas stitched together.
- No decorative frame lines or full-poster grids. Ken found thin frame and grid lines "taking over the designs"; hairlines belong only in the masthead, the sign-off rule and inside product cards.

## Colours
| Role | Hex |
|---|---|
| Deep green (primary dark) | `#1D2A25` |
| Darker green (deep backgrounds) | `#141C18` |
| Cream (primary light) | `#F2EFE4` (paper variant `#F6F2EA`, `#EFEAE0`) |
| Lime accent | `#CEEA86` |
| Brown accent (eyebrows, italics on cream) | `#724C1A` |
| Muted sage text on dark | `#A9B5AE` |
| Body grey on cream | `#3E4440` / `#5E625C` |
| Sage (supporting tint: pills, diagram fills, result strips) | `#B7C3A6` (light `#E4EDCF`) |
| Sand (supporting surface: cards, photo mats) | `#E6D8C8` |
| Ink for Vickey's sans headlines on cream | `#1A1F1C` |

Vickey's demo palette (primary `#244E3C`, bronze `#B58D69`) is close to ours; keep our deep green `#1D2A25` and brown `#724C1A` so new posts match the logo and everything already made. Sage and sand are the only additions, used as quiet tints, never as headline colours.

Use one accent per poster. Lime goes on dark backgrounds or as a fill; never lime text on cream.

## Type
- **Company page headlines: PT Serif**, editorial scale (70 to 84 px on posters), tight leading (~1.02), one *italic* accent phrase in deep green (lime on dark). Brown is for labels, not headlines.
- **Vickey's headlines: Inter 700**, 84 to 108 px, letter-spacing about -2 px, line-height ~1.03; supporting line Inter 500 in muted grey. Sharp, simple, straightforward, like her audience. Her paper-object posters keep the PT Serif headline style.
- **Inter** for small text, labels, eyebrows (600 weight, letter-spaced caps, 4 to 4.5 px tracking).
- **Word budget**: headline 12 words max; one supporting line of 20 words max; nothing else on single posts except the label, logo or sign-off.
- Handwriting, chosen by tool: **Nanum Pen Script** (ballpoint/pencil), **Permanent Marker** (whiteboard/Sharpie), **Caveat** (notes, cards), **Special Elite** (typewriter, fortune slips), **IBM Plex Mono** (receipts).

## The two account looks

### Veery company page ("we"): polished and product-led
- **Masthead** on every new company post: Veery wordmark left (`{{LOGO_GREEN}}` on cream, `{{LOGO}}` lime on deep green), a hairline rule, the chapter label right in brown caps (lime on dark). This one line is what makes the page read as one publication.
- Headline top-left in the editorial serif with an italic accent phrase, a short dek under it, then the hero (photo, product visual or object) in the lower half, aligned to the margins.
- Footer: `VEERYOFFICES.COM` left, `WORKPLACE OPERATIONS, HANDLED` right (optional).
- Templates: `poster-company-editorial.html` (photo or object hero), `poster-product-flow.html` (how Veery works), `poster-photo-background.html` (rotation background), `poster-company.html` (paper-object Insight posts; the older eyebrow + pill frame is still fine for these).

### Vickey Li's profile ("I"): opinionated and editorial
- Sub-styles:
  - **Statement posters** (the default for Founder POV): chapter label top-left, bold sans headline, one supporting line, avatar sign-off bottom-left above a hairline. On cream, deep green, or full-bleed over her real photo. Template `poster-vickey-statement.html`.
  - **Photo posters**: a CreTech stage photo as a taped print (`poster-vickey-photo-print.html`) or full-bleed (statement template, photo mode).
  - **Headline posters**: object in the middle, two-line serif headline at the bottom, avatar header (template `poster-vickey.html`).
  - **Real-object posters**: the object fills the frame on a textured surface (wood, cork, wall), with only a small avatar sign-off bottom-left. Use these for napkins, whiteboards, boards and pages (template `poster-vickey-real-object.html`).
- Warmer paper tones and handwriting belong to the object posters; statement posters stay clean.
- Use the chapter label as the header label (`FOUNDER POV`, `INSIGHT`, `THE BUILD`, `BEHIND THE SCENES`) instead of ad-hoc labels, so her feed reads as one series too.

## Fixed frame (portrait posters; scale the same proportions for other formats)
- Editorial and statement templates: padding 72–80 px top, 88 px sides, 64–72 px bottom; masthead 40 px; headline starts about 72 px below the masthead.
- Padding 72–80 px top, 88 px sides, 72–80 px bottom.
- Header row 64 px tall.
- Headline: PT Serif 56–64 px, line-height ~1.08, max 3 lines total.
- Object zone: the space between, object centred, never touching the margins.

## Object craft (what makes it look real, not AI)
- Real proportions: a sticky note is square, a receipt is narrow and tall, a whiteboard has a frame and tray.
- Shadows: two layers, a tight contact shadow plus a soft long one (`0 2px 3px rgba(0,0,0,.2), 0 30px 60px rgba(0,0,0,.3)`).
- Natural tilt of 1–5°; never 0° everywhere and never wild.
- Texture: SVG `feTurbulence` grain at low opacity on surfaces and paper.
- Small real details: tape strips, pins with a highlight, fold lines, a pen lying nearby, a coffee ring.
- Handwriting matches the tool and stays inside the object.
- Put hand-drawn shapes (circles, arrows) in SVG with `text-anchor` labels so they line up with the text they point at.

## Rotation backgrounds and stage photos
Follow `backgrounds.md` and `imagery.md`: text only on calm areas, deep-green headline on mid-beige walls (brown italic only on very light cream walls), a deep-green panel or scrim for busy photos, no edits beyond crop and light grading, frame the yellow-and-pink stage photos in cream, no lime or pink elements beside the pink backdrop.

## What "premium" means here
- Space is the luxury. If the poster feels full, cut words before shrinking type.
- One hero, aligned to the grid. Photos sit on the margins with a 6 px radius (editorial) or go full-bleed (Vickey photo mode); never floating at random sizes.
- Quiet confidence: no exclamation marks, no badges or starbursts, no more than one accent colour.
- Test it against the reference set Vickey is reaching for: would it sit comfortably next to a boutique hotel group's or a well-designed software company's LinkedIn post?

## Avoid
- Emoji, gradient washes, glowing blobs, left-border "cards", stock icons and icon packs (simple drawn line icons are fine inside product visuals; see `imagery.md`).
- Stock or web-searched photos pulled in on our own, AI images of people presented as real, invented client logos.
- Text over busy areas; stamps or highlights covering words (put them *behind* the text).
- Placeholder grey boxes, smudge ellipses, floating elements that belong to nothing.
- Fake status bars or real app UIs copied exactly. A generic Notes-style page is fine.
- Real people's names or faces other than Vickey's. Illustrative first names are allowed but must be flagged for Vickey.
