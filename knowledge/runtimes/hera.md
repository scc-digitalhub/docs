---
type: runtime
title: Hera Runtime
description: Workflows of kind hera, Python pipelines compiled by a hera+build run into an Argo Workflow and executed by hera+pipeline runs; read it to write the workflow spec, run it, and check it when it fails.
tags: [reference, hera, workflow, pipeline, argo]
sources:
  - id: hera-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/HeraRuntime.java
    title: HeraRuntime
  - id: hera-workflow-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/specs/HeraWorkflowSpec.java
    title: HeraWorkflowSpec
  - id: hera-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/workflow/hera.json
    title: Workflow kind hera, JSON schema
  - id: hera-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/runners/HeraBuildRunner.java
    title: HeraBuildRunner
  - id: hera-pipeline-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/runners/HeraPipelineRunner.java
    title: HeraPipelineRunner
  - id: hera-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/resources/runtime-hera.yml
    title: Hera runtime configuration (wrapper image, credentials duration)
  - id: argo-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-argo/src/main/java/it/smartcommunitylabdhub/framework/argo/infrastructure/k8s/K8sArgoWorkflowFramework.java
    title: K8sArgoWorkflowFramework
  - id: step-runs
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/finalizers/WorkflowStepRunsEffect.java
    title: WorkflowStepRunsEffect (step runs of a workflow run)
  - id: step-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/WorkflowStepRunProcessor.java
    title: WorkflowStepRunProcessor (spec of step runs)
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: Run states and transitions
  - id: run-create
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: RunContextController (run create)
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

