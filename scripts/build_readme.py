#!/usr/bin/env python3
"""Render README.md from catalog/catalog.json and catalog/index.json.

Python 3 standard library only. The output is deterministic for a given catalog, so the
script can run after every catalog sync and commit only when something changed.

Usage:
  python3 scripts/build_readme.py            # rewrite README.md in place
  python3 scripts/build_readme.py --check    # exit 1 if README.md is out of date

Per-entry notes that live only in the previous README (currently "renamed from owner/repo")
are carried over by reading the existing README before it is overwritten.
"""
import argparse
import json
import re
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/Aceop-001/lilis-kitchen"
DESC_LIMIT = 140

_EMOJI = re.compile(
    "["
    "\U0001F000-\U0001FAFF"  # pictographs, symbols, emoticons, transport, flags
    "\u2600-\u27BF"          # misc symbols and dingbats
    "\u2B00-\u2BFF"          # arrows, stars
    "\uFE0E\uFE0F\u200D"     # variation selectors, zero-width joiner
    "]"
)


_SHORTCODE = re.compile(r"(?<![\w/]):[a-z0-9_+-]+:(?![\w/])")


def strip_emoji(text):
    """Remove emoji characters and GitHub :shortcode: emoji."""
    text = _SHORTCODE.sub("", _EMOJI.sub("", text or ""))
    return re.sub(r"\s{2,}", " ", text).strip()


def format_stars(stars):
    if stars is None:
        return "n/a"
    if stars < 1000:
        return str(stars)
    for div, unit in ((1_000_000, "M"), (1_000, "k")):
        if stars >= div:
            value = f"{stars / div:.1f}".rstrip("0").rstrip(".")
            return f"{value}{unit}"


def format_time(iso):
    if not iso:
        return "unknown"
    dt = datetime.fromisoformat(iso)
    offset = dt.utcoffset()
    if offset is not None and offset.total_seconds() == 5.5 * 3600:
        zone = "IST"
    elif offset is not None and offset.total_seconds() == 0:
        zone = "UTC"
    else:
        zone = dt.strftime("UTC%z") if offset is not None else ""
    return f"{dt:%Y-%m-%d %H:%M} {zone}".strip()


def cell(text):
    """Make text safe for a single Markdown table cell."""
    return re.sub(r"\s+", " ", text or "").replace("|", "\\|").strip()


def truncate(text, limit=DESC_LIMIT):
    text = re.sub(r"\s+", " ", text or "").strip()
    if len(text) <= limit:
        return text
    return text[: limit - 1].rstrip() + "\u2026"


def slug(title):
    """GitHub heading anchor for a plain-text title."""
    return re.sub(r"[^\w\- ]", "", title.lower()).replace(" ", "-")


_RENAMED = re.compile(r"renamed from ([\w.-]+/[\w.-]+)")
_REPO_LINK = re.compile(r"\[([\w.-]+/[\w.-]+)\]\(https://github\.com/")


def carried_notes(old_readme):
    """Map repo name -> 'renamed from x/y' note found in a previous README (any layout)."""
    notes, current = {}, None
    for line in old_readme.splitlines():
        stripped = line.lstrip("#| ").lstrip("0123456789. ")
        link = _REPO_LINK.match(stripped)
        if link:
            current = link.group(1)
        match = _RENAMED.search(line)
        if match and current:
            notes[current] = f"renamed from {match.group(1)}"
    return notes


def group_categories(index, repos):
    """Ordered list of (title, description, [repos]); categories with the same plain title merge."""
    groups = {}
    for cat in index.get("categories", []):
        title = strip_emoji(cat["title"])
        g = groups.setdefault(title, {"description": "", "ids": set(), "repos": []})
        g["ids"].add(cat["id"])
        g["description"] = g["description"] or (cat.get("description") or "")
    for repo in repos:
        title = strip_emoji(repo["category"])
        g = groups.setdefault(title, {"description": "", "ids": set(), "repos": []})
        g["repos"].append(repo)
    out = []
    for title, g in groups.items():
        if g["repos"]:
            g["repos"].sort(key=lambda r: r["name"].lower())
            out.append((title, g["description"], g["repos"]))
    return out


def entry_flags(repo, notes):
    flags = []
    if repo.get("description_source") == "vault_note":
        flags.append("vault note")
    if repo.get("archived"):
        flags.append("archived")
    if repo.get("metadata_status") == "unavailable":
        flags.append("repository unavailable")
    if repo["name"] in notes:
        flags.append(notes[repo["name"]])
    return flags


