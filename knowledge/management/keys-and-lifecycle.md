---
type: platform
title: Keys, Versions and Lifecycle
description: How core addresses objects (store keys, function and workflow references, source URIs), how versions work, which states and actions objects have, and the console routes of an object; read it before writing references or changing states.
tags: [reference, keys, versioning, state, lifecycle, console]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: triggers-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/triggers-design.md
    title: Triggers design
  - id: keys
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/Keys.java
    title: Key and reference patterns
  - id: key-utils
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/utils/KeyUtils.java
    title: Key building
  - id: run-spec-accessor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/accessors/spec/RunSpecAccessor.java
    title: Run spec references
  - id: run-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractFunctionBaseRuntime.java
    title: Run build (task lookup and creation)
  - id: run-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/service/RunEntityServiceImpl.java
    title: Run service
  - id: entity-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseEntityController.java
    title: Entity API (versions, delete, forced update)
  - id: entity-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/services/BaseEntityServiceImpl.java
    title: Entity service
  - id: builder-tool
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/core-builder-tool/builder-tool.sh
    title: Init container (context fetch)
  - id: run-state
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/lifecycle/RunState.java
    title: RunState
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle
    title: Run state machine (RunFsmFactory, BaseRunState)
  - id: state
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/models/enums/State.java
    title: State
  - id: console-app
    resource: https://github.com/scc-digitalhub/digitalhub-console/blob/1ab5bc78fa166c833d7a400e9010d16a6388bc30/src/App.tsx
    title: Console routes
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
---

# Keys

An object is addressed by its `id`, or by its key[^primer]:

```text
store://<project>/<entity>/<kind>/<name>:<id>    that version
store://<project>/<entity>/<kind>/<name>         the latest version
```

- `<entity>` is the entity type in lowercase: `function`, `workflow`, `run`, `artifact`, `dataitem`, `model`, `secret`, `trigger`, `containerimage`, ...
- In the key the name is lowercased, runs of whitespace become `__`, and the characters `! $ ' ( ) + , ; = @` are percent-encoded[^key-utils]. Names of lowercase letters, digits and hyphens appear unchanged ([Governance and Security](governance-and-security.md)).
- `:<id>` is left out when the id equals the name[^key-utils].
- Every object carries its own `key`: read it from the object instead of building it.

Example: `store://analytics/dataitem/table/customers:9d249ef7762349e2a532e883ac4c378e`.

## References in specs

| Field | Form |
| :--- | :--- |
| `spec.function`, `spec.workflow` of a run or task | `<kind>://<project>/<name>:<id>`, not the store key[^primer]. Without `:<id>` core takes the latest version of that name[^run-builder]. |
| `spec.task` of a run | the task kind (`python+job`), or `<task kind>://<project>/<task id>`. Core writes the second form when it builds the run[^run-spec-accessor]. |
| `spec.inputs`, model URLs and other references | store keys[^primer]. |
| parameters | plain values[^primer]. |

The project in `spec.task` must be the run's project, or core rejects the run with `project mismatch`[^run-service].

## Source code

Functions and workflows that run code take it in `spec.source`: `lang`, `handler`, and either `base64` (the code base64 encoded on one line, inline) or `source` (a URI)[^primer]. What `handler` names depends on the runtime: see its page, for example [Python Runtime](../runtimes/python.md).

When `source` is a URI, the init container of the run fetches it before the main container starts. It accepts these schemes[^builder-tool]:

| Scheme | Fetched as |
| :--- | :--- |
| `git+https://<host>/<repo>[#<ref>]` | a clone of the repository, at `<ref>` when given; credentials from the variables `GIT_TOKEN`, or `GIT_USERNAME` and `GIT_PASSWORD`, when the run has them (name them in `spec.secrets`) |
| `s3://<bucket>/<path>` | a file, or a folder when the path ends with `/` |
| `zip+s3://<bucket>/<path>.zip` | an archive, unpacked |
| `http://`, `https://` | a single file |
| `zip+http://`, `zip+https://` | an archive, unpacked |
| `store://...` | the files of an object of the catalog |

A `source` without a scheme is a path inside the container: nothing is fetched.

# Versions

Functions, workflows, artifacts, dataitems, models and container images are versioned: each version has its own `id`, all share the `name`[^primer].

- The latest version is the most recently created, not necessarily `READY`: check `status.state`[^primer].
- The spec never changes from outside; only core's own processing updates it (a completed build writes its result into the same version). To change it, create again with the same name: core adds a version[^primer]. A name that exists with another kind is rejected with `name already exists with different kind`[^entity-service].
- Update changes metadata, status and extensions; the spec of the request is ignored[^primer]. Only a forced update, by the owner or an admin, replaces a spec[^entity-controller]; it can break whatever uses the object[^core-design].
- Listing returns the latest version of each name unless all versions are requested[^entity-controller].
- Deleting by id removes that version; deleting by name removes every version of the name[^entity-controller].

