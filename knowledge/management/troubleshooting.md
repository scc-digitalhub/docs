---
type: platform
title: Troubleshooting
description: Runbook for runs in ERROR and operations core rejects, from a run's status, logs per container, metrics and relationships to the causes core reports for rejected specs, failed builds and failed pods.
tags: [how-to, troubleshooting, errors, logs, status, build]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: frameworks-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/frameworks-design.md
    title: Frameworks design
  - id: metrics
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/metrics.md
    title: Entity metrics
  - id: exception-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/exceptions/CustomExceptionHandler.java
    title: API error responses
  - id: entity-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/services/BaseEntityServiceImpl.java
    title: Entity service
  - id: lifecycle-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseLifecycleEntityController.java
    title: Actions API
  - id: run-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/service/RunEntityServiceImpl.java
    title: Run service
  - id: run-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/runtime-base/src/main/java/it/smartcommunitylabdhub/runtimes/base/AbstractFunctionBaseRuntime.java
    title: Run build (task lookup and creation)
  - id: secret-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-secret/src/main/java/it/smartcommunitylabdhub/secrets/SecretServiceImpl.java
    title: Secret service
  - id: k8s-processors
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors
    title: Kubernetes status and log processors
  - id: k8s-monitor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/monitor/K8sJobMonitor.java
    title: Kubernetes job monitor (error messages)
  - id: k8s-job
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sJobFramework.java
    title: Kubernetes job framework (init container, shared volumes)
  - id: k8s-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sBaseFramework.java
    title: Kubernetes framework (profiles, limits)
  - id: k8s-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/kubernetes/K8sBuilderHelper.java
    title: Kubernetes builder (names)
  - id: k8s-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/resources/framework-k8s.yml
    title: Kubernetes framework default configuration
  - id: builder-tool
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/core-builder-tool/builder-tool.sh
    title: Init container (context fetch)
  - id: kaniko-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-kaniko/src/main/resources/framework-kaniko.yml
    title: Image build framework configuration
  - id: python-build
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseBuildRunner.java
    title: Python image build (Dockerfile)
  - id: python-entrypoint
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python/docker/entrypoint.sh
    title: Python runtime entrypoint
  - id: container-images
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-container-images/src/main/java/it/smartcommunitylabdhub/containerimages/ContainerImagesBuildProcessor.java
    title: Container image registration after builds
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
---

# Two kinds of failure

- **A rejected operation** writes nothing. Core answers with an error (`status`, `message`); fix the call and retry[^primer].
- **An object in `ERROR`** was written and then failed: a step of its lifecycle acted on the outside world and could not complete. Work from that object; do not create it again to retry the same call[^primer][^core-design].

# A run in ERROR

Read the run in this order:

1. **Status.** Get the run and read `status.message`: core writes there the error of the step that failed[^core-design]. When a container of a job, deployment or service has terminated with an error, the message holds `Container error:`, with the exit code and reason of the container (for example `OOMKilled`), followed by the last lines of its log[^k8s-monitor]. For runs executed on Kubernetes, the status may also hold `pods` (the pods and their containers), `events` (the Kubernetes events) and `k8s` (the Kubernetes objects)[^k8s-processors]. A status has no schema: read it as it comes[^primer].
2. **Logs.** Get the run's logs. There is one log per container, and each names its pod and container in its `extensions`[^primer][^k8s-processors]:
   - the init container, `init-container-<run id>`, prepares the run (fetches the code, writes the configuration). Its log explains fetch failures; it is not the user's code[^k8s-job][^builder-tool].
   - the main container runs the code: the traceback or the server's error is there.
   Logs stay with the run after its Kubernetes resources are removed. Empty logs from Python code usually mean buffered output: set `PYTHONUNBUFFERED=1` in `spec.envs`[^primer].
3. **Metrics.** Get the run's metrics: the series the code logged, merged with `status.metrics`[^metrics].
4. **Relationships.** Get the run's relationships: what it consumed and what it produced[^primer]. The runs started by a pipeline run are related to it by `step_of` and live by themselves: when a pipeline fails, read the step run that failed[^frameworks-design].
5. **References.** Get the function or workflow named in `spec.function` or `spec.workflow`, and the objects of `spec.inputs`, and check their `status.state`: the latest version is not necessarily `READY`[^primer].

A run in `ERROR` can only be deleted. Fix the cause (a new function version, other resources), then create a new run.

A run that stays in a transient state (`READY`, `PENDING`, `RUNNING`) is still progressing: wait and get it again[^primer]. A service run stays `RUNNING` until it is stopped.

# Rejected operations

Core answers `400` when the request is invalid, `404` when an object does not exist, `501` when the operation is not supported, and `500` on an internal error[^exception-handler]. The `message` says what was wrong. Messages core returns:

