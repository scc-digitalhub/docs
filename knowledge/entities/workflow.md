---
type: entity
title: Workflow Entity
description: Workflows, the versioned pipelines of kind hera or kfp - their spec, how a workflow is built and then run as a pipeline through runs, the step runs a pipeline creates, and versions.
tags: [reference, how-to, workflow, pipeline, hera, kfp]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: hera-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/workflow/hera.json
    title: Hera workflow spec schema
  - id: kfp-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/workflow/kfp.json
    title: KFP workflow spec schema
  - id: hera-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/HeraRuntime.java
    title: Hera runtime (build result stored in the workflow)
  - id: hera-pipeline-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/runners/HeraPipelineRunner.java
    title: Hera pipeline runner (requires a build)
  - id: kfp-pipeline-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kfp/src/main/java/it/smartcommunitylabdhub/runtime/kfp/runners/KFPPipelineRunner.java
    title: KFP pipeline runner (requires a build)
  - id: kfp-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kfp/src/main/java/it/smartcommunitylabdhub/runtime/kfp/KFPRuntime.java
    title: KFP runtime (build result stored in the workflow)
  - id: run-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/run
    title: Run spec schemas (hera+build:run, hera+pipeline:run, kfp+build:run, kfp+pipeline:run)
  - id: workflow-runtime-base
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractWorkflowBaseRuntime.java
    title: Task lookup and creation for workflow runs
  - id: step-runs
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/finalizers/WorkflowStepRunsEffect.java
    title: Step runs of a pipeline run
  - id: workflow-tasks-finalizer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/workflows/service/WorkflowTasksFinalizer.java
    title: Workflow delete (tasks and their runs)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A workflow is a pipeline whose steps run functions of the project. It is written as Python code with a pipeline library, and executed on Argo Workflows.

- Kinds: `hera` (see [Hera](../runtimes/hera.md)) and `kfp` (see [KFP](../runtimes/kfp.md); deprecated: write new pipelines with `hera`).
- Workflows are versioned. The key of a version is `store://<project>/workflow/<kind>/<name>:<id>`.
- A run refers to a workflow as `<kind>://<project>/<name>:<id>` in `spec.workflow`, not by its store key.[^primer]
- How to write the pipeline code is covered in [Workflow Pipelines DSL](../sdk/workflow-pipelines-dsl.md).

# Spec

Both kinds take the pipeline code in `spec.source` (`lang: python`, `handler`, and the code in `base64` on one line, or a reference in `source`), plus an optional container `image` and `tag`. `spec.source` is required.[^hera-schema][^kfp-schema]

As for every versioned entity, the spec of a version never changes from outside: to change the code, create the workflow again with the same name. Core's own processing can update it: a completed build writes `spec.build` (see below).[^primer]

# Running a workflow

A workflow runs in two steps, each a run. Each run names the task kind in `spec.task` and the workflow version in `spec.workflow`; core finds or creates the task.[^primer][^workflow-runtime-base]

| Step | Task kind | Run kind |
| :--- | :--- | :--- |
| Build | `hera+build` | `hera+build:run` |
| Pipeline | `hera+pipeline` | `hera+pipeline:run` |
| Build | `kfp+build` | `kfp+build:run` |
| Pipeline | `kfp+pipeline` | `kfp+pipeline:run` |

1. **Build.** Create a run of the build run kind, then perform `BUILD` and `RUN` as its state allows (see [Run](run.md): some create calls perform them). The run executes the pipeline code. When it reaches `COMPLETED`, core stores the compiled Argo workflow spec in the workflow version itself, in `spec.build`, with a forced update. This is an exception to the rule that a spec never changes after create: `spec.build` is written by core only and is not part of the schema.[^hera-runtime][^kfp-runtime]
2. **Pipeline.** Create a run of the pipeline run kind for the same version, with the pipeline parameters in `spec.parameters`, then perform `BUILD` and `RUN`. A pipeline run on a version without `spec.build` fails.[^hera-pipeline-runner][^kfp-pipeline-runner][^run-schemas]

Build once per version; run the pipeline as often as needed. A new version needs its own build.

## Step runs

The steps of a pipeline run are runs of their own, related to the pipeline run by `STEP_OF`. They live by themselves once created: get them through the relationships of the pipeline run. Stopping or failing the pipeline run stops its running step runs and fails the ones not started yet; deleting it deletes them.[^step-runs]

# Delete

Deleting a workflow version deletes its tasks, and each task deletes its runs.[^workflow-tasks-finalizer]

# Examples

A `hera` workflow:

```yaml
kind: hera
name: etl-train-pipeline
project: my-project
metadata:
  description: "ETL and training pipeline"
spec:
  source:
    lang: python
    handler: pipeline
    base64: "<pipeline module, base64 encoded on one line>"
```

The build run for its version `<id>`:

```yaml
kind: hera+build:run
project: my-project
spec:
  task: hera+build
  workflow: hera://my-project/etl-train-pipeline:<id>
```

The pipeline run, once the build run is `COMPLETED`:

```yaml
kind: hera+pipeline:run
project: my-project
spec:
  task: hera+pipeline
  workflow: hera://my-project/etl-train-pipeline:<id>
  parameters:
    n_estimators: 200
```

[^primer]: Core MCP primer for agents
[^hera-schema]: Hera workflow spec schema
[^kfp-schema]: KFP workflow spec schema
[^hera-runtime]: Hera runtime (build result stored in the workflow)
[^hera-pipeline-runner]: Hera pipeline runner (requires a build)
[^kfp-runtime]: KFP runtime (build result stored in the workflow)
[^kfp-pipeline-runner]: KFP pipeline runner (requires a build)
[^run-schemas]: Run spec schemas
[^workflow-runtime-base]: Task lookup and creation for workflow runs
[^step-runs]: Step runs of a pipeline run
[^workflow-tasks-finalizer]: Workflow delete (tasks and their runs)
