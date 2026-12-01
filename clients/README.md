# Client folders

One folder per client: `clients/<slug>/`. The slug is lowercase with hyphens (`agency-workplaces`, `cymate`, `veery`) and is the same in every specialist repo. Each specialist repo keeps only what its kind of work needs; brand facts are copied into every specialist repo that works for the client. This repo keeps what graphic design needs.

| File | What it holds |
| --- | --- |
| `INDEX.md` | Short overview of the client and what each file in the folder holds. Read it first. The run-agent loader needs it: `CLIENT=<slug> run-agent.sh ...` loads `clients/<slug>/` from the target repo, plus `brand.md` from the other specialist repos. |
| `brand.md` | Brand guidelines: colors, fonts, logo, tone, do and don't. |
| `standing-requests.md` | Special requests and standing preferences for graphic design. |
| `REQUESTS.md` | Running request log, newest on top: date, who asked (Slack name, channel), what they asked, decisions, links. |
| `examples/` | Approved examples and assets. Small files only; link big media instead of committing it. |

No `client.json` in this repo: it is public, so the routing entries (aliases, Slack channels, contacts, CSM bot) live in the private specialist repos only.

The standing preferences file is `standing-requests.md`, not `requests.md`: on macOS, where file names ignore case, `requests.md` and `REQUESTS.md` would be the same file and overwrite each other.

Other files are fine when `INDEX.md` lists them (for example a status file or a style spec).

## How to add or update
- **This repo is public.** Anything committed here can be read by anyone. Until Wesley decides whether to make it private, save only what the client has already made public (for example the colors and fonts on their live site). Keep private client details (contacts, unpublished work, approvals, internal notes) out of this repo and ask Wesley where they go.
- New client: copy `clients/_template/` to `clients/<slug>/`, replace every `<...>`, and list each file in `INDEX.md`.
- Every new client fact or special request from the team: follow the logging rule in this repo's `CLAUDE.md` (save it here, add a dated entry to `REQUESTS.md`, commit and push).
- Facts carry a date and a source. Unknown = TBD. Never invent. A changed fact gets marked SUPERSEDED, not deleted.
- No passwords, keys or tokens here, ever. Write where a credential lives instead.

## The specialist repos
- `specialist-graphic-design`: graphics, carousels, banners, social posts (this repo)
- `specialist-video-editing`: long form, shorts, thumbnails and packaging
- `specialist-ai-search`: SEO, AI search (AEO), blog posts and the client's site
- `specialist-cold-email-campaign-builder`: lead lists, copy and Smartlead campaigns

These folders replace the shared client brain (`cymate-brains`, now `internal-brains`), retired on Nov 30, 2026. Its history stays in that repo's git log.
