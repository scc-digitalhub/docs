---
type: runtime
title: Container Runtime
description: Functions of kind container, which run an existing container image as a Kubernetes job (container+job), a service (container+serve) or a deployment without a service (container+deploy), or build an image (container+build); read it to write the function spec, create its runs, and check them when they fail.
tags: [reference, container, docker, job, serve, deploy, build]
sources:
  - id: container-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/ContainerRuntime.java
    title: ContainerRuntime
  - id: container-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/specs/ContainerFunctionSpec.java
    title: ContainerFunctionSpec
  - id: container-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/container.json
    title: Function kind container, JSON schema
  - id: container-job-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/job/ContainerJobRunner.java
    title: ContainerJobRunner
  - id: container-serve-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/serve/ContainerServeRunner.java
    title: ContainerServeRunner
  - id: container-deploy-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/deploy/ContainerDeployRunner.java
    title: ContainerDeployRunner
  - id: container-build-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-container/src/main/java/it/smartcommunitylabdhub/runtime/container/build/ContainerBuildRunner.java
    title: ContainerBuildRunner (generated Dockerfile)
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
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

A function of kind `container` runs a container image as it is, with no wrapper around it. Use it for an existing image, a web application, a binary or a worker; for Python code, the [Python runtime](python.md) adds the handler and the SDK.

# Function spec

- `image`: the image that jobs, services and deployments run. A completed `container+build` run writes it.
- `command`: a string, overriding the entrypoint of the image. Its arguments are `args`, a list in the run spec.
- `image_pull_policy`: `IfNotPresent`, `Always` or `Never`.
- `base_image`: the image a build starts from, when `source` is not a Dockerfile.
- `source`: optional files.
  - `source.source` with a URI scheme: the init container of the run fetches it into the working directory before the container starts.
  - `source.source` without a scheme, with `base64`: a file of that name, with that content, written into the working directory.
  - `lang: dockerfile` with `base64`: the Dockerfile of a `container+build` run.[^container-build-runner]

The spec never changes from outside: update leaves it as is, and a new spec is a new version, created with the same name. Core's own processing can update it: when a build completes, core writes the built image into `spec.image` of the same version.[^container-runtime]

# Task kinds and run kinds

| Task kind | Run kind | What RUN starts |
| :--- | :--- | :--- |
| `container+job` | `container+job:run` | a Kubernetes Job, which completes when the container exits |
| `container+serve` | `container+serve:run` | a Kubernetes Deployment and Service |
| `container+deploy` | `container+deploy:run` | a Kubernetes Deployment, with no Service |
| `container+build` | `container+build:run` | a Kubernetes Job that builds an image |

The relations are declared by core: see [Choosing a Runtime](choosing-a-runtime.md) and the `# Schema` section below.

Every run sets `PROJECT_NAME` and `RUN_ID` in the environment, adds the run's `envs`, and sets each project secret named in `secrets` as an environment variable of that name. `resources.disk` adds a scratch volume of that size at `/shared`. `fs_group`, `run_as_user` and `run_as_group` set the security context of the pod.[^container-job-runner]

## container+serve

Run fields: `replicas`, `service_ports` (each with `port` and `target_port`), `service_type` (`ClusterIP` by default, `NodePort`, `LoadBalancer`, `ExternalName`) and `service_name`, which adds a service named after the function and this name. When the function version is the latest, core also adds an alias service for `<function>-latest`.[^container-serve-runner]

While the run is `RUNNING`, `status.service` holds the service name, namespace, ports and URL (`<service>.<namespace>:<port>` for `ClusterIP`), and `aliases` the URLs of the other services.[^service-status] The run stays `RUNNING` until it is stopped.

## container+deploy

A Deployment with `replicas` pods and no Service: for workers that call out and serve nothing. The run stays `RUNNING` until it is stopped.[^container-deploy-runner]

## container+build

RUN starts a build job: Kaniko by default, or BuildKit, as core is configured.[^builder-config] The Dockerfile is:[^container-build-runner]

- the function's `source` when its `lang` is `dockerfile`;
- otherwise `FROM <base_image>`, then `COPY . /shared` and `WORKDIR /shared`;
- followed by the run's `instructions`, each a full Dockerfile instruction (`RUN pip install flask`); a line that does not start with an instruction keyword fails RUN. By default only `FROM`, `RUN`, `CMD`, `EXPOSE`, `ENV`, `ADD`, `COPY`, `ENTRYPOINT`, `USER`, `WORKDIR`, `ARG` and `HEALTHCHECK` are kept; others are dropped.

The result must start with `FROM`, or RUN fails. The image is named after the project and the function (or after `image` without its tag, when set), in the registry and with the prefix configured in core for builds, and tagged from the run id. When the build run completes, core writes the image into `spec.image` of the same function version; runs built after that use it.[^container-runtime]

# Running a function

1. Create the function. To change it, create a new version with the same name.
2. Create a run whose `kind` is the run kind, `spec.task` its task kind, and `spec.function` the function as `container://<project>/<name>:<id>` (not the store key). Core finds or creates the task: never create tasks.[^mcp-primer]
3. Perform the actions the run's state allows:[^run-states]
   - `BUILD`, from `CREATED`: merges the function, task and run specs into the run spec. It builds no image.
   - `RUN`, from `CREATED` or `BUILT`: the runtime produces the Kubernetes resources and the run moves to `READY`. Core then moves it through `PENDING` and `RUNNING`, and a job or a build to `COMPLETED`.
   - `STOP`, from `RUNNING`: the run moves to `STOP`, then `STOPPED`.
   - `RESUME` is not offered: this runtime does not support it.

