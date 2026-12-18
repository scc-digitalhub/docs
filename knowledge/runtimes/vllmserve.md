---
type: runtime
title: vLLM Serve Runtime
description: Serve LLMs (vllmserve-text), speech-to-text models (vllmserve-speech) and embedding or pooling models (vllmserve-pooling) with vLLM's OpenAI-compatible server, on GPU or CPU; read it to deploy a Hugging Face model, call it and fix a failed run.
tags: [reference, serving, vllm, llm, openai]
sources:
  - id: vllm-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/base/specs/VLLMServeFunctionSpec.java
    title: VLLMServeFunctionSpec
  - id: vllm-run-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/base/specs/VLLMServeRunSpec.java
    title: VLLMServeRunSpec
  - id: vllm-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/base/VLLMServeRuntime.java
    title: VLLMServeRuntime
  - id: vllm-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/base/VLLMServeRunner.java
    title: VLLMServeRunner
  - id: vllm-text-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/text/VLLMServeTextRuntime.java
    title: VLLMServeTextRuntime
  - id: vllm-speech-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/speech/VLLMServeSpeechRuntime.java
    title: VLLMServeSpeechRuntime
  - id: vllm-pooling-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/pooling/VLLMServePoolingRuntime.java
    title: VLLMServePoolingRuntime
  - id: modelserve-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/resources/runtime-modelserve.yml
    title: Model serve runtime configuration
  - id: modelserve-task-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/modelserve/specs/ModelServeServeTaskSpec.java
    title: ModelServeServeTaskSpec
  - id: hf-model-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceModelSpec.java
    title: HuggingfaceModelSpec
  - id: hf-model-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/HuggingfaceModelProcessor.java
    title: HuggingfaceModelProcessor
  - id: service-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sServiceProcessor.java
    title: K8sServiceProcessor
  - id: gateway-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-envoy-gateway/src/main/java/it/smartcommunitylabdhub/envoygw/ServiceRunningProcessor.java
    title: Envoy gateway ServiceRunningProcessor
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: BaseRunState
  - id: run-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/RunFsmFactory.java
    title: RunFsmFactory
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

The vLLM serve runtimes run a Hugging Face model on vLLM's OpenAI-compatible server (`python3 -m vllm.entrypoints.openai.api_server`) as a long-running service on port 8000.[^vllm-runner] Three function kinds share the same specs and differ in the API they declare:

| Function kind | Task kind | Run kind | OpenAI APIs core lists |
| :--- | :--- | :--- | :--- |
| `vllmserve-text` | `vllmserve-text+serve` | `vllmserve-text+serve:run` | `/v1/chat/completions`, `/v1/completions` |
| `vllmserve-speech` | `vllmserve-speech+serve` | `vllmserve-speech+serve:run` | `/v1/audio/transcriptions`, `/v1/audio/translations` |
| `vllmserve-pooling` | `vllmserve-pooling+serve` | `vllmserve-pooling+serve:run` | `/v1/embeddings` |

For `vllmserve-pooling` core also lists vLLM's `/pooling`, `/classify`, `/score`, `/rerank`, `/v1/rerank` and `/v2/rerank`, and for all three `/tokenize` and `/detokenize`.[^vllm-text-runtime] [^vllm-speech-runtime] [^vllm-pooling-runtime] These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md). The deprecated [KubeAI runtime](kubeai.md) is replaced by these kinds.

# Function spec

The function spec has four fields:[^vllm-function-spec]

| Field | Use |
| :--- | :--- |
| `url` | Required. The store key of a model of kind `huggingface`: `store://<project>/model/huggingface/<name>:<id>`. Plain Hub ids (`hf://…`) are refused here: register the model first. |
| `model_name` | The name clients send as `model` in requests, passed as `--served-model-name`; core also writes it in `status.openai.model`. When unset, vLLM serves the model under the model entity's name. |
| `adapters` | Optional LoRA adapters: a list of `name` and `url`, where `url` is the store key of a model. |
| `image` | Optional. Must match `vllm/vllm-openai[:tag]`. When set it is used as is, for GPU and CPU runs alike. |

When the run starts, core resolves `url`:[^vllm-runner]

- With `:<id>` the key names that version of the model, without it the latest. Core records a `consumes` relationship from the run to the model, and to each adapter.
- A model of kind `huggingface` points to the Hub (`hf://<org>/<model>[:<revision>]`).[^hf-model-spec] Core passes `--model <org>/<model>`, and `--revision <revision>` when a revision follows `:`. vLLM downloads the model into `HF_HOME`, which core sets to `/shared/huggingface` unless the run sets it.
- Adapters are passed as `--enable-lora --lora-modules <name>=<path>`, where `<path>` is the folder core copies the adapter model into, `/shared/adapters/<name>/`. Register adapters as models whose path is in storage (`s3://…/`).

