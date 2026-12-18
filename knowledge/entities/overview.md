---
type: entity
title: Entities Overview
description: The core model of DigitalHub, read first when working with any entity - the entities of a project, which are versioned, how objects are addressed by key, the shape of every object, and how states, updates and deletes work.
tags: [overview, explanation, entities, keys, versions, states]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: keys
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/utils/KeyUtils.java
    title: KeyUtils (key format)
  - id: keys-patterns
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/Keys.java
    title: Name patterns (RFC_1123_PATTERN, SLUG_PATTERN, NAME_PATTERN) as used by each entity class
  - id: run-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/service/RunEntityServiceImpl.java
    title: Run create (generated names)
  - id: function-dto
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-function/src/main/java/it/smartcommunitylabdhub/functions/Function.java
    title: Function object fields
  - id: base-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseEntityController.java
    title: Base entity controller (project check, versions in list, delete by name)
  - id: metadata-base
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/metadata/metadata.base.json
    title: Base metadata schema
  - id: containerimage-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/containerimage/container-image.json
    title: Container image spec schema
  - id: containerimage-build
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-container-images/src/main/java/it/smartcommunitylabdhub/containerimages/ContainerImagesBuildProcessor.java
    title: Container image registration after builds
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

Every object in DigitalHub belongs to a project, has an entity and a kind, and is handled with the same operations: create, get, list, update, delete, perform an action, and describe a kind (its spec schema, actions and states). Objects also have logs, metrics, relationships and files where the entity supports them.[^primer]

# Entities

| Entity | Page | Versioned | What it is |
| :--- | :--- | :---: | :--- |
| `project` | [Project](project.md) | no | The container of every other object, and the root of its files. |
| `function` | [Function](function.md) | yes | Something to execute, of a runtime kind (`python`, `vllmserve-text`, …). |
| `workflow` | [Workflow](workflow.md) | yes | A pipeline to execute, of kind `hera` or `kfp` (deprecated). |
| `task` | [Task](task.md) | no | The binding of a function or workflow to one of its task kinds; created by core. |
| `run` | [Run](run.md) | no | One execution of a task. |
| `artifact` | [Artifact](artifact.md) | yes | Files of any type, registered by path. |
| `dataitem` | [Dataitem](dataitem.md) | yes | Data: files or tables, registered by path. |
| `model` | [Model](model.md) | yes | A trained model, registered by path or by model hub reference. |
| `secret` | [Secret](secret.md) | no | A named project secret, used by runs; its value is stored apart. |
| `trigger` | [Trigger](trigger.md) | no | Creates runs on a schedule or on state changes of other objects. |
| `containerimage` | none | yes | A container image recorded by core (see below). |

Versioned entities keep a version per change. The latest version of a name is the most recently created one, which is not necessarily `READY`: check its `status.state`.[^primer] Listing returns the latest version of each name unless all versions are asked for; deleting by name deletes every version.[^base-controller]

# Keys

An object is addressed by its `id`, or by its key:[^primer]

- `store://<project>/<entity>/<kind>/<name>:<id>` is that version;
- `store://<project>/<entity>/<kind>/<name>`, without `:<id>`, is the latest version;
- `store://<project>` is the key of a project.

`<entity>` is the entity name in lowercase (`function`, `dataitem`, `containerimage`). In a key the name is lowercased, a run of whitespace becomes `__`, and some characters (`!$'()+,;=@`) are percent-encoded; the `:<id>` part is left out only when the id equals the name. Runs get a generated name when created without one, so a run key has both name and id.[^keys][^run-service] [Keys and Lifecycle](../management/keys-and-lifecycle.md) covers keys in more depth.

References inside specs use keys (for example `spec.inputs` of a run, or the model a serving function loads), and parameters are plain values. The one exception is the reference of a run to what it executes: `spec.function` or `spec.workflow` is `<kind>://<project>/<name>:<id>`, not a store key (see [Run](run.md)).[^primer]

Names made of lowercase letters, digits and hyphens are safe everywhere.[^primer] The rules differ per entity:[^keys-patterns]

