---
type: runtime
title: Hugging Face Serve Runtime
description: Deprecated and scheduled for removal (serve Hugging Face models with vllmserve); serve a Hugging Face transformers model with the KServe Hugging Face server over the Open Inference Protocol v2 (function kind huggingfaceserve); read it to deploy a model from the Hub or from storage, set its task and fix a failed run.
tags: [deprecated, reference, serving, huggingface, kserve]
status: deprecated
sources:
  - id: hf-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceServeFunctionSpec.java
    title: HuggingfaceServeFunctionSpec
  - id: hf-task-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceServeTaskSpec.java
    title: HuggingfaceServeTaskSpec
  - id: hf-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/HuggingfaceServeRuntime.java
    title: HuggingfaceServeRuntime
  - id: hf-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/HuggingfaceServeRunner.java
    title: HuggingfaceServeRunner
  - id: hf-model-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceModelSpec.java
    title: HuggingfaceModelSpec
  - id: hf-model-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/HuggingfaceModelProcessor.java
    title: HuggingfaceModelProcessor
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
  - id: schema-run
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/run/huggingfaceserve+serve:run.json
    title: Run schema huggingfaceserve+serve:run
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: MCP primer
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
---

# Deprecated

**The `huggingfaceserve` function kind is deprecated and scheduled for removal.** Serve Hugging Face models with the [vLLM Serve Runtime](vllmserve.md) (`vllmserve-text`, `vllmserve-pooling`, `vllmserve-speech`), which takes the key of a `huggingface` model. This page is kept only to understand existing deployments.

# Overview

The `huggingfaceserve` function kind serves a Hugging Face transformers model as a long-running service. Core starts the KServe Hugging Face server (`python -m huggingfaceserver`) with `--protocol v2`, on HTTP port 8080 and gRPC port 8081.[^hf-runner] The default image is `kserve/huggingfaceserver:latest`, configured in core.[^modelserve-config]

- Function kind: `huggingfaceserve`.
- Task kind: `huggingfaceserve+serve`.
- Run kind: `huggingfaceserve+serve:run`.

These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md). For large language models, the [vLLM Serve Runtime](vllmserve.md) serves an OpenAI-compatible API instead.

# Function spec

The function spec has three fields:[^hf-function-spec]

| Field | Use |
| :--- | :--- |
| `path` | Required. The model: a Hub id (`hf://<org>/<model>` or `huggingface://<org>/<model>`, optionally `:<revision>`), the store key of a model of kind `huggingface`, a folder URL ending in `/`, or a `.zip` URL. |
| `model_name` | The name the model is served under (`--model_name`). Default `model`. |
| `image` | Optional. Must start with `kserve/huggingfaceserver`; default the image configured in core. |

When the run starts, core resolves `path`:[^hf-runner]

- A store key (`store://<project>/model/huggingface/<name>:<id>`) must name a model of kind `huggingface`. With `:<id>` it is that version, without it the latest. Core records a `consumes` relationship from the run to the model and uses the model's `spec.path`. A model of kind `huggingface` always points to the Hub (`hf://<org>/<model>[:<revision>]`), and core fills its `status.huggingface` with the metadata and config fetched from the Hub.[^hf-model-spec] [^hf-model-processor]
- A Hub id becomes `--model_id <org>/<model>`, and `--model_revision <revision>` when a revision follows `:`. The server downloads the model.
- Any other URL (`s3://…/`, `.zip`) is copied into `/shared/model` and passed as `--model_dir`. It must have a scheme and a host.

A run that sets `spec.path` must keep it under the function's: the value must start with the function's `path`, or `BUILD` fails.[^hf-runtime]

# Run spec

The run spec takes the serve fields of the task (`replicas`, `service_type` default `ClusterIP`, `service_name`, `resources`, `envs`, `secrets`, `volumes`, `profile`)[^modelserve-task-spec] and these fields, each passed to the server as the flag in brackets:[^hf-task-spec] [^hf-runner]

| Field | Values |
| :--- | :--- |
| `huggingface_task` (`--task`) | `sequence_classification`, `token_classification`, `fill_mask`, `text_generation`, `text2text_generation`, `text_embedding` |
| `backend` (`--backend`) | `AUTO`, `VLLM`, `HUGGINGFACE` |
| `dtype` (`--dtype`) | `AUTO`, `FLOAT16`, `FLOAT32`, `BFLOAT16`, `FLOAT`, `HALF` |
| `trust_remote_code` (`--trust_remote_code`) | boolean; core passes `true` when unset |
| `max_length`, `tokenizer_revision`, `disable_lower_case`, `disable_special_tokens`, `tensor_input_names`, `return_token_type_ids`, `return_probabilities`, `disable_log_requests`, `max_log_len` | passed as the flags of the same name |
| `args` | Extra flags (`--flag value` or `--flag=value`), added only when no field above already sets the flag |

Core always passes `--model_name`, `--protocol v2` and `--enable_docs_url true`. Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret: for gated Hub models, name a project secret holding a Hub token (the server reads `HF_TOKEN`, a third-party convention).[^hf-runner]

# Run it

