---
type: runtime
title: Scikit-learn Serve Runtime
description: Serve a scikit-learn model file (.pkl or .joblib) with MLServer over the Open Inference Protocol v2 (function kind sklearnserve); read it to deploy a sklearn model, find its URLs and fix a failed run.
tags: [reference, serving, sklearn, mlserver]
sources:
  - id: sklearn-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/sklearn/specs/SklearnServeFunctionSpec.java
    title: SklearnServeFunctionSpec
  - id: sklearn-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/sklearn/SklearnServeRuntime.java
    title: SklearnServeRuntime
  - id: sklearn-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/sklearn/SklearnServeRunner.java
    title: SklearnServeRunner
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
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/sklearnserve.json
    title: Function schema sklearnserve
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

The `sklearnserve` function kind serves one scikit-learn model file (`.pkl` or `.joblib`) as a long-running service. Core starts MLServer (`mlserver start /shared/`) with the `mlserver_sklearn.SKLearnModel` implementation and a generated `model-settings.json`; the service exposes the Open Inference Protocol v2 on HTTP port 8080 and gRPC port 8081.[^sklearn-runner] The default image is `seldonio/mlserver:1.6.0-sklearn`, configured in core.[^modelserve-config]

- Function kind: `sklearnserve`.
- Task kind: `sklearnserve+serve`.
- Run kind: `sklearnserve+serve:run`.

These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md).

# Function spec

The function spec has three fields:[^sklearn-function-spec]

| Field | Use |
| :--- | :--- |
| `path` | Required. The model: the store key of a model of kind `sklearn`, or a URL ending in `.pkl` or `.joblib`. |
| `model_name` | The name the model is served under, used in the inference URLs. Default `model`. |
| `image` | Optional. Must match `seldonio/mlserver:*-sklearn`; default the image configured in core. |

When the run starts, core resolves `path`:[^sklearn-runner]

- A store key (`store://<project>/model/sklearn/<name>:<id>`) must name a model of kind `sklearn`. With `:<id>` it is that version, without it the latest. Core records a `consumes` relationship from the run to the model.
- The model's own `spec.path` is used as is when it names a file. When it ends with `/` (a folder), core takes the first file ending in `.pkl` or `.joblib` listed in the model's `status.files`.
- The resolved URL must have a scheme and a host (`s3://<bucket>/<key>/model.pkl`). Core copies the file into the container before MLServer starts.

A run that sets `spec.path` must keep it under the function's: the value must start with the function's `path`, or `BUILD` fails.[^sklearn-runtime]

# Run it

1. Register the model as a model of kind `sklearn` (see [Model Entity](../entities/model.md)), or have the file at a URL.
2. Create a function of kind `sklearnserve` whose `spec.path` names the model.
3. Create a run of kind `sklearnserve+serve:run` whose `spec.task` is `sklearnserve+serve` and whose `spec.function` is `sklearnserve://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
4. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again.
5. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of this kind are not resumed: create a new run.[^run-states] [^run-fsm]

The run spec also takes the serve fields of the task: `replicas`, `service_type` (default `ClusterIP`), `service_name`, `resources`, `envs`, `secrets`, `volumes` and `profile`.[^modelserve-task-spec] Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret.[^sklearn-runner]

# Reach the service

When the run is `RUNNING`, core writes in its status:[^service-processor] [^sklearn-runtime]

- `status.service`: the Kubernetes service: `name`, `namespace`, `type`, `url`, `urls` (one entry per port, with `url`, `port`, `app_protocol`) and `aliases`. For `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:8080`: a cluster address, without scheme.
- `status.inference_v2`: `baseUrl`, `model`, and the Open Inference v2 URLs built on it: `inferenceUrl` (`<url>/v2/models/<model_name>/infer`), `modelMetadataUrl`, `modelReadinessUrl`, `readinessUrl` (`<url>/v2/health/ready`) and `livenessUrl` (`<url>/v2/health/live`).

`status.service.aliases` lists the extra names of the service: `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function.[^sklearn-runner]

Other runs in the cluster call these addresses with `http://`. From outside the cluster, use a `NodePort` or `LoadBalancer` service type, or a client that forwards a local port to the service (for the CLI, see [Storage and Services](../cli/storage-and-services.md)).

An inference request follows the Open Inference Protocol v2 as implemented by MLServer (third-party):

```http
POST http://<status.inference_v2.inferenceUrl>

{
  "inputs": [
    { "name": "input-0", "shape": [1, 4], "datatype": "FP32", "data": [5.1, 3.5, 1.4, 0.2] }
  ]
}
```

# Examples

A model of kind `sklearn` and a function serving it:

```yaml
kind: sklearn
name: fraud-rf
project: my-project
spec:
  path: s3://datalake/my-project/models/fraud-rf/model.pkl
```

```yaml
kind: sklearnserve
name: fraud-rf-service
project: my-project
metadata:
  description: Serve the fraud classifier
spec:
  model_name: fraud-rf
  path: store://my-project/model/sklearn/fraud-rf:<model-id>
```

A run of the function, with two replicas:

```yaml
kind: sklearnserve+serve:run
project: my-project
spec:
  task: sklearnserve+serve
  function: sklearnserve://my-project/fraud-rf-service:<function-id>
  replicas: 2
  resources:
    cpu: "1"
    mem: 2Gi
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Messages from this runtime:[^sklearn-runtime] [^sklearn-runner]

| `status.message` | Cause |
| :--- | :--- |
| `model path is missing or invalid` | The function has no `path`, or the model's `spec.path` is empty. |
| `invalid path override, must be subpath of function path` | The run's `spec.path` does not start with the function's `path`. |
| `invalid entity kind reference, expected model` | The store key names another entity. |
| `invalid entity reference, sklearn model not found` | No model matches the key. |
| `invalid entity reference, expected sklearn model` | The model is not of kind `sklearn`. |
| `model files not found`, `model file not found` | The model's path is a folder and its `status.files` has no `.pkl` or `.joblib` file. |
| `invalid model url, missing scheme`, `invalid model url` | The resolved path has no scheme, host or file name. |
| `invalid or empty image, must be based on seldonio/mlserver` | `spec.image` names another image. |

When the run is `RUNNING` but the service does not answer, get the run's logs: each log names its container, and the init container is the one that copies the model file.[^mcp-primer]

[^sklearn-function-spec]: SklearnServeFunctionSpec
[^sklearn-runtime]: SklearnServeRuntime
[^sklearn-runner]: SklearnServeRunner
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

## Function kind `sklearnserve`

Schema: `schemas/specs/function/sklearnserve.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.image` | string |  | Container image used for tasks; pattern `^seldonio\/mlserver?:.*-sklearn$` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.path` | string | **yes** | URI pointing to the content; pattern `^(store://([^/]+)/model/sklearn/.*)|.*\.pkl$|.*\.joblib$` |

### Run kind `sklearnserve+serve:run`

Schema: `schemas/specs/run/sklearnserve+serve:run.json`. Its task kind is `sklearnserve+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.path` | string |  | URI pointing to the content; pattern `^(store://([^/]+)/model/sklearn/.*)|.*\.pkl$|.*\.joblib$` |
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
