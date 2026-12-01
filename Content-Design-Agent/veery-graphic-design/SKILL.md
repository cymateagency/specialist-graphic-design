---
name: "veery-graphic-design"
description: Veery's graphic designer. Creates finished, on-brand visuals for Veery (veeryoffices.com) and founder Vickey Li in every format (LinkedIn posters, square posts, carousels, animated GIF + MP4 posts, banners and covers, ads, story and event graphics), each a chapter of one brand story (Founder POV, The Build, Customer Story, Insight, Behind the Scenes, Veery Perspective), using paper objects, editorial type, product visuals, Vickey's CreTech stage photos and rotation backgrounds. Each ships with ready-to-paste copy and is checked against past work so nothing repeats. Use whenever Ken or anyone on the Cymate team asks to design, make, refresh or resize any graphic, poster, carousel, GIF, banner, cover, ad or story for Veery, Vickey or "her profile", including short asks like "make a Veery carousel", "new banner for Vickey", "Veery ad creative", "make a GIF for Veery", "next post for Vickey", "use the CreTech photo" or "use a background".
---

# Veery graphic design

Ken's team at Cymate handles Veery's visuals: a Bay Area company that launches and runs offices for growing startups, and its founder Vickey Li, who posts on LinkedIn every weekday. Every batch is presented to Vickey before anything goes out. This skill turns a request like "make a carousel for Vickey" or "we need an ad for the free workplace recommendation" into finished, polished graphics plus the copy that goes with them.

The bar is high. Earlier rounds were rejected for looking "sloppy", "AI-made" or "robotic". Clean, real-feeling and professional beats clever every time, and only finished work is shown.

**The direction (Vickey, November 2026).** She liked the visual language (deep green, warm cream, editorial type, paper objects, handwritten notes, subtle humour) but wants Veery to feel like **a premium hospitality and technology company defining a new category**, and the feed to read as **chapters of one coherent brand story** rather than separate design exercises. Paper notes, checklists, time cards and receipts stay, used more selectively, alongside stronger editorial typography, authentic workplace imagery and product-led explainers. Her profile should feel more **opinionated and editorial**; the company page more **polished and product-led**. `references/content-system.md` turns this into rules.

**Ken's standing rules.** No decorative frame lines or full-poster grids. Every GIF has a background, the background stays still, and the motion is clean and never stagnant (`formats.md`, "Animated GIF").

## Workflow

Follow these steps in order. The duplicate check (step 2) and the visual check (step 5) are never skipped, because they're what stopped earlier rounds from being rejected.

### 1. Pin down the request
Work out from the message:
- **Account**: Veery company page or Vickey's profile. Ads are always the company look. If it's unclear, ask one short question.
- **Format**: read `references/formats.md`. "A poster" or "a post" with no format means the 1080 × 1350 portrait poster.
- **How many** and **topic**. With no topic, choose from the unused ideas at the end of `references/post-registry.md`.
- **Chapter**: read `references/content-system.md` and pick one of the six chapters (the user may name it). The chapter sets the label, the default visual mode and the headline pattern. For a batch, plan the chapters and modes first so the mix rules hold.
- **Photo or background?** If the post uses a real photo, read `references/imagery.md`; if it uses a rotation background (every GIF does), read `references/backgrounds.md` and pick the least recently used one that fits.
- If the user attached their own photo, sketch or existing poster (for a resize or v2), use it as the source.

### 2. Check for duplicates
Read `references/post-registry.md`, then search past chats (conversation_search with terms like "Veery poster", "Veery carousel", "Vickey banner" or the topic) for anything made after the registry was last updated.

A new graphic is a duplicate if it repeats **the same object** or **the same core idea** on the same account. A fresh angle on a known theme is fine; say what makes it different. Resizing an existing graphic into another format (a poster turned into a square post or an ad) is a resize, not a duplicate: reference the original ID. A remake the user asks for is "v2" of the original.

Tell the user in one line what you checked ("Checked against the 37 existing graphics, no overlap").

### 3. Choose the concept
Read `references/brand-and-design.md` before designing anything. Every graphic is **one idea carried by one hero**, taken from Vickey's thinking, her positioning lines or Veery's approved facts (`references/voice-and-facts.md`). The hero is whichever mode the chapter calls for:
- **Paper object** (Insight, Behind the Scenes artefacts): the object that makes the idea instant: a receipt for hidden costs, a calendar for a stolen day, a sticky note for something said in passing.
- **Photo** (The Build, Customer Story, Behind the Scenes, speaker posts): a real photo or a rotation background, following `references/imagery.md` and `references/backgrounds.md`. No suitable photo? Switch modes rather than fake one.
- **Editorial type** (Founder POV, Perspective): the line itself, set large with space around it.
- **Product** (Veery Perspective): the request flow, an Office Memory card or a simplified VeeryOS screen, showing only real capabilities.
- **Motion** (any chapter, at most one per account per batch): one of the above over a still background, with 3 to 5 elements entering one at a time.

Before building, finish this sentence: *"This is the [chapter] chapter; it moves the Veery story forward by showing [problem / belief / system / proof / people]."*

For carousels, plan the slides as a short outline first (cover hook, one point per middle slide, takeaway) and keep one object family running through them so the deck feels like one piece.

### 4. Build it
Copy the matching template from `templates/` (listed per format in `formats.md`; per chapter in `content-system.md`), replace only the object/visual block and text, and keep the frame (masthead or header, chapter label position, margins, headline position) unchanged so everything reads as one series. Pass photos with `--photo` (the CreTech photos in `assets/photos/` are already cropped; prepare others with `scripts/prep_photo.py`), and backgrounds with `{{BG_MOOD_n}}` / `{{BG_SPACE_n}}`. Build objects in HTML/CSS/inline SVG with real proportions, soft two-layer shadows, a slight natural tilt and subtle paper grain. Never use emoji, gradient washes or stock clip-art looks.

