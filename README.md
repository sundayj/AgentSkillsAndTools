# AgentSkillsAndTools

Public catalog and delivery repo for AI-agent-focused skills, tools, and workflow assets.

This structure is designed for a mixed model:

- Free and open-source deliverables live directly in this repository.
- Premium offerings get public showcase pages and metadata here.
- Premium sales and fulfillment happen somewhere else, such as dedicated pages on `JLSunday.com` and private delivery repos, releases, or downloads.

## Why This Structure

This keeps the public repository clean and easy to browse while avoiding a common problem: mixing open-source code and paid source artifacts in the same public tree.

Use this repo for three things:

1. Ship open-source skills and tools.
2. Maintain a single public catalog for everything you offer.
3. Publish a GitHub Pages site that showcases both free and premium items.

## Recommended Layout

```text
.
├── catalog/
│   └── items/                # One JSON manifest per listing
├── docs/                     # GitHub Pages site
├── products/
│   └── free/
│       ├── skills/           # Public skill source
│       └── tools/            # Public tool source
├── scripts/
│   └── build_site.py         # Builds docs/ from catalog metadata
├── showcase/
│   └── premium/              # Public teaser docs and assets only
└── templates/                # Starter files for new listings/assets
```

## Content Rules

- `products/free/...`
  - Put actual open-source deliverables here.
  - Each item should include its own `README.md` and, if needed, a product-specific `LICENSE`.
- `showcase/premium/...`
  - Put screenshots, teaser docs, changelogs, and public-facing packaging notes here.
  - Do not put premium source or downloadable paid assets in this public repo.
- `catalog/items/*.json`
  - Treat this as the source of truth for the public catalog and site navigation.
  - Free items should point at GitHub source.
  - Premium items should point at `JLSunday.com` pages or another storefront/checkout flow.

## GitHub Pages

This repo is set up for GitHub Pages using the `/docs` folder on `main`.

After pushing:

1. Open repository settings.
2. Go to `Pages`.
3. Set source to `Deploy from a branch`.
4. Select `main` and `/docs`.

## Local Site Build

```bash
python3 scripts/build_site.py
```

## Next Steps

- Add your first open-source item under `products/free/...`
- Add a matching manifest under `catalog/items/...`
- Add a premium teaser and `marketing_url` when you are ready to sell a paid offering
- Re-run `python3 scripts/build_site.py`

