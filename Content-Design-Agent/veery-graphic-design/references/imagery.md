# Imagery: photos, backgrounds, generated images and product visuals

Vickey asked for "authentic workplace imagery" alongside the paper objects. Earlier rounds were rejected for looking "AI-made", so authenticity is the rule here.

## Where photos come from (in order of preference)
1. **Real photos from Vickey or the Veery team**: client offices (with permission), Veery team at work, events. Ask Ken for them when a chapter needs one.
2. **The three CreTech New York stage photos** (bundled, rules below).
3. **The rotation backgrounds Ken supplied** (`assets/backgrounds/`, rules in `backgrounds.md`): 25 office-space photos from Vickey's Drive and 10 mood interiors.
4. **Generated images supplied by Ken or Vickey** (GPT or similar). Allowed only under the generated-image rules below.
5. **No photo**: choose editorial type, a paper object or a product visual instead. A strong type poster beats a weak photo.

This skill can't make photos and never pulls web image search results or stock photos into graphics on its own (copyright, and they look generic). Images Ken supplies are fine, with their rights flagged when unclear.

## Generated and inspiration images
- **Demos and internal mockups**: fine. Label them "demo imagery" in the delivery note.
- **For posting, only atmosphere and detail**: an empty lounge, morning light on a desk, a stocked shelf, a coffee cup. Never a person shown as a Veery team member, client or employee, never a client's space or logo, never anything captioned "real example".
- **Pass the realism check** before using: hands, faces, text and signage, straight lines (shelves, windows), reflections and plants. Any warping, garbled lettering or too-perfect symmetry is a fail.
- **Flag them** in the delivery note so Vickey decides whether they go live. Several mood backgrounds look generated or come from inspiration boards: confirm rights before company-page or ad use.

## Real photo rules
- **Crop and light grading only.** Use `scripts/prep_photo.py`. No retouching, reshaping, face edits, AI expansion, generative fill, blur, clone or paint-out on any person.
- **Text sits on the calmest area**, with a deep-green scrim at that edge only. Never a wash over a face.
- **Colour harmony**: frame bright or clashing photos with cream space (the editorial layout does this), calm loud colours with `--sat 0.88–0.95`, warm slightly with `--warm 0.02–0.04`. Keep lime and pink design elements away from pink backdrops.
- **Resolution**: under 1080 px wide is fine in the editorial layout or as an inset, soft at full-bleed, too small for 1584 × 396 banners or 1600 × 900 covers (use an inset, or ask Ken for the original file).
- **Credit and watermarks**: crop watermarks out, never paint them out. Mention the event or photographer in the caption when relevant.

## The CreTech stage photos (Vickey speaking at CreTech New York, Innovation Stage)
Watermark-free crops (bottom 10% trimmed, 896 × 1210) are bundled in `assets/photos/`; pass one with `--photo`. The `*-original.jpg` files are the untouched sources, never shipped.

| Photo | File | Best for |
|---|---|---|
| 1. Side profile, yellow blazer, bokeh ceiling lights; empty upper half | `assets/photos/cretech-1-profile.jpg` | Vickey full-bleed Founder POV, text at the top (`class="photo top"`) |
| 2. Wide from the audience, stage and crowd | `assets/photos/cretech-2-wide.jpg` | Company speaker card (C16), event recap, carousel cover |
| 3. Facing camera, pink backdrop | `assets/photos/cretech-3-speaking.jpg` | Quote card with the quote beside her, banner inset |

- The "CRETECH NEW YORK / Innovation Stage" lettering on the backdrop is part of the scene and stays.
- Never invent the talk title, content, audience size or reactions unless Ken or Vickey gives them: use `[talk title]`, `[key point from the talk]`, `[event date]` and flag them. (The confirmed talk: "Beyond the Office Lease: AI, Adaptability and the New Economics of the Workplace", Innovation Stage, Day 1, Tuesday, October 20, 2026; see C35.)
- Each photo at most once per account per two-week plan.
- They can also be shown as a printed photo object (`templates/poster-vickey-photo-print.html`: a taped print with a cream border) when the post is an Insight or Behind the Scenes piece rather than a photo post.

## Product visuals (VeeryOS, Office Memory, the request flow)
- **Simplified and generic.** Calm cards with labels and short values, like `poster-product-flow.html`. Never a pixel copy of Slack, VeeryOS or any real app; no Slack logo (write "# office" in plain type).
- **Only real capabilities**, as described in `voice-and-facts.md` ("How Veery works"). If a screen needs a feature you're not sure exists, leave it out.
- **Real screenshots win.** If Ken or Vickey supplies VeeryOS screenshots, place them in a simple laptop or window frame instead of drawing a UI.
- **Sample data stays plausible and anonymous**: first names only (flagged as illustrative), generic items ("whole bean, medium roast"), no real brands unless they're Veery's actual vendors and Vickey approves.
- **Icons**: simple line icons drawn in SVG with one stroke weight (about 1.75 to 2 px), deep green, only inside product visuals and result strips. No icon packs, no emoji.
