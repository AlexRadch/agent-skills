---
name: eleventy-docs-map
description: "Use when working on Eleventy (11ty): finding the official docs for a topic, plugin, config option, filter, shortcode or template feature, or checking how something works in current Eleventy. Maps the topic to its markdown source in the 11ty/docs repository and answers from that file instead of memory."
version: 1.2.0
---

# Eleventy docs map

The official Eleventy docs are markdown files in the `11ty/docs` repository; the website is generated from them. Read the markdown source directly.

| What | Where |
|---|---|
| Site page | `https://www.11ty.dev/docs/<slug>/` |
| Repo | `https://github.com/11ty/docs` → `src/docs/<slug>.md` or `src/docs/<slug>.webc` |
| Raw markdown | `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md` |
| Raw WebC page | `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.webc` |

Nested topics keep their path: `plugins/image-js` → `src/docs/plugins/image-js.md`, URL `/docs/plugins/image-js/`.

## Procedure

1. Resolve the slug. Look it up in [references/docs-index.md](references/docs-index.md) first; when it is not there, list the repo:
   `gh api repos/11ty/docs/git/trees/HEAD?recursive=1 --jq '.tree[].path' | grep -E '^src/docs/.*\.(md|webc)$'`
2. Read the page source: `<slug>.md` is markdown, `<slug>.webc` is a WebC component (frontmatter, then HTML with Eleventy tags) — both are plain text, read the whole file. Fetch the raw URL with your web fetch tool or `curl`, or via `gh api repos/11ty/docs/contents/src/docs/<slug>.md --jq .content | base64 -d`, swapping `.md` for `.webc` when that is the file.
3. Answer from that file and cite the site URL.

Done when every claim in the answer traces to the upstream source file, not to memory.

## Unknown slug

Slugs are kebab-case topic names (`permalinks`, `pagination`, `data-cascade`, `plugins/image-js`). When the topic is unclear, search the repo content: `gh search code --repo 11ty/docs "<term>"`, then read the file it points to.

Some pages are `.webc` components rather than markdown (`images`, `javascript-runtime`, `single-page-applications`); the index lists them in its own section. When a topic seems missing from both, list the repo tree without the extension filter before concluding it is absent.