| Message | Cause |
| :--- | :--- |
| `invalid kind` | the kind is not a kind of that entity type; check `describe` and the `# Schema` section of the page[^entity-service] |
| a validation error naming a field | the spec does not match the schema of its kind: a missing required field, a value outside its pattern or enum (for example `resources.cpu: "0.5"`, or an `envs` value that is not a non-empty string)[^entity-service] |
| `name already exists with different kind` | a versioned object of that name exists with another kind[^entity-service] |
| `invalid or missing project` | the project does not exist[^run-service] |
| `spec: missing task` | a run without `spec.task`[^run-service] |
| `project mismatch` | `spec.task` names another project[^run-service] |
| `invalid or missing path in spec` | a secret whose `spec.path` is not `secret://<key>`[^secret-service] |
| `Action <name> not supported for <kind>` | the kind has no such action: list its actions[^lifecycle-controller] |
| `Invalid transition from state <state> ...` | the action is not possible from the current state: get the object, compare with the states of its actions[^core-design] |

# Build errors of a run

`BUILD` resolves the references of the run. When it fails the run moves to `ERROR` with the cause in `status.message`[^core-design]:

| Message | Cause |
| :--- | :--- |
| `Run spec must reference a specific task or function` | neither a task id nor `spec.function` (or `spec.workflow`) with `spec.task`[^run-builder] |
| `Function ID mismatch between task and run spec` | `spec.task` points to a task of another function version[^run-builder] |
| `runtime error building run spec` | the function, workflow or task named in the spec does not exist, or core could not create the task of that kind[^run-builder] |

The form of each reference is in [Keys and Lifecycle](keys-and-lifecycle.md).

# Execution errors

Core sends each command (`RUN`, `STOP`, `RESUME`, `DELETE`) to Kubernetes through a framework. Server errors (5xx, 429) are retried with backoff until a timeout; any other refusal fails the command at once and the run moves to `ERROR` (a failed cleanup of a finished run is ignored)[^frameworks-design].

| Message or symptom | Cause and fix |
| :--- | :--- |
| `Template <profile> not found` | `spec.profile` names a profile the platform does not define; list the profiles ([Kubernetes Resources](kubernetes-resources.md))[^k8s-framework] |
| `Shared volume project mismatch` | a `shared_volume` claim that belongs to another project[^k8s-job] |
| `Name exceeds max length` | a name used in Kubernetes is longer than 62 characters once sanitized ([Governance and Security](governance-and-security.md))[^k8s-builder] |
| pod `OOMKilled` | the container passed its memory limit, which is the `resources.mem` request times the platform's toleration (default `1.1`) unless a profile sets it: raise `resources.mem` or pick a larger profile[^k8s-framework][^k8s-config] |
| pod pending for lack of CPU, memory or GPU | the cluster has no node for the requested `resources` or profile: request less, or another profile |
| image pull errors | the image does not exist, or is in a registry the cluster can not pull from |
| a service run restarting | the server fails at start: read the main container's log |
| `Init failed: Error installing requirements from <file>` | Python runtime: a package of `spec.requirements` could not be installed when the container started[^python-entrypoint]; see [Python Runtime](../runtimes/python.md) |

# Image build failures

An image build is a run of a build task kind that builds a container image (for example `python+build`, `container+build`, `mlflowserve+build`), executed by Kaniko or BuildKit as the platform configures[^kaniko-config]. When it completes with an image not registered yet, core registers a container image and writes its key in `status.outputs.image`[^container-images]. When it fails, the build container's log holds the output of the build.

For `python+build`, core writes the Dockerfile itself[^python-build]:

1. `FROM` the function's `base_image`, or the platform's image for its `python_version`;
2. the variables of `spec.envs`, as build arguments and image variables;
3. each entry of `instructions` as a `RUN` instruction, run as root;
4. the installation of `spec.requirements`;
5. the code, then the switch to the runtime's user.

Write each instruction as a shell command, without `RUN`:

```yaml
kind: python+build:run
spec:
  task: python+build
  function: python://my-project/train:<id>
  instructions:
    - apt-get update && apt-get install -y gcc libpq-dev
```

A failed instruction or requirement shows in the log as the failed step of the build.

[^primer]: Core MCP primer
[^core-design]: Core design
[^frameworks-design]: Frameworks design
[^metrics]: Entity metrics
[^exception-handler]: API error responses
[^entity-service]: Entity service
[^lifecycle-controller]: Actions API
[^run-service]: Run service
[^run-builder]: Run build (task lookup and creation)
[^secret-service]: Secret service
[^k8s-processors]: Kubernetes status and log processors
[^k8s-monitor]: Kubernetes job monitor (error messages)
[^k8s-job]: Kubernetes job framework (init container, shared volumes)
[^k8s-framework]: Kubernetes framework (profiles, limits)
[^k8s-builder]: Kubernetes builder (names)
[^k8s-config]: Kubernetes framework default configuration
[^builder-tool]: Init container (context fetch)
[^kaniko-config]: Image build framework configuration
[^python-build]: Python image build (Dockerfile)
[^python-entrypoint]: Python runtime entrypoint
[^container-images]: Container image registration after builds