1. Create a function of kind `huggingfaceserve` whose `spec.path` names the model.
2. Create a run of kind `huggingfaceserve+serve:run` whose `spec.task` is `huggingfaceserve+serve` and whose `spec.function` is `huggingfaceserve://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
3. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again. The download of a Hub model happens after the container starts.
4. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of this kind are not resumed: create a new run.[^run-states] [^run-fsm]

# Reach the service

When the run is `RUNNING`, core writes `status.service`: the Kubernetes service, with `name`, `namespace`, `type`, `url`, `urls` and `aliases`. For `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:8080`: a cluster address, without scheme.[^service-processor] This runtime adds no `inference_v2` block to the status. `aliases` lists `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function.[^hf-runner]

Other runs in the cluster call the service with `http://`. From outside the cluster, use a `NodePort` or `LoadBalancer` service type, or a client that forwards a local port to the service (for the CLI, see [Storage and Services](../cli/storage-and-services.md)). With `--protocol v2` the server answers the Open Inference Protocol v2, for example `POST /v2/models/<model_name>/infer` (third-party).

# Examples

A sentiment classifier from the Hub (add `:<revision>` to the path to pin a revision):

```yaml
kind: huggingfaceserve
name: sentiment-service
project: my-project
metadata:
  description: DistilBERT sentiment classifier
spec:
  model_name: sentiment
  path: hf://distilbert/distilbert-base-uncased-finetuned-sst-2-english
```

```yaml
kind: huggingfaceserve+serve:run
project: my-project
spec:
  task: huggingfaceserve+serve
  function: huggingfaceserve://my-project/sentiment-service:<function-id>
  huggingface_task: sequence_classification
  return_probabilities: true
  resources:
    cpu: "2"
    mem: 4Gi
```

A model registered in the project, as a model of kind `huggingface`:

```yaml
kind: huggingface
name: distilbert-sst2
project: my-project
spec:
  path: hf://distilbert/distilbert-base-uncased-finetuned-sst-2-english
```

```yaml
kind: huggingfaceserve
name: sentiment-service
project: my-project
spec:
  model_name: sentiment
  path: store://my-project/model/huggingface/distilbert-sst2:<model-id>
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Messages from this runtime:[^hf-runtime] [^hf-runner]

| `status.message` | Cause |
| :--- | :--- |
| `model path is missing or invalid` | The function has no `path`. |
| `invalid path override, must be subpath of function path` | The run's `spec.path` does not start with the function's `path`. |
| `invalid entity kind reference, expected model` | The store key names another entity. |
| `invalid entity reference, HuggingFace model not found` | No model matches the key. |
| `invalid entity reference, expected HuggingFace model` | The model is not of kind `huggingface`. |
| `invalid model url, missing scheme`, `invalid model url` | The resolved path has no scheme or host. |
| `invalid or empty image, must be based on kserve/huggingfaceserver` | `spec.image` names another image. |

When the run is `RUNNING` but the service does not answer, get the run's logs: each log names its container.[^mcp-primer] Errors of the server itself, such as a gated model without a token or a `huggingface_task` that does not fit the model, appear in its container's log.

[^hf-function-spec]: HuggingfaceServeFunctionSpec
[^hf-task-spec]: HuggingfaceServeTaskSpec
[^hf-runtime]: HuggingfaceServeRuntime
[^hf-runner]: HuggingfaceServeRunner
[^hf-model-spec]: HuggingfaceModelSpec
[^hf-model-processor]: HuggingfaceModelProcessor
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

## Function kind `huggingfaceserve`

Schema: `schemas/specs/function/huggingfaceserve.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.image` | string |  | Container image used for tasks; pattern `^(kserve\/huggingfaceserver?:).*` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.path` | string | **yes** | URI pointing to the content; pattern `^(store://([^/]+)/model/huggingface/.*)|.*/$|.*\.zip$|^huggingface?://.*$|^hf?://.*$` |

### Run kind `huggingfaceserve+serve:run`

Schema: `schemas/specs/run/huggingfaceserve+serve:run.json`. Its task kind is `huggingfaceserve+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.backend` | enum: `AUTO`, `VLLM`, `HUGGINGFACE` |  |  |
| `spec.disable_log_requests` | boolean |  |  |
| `spec.disable_lower_case` | boolean |  |  |
| `spec.disable_special_tokens` | boolean |  |  |
| `spec.dtype` | enum: `AUTO`, `FLOAT16`, `FLOAT32`, `BFLOAT16`, `FLOAT`, `HALF` |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.huggingface_task` | enum: `sequence_classification`, `token_classification`, `fill_mask`, `text_generation`, `text2text_generation`, `text_embedding` |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.max_length` | integer |  |  |
| `spec.max_log_len` | integer |  |  |
| `spec.path` | string |  | URI pointing to the content; pattern `^(store://([^/]+)/model/huggingface/.*)|.*/$|.*\.zip$|^huggingface?://.*$|^hf?://.*$` |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.replicas` | integer |  | Number of replicas for the current task |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.return_probabilities` | boolean |  |  |
| `spec.return_token_type_ids` | boolean |  |  |
| `spec.secrets` | array<string> |  |  |
| `spec.service_name` | string |  | Name of the service exposed |
| `spec.service_type` | enum: `ExternalName`, `ClusterIP`, `NodePort`, `LoadBalancer` |  | Select the type used for service definition; default `"ClusterIP"` |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.tensor_input_names` | array<string> |  |  |
| `spec.tokenizer_revision` | string |  |  |
| `spec.trust_remote_code` | boolean |  |  |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

<!-- END GENERATED: spec-reference -->
