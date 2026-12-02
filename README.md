# specialist-graphic-design

The graphic design specialist for Cymate and its clients: finished, on-brand social statics, carousels, animated carousels, Reels, GIFs, thumbnails and banners, made with Claude skills.

## Layout
- `.claude/skills/`: the skills (each has a `SKILL.md` plus `references/`, `templates/`, `scripts/` and `assets/`)
- `clients/<slug>/`: one folder per client with its rules: `INDEX.md`, `brand.md`, `standing-requests.md`, `REQUESTS.md` and `examples/` (`clients/README.md` explains the format; `clients/_template/` starts a new client)
- `scripts/package-skill.py`: builds the Claude app upload bundle of a skill with its client folder inside it
- `CLAUDE.md`: the rules for agents working in this repo

## Which skill for which client
| Client | Folder | Skill |
| --- | --- | --- |
| Cymate (the house style) | `clients/cymate/` | `.claude/skills/cymate-graphic-design` |
| Agency Workplaces (AWA) | `clients/agency-workplaces/` | `.claude/skills/awa-graphic-design` |
| Veery | `clients/veery/` | none yet, and never the Cymate skill |
| Any client: looping LinkedIn GIFs | `clients/<slug>/` (+ its `gif-theme.json`) | `.claude/skills/gif-loops` (brand-neutral; the brand comes from a theme file) |

## Logging rule
**Client logging is OFF here while this repo is public.** Save private client facts in the client's folder in the matching private specialist repo (`specialist-ai-search` or `specialist-video-editing`), or hold them and flag them to Wesley. Once it is private: when someone on the team gives client-specific info or a special request in Slack, save it in that client's folder (`brand.md`, `standing-requests.md` or a file its `INDEX.md` lists), add a dated entry to its `REQUESTS.md`, and open a pull request (never push client facts straight to `main`). Headless runs list new facts in a `CLIENT-FACTS:` block instead. The full rule is in `CLAUDE.md`.

## Uploading a skill to the Claude app
Never upload `.claude/skills/<skill>/` on its own: the client rules live in `clients/<slug>/`, outside the skill folder. Build the upload bundle, which puts the client folder inside the skill:

```bash
python3 scripts/package-skill.py awa-graphic-design      # or cymate-graphic-design, or --all
```

`gif-loops` works for any client, so name the client it is for: `python3 scripts/package-skill.py gif-loops --client <slug>` (one bundle per client).

Upload `dist/skills/<skill>.zip` (git-ignored). Details in `CLAUDE.md`, "Uploading a skill to the Claude app".

GitHub: cymateagency/specialist-graphic-design (renamed from Content-Design-Agent on Nov 30, 2026)
