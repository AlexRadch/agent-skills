#!/usr/bin/env python3
"""Regenerate the Eleventy docs index from the 11ty/docs repository.

Dry-run by default: prints a summary and a diff. Pass --apply to write the file.

Requires the GitHub CLI (`gh`), authenticated. In GitHub Actions the workflow
token is exported as GH_TOKEN and the runner ships `gh` preinstalled.
"""

from __future__ import annotations

import argparse
import base64
import difflib
import json
import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

DOCS_REPO = "11ty/docs"
DOCS_REF = "HEAD"

SOURCE_EXTS = (".md", ".webc")
INDEX_PATH = (
    Path(__file__).resolve().parents[1]
    / "skills"
    / "eleventy-docs-map"
    / "references"
    / "docs-index.md"
)

HEADER = """# Eleventy docs topic index

Snapshot of `src/docs/` in https://github.com/11ty/docs.
URL for a slug: `https://www.11ty.dev/docs/<slug>/`; source: `https://raw.githubusercontent.com/11ty/docs/main/src/docs/<slug>.md` (or `.webc`).

Each entry is `slug (source extension) — page title[: short excerpt from the page metadata]`.
"""

TAG_RE = re.compile(r"<[^>]+>")


def gh(args: list[str], gh_bin: str, retries: int = 3) -> str:
    """Run a gh command, retrying transient failures."""
    last: Exception | None = None
    for attempt in range(retries):
        try:
            out = subprocess.run(
                [gh_bin, *args],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                check=True,
            )
            return out.stdout
        except subprocess.CalledProcessError as exc:  # noqa: PERF203
            last = exc
            if attempt < retries - 1:
                time.sleep(2 * (attempt + 1))
    raise RuntimeError(f"gh {' '.join(args)} failed: {last}")


def list_sources(gh_bin: str) -> list[str]:
    tree = json.loads(
        gh(["api", f"repos/{DOCS_REPO}/git/trees/{DOCS_REF}?recursive=1"], gh_bin)
    )
    return sorted(
        item["path"]
        for item in tree["tree"]
        if item["type"] == "blob"
        and item["path"].startswith("src/docs/")
        and item["path"].endswith(SOURCE_EXTS)
    )


def fetch_source(path: str, gh_bin: str) -> tuple[str, str]:
    payload = json.loads(gh(["api", f"repos/{DOCS_REPO}/contents/{path}"], gh_bin))
    text = base64.b64decode(payload["content"]).decode("utf-8", "replace")
    return path, text


def split_frontmatter(text: str) -> tuple[str, str, str]:
    """Return (language tag, frontmatter, body). Empty tag = plain YAML."""
    match = re.match(
        r"^---([A-Za-z0-9_-]*)[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)",
        text,
        re.S,
    )
    if not match:
        return "", "", text
    return match.group(1), match.group(2), text[match.end() :]


