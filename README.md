# agent-skills

Universal agent skills by [AlexRadch](https://github.com/AlexRadch) — portable, OS-agnostic, and free of any local paths or tool-specific bindings. Each skill is a plain folder of markdown that any agent can read.

## Format

A skill is a directory with a `SKILL.md` file:

```markdown
---
name: my-skill
description: Use when <trigger>. <what it does>.
---

# My skill

Instructions...
```

- `name` — lowercase, hyphenated, matches the folder name.
- `description` — one line: when to use the skill and what it does. This is what an agent reads first to decide whether to load the skill.
- Supporting files (`references/`, `templates/`, `scripts/`, …) live next to `SKILL.md` and are linked from it.

## Skills

| Skill | What it does |
|---|---|
| [`eleventy-docs-map`](skills/eleventy-docs-map/) | Maps any Eleventy topic to its official docs markdown file, so answers come from upstream instead of memory. |

## Install

With [skills.sh](https://skills.sh):

```bash
npx skills add https://github.com/AlexRadch/agent-skills --skill eleventy-docs-map
```

Or just copy a skill folder into whatever directory your agent loads skills from.

## Maintaining `eleventy-docs-map`

The index in [`skills/eleventy-docs-map/references/docs-index.md`](skills/eleventy-docs-map/references/docs-index.md) is a snapshot of `src/docs/*.md` in [11ty/docs](https://github.com/11ty/docs). To refresh it:

1. List the current upstream files:
   ```bash
   gh api repos/11ty/docs/git/trees/HEAD?recursive=1 --jq '.tree[].path' | grep '^src/docs/.*\.md$'
   ```
2. Fetch each file's front matter (title and description) and rewrite the entries as `slug — page title: short excerpt`.
3. Update the topic count and snapshot date in the header.

## License

[MIT](LICENSE) © AlexRadch
