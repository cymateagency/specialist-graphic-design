# Cymate: approved examples and assets

One line per file or link: what it is, who approved it and when, where it is used.

Small files only (images and PDFs of a few MB at most). Link big media (video, raw footage, design source files) instead of committing it.

## Inspiration board
`inspiration.md` (in this folder) describes each image, the touch to borrow and the matching template. The team picked images 01 to 07 as the direction for Cymate's look in November 2026. They are other brands' posts: borrow the touch, never copy them. Image 08 is Cymate's own LinkedIn banner. Templates are in `.claude/skills/cymate-graphic-design/templates/`.
- `inspiration/01-glass-steps-orange-light.jpg`: numbered frosted-glass cards over warm orange light (`poster-glass-steps.html`)
- `inspiration/02-spec-callouts-product-sheet.jpg`: one object treated like a product launch, with callouts and a spec table (`poster-spec.html`)
- `inspiration/03-object-pun-keycap.jpg`: huge black type on off-white, finished by one orange object (`poster-object-pun.html`)
- `inspiration/04-big-type-3d-props-pills.jpg`: a stacked verb list in giant type with tilted pills and floating props (built from parts)
- `inspiration/05-object-hero-calculator.jpg`: a setup line on top and a big object cropped at the bottom with the punchline on its screen (`poster-object-pun.html` variant)
- `inspiration/06-floating-glass-pills-phone.jpg`: a phone with frosted glass pills floating around it (`poster-ui.html` plus glass pills)
- `inspiration/07-sketch-over-photo.jpg`: hand-drawn line art over a real photo (`--bg` photo plus SVG line art)
- `inspiration/08-official-linkedin-banner-champions.jpg`: Cymate's own LinkedIn banner, the official "Champions" look (`champions/gen_champions_banner.py` and `champions/gen_champions_variants.py`)

## Logo files
The official logo set (wordmark, stacked logo, mascot, monograms; PNG + SVG) stays in the skill folder so the render script can embed it: `.claude/skills/cymate-graphic-design/assets/brand/`. `clients/cymate/brand.md` says which file goes where. The IGNITE Season 2 logo is there too (`ignite-season-2.png`, from cymate.io/ignite); `clients/cymate/ignite.md` says how to use it.

## Character GIFs
Short looping LinkedIn GIFs where the mascot is the star of a little story. The mascot is only ever a head, framed by a car, booth or cab window so the rest is naturally hidden; never draw it a body or arms (Wesley, 2026-12-08). The story: it does something, something goes wrong or right, and there is a payoff. This is the style to follow for GIFs. Wesley approved it on 2026-12-08 after G09 ("It tells a story. It's like an animation... We should do more of that"). Each GIF has an MP4 twin for Instagram, kept out of the repo because it is video. The content log (`content-log.md`) has the full beat list for each one.
- `gifs/G09-five-percent-autopilot.gif`: light. The mascot cruises on autopilot past list, sequence and sending machines, then has to take the wheel at "the offer" fork. Approved by Wesley 2026-12-08 as the model.
- `gifs/G10-who-cares-if-ai-made-it.gif`: dark. From G09's convertible at a drive-in, the mascot watches "made with AI" clips, laughs, gets hooked and honks to book a call, and "Made by AI?" gets struck out.
- `gifs/G11-more-emails-same-list.gif`: light. "More emails from the same list?" From a booth window the mascot scans contact cards; only the ones missing an email get flipped into an ENRICH machine, and a receipt prints "NEW EMAILS +1".
- `gifs/G12-did-your-email-land.gif`: dark. A sparkly AI-polished email lands in spam through a leaky pipe; the mascot, in the cab of a little repair truck, puts on a hard hat and the truck's crane fixes the SPF, DKIM and DMARC joints, then plain emails reach the inbox and get a reply.
