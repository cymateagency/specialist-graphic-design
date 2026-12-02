# Rotation backgrounds

Two sets of photo backgrounds sit alongside the illustrated object posters. They add variety to the feed. They don't replace the series look.

- **Mood** (`assets/backgrounds/mood/`, tokens `{{BG_MOOD_1}}` to `{{BG_MOOD_10}}`): quiet interiors with warm window light, a calm wall and one object. They are portrait. Text sits directly on the wall.
- **Spaces** (`assets/backgrounds/spaces/`, tokens `{{BG_SPACE_1}}` to `{{BG_SPACE_25}}`): real office and coworking interiors from Vickey's shared Drive folder. They are landscape and busy, so text goes on a deep-green panel. They also work as prints, ads and banners.

Visual index: `assets/backgrounds/contact-sheet.jpg` shows every background with its token. View it before choosing.

Template: `templates/poster-photo-background.html`. Use the `wall` mode for mood backgrounds and `panel` mode for spaces. It works at 1080 × 1350, 1080 × 1080 and 1080 × 1920.

## In animated posts (GIF + MP4)
Every GIF has a background: a rotation background or a real photo. **The background stays still** (Ken: a moving background isn't necessary); only the text, cards or lines animate. See `formats.md`, "Animated GIF". Used so far: mood 02 (C48, company) and mood 07 (V44, Vickey).

## Rotation rules
1. **Least recently used first.** Check the "Backgrounds used" ledger in `post-registry.md` and pick the fitting background that has gone longest without use (or has never been used).
2. **Once per account per two-week plan.** A background is used at most once on each account in each two-week plan, and never on both accounts on the same day.
3. **Keep the series core.** By default, use at most 2 photo-background posts per account per week. The illustrated one-object posters stay the main look unless Ken asks for more.
4. **One idea still rules.** The background's object (vase, clock, chair, desk) should suit the idea, e.g. a clock for time lost, an empty chair for belonging, a desk for the EA's day. Don't run a background idea that repeats a registry idea on the same account.
5. **Log it.** Every background post gets a registry line with the background named in the Object column ("Mood 06 clock wall, wall mode"), plus a line in the ledger.

## Shared rules
- No retouching, generative fill or AI expansion. Crop, `object-position` and light grading are the only changes allowed (`filter: saturate(.92) sepia(.04)` at most).
- Text sits only over calm, even areas. If the calm area isn't big enough, switch to panel mode or use the photo as a taped print (as in `poster-vickey-photo-print.html`). Never put text over leaves, people or busy detail.
- On mood walls, both headline lines are deep green `#1D2A25`. Brown `#724C1A` italic is allowed only on very light cream walls (mood 03, 04, 07). On panels, use cream text with a lime italic line.
- Company posts keep the logo pill and Vickey posts keep the avatar header, as in the other templates.
- **Sharpness:** most mood files are 736 px wide, so they are soft at full width 1080. Check the render at 100% in step 5. If it looks soft, use a print or inset instead.
- **Rights and the "AI-made" risk:** the mood set looks like collected inspiration images, and several look AI-generated. Before a mood background goes on the company page or into an ad, confirm with Ken that Veery has the rights to it. Earlier rounds were rejected for looking AI-made, so flag any post that leans on one of these in the delivery note.

## Mood catalogue
| # | Token | Size | Scene | Calm text area | Notes |
|---|---|---|---|---|---|
| 1 | `{{BG_MOOD_1}}` | 736 × 1349 | Bouclé armchair, oak side table with mug, black floor lamp, low golden light | Upper wall, above the chair | Belonging, workplace experience, "a seat that's yours" |
| 2 | `{{BG_MOOD_2}}` | 1199 × 1807 | Curly branch in a round stone vase on a fluted oak table, beige walls | Top third (position `50% 100%`) | Sharpest of the set. Mid-beige wall, so green text only |
| 3 | `{{BG_MOOD_3}}` | 736 × 1308 | Olive branch in a stone vase (left), window and leaf shadow on a cream wall | Top band and right side | Light cream, so brown italic is OK. Keep text off the branches |
| 4 | `{{BG_MOOD_4}}` | 858 × 1536 | Eucalyptus leaves at the left edge, soft window light on a blush wall | Almost the whole frame | Best for longer headlines. Light, so brown italic is OK |
| 5 | `{{BG_MOOD_5}}` | 736 × 1308 | Autumn leaves, pumpkins, candle, rust knit throw | Upper-right wall | **Seasonal (Sep to Nov only).** Rust tones fight the palette, so use sparingly |
| 6 | `{{BG_MOOD_6}}` | 941 × 1672 | Half a minimalist clock (left), window and leaf shadow (right) | Right half | Time ideas (the fridge moment, 15 minutes becomes an hour). Check against C01, C05 and C06 |
| 7 | `{{BG_MOOD_7}}` | 736 × 1349 | Window and plant shadow on a wall, woven rug, wood bench | Upper wall above the shadow | Light, so brown italic is OK |
| 8 | `{{BG_MOOD_8}}` | 736 × 1104 | Desk with laptop, coffee, open notebook, potted plant | Top-right wall | Shortest file: little room to shift the crop, and soft at full width. EA and desk ideas. No app UI visible |
| 9 | `{{BG_MOOD_9}}` | 736 × 1307 | Golden-hour wall clock, edge of a TV, plant | Light bands on the left wall | Amber wall with dark shadows. Use panel mode or test contrast carefully |
| 10 | `{{BG_MOOD_10}}` | 941 × 1672 | Golden window light, branch shadows, framed print, stoneware mug, dried flowers | Little calm area | Busy, so use panel mode or a print. Keep the third-party framed artwork small or cropped out |

## Spaces catalogue
Source: Vickey's shared Drive folder (owner v@veeryoffices.com): Veery's own project images, including OnePiece Work spaces (space 22 shows that logo) and some renders. **Never caption one as a named client office or "a space we designed" until Ken or Vickey confirms which space it is.** Use a `[space / client name]` placeholder and flag it.

| # | Token | Size | Scene | Best use | Flags |
|---|---|---|---|---|---|
| 1 | `{{BG_SPACE_1}}` | 800 × 532 | Dark coworking floor with long wood tables and glass partitions | Print or inset | Low-res |
| 2 | `{{BG_SPACE_2}}` | 1376 × 1079 | Long wood bench table with planters and green rods | Ad, print | |
| 3 | `{{BG_SPACE_3}}` | 1440 × 1080 | Bar built from a VW bus under hanging plants | Ad, print, a "memorable spaces" idea | |
| 4 | `{{BG_SPACE_4}}` | 1942 × 1080 | Lounge with green velvet booths and arched glass | Banner, ad, panel poster | May be a render |
| 5 | `{{BG_SPACE_5}}` | 1575 × 974 | Indoor "lawn" lounge with green chairs and a tree | Ad, print | |
| 6 | `{{BG_SPACE_6}}` | 800 × 532 | Wood-panelled corridor with glass offices | Print or inset | Low-res |
| 7 | `{{BG_SPACE_7}}` | 1440 × 1080 | Wooden bleacher stairs under globe chandeliers, industrial | Ad, print | |
| 8 | `{{BG_SPACE_8}}` | 1591 × 862 | Green ribbon ceiling, yellow chairs | Ad | Render. People visible |
| 9 | `{{BG_SPACE_9}}` | 1721 × 1080 | Meeting room, long table, team at work | Ad, print | People visible |
| 10 | `{{BG_SPACE_10}}` | 1918 × 1080 | Bright open desk area, white furniture | Banner, ad | Check for people |
| 11 | `{{BG_SPACE_11}}` | 910 × 640 | Long communal table with orange chairs, industrial | Print or inset | Low-res |
| 12 | `{{BG_SPACE_12}}` | 1580 × 661 | Reception under green rods | Company cover strip | Render. People. Logo desk |
| 13 | `{{BG_SPACE_13}}` | 717 × 508 | Orange chairs by the bleachers | Print or inset | Low-res |
| 14 | `{{BG_SPACE_14}}` | 1322 × 1079 | Green-rod divider beside a long table | Ad, print | |
| 15 | `{{BG_SPACE_15}}` | 1511 × 1079 | Bright corridor, plants, people walking (motion blur) | Ad, print | People visible |
| 16 | `{{BG_SPACE_16}}` | 1510 × 1079 | Long wood bar table, brick-red column, green rods | Ad, print | |
| 17 | `{{BG_SPACE_17}}` | 1942 × 1080 | Lounge with green sofas and chandeliers | Banner, ad, panel poster | May be a render. Same space as 4, so don't pair them in one plan |
| 18 | `{{BG_SPACE_18}}` | 1005 × 1244 | Planters beside a small café table (portrait) | Panel poster, story | Only portrait space photo |
| 19 | `{{BG_SPACE_19}}` | 754 × 518 | Orange chairs and booth, industrial | Print or inset | Low-res |
| 20 | `{{BG_SPACE_20}}` | 1554 × 1080 | Café bar with stools and a patterned floor | Ad, print | |
| 21 | `{{BG_SPACE_21}}` | 1236 × 1080 | Lounge with orange sofa, yellow wall, red wainscot | Print | Strong colours, so frame it in cream |
| 22 | `{{BG_SPACE_22}}` | 721 × 640 | OnePiece Work reception desk with logo | Print only, for Vickey's story posts | Low-res. Third-party brand |
| 23 | `{{BG_SPACE_23}}` | 705 × 494 | Wooden bleacher stairs, front view | Print or inset | Low-res |
| 24 | `{{BG_SPACE_24}}` | 1404 × 1039 | Café booths, shelves of red pots | Ad, print | |
| 25 | `{{BG_SPACE_25}}` | 1663 × 1079 | Green ceiling, people at tables | Ad | Render. People visible |

**Fit by format:** ads (1200 × 628) and event covers (1600 × 900) suit the wide spaces. Vickey's banner (1584 × 396) needs a file at least 1584 px wide, so use space 4, 10 or 17 and keep the important part in the right ~60%. For portrait posters, use panel mode or show the space as a taped print, because landscape files crop hard at 4:5.

**People:** no recognisable faces of anyone but Vickey in the final crop. Crop them out, keep them small and unrecognisable, or pick another space.

## Drive source IDs (for re-downloading originals)
space-01 151NCli10mOohkaym9_aFRy0VPIuLuz53 · space-02 175nPVT1biWytDzAsHszf5U9AzDFFD98c · space-03 18kVBCOzOWCTRBqis4NvCaYW2cpxxdjdo · space-04 1AYP__l62Cd97jlw9g-2BsnlKUcDefNea · space-05 1BFF9oIH230-AdhfOZgO8hCeaqCx4PmU5 · space-06 1CS4e91Pwoq-XQtxIvWzciDj1IMg35A1V · space-07 1CS5rcUbjUnvn-KMF4Tm_Zd2779y6R7bH · space-08 1Ee3qQumPMmhR0N9F66fRUGhZKTlcXO13 · space-09 1G8HxqftdOWkkO4VazaLvoCmYlUBYo6-T · space-10 1Hd7latizUoJ6HCnfBjsybX0ssWzR9h6A · space-11 1MoHnv2Dym9cNl7YzjGWABt8momQKAJzx · space-12 1RqnLFfy2v14T0dl8BZRLQ0ugEGkdWrhm · space-13 1WAajyVC-Yse9oUe0hldvhuW7_DtGQJ_g · space-14 1bYJV5tnDTRkpoT98LHc3RsKE5bXI4bZL · space-15 1cxkOfTwEW7Wys8m9VgfZJXGg5FaNDrEn · space-16 1fUUlDej3xkaoWPgdDBBW7Uku3r2-Vr4d · space-17 1h_gsQNozFV1lEB2_CpsHC8YZFZGjQb42 · space-18 1iuN2Ljv-IzKFRIRoF60SVTT8P_L8Y4OI · space-19 1n-2NqJ6GC3-vooDBHh86UhqpNc4lvPll · space-20 1qghvFL1pwiD39_MClewpHrsmDPU946my · space-21 1sMJfIzSvyyVnLHopguVfU30qhJGRgbbb · space-22 1va2ZX3JPaUEYbgajPLDGIzED-UBFvF_X · space-23 1wCA0c1pZEk5R0iMr8kiIgmnVNAQ5uInD · space-24 1y9jGrYB2copgUObjz8ZBww4Upn-93FoN · space-25 1zk0KQy9n2FThlf0nY7KAP1Oz04l5cwoZ

Mood files came from Ken's uploads: BG_1 to BG_10 map to mood-01 to mood-10 (Bg_8 is mood-08).
