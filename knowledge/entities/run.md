---
type: entity
title: Run Entity
description: Runs, the executions of a function or workflow - how to create and start one, the run states and the actions that move them, stopping and deleting, and reading a run's status, logs, metrics and relationships.
tags: [reference, how-to, run, states, logs, metrics]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (State and the FSM, Runs and runnables, Delete and finalize)
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: run-state
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/lifecycle/RunState.java
    title: Run states
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states
    title: Run lifecycle transitions (BaseRunState and one class per state)
  - id: run-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/RunFsmFactory.java
    title: Default run lifecycle
  - id: run-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/service/RunEntityServiceImpl.java
    title: Run create and update rules
  - id: run-context-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: Run create in the project API (BUILD and RUN on create)
  - id: run-base-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/specs/RunBaseSpec.java
    title: Run base spec (local_execution defaults to false)
  - id: run-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/run/python+job:run.json
    title: Run spec schema (python+job:run)
  - id: log-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sLogProcessor.java
    title: Run logs per container
  - id: service-status
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/model/K8sServiceStatus.java
    title: Service status of serving runs
  - id: metrics
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/metrics.md
    title: Entity metrics
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A run is one execution of a task: a job, a build, a service, a pipeline. Runs are not versioned. Their key is `store://<project>/run/<kind>/<name>:<id>`; core gives a run a generated name when it has none.[^run-service] Once created, a run lives by itself: it is an object of its project.[^core-design]

# Creating and starting a run

1. **Find the kinds.** The run kinds of a function or workflow kind are the children of that kind in `describe`; `describe` of the run kind gives its task kind (`of`) and its actions with the states they start from. For example the run kind `python+job:run` belongs to the task kind `python+job` of the function kind `python`. [Choosing a Runtime](../runtimes/choosing-a-runtime.md) lists every run kind with its task kind.[^primer]
2. **Create the run.** Its spec names the task kind in `spec.task` and the version to execute in `spec.function` (or `spec.workflow`) as `<kind>://<project>/<name>:<id>`, not the store key. Add the fields of the run kind: inputs, parameters, resources, secrets.[^run-schema] Core finds or creates the task: never create tasks ([Task](task.md)).[^primer]
3. **Perform the actions** the state allows: `BUILD`, then `RUN`. `BUILD` builds the run spec from the function, the task and the run; `RUN` starts the execution.[^primer][^run-states] Read the run's state before each action. A run created through core's REST run-create endpoint (`POST /api/v1/-/<project>/runs`) has already been built and run by core, unless `spec.local_execution` is `true` (it defaults to `false`); core's MCP `create` leaves the run `CREATED`.[^run-context-controller][^run-base-spec]
4. **Wait.** While the state is transient the run proceeds on its own: get it again, waiting a few seconds before the first check and longer between later ones, until the state is not transient.[^primer]

The spec of a run can change only while the run is `CREATED`; after that it is sealed.[^run-service]

# States and actions

Actions move a run; its status is never edited. These are the states of the run lifecycle and how a run leaves each one. The actions a run kind offers, and from which states, are what `describe` lists for it.[^run-state][^run-states][^run-fsm]

| State | Transient | Leaves it |
| :--- | :---: | :--- |
| `CREATED` | no | `BUILD` → `BUILT`; `RUN` → `READY` |
| `BUILT` | no | `RUN` → `READY` |
| `READY` | yes | core: → `PENDING` or `RUNNING` |
| `PENDING` | yes | core: → `RUNNING` or `COMPLETED` |
| `RUNNING` | yes | core: → `COMPLETED`; `STOP` → `STOP` |
| `STOP` | yes | core: → `STOPPED` |
| `STOPPED` | no | `RESUME` → `RESUME`, only for run kinds that support resume |
| `RESUME` | yes | core: → `RUNNING` |
| `COMPLETED` | no | delete only |
| `ERROR` | no | delete only |
| `DELETING` | yes | core: → `DELETED`, or `ERROR` |

- Callers can perform `BUILD`, `RUN`, `STOP` and `RESUME`; `DELETE` goes through the delete operation, and `ERROR` is set by core, which can move a run to `ERROR` from any state except `COMPLETED`, `ERROR` and `DELETED`.[^runtimes-design][^run-states]
- Runs that execute a job or a build end in `COMPLETED`. Runs that serve stay in `RUNNING` until stopped; their address is in `status.service` (`url`, `urls`, ports).[^service-status]
- When a run reaches `COMPLETED` or `ERROR`, core removes its Kubernetes resources. The run, its logs and its metrics stay.[^core-design][^run-states]
- `ERROR` is final: read `status.message` and the logs, fix the cause, and create a new run.

# Logs

Get the run's logs: there is one log per container of the run, and each names its container in `extensions` (`container`, with `pod` and `namespace`).[^log-processor] The init container prepares the run; the logs of the code are in the other containers. Empty Python logs usually mean buffered output: set `PYTHONUNBUFFERED=1` in `spec.envs`.[^primer]

# Metrics and relationships

- **Metrics**: named series of values (`loss/train`, `accuracy`), logged by the code of the run or written through core. Getting the run's metrics returns every series merged with the metrics in `status.metrics`. CPU and memory of a run are resource metrics, a different thing.[^metrics]
- **Relationships**: get the run's relationships to see what it consumed and produced (dataitems, models, artifacts), and the step runs of a pipeline run.[^primer]

# Stop and delete

- Perform `STOP` on a `RUNNING` run to stop it: it goes through `STOP` to `STOPPED`.[^run-states]
- Deleting a run moves it to `DELETING`: core removes its Kubernetes resources, logs and metrics, and the run is removed once nothing is left.[^core-design]

# Examples

A run of the `python` function `prepare-data`, version `<id>`:

```yaml
kind: python+job:run
project: my-project
spec:
  task: python+job
  function: python://my-project/prepare-data:<id>
  inputs:
    raw_data: store://my-project/dataitem/table/sales:<dataitem-id>
  parameters:
    max_depth: 6
  envs:
    - name: PYTHONUNBUFFERED
      value: "1"
  secrets:
    - EXTERNAL_API_TOKEN
  resources:
    cpu: "2"
    mem: 4Gi
```

Then perform `BUILD`, and `RUN` once the run is `BUILT`, unless the create call already did (see [Creating and starting a run](#creating-and-starting-a-run)).

[^primer]: Core MCP primer for agents
[^core-design]: Core design (State and the FSM, Runs and runnables, Delete and finalize)
[^runtimes-design]: Runtimes design
[^run-state]: Run states
[^run-states]: Run lifecycle transitions
[^run-fsm]: Default run lifecycle
[^run-service]: Run create and update rules
[^run-schema]: Run spec schema (python+job:run)
[^run-context-controller]: Run create in the project API (BUILD and RUN on create)
[^run-base-spec]: Run base spec (local_execution defaults to false)
[^log-processor]: Run logs per container
[^service-status]: Service status of serving runs
[^metrics]: Entity metrics
