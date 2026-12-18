---
type: runtime
title: OpenInference Runtime
description: Serve custom Python inference code over the Open Inference Protocol v2, REST and gRPC, with declared input and output tensors (function kind openinference); read it to write the function spec, run it, find its URLs and fix a failed run.
tags: [reference, serving, python, open-inference-v2]
sources:
  - id: oi-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/specs/OpeninferenceFunctionSpec.java
    title: OpeninferenceFunctionSpec
  - id: oi-tensor-model
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/model/TensorModel.java
    title: TensorModel
  - id: oi-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/OpeninferenceRuntime.java
    title: OpeninferenceRuntime
  - id: oi-serve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/runners/OpeninferenceServeRunner.java
    title: OpeninferenceServeRunner
  - id: oi-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/runners/OpeninferenceBuildRunner.java
    title: OpeninferenceBuildRunner
  - id: oi-context-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/openinference/runners/OpeninferenceContextBuilder.java
    title: OpeninferenceContextBuilder
  - id: oi-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-openinference/docker/openinference-handler.py
    title: OpenInference handler template
  - id: python-base-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseRunner.java
    title: PythonBaseRunner
  - id: python-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python.yml
    title: Python runtimes configuration
  - id: service-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sServiceProcessor.java
    title: K8sServiceProcessor
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: BaseRunState
  - id: run-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/RunFsmFactory.java
    title: RunFsmFactory
  - id: schema-function
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/openinference.json
    title: Function schema openinference
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: MCP primer
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
---

# Overview

The `openinference` function kind serves Python code as an Open Inference Protocol v2 model: REST on port 8080 and gRPC on port 9000. Core runs the code in the DigitalHub serverless Python processor, with an `openinference` trigger that publishes the model name, the input and output tensors declared in the function spec, and the run id as the model version.[^oi-context-builder] [^oi-serve-runner]

- Function kind: `openinference`.
- Task kinds: `openinference+serve` (serve the code) and `openinference+build` (build an image with its dependencies).
- Run kinds: `openinference+serve:run` and `openinference+build:run`.

These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md). To serve a model file without code, see the [Scikit-learn](sklearnserve.md), [MLflow](mlflowserve.md) and [Hugging Face](huggingfaceserve.md) serve runtimes.

# Function spec

The function spec fields:[^oi-function-spec]

| Field | Use |
| :--- | :--- |
| `python_version` | Required. `PYTHON3_10` to `PYTHON3_14`. |
| `source` | Required. The code: `base64` (the source base64 encoded on one line) or `source` (a path or URI), with `lang: python`, `handler` (the function called for each request) and optionally `init_function`. |
| `model_name` | Required. The model name in the inference URLs. |
| `inputs` | Required, at least one. Input tensors: `name`, `datatype`, `shape` (a non-empty list of integers). |
| `outputs` | Output tensors, same fields. The serve runner reads this list without a default: always set it. |
| `requirements` | Python packages, as lines of a `requirements.txt`. |
| `image`, `base_image` | Optional images; see below. |

Tensor `datatype` is one of `BOOL`, `FP16`, `FP32`, `FP64`, `INT8`, `UINT8`, `INT16`, `UINT16`, `INT32`, `UINT32`, `INT64`, `UINT64`, `BYTES`.[^oi-tensor-model]

The code core injects around the handler loads the project and the run, calls `init_function` (if set) with the run's `init_parameters`, then, for each request, calls `handler` with an argument named `request`: an object with `id`, `parameters`, `inputs` (each with `name`, `datatype`, `shape`, `data`, `parameters`) and `outputs`, read from the request body.[^oi-handler] How to write the handler with the SDK belongs to the SDK pages.

Images: core uses `image` as is when set; otherwise `base_image` when set, with the serverless processor added as a layer; otherwise the image configured for `python_version`.[^python-base-runner] With the default configuration this runtime has images for `PYTHON3_10` to `PYTHON3_13` only: for `PYTHON3_14`, set `image` or `base_image`.[^python-config] When the container starts, core has `requirements` installed (enabled in the default configuration), plus the DigitalHub runtime packages when the image is not one of the configured ones.[^python-base-runner] [^python-config]

# Run it

