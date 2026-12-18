"""Static checks of the generated SDK reference in sdk/docs.

They need neither griffe nor the network: they check that the committed pages
are consistent, not that they are up to date (that is
``generate_sdk_reference.py --check``).

    python -m unittest scripts/test_sdk_reference.py
"""

import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import generate_sdk_reference as gen  # noqa: E402

STAMP = re.compile(r"<!-- Do not edit: generated from (\S+) (\S+) by scripts/generate_sdk_reference.py -->")
LEFTOVER = re.compile(r"member_doc\(|function_doc\(|^\s*::: ", re.M)


def pages():
    return {p: p.read_text() for p in sorted(gen.DOCS.rglob("*.md"))}


class PinsTest(unittest.TestCase):
    def test_pins_are_exact(self):
        pins = gen.read_pins()
        self.assertIn("digitalhub", pins)
        for dist, version in pins.items():
            self.assertRegex(version, r"^\d+\.\d+\.\d+$", dist)

    def test_rejects_ranges(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "sdk-source.txt"
            bad.write_text("digitalhub>=0.16\n")
            with self.assertRaises(gen.GenerationError):
                gen.read_pins(bad)


class PagesTest(unittest.TestCase):
    def test_markers_pair_up(self):
        errors = [e for p, t in pages().items() for e in gen.check_markers(t, str(p))]
        self.assertEqual(errors, [])

    def test_blocks_are_filled_and_stamped_with_the_pins(self):
        pins = gen.read_pins()
        blocks = 0
        for p, text in pages().items():
            for m in gen.BLOCK.finditer(text):
                blocks += 1
                where = f"{p.relative_to(gen.ROOT)}: {m.group('part')} {m.group('path')}"
                stamp = STAMP.search(m.group("body"))
                self.assertIsNotNone(stamp, f"{where}: empty or not generated, run the script")
                self.assertEqual(pins.get(stamp.group(1)), stamp.group(2), f"{where}: not generated from the pinned release")
        self.assertGreater(blocks, 0)

    def test_no_build_time_api_rendering_left(self):
        for p, text in pages().items():
            self.assertIsNone(LEFTOVER.search(text), f"{p.relative_to(gen.ROOT)} still renders the API at build time")


class MarkersTest(unittest.TestCase):
    def test_unpaired_and_unknown_markers_are_reported(self):
        page = (
            "<!-- BEGIN GENERATED: sdk-doc a.b -->\n"
            "<!-- END GENERATED: sdk-doc a.c -->\n"
            "<!-- BEGIN GENERATED: sdk-nope a.d -->\n"
            "<!-- END GENERATED: sdk-nope a.d -->\n"
        )
        errors = gen.check_markers(page, "page.md")
        self.assertTrue(any("a.b has no matching END" in e for e in errors), errors)
        self.assertTrue(any("a.c has no matching BEGIN" in e for e in errors), errors)
        self.assertTrue(any("unknown part 'sdk-nope'" in e for e in errors), errors)

    def test_block_keeps_marker_indentation(self):
        out = gen.block("sdk-doc", "a.b", "text\n\n| x |", "        ", "digitalhub 1.2.3", raw=False)
        for line in out.splitlines():
            self.assertTrue(line == "" or line.startswith("        "), repr(line))

    def test_brief_shortens_dotted_names_outside_strings(self):
        self.assertEqual(gen.brief("typing.Optional[digitalhub.x.Task]"), "Optional[Task]")
        self.assertEqual(gen.brief('Literal["a.b"]'), 'Literal["a.b"]')


if __name__ == "__main__":
    unittest.main()