- projects: `^[a-z0-9-]+$`, 2 to 38 characters;
- functions, workflows, runs, secrets: `^[a-zA-Z0-9._+-]+$`;
- artifacts, dataitems, models, triggers, container images: letters of any alphabet, digits, spaces, dashes and the characters `._~!$'()+,;=@`, without `__` and other than `.` or `..`.

# Shape of an object

An object is the same whatever client creates it. A manifest gives the fields the caller sets:

```yaml
kind: python                 # the kind, within the entity
name: prepare-data           # the name; versions of a versioned entity share it
project: my-project          # must match the project the call is made in
metadata:
  description: "Clean the raw sales data"
  labels:
    - etl
spec:
  # fields of the kind, as in the # Schema section of the entity or runtime page
```

- `metadata` holds `name`, `description` and `labels` (a list of strings), plus other sections such as audit, versioning and relationships.[^metadata-base]
- Core adds `id`, `key`, `user` (the owner), `status` and `extensions`.[^function-dto]
- A call made in a project refuses an object whose `project` is a different one.[^base-controller]
- `describe` gives the kinds of an entity and the spec schema of each; the `# Schema` section of each page lists the fields.[^primer]

# Specs, updates and versions

- The spec of an object never changes from outside: update leaves it as is. A new spec is a new object, or for versioned entities a new version: create with the same name. Core's own processing can update a spec, as when a completed build writes the built image or pipeline into the same version.[^primer]
- Update patches `metadata`, `status` and `extensions` only.[^primer]

# States and actions

- Objects with a lifecycle carry their state in `status.state`. The state changes only through actions: perform one of the actions `describe` lists for the kind, from a state that allows it. Never edit the state in an update.[^primer]
- Some states are transient: core leaves them on its own (a run in `RUNNING`, an object in `DELETING`). Wait, get the object again, and act once its state is no longer transient. `describe` marks which states are transient.[^core-design]
- An object in `ERROR` records something that was written and failed: work from that object (read `status.message`), do not create it again.[^primer]
- Deleting an object cleans up what it owns: child objects, its files, logs, metrics and Kubernetes resources. There is no cascade option. Entities with a lifecycle pass through `DELETING` until everything is gone, or end in `ERROR`.[^core-design]

# Container images

Container images (entity `containerimage`, kind `container-image`) are versioned records of container images. The spec has one field, `image`.[^containerimage-schema] Core registers one, as `READY`, when a run that builds an image completes.[^containerimage-build] There is no page of their own: get and list them like any other entity.

[^primer]: Core MCP primer for agents
[^core-design]: Core design
[^keys]: KeyUtils (key format)
[^function-dto]: Function object fields
[^keys-patterns]: Name patterns as used by each entity class
[^run-service]: Run create (generated names)
[^base-controller]: Base entity controller (project check, versions in list, delete by name)
[^metadata-base]: Base metadata schema
[^containerimage-schema]: Container image spec schema
[^containerimage-build]: Container image registration after builds

<!-- BEGIN GENERATED: entity-kinds -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

| Entity | Kinds |
| :--- | :--- |
| [project](project.md) | `project` |
| [artifact](artifact.md) | `artifact` |
| [dataitem](dataitem.md) | `croissant`, `dataitem`, `table` |
| [model](model.md) | `huggingface`, `mlflow`, `model`, `onnx`, `sklearn`, `tflite`, `tvm-ir`, `tvm-so` |
| [function](function.md) | `container`, `dbt`, `flower-app`, `flower-client`, `flower-server`, `guardrail`, `huggingfaceserve`, `hydra`, `kubeai-speech`, `kubeai-text`, `mlflowserve`, `openinference`, `python`, `ray`, `servicegraph`, `sklearnserve`, `tvm`, `vllmserve-pooling`, `vllmserve-speech`, `vllmserve-text` |
| [workflow](workflow.md) | `hera`, `kfp` |
| [secret](secret.md) | `secret` |
| [trigger](trigger.md) | `lifecycle`, `scheduler` |
| containerimage | `container-image` |
| [task](task.md), [run](run.md) | the task kinds and run kinds of each function and workflow kind are listed in [Choosing a Runtime](../runtimes/choosing-a-runtime.md) |

<!-- END GENERATED: entity-kinds -->
