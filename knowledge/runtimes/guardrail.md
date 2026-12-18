---
type: runtime
title: Guardrail Runtime
description: Run Python code as an Envoy external processor that inspects or changes the requests and responses of a served model (function kind guardrail); read it to write a guardrail, serve it, attach it to a model service and fix a failed run.
tags: [reference, serving, python, guardrail, gateway]
sources:
  - id: guardrail-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/specs/GuardrailFunctionSpec.java
    title: GuardrailFunctionSpec
  - id: guardrail-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/GuardrailRuntime.java
    title: GuardrailRuntime
  - id: guardrail-serve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/runners/GuardrailServeRunner.java
    title: GuardrailServeRunner
  - id: guardrail-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/runners/GuardrailBuildRunner.java
    title: GuardrailBuildRunner
  - id: guardrail-context-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/guardrail/runners/GuardrailContextBuilder.java
    title: GuardrailContextBuilder
  - id: guardrail-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-guardrail/docker/guardrail-handler.py
    title: Guardrail handler template
  - id: python-base-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseRunner.java
    title: PythonBaseRunner
  - id: python-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python.yml
    title: Python runtimes configuration
  - id: gateway-extension-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-envoy-gateway/src/main/java/it/smartcommunitylabdhub/envoygw/specs/GatewayExtensionSpec.java
    title: Envoy gateway extension spec
  - id: gateway-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-envoy-gateway/src/main/java/it/smartcommunitylabdhub/envoygw/ServiceRunningProcessor.java
    title: Envoy gateway ServiceRunningProcessor
  - id: extensions-aspect
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-extensions/src/main/java/it/smartcommunitylabdhub/extensions/ExtensionsEntityServiceAspect.java
    title: Core extensions stored on create
  - id: service-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sServiceProcessor.java
    title: K8sServiceProcessor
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
  - id: serverless-readme
    resource: https://github.com/scc-digitalhub/digitalhub-serverless/blob/70b8bd4b7e985aef65d426e902a238ab8b06b40e/README.md
    title: DigitalHub serverless processor (third-party to core)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:10:36Z }
---

# Overview

The `guardrail` function kind serves Python code as an Envoy external processor: a service that the gateway calls on the traffic of another service, to inspect, change or block it. Core runs the code in the DigitalHub serverless Python processor with an `extproc` trigger on port 5051.[^guardrail-context-builder] [^guardrail-serve-runner]

- Function kind: `guardrail`.
- Task kinds: `guardrail+serve` (serve the code) and `guardrail+build` (build an image with its dependencies).
- Run kinds: `guardrail+serve:run` and `guardrail+build:run`.

These relations are declared by core: see the `# Schema` section below, `describe`, and [Choosing a Runtime](choosing-a-runtime.md).

# Function spec

The function spec fields:[^guardrail-function-spec]

| Field | Use |
| :--- | :--- |
| `processing_mode` | Required. `preprocessor`, `postprocessor` or `wrapprocessor`, passed to the trigger as its `type`. |
| `python_version` | Required. `PYTHON3_10` to `PYTHON3_14`. |
| `source` | Required. The code: `base64` (the source base64 encoded on one line) or `source` (a path or URI), with `lang: python`, `handler` and optionally `init_function`. |
| `requirements` | Python packages, as lines of a `requirements.txt`. |
| `image`, `base_image` | Optional images, chosen as for the [OpenInference Runtime](openinference.md). With the default configuration this runtime has images for `PYTHON3_10` to `PYTHON3_13` only: for `PYTHON3_14`, set `image` or `base_image`.[^python-base-runner] [^python-config] |

The modes, as the serverless processor defines them (third-party to core):[^serverless-readme]

- `preprocessor`: the handler gets the incoming request and returns it, changed or not, for the upstream service; a response with a status ends the call there.
- `postprocessor`: the handler gets the outgoing response and returns what the client receives.
- `wrapprocessor`: the handler gets both the request and the response.

The code core injects around the handler loads the project and the run, calls `init_function` (if set) with the run's `init_parameters`, then calls `handler` for each event and returns its result.[^guardrail-handler] How to write the handler with the SDK belongs to the SDK pages.

# Run it

1. Create a function of kind `guardrail` with the spec above.
2. Optional: build an image. Create a run of kind `guardrail+build:run` whose `spec.task` is `guardrail+build` and whose `spec.function` is `guardrail://<project>/<name>:<id>`, then perform `BUILD` and `RUN`. The build starts from `base_image`, or the image configured for `python_version`, adds `requirements` and the run's `instructions`, and names the image `<project>-<function>`, or after the repository of `image` when one is set. When the build run is `COMPLETED`, core writes the built image into the function's `spec.image`.[^guardrail-build-runner] [^guardrail-runtime]
3. Create a run of kind `guardrail+serve:run` whose `spec.task` is `guardrail+serve` and whose `spec.function` is `guardrail://<project>/<name>:<id>`. Core finds or creates the task; never create tasks.[^mcp-primer]
4. Perform `BUILD`, then `RUN`, as the run's state allows. The run then moves through `READY` and `PENDING` to `RUNNING` on its own: these states are transient, so wait and get the run again.
5. Perform `STOP` to stop the service (offered from `RUNNING`). `STOPPED` runs of this kind are not resumed: create a new run.[^run-states] [^run-fsm]

