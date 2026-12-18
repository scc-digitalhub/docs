# Plan: knowledge base as an OKF bundle, aligned with core, packaged per version

_Status: steps 1–3 done and pushed (`cca462d7a`); the archive is published at `https://scc-digitalhub.github.io/docs/0.16.1/knowledge.tar.gz` (55 entries, same content as a local build); new runtime pages await the maintainer · 2026-12-18 · Docs branch `0.16.1` · Core `main` (`../digitalhub-core`), to be released as `0.16.1` · OKF v0.2_

This is a brief for an agent working in this repository (`scc-digitalhub/docs`). It covers three pieces of work on `knowledge/`, the knowledge base for AI agents:

1. **Format and layout**: `knowledge/` becomes a bundle in Google's Open Knowledge Format (OKF), following the standard as published. The content adapts to the standard, never the other way round.
2. **Pipeline**: the docs CI publishes `knowledge/` as `knowledge.tar.gz` for version `0.16.1`.
3. **Content**: the pages say what core actually does, in words that name operations, not the commands of one client.

The order matters: see "Order of work" at the end.

## Why

digitalhub-core gets two MCP tools, `docs_search` and `docs_get`, that serve `knowledge/` to agents, such as the agent embedded in the console. The design is in core's `docs/mcp-plan.md` §5.8 ("Docs tools"): read it first. Some of its details predate this revision: see "Follow-ups outside this repository". What matters here:

- Core downloads `https://scc-digitalhub.github.io/docs/<docs.version>/knowledge.tar.gz` **at build time** and builds it into its jar. For this release `docs.version` is `0.16.1`. A core build fails when the archive is missing, so it must exist before core depends on it.
- Core indexes only pages that declare `type` in their front matter. A page without `type` is skipped, not an error.
- Core splits pages into sections at headings, with ids `<path without .md>#<anchor>`. Anchors follow the MkDocs `toc` slug rules.
- Core rewrites links between pages into page ids. Relative links resolve against the page's folder; links starting with `/` resolve from the root of `knowledge/`. Links with a scheme and console routes (`/-/…`) are left unchanged.
- The same pages are still fetched as raw files from GitHub by the CLI agent (`dhcli init --agent`, templates in `digitalhub-cli/templates`). Nothing here may break a raw fetch.

## Rules for this work

- **Branch `0.16.1` only. Never touch `0.16`**, or any other branch. `0.17` follows once `0.16.1` is done, as the maintainer decides. The README's rule holds: commit on the version branch, no feature branches.
- The working tree holds uncommitted edits by the maintainer (20 pages, `dhcli` 0.16.1 updates and others). They are the base of this work: never revert or overwrite them. Ask the maintainer to commit them before step 1, so the format change is a diff of its own.
- Do not commit or push unless asked.
- Do not rename, move or delete a page without approval. The CLI templates link to these paths. This plan proposes some moves and new pages; each is done only once the maintainer approves it (marked **Approval** below).
- Never invent a field, kind, state, action or command. Every claim is checked against the sources listed under "Sources of truth".

---

## 1. Format and layout (OKF v0.2)

The standard is the published spec: `GoogleCloudPlatform/knowledge-catalog`, `okf/SPEC.md` (v0.2; last changed 2026-08-21). No v0.3 is published in that repository: follow v0.2. The sample bundle `okf/bundles/acme_retail` shows the conventions in use. Read both before starting.

What OKF fixes, and what it means here:

- **Bundle** (§3): a directory of Markdown files. `knowledge/` is the bundle root. A tarball of the directory is a valid distribution (section 2).
- **Reserved files** (§3.1): `index.md` (listing, §8) and `log.md` (history, §9), at any level. **Every other `.md` file is a concept**, and must have front matter with a non-empty `type` (§11).
- **Concept id** (§2): the path without `.md` (`runtimes/vllmserve`). Core uses the same id.
- Non-Markdown files (`llms.txt`) are outside the format and may stay.

### Concept front matter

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

- **`type`** (required by OKF): the **subject** of the page. Agreed values:

  | `type` | Folder | Example |
  |---|---|---|
  | `entity` | `entities/` | `entities/model.md` |
  | `runtime` | `runtimes/` | `runtimes/vllmserve.md` |
  | `platform` | `management/` | `management/keys-and-lifecycle.md` |
  | `cli-reference` | `cli/` | `cli/execution-and-runs.md` |
  | `sdk` | `sdk/` | `sdk/handler-authoring.md` |

  A page can have a type that differs from its folder when its subject differs.
