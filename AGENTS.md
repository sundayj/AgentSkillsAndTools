# AgentSkillsAndTools Instructions

Scope: applies to `AgentSkillsAndTools/` unless a deeper `AGENTS.md` overrides it.

## Purpose

This is the public catalog and showcase repo for the workspace.

It owns:

- `catalog/items/` manifests
- `docs/` GitHub Pages output
- `showcase/` teaser docs and public assets
- catalog templates and site-generation scripts

## Boundary

- Do not place private notes or premium source code in this repo.
- Do not treat this repo as the home of actual product source.
- Real product implementation belongs in dedicated repos under `PublicProjects` or `PrivateProjects`.

## Working Rules

- Treat `catalog/items/*.json` as the source of truth for listings.
- When listing data changes, regenerate the site with `python3 scripts/build_site.py`.
- Prefer editing manifests and showcase content, then regenerating `docs/`, rather than hand-editing generated listing pages.
- Keep free listings pointed at public GitHub repos.
- Keep premium listings pointed at public teaser docs or pages in `sundayj.github.io`.

## Publishing Rules

- `docs/` is deployable GitHub Pages output.
- Preserve the public-safe boundary for everything committed here.
- Do not push unless the user explicitly asks.

