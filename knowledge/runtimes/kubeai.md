---
type: runtime
title: KubeAI Serve Runtime
description: The deprecated KubeAI runtime for LLM, embedding and speech-to-text serving (function kinds kubeai-text, kubeai-speech); read it only to understand existing deployments, and serve new models with vllmserve.
tags: [deprecated, reference, serving, kubeai]
status: deprecated
sources:
  - id: kubeai-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/base/KubeAIServeFunctionSpec.java
    title: KubeAIServeFunctionSpec
  - id: kubeai-text-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/text/specs/KubeAITextFunctionSpec.java
    title: KubeAITextFunctionSpec
  - id: kubeai-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/base/KubeAIRuntime.java
    title: KubeAIRuntime
  - id: kubeai-text-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/text/KubeAITextRuntime.java
    title: KubeAITextRuntime
  - id: kubeai-speech-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/stt/KubeAISpeechToTextRuntime.java
    title: KubeAISpeechToTextRuntime
  - id: kubeai-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/java/it/smartcommunitylabdhub/runtime/kubeai/base/KubeAIServeRunner.java
    title: KubeAIServeRunner
  - id: kubeai-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kubeai/src/main/resources/runtime-kubeai.yml
    title: KubeAI runtime configuration
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: BaseRunState
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: MCP primer
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
---

# Deprecated

This runtime is deprecated and scheduled for removal: do not use it for new deployments. Serve LLMs, embedding and speech-to-text models with the [vLLM Serve Runtime](vllmserve.md) (`vllmserve-text`, `vllmserve-pooling`, `vllmserve-speech`). This page is kept to understand existing deployments. The deprecation is the maintainers' decision; core still ships these kinds without marking them.

# Overview

The KubeAI runtime does not run the model itself: for each run, core creates a KubeAI `Model` resource (`kubeai.org/v1`), which a KubeAI installation in the cluster serves behind its OpenAI-compatible endpoint.[^kubeai-runner] The kinds, with their engines and features:[^kubeai-text-function-spec] [^kubeai-text-runtime] [^kubeai-speech-runtime]

| Function kind | Task kind | Run kind | Engines | Features |
| :--- | :--- | :--- | :--- | :--- |
| `kubeai-text` | `kubeai-text+serve` | `kubeai-text+serve:run` | `engine`: `VLLM` (when unset), `OLlama`, `Infinity` | `features`: `TextGeneration` (default), `TextEmbedding` |
| `kubeai-speech` | `kubeai-speech+serve` | `kubeai-speech+serve:run` | `FasterWhisper` (fixed) | `SpeechToText` (fixed) |

- `url` (required) names the model: the store key of a model of kind `huggingface`, or an `hf://`, `s3://`, `pvc://` or `ollama://` URL.[^kubeai-function-spec]
- The run's `profile` selects the KubeAI resource profile (default `cpu`), passed as `<profile>:<processors>`; `scaling` sets replicas and autoscaling; `cache_profile`, `files`, `args` and `envs` go into the `Model` resource.[^kubeai-runner]
- Secrets named in `spec.secrets` reach the model pods through a Kubernetes secret referenced by the resource.[^kubeai-runner]

Runs follow the run lifecycle: create the run, perform `BUILD` and `RUN`, wait while its state is transient, and perform `STOP` from `RUNNING`.[^run-states] [^mcp-primer]

# Reach the service

The model is served on the KubeAI endpoint configured in core (`runtime.kubeai.endpoint`), not on a service of the run.[^kubeai-config] When the run is `RUNNING`, core writes `status.openai`, with `baseUrl` `<endpoint>/openai/v1`, and `status.service` with the same URL, listed in `urls` with one more entry per feature (`/chat/completions`, `/completions`, `/embeddings`, `/audio/transcriptions`).[^kubeai-runtime] [^kubeai-text-runtime] The model name to send in requests is the name of the `Model` resource, `<model_name>-<run id>` cut to 39 characters, and is the value of `status.openai.model`.[^kubeai-runner]

# Examples

An existing text deployment looks like this:

```yaml
kind: kubeai-text
name: llama3-kubeai
project: my-project
spec:
  model_name: llama3
  url: hf://meta-llama/Llama-3.2-3B-Instruct
  engine: VLLM
  features:
    - TextGeneration
```

```yaml
kind: kubeai-text+serve:run
project: my-project
spec:
  task: kubeai-text+serve
  function: kubeai-text://my-project/llama3-kubeai:<function-id>
  profile: <kubeai-resource-profile>
  scaling:
    min_replicas: 1
    max_replicas: 2
  secrets:
    - HF_TOKEN
```

