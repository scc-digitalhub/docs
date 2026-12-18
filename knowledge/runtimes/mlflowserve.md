---
type: runtime
title: MLflow Serve Runtime
description: Serve an MLflow model with MLServer over the Open Inference Protocol v2, optionally after building an image with its dependencies (function kind mlflowserve); read it to deploy an mlflow model, find its URLs and fix a failed run.
tags: [reference, serving, mlflow, mlserver]
sources:
  - id: mlflow-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/specs/MlflowServeFunctionSpec.java
    title: MlflowServeFunctionSpec
  - id: mlflow-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/MlflowServeRuntime.java
    title: MlflowServeRuntime
  - id: mlflow-serve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/MlflowServeRunner.java
    title: MlflowServeRunner
  - id: mlflow-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/MlflowBuildRunner.java
    title: MlflowBuildRunner
  - id: modelserve-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/resources/runtime-modelserve.yml
    title: Model serve runtime configuration
  - id: modelserve-task-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/modelserve/specs/ModelServeServeTaskSpec.java
    title: ModelServeServeTaskSpec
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
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/mlflowserve.json
    title: Function schema mlflowserve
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

The `mlflowserve` function kind serves an MLflow model as a long-running service. Core starts MLServer with the `mlserver_mlflow.MLflowRuntime` implementation and a generated `model-settings.json`; the service exposes the Open Inference Protocol v2 on HTTP port 8080 and gRPC port 8081.[^mlflow-serve-runner] The default image is `seldonio/mlserver:1.6.0-mlflow`, configured in core.[^modelserve-config]

- Function kind: `mlflowserve`.
- Task kinds: `mlflowserve+serve` (serve the model) and `mlflowserve+build` (build an image with the model's dependencies).
- Run kinds: `mlflowserve+serve:run` and `mlflowserve+build:run`.

These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md).

# Function spec

The function spec has three fields:[^mlflow-function-spec]

| Field | Use |
| :--- | :--- |
| `path` | Required. The model: the store key of a model of kind `mlflow`, a folder URL ending in `/`, or a `.zip` URL. |
| `model_name` | The name the model is served under, used in the inference URLs. Default `model`. |
| `image` | Optional. Must match `seldonio/mlserver:*-mlflow`; default the image configured in core. A completed build run replaces it (see below). |

When a run starts, core resolves `path`:[^mlflow-serve-runner]

- A store key (`store://<project>/model/mlflow/<name>:<id>`) must name a model of kind `mlflow`. With `:<id>` it is that version, without it the latest. A serve run records a `consumes` relationship from the run to the model.
- Core takes the model's `spec.path` and, unless it ends in `.zip`, treats it as a folder (adding a trailing `/`).
- The resolved URL must have a scheme and a host (`s3://<bucket>/<prefix>/`). Core copies the model into `/shared/model/` in the container.

The serve container runs `pip install -r /shared/model/requirements.txt && mlserver start /shared/`: the model folder must contain a `requirements.txt`, as MLflow writes it when it logs a model.[^mlflow-serve-runner]

A run that sets `spec.path` must keep it under the function's: the value must start with the function's `path`, or `BUILD` fails.[^mlflow-runtime]

# Run it

1. Register the model as a model of kind `mlflow` (see [Model Entity](../entities/model.md)), or have the model folder at a URL.
2. Create a function of kind `mlflowserve` whose `spec.path` names the model.
3. Optional: build an image. Create a run of kind `mlflowserve+build:run` whose `spec.task` is `mlflowserve+build` and whose `spec.function` is `mlflowserve://<project>/<name>:<id>`, then perform `BUILD` and `RUN`. The build starts from the image configured in core, copies the model, runs the run's `instructions` (Dockerfile `RUN` lines), installs `requirements.txt`, and names the image `<project>-<function>`, or after the repository of `spec.image` when one is set. When the build run is `COMPLETED`, core writes the built image into the function's `spec.image`.[^mlflow-build-runner] [^mlflow-runtime]
4. Create a run of kind `mlflowserve+serve:run` whose `spec.task` is `mlflowserve+serve` and whose `spec.function` is `mlflowserve://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
5. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again.
6. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of this kind are not resumed: create a new run.[^run-states] [^run-fsm]

The serve run spec also takes the serve fields of the task: `replicas`, `service_type` (default `ClusterIP`), `service_name`, `resources`, `envs`, `secrets`, `volumes` and `profile`.[^modelserve-task-spec] Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret.[^mlflow-serve-runner]

# Reach the service

When the serve run is `RUNNING`, core writes in its status:[^service-processor] [^mlflow-runtime]

- `status.service`: the Kubernetes service: `name`, `namespace`, `type`, `url`, `urls` and `aliases`. For `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:8080`: a cluster address, without scheme.
- `status.inference_v2`: `baseUrl`, `model`, and the Open Inference v2 URLs built on it: `inferenceUrl` (`<url>/v2/models/<model_name>/infer`), `modelMetadataUrl`, `modelReadinessUrl`, `readinessUrl` (`<url>/v2/health/ready`) and `livenessUrl` (`<url>/v2/health/live`).

`status.service.aliases` lists the extra names of the service: `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function.[^mlflow-serve-runner]

