---
type: runtime
title: Choosing a Runtime
description: How to pick the runtime for a goal, and the matrix of every function and workflow kind with its task kinds and run kinds; read it before creating a function or workflow, or to find the run kind of a task.
tags: [overview, runtime, function, workflow, task, run]
sources:
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: function-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function
    title: Function kinds, JSON schemas
  - id: task-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/task
    title: Task kinds, JSON schemas
  - id: model-serve-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/resources/runtime-modelserve.yml
    title: Model serving runtimes configuration (images)
  - id: guardrail-mode
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/model/ProcessingMode.java
    title: Guardrail processing modes
  - id: hydra-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/hydra/HydraRuntime.java
    title: HydraRuntime
  - id: hydra-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/hydra/specs/HydraFunctionSpec.java
    title: HydraFunctionSpec
  - id: ray-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-ray/src/main/java/it/smartcommunitylabdhub/runtime/ray/RayRuntime.java
    title: RayRuntime
  - id: servicegraph-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-servicegraph/src/main/java/it/smartcommunitylabdhub/runtime/servicegraph/runners/ServicegraphServeRunner.java
    title: ServicegraphServeRunner
  - id: servicegraph-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/servicegraph.json
    title: Function kind servicegraph, JSON schema
  - id: tvm-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/specs/TvmFunctionSpec.java
    title: TvmFunctionSpec
  - id: tvm-model-references
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/TvmModelReferences.java
    title: TvmModelReferences (tvm-ir and tvm-so models)
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

A runtime turns functions and workflows of its kinds into runs: it declares the executable kind (a function or workflow kind), its task kinds and its run kinds, builds the run spec and the Kubernetes resources of each run, and reads back their status.[^runtimes-design] Kinds are related by declaration, never by their names: the matrix below lists the declared relations, and `describe` serves them from a running core (`children` of a function or workflow kind, `of` of a run kind).[^mcp-primer]

# Picking a runtime

- **Python code**: a batch job, an HTTP service or an image with its dependencies: [`python`](python.md).
- **An existing container image**: a job, a service, a deployment without a service, or an image build: [`container`](container.md).
- **A dbt SQL transformation over data items**: [`dbt`](dbt.md).
- **A pipeline of several steps that run functions**: [`hera`](hera.md) (Hera); [`kfp`](kfp.md) (Kubeflow Pipelines) is deprecated. Both are workflow kinds, compiled into and executed as Argo Workflows.
- **Serving a model**: [`sklearnserve`](sklearnserve.md) (scikit-learn), [`mlflowserve`](mlflowserve.md) (MLflow), [`huggingfaceserve`](huggingfaceserve.md) (Hugging Face; deprecated and scheduled for removal: serve Hugging Face models with [`vllmserve`](vllmserve.md)).[^model-serve-config]
- **Serving a model with vLLM**: [`vllmserve`](vllmserve.md), with the kinds `vllmserve-text` (text generation), `vllmserve-speech` (speech) and `vllmserve-pooling` (pooling models, such as embeddings). The [`kubeai`](kubeai.md) kinds are deprecated.
- **Custom Python inference behind the Open Inference Protocol (v2)**: [`openinference`](openinference.md).
- **A guardrail: Python code that processes the requests or the responses of a service** (pre-, post- or wrap-processing): [`guardrail`](guardrail.md).
- **Federated learning**: [`flower`](flower.md), with a server, clients and an app.

## Runtimes with no page yet

Core also ships these kinds, which have no page in this knowledge base yet:

- **`hydra`**: Python functions with a [Hydra](https://hydra.cc/) configuration in `spec.config`; task kinds `hydra+build`, `hydra+job` and `hydra+subtask`.[^hydra-function-spec]
- **`ray`**: a Ray Python program run as a RayJob on Kubernetes (`ray+job`), with `ray+build` to build a custom Ray image.[^ray-runtime]
- **`servicegraph`**: a service graph defined in YAML (`spec.source`, `lang: yaml`), served by the `digitalhub-servicegraph` image as a Kubernetes Deployment and Service (`servicegraph+serve`).[^servicegraph-runner]
- **`tvm`**: an ONNX or TFLite model (`spec.model`) converted to a Relax IR model of kind `tvm-ir` (`tvm+build`), compiled into a model of kind `tvm-so` (`tvm+compile`), and served (`tvm+serve`).[^tvm-function-spec]

Until they have a page, read their kinds with `describe` and their fields in the JSON schemas of core (`schemas/specs/function/<kind>.json`, `schemas/specs/run/<run kind>.json`).

# Running any runtime

Create a run whose `kind` is a run kind from the matrix, whose `spec.task` is its task kind, and whose `spec.function` (or `spec.workflow`) is `<kind>://<project>/<name>:<id>`. Core finds or creates the task: never create tasks. Then perform the actions the run's state allows, such as `BUILD`, then `RUN`.[^mcp-primer] Each runtime page lists the actions of its run kinds; see also [Run](../entities/run.md).

[^runtimes-design]: Runtimes design
[^mcp-primer]: Core primer for agents
[^model-serve-config]: Model serving runtimes configuration (images)
[^hydra-function-spec]: HydraFunctionSpec
[^ray-runtime]: RayRuntime
[^servicegraph-runner]: ServicegraphServeRunner
[^tvm-function-spec]: TvmFunctionSpec

<!-- BEGIN GENERATED: runtime-matrix -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

| Runtime page | Entity | Kind | Task kinds | Run kinds |
| :--- | :--- | :--- | :--- | :--- |
| [python](python.md) | function | `python` | `python+build`, `python+job`, `python+serve` | `python+build:run`, `python+job:run`, `python+serve:run` |
| [container](container.md) | function | `container` | `container+build`, `container+deploy`, `container+job`, `container+serve` | `container+build:run`, `container+deploy:run`, `container+job:run`, `container+serve:run` |
| [dbt](dbt.md) | function | `dbt` | `dbt+transform` | `dbt+transform:run` |
| [hera](hera.md) | workflow | `hera` | `hera+build`, `hera+pipeline` | `hera+build:run`, `hera+pipeline:run` |
| [kfp](kfp.md) | workflow | `kfp` | `kfp+build`, `kfp+pipeline` | `kfp+build:run`, `kfp+pipeline:run` |
| [sklearnserve](sklearnserve.md) | function | `sklearnserve` | `sklearnserve+serve` | `sklearnserve+serve:run` |
| [mlflowserve](mlflowserve.md) | function | `mlflowserve` | `mlflowserve+build`, `mlflowserve+serve` | `mlflowserve+build:run`, `mlflowserve+serve:run` |
| [huggingfaceserve](huggingfaceserve.md) | function | `huggingfaceserve` | `huggingfaceserve+serve` | `huggingfaceserve+serve:run` |
| [vllmserve](vllmserve.md) | function | `vllmserve-text` | `vllmserve-text+serve` | `vllmserve-text+serve:run` |
| [vllmserve](vllmserve.md) | function | `vllmserve-speech` | `vllmserve-speech+serve` | `vllmserve-speech+serve:run` |
| [vllmserve](vllmserve.md) | function | `vllmserve-pooling` | `vllmserve-pooling+serve` | `vllmserve-pooling+serve:run` |
| [kubeai](kubeai.md) | function | `kubeai-text` | `kubeai-text+serve` | `kubeai-text+serve:run` |
| [kubeai](kubeai.md) | function | `kubeai-speech` | `kubeai-speech+serve` | `kubeai-speech+serve:run` |
| [openinference](openinference.md) | function | `openinference` | `openinference+build`, `openinference+serve` | `openinference+build:run`, `openinference+serve:run` |
| [guardrail](guardrail.md) | function | `guardrail` | `guardrail+build`, `guardrail+serve` | `guardrail+build:run`, `guardrail+serve:run` |
| [flower](flower.md) | function | `flower-app` | `flower-app+train` | `flower-app+train:run` |
| [flower](flower.md) | function | `flower-server` | `flower-server+build`, `flower-server+deploy` | `flower-server+build:run`, `flower-server+deploy:run` |
| [flower](flower.md) | function | `flower-client` | `flower-client+build`, `flower-client+deploy` | `flower-client+build:run`, `flower-client+deploy:run` |

<!-- END GENERATED: runtime-matrix -->
