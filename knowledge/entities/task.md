---
type: entity
title: Task Entity
description: Tasks, which bind a function or workflow version to one of its task kinds - created by core when a run is built, never by hand; how a run's spec.task is resolved, how task and run specs combine, and what deleting a task removes.
tags: [reference, explanation, task, run]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: function-runtime-base
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractFunctionBaseRuntime.java
    title: Task lookup and creation for function runs
  - id: workflow-runtime-base
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractWorkflowBaseRuntime.java
    title: Task lookup and creation for workflow runs
  - id: run-created
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/RunStateCreated.java
    title: Run BUILD transition (runtime build)
  - id: run-spec-accessor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/accessors/spec/RunSpecAccessor.java
    title: Task reference forms in a run spec
  - id: python-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/PythonRuntime.java
    title: Python runtime (merge of function, task and run specs)
  - id: task-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/task/python+job.json
    title: Task spec schema (python+job)
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Delete and finalize)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A task binds one version of a function or workflow to one of its task kinds (`python+job`, `vllmserve-text+serve`, `hera+pipeline`, …). Runs are runs of a task. Tasks are not versioned and have no states.

**Tasks are created by core, never by hand.** To execute something, create a run; core finds or creates its task.[^primer]

# How core finds the task

A run names its task in `spec.task`, in one of two forms:[^run-spec-accessor]

- the task kind, `python+job`, together with the function or workflow version in `spec.function` or `spec.workflow` (`<kind>://<project>/<name>:<id>`): this is the form to use;
- a task reference, `<task kind>://<project>/<task-id>`, for a task that already exists.

When the run is built (the `BUILD` action, from `CREATED`), core resolves the task kind: it looks for a task of that kind on the function or workflow version, and creates one with an empty spec when there is none. It then rewrites the run's `spec.task` as the task reference and `spec.function` (or `spec.workflow`) as the full reference with the version id.[^run-created][^function-runtime-base][^workflow-runtime-base]

# Task and run specs

A task spec holds the reference to its function or workflow (`spec.function` or `spec.workflow`) and the execution settings of its kind, such as `resources`, `envs`, `secrets`, `volumes` and `profile` for `python+job`.[^task-schema]

Every run kind includes the fields of its task kind: set them on the run. When the run is built, its spec is merged with the task's, and a value set on the run wins over the task's.[^python-runtime] Since core creates tasks with an empty spec, the run is where execution settings go.

# Delete

Deleting a task deletes its runs, then the task. Deleting a function or workflow version deletes its tasks.[^core-design]

[^primer]: Core MCP primer for agents
[^function-runtime-base]: Task lookup and creation for function runs
[^workflow-runtime-base]: Task lookup and creation for workflow runs
[^run-created]: Run BUILD transition (runtime build)
[^run-spec-accessor]: Task reference forms in a run spec
[^python-runtime]: Python runtime (merge of function, task and run specs)
[^task-schema]: Task spec schema (python+job)
[^core-design]: Core design (Delete and finalize)
