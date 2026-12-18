#!/usr/bin/env python3
# SPDX-FileCopyrightText: © 2025 DSLab - Fondazione Bruno Kessler
#
# SPDX-License-Identifier: Apache-2.0
"""
Regenerate the generated parts of the agent knowledge base, an OKF v0.2 bundle.

1. Schema blocks. The DigitalHub Core JSON Schemas (``digitalhub-core/schemas/specs``)
   are the source of truth for the ``spec`` fields of every kind. They are rendered
   into Markdown tables under ``# Schema`` and injected into the concepts under
   ``knowledge/entities`` and ``knowledge/runtimes``, between markers:

       <!-- BEGIN GENERATED: <block> -->
       ...
       <!-- END GENERATED: <block> -->

   Everything outside the markers is curated by humans and never touched.

2. Listings. Every ``index.md`` is an OKF listing (SPEC §8), built from the front
   matter of the concepts in its folder. The bundle root one carries ``okf_version``.

3. ``llms.txt``, for agents fetching the pages over the web: one section per ``type``.

Usage:
    python scripts/generate_agent_knowledge.py \
        --schemas ../digitalhub-core/schemas/specs \
        [--i18n ../digitalhub-console/src/i18n/en/fields.json] \
        [--check]

``--check`` exits with status 1 if any file would change. Listings and ``llms.txt``
need no schemas: ``--no-schemas`` checks or writes only those.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE = ROOT / "knowledge"

OKF_VERSION = "0.2"
RESERVED = {"index.md", "log.md"}

# Concept types, in catalog order, with their section titles.
TYPES = {
    "entity": "Entities",
    "runtime": "Runtimes",
    "platform": "Platform",
    "cli-reference": "CLI reference",
    "sdk": "Python SDK",
}

# Bundle folders, in listing order: (title, description).
FOLDERS = {
    "entities": ("Entities", "The objects of the core model: what each holds, its kinds, keys and versions."),
    "runtimes": ("Runtimes", "The function and workflow kinds, their task and run kinds, and how to run them."),
    "management": ("Platform", "Architecture, keys and lifecycle, Kubernetes resources, governance and troubleshooting."),
    "cli": ("CLI reference", "How the `dhcli` terminal client performs core operations."),
    "sdk": ("Python SDK", "The Python SDK for code running inside runs and notebooks."),
}

# --------------------------------------------------------------------------- #
# Catalogue: which schemas feed which concept.
# --------------------------------------------------------------------------- #

# Entity page -> schema folder (all kinds in the folder are rendered).
ENTITY_SCHEMAS = {
    "project": "project",
    "artifact": "artifact",
    "dataitem": "dataitem",
    "model": "model",
    "secret": "secret",
    "trigger": "trigger",
}

# Entity schema folders listed in the overview, with their page when one exists.
ENTITY_FOLDERS = {
    "project": "project.md",
    "artifact": "artifact.md",
    "dataitem": "dataitem.md",
    "model": "model.md",
    "function": "function.md",
    "workflow": "workflow.md",
    "secret": "secret.md",
    "trigger": "trigger.md",
    "containerimage": None,
}

# Runtime page -> (entity type, [kinds]).
RUNTIMES = {
    "python": ("function", ["python"]),
    "container": ("function", ["container"]),
    "dbt": ("function", ["dbt"]),
    "hera": ("workflow", ["hera"]),
    "kfp": ("workflow", ["kfp"]),
    "sklearnserve": ("function", ["sklearnserve"]),
    "mlflowserve": ("function", ["mlflowserve"]),
    "huggingfaceserve": ("function", ["huggingfaceserve"]),
    "vllmserve": ("function", ["vllmserve-text", "vllmserve-speech", "vllmserve-pooling"]),
    "kubeai": ("function", ["kubeai-text", "kubeai-speech"]),
    "openinference": ("function", ["openinference"]),
    "guardrail": ("function", ["guardrail"]),
    "flower": ("function", ["flower-app", "flower-server", "flower-client"]),
}

MAX_DEPTH = 2


# --------------------------------------------------------------------------- #
# Front matter
# --------------------------------------------------------------------------- #


class _Loader(yaml.SafeLoader):
    """Safe loader that keeps timestamps as the strings written (OKF §5)."""


_Loader.yaml_implicit_resolvers = {
    c: [r for r in rs if r[0] != "tag:yaml.org,2002:timestamp"]
    for c, rs in yaml.SafeLoader.yaml_implicit_resolvers.items()
}

FRONT = re.compile(r"^---\n(.*?)\n---\n", re.S)


def front_matter(path: Path) -> dict | None:
    """The page's front matter, or None when it has none."""
    m = FRONT.match(path.read_text(encoding="utf-8"))
    if not m:
        return None
    data = yaml.load(m.group(1), Loader=_Loader)
    return data if isinstance(data, dict) else {}


