---
type: runtime
title: Flower Runtime
description: Federated learning with Flower through three function kinds, flower-server (SuperLink), flower-client (SuperNode) and flower-app (a training run on a federation); read it to write their specs, create their runs in order, and check them when they fail.
tags: [reference, flower, federated-learning, training, deploy, build]
sources:
  - id: flower-server-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/server/FlowerServerRuntime.java
    title: FlowerServerRuntime
  - id: flower-server-deploy
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/server/FlowerServerDeployRunner.java
    title: FlowerServerDeployRunner
  - id: flower-server-build
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/server/FlowerServerBuildRunner.java
    title: FlowerServerBuildRunner
  - id: flower-client-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/client/FlowerClientRuntime.java
    title: FlowerClientRuntime
  - id: flower-client-deploy
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/client/FlowerClientDeployRunner.java
    title: FlowerClientDeployRunner
  - id: flower-client-run-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/client/specs/FlowerClientRunSpec.java
    title: FlowerClientRunSpec
  - id: flower-app-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/app/FlowerAppRuntime.java
    title: FlowerAppRuntime
  - id: flower-app-train
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/app/FlowerAppTrainRunner.java
    title: FlowerAppTrainRunner
  - id: flower-source
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/java/it/smartcommunitylabdhub/runtime/flower/model/FlowerSourceCode.java
    title: FlowerSourceCode (fab_source)
  - id: flower-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/resources/runtime-flower.yml
    title: Flower runtime configuration (images, TLS)
  - id: flower-scripts
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-flower/src/main/resources/runtime-flower/docker
    title: Flower entrypoints (server.sh, client.sh, app.sh)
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
  - id: mcp-primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core primer for agents
  - id: flower-docs
    resource: https://flower.ai/docs/framework/
    title: Flower framework documentation
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:19:45Z }
---

