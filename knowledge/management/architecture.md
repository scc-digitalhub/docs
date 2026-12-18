---
type: platform
title: Platform Architecture
description: The parts of the DigitalHub platform (core, its clients, Kubernetes frameworks, storage providers) and how the objects of the core model relate; read it first to place any other page.
tags: [overview, explanation, architecture, core, kubernetes]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: runtimes-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/runtimes-design.md
    title: Runtimes design
  - id: frameworks-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/frameworks-design.md
    title: Frameworks design
  - id: triggers-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/triggers-design.md
    title: Triggers design
  - id: providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Providers design
  - id: auth
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/auth.md
    title: Authentication and identity
  - id: frameworks
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/frameworks
    title: Core frameworks (k8s, argo, ray, kaniko)
  - id: kaniko-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-kaniko/src/main/resources/framework-kaniko.yml
    title: Image build framework configuration
  - id: providers-code
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/providers
    title: Core providers
  - id: container-images
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-container-images/src/main/java/it/smartcommunitylabdhub/containerimages/ContainerImagesBuildProcessor.java
    title: Container image registration after builds
  - id: relationships
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-relationships/src/main/java/it/smartcommunitylabdhub/relationships/RelationshipName.java
    title: Relationship names
  - id: run-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/lifecycle/states/BaseRunState.java
    title: Run state transitions
  - id: run-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractFunctionBaseRuntime.java
    title: Run build (task lookup and creation)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
---

# Parts of the platform

```text
  clients          console (people)   MCP (agents)   CLI (terminal)   SDK (code in runs, notebooks)
                        \                 |               |                /
                         +-------- core API and MCP, core tokens ---------+
                                          |
  core             projects and their objects: specs validated per kind,
                   states driven by a state machine per kind, runs built by runtimes,
                   triggers, files, logs, metrics, relationships, credentials
                                          |
  execution        Kubernetes, through frameworks: jobs, deployments, services, custom resources,
                   Argo Workflows, Ray, image builds (Kaniko or BuildKit)
                                          |
  storage          object store (s3://), databases (sql://), Trino, the image registry
```

## Core

Core is the control plane. It keeps every project and its objects, and is the only component that changes them:

- each object has an entity type, a kind, `metadata`, `spec` and `status`; the spec is built from the declaration of its kind and validated on create and update[^core-design];
- each kind has a state machine: states change only through actions performed on the object, or through what core observes (a Kubernetes job finishing)[^core-design];
- runtimes turn functions and workflows into runs; frameworks execute them on Kubernetes ([Runtimes](#runtimes-and-frameworks));
- core issues its own tokens and builds the credentials each run receives ([Governance and Security](governance-and-security.md))[^auth].

## Clients

Clients call core; each has its own purpose and none stands in for another:

- **Console**: the web interface for people.
- **MCP**: core's tools for agents, served by core itself at `/mcp`[^auth].
- **CLI**: a terminal client of core ([CLI overview](../cli/overview.md)).
- **SDK**: a Python library for code running inside runs and in notebooks ([SDK overview](../sdk/overview.md)).

The pages of this knowledge base describe operations on the core model (create, get, list, update, delete, perform an action, and the logs, metrics, relationships and files of an object); each client performs them in its own way.

## Runtimes and frameworks

A **runtime** declares the kinds of a function or workflow, of its tasks and of its runs, builds the run spec, and builds a **runnable** for each command (`RUN`, `STOP`, `RESUME`, `DELETE`)[^runtimes-design]. A **framework** executes runnables on Kubernetes and reports what it observes back to core[^frameworks-design]. Core ships these frameworks[^frameworks]:

| Framework | Executes |
| :--- | :--- |
| Kubernetes (`framework-k8s`) | jobs, deployments, services, and custom resources (for example KubeAI models) |
| Argo (`framework-argo`) | Argo Workflows, for the pipelines of the `hera` and `kfp` workflows |
| Ray (`framework-ray`) | Ray jobs and services as KubeRay resources (`ray.io`) |
| Image build (`framework-kaniko`) | container image builds with Kaniko (default) or BuildKit, chosen by the platform configuration[^kaniko-config] |

The model-serving runtimes (`sklearnserve`, `mlflowserve`, `huggingfaceserve`, `vllmserve`) run server images as Kubernetes deployments with services; the images are defaults of the platform configuration, not separate platforms to install. See [Choosing a Runtime](../runtimes/choosing-a-runtime.md) for the kinds of each runtime.

## Storage and services

Providers plug external services into core: each gives a **configuration** (where the service is, public, the same for every user) and **credentials** (per identity)[^providers]. Core ships providers for S3-compatible object stores, databases (temporary database users), Trino, and the image registry; others cover logs, metrics, search and messaging[^providers-code]. Every run receives the platform configuration and the credentials of its owner in its environment[^providers].

# The core model

Every object belongs to a project; `project` is always part of the address[^primer].

| Object | Role |
| :--- | :--- |
| [Project](../entities/project.md) | The root: owns its objects, its files under `<store>/<project>/`, and its secrets[^core-design]. |
| [Function](../entities/function.md), [Workflow](../entities/workflow.md) | Executables: what to run. The kind names the runtime (`python`, `container`, `hera`, ...). Versioned. |
| [Task](../entities/task.md) | How to run an executable: a task kind declares the executable kind it belongs to. Core finds or creates the task when a run needs it; tasks are not created by hand[^primer]. |
| [Run](../entities/run.md) | One execution: its kind declares its task kind and executable kind. It has at most one runnable, executed by a framework[^core-design]. |
| [Trigger](../entities/trigger.md) | A producer of runs: on a schedule (`scheduler`) or on a state of another object (`lifecycle`), it creates a run from a template[^triggers-design]. |
| [Artifact](../entities/artifact.md), [Dataitem](../entities/dataitem.md), [Model](../entities/model.md) | Data registered by path (`s3://`, `https://`, `sql://`), with files uploaded into the project's store[^primer]. Versioned. |
| [Secret](../entities/secret.md) | A named value of the project, injected into runs that name it in `spec.secrets`; the value is never in a spec. |
| Container image | An image registered by core when a build run completes; the run's `status.outputs.image` holds its key[^container-images]. Versioned. |

Kinds are related by declaration, not by name: the schema of a kind names its parent (`of`), and the run kinds of an executable kind are its children[^core-design]. Read them with `describe`, in the `# Schema` section of each page, or in [Choosing a Runtime](../runtimes/choosing-a-runtime.md).

Objects are linked by relationships: `produced_by`, `consumes`, `run_of`, `step_of` (the runs started by a pipeline run)[^relationships]. Get the relationships of a run to see what it consumed and produced.

# How a run executes

1. Create a run whose spec names the task kind (`spec.task`) and the function (`spec.function`) or workflow (`spec.workflow`); see [Keys and Lifecycle](keys-and-lifecycle.md) for the reference forms. The run starts in `CREATED`.
2. Perform `BUILD`: core finds the task of that kind for the function, or creates it, and the runtime merges the function, task and run specs into the run spec. The run is `BUILT`[^run-builder].
3. Perform `RUN`: the runtime builds the runnable, core adds the platform configuration and the owner's credentials, and the framework creates the Kubernetes resources. When the run needs files (its code, generated configuration), an init container prepares them before the main container starts[^frameworks].
4. Core follows the run on its own (`READY`, `PENDING`, `RUNNING`) up to `COMPLETED` or `ERROR`, collecting logs per container and status. On `COMPLETED` or `ERROR` it removes the Kubernetes resources; the logs stay in core[^run-states].

The states, actions and their meaning are in [Keys and Lifecycle](keys-and-lifecycle.md); the Kubernetes fields of a run in [Kubernetes Resources](kubernetes-resources.md); what to do when a run fails in [Troubleshooting](troubleshooting.md).

[^primer]: Core MCP primer
[^core-design]: Core design
[^runtimes-design]: Runtimes design
[^frameworks-design]: Frameworks design
[^triggers-design]: Triggers design
[^providers]: Providers design
[^auth]: Authentication and identity
[^frameworks]: Core frameworks (k8s, argo, ray, kaniko)
[^kaniko-config]: Image build framework configuration
[^providers-code]: Core providers
[^container-images]: Container image registration after builds
[^relationships]: Relationship names
[^run-states]: Run state transitions
[^run-builder]: Run build (task lookup and creation)