def concepts(folder: Path) -> list[Path]:
    """The concept files directly in a folder: every .md but the reserved ones."""
    return sorted(p for p in folder.glob("*.md") if p.name not in RESERVED)


def all_concepts() -> list[Path]:
    return sorted(p for p in KNOWLEDGE.rglob("*.md") if p.name not in RESERVED)


# --------------------------------------------------------------------------- #
# Schema rendering
# --------------------------------------------------------------------------- #


class Renderer:
    def __init__(self, i18n: dict | None):
        self.i18n = i18n or {}

    # -- descriptions ------------------------------------------------------- #
    def describe(self, prop: dict) -> str:
        title = prop.get("title", "")
        if not title.startswith("fields."):
            return ""
        parts = title[len("fields.") :].rsplit(".", 1)[0].split(".")
        for candidate in (parts, parts[-1:]):
            node = self.i18n
            for p in candidate:
                node = node.get(p) if isinstance(node, dict) else None
                if node is None:
                    break
            if isinstance(node, dict) and node.get("description"):
                return str(node["description"]).replace("|", "\\|").replace("\n", " ")
        return ""

    # -- types -------------------------------------------------------------- #
    @staticmethod
    def _ref_name(ref: str) -> str:
        return ref.split("/")[-1]

    def resolve(self, prop: dict, defs: dict) -> tuple[dict, str | None]:
        ref = prop.get("$ref")
        if ref:
            name = self._ref_name(ref)
            return defs.get(name, {}), name
        return prop, None

    def type_of(self, prop: dict, defs: dict) -> str:
        target, name = self.resolve(prop, defs)
        if "enum" in target:
            return "enum: " + ", ".join(f"`{v}`" for v in target["enum"])
        if name and name.startswith("Map_String."):
            inner = name[len("Map_String.") :].rstrip("_") or "any"
            return f"map<string, {inner.lower()}>"
        t = target.get("type")
        if t == "array":
            items = target.get("items", {})
            return f"array<{self.type_of(items, defs)}>"
        if t == "object" or (name and "properties" in target):
            return f"object ({name})" if name else "object"
        if t:
            return t
        if name:
            return name
        return "any"

    def rows(self, schema: dict, defs: dict, prefix: str = "spec", depth: int = 0) -> list[str]:
        out: list[str] = []
        required = set(schema.get("required", []))
        props = dict(schema.get("properties", {}))
        for sub in schema.get("allOf", []):
            props.update(sub.get("properties", {}))
            required |= set(sub.get("required", []))
        for key in sorted(props):
            prop = props[key]
            path = f"{prefix}.{key}"
            target, _ = self.resolve(prop, defs)
            default = prop.get("default", target.get("default"))
            notes = []
            if default not in (None, "", [], {}):
                notes.append(f"default `{json.dumps(default)}`")
            if "minLength" in prop:
                notes.append(f"minLength {prop['minLength']}")
            if prop.get("pattern"):
                notes.append(f"pattern `{prop['pattern']}`")
            desc = self.describe(prop)
            if desc:
                notes.insert(0, desc)
            out.append(
                f"| `{path}` | {self.type_of(prop, defs)} | {'**yes**' if key in required else ''} | {'; '.join(notes)} |"
            )
            if depth + 1 < MAX_DEPTH and "properties" in target and target.get("type", "object") == "object":
                out.extend(self.rows(target, defs, path, depth + 1))
        return out

    def table(self, schema: dict) -> str:
        defs = schema.get("$defs", {})
        body = self.rows(schema, defs)
        if not body:
            return "_No configurable fields._\n"
        head = "| Field | Type | Required | Notes |\n| :--- | :--- | :---: | :--- |\n"
        return head + "\n".join(body) + "\n"


# --------------------------------------------------------------------------- #
# Relations between kinds, as the schemas declare them
# --------------------------------------------------------------------------- #

SPEC_TITLE = re.compile(r"^specs\.(.+)\.title$")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def run_kinds_by_task(schemas: Path) -> dict[str, list[str]]:
    """Task kind -> run kinds. A run schema embeds the spec of its task kind (``allOf``)."""
    out: dict[str, list[str]] = {}
    for f in sorted((schemas / "run").glob("*.json")):
        tasks = [
            m.group(1)
            for sub in load(f).get("allOf", [])
            if (m := SPEC_TITLE.match(sub.get("title", ""))) and (schemas / "task" / f"{m.group(1)}.json").exists()
        ]
        if len(tasks) != 1:
            raise SystemExit(f"run schema {f.name} does not declare exactly one task kind: {tasks}")
        out.setdefault(tasks[0], []).append(f.stem)
    return out


