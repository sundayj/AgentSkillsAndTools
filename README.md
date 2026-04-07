# AgentSkillsAndTools

Public catalog repo for AI-agent-focused skills, tools, and workflow assets.

This repository is intentionally not the place where production source code lives.
Instead, it acts as the public discovery layer for the wider workspace:

- Public product source lives in separate public repositories.
- Premium product source lives in separate private repositories.
- This repo holds the catalog, GitHub Pages site, screenshots, teaser docs, and listing metadata.
- Premium detail pages can link to dedicated content published from `sundayj.github.io`.

## Role In The Workspace

Use this repo for three things:

1. Publish a GitHub Pages catalog.
2. Track public listing metadata for every free and premium product.
3. Host public-facing showcase assets that do not expose paid source code.

The recommended workspace around this repo looks like this:

```text
AgentSkillsWorkspace/
├── AgentSkillsHQ/                    # private planning repo
├── AgentSkillsAndTools/              # this public catalog repo
├── Sites/
│   └── sundayj.github.io/            # public website repo
├── PublicProjects/
│   └── ObjectivePackageDiscovery/    # public source repo
└── PrivateProjects/
    └── ObjectivePackageDiscoveryPro/ # private source repo
```

## Repository Layout

```text
.
├── catalog/
│   └── items/                # One JSON manifest per listing
├── docs/                     # GitHub Pages site output
├── scripts/
│   └── build_site.py         # Builds docs/ from catalog metadata
├── showcase/
│   ├── free/                 # Public screenshots and teaser docs for free repos
│   └── premium/              # Public teaser docs and assets for premium repos
└── templates/                # Starter files for new listings/assets
```

## Content Rules

- `catalog/items/*.json`
  - This is the source of truth for the catalog.
  - Free items should point to their public GitHub repositories.
  - Premium items should point to their public teaser content here and to `sundayj.github.io` when a sales or showcase page exists.
- `showcase/free/...`
  - Public screenshots, comparison tables, onboarding notes, and teaser docs for open-source projects.
- `showcase/premium/...`
  - Public screenshots, feature summaries, changelogs, and teaser docs for paid offerings.
  - Do not place paid source code or downloadable premium bundles here.

## GitHub Pages

This repo is set up for GitHub Pages using the `/docs` folder on the default branch.

After pushing:

1. Open repository settings.
2. Go to `Pages`.
3. Set source to `Deploy from a branch`.
4. Select the default branch and `/docs`.

## Local Build

```bash
python3 scripts/build_site.py
```

## Current Listings

- `ObjectivePackageDiscovery`
  - Public MCP server or skill for objective-based package discovery and package risk-aware recommendations.
- `ObjectivePackageDiscoveryPro`
  - Private extension repo for premium policy packs, org-specific presets, and reporting workflows.
