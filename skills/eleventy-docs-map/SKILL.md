---
name: eleventy-docs-map
description: "Use when working on Eleventy (11ty): finding the official docs for a topic, plugin, config option, filter, shortcode or template feature, or checking how something works in current Eleventy. Maps the topic to its markdown source in the 11ty/docs repository and answers from that file instead of memory."
version: 1.1.0
---

# Eleventy docs map

The official Eleventy docs are markdown files in the `11ty/docs` repository; the website is generated from them. Read the markdown source directly.

| What | Where |
|---|---|
| Site page | `https://www.11ty.dev/docs/<slug>/` |
| Repo | `https://github.com/11ty/docs` → `src/docs/<slug>.md` |
| Raw markdown | `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md` |

Nested topics keep their path: `plugins/images` → `src/docs/plugins/images.md`, URL `/docs/plugins/images/`.

## Procedure

1. Resolve the slug. Look it up in [references/docs-index.md](references/docs-index.md) first; when it is not there, list the repo:
   `gh api repos/11ty/docs/git/trees/HEAD?recursive=1 --jq '.tree[].path' | grep '^src/docs/.*\.md$'`
2. Read `src/docs/<slug>.md` from the raw URL with your web fetch tool or `curl`, or via `gh api repos/11ty/docs/contents/src/docs/<slug>.md --jq .content | base64 -d`.
3. Answer from that file and cite the site URL.

Done when every claim in the answer traces to the upstream markdown file, not to memory.

## Unknown slug

Slugs are kebab-case topic names (`permalinks`, `pagination`, `data-cascade`, `plugins/images`). When the topic is unclear, search the repo content: `gh search code --repo 11ty/docs "<term>"`, then read the file it points to.
