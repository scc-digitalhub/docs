---
type: entity
title: Model Entity
description: Models, versioned trained models of kind model, sklearn, mlflow, huggingface, onnx, tflite, tvm-ir or tvm-so - what each kind holds, which serving functions take which kinds, registering and uploading model files, states and actions.
tags: [reference, how-to, model, serving, files, tvm]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Files and ownership)
  - id: model-schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/model
    title: Model spec schemas
  - id: model-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-model/src/main/java/it/smartcommunitylabdhub/models/lifecycle/ModelFsmFactoryBuilder.java
    title: Model states and actions
  - id: hf-model-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceModelSpec.java
    title: huggingface model spec
  - id: sklearnserve-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/sklearn/specs/SklearnServeFunctionSpec.java
    title: sklearnserve function spec
  - id: sklearnserve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/sklearn/SklearnServeRunner.java
    title: sklearnserve runner (model kind check)
  - id: mlflowserve-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/specs/MlflowServeFunctionSpec.java
    title: mlflowserve function spec
  - id: mlflowserve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/mlflow/MlflowServeRunner.java
    title: mlflowserve runner (model kind check)
  - id: hfserve-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/specs/HuggingfaceServeFunctionSpec.java
    title: huggingfaceserve function spec
  - id: hfserve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/huggingface/HuggingfaceServeRunner.java
    title: huggingfaceserve runner (model kind check)
  - id: vllm-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-model-serve/src/main/java/it/smartcommunitylabdhub/runtime/vllm/base/specs/VLLMServeFunctionSpec.java
    title: vllmserve function spec
  - id: tvm-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/specs/TvmFunctionSpec.java
    title: tvm function spec
  - id: tvm-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/runners/build/TvmBuildRunner.java
    title: tvm+build runner (source format)
  - id: tvm-model-references
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/TvmModelReferences.java
    title: TVM models recorded on the function
  - id: tvm-serve-run-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-tvm/src/main/java/it/smartcommunitylabdhub/runtime/tvm/specs/serve/TvmServeRunSpec.java
    title: tvm+serve run spec
  - id: path-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/files/BaseFilesPathProcessor.java
    title: Path assigned on UPLOADING
  - id: metrics
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/metrics.md
    title: Entity metrics
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

A model is a trained model tracked by core: the files of its weights, or a reference to a model hub. Models are versioned; the key of a version is `store://<project>/model/<kind>/<name>:<id>`. Every kind has `spec.path`, where the model is.[^model-schemas]

# Kinds

| Kind | What `spec.path` points to | Other spec fields |
| :--- | :--- | :--- |
| `model` | Model files of any format. | `framework`, `algorithm`, `parameters` |
| `sklearn` | A scikit-learn model. | `framework`, `algorithm`, `parameters` |
| `mlflow` | An MLflow model. | `framework`, `algorithm`, `parameters`, `flavor`, `model_config`, `input_datasets`, `signature` (`inputs`, `outputs`, `params`) |
| `huggingface` | A model on the Hugging Face Hub: `huggingface://<owner>/<model>` or `hf://<owner>/<model>`, optionally followed by `:<revision>`. No other form is accepted. | none |
| `onnx` | An ONNX model. | `framework`, `algorithm`, `parameters`, `inputs`, `outputs`, `opset` |
| `tflite` | A TensorFlow Lite model. | `framework`, `algorithm`, `parameters`, `inputs`, `outputs` |
| `tvm-ir` | A TVM Relax IR module, written by a `tvm+build` run. | `framework`, `algorithm`, `parameters`, `entry`, `inputs`, `outputs`, `source_format`, `keep_params_in_input`, `sanitize_input_names` |
| `tvm-so` | A TVM compiled library, written by a `tvm+compile` run. | `framework`, `algorithm`, `parameters`, `entry`, `inputs`, `outputs`, `target`, `opt_level`, `manifest` |

`inputs` and `outputs` describe tensors: name, data type, shape, and for quantized models scale, zero point and quantized dimension.[^model-schemas][^hf-model-spec]

# Serving a model

A serving function names the model in its spec, by key or by a path where the kind accepts one. Core checks the model kind for these functions:

| Function kind | Field | Model it takes |
| :--- | :--- | :--- |
| `sklearnserve` | `spec.path` | the key of a `sklearn` model, or a path ending in `.pkl` or `.joblib`[^sklearnserve-spec][^sklearnserve-runner] |
| `mlflowserve` | `spec.path` | the key of an `mlflow` model, or a folder path (ending in `/`) or a `.zip` path[^mlflowserve-spec][^mlflowserve-runner] |
| `huggingfaceserve` (deprecated and scheduled for removal: serve `huggingface` models with `vllmserve-*`) | `spec.path` | the key of a `huggingface` model, a Hub reference (`huggingface://`, `hf://`), or a folder path (ending in `/`) or a `.zip` path[^hfserve-spec][^hfserve-runner] |
| `vllmserve-text`, `vllmserve-speech`, `vllmserve-pooling` | `spec.url` | the key of a `huggingface` model only[^vllm-spec] |
| `tvm` | `spec.model` | the source model to convert: the key of a model (`onnx` or `tflite`), or an `s3://` or `https://` path[^tvm-function-spec] |

See the runtime pages ([sklearn Serve](../runtimes/sklearnserve.md), [MLflow Serve](../runtimes/mlflowserve.md), [HuggingFace Serve](../runtimes/huggingfaceserve.md), [vLLM Serve](../runtimes/vllmserve.md)) for the rest of each spec.

## TVM models

The `tvm` function turns a source model into a served one, through its three task kinds:

- `tvm+build` converts the source model into a `tvm-ir` model. The format comes from the function's `format`, else from the kind of the source model (`onnx`, `tflite`), else from the file extension.[^tvm-build-runner] When the run completes, the `tvm-ir` model it produced must be `READY`; core writes its key into the function's `spec.ir_model`, with a forced update of the function spec.[^tvm-model-references]
- `tvm+compile` compiles the `tvm-ir` model into a `tvm-so` model for a target. Core records it in the function's `status.compiled_models`, keyed by the run id, and removes the entry when that `tvm-so` model is deleted.[^tvm-model-references]
- `tvm+serve` serves a `tvm-so` model: the one compiled for the current IR and serving target, or the version pinned in the run's `so_model_path` (`store://<project>/model/tvm-so/<name>:<id>`).[^tvm-serve-run-spec]

# Registering and uploading

- **Existing files** (and Hub references for `huggingface`): create the model with `spec.path`, then perform `READY`.[^primer][^model-fsm]
- **New files**: create the model, perform `UPLOAD` (it moves to `UPLOADING`), write the files to `spec.path`, then perform `READY` with the updated files info, or `ERROR` if the upload failed. On `UPLOAD` core sets an empty `spec.path` to the model's own folder, `<store>/<project>/model/<name>/<id>/`, or checks the path given: inside the model folders it must be a folder of the same name (any version), inside the folder of another entity it is refused, anywhere else it is accepted but not owned. Upload links are issued only while the model is `UPLOADING`, inside its folder.[^core-design][^path-processor]
- To add or replace files later, perform `UPLOAD` again on a `READY` model. `UPLOADING` is not a lock.[^core-design]

Files are never sent inside the object.[^primer] Moving local files to the store is the job of a client: see [Storage and Services](../cli/storage-and-services.md) for the CLI. How code inside a run logs a model is covered in [Data, Models and Metrics](../sdk/data-models-and-metrics.md).

# States and actions

| State | Actions available |
| :--- | :--- |
| `CREATED` | `UPLOAD`, `READY`, `ERROR` |
| `UPLOADING` | `READY`, `ERROR` |
| `READY` | `UPLOAD`, `READY`, `ERROR` |
| `ERROR` | `UPLOAD`, `READY`, `ERROR` |

Deleting passes through `DELETING` to `DELETED`; it removes the version's own folder once no other version of the same name uses it.[^model-fsm][^core-design]

# Metrics

Models have metrics like runs: named series of values (`accuracy`, `loss/validate`). Getting a model's metrics returns the stored series merged with `status.metrics`.[^metrics]

# Examples

A scikit-learn model registered from an existing file:

```yaml
kind: sklearn
name: fraud-rf
project: my-project
metadata:
  description: "Random forest fraud classifier"
spec:
  path: s3://datalake/my-project/models/fraud-rf/model.joblib
  framework: scikit-learn
  algorithm: RandomForestClassifier
```

A Hugging Face Hub model, which a `vllmserve-text` function serves when its `spec.url` is the model's key:

```yaml
kind: huggingface
name: qwen-small
project: my-project
spec:
  path: hf://Qwen/Qwen2.5-0.5B-Instruct
```

[^primer]: Core MCP primer for agents
[^core-design]: Core design (Files and ownership)
[^model-schemas]: Model spec schemas
[^model-fsm]: Model states and actions
[^hf-model-spec]: huggingface model spec
[^sklearnserve-spec]: sklearnserve function spec
[^sklearnserve-runner]: sklearnserve runner (model kind check)
[^mlflowserve-spec]: mlflowserve function spec
[^mlflowserve-runner]: mlflowserve runner (model kind check)
[^hfserve-spec]: huggingfaceserve function spec
[^hfserve-runner]: huggingfaceserve runner (model kind check)
[^vllm-spec]: vllmserve function spec
[^tvm-function-spec]: tvm function spec
[^tvm-build-runner]: tvm+build runner (source format)
[^tvm-model-references]: TVM models recorded on the function
[^tvm-serve-run-spec]: tvm+serve run spec

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `huggingface`

Schema: `schemas/specs/model/huggingface.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1; pattern `^(huggingface|hf)://[^/\s:]+/[^/\s:]+(:\S+)?$` |

## Kind `mlflow`

Schema: `schemas/specs/model/mlflow.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.flavor` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.input_datasets` | array<object (Dataset)> |  |  |
| `spec.model_config` | map<string, string> |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |
| `spec.signature` | object (Signature) |  |  |
| `spec.signature.inputs` | string |  |  |
| `spec.signature.outputs` | string |  |  |
| `spec.signature.params` | string |  |  |

## Kind `model`

Schema: `schemas/specs/model/model.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `onnx`

Schema: `schemas/specs/model/onnx.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.inputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.opset` | integer |  |  |
| `spec.outputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `sklearn`

Schema: `schemas/specs/model/sklearn.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `tflite`

Schema: `schemas/specs/model/tflite.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.inputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.outputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `tvm-ir`

Schema: `schemas/specs/model/tvm-ir.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.entry` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.inputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.keep_params_in_input` | boolean |  |  |
| `spec.outputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |
| `spec.sanitize_input_names` | boolean |  |  |
| `spec.source_format` | enum: `auto`, `onnx`, `tflite` |  |  |

## Kind `tvm-so`

Schema: `schemas/specs/model/tvm-so.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.algorithm` | string |  |  |
| `spec.entry` | string |  |  |
| `spec.framework` | string |  |  |
| `spec.inputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.manifest` | map<string, serializable> |  |  |
| `spec.opt_level` | integer |  |  |
| `spec.outputs` | array<object (TvmTensorSpec)> |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |
| `spec.target` | string |  |  |

<!-- END GENERATED: spec-reference -->