Projects, tasks, runs, triggers and secrets are not versioned. A run's spec can change only while the run is `CREATED`, and clients do not write the status of runs core executes[^run-service].

# States and actions

Each kind has a state machine, owned by core. Two rules follow[^core-design]:

- **State changes only through actions.** Perform the actions of the kind on the object; never write `status.state` with an update.
- **Transient states are left by core on its own.** A state is transient when core moves the object out of it by observing something (a pod starting, a job finishing). Wait and get the object again[^primer].

Core lists, for each kind, its states with their `transient` flag and its actions with the states each is available from (`describe`, or `/states` and `/actions` of an object)[^core-design]. These depend only on the kind; compare them with the object's current state. Read them instead of assuming a fixed table.

Actions come in two forms; clients use both in the same way[^core-design]:

- **Genuine actions** move the object: `STOP` on a run, `UPLOAD` on an artifact. The result is the object.
- **Logical actions** leave the object as it is and produce another one. The result is the object produced.

An action not offered for the kind is refused with `Action <name> not supported for <kind>`; an action not possible from the current state with `Invalid transition from state <state> ...`. Nothing is written.

`State` is the common vocabulary of state names[^state]; each entity type uses its own subset. Artifacts, dataitems and models, for example, use `UPLOADING` while files are written (`upload` action), then `READY` or `ERROR`[^core-design]. Triggers move between `CREATED`, `RUNNING`, `STOPPED` and `ERROR` with the actions `RUN` and `STOP`[^triggers-design].

## Runs

`RunState` has `CREATED`, `BUILT`, `READY`, `PENDING`, `RUNNING`, `STOP`, `STOPPED`, `RESUME`, `COMPLETED`, `ERROR`, `DELETING`, `DELETED`[^run-state]. The run state machine every runtime starts from[^run-states]:

| State | Transient | Leaves with |
| :--- | :---: | :--- |
| `CREATED` | no | `BUILD` to `BUILT`; `RUN` to `READY` |
| `BUILT` | no | `RUN` to `READY` |
| `READY` | yes | core: `PENDING`, `RUNNING`, `ERROR` |
| `PENDING` | yes | core: `RUNNING`, `COMPLETED`, `ERROR` |
| `RUNNING` | yes | `STOP` to `STOP`; core: `COMPLETED`, `ERROR` |
| `STOP` | yes | core: `STOPPED`, `ERROR` |
| `STOPPED` | no | `RESUME` to `RESUME`, only where the kind supports resume |
| `RESUME` | yes | core: `RUNNING`, `ERROR` |
| `COMPLETED`, `ERROR` | no | delete only |
| `DELETING` | yes | core: `DELETED`, `ERROR` |

- `BUILD` builds the **run**, not an image: core finds or creates the task of the kind in `spec.task` and merges the function, task and run specs[^run-builder]. Image builds are runs of their own build task kinds.
- Callers can perform `BUILD`, `RUN`, `STOP` and `RESUME`; `ERROR` and `DELETE` belong to core, and a run is deleted with the delete operation[^runtimes-design]. Resume is supported only by runtimes that implement it[^core-design].
- A service run stays `RUNNING` until it is stopped: there, `RUNNING` is the state to wait for.
- On `COMPLETED` and on `ERROR` core removes the run's Kubernetes resources; logs and metrics stay with the run[^run-states].
- A run in `ERROR` does not run again: work from its status and logs ([Troubleshooting](troubleshooting.md)), then create a new run.

# Console routes

The console addresses a project as `/-/<project>`, and the objects in it under that prefix[^console-app]:

| Route | Shows |
| :--- | :--- |
| `/-/<project>` | the project dashboard |
| `/-/<project>/<resource>` | the list of a resource |
| `/-/<project>/<resource>/<id>/show` | one object, by id |
| `/-/<project>/services` | the running services |

`<resource>` is one of `functions`, `workflows`, `runs`, `artifacts`, `dataitems`, `models`, `secrets`, `triggers`, `containerimages`. A deployment may serve the console under a base path: prefix the routes with it.

[^primer]: Core MCP primer
[^core-design]: Core design
[^runtimes-design]: Runtimes design
[^triggers-design]: Triggers design
[^key-utils]: Key building
[^run-spec-accessor]: Run spec references
[^run-builder]: Run build (task lookup and creation)
[^run-service]: Run service
[^entity-controller]: Entity API (versions, delete, forced update)
[^entity-service]: Entity service
[^builder-tool]: Init container (context fetch)
[^run-state]: RunState
[^run-states]: Run state machine (RunFsmFactory, BaseRunState)
[^state]: State
[^console-app]: Console routes