Other runs in the cluster call these addresses with `http://`. From outside the cluster, use a `NodePort` or `LoadBalancer` service type, or a client that forwards a local port to the service (for the CLI, see [Storage and Services](../cli/storage-and-services.md)). Requests follow the Open Inference Protocol v2 as implemented by MLServer (third-party): `POST` to `inferenceUrl` a JSON body with `inputs` (`name`, `shape`, `datatype`, `data`).

# Examples

A function serving the latest version of a model of kind `mlflow`:

```yaml
kind: mlflowserve
name: churn-service
project: my-project
metadata:
  description: Churn model endpoint
spec:
  model_name: churn-model
  path: store://my-project/model/mlflow/churn-model
```

A run of the function:

```yaml
kind: mlflowserve+serve:run
project: my-project
spec:
  task: mlflowserve+serve
  function: mlflowserve://my-project/churn-service:<function-id>
  resources:
    cpu: "1"
    mem: 4Gi
```

A build run that installs an extra package before the model's dependencies:

```yaml
kind: mlflowserve+build:run
project: my-project
spec:
  task: mlflowserve+build
  function: mlflowserve://my-project/churn-service:<function-id>
  instructions:
    - pip install --no-cache-dir lightgbm
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Messages from this runtime:[^mlflow-runtime] [^mlflow-serve-runner]

| `status.message` | Cause |
| :--- | :--- |
| `model path is missing or invalid` | The function has no `path`. |
| `invalid path override, must be subpath of function path` | The run's `spec.path` does not start with the function's `path`. |
| `invalid entity kind reference, expected model` | The store key names another entity. |
| `invalid entity reference, MLFlow model not found` | No model matches the key. |
| `invalid entity reference, expected MLFlow model` | The model is not of kind `mlflow`. |
| `invalid model url, missing scheme`, `invalid model url` | The resolved path has no scheme or host. |

When the serve run starts but the service does not answer, get the run's logs: each log names its container. The init container copies the model; a missing `requirements.txt` or a failing package fails the `pip install` in the main container before MLServer starts.[^mcp-primer]

[^mlflow-function-spec]: MlflowServeFunctionSpec
[^mlflow-runtime]: MlflowServeRuntime
[^mlflow-serve-runner]: MlflowServeRunner
[^mlflow-build-runner]: MlflowBuildRunner
[^modelserve-config]: Model serve runtime configuration
[^modelserve-task-spec]: ModelServeServeTaskSpec
[^service-processor]: K8sServiceProcessor
[^run-states]: BaseRunState
[^run-fsm]: RunFsmFactory
[^core-design]: Core design
[^mcp-primer]: MCP primer

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `mlflowserve`

Schema: `schemas/specs/function/mlflowserve.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.image` | string |  | Container image used for tasks; pattern `^seldonio\/mlserver?:.*-mlflow$` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.path` | string | **yes** | URI pointing to the content; pattern `^(store://([^/]+)/model/mlflow/.*)|.*/$|.*\.zip$` |

### Run kind `mlflowserve+build:run`

Schema: `schemas/specs/run/mlflowserve+build:run.json`. Its task kind is `mlflowserve+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.instructions` | array<string> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.path` | string |  | URI pointing to the content; pattern `^(store://([^/]+)/model/mlflow/.*)|.*/$|.*\.zip$` |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `mlflowserve+serve:run`

Schema: `schemas/specs/run/mlflowserve+serve:run.json`. Its task kind is `mlflowserve+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.path` | string |  | URI pointing to the content; pattern `^(store://([^/]+)/model/mlflow/.*)|.*/$|.*\.zip$` |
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