- **`title`** and **`description`**: recommended by OKF, required here. `description` is one sentence written for routing: an agent picks the page from it, and the `index.md` listings repeat it.
- **`tags`**: optional. The Diátaxis form goes here when useful (`tutorial`, `how-to`, `reference`, `explanation`), along with topic words.
- **`status`** (§5.4): `draft | stable | deprecated`, absent = `stable`.
- **`sources`** (§5.1): the provenance of the page: the core files, schemas and CLI sources its claims come from. Absolute URLs pinned to a ref: the core commit used until the `0.16.1` tag exists, then the tag. Attribute a single claim with a footnote keyed to a source `id` (`[^core-design]`) when the page mixes sources. This is where the checks of section 3 are recorded.
- **`generated`** (§5.2): who wrote the current content, and when. Actors (§7): `process:generate_agent_knowledge` for the generator, `claude-code/<model>` for an agent, `human:<id>` for the maintainer (the maintainer gives the id).
- **`verified`** (§5.2): who checked the content against its sources. An agent that checked every claim adds itself (trust tier: machine-confirmed); the maintainer's review adds a `human:` entry (human-reviewed).
- **Timestamps**: ISO 8601 with an explicit offset (`2026-12-18T10:00:00Z`), never a bare date.
- **Not used**: `resource` (the pages describe kinds and procedures, not one addressable asset), `stale_after` (each release branch pins its content), the Attested Computation family (§10).
- **No other keys.** OKF allows extensions, but none is needed.

**Migrating the existing front matter.** Today two shapes coexist, and neither matches:

- `entities/`, `runtimes/` and `sdk/sdk-fallback.md` have only `title` and `description`. Add `type`.
- `cli/`, `management/`, the other `sdk/` pages and the root `index.md` have `id`, `domain`, `type` (a form: `operational_guide`, `reference`, `runbook`, `index`, `domain_index`, `runtime_specification`, `knowledge_catalog`), `version`, `tags`, `summary`, and some `commands` and `schemas`, without `title` or `description`. For these:
  - `type` becomes the subject; the form moves to `tags`;
  - `summary` becomes `description`;
  - `title` is the page's H1, which then leaves the body (below);
  - `schemas` and `commands` become `sources` entries (core schema files, CLI source files);
  - `id` (the path is the id), `domain` (the type is the subject) and `version` (the branch is the version) are dropped.

### Body layout

As in the spec's examples and its sample bundle:

- **No H1 title** in the body: the title is in the front matter.
- **Top-level sections are `#` headings**, subsections `##` and `###`. Today's pages use `# Title` then `## 1. …`: drop the H1 and promote every heading one level.
- **No numbering in headings** (`## 1. Deploying an LLM` → `# Deploying an LLM`): anchors stay stable when sections move. No link uses an anchor today, so nothing breaks.
- **Conventional headings** (§4.2), where they apply:
  - `# Schema` for the fields of a kind: the generated spec blocks go under it, one `##` per kind;
  - `# Examples` for manifests and example operations;
  - `# Deprecated` as the first section of a deprecated concept, linking the page that replaces it (as `metrics/gross-margin-legacy.md` in the sample bundle). OKF has no `superseded_by` key: the link in this section is the replacement.

### Listings: every `index.md`

`index.md` holds no front matter, except `okf_version: "0.2"` at the bundle root (§8, §12). Its body is sections of entries, generated from the concepts' front matter:

```markdown
# Runtimes

* [Python Runtime](python.md) - Run Python code as batch jobs, services or image builds.
* [vLLM Serve Runtime](vllmserve.md) - Serve LLMs, speech and embedding models with vLLM.
```

The root `index.md` lists the subdirectories, each with a one-line description, as the sample bundle does.

Today's `index.md` pages are not listings. They hold content: a 350-line catalog (root), a runtime decision matrix, the manifest anatomy, the architecture, the CLI cheatsheet and SDK install notes. Their content moves into concepts, and the `index.md` files are regenerated as listings. **Approval** for the new pages, proposed as:

| From | To (new concept) | `type` |
|---|---|---|
| `index.md` catalog front matter | dropped: it duplicates `llms.txt` and the listings | |
| `index.md` "Version-pinned navigation" | the header of `llms.txt`, which the raw-fetching CLI agent reads | |
| `entities/index.md` | `entities/overview.md` | `entity` |
| `runtimes/index.md` | `runtimes/choosing-a-runtime.md` | `runtime` |
| `management/index.md` | `management/architecture.md` | `platform` |
| `cli/index.md` | `cli/overview.md` | `cli-reference` |
| `sdk/index.md` | `sdk/overview.md` | `sdk` |

