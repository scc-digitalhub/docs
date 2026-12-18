# Authoring guide: DigitalHub agent knowledge base

`knowledge/` is the **versioned knowledge base** for AI agents: the agent embedded in the console, the agent set up by
`dhcli init --agent`, and any other agent working with the platform. It lives on the docs branch of each platform
release (`0.16.1`, `0.17`, …).

It reaches agents in two ways:

- **Through core.** The docs CI publishes the folder as `https://scc-digitalhub.github.io/docs/<version>/knowledge.tar.gz`.
  Core downloads the archive of its own version at build time, builds it into its jar, and serves it through two MCP
  tools, `docs_search` and `docs_get`.
- **As raw files.** Agents set up by `dhcli init --agent` fetch the pages from
  `https://raw.githubusercontent.com/scc-digitalhub/docs/<branch>/knowledge/`, through the links in the CLI's
  [`templates/`](https://github.com/scc-digitalhub/digitalhub-cli/tree/main/templates).

This file is for maintainers. It sits outside `knowledge/` on purpose: every Markdown file inside the folder is a
knowledge page.

## Format: Open Knowledge Format (OKF v0.2)

`knowledge/` is a bundle in Google's [Open Knowledge Format](https://github.com/GoogleCloudPlatform/knowledge-catalog/blob/main/okf/SPEC.md),
v0.2. Follow the spec as published; the content adapts to it. In short:

- **`index.md`** at any level is a **listing**, generated: no front matter (the bundle root one carries only
  `okf_version`), sections of `* [Title](file.md) - description` entries.
- **`log.md`** is the update history: date headings (`## YYYY-MM-DD`), newest first.
- **Every other `.md` file is a concept**, a knowledge page, with front matter and a body.
- A concept's id is its path without `.md` (`runtimes/vllmserve`).
- `llms.txt` is outside the format: a generated index for agents fetching over the web.

## Layout

| Folder | `type` | Content |
| :--- | :--- | :--- |
| `entities/` | `entity` | One concept per entity of the core model (project, function, workflow, task, run, artifact, dataitem, model, secret, trigger), and an overview. |
| `runtimes/` | `runtime` | One concept per runtime: its function or workflow kinds, task and run kinds, and how to run them; and how to choose one. |
| `management/` | `platform` | Architecture, keys and lifecycle, Kubernetes resources, governance, troubleshooting. |
| `cli/` | `cli-reference` | How the `dhcli` client performs core operations, verified against the CLI source. |
| `sdk/` | `sdk` | The Python SDK for code running inside runs (handlers, data access, logging, pipeline DSLs) and in notebooks. |

A concept can have a type that differs from its folder when its subject differs.

## Concept front matter

```yaml
---
type: runtime
title: vLLM Serve Runtime
description: One sentence that says what the page covers and when to read it.
tags: [reference, vllm, llm]
status: deprecated
sources:
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/<ref>/docs/core-design.md
    title: Core design
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T10:00:00Z }
verified: { by: human:<id>, at: 2026-12-19T09:00:00Z }
---
```

- **Required:** `type`, `title`, `description`.
  - `type` is the **subject** of the page, one of `entity`, `runtime`, `platform`, `cli-reference`, `sdk`. Core
    serves only pages with a `type`, and filters searches by it.
  - `description` is one sentence written for routing: an agent picks the page from it, and the listings repeat it.
- **Optional:**
  - `tags`: topic words, and the Diátaxis form when useful (`tutorial`, `how-to`, `reference`, `explanation`).
    The pages that introduce a folder carry `overview`.
  - `status`: `draft | stable | deprecated`, absent = `stable`.
  - `sources`: what the page's claims come from (core code, schemas and design documents, CLI source), as absolute
    URLs pinned to a commit or tag. Attribute a single claim with a footnote keyed to a source `id`
    (`[^core-design]`) when the page mixes sources.
  - `generated`: who wrote the current content, and when.
  - `verified`: who checked it against its sources, and when. An agent that checked every claim gives a
    machine-confirmed tier; a `human:` entry gives a human-reviewed one.
- **Actors:** `human:<id>` for people, `process:<id>` for automated processes, `<producer>/<version>` for agents.
- **Timestamps:** ISO 8601 with an explicit offset (`2026-12-18T10:00:00Z`), never a bare date.
- **No other keys.**

## Concept body

- **No H1 title**: the title is in the front matter.
- **Top-level sections are `#` headings**, subsections `##` and `###`. No numbering in headings, so that anchors stay
  stable. Keep headings stable once linked.
- Use the OKF conventional headings where they apply: `# Schema` (the fields of a kind), `# Examples`.
- One topic per page; aim for under about 300 lines. Put the action first, with examples to copy.
- **Deprecating a page:** set `status: deprecated` and start the body with a `# Deprecated` section that links the page
  to read instead. Keep the page while anything links to it; deleting it is the maintainer's decision.

## Clients and wording

CLI, MCP, SDK and console are clients of core with different purposes. None is a fallback for another, and no page
presents one that way.

- **CLI** (`dhcli`): a terminal client of core.
- **MCP**: core's tools for agents.
- **SDK** (Python): a library for code running inside runs and notebooks.
- **Console**: the web interface for people.

The knowledge is for any agent, whatever client it uses:

- **Outside the client pages, name the operation on the core model**, not a client's command: create a function of
  kind `vllmserve-text` with this spec; create a run of kind `vllmserve-text+serve:run` for it, then perform `RUN` when
  its state allows; get the run's logs. The verbs follow core: create, get, list, update, delete, perform an action,
  plus logs, metrics, relationships and files of an object.
- **YAML manifests stay**: `kind`, `name`, `metadata` and `spec` are the object itself, whatever the client.
- **`dhcli` appears only in `type: cli-reference` pages**, which map operations to commands. Every command must exist
  in the CLI source (`digitalhub-cli/pkg/cmd`). Use the placeholders `<project>`, `<name>`, `<id>`, `<run-id>`.
- **SDK code appears in `sdk/` pages**, for code running inside runs and notebooks.

## Facts come from core

Every claim is checked against core, never invented: kinds, fields, states, actions, steps, defaults. The sources, in
order:

1. core's code and its exported JSON schemas (`schemas/specs/<entity>/<kind>.json`);
2. core's design documents in `docs/` (`core-design.md`, `runtimes-design.md`, `frameworks-design.md`,
   `triggers-design.md`, `providers.md`, `auth.md`, `metrics.md`), **never** the `docs/*-plan.md` files, which describe
   work not done;