[^kubeai-function-spec]: KubeAIServeFunctionSpec
[^kubeai-text-function-spec]: KubeAITextFunctionSpec
[^kubeai-runtime]: KubeAIRuntime
[^kubeai-text-runtime]: KubeAITextRuntime
[^kubeai-speech-runtime]: KubeAISpeechToTextRuntime
[^kubeai-runner]: KubeAIServeRunner
[^kubeai-config]: KubeAI runtime configuration
[^run-states]: BaseRunState
[^mcp-primer]: MCP primer

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `kubeai-text`

Schema: `schemas/specs/function/kubeai-text.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (KubeAIAdapter)> |  |  |
| `spec.engine` | enum: `OLlama`, `VLLM`, `Infinity` | **yes** |  |
| `spec.features` | array<enum: `TextGeneration`, `TextEmbedding`> | **yes** |  |
| `spec.image` | string |  |  |
| `spec.model_name` | string |  | default `"model"` |
| `spec.url` | string | **yes** | URL to the model (s3://, hf://, store://, ollama://); pattern `^(store://([^/]+)/model/huggingface/.*)|^pvc?://.*$|^s3?://.*$|^ollama?://.*$|^hf?://.*$` |

### Run kind `kubeai-text+serve:run`

Schema: `schemas/specs/run/kubeai-text+serve:run.json`. Its task kind is `kubeai-text+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.cache_profile` | string |  |  |
| `spec.envs` | map<string, string> |  |  |
| `spec.files` | array<object (KubeAIFile)> |  | Files to be mounted in the model Pods |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.processors` | integer |  |  |
| `spec.profile` | string |  |  |
| `spec.scaling` | object (KubeAIScaling) |  | Scaling configuration |
| `spec.scaling.autoscaling_disabled` | boolean |  | will stop the controller from managing the replicas for the Model |
| `spec.scaling.load_balancing` | object (KubeAILoadBalancing) |  |  |
| `spec.scaling.max_replicas` | integer |  | maximum number of Pod replicas that the model can scale up to. |
| `spec.scaling.min_replicas` | integer |  | minimum number of Pod replicas that the model can scale down to. |
| `spec.scaling.replicas` | integer |  | number of Pod replicas that should be actively serving the model |
| `spec.scaling.scale_down_delay_seconds` | integer |  | minimum time before a deployment is scaled down after the autoscaling algorithm determines that it should be scaled down |
| `spec.scaling.target_requests` | integer |  | average number of active requests that the autoscaler will try to maintain on model server Pods. |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.url` | string |  | URL to the model (s3://, hf://, store://, ollama://); pattern `^(store://([^/]+)/model/huggingface/.*)|^pvc?://.*$|^s3?://.*$|^ollama?://.*$|^hf?://.*$` |

## Function kind `kubeai-speech`

Schema: `schemas/specs/function/kubeai-speech.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.adapters` | array<object (KubeAIAdapter)> |  |  |
| `spec.image` | string |  |  |
| `spec.model_name` | string |  | default `"model"` |
| `spec.url` | string | **yes** | URL to the model (s3://, hf://, store://, ollama://); pattern `^(store://([^/]+)/model/huggingface/.*)|^pvc?://.*$|^s3?://.*$|^ollama?://.*$|^hf?://.*$` |

### Run kind `kubeai-speech+serve:run`

Schema: `schemas/specs/run/kubeai-speech+serve:run.json`. Its task kind is `kubeai-speech+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.cache_profile` | string |  |  |
| `spec.envs` | map<string, string> |  |  |
| `spec.files` | array<object (KubeAIFile)> |  | Files to be mounted in the model Pods |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.processors` | integer |  |  |
| `spec.profile` | string |  |  |
| `spec.scaling` | object (KubeAIScaling) |  | Scaling configuration |
| `spec.scaling.autoscaling_disabled` | boolean |  | will stop the controller from managing the replicas for the Model |
| `spec.scaling.load_balancing` | object (KubeAILoadBalancing) |  |  |
| `spec.scaling.max_replicas` | integer |  | maximum number of Pod replicas that the model can scale up to. |
| `spec.scaling.min_replicas` | integer |  | minimum number of Pod replicas that the model can scale down to. |
| `spec.scaling.replicas` | integer |  | number of Pod replicas that should be actively serving the model |
| `spec.scaling.scale_down_delay_seconds` | integer |  | minimum time before a deployment is scaled down after the autoscaling algorithm determines that it should be scaled down |
| `spec.scaling.target_requests` | integer |  | average number of active requests that the autoscaler will try to maintain on model server Pods. |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.url` | string |  | URL to the model (s3://, hf://, store://, ollama://); pattern `^(store://([^/]+)/model/huggingface/.*)|^pvc?://.*$|^s3?://.*$|^ollama?://.*$|^hf?://.*$` |

<!-- END GENERATED: spec-reference -->
