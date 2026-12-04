# MOLITOR repository map

This repository publishes the public portfolio and its bundled applications through GitHub Pages. Keep existing public URLs stable.

| Area | Directories |
| --- | --- |
| Reading and personal software | `epub-leser/`, `digitalcare/`, `fotolimit/`, `displayfit/`, `qr-bruecke/` |
| Tetherlume | `android-desk/` (existing Windows source, installer and download pages); `tetherlume/` (web, Android and backend-related files) |
| Research | `ecs-evidenzatlas/`, `ecs-forschungslabor/`, `ecs-hypothesen/`, `ecs-lesereihe/`, `ecs-lipidnetz/`, `ecs-rezeptorenkarte/`, `ecs-signalwege/`, `ecs-bioinformatik/`, `research-notes/` |
| Cultivar projects | `cannabis-sorten/` (atlas and catalogue), `strain-cards/` (game), `strain-collection/` (collection page) |
| Civic data and safety | `pks-atlas/`, `police-radar/`, `buergerweb/` |
| Portfolio and distribution | `global/`, `downloads/`, `hilfe/`, `social/`, `shop/`, `ueber-mich/`, `winget/` |
| Shared infrastructure | `.github/`, `tests/`, root styles, branding, language script, sitemap and robots |

## Separately hosted repositories
- [ecs-food-atlas](https://github.com/MarcelMolitor/ecs-food-atlas)
- [ecs-wissensatlas](https://github.com/MarcelMolitor/ecs-wissensatlas)
- [ecs-tonus-check](https://github.com/MarcelMolitor/ecs-tonus-check)
- [sprachwerk-uebersetzer](https://github.com/MarcelMolitor/sprachwerk-uebersetzer)
- [politik-trumpf](https://github.com/MarcelMolitor/politik-trumpf)
- [youtube-projects-oauth](https://github.com/MarcelMolitor/youtube-projects-oauth)

## Maintenance conventions
- Keep project-specific code, assets, documentation and tests with the appropriate project; use root files for genuinely shared infrastructure.
- Use lower-case kebab-case for new directory names. Preserve existing published paths unless a tested migration is planned.
- Treat similarly named directories as distinct until dependencies and inbound links are checked.
- Keep generated output separate from source when practical; document intentional release binaries.
- Never commit credentials, private user data or local configuration secrets. Public repositories require particular care.
- Do not remove domain verification files, legal pages, or distribution metadata during cleanup.
- Before moving or deleting files, inspect references, CI, releases and deployed URLs. Prefer documentation and non-destructive changes first.
- See [AGENTS.md](AGENTS.md) for development rules and [README.md](README.md) for public project links.

## SEO and publishing checks

- [Sitemap audit](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/workflows/sitemap-seo-audit.yml): local link and metadata checks, reciprocal language annotations, and public URL diagnostics.
- [IndexNow notifications](https://github.com/MarcelMolitor/MarcelMolitor.github.io/actions/workflows/indexnow.yml): notify participating search engines about changed public sitemap URLs and selected directly used assets after a publication check.

A successful notification does not prove indexing or ranking. Follow the SEO section of [AGENTS.md](AGENTS.md) when adding or updating public pages.
