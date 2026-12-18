#!/usr/bin/env python3
"""Check that knowledge/ is a conformant OKF v0.2 bundle and follows the rules of CONTRIBUTING-knowledge.md."""

import re
import unicodedata
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"
RESERVED = {"index.md", "log.md"}

TYPES = {"entity", "runtime", "platform", "cli-reference", "sdk"}
KEYS = {"type", "title", "description", "tags", "status", "sources", "generated", "verified"}
STATUSES = {"draft", "stable", "deprecated"}

FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
LINK = re.compile(r"\]\(([^)\s]+)\)")
ENTRY = re.compile(r"^\* \[[^\]]+\]\(([^)\s]+)\)( - .+)?$")
ACTOR = re.compile(r"^(human:\S+|process:\S+|[^\s:/]+/\S+)$")
TIMESTAMP = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2}(\.\d+)?)?(Z|[+-]\d{2}:\d{2})$")


class _Loader(yaml.SafeLoader):
    pass


_Loader.yaml_implicit_resolvers = {
    c: [r for r in rs if r[0] != "tag:yaml.org,2002:timestamp"]
    for c, rs in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def split(path: Path) -> tuple[dict | None, str]:
    text = path.read_text(encoding="utf-8")
    m = FRONT.match(text)
    if not m:
        return None, text
    return yaml.load(m.group(1), Loader=_Loader), text[m.end():]


def concepts() -> list[Path]:
    return sorted(p for p in KNOWLEDGE.rglob("*.md") if p.name not in RESERVED)


def outside_fences(body: str):
    fence = None
    for line in body.split("\n"):
        m = FENCE.match(line)
        if m:
            tok = m.group(1)
            if fence is None:
                fence = tok
            elif tok[0] == fence[0] and len(tok) >= len(fence) and line.strip() == tok:
                fence = None
            continue
        if fence is None:
            yield line


def slugify(heading: str) -> str:
    """The MkDocs (Python-Markdown toc) slug of a heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = re.sub(r"<[^>]+>", "", text)
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = re.sub(r"[^\w\s-]", "", text).strip().lower()
    return re.sub(r"[-\s]+", "-", text)


def anchors(path: Path) -> set[str]:
    seen: dict[str, int] = {}
    out = set()
    for line in outside_fences(split(path)[1]):
        h = HEADING.match(line)
        if h:
            slug = slugify(h.group(2))
            n = seen.get(slug, 0)
            seen[slug] = n + 1
            out.add(slug if n == 0 else f"{slug}_{n}")
    return out


class OkfConformanceTests(unittest.TestCase):
    def test_concepts_have_front_matter(self):
        for path in concepts():
            with self.subTest(page=path.relative_to(KNOWLEDGE).as_posix()):
                fm, _ = split(path)
                self.assertIsInstance(fm, dict, "missing or unparseable front matter")
                self.assertIn(fm.get("type"), TYPES)
                for key in ("title", "description"):
                    self.assertIsInstance(fm.get(key), str)
                    self.assertTrue(fm[key].strip(), key)
                self.assertLessEqual(set(fm), KEYS, "unknown keys")
                if "tags" in fm:
                    self.assertIsInstance(fm["tags"], list)
                    self.assertTrue(all(isinstance(t, str) for t in fm["tags"]))

    def test_listings(self):
        for index in sorted(KNOWLEDGE.rglob("index.md")):
            folder = index.parent
            with self.subTest(listing=index.relative_to(KNOWLEDGE).as_posix()):
                fm, body = split(index)
                if folder == KNOWLEDGE:
                    self.assertEqual(fm, {"okf_version": "0.2"})
                else:
                    self.assertIsNone(fm, "a listing has no front matter")
                listed = set()
                for line in body.splitlines():
                    if not line.strip() or line.startswith("# "):
                        continue
                    m = ENTRY.match(line)
                    self.assertIsNotNone(m, f"not a listing entry: {line}")
                    target = unquote(m.group(1))
                    self.assertTrue((folder / target).exists(), target)
                    listed.add((folder / target).resolve())
                for p in folder.glob("*.md"):
                    if p.name not in RESERVED:
                        self.assertIn(p.resolve(), listed, f"not listed: {p.name}")
                for sub in folder.iterdir():
                    if sub.is_dir() and any(sub.rglob("*.md")):
                        self.assertIn((sub / "index.md").resolve(), listed, f"not listed: {sub.name}/")

    def test_lifecycle(self):
        for path in concepts():
            fm, body = split(path)
            with self.subTest(page=path.relative_to(KNOWLEDGE).as_posix()):
                status = fm.get("status", "stable")
                self.assertIn(status, STATUSES)
                if status != "deprecated":
                    continue
                lines = [line for line in outside_fences(body) if line.strip()]
                self.assertEqual(lines[0], "# Deprecated", "a deprecated page starts with # Deprecated")
                section = []
                for line in lines[1:]:
                    if line.startswith("# "):
                        break
                    section.append(line)
                targets = [t for t in LINK.findall("\n".join(section)) if not urlsplit(t).scheme]
                self.assertTrue(targets, "# Deprecated links the page to read instead")
                for t in targets:
                    self.assertTrue((path.parent / unquote(t.split("#")[0])).exists(), t)

    def test_trust_and_provenance(self):
        for path in concepts():
            fm, _ = split(path)
            with self.subTest(page=path.relative_to(KNOWLEDGE).as_posix()):
                if "generated" in fm:
                    self.assertRegex(str(fm["generated"].get("by", "")), ACTOR)
                    if "at" in fm["generated"]:
                        self.assertRegex(str(fm["generated"]["at"]), TIMESTAMP)
                if "verified" in fm:
                    events = fm["verified"] if isinstance(fm["verified"], list) else [fm["verified"]]
                    for e in events:
                        self.assertRegex(str(e.get("by", "")), ACTOR)
                        self.assertRegex(str(e.get("at", "")), TIMESTAMP)
                ids = []
                for s in fm.get("sources", []):
                    self.assertTrue(s.get("resource"), "a source names its resource")
                    if "id" in s:
                        ids.append(s["id"])
                self.assertEqual(len(ids), len(set(ids)), "duplicate source ids")

    def test_headings(self):
        for path in concepts():
            fm, body = split(path)
            with self.subTest(page=path.relative_to(KNOWLEDGE).as_posix()):
                for line in outside_fences(body):
                    h = HEADING.match(line)
                    if not h:
                        continue
                    self.assertNotRegex(h.group(2), r"^\d+(\.\d+)*\.?\s", "no numbering in headings")
                    self.assertNotEqual(h.group(2), fm["title"], "the title is in the front matter, not the body")

    def test_anchors_resolve(self):
        for path in [*sorted(KNOWLEDGE.rglob("*.md"))]:
            for target in LINK.findall(path.read_text(encoding="utf-8")):
                if urlsplit(target).scheme or target.startswith("/-/") or "#" not in target:
                    continue
                file, anchor = target.split("#", 1)
                dest = (path.parent / unquote(file)).resolve() if file else path.resolve()
                with self.subTest(source=path.relative_to(KNOWLEDGE).as_posix(), target=target):
                    self.assertTrue(dest.exists(), file)
                    self.assertIn(anchor, anchors(dest))

    def test_client_commands_only_in_cli_reference(self):
        """Pages name core operations; only cli-reference pages say how the dhcli client performs them."""
        for path in concepts():
            fm, body = split(path)
            if fm.get("type") == "cli-reference":
                continue
            with self.subTest(page=path.relative_to(KNOWLEDGE).as_posix()):
                text = yaml.safe_dump({k: fm.get(k) for k in ("title", "description", "tags")}) + body
                self.assertNotIn("dhcli", text)

    def test_log(self):
        for log in sorted(KNOWLEDGE.rglob("log.md")):
            with self.subTest(log=log.relative_to(KNOWLEDGE).as_posix()):
                for line in outside_fences(split(log)[1]):
                    if line.startswith("## "):
                        self.assertRegex(line, r"^## \d{4}-\d{2}-\d{2}$")


if __name__ == "__main__":
    unittest.main()
