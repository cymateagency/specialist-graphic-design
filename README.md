# specialist-graphic-design

The graphic design specialist for Cymate and its clients: finished, on-brand social statics, carousels, animated carousels, Reels, GIFs, thumbnails and banners, made with Claude skills.

## Layout
- `.claude/skills/`: the skills (each has a `SKILL.md` plus `references/`, `templates/`, `scripts/` and `assets/`)
- `clients/<slug>/`: one folder per client with its rules: `INDEX.md`, `brand.md`, `standing-requests.md`, `REQUESTS.md` and `examples/` (`clients/README.md` explains the format; `clients/_template/` starts a new client)
- `CLAUDE.md`: the rules for agents working in this repo

## Which skill for which client
| Client | Folder | Skill |
| --- | --- | --- |
| Cymate (the house style) | `clients/cymate/` | `.claude/skills/cymate-graphic-design` |
| Agency Workplaces (AWA) | `clients/agency-workplaces/` | `.claude/skills/awa-graphic-design` |
| Veery | `clients/veery/` | none yet, and never the Cymate skill |

## Logging rule
When someone on the team gives client-specific info or a special request in Slack, save it in that client's folder (`brand.md`, `standing-requests.md` or a file its `INDEX.md` lists), add a dated entry to its `REQUESTS.md`, then commit and push. Headless runs list new facts in a `CLIENT-FACTS:` block instead. The full rule is in `CLAUDE.md`.

- **This repo is public.** Anything committed here can be read by anyone. Until Wesley decides whether to make it private, save only what the client has already made public (for example the colors and fonts on their live site). Keep private client details (contacts, unpublished work, approvals, internal notes) out of this repo and ask Wesley where they go.

GitHub: cymateagency/specialist-graphic-design (renamed from Content-Design-Agent on Nov 30, 2026)
