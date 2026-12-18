---
type: entity
title: Artifact Entity
description: Artifacts, versioned files of any type - registering existing files by path, uploading new files through the UPLOADING state, the artifact states and actions, using artifacts in runs, and what deleting one removes.
tags: [reference, how-to, artifact, files, upload]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Files and ownership)
  - id: artifact-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-artifact/src/main/java/it/smartcommunitylabdhub/artifacts/lifecycle/ArtifactFsmFactoryBuilder.java
    title: Artifact states and actions
  - id: artifact-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-artifact/src/main/java/it/smartcommunitylabdhub/artifacts/specs/ArtifactBaseSpec.java
    title: Artifact spec
  - id: path-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/files/BaseFilesPathProcessor.java
    title: Path assigned on UPLOADING
  - id: files-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-files/src/main/java/it/smartcommunitylabdhub/files/controllers/BaseEntityFilesController.java
    title: Files of an object (download, upload, info)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

An artifact is a file or a folder of any type (archives, configurations, reports, plots, binaries) tracked by core. Its only kind is `artifact`.

- Artifacts are versioned. The key of a version is `store://<project>/artifact/artifact/<name>:<id>`.
- `spec.path` is where the content is (a file or a folder); `spec.src_path` optionally records where it came from.[^artifact-spec]

Files are never sent inside the object: an artifact is registered by its path, and new files are written to the store, not passed to core.[^primer]

# Registering existing files

When the files already exist, create the artifact with their location in `spec.path` (`s3://…`, `https://…`), then perform `READY`.[^primer][^artifact-fsm] Files outside the project's own folders are never owned: deleting the artifact leaves them in place.[^core-design]

# Uploading new files

1. Create the artifact. `spec.path` may be left out.
2. Perform `UPLOAD`: the artifact moves to `UPLOADING`. On this step core sets an empty `spec.path` to the artifact's own folder, `<store>/<project>/artifact/<name>/<id>/`, or checks the path given: inside the artifact folders it must be a folder of the same name (any version, to reuse files of a previous one), inside the folder of another entity it is refused, and anywhere else it is accepted but not owned. An invalid path moves the artifact to `ERROR`.[^core-design][^path-processor]
3. Write the files to `spec.path`. Clients holding storage credentials write there directly; others ask core for upload links, which core issues only while the object is `UPLOADING` and only inside its folder.[^core-design][^files-controller]
4. Perform `READY` when the files are in place, or `ERROR` if the upload failed.[^artifact-fsm]

To add or replace files later, perform `UPLOAD` again on a `READY` artifact and repeat. The content changes in place: `READY` does not freeze it, and `UPLOADING` is not a lock (runs reading the artifact are not blocked, and concurrent uploads are not prevented).[^core-design]

Moving local files to the store is the job of a client: see [Storage and Services](../cli/storage-and-services.md) for the CLI.

# States and actions

| State | Actions available |
| :--- | :--- |
| `CREATED` | `UPLOAD`, `READY`, `ERROR` |
| `UPLOADING` | `READY`, `ERROR` |
| `READY` | `UPLOAD`, `READY`, `ERROR` |
| `ERROR` | `UPLOAD`, `READY`, `ERROR` |

Deleting passes through `DELETING` to `DELETED`.[^artifact-fsm] `describe` lists the same actions for the kind.

# Files of an artifact

Get the files of an artifact to obtain download links for its content, or its files info: path, name, content type, size, last change and hash of each file. A client that uploads files concludes the upload in `READY` with the updated files info.[^files-controller][^core-design]

# Using an artifact in a run

A run that consumes an artifact names its key in `spec.inputs`, for run kinds that have inputs (for example `python+job:run`):[^primer]

```yaml
spec:
  inputs:
    config_file: store://my-project/artifact/artifact/training-config:<id>
```

How code inside the run reads it is covered in [Handler Authoring](../sdk/handler-authoring.md).

# Delete

Deleting a version removes its own folder, `<store>/<project>/artifact/<name>/<id>/`, once no other version of the same name still uses it. Files outside the project's folders are never removed.[^core-design]

# Examples

```yaml
kind: artifact
name: training-config
project: my-project
metadata:
  description: "Hyperparameter configuration"
  labels:
    - config
spec:
  path: s3://datalake/my-project/configs/training-config.yaml
```

[^primer]: Core MCP primer for agents
[^core-design]: Core design (Files and ownership)
[^artifact-fsm]: Artifact states and actions
[^artifact-spec]: Artifact spec
[^path-processor]: Path assigned on UPLOADING
[^files-controller]: Files of an object (download, upload, info)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `artifact`

Schema: `schemas/specs/artifact/artifact.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |
| `spec.src_path` | string |  | URI pointing to the source |

<!-- END GENERATED: spec-reference -->
