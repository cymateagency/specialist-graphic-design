# Quality checklist

View every rendered PNG (every slide, for carousels) and fix anything that fails before the user sees it. Past rounds were rejected for looking "sloppy", "AI-made" or "robotic", usually because of exactly these issues.

## Brand story (check first)
- [ ] The post has a chapter (`content-system.md`) and its label sits in the standard place.
- [ ] You can say in one line how it moves the Veery story forward; it isn't a standalone design exercise.
- [ ] It feels like a premium hospitality and technology company, not a creative studio: generous space, one hero, few words, nothing cute for its own sake.
- [ ] Account feel is right: Vickey's is opinionated and editorial (bold sans, one clear opinion); the company page is polished and product-led (serif, explains what Veery does).
- [ ] The batch mix holds: paper objects in at most 1 in 3 posts, no two posts in a row in the same mode, at least one product-led company post.
- [ ] No decorative frame lines or full-poster grids.

## Layout
- [ ] Nothing runs off the canvas or out of its object; render.py printed no WARN lines (or each one was checked and is intentional).
- [ ] Header, object zone and headline sit where the template puts them.
- [ ] Headline is 3 lines or fewer, with no single orphan word on the last line.
- [ ] Object centred with breathing room; no big dead zones, no crowding.
- [ ] Format safe zones respected (`formats.md`): banner text clear of the profile photo / logo tile, story text clear of the top 220 px and bottom 300 px, no buttons drawn into ads.

## Photos, backgrounds and product visuals
- [ ] Photos are real, a supplied rotation background, or generated (atmosphere only, flagged); nothing pulled from the web on our own.
- [ ] Nobody's face or body was altered; only crop and light grading. Watermarks cropped, not painted out.
- [ ] Text sits on the calmest area; any scrim is at the edge, never over a face; no text over leaves, branches or people.
- [ ] Photo is sharp at the size used (under 1080 px wide only as an inset, print or in the editorial frame).
- [ ] No pink or lime design elements next to the pink CreTech backdrop.
- [ ] Background rotation respected (least recently used, once per account per two-week plan); ledger line written; rights flagged for mood backgrounds on the company page or in ads.
- [ ] Office-space photos not named as a client office without confirmation; no recognisable faces other than Vickey's.
- [ ] Product cards are simplified and generic, show only real capabilities, no Slack logo or copied app UI, sample names and entries flagged.

## Animated GIF
- [ ] Has a background, and the background does not move.
- [ ] Elements enter one at a time with smooth easing; nothing jumps, flickers or sits frozen for long apart from the opening hold.
- [ ] Frame 1 is the complete design.
- [ ] Viewed frame 1, a mid-entry frame and the last frame: colours exact, no banding or colour patches, text crisp.
- [ ] Within LinkedIn's limits (make_gif.py prints frames and pixels; no WARN); MP4 delivered alongside.

## Carousels
- [ ] Cover works on its own in the feed (object + hook, no body text).
- [ ] Same header, margins, background and counter on every slide; counter numbers are right.
- [ ] One point per slide, at most ~25 words of body text.
- [ ] The PDF opens with the slides in order.

## Object realism
- [ ] Proportions match the real object; recognisable at thumbnail size.
- [ ] Labels sit exactly at the points they name.
- [ ] Hand-drawn circles go around text, never through it; arrows point at their target.
- [ ] Stamps, highlights and dauber circles sit behind words; every word is readable.
- [ ] No leftover placeholder shapes, grey ellipses, "smudges" or empty boxes.
- [ ] Textures subtle (grain, cork, wood), not polka dots or stripes.
- [ ] Shadows soft and consistent; no hard black drop shadows.

## Text and brand
- [ ] Fonts loaded (no browser default serif or sans showing).
- [ ] Readable contrast: light on dark, dark on light; no lime text on cream.
- [ ] Logo on company graphics, avatar/name on Vickey graphics, not both styles mixed. Ads always use the company look.
- [ ] No emoji in the design.
- [ ] Spelling checked, curly quotes and apostrophes ( ’ “ ” ), no double spaces.

## Content
- [ ] Not a duplicate of an object or idea in the registry for that account.
- [ ] Every number comes from the approved facts list (in the image and the copy). Demo numbers ("< 1 hour", "8,500 sqft", "zero overhead") are not approved.
- [ ] Quotes are word-for-word and attributed correctly.
- [ ] Illustrative names or details flagged for Vickey in the delivery note.
- [ ] Copy matches the format: full caption for posts and carousels, ad copy set for ads, short caption for vertical, alt text only for banners.