The serve run spec takes `init_parameters`, and the serve fields of the task: `replicas`, `service_type` (default `ClusterIP`), `service_name`, `resources`, `envs`, `secrets`, `volumes` and `profile`. Each secret named in `spec.secrets` becomes an environment variable of the container, named after the secret; core also sets `PROJECT_NAME` and `RUN_ID`.[^python-base-runner]

# Attach it to a service

When the guardrail run is `RUNNING`, core writes `status.service`, the Kubernetes service: for `ClusterIP` and `NodePort` services, `url` is `<service>.<namespace>:5051`. `aliases` lists `<function>-<service_name>` when the run sets `service_name`, and `<function>-latest` when the run uses the latest version of the function: a stable address across runs.[^service-processor] [^guardrail-serve-runner]

To place guardrails in front of a served model, the serving run (for example a `vllmserve-text+serve:run`) carries an extension of kind `envoygw` whose `spec.guardrails` lists the guardrail service URLs. When that run reaches `RUNNING`, core registers its service on the gateway (the AI gateway when the run has `status.openai`, a generic gateway otherwise), adds each guardrail as an external processor of that route, and writes `status.gatewayInfo`.[^gateway-extension-spec] [^gateway-processor] A URL without a scheme is read as `http://`. `describe` gives the schema of the extension.

The extension must be on the run when it reaches `RUNNING`: send it in the run's create request, in `extensions`, and core stores it with the run.[^extensions-aspect] An extension added to a run that is already `RUNNING` is not read. For the CLI, see run files in [CLI Runs](../cli/execution-and-runs.md).

# Examples

A guardrail that inspects incoming requests:

```yaml
kind: guardrail
name: pii-filter
project: my-project
spec:
  processing_mode: preprocessor
  python_version: PYTHON3_12
  source:
    lang: python
    handler: process
    init_function: init
    base64: <the source, base64 encoded on one line>
```

Its serve run, with a stable alias (`pii-filter-filter`) and a parameter for `init`:

```yaml
kind: guardrail+serve:run
project: my-project
spec:
  task: guardrail+serve
  function: guardrail://my-project/pii-filter:<function-id>
  service_name: filter
  init_parameters:
    threshold: 0.8
```

The `envoygw` extension in the run file of the serving run (`describe` gives its full schema):

```yaml
extensions:
  - kind: envoygw
    spec:
      guardrails:
        - pii-filter-filter.<namespace>:5051
```

# When it fails

A run that fails moves to `ERROR`; read `status.message` first.[^core-design] Then get the run's logs: each log names its container. The init container prepares the run, it is not the code: errors in `init_function` or `handler` are in the main container's log.[^mcp-primer]

| Symptom | Check |
| :--- | :--- |
| `No suitable image configuration found` | No image for `python_version`: set `image` or `base_image`. |
| The serving run has no `status.gatewayInfo` | The serving run carries no `envoygw` extension when it reaches `RUNNING` with a URL in `status.service`: core reads the extension at that moment. |
| Traffic passes unchanged | `processing_mode` matches the traffic to inspect: `preprocessor` sees requests only, `postprocessor` responses only. |

[^guardrail-function-spec]: GuardrailFunctionSpec
[^guardrail-runtime]: GuardrailRuntime
[^guardrail-serve-runner]: GuardrailServeRunner
[^guardrail-build-runner]: GuardrailBuildRunner
[^guardrail-context-builder]: GuardrailContextBuilder
[^guardrail-handler]: Guardrail handler template
[^python-base-runner]: PythonBaseRunner
[^python-config]: Python runtimes configuration
[^gateway-extension-spec]: Envoy gateway extension spec
[^gateway-processor]: Envoy gateway ServiceRunningProcessor
[^extensions-aspect]: Core extensions stored on create
[^service-processor]: K8sServiceProcessor
[^run-states]: BaseRunState
[^run-fsm]: RunFsmFactory
[^core-design]: Core design
[^mcp-primer]: MCP primer
[^serverless-readme]: DigitalHub serverless processor (third-party to core)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `guardrail`

Schema: `schemas/specs/function/guardrail.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  | Image used as base for building tasks |
| `spec.image` | string |  | Container image used for tasks |
| `spec.processing_mode` | enum: `preprocessor`, `postprocessor`, `wrapprocessor` | **yes** |  |
| `spec.python_version` | enum: `PYTHON3_10`, `PYTHON3_11`, `PYTHON3_12`, `PYTHON3_13`, `PYTHON3_14` | **yes** | Major version of language |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |
| `spec.source` | object (PythonSourceCode) | **yes** | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.init_function` | string |  | Name of the initializing function (optional) |
| `spec.source.lang` | enum: `python` |  | Language used for source code; default `"python"` |
| `spec.source.source` | string |  | Reference to source (path or URI) |

### Run kind `guardrail+build:run`

Schema: `schemas/specs/run/guardrail+build:run.json`. Its task kind is `guardrail+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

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

### Run kind `guardrail+serve:run`

Schema: `schemas/specs/run/guardrail+serve:run.json`. Its task kind is `guardrail+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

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
