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

The index in [`skills/eleventy-docs-map/references/docs-index.md`](skills/eleventy-docs-map/references/docs-index.md) is generated from [11ty/docs](https://github.com/11ty/docs) by [`scripts/update-docs-index.py`](scripts/update-docs-index.py) (dry-run by default, `--apply` writes). `.github/workflows/update-docs-index.yml` regenerates it daily, bumps the skill's patch version when the index changed, and commits the result back to `main`; an unchanged run is a no-op. The skills.sh catalog picks repository changes up on its own recrawl.

## License

[MIT](LICENSE) © AlexRadch
