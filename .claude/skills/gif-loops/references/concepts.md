# What makes these GIFs work, and which scene to use

## Lessons from the reference posts (November 2026)
The team shared two looping explainer GIFs from ColdIQ's LinkedIn as the bar to reach: "6 layers of list building in Claude Code" (a building cut open floor by floor, each floor a machine) and "Day in the life of a GTM engineer" (a central tower with platforms around it, a station on each). Both got strong engagement. What they do well, in general terms:
- **One machine for the whole idea.** The process becomes a single physical system (a building, a tower, a road) that the eye can follow top to bottom or start to finish.
- **Every station has its own small loop.** Something moves at each stop (a belt, a magnifier, a gate, a printer), so the scene keeps rewarding a second look. Nothing moves fast or flashes.
- **Numbered stations, short labels.** Each stop gets a number, a 1 to 3 word name, one plain line under it, and sometimes one stat chip.
- **Things flow through it.** Leads, emails or data visibly travel from one stage to the next and change on the way.
- **One consistent drawing style.** Thin line art, one palette, small characters, soft details (plants, lamps, clouds), no photos.
- **A frame around it.** A clear title on top (with a key word in the accent colour), a short subtitle, and a footer with the author and brand.

How to use that here: borrow those principles, never the drawings. Redesign the machine, the characters and the layout in the client's own brand, and pick a machine metaphor that fits the client's idea. Don't rebuild a floor-by-floor building or a central tower with side platforms: those are the references' own layouts.

## Scenes in `templates/`
| Scene | Best for | Loop | Size at 15 fps |
|---|---|---|---|
| `road_carts.py`: agent bots on carts drive an S-road through 5 stages and 3 review gates; cargo changes at each stage; a paper plane leaves at the end | a process, a workflow, "how we do X", human-in-the-loop, AI agents | 6 s | about 2 MB |
| `countdown_dial.py`: a spark sweeps a 60-tick dial around "N DAYS", event logo or name below | launches, events, webinars, deadlines | 4 s | under 1 MB |

## Ideas for new scenes (build them with `references/loops.md`)
- **Stations on a belt**: envelopes or cards riding a conveyor between labelled stations; lamps blink as each one passes.
- **Radar sweep**: a sweep turns once per loop and blips light up exactly as it passes them (opportunities, signals, replies).
- **Live feed**: a phone inbox or Slack channel where new items keep arriving at the top (hold, then slide one row; list duplicated).
- **Kinetic marquee**: two giant rows of words sliding opposite ways behind a static message card (use `--dither none --colors 48`).
- **Hand-drawn boil**: wobbly ink lines redrawn three ways and cycled at 8 fps, for a sketchbook feel; tiny files.
- **Lit match / flame**: one object with a flickering flame (four drawings cycled with `steps(1)`), for "kickoff" and "launch" moments.
- **Loading bar**: segmented progress with sliding stripes and a terminal spinner, for "almost here" posts.
- **Pipeline**: a pipe with drops flowing through valves (filters) into a tank (the result).
- **Switchboard**: toggles flipping from a bad state to a good one, one by one (spam to inbox, guess to data).
- **Orbit**: tool or partner logos circling a centre mark, one turn per loop (keep logos upright).
- **Wall of logos**: partner and sponsor logos on cards that light up in a sweep, each in its own slot.