3. the MCP primer, `modules/mcp/src/main/resources/mcp/instructions.md`;
4. for `cli/` pages, the CLI source.

Record what a page used in its `sources`. State the real kind names (`python+job`, `python+job:run`) and their
declared relations; never teach a rule that derives one kind name from another.

## Links

- Links between pages are **relative** and point to files (`../entities/model.md#schema`). OKF also allows `/`-rooted
  links, but a raw fetch from GitHub would resolve them against the host.
- Resolve them against the page's own URL, on the same branch. Never hard-code a release, link to `main`/`latest`, or
  link outside `knowledge/`, except absolute URLs and console route examples (`/-/…`).
- An anchor must match the MkDocs `toc` slug of the target heading: lowercase, punctuation removed except `-` and `_`,
  spaces as `-`.
- No template placeholders: `<%DOCS%>` belongs only in the CLI's agent templates. If you need literal double braces
  (dbt, Jinja), fence them in code blocks.
- No secrets in examples: name project secrets, and use `<token>` placeholders.

## Generated files

`scripts/generate_agent_knowledge.py` writes:

- the `# Schema` blocks of the entity and runtime concepts, from core's JSON schemas, between
  `<!-- BEGIN GENERATED: … -->` and `<!-- END GENERATED: … -->` (never edit inside the markers; write curated content
  above them);
- the runtime matrix (`runtimes/choosing-a-runtime.md`) and the entity kinds (`entities/overview.md`);
- every `index.md` listing, and `llms.txt`, from the concepts' front matter.

```bash
python scripts/generate_agent_knowledge.py --schemas ../digitalhub-core/schemas/specs
python scripts/generate_agent_knowledge.py --check            # fails if anything would change
python scripts/generate_agent_knowledge.py --no-schemas       # listings and llms.txt only
```

The field descriptions come from the console translations (`../digitalhub-console/src/i18n/en/fields.json`,
`--i18n`). After adding, renaming or describing a page, regenerate.

## Checks

```bash
python3 -m unittest discover -s scripts -p 'test_agent_*.py'
python3 scripts/generate_agent_knowledge.py --check
```

The tests need PyYAML. They check, without network access:

- OKF conformance: front matter and `type` on every concept, listings without front matter;
- this guide's rules: required keys and `type` values, no other keys, `status`, `# Deprecated` sections, actors and
  timestamps, no numbered headings, no title repeated in the body;
- that every relative link resolves to a file on the release branch, and every anchor to a heading;
- that `llms.txt` lists every concept.

The docs CI runs the tests before packaging the archive. When they fail, it keeps the archive already published and
warns.

## Release checklist

1. Regenerate the schema blocks against the core tag of the release.
2. Re-verify the `cli/` pages against the CLI tag of the release.
3. Re-pin the `sources` URLs to the release tags.
4. Add the release's changes to `knowledge/log.md`.
5. Commit on the release branch. The archive and the raw URLs are then live for that version.
6. Before the CLI release that links to these pages, check that every knowledge link in the CLI templates exists on
   the release branch.