def tasks_for(schemas: Path, kind: str) -> list[str]:
    """Task kinds of a function or workflow kind.

    The exported task schemas do not declare their executable kind, so this matches the
    task kind's name prefix. Check the output against core when a runtime is added.
    """
    return sorted(
        p.stem for p in (schemas / "task").glob(f"{kind}+*.json")
        if p.stem.split("+", 1)[0] == kind
    )


# --------------------------------------------------------------------------- #
# Generated blocks
# --------------------------------------------------------------------------- #

MARK = "<!-- {kind} GENERATED: {name} -->"


def inject(text: str, name: str, content: str) -> str:
    begin = MARK.format(kind="BEGIN", name=name)
    end = MARK.format(kind="END", name=name)
    block = (
        f"{begin}\n"
        "<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->\n\n"
        f"{content.rstrip()}\n\n{end}"
    )
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if pattern.search(text):
        return pattern.sub(lambda _: block, text)
    return text.rstrip() + "\n\n" + block + "\n"


def entity_block(r: Renderer, schemas: Path, folder: str) -> str:
    parts = ["# Schema\n"]
    for f in sorted((schemas / folder).glob("*.json")):
        parts.append(f"## Kind `{f.stem}`\n\nSchema: `schemas/specs/{folder}/{f.name}`\n\n{r.table(load(f))}")
    return "\n".join(parts)


def runtime_block(r: Renderer, schemas: Path, etype: str, kinds: list[str], runs: dict[str, list[str]]) -> str:
    out = ["# Schema\n"]
    for kind in kinds:
        out.append(f"## {etype.capitalize()} kind `{kind}`\n")
        out.append(f"Schema: `schemas/specs/{etype}/{kind}.json`\n")
        out.append(r.table(load(schemas / etype / f"{kind}.json")))
        for task in tasks_for(schemas, kind):
            for run in runs.get(task, []):
                out.append(f"### Run kind `{run}`\n")
                out.append(
                    f"Schema: `schemas/specs/run/{run}.json`. Its task kind is `{task}`: "
                    "the `spec` of a run holds the fields of the task kind and of the run kind.\n"
                )
                out.append(r.table(load(schemas / "run" / f"{run}.json")))
    return "\n".join(out)


