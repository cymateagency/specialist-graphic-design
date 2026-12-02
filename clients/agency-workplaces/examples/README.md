# Agency Workplaces: approved examples and assets

One line per file or link: what it is, who approved it and when, where it is used.

Small files only (images and PDFs of a few MB at most). Link big media (video, raw footage, design source files) instead of committing it.

## Official logo files
The official AWA logo (hexagon mark + "AGENCY WORKPLACES") stays in the skill folder so the render script can embed it. Paths are from the repo root. Added with the skill on 2026-11-19 (pull request #2). `clients/agency-workplaces/brand.md` says which version goes on which background. TODO from that file: the red mark in these files is still `#CC0000` and needs updating to `#CF0101` when new files arrive.
- `.claude/skills/awa-graphic-design/assets/brand/awa-logo-light.png` and `.svg`: red mark, white words, for black, dark and photo backgrounds (render token `{{LOGO}}`)
- `.claude/skills/awa-graphic-design/assets/brand/awa-logo-dark.png` and `.svg`: red mark, black words, for white backgrounds (`{{LOGO_DARK}}`)
- `.claude/skills/awa-graphic-design/assets/brand/awa-logo-white.png` and `.svg`: all white, for red backgrounds (`{{LOGO_WHITE}}`)
- `.claude/skills/awa-graphic-design/assets/logo-light.png`, `logo-dark.png` and `logo-white.png`: the same three PNGs under the names the render script loads by default

## Approved reference posts
- `inspiration.md` (in this folder): the inspiration board, with the approved reference posts per stage and the touch to borrow from each. The reference images are other brands' posts, so they stay in the awa-posts project and are not committed here.
