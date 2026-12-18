---
type: runtime
title: DBT Runtime
description: Functions of kind dbt, which run a dbt SQL transformation over data items as a Kubernetes job (dbt+transform); read it to write the function spec, create its runs, and check them when they fail.
tags: [reference, dbt, sql, transform, dataitem]
sources:
  - id: dbt-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-dbt/src/main/java/it/smartcommunitylabdhub/runtime/dbt/DbtRuntime.java
    title: DbtRuntime
  - id: dbt-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-dbt/src/main/java/it/smartcommunitylabdhub/runtime/dbt/specs/DbtFunctionSpec.java
    title: DbtFunctionSpec
  - id: dbt-run-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-dbt/src/main/java/it/smartcommunitylabdhub/runtime/dbt/specs/DbtRunSpec.java
    title: DbtRunSpec
  - id: dbt-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-dbt/src/main/java/it/smartcommunitylabdhub/runtime/dbt/runners/DbtTransformRunner.java
    title: DbtTransformRunner
  - id: dbt-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-dbt/src/main/resources/runtime-dbt.yml
    title: DBT runtime configuration (wrapper image)
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: Run states and transitions
  - id: run-create
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: RunContextController (run create)
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

A function of kind `dbt` holds a [dbt](https://www.getdbt.com/) transformation. A run passes it data items as inputs; a job running the DBT wrapper image executes the transformation.

# Function spec

- `source` (required): the transformation.
  - `base64`: the code, base64 encoded on one line: code goes inline.[^mcp-primer]
  - `lang`: `sql` or `python`.
  - `handler`, `source`: as for any source code.

There is no image in the spec: the wrapper image is core's configuration, by default `ghcr.io/scc-digitalhub/digitalhub-sdk-wrapper-dbt/wrapper-dbt:latest`.[^dbt-config]

The spec never changes from outside: update leaves it as is, and a new transformation is a new version, created with the same name.

# Task kind and run kind

| Task kind | Run kind | What RUN starts |
| :--- | :--- | :--- |
| `dbt+transform` | `dbt+transform:run` | a Kubernetes Job running the wrapper image (`python wrapper.py`), which completes when the transformation ends |

The relations are declared by core: see [Choosing a Runtime](choosing-a-runtime.md) and the `# Schema` section below.

Run fields:[^dbt-run-spec]

- `inputs`: a map of names to the store keys of the data items to transform;
- `outputs`: a map of names to the outputs to produce;
- `parameters`: plain values;
- `envs`, `secrets`, `resources`, `volumes`, `profile`: the job's environment, the project secrets it gets as environment variables, its resources, volumes and template.

The job has `PROJECT_NAME` and `RUN_ID` in its environment, with the run's `envs` and secrets.[^dbt-runner] How the wrapper reads the run, resolves the inputs in the SQL and writes the outputs is the wrapper's behavior, not core's: core only starts it.

# Running a transformation

1. Create the function. To change the SQL, create a new version with the same name.
2. Create a run of kind `dbt+transform:run` whose `spec.task` is `dbt+transform` and `spec.function` the function as `dbt://<project>/<name>:<id>` (not the store key). Core finds or creates the task: never create tasks.[^mcp-primer]
3. Perform the actions the run's state allows:[^run-states]
   - `BUILD`, from `CREATED`: merges the function, task and run specs into the run spec;
   - `RUN`, from `CREATED` or `BUILT`: core starts the job and the run moves to `READY`, then on its own through `PENDING` and `RUNNING` to `COMPLETED`;
   - `STOP`, from `RUNNING`: the run moves to `STOP`, then `STOPPED`;
   - `RESUME` is not offered: this runtime does not support it.

`READY`, `PENDING`, `RUNNING` and `STOP` are transient: core leaves them on its own, so wait and get the run again. The actions of a kind and the states they start from are served by `describe`. Read the run's state before each action: a run created through core's REST run-create endpoint (rather than MCP `create`) may already have been built and run.[^run-create]

After the run, its relationships list what it produced.[^mcp-primer]

# Examples

The function:

```yaml
kind: dbt
name: customer-spend-summary
metadata:
  description: Aggregate completed order spend per customer
spec:
  source:
    lang: sql
    base64: <transform.sql, base64 encoded on one line>
```

A run over a data item of kind `table`:

```yaml
kind: dbt+transform:run
spec:
  task: dbt+transform
  function: dbt://my-project/customer-spend-summary:<id>
  inputs:
    raw_orders: store://my-project/dataitem/table/raw-orders:<id>
```

# When a run fails

- Read `status.message` of the run, then its logs: each log names its container. The init container prepares the run; the wrapper's own errors are in the main container.[^mcp-primer]
- Inputs are store keys of existing data items (`store://<project>/dataitem/<kind>/<name>:<id>`), not names.
- Secrets: name project secrets in `spec.secrets`, never write values in `envs`. Platform settings and credentials (S3, database) are already in the environment of every run.

See also [Run](../entities/run.md), [Data Item](../entities/dataitem.md) and [Troubleshooting](../management/troubleshooting.md).

[^mcp-primer]: Core primer for agents
[^dbt-config]: DBT runtime configuration (wrapper image)
[^dbt-run-spec]: DbtRunSpec
[^dbt-runner]: DbtTransformRunner
[^run-states]: Run states and transitions
[^run-create]: RunContextController (run create)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `dbt`

Schema: `schemas/specs/function/dbt.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.source` | object (SourceCode_DbtSourceCodeLanguages_) | **yes** | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.lang` | enum: `sql`, `python` |  | Language used for source code |
| `spec.source.source` | string |  | Reference to source (path or URI) |

### Run kind `dbt+transform:run`

Schema: `schemas/specs/run/dbt+transform:run.json`. Its task kind is `dbt+transform`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.inputs` | map<string, string> |  | Input elements |
| `spec.local_execution` | boolean |  |  |
| `spec.outputs` | map<string, string> |  | Output elements |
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

<!-- END GENERATED: spec-reference -->
