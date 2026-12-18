---
type: entity
title: Function Entity
description: Functions, the versioned executables of a runtime kind - the function kinds and their task kinds, where code and models go in the spec, versions, how a function is executed through runs, and what deleting it removes.
tags: [reference, function, runtimes, versions]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: function-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function
    title: Function spec schemas
  - id: task-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/task
    title: Task spec schemas
  - id: function-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-function/src/main/java/it/smartcommunitylabdhub/functions/lifecycle/FunctionFsmFactoryBuilder.java
    title: Function states
  - id: function-tasks-finalizer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/functions/service/FunctionTasksFinalizer.java
    title: Function delete (tasks and their runs)
  - id: source-code
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/models/objects/SourceCode.java
    title: Source code fields
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

A function is something to execute, described for one runtime: code, a container image, or a model to serve. Its kind is the runtime kind (`python`, `container`, `vllmserve-text`, …). A function is never executed directly: runs execute it (see [Running a function](#running-a-function)).[^primer]

- Functions are versioned. The key of a version is `store://<project>/function/<kind>/<name>:<id>`.
- A run refers to a function as `<kind>://<project>/<name>:<id>` in `spec.function`, not by its store key.[^primer]

# Kinds

Each function kind belongs to a runtime. Each task kind declares the function kind it belongs to: one task kind per thing the runtime can do with the function. The run kinds follow from the task kinds by declaration; `describe` gives them, and [Choosing a Runtime](../runtimes/choosing-a-runtime.md) lists them all.[^runtimes-design]

| Function kind | Task kinds | Runtime page |
| :--- | :--- | :--- |
| `python` | `python+build`, `python+job`, `python+serve` | [Python](../runtimes/python.md) |
| `container` | `container+build`, `container+job`, `container+serve`, `container+deploy` | [Container](../runtimes/container.md) |
| `dbt` | `dbt+transform` | [dbt](../runtimes/dbt.md) |
| `flower-app`, `flower-server`, `flower-client` | `flower-app+train`; `flower-server+build`, `flower-server+deploy`; `flower-client+build`, `flower-client+deploy` | [Flower](../runtimes/flower.md) |
| `guardrail` | `guardrail+build`, `guardrail+serve` | [Guardrail](../runtimes/guardrail.md) |
| `openinference` | `openinference+build`, `openinference+serve` | [OpenInference](../runtimes/openinference.md) |
| `sklearnserve` | `sklearnserve+serve` | [sklearn Serve](../runtimes/sklearnserve.md) |
| `mlflowserve` | `mlflowserve+build`, `mlflowserve+serve` | [MLflow Serve](../runtimes/mlflowserve.md) |
| `huggingfaceserve` | `huggingfaceserve+serve` | [HuggingFace Serve](../runtimes/huggingfaceserve.md) (deprecated) |
| `vllmserve-text`, `vllmserve-speech`, `vllmserve-pooling` | `vllmserve-text+serve`, `vllmserve-speech+serve`, `vllmserve-pooling+serve` | [vLLM Serve](../runtimes/vllmserve.md) |
| `kubeai-text`, `kubeai-speech` | `kubeai-text+serve`, `kubeai-speech+serve` | [KubeAI](../runtimes/kubeai.md) (deprecated) |
| `hydra` | `hydra+build`, `hydra+job`, `hydra+subtask` | no page yet |
| `ray` | `ray+build`, `ray+job` | no page yet |
| `servicegraph` | `servicegraph+serve` | no page yet |
| `tvm` | `tvm+build`, `tvm+compile`, `tvm+serve` | no page yet |

The spec of each kind is in the `# Schema` section of its runtime page, and `describe` gives it for every kind.[^function-schemas][^task-schemas]

# Code in the spec

Kinds that run code take it in `spec.source`:[^primer][^source-code]

- `base64`: the code, base64 encoded on one line;
- `lang` and `handler`: the language and the function to call (some kinds add `init_function`);
- `source`: a reference to the code (a path or URI) instead of inline code.

The kinds with `spec.source` are `python`, `container`, `dbt`, `guardrail`, `hydra`, `openinference`, `ray` and `servicegraph`; it is required for all of them except `container`. The `flower-app` kind takes `fab_source` instead.[^function-schemas] Which references `source` accepts depends on the runtime: see its page.

# Models in the spec

Serving kinds name the model to load by its key, or by a path where the kind accepts one:[^function-schemas]

- `sklearnserve`, `mlflowserve` and `huggingfaceserve`: `spec.path`;
- `vllmserve-*` and `kubeai-*`: `spec.url`;
- `tvm`: `spec.model`.

[Model](model.md) says which model kinds each one takes.

# Versions

The spec of a version never changes from outside. To change the code or any other spec field, create the function again with the same name: core creates a new version, which becomes the latest.[^primer] Runs keep the version they were created for. Core's own processing can update it: a completed build writes the built image into `spec.image` (see the runtime pages), and a completed `tvm+build` run writes `spec.ir_model` of a `tvm` function (see [Model](model.md)).

A function is `CREATED`, `READY` or `ERROR`, and passes through `DELETING` when deleted. No state change is offered to callers as an action.[^function-fsm]

# Running a function

Create a run whose spec names a task kind of the function in `spec.task` and the function version in `spec.function`; core finds or creates the task. Then perform the actions the run's state allows, for example `BUILD`, then `RUN`. [Run](run.md) has the steps and an example.[^primer]

# Delete

Deleting a function version deletes its tasks, and each task deletes its runs.[^function-tasks-finalizer]

# Examples

A `python` function with inline code:

```yaml
kind: python
name: prepare-data
project: my-project
metadata:
  description: "Clean the raw sales data"
spec:
  python_version: PYTHON3_10
  source:
    lang: python
    handler: main
    base64: "<code of the module, base64 encoded on one line>"
```

[^primer]: Core MCP primer for agents
[^runtimes-design]: Runtimes design
[^function-schemas]: Function spec schemas
[^task-schemas]: Task spec schemas
[^function-fsm]: Function states
[^function-tasks-finalizer]: Function delete (tasks and their runs)
[^source-code]: Source code fields