The generated blocks in today's index pages (`entity-kinds`, `runtime-matrix`) move with their content.

### Files that are not concepts

- `knowledge/CONTRIBUTING.md` is a non-reserved `.md` file without `type`: the bundle is not conformant while it is there, and a `type` would make it served knowledge. **Approval**: move it out of the bundle, to the repository root as `CONTRIBUTING-knowledge.md`, and link it from the README.
- `log.md` (§9) is optional. Propose to the maintainer one at the bundle root recording each release's changes to the knowledge, starting with this migration.
- `llms.txt` stays, for agents fetching over the web. It is generated (below).

### Links and anchors

- Links between pages stay relative and point to files (`../entities/model.md#…`). OKF recommends `/`-rooted links (§6.1), but they would break a raw fetch from GitHub, where `/` is the host root. OKF allows relative links.
- An anchor in a link must match the MkDocs `toc` slug of the target heading: lowercase, punctuation removed except `-` and `_`, spaces as `-`. Keep headings stable once linked.
- No links outside `knowledge/`, except absolute URLs and console route examples.

### Tooling

- `scripts/generate_agent_knowledge.py`:
  - Parse front matter with PyYAML (installed in CI with MkDocs), with the timestamp resolver removed, so that `generated.at` stays the string written. The current line parser breaks on lists such as `tags` and on nested keys such as `generated`.
  - Generate every `index.md` as an OKF listing from the concepts' front matter, and the root one with `okf_version`.
  - Generate `llms.txt` with one H2 section per `type`, not per folder, and a new header: not "for agents operating the platform via the `dhcli` CLI". Keep the version-pinned navigation note.
  - Put the spec blocks under `# Schema`, one `##` per kind, and the run kinds of each task as `###`.
  - Remove the text that breaks the wording rules (section 3): the matrix header "Tasks (`dhcli run <task>`)", the rows that teach `<task>:run` and `<function-kind>+<action>`, the comment on `RUN_MANAGED_FIELDS`. State the real kind names, nothing derived.
  - Keep `--check`.
- `scripts/test_agent_links.py`: test branch `0.16.1` (today it tests `0.16` and `0.17`). Replace `test_catalog_paths_are_relative_to_knowledge`, which parses the root catalog that goes away.
- `scripts/test_agent_knowledge.py`, new. Conformance (§11) and our own rules:
  - every non-reserved `.md` in `knowledge/` has parseable front matter with a non-empty `type` from the agreed set, and a `title` and `description`;
  - every `index.md` has no front matter (the root one: only `okf_version`), its entries link to existing files, and every concept of its folder is listed;
  - `status` takes only the allowed values; a `deprecated` page starts with `# Deprecated`, which links an existing page;
  - `generated.by` and `verified[].by` follow the actor convention; every timestamp has a time and an offset;
  - every relative link resolves to a file, every anchor to a heading slug;
  - no `dhcli` outside `type: cli-reference` pages. **Add this check in step 3, not step 1**: 37 pages outside `cli/` name `dhcli` today, and a failing check would stop the archive (section 2).
- `CONTRIBUTING-knowledge.md` (moved, above):
  - the front matter rules of this section: `type`, `title`, `description` required; `tags`, `status`, `sources`, `generated`, `verified` optional;
  - the body layout, the listings, and the agreed `type` values;
  - that core packages `knowledge/` per version (section 2) and serves it through MCP;
  - the wording rule and the clients (section 3);
  - remove rule 4 ("CLI on the host, SDK in the container", "fallback").

---

## 2. Pipeline: `knowledge.tar.gz` for `0.16.1`

`update-docs.yaml` on `0.16.1` already publishes the branch at `site/0.16.1`. Inside its loop over versions, after the portals are moved into `site/$v`:

```sh
if [ -d knowledge ]; then
  if python3 -m unittest discover -s scripts -p 'test_agent_*.py'; then
    mkdir -p site/$v
    tar --sort=name --mtime='@0' --owner=0 --group=0 --numeric-owner -cf - knowledge \
      | gzip -n > site/$v/knowledge.tar.gz
    echo "Packaged knowledge for $v"
  else
    echo "::warning::knowledge checks failed for $v, archive not updated"
  fi
fi
```

