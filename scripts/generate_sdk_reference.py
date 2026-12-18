#!/usr/bin/env python3
"""Generate the SDK reference blocks in ``sdk/docs`` from pinned SDK releases.

The SDK reference pages carry the API documentation of the Python SDK as plain
Markdown, committed with the pages. This script writes that Markdown from the
docstrings of the exact SDK releases listed in ``sdk/sdk-source.txt``.

Each generated block sits between markers that say what to render:

    <!-- BEGIN GENERATED: <part> <python path> -->
    ...
    <!-- END GENERATED: <part> <python path> -->

``<python path>`` is the dotted path of a function, method or property, such
as ``digitalhub.entities.function._base.entity.Function.list_tasks``.
``<part>`` is one of:

``sdk-doc``
    The description and every docstring section.
``sdk-doc-no-examples``
    The same, without the Examples section.
``sdk-examples``
    Only the Examples section.
``sdk-member``
    The same as ``sdk-doc``, after a hidden heading that lists the entry in
    the page's table of contents (class ``sdk-toc-entry``, hidden by
    ``sdk/docs/stylesheets/sdk-reference.css``). Used for methods and
    properties.
``sdk-doc-with-heading``
    A visible heading with the signature, listed in the table of contents,
    then the same as ``sdk-doc``.

The block's content is indented like its BEGIN marker, so a block can sit
inside an admonition or a tab. Everything outside the markers is written by
hand and never touched. To add an entry, write an empty marker pair where it
belongs and run the script; it fills the block.

The releases are downloaded with ``pip download`` (no install, no
dependencies) and read with griffe, which parses the source without importing
it. Only this script needs the network and griffe: building the docs does not.

Usage:
    pip install griffe
    python scripts/generate_sdk_reference.py [--check]

``--check`` writes nothing and exits with status 1 if any page would change.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "sdk" / "docs"
SOURCES = ROOT / "sdk" / "sdk-source.txt"
SCRIPT = "scripts/generate_sdk_reference.py"

PARTS = ("sdk-doc", "sdk-doc-no-examples", "sdk-examples", "sdk-member", "sdk-doc-with-heading")

BLOCK = re.compile(
    r"^(?P<indent>[ \t]*)<!-- BEGIN GENERATED: (?P<part>sdk-[\w-]+) (?P<path>[\w.]+) -->\n"
    r"(?P<body>.*?)"
    r"^(?P=indent)<!-- END GENERATED: (?P=part) (?P=path) -->$",
    re.M | re.S,
)
ANY_MARKER = re.compile(r"^[ \t]*<!-- (BEGIN|END) GENERATED: (sdk-[\w-]+) ([\w.]+) -->$", re.M)
PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*)==(\d+\.\d+\.\d+)$")
FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
JINJA = re.compile(r"\{\{|\{%|\{#")
DOTTED = re.compile(r"\b(?:[A-Za-z_]\w*\.)+([A-Za-z_]\w*)")


class GenerationError(Exception):
    pass


# --------------------------------------------------------------------------- #
# Pinned sources
# --------------------------------------------------------------------------- #


def read_pins(path: Path = SOURCES) -> dict[str, str]:
    """Return {distribution name: version} from the pin file."""
    pins: dict[str, str] = {}
    for n, line in enumerate(path.read_text().splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        m = PIN.match(line)
        if not m:
            raise GenerationError(f"{path.name}:{n}: expected 'name==x.y.z', got {line!r}")
        pins[m.group(1)] = m.group(2)
    return pins


def module_name(dist: str) -> str:
    return dist.replace("-", "_").lower()


def fetch(pins: dict[str, str], dest: Path) -> None:
    """Download the pinned wheels into dest and unpack them there."""
    wheels = dest / "wheels"
    cmd = [
        sys.executable, "-m", "pip", "download", "--quiet", "--disable-pip-version-check", "--no-deps",
        "--only-binary=:all:", "--dest", str(wheels),
        *(f"{d}=={v}" for d, v in pins.items()),
    ]
    subprocess.run(cmd, check=True)
    for whl in sorted(wheels.glob("*.whl")):
        with zipfile.ZipFile(whl) as z:
            z.extractall(dest / "src")
    for dist, version in pins.items():
        meta = list((dest / "src").glob(f"{module_name(dist)}-{version}.dist-info/METADATA"))
        if not meta or f"\nVersion: {version}\n" not in meta[0].read_text():
            raise GenerationError(f"downloaded {dist} is not version {version}")


def load(pins: dict[str, str], src: Path):
    """Load the pinned packages with griffe and return their modules collection."""
    import griffe

    loader = griffe.GriffeLoader(search_paths=[str(src)], docstring_parser="numpy", allow_inspection=False)
    for dist in pins:
        loader.load(module_name(dist))
    loader.resolve_aliases(implicit=False, external=False)
    return loader.modules_collection


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #


def lookup(collection, path: str):
    """Return the object at a dotted path, following inheritance and aliases."""
    try:
        obj = collection.get_member(path)
    except (KeyError, ValueError, AttributeError):
        parent, _, name = path.rpartition(".")
        try:
            obj = collection.get_member(parent).all_members[name]
        except (KeyError, ValueError, AttributeError):
            raise GenerationError(f"{path} is not in the pinned SDK releases") from None
    obj = obj.final_target if obj.is_alias else obj
    if not obj.docstring:
        raise GenerationError(f"{path} has no docstring")
    return obj


def brief(annotation) -> str:
    """Render a type annotation with short names, as mkdocstrings did."""
    if annotation is None:
        return ""
    parts = re.split(r"(\"[^\"]*\"|'[^']*')", str(annotation))
    return "".join(p if i % 2 else DOTTED.sub(r"\1", p) for i, p in enumerate(parts))


def code(text: str) -> str:
    return f"`{text}`" if text else ""


def cell(text: str) -> str:
    """Fit a Markdown description into one table cell."""
    paragraphs = [" ".join(p.split()) for p in re.split(r"\n\s*\n", text.strip())]
    return "<br><br>".join(paragraphs).replace("|", "\\|")


def table(header: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join(" --- " for _ in header) + "|"]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def render_examples(section) -> str:
    out = ["**Examples:**"]
    for kind, text in section.value:
        if kind.value == "examples":
            out.append(f"```pycon\n{text}\n```")
        else:
            out.append(text)
    return "\n\n".join(out)


def render_section(section, path: str) -> str:
    kind = section.kind.value
    if kind == "text":
        return section.value.strip()
    if kind == "parameters":
        rows = [
            [code(p.name), code(brief(p.annotation)), cell(p.description),
             code(str(p.default)) if p.default is not None else "*required*"]
            for p in section.value
        ]
        return "**Parameters:**\n\n" + table(["Name", "Type", "Description", "Default"], rows)
    if kind in ("returns", "raises"):
        title = "Returns" if kind == "returns" else "Raises"
        named = any(getattr(r, "name", "") for r in section.value)
        header = (["Name"] if named else []) + ["Type", "Description"]
        rows = [
            ([code(getattr(r, "name", ""))] if named else []) + [code(brief(r.annotation)), cell(r.description)]
            for r in section.value
        ]
        return f"**{title}:**\n\n" + table(header, rows)
    if kind == "examples":
        return render_examples(section)
    if kind == "admonition":
        body = section.value.description.strip()
        return f'???+ {section.value.kind} "{section.title}"\n\n' + indent(body, "    ")
    raise GenerationError(f"{path}: unsupported docstring section {kind!r}")


def signature(obj) -> str:
    """The call signature without annotations, as in a mkdocstrings heading."""
    params = list(obj.parameters)
    if params and params[0].name in ("self", "cls"):
        params = params[1:]
    kinds = [p.kind.value for p in params]
    out = []
    for i, p in enumerate(params):
        k = kinds[i]
        if k == "keyword-only" and "variadic positional" not in kinds[:i] and "keyword-only" not in kinds[:i]:
            out.append("*")
        prefix = {"variadic positional": "*", "variadic keyword": "**"}.get(k, "")
        out.append(prefix + p.name if prefix or p.default is None else f"{p.name}={p.default}")
        if k == "positional-only" and kinds[i + 1 : i + 2] != ["positional-only"]:
            out.append("/")
    return f"{obj.name}({', '.join(out)})"


def render(obj, part: str, path: str) -> str:
    sections = obj.docstring.parsed
    if part == "sdk-examples":
        chosen = [s for s in sections if s.kind.value == "examples"]
        if not chosen:
            raise GenerationError(f"{path} has no Examples section")
        return "\n\n".join(render_section(s, path) for s in chosen)
    if part == "sdk-doc-no-examples":
        sections = [s for s in sections if s.kind.value != "examples"]
    body = "\n\n".join(render_section(s, path) for s in sections)
    if part == "sdk-doc-with-heading":
        return f'#### `{signature(obj)}` {{ #{path} data-toc-label="{obj.name}" }}\n\n{body}'
    if part == "sdk-member":
        return f"###### {obj.name} {{ #{path} .sdk-toc-entry }}\n\n{body}"
    return f'<a id="{path}"></a>\n\n{body}'


def indent(text: str, prefix: str) -> str:
    return "\n".join(prefix + line if line.strip() else "" for line in text.split("\n"))


def renders_macros(page: str) -> bool:
    m = FRONT_MATTER.match(page)
    return bool(m and re.search(r"^render_macros:\s*true\s*$", m.group(1), re.M))


def block(part: str, path: str, content: str, prefix: str, stamp: str, raw: bool) -> str:
    lines = [
        f"<!-- BEGIN GENERATED: {part} {path} -->",
        f"<!-- Do not edit: generated from {stamp} by {SCRIPT} -->",
        "",
    ]
    if raw:  # keep mkdocs-macros from reading docstring text as Jinja
        lines += ["{% raw %}", ""]
    lines += [content, ""]
    if raw:
        lines += ["{% endraw %}", ""]
    lines.append(f"<!-- END GENERATED: {part} {path} -->")
    return indent("\n".join(lines), prefix)


# --------------------------------------------------------------------------- #
# Pages
# --------------------------------------------------------------------------- #


def check_markers(page: str, name: str) -> list[str]:
    """Report BEGIN/END markers that do not pair up into blocks."""
    paired = {m.start("indent") for m in BLOCK.finditer(page)}
    inside = [(m.start(), m.end()) for m in BLOCK.finditer(page)]
    errors = []
    for m in ANY_MARKER.finditer(page):
        if m.group(2) not in PARTS:
            errors.append(f"{name}: unknown part {m.group(2)!r}")
        if m.group(1) == "BEGIN" and m.start() not in paired:
            errors.append(f"{name}: BEGIN {m.group(2)} {m.group(3)} has no matching END")
        if m.group(1) == "END" and not any(a < m.start() < b for a, b in inside):
            errors.append(f"{name}: END {m.group(2)} {m.group(3)} has no matching BEGIN")
    return errors


def regenerate(page: str, collection, pins: dict[str, str]) -> str:
    dists = {module_name(d): (d, v) for d, v in pins.items()}
    raw = renders_macros(page)

    def replace(m: re.Match) -> str:
        part, path = m.group("part"), m.group("path")
        obj = lookup(collection, path)
        dist, version = dists[obj.package.name]
        content = render(obj, part, path)
        return block(part, path, content, m.group("indent"), f"{dist} {version}", raw and bool(JINJA.search(content)))

    return BLOCK.sub(replace, page)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if any page would change")
    args = ap.parse_args()

    pins = read_pins()
    pages = {p: p.read_text() for p in sorted(DOCS.rglob("*.md"))}
    errors = [e for p, text in pages.items() for e in check_markers(text, str(p.relative_to(ROOT)))]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    with tempfile.TemporaryDirectory() as tmp:
        fetch(pins, Path(tmp))
        collection = load(pins, Path(tmp) / "src")
        new, errors = {}, []
        for p, text in pages.items():
            try:
                new[p] = regenerate(text, collection, pins)
            except GenerationError as e:
                errors.append(f"{p.relative_to(ROOT)}: {e}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    changed = [p for p in pages if new[p] != pages[p]]
    for p in changed:
        print(f"{'outdated' if args.check else 'updated'}: {p.relative_to(ROOT)}")
        if not args.check:
            p.write_text(new[p])
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except GenerationError as e:
        print(e, file=sys.stderr)
        sys.exit(1)