def unquote(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def parse_yaml_lite(frontmatter: str) -> dict:
    """Parse the flat/nested key-value subset used by Eleventy frontmatter."""
    root: dict = {}
    stack: list[tuple[int, dict]] = [(-1, root)]
    for raw in frontmatter.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        match = re.match(r"^(\s*)([A-Za-z0-9_.-]+):\s*(.*)$", raw)
        if not match:
            continue
        indent = len(match.group(1))
        key, value = match.group(2), match.group(3).strip()
        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if value == "":
            child: dict = {}
            parent[key] = child
            stack.append((indent, child))
        else:
            parent[key] = unquote(value)
    return root


def parse_js_frontmatter(frontmatter: str) -> dict:
    """Best-effort extraction of string fields from `---js` frontmatter."""
    nav: dict = {}
    for match in re.finditer(r"(\w+):\s*[\"']([^\"']*)[\"']", frontmatter):
        nav.setdefault(match.group(1), match.group(2))
    return {"eleventyNavigation": nav}


def clean(value: str | None) -> str:
    text = TAG_RE.sub("", value or "")
    return re.sub(r"\s+", " ", text).strip()


def title_and_excerpt(frontmatter: dict, body: str) -> tuple[str, str]:
    nav = frontmatter.get("eleventyNavigation")
    if not isinstance(nav, dict):
        nav = {}
    title = (
        clean(nav.get("title"))
        or clean(frontmatter.get("pageTitle"))
        or clean(frontmatter.get("searchTitle"))
        or clean(frontmatter.get("tiptitle"))
        or clean(nav.get("key"))
        or clean(frontmatter.get("title"))
    )
    if not title:
        match = re.search(r"^#\s+(.+)$", body, re.M) or re.search(
            r"<h1[^>]*>(.*?)</h1>", body, re.S
        )
        if match:
            title = clean(match.group(1))
    excerpt = clean(nav.get("excerpt")) or clean(frontmatter.get("excerpt"))
    return title, excerpt


def build_entry(path: str, text: str) -> tuple[str, str]:
    slug = path.removeprefix("src/docs/").rsplit(".", 1)[0]
    ext = path.rsplit(".", 1)[1]
    lang, frontmatter, body = split_frontmatter(text)
    if lang == "js":
        parsed = parse_js_frontmatter(frontmatter)
    else:
        parsed = parse_yaml_lite(frontmatter)
    title, excerpt = title_and_excerpt(parsed, body)
    if title and excerpt:
        description = f"{title}: {excerpt}"
    else:
        description = title or excerpt
    line = f"- {slug} ({ext})"
    if description:
        line += f" — {description}"
    return slug, line


def render(entries: dict[str, str]) -> str:
    top = [(slug, line) for slug, line in entries.items() if "/" not in slug]
    groups: dict[str, list[tuple[str, str]]] = {}
    for slug, line in entries.items():
        if "/" in slug:
            groups.setdefault(slug.split("/")[0], []).append((slug, line))

    lines = [HEADER.rstrip("\n"), "", "## Top-level topics", ""]
    lines.extend(line for _, line in sorted(top))
    lines.extend(["", "## Nested topics", ""])
    for group in sorted(groups):
        lines.extend([f"### {group}", ""])
        lines.extend(line for _, line in sorted(groups[group]))
        lines.append("")
    while lines and lines[-1] == "":
        lines.pop()
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="write the index file")
    parser.add_argument(
        "--gh-bin",
        default=os.environ.get("GH_BIN", "gh"),
        help="path to the gh executable (default: gh from PATH)",
    )
    parser.add_argument(
        "--diff-lines", type=int, default=40, help="diff lines to print in dry-run"
    )
    args = parser.parse_args()

    paths = list_sources(args.gh_bin)
    with ThreadPoolExecutor(max_workers=8) as pool:
        fetched = list(pool.map(lambda path: fetch_source(path, args.gh_bin), paths))

    entries: dict[str, str] = {}
    for path, text in fetched:
        slug, line = build_entry(path, text)
        entries[slug] = line

    new_text = render(entries)
    old_text = INDEX_PATH.read_text(encoding="utf-8") if INDEX_PATH.exists() else ""

    md = sum(1 for path in paths if path.endswith(".md"))
    webc = sum(1 for path in paths if path.endswith(".webc"))
    print(f"{len(entries)} topics: {md} md, {webc} webc")

    if new_text == old_text.replace("\r\n", "\n"):
        print("Index is up to date.")
        return 0

    diff = list(
        difflib.unified_diff(
            old_text.splitlines(),
            new_text.splitlines(),
            fromfile=str(INDEX_PATH),
            tofile="regenerated",
            lineterm="",
        )
    )
    for line in diff[: args.diff_lines]:
        print(line)
    if len(diff) > args.diff_lines:
        print(f"... {len(diff) - args.diff_lines} more diff lines")

    if not args.apply:
        print("Dry run: nothing written. Use --apply to update the index.")
        return 0

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(INDEX_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(new_text)
    print(f"Wrote {INDEX_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
