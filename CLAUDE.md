# specialist-graphic-design

## What this repo is

The graphic design specialist: finished, on-brand graphics such as social statics, carousels, animated carousels, Reels, GIFs, thumbnails and banners. The skills live in `.claude/skills/` (`cymate-graphic-design` for Cymate, `awa-graphic-design` for Agency Workplaces, and `gif-loops`, the brand-neutral looping GIF skill for any client: it takes the brand from a theme file built from `clients/<slug>/brand.md`). Client folders live in `clients/`, one per client; Cymate's own house style is `clients/cymate/`.

## Client work

- If the env var `CLIENT` is set (`run-agent.sh CLIENT=<slug>`), `clients/<slug>/` in this repo (`INDEX.md` first, then `brand.md`, `standing-requests.md`, `REQUESTS.md`, `examples/`) overrides this repo's Cymate house style for that job.
- Never use Cymate brand (orange #FD5E02, Anton, the Cymate logo) or Cymate internal data in client work, and never read other clients' folders.
- A client's own brand wins over that ban: when the client's `brand.md` lists a font or color that Cymate also uses (for example Anton, AWA's accent font for statement headlines), use it for that client's work as their brand says. The ban is only about putting Cymate's look on client work.
- Headless runs end with a `CLIENT-FACTS:` block instead of editing the client folder (see the logging rule below).

## Client folders and the logging rule

Client-specific rules live in `clients/<slug>/`, one folder per client (`clients/README.md` explains the format; `clients/_template/` is the starting point for a new client).

**Client logging is OFF in this repo while it is public.** Anything committed here can be read by anyone. Until Wesley makes this repo private, do not save private client facts here (contacts, unpublished work, content plans, approvals, feedback, internal notes, anything a client told us in private). Save them in the client's folder in the matching private specialist repo (`specialist-ai-search` or `specialist-video-editing`, for example its `brand.md` or `standing-requests.md`) by that repo's logging rule, or hold them and flag them to Wesley. The steps below apply only once this repo is private.

Whenever a team member in Slack gives client-specific info or a special request for this kind of work (a brand guideline, a theme, colors, fonts, an SEO request, a style note, anything that should still hold next time):

1. Save it into that client's folder in this repo, in the file that fits (`brand.md`, `standing-requests.md`, or a file that `INDEX.md` points to). If the client has no folder yet, copy `clients/_template/` to `clients/<slug>/` first and fill in `INDEX.md`.
2. Append a dated entry to `clients/<slug>/REQUESTS.md`, newest on top: date, who asked (Slack name and channel), what they asked, decisions, links.
3. Open a pull request with the change: commit it on a new branch (for example `clients/<slug>-<topic>`, message `clients/<slug>: <what changed>`), push that branch, open a pull request against `main`, and post the link. Never push client facts straight to `main`, even with admin rights that could bypass the branch rules.

- Headless runs started by `run-agent.sh` never push: they list new client facts in a `CLIENT-FACTS:` block at the end of the answer, and Dawg saves them by this rule (while this repo is public: in the matching private specialist repo, or held and flagged).
- Never save passwords, keys or tokens in a client folder; write where they live instead.

## Uploading a skill to the Claude app

The skills read their client rules from `clients/<slug>/`, which sits outside the skill folder. The Claude app uploads a skill folder on its own, so never upload `.claude/skills/<skill>/` directly: it would ship without the client rules. Build an upload bundle instead:

```bash
python3 scripts/package-skill.py awa-graphic-design      # or cymate-graphic-design, or --all
```

It copies the skill folder plus its client folder (`awa-graphic-design` gets `clients/agency-workplaces/`, `cymate-graphic-design` gets `clients/cymate/`) into `dist/skills/<skill>/` with the client folder inside it at `clients/<slug>/`, writes `BUNDLE.md` (the commit it came from) and zips it to `dist/skills/<skill>.zip` for the upload. `dist/` is git-ignored. The script refuses symlinks, other clients' folders and any `clients/<slug>/...` path that a skill file names but the bundle lacks, and warns when the files have uncommitted changes. Each SKILL.md looks for `clients/<slug>/` inside its own folder first (the bundle) and falls back to the repo root (`../../../clients/<slug>/`, a repo checkout), so the same SKILL.md works in both. Rebuild and re-upload after every change to the skill or its client folder. A new client skill needs one line in `SKILL_CLIENT` at the top of the script. `gif-loops` serves every client, so it is not in `SKILL_CLIENT`: build it per client with `--client <slug>`.
