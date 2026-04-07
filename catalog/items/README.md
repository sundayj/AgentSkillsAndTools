# Catalog Manifests

Add one JSON file per listing.

## Required Fields

```json
{
  "id": "short-slug",
  "name": "Display Name",
  "kind": "skill",
  "access": "free",
  "summary": "One-line description for cards and lists."
}
```

## Optional Fields

```json
{
  "description": "Longer marketing or product detail text.",
  "status": "active",
  "tags": ["agents", "productivity"],
  "price_label": "$19",
  "paths": {
    "source": "products/free/skills/example-skill",
    "showcase": "showcase/premium/example-skill"
  },
  "links": {
    "source_url": "https://github.com/...",
    "marketing_url": "https://jlsunday.com/...",
    "docs_url": "https://github.com/.../README.md"
  }
}
```

## Notes

- `kind` should be `skill` or `tool`.
- `access` should be `free` or `premium`.
- `source_url` is usually for open-source items.
- `marketing_url` is usually for premium items and should point to `sundayj.github.io` or another storefront page.
- `price_label` is optional, useful for premium cards such as `$9`, `Pay what you want`, or `Donation`.
