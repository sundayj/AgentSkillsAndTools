from __future__ import annotations

import json
from html import escape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CATALOG_DIR = ROOT / "catalog" / "items"
DOCS_DIR = ROOT / "docs"
ITEMS_DIR = DOCS_DIR / "items"


def load_items() -> list[dict]:
    items: list[dict] = []
    for path in sorted(CATALOG_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        data["_manifest"] = str(path.relative_to(ROOT))
        validate_item(data, path)
        items.append(data)
    return sorted(items, key=lambda item: (item["access"], item["name"].lower()))


def validate_item(item: dict, path: Path) -> None:
    required = ["id", "name", "kind", "access", "summary"]
    missing = [field for field in required if not item.get(field)]
    if missing:
        raise ValueError(f"{path} is missing required fields: {', '.join(missing)}")
    if item["kind"] not in {"skill", "tool"}:
        raise ValueError(f"{path} has invalid kind: {item['kind']}")
    if item["access"] not in {"free", "premium"}:
        raise ValueError(f"{path} has invalid access: {item['access']}")


def item_page_path(item: dict) -> Path:
    return ITEMS_DIR / f"{item['id']}.html"


def rel_href(path: Path) -> str:
    return str(path.relative_to(DOCS_DIR)).replace("\\", "/")


def render_site(items: list[dict]) -> None:
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    ITEMS_DIR.mkdir(parents=True, exist_ok=True)

    free_items = [item for item in items if item["access"] == "free"]
    premium_items = [item for item in items if item["access"] == "premium"]

    write_page(
        DOCS_DIR / "index.html",
        "Agent Skills and Tools",
        render_home(free_items, premium_items),
        current="home",
    )
    write_page(
        DOCS_DIR / "open-source" / "index.html",
        "Open Source",
        render_listing_page(
            "Open-Source Skills and Tools",
            "Public product listings that point at source repositories and showcase content.",
            free_items,
        ),
        current="open-source",
    )
    write_page(
        DOCS_DIR / "premium" / "index.html",
        "Premium",
        render_listing_page(
            "Premium Listings",
            "Public showcase pages that point to dedicated product and purchase pages.",
            premium_items,
        ),
        current="premium",
    )

    for item in items:
        write_page(
            item_page_path(item),
            item["name"],
            render_item_page(item),
            current="",
        )


def write_page(path: Path, title: str, body: str, current: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        page_shell(title, body, current),
        encoding="utf-8",
    )


def page_shell(title: str, body: str, current: str) -> str:
    nav = [
        ("Home", "index.html", "home"),
        ("Open Source", "open-source/index.html", "open-source"),
        ("Premium", "premium/index.html", "premium"),
    ]
    nav_links = []
    for label, href, key in nav:
        cls = "nav-link current" if key == current else "nav-link"
        nav_links.append(f'<a class="{cls}" href="/AgentSkillsAndTools/{href}">{escape(label)}</a>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)} | AgentSkillsAndTools</title>
  <meta name="description" content="Catalog of AI agent skills and tools from Justin Sunday.">
  <link rel="stylesheet" href="/AgentSkillsAndTools/assets/site.css">
</head>
<body>
  <div class="page-shell">
    <header class="site-header">
      <div class="brand-block">
        <p class="eyebrow">Justin Sunday</p>
        <h1 class="brand-title">Agent Skills and Tools</h1>
      </div>
      <nav class="site-nav">
        {''.join(nav_links)}
      </nav>
    </header>
    <main>
{body}
    </main>
    <footer class="site-footer">
      <p>Open-source items link to their own repositories. Premium item pages should link out to sundayj.github.io or another storefront.</p>
    </footer>
  </div>
</body>
</html>
"""


def render_home(free_items: list[dict], premium_items: list[dict]) -> str:
    return f"""
<section class="hero">
  <div class="hero-copy">
    <p class="eyebrow">Catalog-first repo structure</p>
    <h2>One public repo for free products, premium showcases, and a GitHub Pages storefront.</h2>
    <p class="lede">Use this repository as the public front door. Keep premium source out of the repo, but keep premium visibility in the catalog so users can discover everything in one place.</p>
    <div class="hero-actions">
      <a class="button primary" href="/AgentSkillsAndTools/open-source/index.html">Browse Open Source</a>
      <a class="button secondary" href="/AgentSkillsAndTools/premium/index.html">Browse Premium</a>
    </div>
  </div>
  <div class="hero-panel">
    <div class="stat-card">
      <span class="stat-number">{len(free_items)}</span>
      <span class="stat-label">Open-source listings</span>
    </div>
    <div class="stat-card">
      <span class="stat-number">{len(premium_items)}</span>
      <span class="stat-label">Premium listings</span>
    </div>
  </div>
</section>
<section class="content-grid">
  <article class="content-card">
    <h3>Best-Practice Split</h3>
    <p>Keep real product source in separate public and private repositories. Store public showcase content here and drive everything from <code>catalog/items</code>.</p>
  </article>
  <article class="content-card">
    <h3>GitHub Pages Role</h3>
    <p>Use GitHub Pages as the public catalog and discovery layer. Let premium cards link to dedicated pages in <code>sundayj.github.io</code> for richer product content and sales flow.</p>
  </article>
  <article class="content-card">
    <h3>Growth Path</h3>
    <p>Once the catalog grows, you can keep using this layout. Add CI validation for manifests, automated screenshots, and release packaging per item without changing the public information architecture.</p>
  </article>
</section>
"""


def render_listing_page(title: str, intro: str, items: list[dict]) -> str:
    return f"""
<section class="listing-header">
  <p class="eyebrow">Catalog</p>
  <h2>{escape(title)}</h2>
  <p class="lede">{escape(intro)}</p>
</section>
<section class="card-grid">
  {render_cards(items)}
</section>
"""


def render_cards(items: list[dict]) -> str:
    if not items:
        return """
<article class="empty-card">
  <h3>No listings yet</h3>
  <p>Add a JSON manifest under <code>catalog/items</code> and rebuild the site.</p>
</article>
"""
    cards = []
    for item in items:
        tag_html = "".join(f'<li>{escape(tag)}</li>' for tag in item.get("tags", []))
        price = f'\n    <span class="price-pill">{escape(item["price_label"])}</span>' if item.get("price_label") else ""
        status = f'<span class="kind-pill">{escape(item.get("status", "active"))}</span>'
        cards.append(
            f"""
<article class="listing-card">
  <div class="card-topline">
    <div class="card-pill-group">
      <span class="kind-pill">{escape(item['kind'])}</span>
      {status}
    </div>{price}
  </div>
  <h3>{escape(item['name'])}</h3>
  <p>{escape(item['summary'])}</p>
  <ul class="tag-list">{tag_html}</ul>
  <a class="card-link" href="/AgentSkillsAndTools/{rel_href(item_page_path(item))}">View details</a>
</article>
"""
        )
    return "".join(cards)


def render_item_page(item: dict) -> str:
    links = item.get("links", {})
    paths = item.get("paths", {})
    action_html = render_action(item)
    path_lines = []
    for label, value in paths.items():
        path_lines.append(
            f'<li><span class="meta-label">{escape(label)}</span><code>{escape(value)}</code></li>'
        )
    extra_links = []
    for label, url in links.items():
        extra_links.append(
            f'<li><span class="meta-label">{escape(label)}</span><a href="{escape(url)}">{escape(url)}</a></li>'
        )
    tags = "".join(f'<li>{escape(tag)}</li>' for tag in item.get("tags", []))
    description = escape(item.get("description", item["summary"]))
    path_html = "".join(f"\n      {line}" for line in path_lines)
    extra_link_html = "".join(f"\n      {line}" for line in extra_links)
    return f"""
<section class="detail-hero">
  <p class="eyebrow">{escape(item['access'])} {escape(item['kind'])}</p>
  <h2>{escape(item['name'])}</h2>
  <p class="lede">{description}</p>
  {action_html}
</section>
<section class="detail-grid">
  <article class="content-card">
    <h3>Summary</h3>
    <p>{escape(item['summary'])}</p>
    <ul class="tag-list">{tags}</ul>
  </article>
  <article class="content-card">
    <h3>Manifest</h3>
    <ul class="meta-list">
      <li><span class="meta-label">id</span><code>{escape(item['id'])}</code></li>
      <li><span class="meta-label">status</span><code>{escape(item.get('status', 'active'))}</code></li>
      <li><span class="meta-label">manifest</span><code>{escape(item['_manifest'])}</code></li>{path_html}{extra_link_html}
    </ul>
  </article>
</section>
"""


def render_action(item: dict) -> str:
    links = item.get("links", {})
    if item["access"] == "free" and links.get("source_url"):
        return f'<p><a class="button primary" href="{escape(links["source_url"])}">View source</a></p>'
    if item["access"] == "premium" and links.get("marketing_url"):
        return f'<p><a class="button primary" href="{escape(links["marketing_url"])}">View on sundayj.github.io</a></p>'
    if links.get("docs_url"):
        return f'<p><a class="button secondary" href="{escape(links["docs_url"])}">View teaser docs</a></p>'
    return '<p class="muted">Add a source or marketing URL in the manifest to publish an external action.</p>'


def main() -> None:
    items = load_items()
    render_site(items)


if __name__ == "__main__":
    main()
