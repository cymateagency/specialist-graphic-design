# Cymate: request log

Every client-specific request or piece of info from the team, newest on top. Copy this block for each entry:

## YYYY-MM-DD: <short title>
- Who: <Slack name> in <#channel or DM> (<thread link or ts>)
- Asked: <what they asked or told us>
- Decisions: <what was decided, by whom>
- Links: <files, pull requests, Frame.io, live URLs>

## 2026-12-01: IGNITE Season 2 briefs, and this work merged into the repo
- Who: Wesley in a Claude Code session (desktop app)
- Asked: Rebuild the IGNITE judges' doc (from Gamma) in the Season 2 look and update it for 2026 (agenda, rubric, prizes, judges and speakers, the format bracket, Luma and Loom links); make a public competitor version without the judge-only parts; then merge this work into the repo and put the brand theme in the client folder.
- Decisions: Both briefs are Claude artifacts built from one source. That source is not committed here: the repo is public, and the judges' version holds content kept from competitors. The IGNITE look went into `ignite.md`, the cymate.io type into `brand.md`, the two GIF generators into the skill's `templates/gif-loop/`.
- Links: `clients/cymate/ignite.md`, the pull request that added this entry

## 2026-11-29: LinkedIn GIF for Wesley's post on building AI agents (A01)
- Who: Wesley in a Claude Code session (desktop app)
- Asked: A minimal, easy-to-follow, fun-to-watch GIF in the Cymate brand for his post on teaching an agent one workflow, with the website's fonts ("the orange squiggly font"), redesigned rather than copied from two reference GIFs he shared.
- Decisions: A01 "Teach the agent one job": three agent bots drive carts along one road through context, research, list and draft, past review gates where the mascot approves, to send. Set in the cymate.io type. The "Cymate website" agent session he pointed to was not reachable, so the fonts were read from cymate.io.
- Links: `.claude/skills/cymate-graphic-design/templates/gif-loop/gen_agent_road.py`, `content-log.md` (A01)

## 2026-11-29: IGNITE "2 days away" LinkedIn GIF (IG1 to IG3)
- Who: Wesley in a Claude Code session (desktop app)
- Asked: A small, minimal GIF saying we are 2 days away from IGNITE, aligned with the branding, three options.
- Decisions: Three options in the IGNITE Season 2 look (countdown ring, lit match, loading bar), with the official IGNITE logo and the "HOSTED BY CYMATE." pill; blue and purple allowed as IGNITE's own campaign colours.
- Links: `.claude/skills/cymate-graphic-design/templates/gif-loop/gen_ignite_countdown.py`, `content-log.md` (IG1 to IG3)

## 2026-11-30: Client folder created in the repo restructure
- Who: Wesley approved the restructure of this repo into the graphic design specialist (channel and thread: TBD)
- Asked: Give every client its own folder in `clients/` and keep the skills in `.claude/skills/`.
- Decisions: Cymate's house style files moved out of the cymate-graphic-design skill into this folder: `brand-and-design.md` became `brand.md`, `inspiration.md` and its eight images moved to `examples/`, and `voice-and-captions.md` and `content-log.md` kept their names. The new `standing-requests.md` quotes the standing requests from the skill. The skill now reads all of them from here. A stray copy of the brand file (`add-cymate-graphic-design`, byte-identical to the old `brand-and-design.md`) was deleted.
- Links: `clients/README.md`, `CLAUDE.md`
