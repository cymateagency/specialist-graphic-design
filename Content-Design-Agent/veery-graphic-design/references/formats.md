# Formats

Pick the format from the request. If someone just says "a poster" or "a post", it's the portrait poster. LinkedIn changes its specs from time to time; if a size looks wrong or the user mentions a crop problem, check LinkedIn's current guidance with a web search before re-rendering.

| Format | Size (px) | Template | Render flags | Delivered as | Caption |
|---|---|---|---|---|---|
| Portrait poster (default feed post) | 1080 × 1350 | Company: `poster-company-editorial.html`, `poster-product-flow.html`, `poster-photo-background.html`, `poster-company.html` (objects). Vickey: `poster-vickey-statement.html`, `poster-vickey-photo-print.html`, `poster-photo-background.html`, `poster-vickey.html`, `poster-vickey-real-object.html` | `--photo file.jpg` when it uses a photo | PNG | Full post caption |
| Animated post (GIF + MP4) | 1080 × 1350 design → GIF 720 × 900, MP4 1080 × 1350 | `gif-company.html`, `gif-vickey.html` | `scripts/make_gif.py … --ids r1,r2,…` | GIF + MP4 | Full post caption |
| Square post | 1080 × 1080 | adapt a poster template | `--width 1080 --height 1080` | PNG | Full post caption |
| Carousel (LinkedIn document post) | 1080 × 1350 per slide, 5–8 slides | `carousel-slide.html` | none | PDF + slide PNGs | Full post caption + PDF title |
| Profile banner (Vickey) | 1584 × 396 | `banner-vickey.html` | `--width 1584 --height 396` | PNG | None; give alt text only |
| Company page cover | 1128 × 191 | `banner-company.html` | `--width 1128 --height 191` | PNG | None; give alt text only |
| Single-image ad / link image | 1200 × 628 | `ad-landscape.html` | `--width 1200 --height 628` | PNG | Ad copy set (see below) |
| Square ad | 1080 × 1080 | adapt `ad-landscape.html` layout to square | `--width 1080 --height 1080` | PNG | Ad copy set |
| Vertical / story / event promo | 1080 × 1920 | `story-vertical.html` | `--width 1080 --height 1920` | PNG | Short caption (1–3 lines) |
| Event cover | 1600 × 900 | adapt `ad-landscape.html` | `--width 1600 --height 900` | PNG | Event description |

Any template with a photo slot takes `--photo` (and `--photo2`, `--photo3`); prepare outside photos with `scripts/prep_photo.py` first (the CreTech photos in `assets/photos/` are already cropped). Backgrounds go in as `{{BG_MOOD_n}}` / `{{BG_SPACE_n}}`. Pick the template from the chapter in `content-system.md`.

## Safe zones and format-specific rules

**Portrait and square posters**: use the fixed frame from `brand-and-design.md`. On square, cut the object zone, not the margins.

**Carousels**
- Slide 1 is the cover: object + hook headline, no body text. It must work alone in the feed.
- Middle slides: one point each, a small object or detail plus at most ~25 words. Number them ("02 / 06") top-right.
- Last slide: the takeaway, plus the CTA only if this post gets one.
- Company carousels use the editorial masthead (logo, rule, chapter label) with the counter under the label; product carousels follow the 5-slide structure in `content-system.md` (hook, problem, solution, how it works, outcome).
- A slide with a photo gets its photo beside it with the same name (`03.html` + `03.jpg`); `make_carousel.py` passes it in.
- Every slide keeps the same header, margins and background so the deck reads as one piece.
- The registry notes carousels were paused for Vickey's account (V20, V21 retired). Make one only when asked, and mention that in the delivery note so the team can confirm she wants them again.
- Build with `scripts/make_carousel.py` (renders every slide and joins them into a PDF).

**Profile banner (Vickey, 1584 × 396)**: her profile photo covers the bottom-left on desktop and the left-centre on mobile. Keep everything important in the right ~60% and vertically centred. One short line plus a small object or texture; no paragraphs.

**Company cover (1128 × 191)**: the Veery logo tile overlaps the left side. Keep text in the right half, one line, large enough to read on a phone (headline at least 34 px).

**Ads (1200 × 628 / 1080 × 1080)**: the image carries the idea; LinkedIn shows the headline and CTA button outside the image, so don't put a button in the design. Keep in-image text under ~12 words. Ads always use the company look.

**Vertical 1080 × 1920**: keep the top 220 px and bottom 300 px free of text (app overlays). Object in the middle, headline above it.

**Animated GIF (Ken's standing rules)**
- **Always a background**: a rotation background (`backgrounds.md`) or a real photo, never a flat fill. **The background stays still**; don't pan, zoom or drift it.
- **Clean motion that never feels stagnant**: give each animating element an id (`r1`, `r2`, …). They clear together, then enter one at a time (fade + 14 px rise, ease-out, about 0.4 s each, 0.5–0.75 s apart). Three to five moving pieces is the sweet spot.
- **Frame 1 is the finished design** and holds about 3 s, so the post reads even if LinkedIn shows a still.
- **Text only over calm areas** of the background; use the deep-green scrim (Vickey) or the cream veil plus an opaque card (company) as in the templates.
- **Specs**: LinkedIn allows 250 frames and about 36.15M total pixels (width × height × frames), so the GIF is 720 × 900 (4:5), under 1 MB with a still background. The MP4 (1080 × 1350, 30 fps) is the sharpest version; deliver both. Upload the GIF through LinkedIn's photo button so it stays animated; if it posts as a still, use the MP4.
- **Check before delivering**: view frame 1, a mid-entry frame and the last frame of the GIF; brand colours exact (lime label, green text), no colour shifts in the photo.
- At most one animated post per account per batch.

**Stage photos (896 px wide)**: fine as a print or in the editorial frame; slightly soft at full-bleed; too small for full-width banners or 1600 × 900 covers (inset there, or ask Ken for originals).

**Rotation backgrounds**: mood files are portrait and mostly 736 px wide (soft at full width; check at 100%). Office-space files are landscape: the wide ones (spaces 4, 10, 17) suit Vickey's banner, spaces of 1200 px or wider suit ads and event covers; on portrait posters use panel mode or a print. See `backgrounds.md`.

## Ad copy set
For ads, deliver instead of a normal caption:
- **Intro text**: under 150 characters so nothing is cut, hook first.
- **Headline**: under 70 characters.
- **Description** (optional): under 100 characters.
- **CTA button**: one of LinkedIn's standard buttons, e.g. Learn more, Sign up, Request demo.
- **Destination**: veeryoffices.com or veeryoffices.com/navigator for the free workplace recommendation.
Facts and quotes follow the same rules as posts: approved list only.
