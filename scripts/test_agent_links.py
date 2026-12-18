#!/usr/bin/env python3
"""Check release-specific knowledge navigation without network access or a CLI checkout."""

import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"
LINK = re.compile(r"\]\(([^)\s]+)\)")
RESERVED = {"index.md", "log.md"}
BRANCHES = ("0.16.1",)


class AgentLinkTests(unittest.TestCase):
    def test_knowledge_navigation_keeps_selected_branch(self):
        sources = [*sorted(KNOWLEDGE.rglob("*.md")), KNOWLEDGE / "llms.txt"]
        for branch in BRANCHES:
            base = f"https://raw.githubusercontent.com/scc-digitalhub/docs/{branch}/"
            for source in sources:
                source_url = base + source.relative_to(ROOT).as_posix()
                for target in LINK.findall(source.read_text(encoding="utf-8")):
                    if target.startswith("/-/"):
                        continue  # Illustrative Console routes are not knowledge references.
                    if urlsplit(target).scheme:
                        self.assertFalse(target.startswith("https://raw.githubusercontent.com/scc-digitalhub/docs/"))
                        continue  # Links to other repositories are not knowledge references.
                    with self.subTest(branch=branch, source=source.relative_to(ROOT), target=target):
                        self.assertNotIn("{{DOCS}}", target)
                        self.assertNotIn("<%DOCS%>", target)
                        self.assertFalse(target.startswith("/"), "use relative links: raw fetches resolve / to the host")
                        resolved = urljoin(source_url, target)
                        self.assertTrue(resolved.startswith(base + "knowledge/"), resolved)
                        relative = unquote(urlsplit(resolved).path.removeprefix(f"/scc-digitalhub/docs/{branch}/"))
                        self.assertTrue((ROOT / relative).exists(), relative)

    def test_llms_catalog_covers_knowledge_pages(self):
        catalog = (KNOWLEDGE / "llms.txt").read_text(encoding="utf-8")
        for source in sorted(KNOWLEDGE.rglob("*.md")):
            if source.name in RESERVED:
                continue
            relative = source.relative_to(KNOWLEDGE).as_posix()
            with self.subTest(page=relative):
                self.assertIn(f"]({relative})", catalog)


if __name__ == "__main__":
    unittest.main()
