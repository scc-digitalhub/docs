---
type: runtime
title: Python Runtime
description: Functions of kind python, run as Kubernetes jobs (python+job), as HTTP services (python+serve) or as container image builds (python+build); read it to write the function spec, create its runs, and check them when they fail.
tags: [reference, python, job, serve, build]
sources:
  - id: python-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/PythonRuntime.java
    title: PythonRuntime
  - id: python-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/specs/PythonFunctionSpec.java
    title: PythonFunctionSpec
  - id: python-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/python.json
    title: Function kind python, JSON schema
  - id: python-base-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseRunner.java
    title: PythonBaseRunner (images, requirements, environment)
  - id: python-runner-helper
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/runners/PythonRunnerHelper.java
    title: PythonRunnerHelper (source and context files)
  - id: python-job-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/job/PythonJobRunner.java
    title: PythonJobRunner
  - id: python-serve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/serve/PythonServeRunner.java
    title: PythonServeRunner
  - id: python-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseBuildRunner.java
    title: PythonBaseBuildRunner (generated Dockerfile)
  - id: python-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python.yml
    title: Python runtime configuration (default images)
  - id: python-entrypoint
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python/docker/entrypoint.sh
    title: Python runtime container entrypoint
  - id: python-serve-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python/docker/_serve_handler.py
    title: Python serve handler wrapper
  - id: builder-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-kaniko/src/main/resources/framework-kaniko.yml
    title: Image builder configuration (Kaniko, BuildKit)
  - id: service-status
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sServiceProcessor.java
    title: K8sServiceProcessor (status.service)
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: Run states and transitions
  - id: run-create
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: RunContextController (run create)
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

A function of kind `python` holds Python code and the settings of the image it runs in. The run kind decides what core does with it: call the handler once (`python+job`), serve it over HTTP (`python+serve`), or build an image with its requirements (`python+build`).

# Function spec

- `python_version` (required): `PYTHON3_10` to `PYTHON3_14`. It selects the default images.
- `source` (required): the code.
  - `base64`: the content of the Python file, base64 encoded on one line: code goes inline.[^mcp-primer]
  - `lang`: `python`.
  - `handler`: the name of the function to call.
  - `init_function`: for `python+serve`, a function called once when the service starts.
  - `source`: optional. Without a URI scheme it is the file name of the inline code (default `main.py`). With a scheme, it is a reference: the init container of the run fetches it into the working directory before the code starts, and an `oci://` reference is mounted as an image volume. Which schemes the init container can fetch depends on the init image configured in core.[^python-runner-helper]
- `requirements`: pip requirement lines. They are installed when the container starts, together with the platform packages (`digitalhub[full]`, `digitalhub-runtime-python`) when the image is not one of the prebuilt runtime images. Installing at start is core's default setting.[^python-base-runner]
- `image`: an image to run instead of the default. A completed `python+build` run writes it.
- `base_image`: a plain Python image to start from. Core mounts the runtime's serverless layer into it at `/opt/nuclio`.

