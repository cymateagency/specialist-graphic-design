# specialist-graphic-design

## What this repo is

The graphic design specialist: finished, on-brand graphics such as social statics, carousels, animated carousels, Reels, GIFs, thumbnails and banners. The skills live in `.claude/skills/` (`cymate-graphic-design` for Cymate, `awa-graphic-design` for Agency Workplaces). Client folders live in `clients/`, one per client; Cymate's own house style is `clients/cymate/`.

## Client work

- If the env var `CLIENT` is set (`run-agent.sh CLIENT=<slug>`), `clients/<slug>/` in this repo (`INDEX.md` first, then `brand.md`, `standing-requests.md`, `REQUESTS.md`, `examples/`) overrides this repo's Cymate house style for that job.
- Never use Cymate brand (orange #FD5E02, Anton, the Cymate logo) or Cymate internal data in client work, and never read other clients' folders.
- Headless runs end with a `CLIENT-FACTS:` block instead of editing the client folder (see the logging rule below).

## Client folders and the logging rule

Client-specific rules live in `clients/<slug>/`, one folder per client (`clients/README.md` explains the format; `clients/_template/` is the starting point for a new client).

Whenever a team member in Slack gives client-specific info or a special request for this kind of work (a brand guideline, a theme, colors, fonts, an SEO request, a style note, anything that should still hold next time):

1. Save it into that client's folder in this repo, in the file that fits (`brand.md`, `standing-requests.md`, or a file that `INDEX.md` points to). If the client has no folder yet, copy `clients/_template/` to `clients/<slug>/` first and fill in `INDEX.md`.
2. Append a dated entry to `clients/<slug>/REQUESTS.md`, newest on top: date, who asked (Slack name and channel), what they asked, decisions, links.
3. Commit and push to `main` (for example `git commit -m "clients/<slug>: <what changed>"`). If branch protection refuses the direct push, push a branch, open a pull request, and say so.

- Headless runs started by `run-agent.sh` never push: they list new client facts in a `CLIENT-FACTS:` block at the end of the answer, and Dawg saves them by this rule.
- Never save passwords, keys or tokens in a client folder; write where they live instead.
- **This repo is public.** Anything committed here can be read by anyone. Until Wesley decides whether to make it private, save only what the client has already made public (for example the colors and fonts on their live site). Keep private client details (contacts, unpublished work, approvals, internal notes) out of this repo and ask Wesley where they go.
