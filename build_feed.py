#!/usr/bin/env python3
"""Regenerate posts.json and per-post JSON/HTML from posts/*.md."""
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
POSTS = ROOT / "posts"
JSON_DIR = ROOT / "posts-json"
HTML_DIR = ROOT / "posts-html"
RAW = "https://raw.githubusercontent.com/mindtrip101/fix256-blog-content/main"
CTA_URL = "https://calendar.app.google/jJf25UeTNo1npcAT9"


def parse_frontmatter(text: str):
    if not text.startswith("---\n"):
        raise SystemExit("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end < 0:
        raise SystemExit("unterminated frontmatter")
    raw = text[4:end]
    body = text[end + 5 :]
    if body.startswith("\n"):
        body = body[1:]
    data = {}
    sources = []
    current = None
    for line in raw.splitlines():
        if line.startswith("  - "):
            if current is None:
                raise SystemExit("source item outside sources")
            current.append(line[4:])
            continue
        if line.startswith("    "):
            if not current:
                raise SystemExit("bad source continuation")
            current[-1] += "\n" + line[4:]
            continue
        if ":" not in line:
            raise SystemExit(f"bad frontmatter line: {line}")
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if key == "sources":
            data["sources"] = sources
            current = sources
            continue
        current = None
        if val.startswith('"') and val.endswith('"'):
            val = json.loads(val)
        data[key] = val
    parsed_sources = []
    for item in sources:
        fields = {}
        for part in item.splitlines():
            k, v = part.split(":", 1)
            v = v.strip()
            if v.startswith('"') and v.endswith('"'):
                v = json.loads(v)
            fields[k.strip()] = v
        parsed_sources.append(fields)
    data["sources"] = parsed_sources
    return data, body


def link_bare_urls(html: str) -> str:
    def repl(m):
        url = m.group(0)
        trail = ""
        while url and url[-1] in ".,);":
            trail = url[-1] + trail
            url = url[:-1]
        return f'<a href="{url}">{url}</a>{trail}'

    # Only link URLs that are not already inside an href or anchor text.
    parts = re.split(r"(<a\b[^>]*>.*?</a>)", html, flags=re.I | re.S)
    out = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            out.append(part)
        else:
            out.append(re.sub(r"https?://[^\s<]+", repl, part))
    return "".join(out)


def render_html(body: str) -> str:
    html = markdown.markdown(
        body,
        extensions=["tables", "sane_lists"],
        output_format="html",
    )
    return link_bare_urls(html).strip() + "\n"


def main():
    JSON_DIR.mkdir(exist_ok=True)
    HTML_DIR.mkdir(exist_ok=True)
    posts = []
    seen = set()
    for path in sorted(POSTS.glob("*.md")):
        meta, body = parse_frontmatter(path.read_text(encoding="utf-8"))
        slug = meta["slug"]
        if path.stem != slug:
            raise SystemExit(f"{path.name} does not match slug {slug}")
        if slug in seen:
            raise SystemExit(f"duplicate slug {slug}")
        seen.add(slug)
        for key in ("title", "slug", "date", "description"):
            if not meta.get(key):
                raise SystemExit(f"{path.name} missing {key}")
        html = render_html(body)
        record = {
            "title": meta["title"],
            "slug": slug,
            "date": meta["date"],
            "description": meta["description"],
            "path": f"/blog/{slug}",
            "sources": meta.get("sources", []),
            "cta_url": CTA_URL,
            "markdown": body if body.endswith("\n") else body + "\n",
            "html": html,
        }
        (JSON_DIR / f"{slug}.json").write_text(
            json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        (HTML_DIR / f"{slug}.html").write_text(html, encoding="utf-8")
        posts.append(
            {
                "title": record["title"],
                "slug": slug,
                "date": record["date"],
                "description": record["description"],
                "path": record["path"],
                "sources": record["sources"],
                "markdown_url": f"{RAW}/posts/{slug}.md",
                "json_url": f"{RAW}/posts-json/{slug}.json",
                "html_url": f"{RAW}/posts-html/{slug}.html",
            }
        )
    posts.sort(key=lambda p: (p["date"], p["slug"]), reverse=True)
    index = {
        "site": "https://www.fix256.com",
        "feed": f"{RAW}/posts.json",
        "generated_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "posts": posts,
    }
    (ROOT / "posts.json").write_text(
        json.dumps(index, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    # Drop generated files whose markdown source is gone.
    for folder, suffix in ((JSON_DIR, ".json"), (HTML_DIR, ".html")):
        for f in folder.glob(f"*{suffix}"):
            if f.stem not in seen:
                f.unlink()
    print(f"indexed {len(posts)} post(s)")


if __name__ == "__main__":
    main()