def render(catalog, index, notes):
    repos = catalog["repositories"]
    groups = group_categories(index, repos)
    refreshed = format_time(catalog.get("metadata_refreshed"))
    total = len(repos)

    lines = [
        "# Lili's Kitchen",
        "",
        "A curated, categorized catalog of open-source GitHub projects, refreshed daily and published "
        "as a browsable index, a machine-readable JSON dataset, and an installable Agent Skill.",
        "",
        f"**{total} repositories** across **{len(groups)} categories**. Metadata last refreshed **{refreshed}**.",
        "",
        "[Categories](#categories) | [Catalog](#catalog) | [Agent Skill](#agent-skill) | "
        "[JSON data](#machine-readable-catalog) | [Contributing](#contributing)",
        "",
        "## Overview",
        "",
        "Thousands of useful projects are published on GitHub every year, and the good ones are easy "
        "to miss. Lili's Kitchen narrows that down: Grok Bot discovers candidate repositories, and this "
        "repository organizes them into a categorized vault that is easy to browse, search, and reuse.",
        "",
        "Coverage includes AI agents and agent skills, local model inference, retrieval and knowledge "
        "management, coding assistants, MCP servers, automation, databases, security, web frameworks, "
        "self-hosted infrastructure, and command-line utilities.",
        "",
        "| Goal | What it means here |",
        "| --- | --- |",
        "| Discover | Surface useful open-source projects across GitHub. |",
        "| Organize | Group every repository into a single, clearly scoped category. |",
        "| Maintain | Refresh stars, languages, and descriptions daily from GitHub. |",
        "| Reuse | Publish the collection as JSON and as an Agent Skill for tools and agents. |",
        "",
        "## Categories",
        "",
        "| # | Category | Repositories | Scope |",
        "| --: | --- | --: | --- |",
    ]
    for i, (title, desc, items) in enumerate(groups, 1):
        lines.append(f"| {i} | [{cell(title)}](#{slug(title)}) | {len(items)} | {cell(desc)} |")

    lines += [
        "",
        "## Using the catalog",
        "",
        "### Agent Skill",
        "",
        "The collection ships with an [Agent Skill](https://agentskills.io) at "
        "[`skills/lilis-kitchen/`](skills/lilis-kitchen/SKILL.md). An agent that needs a tool, library, "
        "framework, MCP server, or skill can search the catalog and return linked recommendations with "
        "description, language, and stars.",
        "",
        "Install for Claude Code, or any agent that reads Agent Skills folders:",
        "",
        "```bash",
        f"git clone {REPO_URL}.git",
        "mkdir -p ~/.claude/skills",
        "cp -r lilis-kitchen/skills/lilis-kitchen ~/.claude/skills/",
        "```",
        "",
        "Use `.claude/skills/` inside a project instead of `~/.claude/skills/` to scope it to that project. "
        "Then ask your agent, for example: \"Find a browser automation tool for my coding agent\" or "
        "\"Is there an MCP server for GitHub?\".",
        "",
        "### Command line",
        "",
        "The search script needs Python 3 and has no dependencies:",
        "",
        "```bash",
        'python3 skills/lilis-kitchen/scripts/search.py "ai agent framework" --limit 3',
        'python3 skills/lilis-kitchen/scripts/search.py "postgres" --category databases',
        "python3 skills/lilis-kitchen/scripts/search.py --list-categories",
        "```",
        "",
        "Add `--json` for machine-readable output, or `--source catalog/catalog.json` to search a local "
        "copy offline.",
        "",
        "### Machine-readable catalog",
        "",
        "| File | Contents |",
        "| --- | --- |",
        "| [`catalog/catalog.json`](catalog/catalog.json) | Every repository with category, description, language, stars, and status. |",
        "| [`catalog/index.json`](catalog/index.json) | Category list with counts and the path of each category file. |",
        "| [`catalog/categories/`](catalog/categories/) | One JSON file per category, for agents that fetch only what they need. |",
        "",
        "### Limitations",
        "",
        "- Search is keyword based with a small synonym table, not semantic.",
        "- Results cover only this curated collection, not all of GitHub.",
        "- Star counts are a daily snapshot and are rounded (28,997 is stored as 29,000).",
        "- The skill recommends projects and never installs them. There is no hosted API or MCP server.",
        "",
        "## How the catalog is maintained",
        "",
        "1. Grok Bot discovers candidate repositories and adds them to the vault.",
        "2. A daily run refreshes GitHub metadata and regenerates the JSON files in `catalog/`.",
        "3. [`scripts/build_readme.py`](scripts/build_readme.py) renders this README from the catalog. "
        "A GitHub Actions workflow re-runs it after every sync and commits only when the output changes.",
        "",
        "Descriptions come from GitHub. Entries marked *vault note* use the vault's own summary because "
        "the repository has none. Long descriptions are shortened to fit the tables.",
        "",
        "## Catalog",
        "",
    ]

    for title, desc, items in groups:
        lines += [f"### {title}", ""]
        if desc:
            lines += [desc, ""]
        lines += [
            "| Repository | Description | Language | Stars |",
            "| --- | --- | --- | --: |",
        ]
        for repo in items:
            text = truncate(strip_emoji(repo.get("description")) or "No description available.")
            flags = entry_flags(repo, notes)
            if flags:
                text += " " + " ".join(f"*({f})*" for f in flags)
            name = f"[{repo['name']}]({repo['url']})"
            lines.append(
                f"| {name} | {cell(text)} | {cell(repo.get('language') or 'n/a')} | {format_stars(repo.get('stars'))} |"
            )
        lines += ["", "[Back to categories](#categories)", ""]

    lines += [
        "## Contributing",
        "",
        "Know a useful open-source repository that belongs here? See [CONTRIBUTING.md](CONTRIBUTING.md) "
        "for how to suggest one.",
        "",
    ]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="exit 1 if README.md is out of date")
    ap.add_argument("--root", type=Path, default=ROOT)
    args = ap.parse_args()

    catalog = json.loads((args.root / "catalog/catalog.json").read_text(encoding="utf-8"))
    index = json.loads((args.root / "catalog/index.json").read_text(encoding="utf-8"))
    readme = args.root / "README.md"
    old = readme.read_text(encoding="utf-8") if readme.exists() else ""
    new = render(catalog, index, carried_notes(old))

    if args.check:
        if old != new:
            print("README.md is out of date; run python3 scripts/build_readme.py", file=sys.stderr)
            return 1
        print("README.md is up to date")
        return 0
    if old != new:
        readme.write_text(new, encoding="utf-8")
        print(f"README.md updated ({len(catalog['repositories'])} repositories)")
    else:
        print("README.md already up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
