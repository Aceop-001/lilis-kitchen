import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import build_readme as br  # noqa: E402


def repo(name, category, **kw):
    base = {"name": name, "url": f"https://github.com/{name}", "category": category,
            "category_id": "x", "description": "A tool.", "description_source": "github",
            "language": "Python", "stars": 1200, "archived": False, "metadata_status": "live"}
    base.update(kw)
    return base


class Formatting(unittest.TestCase):
    def test_strip_emoji(self):
        self.assertEqual(br.strip_emoji("\U0001F916 AI agents"), "AI agents")
        self.assertEqual(br.strip_emoji("\u26A1 Automation"), "Automation")
        self.assertEqual(br.strip_emoji("\U0001F5FD Digital independence"), "Digital independence")
        self.assertEqual(br.strip_emoji(":rocket: Fast \U0001F917 models"), "Fast models")
        self.assertEqual(br.strip_emoji("see https://x.io:8080/a"), "see https://x.io:8080/a")

    def test_stars(self):
        cases = {None: "n/a", 972: "972", 1000: "1k", 1600: "1.6k", 43400: "43.4k",
                 25000: "25k", 1_200_000: "1.2M"}
        for value, expected in cases.items():
            self.assertEqual(br.format_stars(value), expected)

    def test_time(self):
        self.assertEqual(br.format_time("2026-12-03T05:33:43+05:30"), "2026-12-03 05:33 IST")
        self.assertEqual(br.format_time("2026-12-03T05:33:43+00:00"), "2026-12-03 05:33 UTC")

    def test_cell_escapes_pipes_and_newlines(self):
        self.assertEqual(br.cell("a | b\nc"), "a \\| b c")

    def test_slug(self):
        self.assertEqual(br.slug("APIs, MCP servers, and integrations"), "apis-mcp-servers-and-integrations")


class Rendering(unittest.TestCase):
    def test_duplicate_categories_merge_and_flags_render(self):
        index = {"categories": [
            {"id": "09-sec", "title": "\U0001F510 Security", "description": "Security tools."},
            {"id": "9-sec", "title": "\U0001F4C1 Security", "description": ""},
        ]}
        catalog = {"metadata_refreshed": "2026-12-03T05:33:43+05:30", "repositories": [
            repo("b/two", "\U0001F4C1 Security", archived=True),
            repo("a/one", "\U0001F510 Security", description_source="vault_note"),
        ]}
        out = br.render(catalog, index, {"a/one": "renamed from old/one"})
        self.assertIn("across **1 categories**", out)
        self.assertLess(out.index("[a/one]"), out.index("[b/two]"))
        self.assertIn("*(vault note)* *(renamed from old/one)*", out)
        self.assertIn("*(archived)*", out)

    def test_carried_notes_from_both_layouts(self):
        old = ("### 23. [NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)\n\n"
               "Desc *(renamed from nvidia/flare-local-inference)*\n"
               "| [x/y](https://github.com/x/y) | Desc *(renamed from z/y)* | Go | 5 |\n")
        self.assertEqual(br.carried_notes(old), {
            "NVIDIA/hyperflare-inference": "renamed from nvidia/flare-local-inference",
            "x/y": "renamed from z/y"})


class RepositoryReadme(unittest.TestCase):
    def test_readme_is_current_and_emoji_free(self):
        catalog = json.loads((ROOT / "catalog/catalog.json").read_text(encoding="utf-8"))
        index = json.loads((ROOT / "catalog/index.json").read_text(encoding="utf-8"))
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual(readme, br.render(catalog, index, br.carried_notes(readme)))
        self.assertIsNone(br._EMOJI.search(readme))
        self.assertIsNone(br._SHORTCODE.search(readme))
        for entry in catalog["repositories"]:
            self.assertIn(f"[{entry['name']}]({entry['url']})", readme)


if __name__ == "__main__":
    unittest.main()