The Flower runtime runs [Flower](https://flower.ai/) federated learning with three function kinds:

- `flower-server`: the SuperLink, which coordinates the federation;
- `flower-client`: a SuperNode, which holds local data and connects to a SuperLink;
- `flower-app`: a Flower app (a ServerApp and a ClientApp), run on a federation.

The images come from core's configuration, by default Flower 1.20: `flwr/superlink`, `flwr/supernode` and `flwr/clientapp` (`1.20.0-py3.12-ubuntu24.04`).[^flower-config]

# Function specs

`flower-server` and `flower-client`:

- `image`: the image to run instead of the default. A completed build writes it.
- `base_image`: the image a build starts from, instead of the default.
- `requirements`: Python packages, written as the dependencies of a `pyproject.toml` that the container installs at start.[^flower-server-deploy]

`flower-app`:

- `fab_source`: the code of the app.[^flower-source]
  - `serverbase64` and `clientbase64`: the server and client Python files, base64 encoded on one line. Core writes them as `server.py` and `client.py`.
  - `serverapp` and `clientapp`: the names of the ServerApp and ClientApp objects in those files.
  - `source`: optional, a reference with a URI scheme, fetched by the init container into the working directory.
- `requirements`: the dependencies of the app.

When both `serverbase64` and `clientbase64` are set, core writes the `pyproject.toml` of the app, with the app's components, its dependencies, the run's `parameters` as its configuration, and the federation.[^flower-app-train] The `image` and `base_image` of a `flower-app` function are in its schema, but a training run uses the runner image of core's configuration.

The spec never changes from outside: update leaves it as is, and a new spec is a new version, created with the same name. Core's own processing can update it: when the build of a server or client function completes, core writes the built image into `spec.image` of the same version.

# Task kinds and run kinds

| Function kind | Task kind | Run kind | What RUN starts |
| :--- | :--- | :--- | :--- |
| `flower-server` | `flower-server+deploy` | `flower-server+deploy:run` | a Kubernetes Deployment and Service running `flower-superlink` |
| `flower-server` | `flower-server+build` | `flower-server+build:run` | a Kubernetes Job that builds a SuperLink image |
| `flower-client` | `flower-client+deploy` | `flower-client+deploy:run` | a Kubernetes Deployment running `flower-supernode`, with no Service |
| `flower-client` | `flower-client+build` | `flower-client+build:run` | a Kubernetes Job that builds a SuperNode image |
| `flower-app` | `flower-app+train` | `flower-app+train:run` | a Kubernetes Job that submits the app with `flwr run` |

The relations are declared by core: see [Choosing a Runtime](choosing-a-runtime.md) and the `# Schema` section below.

## flower-server+deploy

One replica, with a `ClusterIP` service exposing ports 9091, 9092 and 9093.[^flower-server-deploy] Flower's SuperLink serves SuperNodes on the Fleet API (9092) and `flwr run` on the Exec API (9093).[^flower-docs] While the run is `RUNNING`, `status.service` holds the service name, namespace and the URL of each port; when the function version is the latest, an alias service for `<function>-latest` is listed in `aliases`.[^service-status]

Run fields:

- `insecure`: `true` runs without TLS. Otherwise, when core has a Flower CA configured, the server generates its certificate, signed by that CA, for its service names; without a CA in core's configuration it runs without TLS.
- `auth_public_keys`: the public keys of the SuperNodes allowed to connect.

## flower-client+deploy

Run fields:[^flower-client-run-spec]

- `superlink` (required at RUN): the address of the SuperLink's Fleet API, for example the host and port 9092 from the server run's `status.service`;
- `root_certificates`: the CA certificate (PEM content) for TLS; without it, the SuperNode connects without TLS;
- `private_key_secret`, `public_key_secret`: names of the project secrets holding the SuperNode's key pair, for authentication. Both must exist;
- `node_config`: a map passed to the SuperNode as its node configuration (`key=value` pairs);
- `isolation`: `subprocess` (default) or `process`.

## flower-app+train

Run fields: `superlink` (the address of the SuperLink's Exec API), `root_certificates` (without them, `insecure`), `federation` (default `core-federation`) and `parameters`. The job runs `flwr run` on the app and the federation; when Flower accepts the run, the job writes the Flower run id into `status.flwr_run_id`, then runs `flwr log` on it.[^flower-scripts]

## Builds

`flower-server+build` and `flower-client+build` start a build job: Kaniko by default, or BuildKit, as core is configured.[^builder-config] The Dockerfile starts from `base_image` or the default image, installs a `pyproject.toml` with `flwr[rest]` and the requirements, runs each line of the run's `instructions` as a shell command, and sets the entrypoint to `flower-superlink` or `flower-supernode`. When the build completes, core writes the image into `spec.image` of the same function version; deploy runs built after that use it.[^flower-server-build]

# Running a federation

1. Create the `flower-server` function and a `flower-server+deploy:run` run; wait for `RUNNING` and read `status.service`.
2. Create a `flower-client` function per node, and a `flower-client+deploy:run` run each, with `superlink` set to the server.
3. Create the `flower-app` function and a `flower-app+train:run` run with `superlink` set to the server's Exec API.

Each run names its task kind in `spec.task` and its function in `spec.function` as `<kind>://<project>/<name>:<id>` (not the store key). Core finds or creates the task: never create tasks.[^mcp-primer] Then perform the actions the run's state allows:[^run-states]

- `BUILD`, from `CREATED`: merges the function, task and run specs into the run spec. It builds no image.
- `RUN`, from `CREATED` or `BUILT`: core starts the Kubernetes resources and the run moves to `READY`, then on its own to `PENDING` and `RUNNING`. Training and build jobs end in `COMPLETED`; server and client deployments stay `RUNNING`.
- `STOP`, from `RUNNING`: the run moves to `STOP`, then `STOPPED`. Stop the clients and the server when the federation is no longer needed.
- `RESUME` is not offered: this runtime does not support it.

`READY`, `PENDING`, `RUNNING` and `STOP` are transient: core leaves them on its own, so wait and get the run again. The actions of a kind and the states they start from are served by `describe`. Read the run's state before each action: a run created through core's REST run-create endpoint (rather than MCP `create`) may already have been built and run.[^run-create]

# Examples

The server, deployed without TLS:

```yaml
kind: flower-server
name: fl-server
spec:
  requirements:
    - torch
```

```yaml
kind: flower-server+deploy:run
spec:
  task: flower-server+deploy
  function: flower-server://my-project/fl-server:<id>
  insecure: true
```

A client:

```yaml
kind: flower-client
name: fl-client-1
spec:
  requirements:
    - torch
```

```yaml
kind: flower-client+deploy:run
spec:
  task: flower-client+deploy
  function: flower-client://my-project/fl-client-1:<id>
  superlink: <server service>.<namespace>:9092
  node_config:
    partition-id: 0
    num-partitions: 2
```

The training:

```yaml
kind: flower-app
name: fl-train-app
spec:
  requirements:
    - torch
  fab_source:
    serverapp: app
    clientapp: app
    serverbase64: <server.py, base64 encoded on one line>
    clientbase64: <client.py, base64 encoded on one line>
```

```yaml
kind: flower-app+train:run
spec:
  task: flower-app+train
  function: flower-app://my-project/fl-train-app:<id>
  superlink: <server service>.<namespace>:9093
  parameters:
    num-server-rounds: 3
```

Create each function before its run.

# When a run fails

- Read `status.message` of the run, then its logs: each log names its container. The init container prepares the run (entrypoint, `pyproject.toml`, certificates); it is not Flower.[^mcp-primer]
- `Error installing requirements from pyproject.toml` in a server or client: a requirement does not install. Fix `requirements` in a new version, or build an image.
- A client run in `ERROR` at `RUN` with `Superlink is required`: set `superlink`. With `Public key secret not found` or `Private key secret not found`: create both project secrets, or name neither.
- A client that does not connect: check the address and port against the server's `status.service`, and that TLS settings match on both sides (`insecure` on the server, `root_certificates` on the client).
- A training run that fails before `status.flwr_run_id` is set: Flower refused the run; its error is in the job's log.

See also [Run](../entities/run.md), [Function](../entities/function.md), [Secret](../entities/secret.md) and [Troubleshooting](../management/troubleshooting.md).

[^flower-config]: Flower runtime configuration (images, TLS)
[^flower-server-deploy]: FlowerServerDeployRunner
[^flower-source]: FlowerSourceCode (fab_source)
[^flower-app-train]: FlowerAppTrainRunner
[^flower-docs]: Flower framework documentation
[^service-status]: K8sServiceProcessor (status.service)
[^flower-client-run-spec]: FlowerClientRunSpec
[^flower-scripts]: Flower entrypoints (server.sh, client.sh, app.sh)
[^builder-config]: Image builder configuration (Kaniko, BuildKit)
[^flower-server-build]: FlowerServerBuildRunner
[^mcp-primer]: Core primer for agents
[^run-states]: Run states and transitions
[^run-create]: RunContextController (run create)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Function kind `flower-app`

Schema: `schemas/specs/function/flower-app.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  |  |
| `spec.fab_source` | object (FlowerSourceCode) |  | Source code |
| `spec.fab_source.clientapp` | string |  |  |
| `spec.fab_source.clientbase64` | string |  | Client Source Code |
| `spec.fab_source.serverapp` | string |  |  |
| `spec.fab_source.serverbase64` | string |  | Server Source Code |
| `spec.fab_source.source` | string |  |  |
| `spec.image` | string |  |  |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |

### Run kind `flower-app+train:run`

Schema: `schemas/specs/run/flower-app+train:run.json`. Its task kind is `flower-app+train`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.federation` | string |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.local_execution` | boolean |  |  |
| `spec.parameters` | map<string, serializable> |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.root_certificates` | string |  |  |
| `spec.secrets` | array<string> |  |  |
| `spec.superlink` | string |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

## Function kind `flower-server`

Schema: `schemas/specs/function/flower-server.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  |  |
| `spec.image` | string |  |  |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |

### Run kind `flower-server+build:run`

Schema: `schemas/specs/run/flower-server+build:run.json`. Its task kind is `flower-server+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.auth_public_keys` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.insecure` | boolean |  |  |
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

### Run kind `flower-server+deploy:run`

Schema: `schemas/specs/run/flower-server+deploy:run.json`. Its task kind is `flower-server+deploy`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.auth_public_keys` | array<string> |  |  |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.insecure` | boolean |  |  |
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

## Function kind `flower-client`

Schema: `schemas/specs/function/flower-client.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.base_image` | string |  |  |
| `spec.image` | string |  |  |
| `spec.requirements` | array<string> |  | List of requirements (formatted as requirements.txt) |

### Run kind `flower-client+build:run`

Schema: `schemas/specs/run/flower-client+build:run.json`. Its task kind is `flower-client+build`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.instructions` | array<string> |  |  |
| `spec.isolation` | enum: `process`, `subprocess` |  | default `"subprocess"` |
| `spec.local_execution` | boolean |  |  |
| `spec.node_config` | map<string, serializable> |  |  |
| `spec.private_key_secret` | string |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.public_key_secret` | string |  |  |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.root_certificates` | string |  |  |
| `spec.secrets` | array<string> |  |  |
| `spec.superlink` | string |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

### Run kind `flower-client+deploy:run`

Schema: `schemas/specs/run/flower-client+deploy:run.json`. Its task kind is `flower-client+deploy`: the `spec` of a run holds the fields of the task kind and of the run kind.

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.envs` | array<object (CoreEnv)> |  |  |
| `spec.function` | string | **yes** | Static reference to function; minLength 1 |
| `spec.isolation` | enum: `process`, `subprocess` |  | default `"subprocess"` |
| `spec.local_execution` | boolean |  |  |
| `spec.node_config` | map<string, serializable> |  |  |
| `spec.private_key_secret` | string |  |  |
| `spec.profile` | string |  | Select a profile to leverage a pre-configured template |
| `spec.public_key_secret` | string |  |  |
| `spec.resources` | object (CoreResource) |  |  |
| `spec.resources.cpu` | string |  | Number of cores; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.disk` | string |  | Size of scratch disk; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.gpu` | string |  | Number of GPU units; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.resources.mem` | string |  | Amount of RAM; pattern `^\d+([a-zA-Z]+)?$` |
| `spec.root_certificates` | string |  |  |
| `spec.secrets` | array<string> |  |  |
| `spec.superlink` | string |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.volumes` | array<object (CoreVolume)> |  |  |

<!-- END GENERATED: spec-reference -->