def runtime_matrix(schemas: Path, runs: dict[str, list[str]]) -> str:
    lines = [
        "| Runtime page | Entity | Kind | Task kinds | Run kinds |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for page, (etype, kinds) in RUNTIMES.items():
        for kind in kinds:
            tasks = tasks_for(schemas, kind)
            run_list = [run for t in tasks for run in runs.get(t, [])]
            lines.append(
                f"| [{page}]({page}.md) | {etype} | `{kind}` | "
                + ", ".join(f"`{t}`" for t in tasks)
                + " | "
                + ", ".join(f"`{x}`" for x in run_list)
                + " |"
            )
    return "\n".join(lines) + "\n"


def entity_kinds(schemas: Path) -> str:
    lines = ["| Entity | Kinds |", "| :--- | :--- |"]
    for folder, page in ENTITY_FOLDERS.items():
        kinds = sorted(p.stem for p in (schemas / folder).glob("*.json"))
        name = f"[{folder}]({page})" if page else folder
        lines.append(f"| {name} | " + ", ".join(f"`{k}`" for k in kinds) + " |")
    lines.append(
        "| [task](task.md), [run](run.md) | the task kinds and run kinds of each function and workflow kind "
        "are listed in [Choosing a Runtime](../runtimes/choosing-a-runtime.md) |"
    )
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------- #
# Listings and llms.txt
# --------------------------------------------------------------------------- #


def _entry(fm: dict, link: str, bullet: str, sep: str) -> str:
    title = fm.get("title") or Path(link).stem
    desc = fm.get("description") or ""
    return f"{bullet} [{title}]({link}){sep}{desc}" if desc else f"{bullet} [{title}]({link})"


def _ordered(pages: list[Path]) -> list[tuple[Path, dict]]:
    items = [(p, front_matter(p) or {}) for p in pages]
    return sorted(items, key=lambda i: ("overview" not in (i[1].get("tags") or []), str(i[1].get("title", i[0].stem)).lower()))


def folder_listing(folder: Path) -> str:
    title = FOLDERS.get(folder.name, (folder.name.capitalize(), ""))[0]
    current, deprecated = [], []
    for p, fm in _ordered(concepts(folder)):
        (deprecated if fm.get("status") == "deprecated" else current).append(_entry(fm, p.name, "*", " - "))
    out = [f"# {title}", "", *current, ""]
    if deprecated:
        out += ["# Deprecated", "", *deprecated, ""]
    return "\n".join(out)


def root_listing() -> str:
    out = ["---", f'okf_version: "{OKF_VERSION}"', "---", "", "# Subdirectories", ""]
    for folder, (title, desc) in FOLDERS.items():
        if (KNOWLEDGE / folder).is_dir():
            out.append(f"* [{title}]({folder}/index.md) - {desc}")
    return "\n".join(out) + "\n"


def llms_txt() -> str:
    out = [
        "# DigitalHub Platform — Agent Knowledge Base",
        "",
        "> Knowledge about the DigitalHub platform for AI agents: the core model (entities and runtimes),",
        "> the platform, and the CLI and Python SDK clients. Each page is a Markdown concept in the",
        "> Open Knowledge Format (OKF v0.2); its front matter gives its type, title and description.",
        "> Resolve links against this file's fetched URL, on the docs branch of the connected Core version.",
        "> Resolve links inside each page against that page's URL; never fall back to main, latest, or another release.",
        "",
    ]
    by_type: dict[str, list[tuple[Path, dict]]] = {}
    for p, fm in _ordered(all_concepts()):
        by_type.setdefault(fm.get("type", ""), []).append((p, fm))
    for t in [*TYPES, *sorted(set(by_type) - set(TYPES))]:
        if t not in by_type:
            continue
        out.append(f"## {TYPES.get(t, t)}\n")
        for p, fm in by_type[t]:
            fm = dict(fm)
            if fm.get("status") == "deprecated":
                fm["description"] = "Deprecated. " + (fm.get("description") or "")
            out.append(_entry(fm, p.relative_to(KNOWLEDGE).as_posix(), "-", ": "))
        out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------- #
# Main
# --------------------------------------------------------------------------- #


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--schemas", type=Path, default=ROOT.parent / "digitalhub-core" / "schemas" / "specs")
    ap.add_argument("--i18n", type=Path, default=ROOT.parent / "digitalhub-console" / "src" / "i18n" / "en" / "fields.json")
    ap.add_argument("--no-schemas", action="store_true", help="only listings and llms.txt")
    ap.add_argument("--check", action="store_true", help="fail if any file is out of date")
    args = ap.parse_args()

    updates: dict[Path, str] = {}

    def update(path: Path, name: str, content: str) -> None:
        if not path.exists() and path not in updates:
            raise SystemExit(f"page not found: {path.relative_to(ROOT)}")
        current = updates.get(path) or path.read_text(encoding="utf-8")
        updates[path] = inject(current, name, content)

    if not args.no_schemas:
        if not args.schemas.is_dir():
            print(f"schemas folder not found: {args.schemas}", file=sys.stderr)
            return 2
        i18n = load(args.i18n) if args.i18n and args.i18n.exists() else None
        r = Renderer(i18n)
        runs = run_kinds_by_task(args.schemas)

        for page, folder in ENTITY_SCHEMAS.items():
            update(KNOWLEDGE / "entities" / f"{page}.md", "spec-reference", entity_block(r, args.schemas, folder))
        for page, (etype, kinds) in RUNTIMES.items():
            update(KNOWLEDGE / "runtimes" / f"{page}.md", "spec-reference",
                   runtime_block(r, args.schemas, etype, kinds, runs))
        update(KNOWLEDGE / "runtimes" / "choosing-a-runtime.md", "runtime-matrix", runtime_matrix(args.schemas, runs))
        update(KNOWLEDGE / "entities" / "overview.md", "entity-kinds", entity_kinds(args.schemas))

    changed = []
    for path, text in updates.items():
        if path.read_text(encoding="utf-8") != text:
            changed.append(path)
            if not args.check:
                path.write_text(text, encoding="utf-8")

    # Listings and llms.txt are computed after the pages are written, from their front matter.
    generated = {KNOWLEDGE / "index.md": root_listing(), KNOWLEDGE / "llms.txt": llms_txt()}
    for folder in FOLDERS:
        if (KNOWLEDGE / folder).is_dir():
            generated[KNOWLEDGE / folder / "index.md"] = folder_listing(KNOWLEDGE / folder)
    for path, text in generated.items():
        if not path.exists() or path.read_text(encoding="utf-8") != text:
            changed.append(path)
            if not args.check:
                path.write_text(text, encoding="utf-8")

    for p in changed:
        print(("out of date: " if args.check else "updated: ") + str(p.relative_to(ROOT)))
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
