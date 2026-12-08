---
name: eleventy-docs-map
description: "Use when doing Eleventy work: official docs map."
version: 1.0.0
---

# Eleventy docs map

The official Eleventy docs are markdown files in the `11ty/docs` repository; the website is generated from them. Read the markdown directly instead of scraping the site.

| What | Where |
|---|---|
| Site page | `https://www.11ty.dev/docs/<slug>/` |
| Repo | `https://github.com/11ty/docs` → `src/docs/<slug>.md` |
| Raw markdown | `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md` |

Nested topics keep their path: `plugins/images` → `src/docs/plugins/images.md`, URL `/docs/plugins/images/`.

## Procedure

1. Find the slug in [references/docs-index.md](references/docs-index.md) (152 topics), or list the repo:
   `gh api repos/11ty/docs/git/trees/HEAD?recursive=1 --jq '.tree[].path' | grep '^src/docs/.*\.md$'`
2. Read the raw markdown: `web_extract` on the raw URL, or `gh api repos/11ty/docs/contents/src/docs/<slug>.md --jq .content | base64 -d`.
3. Answer from that file and cite the site URL.

Done when the question is answered from the upstream file, not from memory.

## Unknown slug

Slugs are kebab-case topic names (`permalinks`, `pagination`, `data-cascade`, `plugins/images`). When the topic is unclear, search the repo content: `gh search code --repo 11ty/docs "<term>"`, then read the file it points to.