- **Archive layout:** the root folder inside the archive is `knowledge/`, the bundle exactly as in the repository. Core takes the pages from there and skips what has no `type`.
- **Deterministic:** sorted entries, fixed times and owners, and `gzip -n` mean the same content always gives the same bytes.
- **Branches without `knowledge/`** (0.15 and older) are skipped. On a `create` event, the workflow of the triggering branch rebuilds every version, so the `if` matters. The step must also go into the workflow of every later version branch (`0.17`, and any new one), or a `create` from it rebuilds `0.16.1` without the step; the archive already published then stays, since the `gh-pages` step only copies files over.
- **Failed checks** skip the archive with a warning and the site still deploys; the previous archive stays published, as above. Confirm this behavior with the maintainer before relying on it.
- **Verify after the first push** (pushing is the maintainer's call):
  - `curl -sfI https://scc-digitalhub.github.io/docs/0.16.1/knowledge.tar.gz` returns 200;
  - `curl -sf https://scc-digitalhub.github.io/docs/0.16.1/knowledge.tar.gz | tar tzf -` lists the pages.
- **Locally:** run the same `tar … | gzip -n` command, list the archive, and run it twice to compare checksums.

---

## 3. Content aligned with core

### Sources of truth

Use these, in this order, from digitalhub-core `main` (`../digitalhub-core`), and record what each page used in its `sources`:

1. **The code**, and the exported JSON schemas in `schemas/specs/<entity>/<kind>.json`. The schemas are exported by running core with the Spring profile `generate-schemas` (`SchemaExportRunner`, which writes `specs/` in the working directory). The committed schemas were last updated on 2026-12-09. If a page needs something newer, ask the maintainer to re-export.
2. **The design documents** in `docs/`:
   - `core-design.md`: entities, states, actions, deletes, files, runs, identity;
   - `runtimes-design.md`;
   - `frameworks-design.md`;
   - `triggers-design.md`;
   - `providers.md`;
   - `auth.md`;
   - `metrics.md`.
3. **The MCP primer**, `modules/mcp/src/main/resources/mcp/instructions.md`: the rules agents get from core, written compactly.
4. For `cli/` pages only: the CLI source, `digitalhub-cli/pkg/cmd`.

**Never use `docs/*-plan.md`.** Plans describe work that isn't done, or is only proposed. They don't describe what core does.

The parent of a kind (`of`: the task kind of a run kind, the executable of a task kind) and the actions of a kind are not in the exported files. A running core serves them (`describe`, `/api/v1/schemas`, `/{id}/actions`). When a page needs them and no core is running, ask.

### Clients and wording

CLI, MCP, SDK and console are different clients with different purposes. None is a fallback for another, and no page may present one that way. **The maintainer states each client's purpose in one line** for `CONTRIBUTING-knowledge.md`; a draft to confirm:

- **CLI** (`dhcli`): a terminal client of core.
- **MCP**: core's tools for agents.
- **SDK** (Python): a library for code running inside runs and notebooks.
- **Console**: the web interface for people.

The knowledge is for any agent, whatever client it uses. Outside the client pages:

- **Name the operation on the core model, not a client command:**
  - create a function of kind `vllmserve-text` with this spec;
  - create a run of kind `vllmserve-text+serve:run` for it, then perform `RUN` when its state allows;
  - get the run's logs.

  The verbs follow core: create, get, list, update, delete, perform an action, plus logs, metrics, relationships and files of an object.
- **YAML manifests stay.** `kind`, `name`, `metadata` and `spec` are the object itself, whatever the client.
- **Client pages say how one client performs operations**, and only there:
  - `cli/` (`type: cli-reference`) maps operations to `dhcli` commands. Each command must exist in `digitalhub-cli/pkg/cmd`.
  - `sdk/` (`type: sdk`) covers the SDK for its own purpose: code inside runs (handlers, data access, logging, pipeline DSLs) and notebooks.

**`sdk/sdk-fallback.md` goes.** Its purpose (the SDK as a fallback for CLI gaps), its wording and its content are wrong. What it covers (running a workflow, creating a secret, attaching a trigger) are core operations, which belong on `entities/workflow.md`, `entities/secret.md` and `entities/trigger.md`. The CLI templates link the page four times, so:

1. In step 1, it becomes `status: deprecated`. Its body is replaced by a `# Deprecated` section only, linking those three pages. The wrong content is removed.
2. Once the CLI templates no longer link it, it is deleted. **Approval**: ask the maintainer, naming the file, before deleting it.

Also remove the fallback framing elsewhere: `entities/workflow.md` ("executed via the SDK fallback"), the SDK overview ("SDK vs `dhcli`"), and the descriptions and listings that mention it.

### Core facts to check on every page

Check each against the sources; don't copy it from here.

- **Relations between kinds:**
  - Kinds are related by declaration (`of` on the schema), not by naming.
  - State the real kind names (`python+job`, `python+job:run`) as facts. Never teach a rule that derives one name from another (`<task kind>:run`, `kind.split('+')`).
  - Point the reader to the declared relations instead.
- **Running an executable** (`core-design.md` "Runs and runnables", primer):
  - Create a run whose spec names the task kind and the function or workflow.
  - Core finds or creates the task: tasks are not created by hand.
  - Then perform the actions the run's state allows (BUILD, RUN, STOP, RESUME, as listed for the kind).
- **States and actions:**
  - State changes happen through actions, never by editing the status.
  - Which actions a kind has comes from core (`/actions`, `describe`), not from a fixed table in a page.
  - Transient states are left by core on its own; agents wait and check again.
- **Versions:**
  - Versioned entities keep a version per change.
  - The "latest" is the most recently created, not necessarily `READY`.
  - The spec never changes from outside (update leaves it as is); core's own processing can update it, as when a completed build writes its result into the same version. A new spec is a new version: create with the same name.
- **Update:** changes metadata, status and extensions only.
- **Keys:** `store://<project>/<entity>/<kind>/<name>:<id>` is that version; without `:<id>` it is the latest. The reference to a function or workflow in a run spec has its own form (`<kind>://<project>/<name>:<id>`, per the primer); check it.
- **Files:** data is registered by path (`s3://`, `https://`, `sql://`). Check `core-design.md` "Files and ownership" for uploads and the `UPLOADING` state.
- **Secrets:**
  - Named in `spec.secrets`, never as values in specs.
  - Platform credentials are already in every run (`providers.md`).
  - Check how secrets are stored in this version before stating where values live.
- **Triggers:** scheduler and lifecycle triggers, as in `triggers-design.md`.
- **Metrics and logs:** as in `metrics.md`, and the logs of a run per container.

### Coverage

Compare the pages with core's kinds before editing. Report the gaps to the maintainer first, and write new pages only after approval. All of these kinds ship in core `0.16.1-beta9`, so they are in scope for `0.16.1`:

- **Function kinds** (`schemas/specs/function`): `container`, `dbt`, `flower-app`, `flower-client`, `flower-server`, `guardrail`, `huggingfaceserve`, `hydra`, `kubeai-speech`, `kubeai-text`, `mlflowserve`, `openinference`, `python`, `ray`, `servicegraph`, `sklearnserve`, `tvm`, `vllmserve-pooling`, `vllmserve-speech`, `vllmserve-text`.
- **Workflow kinds:** `hera`, `kfp`.
- **Model kinds:** `huggingface`, `mlflow`, `model`, `onnx`, `sklearn`, `tflite`, `tvm-ir`, `tvm-so`. The last four are only in the generated block of `entities/model.md`, not in its text.
- **Task kinds with no page:** `hydra+build`, `hydra+job`, `hydra+subtask`, `ray+build`, `ray+job`, `servicegraph+serve`, `tvm+build`, `tvm+compile`, `tvm+serve`.
- **Runtimes with no page in `knowledge/runtimes/`:** `hydra`, `ray`, `servicegraph`, `tvm`. The `0.16.1` user portal documents TVM; use it to find what to check, never as a source.
- **Entity folders in the schemas with no entity page:** `containerimage`, and `extension`/`extensiondefinition`, which may not need one.
- **KubeAI:** the maintainer has marked it deprecated (`runtimes/kubeai.md`). Core's code and schemas don't mark it. In step 1 it gets `status: deprecated` and a `# Deprecated` section linking `vllmserve.md`.
- Some kinds may be experimental or internal. Whether each gets a page is the maintainer's call.

### Generated blocks

- `--check` fails today: 15 pages are out of date against the core `main` schemas (the console i18n file is present, so the drift is real). Regenerate in step 1 with `python scripts/generate_agent_knowledge.py --schemas ../digitalhub-core/schemas/specs`, after the maintainer's edits are committed, then run `--check`.
- The generator matches task kinds to functions by name prefix (`tasks_for`). Every task kind has a run schema today, but a runtime whose task names don't follow the prefix would be missed: check the output against the schemas.

### Per page

For each page:

1. Read it.
2. List every claim it makes: kinds, fields, states, actions, steps, defaults.
3. Check each against the sources, and record them in `sources` (and footnotes where the page mixes sources).
4. Fix the wording to name operations.
5. Update `generated`; add a `verified` entry for the check.
6. Run the checks.

Report the claims you couldn't verify instead of keeping them silently.

---

## Follow-ups outside this repository

Done in the other working trees on the maintainer's request (2026-12-18), not committed.

- **Core, `docs/mcp-plan.md` §5.8** (updated; §8 step 1 too):
  - the docs version is `0.16.1`, not the `major.minor` branch (`core 0.16.x → branch 0.16`); `docs.version` in the pom says so;
  - OKF bodies use `#` for top-level sections: the section split must include `#`, not only `##`/`###`;
  - `superseded_by` is not an OKF key: a deprecated page has `status: deprecated` and a `# Deprecated` section linking its replacement;
  - folder `index.md` files are listings without `type`, skipped; `CONTRIBUTING.md` leaves the bundle;
  - the format reference is OKF v0.2 as published; v0.3 is not.
- **CLI, `digitalhub-cli`:**
  - `dhcli init --agent` pinned knowledge links to the `major.minor` branch. Now (`handlers/init/agents.go`, with `agents_test.go`) it picks the most specific docs branch whose `knowledge/llms.txt` exists: the core patch, then lower patches, then `major.minor`, unprobed (core `0.16.1` → `0.16.1`).
  - Templates and skills: no links to `sdk/sdk-fallback.md` and no fallback framing; deprecations marked; links only to paths present on both layouts, because released CLIs fetch the templates from CLI `main` but still pin `0.16`.
  - When that CLI change is committed: update the `--agent` row of [CLI Auth and Environment](knowledge/cli/auth-and-env.md) (it describes `8646fe6`) and its `cli-init-agents` source commit.
  - Bugs found while aligning (CLI `docs/bugs-plan.md`): `create artifact|dataitem|model --ready`, `dhcli run -f` sends `extensions`, secret names checked against `^[\w-]+$`, triggers not versioned (get, delete, run, stop by id only). The pages already describe them: [CLI Object Operations](knowledge/cli/crud-and-yaml-anatomy.md), [CLI Runs](knowledge/cli/execution-and-runs.md), [CLI Files and Services](knowledge/cli/storage-and-services.md), [Guardrail Runtime](knowledge/runtimes/guardrail.md). When that CLI change is committed: move their CLI sources from `8646fe6` to that commit.

---

## Order of work

0. **Before starting:** the maintainer commits their edits on `0.16.1`, and approves (or changes) the moves and new pages marked **Approval**.
1. **Format** (section 1), content unchanged except where the format moves it:
   - migrate the front matter of every concept, and the body layout;
   - move the index content into the new concepts, and generate the listings;
   - move `CONTRIBUTING.md` out of the bundle and rewrite it;
   - mark `kubeai` and `sdk-fallback` deprecated;
   - update the generator and the tests (without the `dhcli` check), and regenerate the blocks.

   This alone lets core serve the pages.
2. **Pipeline** (section 2): the archive step in `update-docs.yaml` on `0.16.1`; once pushed, verify at the URL. This unblocks the core build (core `docs/mcp-plan.md` §8, step 5.4).
3. **Content** (section 3):
   - report the coverage gaps first;
   - then align page by page;
   - folder by folder, in this order: `entities/`, `runtimes/`, `management/`, `sdk/`, `cli/`;
   - add the `dhcli` check once no page outside `cli/` names `dhcli`.

   Every push to `0.16.1` republishes the archive, so content can improve after core has started using it. Content has to be done before the console agent is assessed against it.

Done when:
- `knowledge/` is a conformant OKF v0.2 bundle: every non-reserved `.md` has `type`, every `index.md` is a listing;
- every concept has `type`, `title` and `description`;
- the checks pass, the `dhcli` check included, and `--check` is clean;
- `https://scc-digitalhub.github.io/docs/0.16.1/knowledge.tar.gz` is published and deterministic;
- no page outside `cli/` names `dhcli`, and no page presents one client as a fallback for another;
- every claim has been checked against core and recorded in `sources`, or reported.