1. Create a function of kind `openinference` with the spec above.
2. Optional: build an image. Create a run of kind `openinference+build:run` whose `spec.task` is `openinference+build` and whose `spec.function` is `openinference://<project>/<name>:<id>`, then perform `BUILD` and `RUN`. The build starts from `base_image`, or the image configured for `python_version`, adds `requirements` and the run's `instructions` (Dockerfile `RUN` lines), and names the image `<project>-<function>`, or after the repository of `image` when one is set. When the build run is `COMPLETED`, core writes the built image into the function's `spec.image`.[^oi-build-runner] [^oi-runtime]
3. Create a run of kind `openinference+serve:run` whose `spec.task` is `openinference+serve` and whose `spec.function` is `openinference://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
4. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again.
5. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of this kind are not resumed: create a new run.[^run-states] [^run-fsm]

The serve run spec takes `init_parameters`, and the serve fields of the task: `replicas`, `service_type` (default `ClusterIP`), `service_name`, `resources`, `envs`, `secrets`, `volumes` and `profile`. Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret; core also sets `PROJECT_NAME` and `RUN_ID`.[^python-base-runner]

# Reach the service

When the serve run is `RUNNING`, core writes in its status:[^service-processor] [^oi-runtime]

- `status.service`: the Kubernetes service, with `name`, `namespace`, `type`, `url`, `urls` (ports 8080 and 9000, and `<url>/v2`) and `aliases`. For `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:8080`: a cluster address, without scheme. `aliases` lists `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function.[^oi-serve-runner]
- `status.inference_v2`: `baseUrl`, `model`, `inferenceUrl` (`<url>/v2/models/<model_name>/infer`), `modelMetadataUrl`, `modelReadinessUrl`, `readinessUrl` (`<url>/v2/health/ready`) and `livenessUrl` (`<url>/v2/health/live`).

Other runs in the cluster call these addresses with `http://`, and gRPC on port 9000. From outside the cluster, use a `NodePort` or `LoadBalancer` service type, or a client that forwards a local port to the service (for the CLI, see [Storage and Services](../cli/storage-and-services.md)).

# Examples

A function with one input and one output tensor:

```yaml
kind: openinference
name: iris-classifier
project: my-project
spec:
  python_version: PYTHON3_12
  model_name: iris
  source:
    lang: python
    handler: serve
    init_function: init
    base64: <the source, base64 encoded on one line>
  requirements:
    - scikit-learn==1.5.2
  inputs:
    - name: features
      datatype: FP32
      shape: [1, 4]
  outputs:
    - name: label
      datatype: INT64
      shape: [1]
```

A serve run passing a parameter to `init`:

```yaml
kind: openinference+serve:run
project: my-project
spec:
  task: openinference+serve
  function: openinference://my-project/iris-classifier:<function-id>
  init_parameters:
    model_key: store://my-project/model/sklearn/iris:<model-id>
  resources:
    cpu: "1"
    mem: 1Gi
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Then get the run's logs: each log names its container. The init container prepares the run, it is not the code: errors in `init_function` or `handler` are in the main container's log.[^mcp-primer] Empty Python logs usually mean buffered output: set `PYTHONUNBUFFERED=1` in `spec.envs`.

| Symptom | Check |
| :--- | :--- |
| `No suitable image configuration found` | No image for `python_version`: set `image` or `base_image`. |
| The run fails at `RUN` with no clear message | `outputs` is missing, or a tensor has no `shape`. |

[^oi-function-spec]: OpeninferenceFunctionSpec
[^oi-tensor-model]: TensorModel
[^oi-runtime]: OpeninferenceRuntime
[^oi-serve-runner]: OpeninferenceServeRunner
[^oi-build-runner]: OpeninferenceBuildRunner
[^oi-context-builder]: OpeninferenceContextBuilder
[^oi-handler]: OpenInference handler template
[^python-base-runner]: PythonBaseRunner
[^python-config]: Python runtimes configuration
[^run-states]: BaseRunState
[^run-fsm]: RunFsmFactory
[^core-design]: Core design
[^mcp-primer]: MCP primer

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `openinference`

Schema: `schemas/specs/function/openinference.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  | Image used as base for building tasks |
| `spec.image` | string |  | Container image used for tasks |
| `spec.inputs` | array<object (TensorModel)> | **yes** | Open Inference v2 protocol input tensor definition |
| `spec.model_name` | string | **yes** |  |
| `spec.outputs` | array<object (TensorModel)> |  | Open Inference v2 protocol output tensor definition |
| `spec.python_version` | enum: `PYTHON3_10`, `PYTHON3_11`, `PYTHON3_12`, `PYTHON3_13`, `PYTHON3_14` | **yes** | Major version of language |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |
| `spec.source` | object (PythonSourceCode) | **yes** | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.init_function` | string |  | Name of the initializing function (optional) |
| `spec.source.lang` | enum: `python` |  | Language used for source code; default `"python"` |
| `spec.source.source` | string |  | Reference to source (path or URI) |

### Run kind `openinference+build:run`

Schema: `schemas/specs/run/openinference+build:run.json`. Its task kind is `openinference+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.init_parameters` | map<string, serializable> |  |  |
| `spec.instructions` | array<string> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `openinference+serve:run`

Schema: `schemas/specs/run/openinference+serve:run.json`. Its task kind is `openinference+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.init_parameters` | map<string, serializable> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.replicas` | integer |  | Number of replicas for the current task |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.service_name` | string |  | Name of the service exposed |
| `spec.service_type` | enum: `ExternalName`, `ClusterIP`, `NodePort`, `LoadBalancer` |  | Select the type used for service definition; default `"ClusterIP"` |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

<!-- END GENERATED: spec-reference -->
