---
type: sdk
title: Python SDK Overview
description: What the DigitalHub Python SDK (`digitalhub`) is for, its packages and the version that works with core 0.16.1, and what the environment of a run gives to code that uses it; read it before writing Python code for runs or notebooks.
tags: [overview, sdk, python, packages, versions, environment]
sources:
  - id: sdk-pyproject
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/pyproject.toml
    title: SDK package metadata and extras
  - id: sdk-runtimes
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/factory/utils.py
    title: SDK discovery of runtime packages
  - id: sdk-client-config
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/stores/client/common/config.py
    title: SDK client configuration (API levels, configuration file)
  - id: sdk-api-check
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/stores/client/http/response.py
    title: SDK check of core's API level
  - id: sdk-env
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/stores/client/common/enums.py
    title: SDK configuration and credential variables
  - id: sdk-context
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/context/context.py
    title: SDK run context
  - id: core-api-level
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/config/ApplicationProperties.java
    title: Core API level
  - id: core-python-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python.yml
    title: Python runtime images and dependencies
  - id: core-python-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseRunner.java
    title: Python runtime runner (images, requirements, environment)
  - id: core-k8s-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sBaseFramework.java
    title: Kubernetes framework (run secret with configurations and credentials)
  - id: core-k8s-helper
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/kubernetes/K8sBuilderHelper.java
    title: Kubernetes builder helper (core endpoint and namespace)
  - id: core-access-credentials
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/authorization/src/main/java/it/smartcommunitylabdhub/authorization/providers/AccessCredentials.java
    title: Core access credentials
  - id: providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Providers design
  - id: runtime-packages
    resource: https://pypi.org/project/digitalhub-runtime-python/0.16.0/
    title: digitalhub-runtime-python 0.16.0 (with digitalhub-runtime-container and digitalhub-runtime-modelserve 0.16.0)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

# What the SDK is for

The Python SDK, the `digitalhub` package (`import digitalhub as dh`), is a library for Python code that works with
core from two places:

- **Inside runs.** The handler of a `python` function receives the project, the run and its inputs as SDK objects,
  reads data, and logs its outputs and metrics through the SDK. See [Python Handlers](handler-authoring.md) and
  [Data, Models and Metrics](data-models-and-metrics.md). The source of a `hera` workflow uses a pipeline DSL built on
  the SDK: see [Workflow Pipeline DSLs](workflow-pipelines-dsl.md).
- **In notebooks**, where a person or an agent works with a project interactively: see
  [Notebook SDK Reference](interactive-sdk-reference.md).

The SDK calls core's API: what it creates, reads and runs are the objects of the core model, described in
[the entity pages](../entities/overview.md). Core's other clients have other purposes: the CLI is a terminal client,
MCP gives core's tools to agents, and the console is the web interface for people.

# Packages

| Package | What it adds |
| :--- | :--- |
| `digitalhub` | The library: projects and entities, reading and logging data, models and artifacts, metrics, runs. |
| `digitalhub[full]` | The extras `pandas`, `polars`, `mlcroissant` and `huggingface_hub`. Each is also an extra of its own (`pandas`, `polars`, `mlcroissant`, `huggingface`). |
| `digitalhub-runtime-python` | The kinds `python`, `guardrail` and `openinference`: create and run their functions, read their runs (outputs, results, service calls), and the `@handler` decorator. |
| `digitalhub-runtime-container` | The kind `container`. |
| `digitalhub-runtime-modelserve` | The model serving kinds (`sklearnserve`, `mlflowserve`, `huggingfaceserve`, `vllmserve-*`, `kubeai-*`). |

`digitalhub` supports Python 3.10 to 3.14[^sdk-pyproject]. It finds the runtime packages installed next to it by
their module name, `digitalhub_runtime_*`[^sdk-runtimes]: to create or run a function of a kind from the SDK, the
runtime package of that kind must be installed. The list of kinds per runtime package comes from the 0.16.0 releases
of those packages[^runtime-packages].

```bash
pip install "digitalhub[full]" digitalhub-runtime-python
```

## Versions

Core declares an **API level** derived from its version, major × 13 + minor: core 0.16.1 has level 16[^core-api-level].
The SDK of the 0.16 line accepts levels 16 to 20: against a core outside that range it fails with "Backend API level
not supported.", and it warns when core's level is higher than its own (16)[^sdk-api-check][^sdk-client-config]. With
core 0.16.1, use 0.16 releases of `digitalhub` and of the runtime packages.

# The environment of a run

Code running inside a run does not configure the SDK: core puts what it needs in the environment of the container.

- **Core and the run.** Every container gets `DHCORE_ENDPOINT` and `DHCORE_NAMESPACE`[^core-k8s-helper]. Python runs
  also get `PROJECT_NAME` and `RUN_ID`[^core-python-runner].
- **Platform configurations and credentials.** Core adds the platform configurations (endpoints, buckets, regions)
  and the credentials of the run owner to every run[^providers]. On Kubernetes they reach the container as environment
  variables, with upper-case names, through a secret created for the run[^core-k8s-framework]: core's tokens as
  `DHCORE_ACCESS_TOKEN`, `DHCORE_REFRESH_TOKEN` and the other `DHCORE_*` variables[^core-access-credentials], and the
  credentials of the platform's stores (S3, database). The SDK reads the same variable names[^sdk-env].
- **Project secrets** named in the run's `spec.secrets` are environment variables named after the secret, in the same
  run secret[^core-python-runner][^core-k8s-framework]. Never put secret values in a spec: see
  [Secret Entity](../entities/secret.md).
- **The run context.** When `RUN_ID` is set, the SDK attaches itself to that run: every entity the code logs gets a
  `produced_by` relationship to the run[^sdk-context].

In `python` runs the SDK and `digitalhub-runtime-python` are always present: the default images, one per
`python_version`, contain them, and with `spec.image` or `spec.base_image` core adds them (`digitalhub[full]`,
`digitalhub-runtime-python`, unpinned unless the operator configures otherwise) to the requirements it
installs[^core-python-config][^core-python-runner].

# Outside a run

In a notebook or a script, the SDK reads its configuration and credentials from the same environment variables, or
from the configuration file `~/.dhcore.ini` (another path in `DH_CONFIG`), which holds one or more profiles; switch
profile with `dh.set_current_profile(<name>)`[^sdk-client-config][^sdk-env].

[^sdk-pyproject]: SDK package metadata and extras
[^sdk-runtimes]: SDK discovery of runtime packages
[^runtime-packages]: digitalhub-runtime-python 0.16.0 (with digitalhub-runtime-container and digitalhub-runtime-modelserve 0.16.0)
[^core-api-level]: Core API level
[^sdk-api-check]: SDK check of core's API level
[^sdk-client-config]: SDK client configuration (API levels, configuration file)
[^core-k8s-helper]: Kubernetes builder helper (core endpoint and namespace)
[^core-python-runner]: Python runtime runner (images, requirements, environment)
[^providers]: Providers design
[^core-k8s-framework]: Kubernetes framework (run secret with configurations and credentials)
[^core-access-credentials]: Core access credentials
[^sdk-env]: SDK configuration and credential variables
[^sdk-context]: SDK run context
[^core-python-config]: Python runtime images and dependencies