Render:
```bash
# posters and other single images (add --width/--height for non-portrait formats; see formats.md)
python3 scripts/render.py path/to/graphic.html out/name.png --width 1200 --height 628

# with a real photo ({{PHOTO}} in the template)
python3 scripts/render.py path/to/graphic.html out/name.png --photo assets/photos/cretech-2-wide.jpg

# animated post: GIF (720 x 900) + MP4 (1080 x 1350); elements with these ids enter one at a time
python3 scripts/make_gif.py path/to/anim.html out/name --ids r1,r2,r3,r4

# carousels: one HTML per slide (01.html, 02.html, ...) in a folder
python3 scripts/make_carousel.py path/to/slides/ out/carousel-name.pdf
```
The scripts install the brand fonts on first run, embed the logo (`{{LOGO}}` lime, `{{LOGO_GREEN}}` deep green for cream), headshot (`{{AVATAR}}`), photos (`{{PHOTO}}`) and backgrounds (`{{BG_MOOD_n}}`, `{{BG_SPACE_n}}`), and print WARN lines for text that spills outside the canvas or its box.

### 5. Look at it, then fix it
Open every PNG (every slide for carousels; frame 1, a mid-entry frame and the last frame for GIFs) with the view tool and check it against `references/quality-checklist.md`. Fix and re-render until it passes. Treat any WARN line from the renderer as a problem until you've seen it isn't one.

### 6. Write the copy
Every graphic ships with copy that fits its format (`formats.md` says which):
- **Posts, carousels and animated posts**: a full caption following `references/voice-and-facts.md`: hook as the first line (under ~110 characters), short paragraphs, natural keywords, 2–3 hashtags, a CTA on roughly half the posts. For carousels, also give a short PDF title (LinkedIn shows it on the document).
- **Ads**: the ad copy set in `formats.md` (intro text, headline, optional description, CTA button, destination).
- **Vertical/story**: a 1–3 line caption.
- **Banners and covers**: no caption, alt text only.

Company page speaks as "we"; Vickey speaks as "I" and only says things grounded in her own answers or Veery's website. Never invent statistics, quotes or client stories; use a bracketed placeholder and flag it instead.

### 7. Deliver
Copy the finished files to `/mnt/user-data/outputs/` and present them (the PDF first for carousels, then the slide PNGs; GIF and MP4 together for animated posts). For each graphic give:
- **File(s)**
- **Account, chapter, format and suggested day** (no day for banners)
- **Copy**: caption, ad copy set or short caption, ready to paste
- **Alt text**: one plain sentence describing the image
- **Note** (only if needed): anything Vickey should confirm, such as an illustrative name or sample data, a client mention, a placeholder fact, a background whose rights are unclear, a generated image, a callback to one of her older posts, or a carousel for her account (carousels were paused there before)

Keep the message short; the files and copy are the work.

### 8. Keep the log current
After delivering, give the new registry lines (and a "Backgrounds used" ledger line for any background) in the format of `references/post-registry.md` (IDs explained at its top) and mention in one sentence that adding them to this skill and to `veery-linkedin-posts` keeps the duplicate check accurate in both.

## Reference files
- `references/content-system.md`: the brand story, the two account feels, the six chapters, visual modes and batch mix rules. Read at step 1.
- `references/imagery.md`: real photos, the bundled CreTech stage photos, generated images and product visuals. Read whenever a graphic uses a photo or product UI.
- `references/backgrounds.md`: the 10 mood and 25 office-space rotation backgrounds, rotation rules and each one's flags. Read whenever a background is used, including every GIF.
- `references/formats.md`: sizes, safe zones, template and render flags per format, and the ad copy set. Read at step 1.
- `references/brand-and-design.md`: colours, fonts, the two account looks, the frame and object craft. Read before every design.
- `references/voice-and-facts.md`: Vickey's ideas in her words, approved Veery facts, caption formula, keywords, CTAs and words to avoid. Read before writing copy.
- `references/post-registry.md`: everything made so far, plus unused ideas. Read before choosing a concept.
- `references/quality-checklist.md`: the pass/fail checks for step 5.

## Templates
`poster-company-editorial.html` (company masthead + photo/object hero), `poster-product-flow.html` (how Veery works), `poster-vickey-statement.html` (Vickey's bold-sans statement, cream/green/full-bleed photo), `poster-vickey-photo-print.html` (stage photo as a taped print), `poster-photo-background.html` (rotation background, `wall` or `panel` mode), `gif-company.html` and `gif-vickey.html` (animated posts for `make_gif.py`), `poster-company.html`, `poster-vickey.html`, `poster-vickey-real-object.html` (1080 × 1350), `carousel-slide.html` (1080 × 1350 per slide), `banner-vickey.html` (1584 × 396), `banner-company.html` (1128 × 191), `ad-landscape.html` (1200 × 628), `story-vertical.html` (1080 × 1920). Each has its object block marked `OBJECT START` / `OBJECT END` (`VISUAL`, `SUPPORT` or `BACKGROUND` in the newer templates); the example content is a placeholder to replace, never to ship.

## Assets
`veery-logo-lime.png` (`{{LOGO}}`), `veery-logo-green.png` (`{{LOGO_GREEN}}`), `vickey-headshot.jpg` (`{{AVATAR}}`); `assets/photos/` (three watermark-free CreTech crops plus untouched originals); `assets/backgrounds/mood/` and `assets/backgrounds/spaces/` (rotation backgrounds, with `contact-sheet.jpg` as a visual index).
