# FIX256 blog content feed

Approved, published blog posts for https://www.fix256.com/blog.

This repo is the content store. The site reads it server-side. Do not put drafts, internal notes, or secrets here.

## Layout

- `posts/<slug>.md`: approved post, with frontmatter for title, slug, date, description, and sources.
- `posts.json`: index of published posts, newest first.
- `posts-json/<slug>.json`: one post, including markdown and rendered HTML.
- `posts-html/<slug>.html`: rendered article body, including the table, sources list, and call link.
- `build_feed.py`: regenerates the index and the per-post JSON and HTML.

## Feed URLs

- Index: https://raw.githubusercontent.com/mindtrip101/fix256-blog-content/main/posts.json
- Post JSON: https://raw.githubusercontent.com/mindtrip101/fix256-blog-content/main/posts-json/<slug>.json
- Post HTML: https://raw.githubusercontent.com/mindtrip101/fix256-blog-content/main/posts-html/<slug>.html

Raw GitHub URLs send `Cache-Control: max-age=300`, so a new post can take up to about 5 minutes to appear. No GitHub Actions and no paid service are required.

## Publishing

Bots may add a post only after Greg approves that exact text.

```bash
/workspace/fix256-blog-feed/publish.sh \
  --source /path/to/approved.md \
  --slug example-slug \
  --date 2026-12-30 \
  --description "Meta description Greg approved." \
  --approval "Greg's own approval words" \
  --push
```

The script refuses to run without `--approval`, refuses to overwrite an existing slug, drops the known draft notes, and regenerates the index. Without `--push`, it only writes files locally.