`READY`, `PENDING`, `RUNNING` and `STOP` are transient: core leaves them on its own, so wait and get the run again. The actions of a kind and the states they start from are served by `describe`. Read the run's state before each action: a run created through core's REST run-create endpoint (rather than MCP `create`) may already have been built and run.[^run-create]

# Examples

A web application:

```yaml
kind: container
name: streamlit-dashboard
metadata:
  description: Analytics dashboard
spec:
  image: ghcr.io/my-org/streamlit-dashboard:1.0.0
  image_pull_policy: Always
  command: streamlit
```

Served on port 80 of its service:

```yaml
kind: container+serve:run
spec:
  task: container+serve
  function: container://my-project/streamlit-dashboard:<id>
  args: ["run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
  replicas: 1
  service_type: ClusterIP
  service_ports:
    - port: 80
      target_port: 8501
  envs:
    - name: STREAMLIT_SERVER_HEADLESS
      value: "true"
  secrets:
    - DB_PASSWORD
  resources:
    cpu: "1"
    mem: 2Gi
```

A batch job of another function:

```yaml
kind: container+job:run
spec:
  task: container+job
  function: container://my-project/my-batch-container:<id>
  args: ["--input", "/shared/in.parquet", "--output", "/shared/out.parquet"]
  resources:
    cpu: "2"
    mem: 4Gi
    disk: 10Gi
```

An image built from a base image and instructions:

```yaml
kind: container
name: api-image
spec:
  base_image: python:3.12-slim
```

```yaml
kind: container+build:run
spec:
  task: container+build
  function: container://my-project/api-image:<id>
  instructions:
    - RUN pip install --no-cache-dir fastapi uvicorn
```

# When a run fails

- Read `status.message` of the run, then its logs: each log names its container. The init container prepares the run (files from `source`); it is not the image.[^mcp-primer]
- A job, service or deployment needs `image` in the function, or a completed build of it.
- `args` belong to the run spec; `command` is a single string in the function spec.
- A build fails at RUN when the Dockerfile does not start with `FROM`: set `base_image`, or a Dockerfile in `source`. A failed build job has its error in the logs; the registry and the builder are core's configuration.
- Secrets: name project secrets in `spec.secrets`, never write values in `envs`. Platform credentials are already in the environment.
- A service with no URL: `status.service` is filled while the run is `RUNNING`.

See also [Run](../entities/run.md), [Function](../entities/function.md) and [Troubleshooting](../management/troubleshooting.md).

[^container-build-runner]: ContainerBuildRunner (generated Dockerfile)
[^container-runtime]: ContainerRuntime
[^container-job-runner]: ContainerJobRunner
[^container-serve-runner]: ContainerServeRunner
[^service-status]: K8sServiceProcessor (status.service)
[^container-deploy-runner]: ContainerDeployRunner
[^builder-config]: Image builder configuration (Kaniko, BuildKit)
[^mcp-primer]: Core primer for agents
[^run-states]: Run states and transitions
[^run-create]: RunContextController (run create)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `container`

Schema: `schemas/specs/function/container.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  | Image used as base for building tasks |
| `spec.command` | string |  | Override command executed in image |
| `spec.image` | string |  | Container image used for tasks |
| `spec.image_pull_policy` | enum: `IfNotPresent`, `Always`, `Never` |  | Policy for image pulling |
| `spec.source` | object (SourceCode_SourceCodeLanguages_) |  | Source code |
| `spec.source.base64` | string |  | Source code |
| `spec.source.handler` | string |  | Name of the handler function |
| `spec.source.lang` | enum: `python`, `java`, `javascript`, `typescript`, `dockerfile`, `markdown`, `html`, `json`, `sql`, `css`, `yaml`, `text`, `sh` |  | Language used for source code |
| `spec.source.source` | string |  | Reference to source (path or URI) |

### Run kind `container+build:run`

Schema: `schemas/specs/run/container+build:run.json`. Its task kind is `container+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.instructions` | array<string> |  | Instructions executed as RUN during build stage |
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

### Run kind `container+deploy:run`

Schema: `schemas/specs/run/container+deploy:run.json`. Its task kind is `container+deploy`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.fs_group` | integer |  | File System group ID |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.replicas` | integer |  | Number of replicas for the current task |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.run_as_group` | integer |  | Group ID for the container |
| `spec.run_as_user` | integer |  | User ID for the container |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `container+job:run`

Schema: `schemas/specs/run/container+job:run.json`. Its task kind is `container+job`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.fs_group` | integer |  | File System group ID |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.run_as_group` | integer |  | Group ID for the container |
| `spec.run_as_user` | integer |  | User ID for the container |
| `spec.secrets` | array<string> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `container+serve:run`

Schema: `schemas/specs/run/container+serve:run.json`. Its task kind is `container+serve`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.args` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.fs_group` | integer |  | File System group ID |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.replicas` | integer |  | Number of replicas for the current task |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.run_as_group` | integer |  | Group ID for the container |
| `spec.run_as_user` | integer |  | User ID for the container |
| `spec.secrets` | array<string> |  |  |
| `spec.service_name` | string |  | Name of the service exposed |
| `spec.service_ports` | array<object (CorePort)> |  | Define ports mapping for the service |
| `spec.service_type` | enum: `ExternalName`, `ClusterIP`, `NodePort`, `LoadBalancer` |  | Select the type used for service definition; default `"ClusterIP"` |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

<!-- END GENERATED: spec-reference -->