When a model of kind `huggingface` is created, core fetches its metadata and config from the Hub into `status.huggingface`, and adds up to ten of its Hub tags to `metadata.labels`.[^hf-model-processor]

# GPU or CPU

Core picks the image and the vLLM backend from the run's `resources`:[^vllm-runtime] [^vllm-runner]

- **GPU**: when `resources.gpu` is a number greater than 0, the run uses the configured image (default `vllm/vllm-openai:latest`).[^modelserve-config]
- **CPU**: otherwise it uses the CPU variant of the configured image, the same repository with `-cpu` appended and the same tag (default `vllm/vllm-openai-cpu:latest`), and core sets `VLLM_BACKEND=cpu` and `VLLM_CPU_KVCACHE_SPACE` to half of `resources.mem` in GiB (from the configured default of `16Gi` when `mem` is unset).

A function `image` overrides both choices.

# Run spec

The run spec takes the serve fields of the task (`replicas`, `service_type` default `ClusterIP`, `service_name`, `resources`, `envs`, `secrets`, `volumes`, `profile`)[^modelserve-task-spec] and:[^vllm-run-spec] [^vllm-runner]

- `args`: extra vLLM flags (`--max-model-len=4096`). Core always sets `--model`, `--host 0.0.0.0`, `--port 8000` and `--served-model-name`: do not set them in `args`.
- `enable_telemetry`: when `true` and core has an OTLP endpoint configured, core adds `--otlp-traces-endpoint <endpoint>` and `--collect-detailed-traces all`.
- `resources.disk`: size of the shared volume that holds the model (default `10Gi`, configured in core).

Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret. Gated Hub models (for example Llama, Gemma) need a project secret named `HF_TOKEN` holding a Hub token, which vLLM reads (third-party); open models such as Qwen need none.

# Run it

1. Create a model of kind `huggingface` whose `spec.path` is the Hub id, and note its key (see [Model Entity](../entities/model.md)).
2. Create a function of kind `vllmserve-text` (or `-speech`, `-pooling`) whose `url` is that key.
3. Create a run of kind `vllmserve-text+serve:run` whose `spec.task` is `vllmserve-text+serve` and whose `spec.function` is `vllmserve-text://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
4. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again.
5. `RUNNING` means the container runs, with `status.message` `Model <model_name> ready`; vLLM may still be downloading and loading the model for minutes. The model is ready when vLLM lists it on `GET <status.openai.baseUrl>/models` (third-party).
6. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of these kinds are not resumed: create a new run.[^run-states] [^run-fsm]

# Reach the service

When the run is `RUNNING`, core writes in its status:[^service-processor] [^vllm-runtime]

- `status.service`: the Kubernetes service, with `name`, `namespace`, `type`, `url`, `urls` and `aliases`. For `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:8000`: a cluster address, without scheme. `aliases` lists `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function.[^vllm-runner]
- `status.openai`: `baseUrl` (`<url>/v1`), `model`, `modelUrl` (the model key), `adapters` (their names), `engine` (`VLLM`) and `features`: the names of the APIs in the table above (`Chat Completions API`, `Completions API`, `Transcriptions API`, `Translations API`, `Embeddings API`).

Other runs in the cluster call `http://<status.openai.baseUrl>`. From outside the cluster, use a `NodePort` or `LoadBalancer` service type, a client that forwards a local port to the service (for the CLI, see [Storage and Services](../cli/storage-and-services.md)), or the gateway: when the run carries an extension of kind `envoygw`, core registers the service on the AI gateway and writes `status.gatewayInfo`.[^gateway-processor]

A chat request, in the OpenAI format vLLM implements (third-party):

```http
POST http://<status.openai.baseUrl>/chat/completions
Content-Type: application/json

{
  "model": "llm",
  "messages": [{ "role": "user", "content": "Summarize DigitalHub in one sentence." }]
}
```

# Examples

The model, then a text function on it:

```yaml
kind: huggingface
name: qwen2-5-1-5b-instruct
project: my-project
spec:
  path: hf://Qwen/Qwen2.5-1.5B-Instruct
```

```yaml
kind: vllmserve-text
name: qwen-instruct
project: my-project
metadata:
  description: Qwen 2.5 Instruct on vLLM
spec:
  model_name: llm
  url: store://my-project/model/huggingface/qwen2-5-1-5b-instruct:<model-id>
```

A GPU run:

```yaml
kind: vllmserve-text+serve:run
project: my-project
spec:
  task: vllmserve-text+serve
  function: vllmserve-text://my-project/qwen-instruct:<function-id>
  args:
    - --max-model-len=4096
  resources:
    cpu: "4"
    mem: 16Gi
    gpu: "1"
```

