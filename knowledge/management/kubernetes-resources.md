---
type: platform
title: Kubernetes Resources
description: The Kubernetes fields of task and run specs (resources, profile, volumes, envs, secrets, security context, replicas and service exposure) as core applies them; read it when sizing a run, mounting storage or exposing a service.
tags: [reference, kubernetes, resources, profile, volumes, envs, secrets, services]
sources:
  - id: k8s-objects
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/objects
    title: Kubernetes spec objects (CoreResource, CoreVolume, CoreEnv, CorePort)
  - id: k8s-task-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/base/K8sFunctionTaskBaseSpec.java
    title: Kubernetes task spec base
  - id: k8s-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sBaseFramework.java
    title: Kubernetes framework (resources, profiles, envs, secrets, claims)
  - id: k8s-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/kubernetes/K8sBuilderHelper.java
    title: Kubernetes builder (volumes, resources, names)
  - id: k8s-job
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sJobFramework.java
    title: Kubernetes job framework
  - id: k8s-serve
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sServeFramework.java
    title: Kubernetes serve framework
  - id: k8s-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/resources/framework-k8s.yml
    title: Kubernetes framework default configuration
  - id: k8s-template
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/processors/K8sTemplateProcessor.java
    title: Profile values merged into run specs
  - id: profiles-endpoint
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/controller/ProfilesEndpoint.java
    title: Profiles endpoint
  - id: service-status
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/model/K8sServiceInfo.java
    title: Service status
  - id: python-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/PythonRuntime.java
    title: Python runtime (spec merge, secrets)
  - id: secret-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-secret/src/main/java/it/smartcommunitylabdhub/secrets/SecretServiceImpl.java
    title: Secret service
  - id: runtimes-code
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/runtimes
    title: Core runtimes (runners, ports)
  - id: schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs
    title: Core JSON schemas
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer
  - id: providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Providers design
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
---

# Where the fields go

The Kubernetes fields belong to **task** kinds; a run spec embeds the spec of its task kind, so the same fields are set on the run. Functions and workflows do not have them[^schemas]. When core builds a run, a value in the run spec wins over the task's, and the task fills what the run leaves out[^python-runtime].

| Field | Kinds |
| :--- | :--- |
| `resources`, `profile`, `envs`, `secrets`, `volumes` | the task kinds of every runtime, except the KubeAI kinds, which take only `profile`, `envs` (run) and `secrets` (run) |
| `replicas` | the serve kinds (not the KubeAI ones), `container+deploy`, `ray+job` |
| `service_type`, `service_name` | the serve kinds (not the KubeAI ones) |
| `service_ports` | `container+serve`, `servicegraph+serve` |
| `run_as_user`, `run_as_group`, `fs_group` | `container+job`, `container+serve`, `container+deploy` |