A workflow of kind `hera` holds a pipeline written in Python with [Hera](https://hera.readthedocs.io/) and the DigitalHub DSL, whose steps run functions of the project. A `hera+build` run compiles it into an Argo Workflow; `hera+pipeline` runs execute that Argo Workflow. How to write the pipeline is in [Workflow Pipelines DSL](../sdk/workflow-pipelines-dsl.md).

# Workflow spec

- `source` (required): the pipeline code.
  - `base64`: the Python file, base64 encoded on one line: code goes inline.[^mcp-primer]
  - `lang`: `python`.
  - `handler`: the name of the pipeline function in the code.
  - `source`: optional reference to the source (path or URI).
- `image`, `tag`: optional.

The compiled pipeline is not part of the schema: core stores it in the workflow version itself (see below).[^hera-workflow-spec]

# Task kinds and run kinds

| Task kind | Run kind | What RUN starts |
| :--- | :--- | :--- |
| `hera+build` | `hera+build:run` | a Kubernetes Job running the Hera wrapper image (`python wrapper.py`), which compiles the pipeline |
| `hera+pipeline` | `hera+pipeline:run` | an Argo Workflow, from the compiled pipeline |

The relations are declared by core: see [Choosing a Runtime](choosing-a-runtime.md) and the `# Schema` section below. Run specs name the workflow in `spec.workflow`, not `spec.function`.

## hera+build

The build job runs the wrapper image set in core's configuration (by default `ghcr.io/scc-digitalhub/digitalhub-sdk-wrapper-hera/wrapper-hera:latest`), with `PROJECT_NAME`, `RUN_ID` and `DHCORE_WORKFLOW_IMAGE` in its environment.[^hera-build-runner] When the run completes, core takes the compiled Argo Workflow from the run's `status.results.workflow` and writes its spec into the same workflow version, as `spec.build` (YAML, base64 encoded).[^hera-runtime]

## hera+pipeline

The pipeline run reads the compiled Argo Workflow from the workflow spec it was built with, so its `BUILD` must follow a completed `hera+build` run of the same version. Core passes the run's `parameters` to the Argo Workflow as its arguments, as strings.[^argo-framework] Core gives the Argo Workflow the access credentials of the user who performs `RUN`, valid for the duration configured for this runtime (by default, that of a refresh token).[^hera-runtime]

While the workflow runs and when it ends, `status.nodes` lists the nodes of the Argo Workflow and their state. The runs started by the steps declare a `step_of` relationship to the pipeline run. When such a run is built, core gives it the pipeline run's `resources` and `profile` when it has none, adds the pipeline run's `envs` and `secrets` to its own, and mounts the pipeline run's persistent volume claims as shared volumes.[^step-processor] Stopping the pipeline run, or its error, stops the step runs that are `RUNNING` and moves those still `READY` or `PENDING` to `ERROR`; deleting it deletes them.[^step-runs]

# Running a workflow

1. Create the workflow. To change the pipeline, create a new version with the same name, and build it again.
2. Create a run of kind `hera+build:run` whose `spec.task` is `hera+build` and `spec.workflow` the workflow as `hera://<project>/<name>:<id>` (not the store key). Core finds or creates the task: never create tasks.[^mcp-primer]
3. Perform `BUILD`, then `RUN`, as the state allows, and wait for `COMPLETED`.
4. Create a run of kind `hera+pipeline:run` whose `spec.task` is `hera+pipeline`, with the same `spec.workflow` and the pipeline's `parameters`. Perform `BUILD`, then `RUN`.

Actions of both run kinds:[^run-states]

- `BUILD`, from `CREATED`: merges the workflow, task and run specs into the run spec;
- `RUN`, from `CREATED` or `BUILT`: core starts the job or the Argo Workflow and the run moves to `READY`, then on its own through `PENDING` and `RUNNING` to `COMPLETED`;
- `STOP`, from `RUNNING`: the run moves to `STOP`, then `STOPPED`;
- `RESUME` is not offered: this runtime does not support it.

`READY`, `PENDING`, `RUNNING` and `STOP` are transient: core leaves them on its own, so wait and get the run again. The actions of a kind and the states they start from are served by `describe`. Read the run's state before each action: a run created through core's REST run-create endpoint (rather than MCP `create`) may already have been built and run.[^run-create]

# Examples

The workflow:

```yaml
kind: hera
name: score-filter-pipeline
metadata:
  description: Ingest and filter scores
spec:
  source:
    lang: python
    handler: pipeline
    base64: <pipeline.py, base64 encoded on one line>
```

Its build:

```yaml
kind: hera+build:run
spec:
  task: hera+build
  workflow: hera://my-project/score-filter-pipeline:<id>
```

A pipeline run, once the build is `COMPLETED`:

```yaml
kind: hera+pipeline:run
spec:
  task: hera+pipeline
  workflow: hera://my-project/score-filter-pipeline:<id>
  parameters:
    threshold: 0.75
```

# When a run fails

- Read `status.message` of the run, then its logs: each log names its container.[^mcp-primer]
- A `hera+build` run in `ERROR`: the compile failed in the wrapper job; its logs have the error. Check that `handler` names the pipeline function.
- A `hera+pipeline` run that moves to `ERROR` when `RUN` is performed: the workflow version it was built with may have no compiled pipeline. Complete a `hera+build` run of that version, then create a new pipeline run.
- A step that fails: `status.nodes` names the node; the step's own run, among the run's relationships, has the error and the logs.
- Parameters reach the Argo Workflow as strings.

See also [Workflow](../entities/workflow.md), [Run](../entities/run.md), [KFP Runtime](kfp.md) and [Troubleshooting](../management/troubleshooting.md).

[^mcp-primer]: Core primer for agents
[^hera-workflow-spec]: HeraWorkflowSpec
[^hera-build-runner]: HeraBuildRunner
[^hera-runtime]: HeraRuntime
[^argo-framework]: K8sArgoWorkflowFramework
[^step-runs]: WorkflowStepRunsEffect (step runs of a workflow run)
[^step-processor]: WorkflowStepRunProcessor (spec of step runs)
[^run-states]: Run states and transitions
[^run-create]: RunContextController (run create)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Workflow kind `hera`

Schema: `schemas/specs/workflow/hera.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.image` | string |  | Container image used for tasks |
| `spec.source` | object (SourceCode_HeraSourceCodeLanguages_) | **yes** | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.lang` | enum: `python` |  | Language used for source code; default `"python"` |
| `spec.source.source` | string |  | Reference to source (path or URI) |
| `spec.tag` | string |  |  |

### Run kind `hera+build:run`

Schema: `schemas/specs/run/hera+build:run.json`. Its task kind is `hera+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |
| `spec.workflow` | string | **yes** | Static reference to workflow; minLength 1 |

### Run kind `hera+pipeline:run`

Schema: `schemas/specs/run/hera+pipeline:run.json`. Its task kind is `hera+pipeline`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |
| `spec.workflow` | string | **yes** | Static reference to workflow; minLength 1 |

<!-- END GENERATED: spec-reference -->