A CPU run of the same function (no `gpu`: core uses the CPU image and sets the KV cache to 8 GiB):

```yaml
kind: vllmserve-text+serve:run
project: my-project
spec:
  task: vllmserve-text+serve
  function: vllmserve-text://my-project/qwen-instruct:<function-id>
  resources:
    cpu: "8"
    mem: 16Gi
```

An embedding model uses `vllmserve-pooling` the same way:

```yaml
kind: vllmserve-pooling
name: embeddings
project: my-project
spec:
  model_name: embed
  url: store://my-project/model/huggingface/<embedding-model>:<model-id>
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Messages from these runtimes:[^vllm-text-runtime] [^vllm-runner]

| `status.message` | Cause |
| :--- | :--- |
| `model url is missing or invalid` | The function has no `url`. |
| `invalid url override, must be subpath of function url` | The run's `spec.url` does not start with the function's `url`. |
| `invalid model url, must be a store reference` | `url` is not a store key. |
| `invalid entity kind reference, expected model`, `invalid entity reference, model not found` | The key names another entity, or no model matches it. |
| `invalid model url, missing scheme`, `invalid model url` | The model's `spec.path` has no scheme or host. |
| `invalid adapter url, must be a store reference`, `model path is missing for <key>` | An adapter's `url` is not a store key, or its model has no path. |

When the run is `RUNNING` but requests fail, get the run's logs: each log names its container.[^mcp-primer] vLLM's own errors (a gated model without `HF_TOKEN`, a model too large for the GPU or for `mem`, a `--max-model-len` above the model's limit) appear in its container's log. When vLLM answers that the model does not exist, the request's `model` differs from the served name (`model_name`).

[^vllm-function-spec]: VLLMServeFunctionSpec
[^vllm-run-spec]: VLLMServeRunSpec
[^vllm-runtime]: VLLMServeRuntime
[^vllm-runner]: VLLMServeRunner
[^vllm-text-runtime]: VLLMServeTextRuntime
[^vllm-speech-runtime]: VLLMServeSpeechRuntime
[^vllm-pooling-runtime]: VLLMServePoolingRuntime
[^modelserve-config]: Model serve runtime configuration
[^modelserve-task-spec]: ModelServeServeTaskSpec
[^hf-model-spec]: HuggingfaceModelSpec
[^hf-model-processor]: HuggingfaceModelProcessor
[^service-processor]: K8sServiceProcessor
[^gateway-processor]: Envoy gateway ServiceRunningProcessor
[^run-states]: BaseRunState
[^run-fsm]: RunFsmFactory
[^core-design]: Core design
[^mcp-primer]: MCP primer

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `vllmserve-text`

Schema: `schemas/specs/function/vllmserve-text.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.image` | string |  | Container image used for tasks; pattern `^vllm\/vllm-openai(:.*)?$` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.url` | string | **yes** | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |

### Run kind `vllmserve-text+serve:run`

Schema: `schemas/specs/run/vllmserve-text+serve:run.json`. Its task kind is `vllmserve-text+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.args` | array<string> |  |  |
| `spec.enable_telemetry` | boolean |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.model_name` | string |  | default `"model"` |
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
| `spec.url` | string |  | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

## Function kind `vllmserve-speech`

Schema: `schemas/specs/function/vllmserve-speech.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.image` | string |  | Container image used for tasks; pattern `^vllm\/vllm-openai(:.*)?$` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.url` | string | **yes** | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |

### Run kind `vllmserve-speech+serve:run`

Schema: `schemas/specs/run/vllmserve-speech+serve:run.json`. Its task kind is `vllmserve-speech+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.args` | array<string> |  |  |
| `spec.enable_telemetry` | boolean |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.model_name` | string |  | default `"model"` |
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
| `spec.url` | string |  | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

## Function kind `vllmserve-pooling`

Schema: `schemas/specs/function/vllmserve-pooling.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.image` | string |  | Container image used for tasks; pattern `^vllm\/vllm-openai(:.*)?$` |
| `spec.model_name` | string |  | default `"model"` |
| `spec.url` | string | **yes** | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |

### Run kind `vllmserve-pooling+serve:run`

Schema: `schemas/specs/run/vllmserve-pooling+serve:run.json`. Its task kind is `vllmserve-pooling+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (VLLMAdapter)> |  |  |
| `spec.args` | array<string> |  |  |
| `spec.enable_telemetry` | boolean |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.model_name` | string |  | default `"model"` |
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
| `spec.url` | string |  | URL to the model (s3://, hf://, store://); pattern `^(store://([^/]+)/model/huggingface/.*)` |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

<!-- END GENERATED: spec-reference -->