The image of a job or service is, in order: `image`; else `base_image` with the serverless layer; else the prebuilt runtime image of `python_version` (by default `ghcr.io/scc-digitalhub/digitalhub-serverless/python-runtime:<version>-latest`, set in core's configuration).[^python-config]

The spec never changes from outside: update leaves it as is, and a new spec is a new version, created with the same name. Core's own processing can update it: when a build completes, core writes the built image into `spec.image` of the same version.

# Task kinds and run kinds

| Task kind | Run kind | What RUN starts |
| :--- | :--- | :--- |
| `python+job` | `python+job:run` | a Kubernetes Job that calls the handler once, then completes |
| `python+serve` | `python+serve:run` | a Kubernetes Deployment and Service; the handler answers each HTTP request on port 8080 |
| `python+build` | `python+build:run` | a Kubernetes Job that builds a container image with the requirements |

The relations are declared by core: see [Choosing a Runtime](choosing-a-runtime.md) and the `# Schema` section below.

Jobs and services run the Nuclio processor (`/opt/nuclio/processor`) inside the run's own pod, with a job trigger or an HTTP trigger: there is no Nuclio platform deployment. Core writes the entrypoint, a wrapper handler, the processor configuration, `requirements.txt` and the code into `/shared`, the working directory, and sets `PROJECT_NAME` and `RUN_ID` in the environment.[^python-job-runner]

## python+job

The handler receives the run's `inputs` (store keys) and `parameters` as arguments by name. How to write the handler, and what the SDK passes to it, is in [Handler Authoring](../sdk/handler-authoring.md). When the run is built, core records a `consumes` relationship from the run to each input.[^python-runtime]

## python+serve

`init_function` is called once at start with the run's `init_parameters`; `handler` is called for each request.[^python-serve-handler] Run fields:

- `replicas`: number of pods;
- `service_type`: `ClusterIP` (default), `NodePort`, `LoadBalancer`, `ExternalName`;
- `service_name`: adds a service named after the function and this name. When the function version is the latest, core also adds an alias service for `<function>-latest`.

While the run is `RUNNING`, `status.service` holds the service name, namespace, ports and URL (`<service>.<namespace>:8080` for `ClusterIP`), and `aliases` the URLs of the other services.[^service-status] The run stays `RUNNING` until it is stopped.

## python+build

RUN starts a build job: Kaniko by default, or BuildKit, as core is configured.[^builder-config] The generated Dockerfile:[^python-build-runner]

1. starts from `base_image`, else from the prebuilt runtime image of `python_version`, adding the serverless layer when it is not the prebuilt image;
2. runs each line of the run's `instructions` as a shell command (`RUN`), as root;
3. installs the requirements, copies the code into `/shared`, and switches to the runtime user.

The image is named after the project and the function (or after `image` without its tag, when set), in the registry and with the prefix configured in core for builds, and tagged from the run id. When the build run completes, core writes the image into `spec.image` of the same function version. Runs built after that use it; runs already built keep the spec they were built with.[^python-runtime]

# Running a function

1. Create the function. To change the code, create a new version with the same name.
2. Create a run whose `kind` is the run kind, `spec.task` its task kind, and `spec.function` the function as `python://<project>/<name>:<id>` (not the store key). Core finds or creates the task: never create tasks.[^mcp-primer]
3. Perform the actions the run's state allows:[^run-states]
   - `BUILD`, from `CREATED`: merges the function, task and run specs into the run spec. It builds no image.
   - `RUN`, from `CREATED` or `BUILT`: the runtime produces the Kubernetes resources and the run moves to `READY`. Core then moves it through `PENDING` and `RUNNING`, and a job to `COMPLETED`.
   - `STOP`, from `RUNNING`: the run moves to `STOP`, then `STOPPED`.
   - `RESUME` is not offered: this runtime does not support it.

`READY`, `PENDING`, `RUNNING` and `STOP` are transient: core leaves them on its own, so wait and get the run again. The actions of a kind and the states they start from are served by `describe`. Read the run's state before each action: a run created through core's REST run-create endpoint (rather than MCP `create`) may already have been built and run.[^run-create]

# Examples

A function with inline code:

```yaml
kind: python
name: filter-scores
metadata:
  description: Filter rows by score threshold
spec:
  python_version: PYTHON3_12
  requirements:
    - pandas>=2.0.0
  source:
    lang: python
    handler: process_data
    base64: <main.py, base64 encoded on one line>
```

A job run of it:

```yaml
kind: python+job:run
spec:
  task: python+job
  function: python://my-project/filter-scores:<id>
  inputs:
    raw_data: store://my-project/dataitem/table/raw-scores:<id>
  parameters:
    threshold: 0.75
  resources:
    cpu: "1"
    mem: 2Gi
  envs:
    - name: PYTHONUNBUFFERED
      value: "1"
```

A service of a function whose `source` sets `init_function`:

```yaml
kind: python+serve:run
spec:
  task: python+serve
  function: python://my-project/predict:<id>
  init_parameters:
    model_key: store://my-project/model/sklearn/classifier:<id>
  replicas: 1
  service_type: ClusterIP
```

An image build; job and service runs built after it completes use the image:

```yaml
kind: python+build:run
spec:
  task: python+build
  function: python://my-project/filter-scores:<id>
```

# When a run fails

- Read `status.message` of the run, then its logs: each log names its container. The init container prepares the run (context files, references in `source.source`); it is not the code.[^mcp-primer]
- `Init failed: Error installing requirements` in the main container: a requirement does not install. Fix `requirements` in a new version, or build an image with `python+build`.
- Empty logs from Python code usually mean buffered output: set `PYTHONUNBUFFERED=1` in `spec.envs`.
- Secrets: name project secrets in `spec.secrets`; core sets each one in the environment under its name. Never write values in `envs`. Platform credentials are already in the environment.
- A `python+build` run in `ERROR`: read the logs of the build job; the registry and the builder are core's configuration.
- A service with no URL: `status.service` is filled while the run is `RUNNING`.

See also [Run](../entities/run.md), [Function](../entities/function.md) and [Troubleshooting](../management/troubleshooting.md).

[^mcp-primer]: Core primer for agents
[^python-runner-helper]: PythonRunnerHelper (source and context files)
[^python-base-runner]: PythonBaseRunner (images, requirements, environment)
[^python-config]: Python runtime configuration (default images)
[^python-job-runner]: PythonJobRunner
[^python-runtime]: PythonRuntime
[^python-serve-handler]: Python serve handler wrapper
[^service-status]: K8sServiceProcessor (status.service)
[^builder-config]: Image builder configuration (Kaniko, BuildKit)
[^python-build-runner]: PythonBaseBuildRunner (generated Dockerfile)
[^run-states]: Run states and transitions
[^run-create]: RunContextController (run create)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `python`

Schema: `schemas/specs/function/python.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  | Image used as base for building tasks |
| `spec.image` | string |  | Container image used for tasks |
| `spec.python_version` | enum: `PYTHON3_10`, `PYTHON3_11`, `PYTHON3_12`, `PYTHON3_13`, `PYTHON3_14` | **yes** | Major version of language |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |
| `spec.source` | object (PythonSourceCode) | **yes** | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.init_function` | string |  | Name of the initializing function (optional) |
| `spec.source.lang` | enum: `python` |  | Language used for source code; default `"python"` |
| `spec.source.source` | string |  | Reference to source (path or URI) |

### Run kind `python+build:run`

Schema: `schemas/specs/run/python+build:run.json`. Its task kind is `python+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.init_parameters` | map<string, serializable> |  |  |
| `spec.inputs` | map<string, string> |  | Input elements |
| `spec.instructions` | array<string> |  |  |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `python+job:run`

Schema: `schemas/specs/run/python+job:run.json`. Its task kind is `python+job`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.init_parameters` | map<string, serializable> |  |  |
| `spec.inputs` | map<string, string> |  | Input elements |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `python+serve:run`

Schema: `schemas/specs/run/python+serve:run.json`. Its task kind is `python+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.init_parameters` | map<string, serializable> |  |  |
| `spec.inputs` | map<string, string> |  | Input elements |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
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