The `# Schema` section of each runtime page lists the exact fields of each kind. There are no fields for node selectors, tolerations, affinity or runtime classes: a [profile](#profile) sets them.

# Examples

A `python+job` run with resources, a volume, variables and a secret:

```yaml
kind: python+job:run
spec:
  task: python+job
  function: python://my-project/train:<id>
  resources:
    cpu: "2"
    mem: 8Gi
  volumes:
    - volume_type: persistent_volume_claim
      name: cache
      mount_path: /mnt/cache
      spec:
        size: 20Gi
  envs:
    - name: PYTHONUNBUFFERED
      value: "1"
  secrets:
    - HF_TOKEN
```

A `container+serve` run exposing a port:

```yaml
kind: container+serve:run
spec:
  task: container+serve
  function: container://my-project/web:<id>
  replicas: 2
  service_type: ClusterIP
  service_ports:
    - port: 80
      target_port: 8501
```

# Resources

`resources` has four optional fields, `cpu`, `mem`, `gpu`, `disk`, each a string matching `^\d+([a-zA-Z]+)?$`: an integer with an optional unit, such as `"500m"`, `"2"`, `"4Gi"`[^k8s-objects]. A fraction such as `"0.5"` is rejected: write `"500m"`.

Each value is a **request**; core derives the limits[^k8s-framework]:

| Field | Request | Limit |
| :--- | :--- | :--- |
| `cpu` | `cpu` | the platform's CPU limit when configured, otherwise equal to the request |
| `mem` | `memory` | the request times the platform's memory toleration (default `1.1`) |
| `gpu` | the platform's GPU resource (default `nvidia.com/gpu`) | equal to the request |

Without a value, the platform defaults apply (`100m` CPU and `256Mi` memory in the default configuration)[^k8s-config]. A profile's requests and limits replace those of the spec[^k8s-framework].

`disk` is not a container limit: in the runtimes that support it, it becomes an ephemeral volume of that size mounted at `/shared`[^k8s-builder]. Every run has a `/shared` folder, shared with its init container: a small `emptyDir` unless a volume of the run is mounted there[^k8s-framework].

# Profile

`profile` names a template defined by the platform administrators[^k8s-framework]. Get the profiles of a platform from `/.well-known/k8s-profiles`, each with its id, name, description and resources[^profiles-endpoint]. A profile can set:

- resource requests and limits, which replace the spec's;
- node selectors, tolerations, affinity, runtime class and priority class;
- volumes and labels;
- for services, the service type and ports;
- values of the run spec for given run kinds, merged into the run when it is built[^k8s-template].

Without `profile`, the template with id `default` applies when the platform defines one. A profile that does not exist fails the run with `Template <profile> not found`[^k8s-framework].

# Volumes

`volumes` is a list of objects with `volume_type`, `name` and `mount_path` (required) and `spec`, a map of strings[^k8s-objects]. Any volume accepts `spec.subPath`, the folder of the volume to mount[^k8s-builder].

| `volume_type` | What core does | `spec` keys |
| :--- | :--- | :--- |
| `persistent_volume_claim` | creates a claim for the run (`ReadWriteOnce`), named `v-<run id>-<name>`; it is deleted with the run's resources | `size` (default `2Gi`), `storage_class` |
| `ephemeral` | a generic ephemeral volume (`ReadWriteOnce`), removed with the pod | `size`, `storageClass` |
| `empty_dir` | an `emptyDir`; its medium is set by the platform, not by the spec | `sizeLimit` (default `128Mi`) |
| `shared_volume` | mounts an existing claim of the namespace that carries the label `dhcore/project=<project>` | `claimName` (default: the volume name) |
| `workflow_volume` | creates a claim named `claimName`, with the platform's access mode (default `ReadWriteMany`) | `claimName`, `size`, `storage_class` |
| `image` | mounts the content of a container image | `image` |

Defaults come from the platform configuration[^k8s-config]. A `shared_volume` whose claim does not exist fails the run, and so does a claim of another project (`Shared volume project mismatch`)[^k8s-job]. Config maps and Kubernetes secrets can not be mounted as volumes[^k8s-builder].

```yaml
volumes:
  - volume_type: shared_volume
    name: datasets
    mount_path: /mnt/datasets
    spec:
      claimName: team-datasets
  - volume_type: empty_dir
    name: scratch
    mount_path: /tmp/scratch
    spec:
      sizeLimit: 1Gi
```

# Environment

## Variables

`envs` is a list of `{name, value}`; both are non-empty strings, so quote numbers and booleans (`value: "4"`)[^k8s-objects].

Core also sets variables of its own[^k8s-framework]:

- `DHCORE_ENDPOINT`, `DHCORE_NAMESPACE`, and the variables of the config maps the platform shares with every run. A variable of `envs` with one of these names is ignored.
- The platform configuration (endpoints, buckets, ...) and the credentials of the run's owner (S3, database, core), from the providers[^providers]. They reach the containers through a Kubernetes Secret created for the run, with the [secrets](#secrets) of the spec.
- In most runtimes, `PROJECT_NAME` and `RUN_ID`[^runtimes-code].

Read the platform settings and credentials from the environment: they are already there in every run, so do not copy them into `envs` or secrets[^primer].

## Secrets

`secrets` lists the names of secrets of the project. Never write secret values in `envs` or anywhere else in a spec[^primer].

For each name, core reads the value through the secret's provider and puts it in a Kubernetes Secret created for the run, exposed to the containers as an environment variable[^k8s-framework]. The variable is named after the key in the secret's `spec.path` (`secret://<key>`)[^secret-service]. The platform configuration and credentials take precedence over a secret with the same variable name. See [Secret Entity](../entities/secret.md) to create secrets and set their values.

## Security context

The container kinds take `run_as_user`, `run_as_group` and `fs_group`, integers of at least `1`[^schemas]. Other runtimes set the user of their images themselves. See [Governance and Security](governance-and-security.md) for the platform's own rules.

# Services

A serve run creates a Kubernetes deployment and a service[^k8s-serve]:

- `replicas`: the number of pods, at least `1`;
- `service_type`: `ClusterIP`, `NodePort`, `LoadBalancer` or `ExternalName`. Without it, the platform's type applies (`NodePort` in the default configuration)[^k8s-config];
- `service_name`: a name for the service;
- `service_ports` (`container+serve`, `servicegraph+serve`): a list of `port`, `target_port` and `app_protocol` (`http`, `www`, `openinference_v2`, `openai`). Ports without both numbers are skipped[^k8s-serve].

The other runtimes set their ports themselves[^runtimes-code]:

| Kinds | Ports |
| :--- | :--- |
| `python+serve` | `8080` |
| `sklearnserve+serve`, `mlflowserve+serve` | `8080` (HTTP), `8081` (gRPC) |
| `huggingfaceserve+serve` | `8080`, `8081` |
| `openinference+serve`, `tvm+serve` | `8080` (HTTP), `9000` (gRPC) |
| `vllmserve-text+serve`, `vllmserve-pooling+serve`, `vllmserve-speech+serve` | `8000` |
| `guardrail+serve` | `5051` |
| `servicegraph+serve` | `8080`, plus `service_ports` |

When the service is up, the run's `status.service` holds its name, type, ports and `url`/`urls`[^service-status].

[^k8s-objects]: Kubernetes spec objects (CoreResource, CoreVolume, CoreEnv, CorePort)
[^k8s-framework]: Kubernetes framework (resources, profiles, envs, secrets, claims)
[^k8s-builder]: Kubernetes builder (volumes, resources, names)
[^k8s-job]: Kubernetes job framework
[^k8s-serve]: Kubernetes serve framework
[^k8s-config]: Kubernetes framework default configuration
[^k8s-template]: Profile values merged into run specs
[^profiles-endpoint]: Profiles endpoint
[^service-status]: Service status
[^python-runtime]: Python runtime (spec merge, secrets)
[^secret-service]: Secret service
[^runtimes-code]: Core runtimes (runners, ports)
[^schemas]: Core JSON schemas
[^primer]: Core MCP primer
[^providers]: Providers design
