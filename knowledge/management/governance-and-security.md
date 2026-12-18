---
type: platform
title: Governance and Security
description: The rules core enforces on names, secrets, credentials, access to projects and workloads; read it before naming objects, handling credentials or sharing a project.
tags: [reference, governance, security, naming, secrets, authorization]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer
  - id: keys
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/Keys.java
    title: Name patterns
  - id: entities
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/entities
    title: Entity classes (name constraints)
  - id: secret-model
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/models/secret/Secret.java
    title: Secret model
  - id: k8s-builder
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/kubernetes/K8sBuilderHelper.java
    title: Kubernetes names and volumes
  - id: secret-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-secret/src/main/java/it/smartcommunitylabdhub/secrets/SecretServiceImpl.java
    title: Secret service
  - id: secret-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/secret/secret.json
    title: Secret spec schema
  - id: secret-api
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/controllers/v1/context/SecretContextController.java
    title: Secret API
  - id: providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Providers design
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design
  - id: auth
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/auth.md
    title: Authentication and identity
  - id: entity-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseEntityController.java
    title: Entity API (forced update)
  - id: k8s-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sBaseFramework.java
    title: Kubernetes framework (security context, registry secret)
  - id: k8s-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/resources/framework-k8s.yml
    title: Kubernetes framework default configuration
  - id: schemas
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs
    title: Core JSON schemas
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:12:49Z }
---

# Names

Names with lowercase letters, digits and hyphens are safe everywhere[^primer]. Core checks each name against the pattern of its entity type[^entities][^keys]:

| Entity | Allowed names |
| :--- | :--- |
| Project | `^[a-z0-9-]+$`, 2 to 38 characters |
| Function, workflow, secret, run | `^[a-zA-Z0-9._+-]+$` |
| Artifact, dataitem, model, container image, trigger | letters and digits of any script, spaces, `.` `_` `~` `!` `$` `'` `(` `)` `+` `,` `;` `=` `@` and dashes; not `.` or `..`, and no `__` |

A run without a name gets a generated one[^entities].

Names end up in other places, with their own limits:

- **Keys.** The key lowercases the name, writes runs of whitespace as `__` and percent-encodes `! $ ' ( ) + , ; = @` ([Keys and Lifecycle](keys-and-lifecycle.md)). Two names that differ only in case get the same key.
- **Kubernetes.** Core writes the project and the function name into labels of the run's resources: it lowercases them and drops every character outside `a-z`, `0-9` and `-`. A value longer than 62 characters after that fails the run with `Name exceeds max length`[^k8s-builder].

# Secrets

- **No values in specs.** Name the project's secrets in `spec.secrets`; never write secret values in `spec.envs`, parameters or code[^primer].
- **Where values live.** A secret object has `spec.path` (`secret://<key>`) and `spec.provider` (`kubernetes`, the only one)[^secret-schema]. The object holds no value: the provider keeps the values of a project in one Kubernetes Secret, `proj-secrets-<project>`, and core reads them when a run needs them[^secret-service]. The spec of a secret never changes after create; deleting a secret also clears its value[^secret-service].
- **Who can read them.** Reading and writing secret values is a project operation, open to the project's members and to admins[^secret-api].
- **Platform credentials.** Runs already receive the platform configuration and credentials (S3, databases, core) in their environment: never copy them into secrets or specs[^primer]. Configurations are public and the same for everyone; credentials belong to an identity[^providers].
- **Whose credentials.** A run receives the credentials of its owner, never those of whoever performs an action on it. Some runtimes (Hera and KFP pipelines) set restricted credentials of their own[^providers].
- **No secret mounts.** Kubernetes secrets and config maps can not be mounted as volumes of a run[^k8s-builder].

See [Secret Entity](../entities/secret.md) to create secrets and set their values.

# Access

Core authenticates every call and authorizes it against the caller's roles and the token's scopes[^auth]:

- **Projects.** Calls inside a project require a role on that project (`<project>:ROLE_USER` or `<project>:ROLE_ADMIN`) or the global `ROLE_ADMIN`. The owner of a project has `<project>:ROLE_ADMIN`; sharing a project gives `<project>:ROLE_USER`.
- **Project administration.** Updating or deleting a project, and managing its shares, require the owner or an admin. Any user can list projects and create one; users who are not members see a project without its `spec` and `status`.
- **Scopes.** A token may be restricted to reads (`api:read`) or to some projects (`project:<name>`); `mcp` gives access to the MCP server. Only interactive logins can manage tokens (`tokens`). Scopes only restrict: they never add roles.
- **Owners.** Every operation on an existing object runs on behalf of its owner, after the caller is authorized: runs, callbacks and asynchronous work use the owner's identity and credentials[^core-design].
- **Forced updates.** Replacing the spec of an object with a forced update is allowed only to its owner or an admin[^entity-controller].

# Workloads

- **Users.** The container kinds accept `run_as_user`, `run_as_group` and `fs_group` only as integers of at least `1`: not root[^schemas]. A platform can also force every container to run as non-root, with all capabilities dropped and no privilege escalation; its seccomp profile is `RuntimeDefault` by default[^k8s-framework][^k8s-config].
- **Resources.** Runs without `resources` get the platform defaults; a profile chosen by the administrators can replace requests and limits ([Kubernetes Resources](kubernetes-resources.md)).
- **Shared storage.** A `shared_volume` mounts only a claim labelled with the run's project ([Kubernetes Resources](kubernetes-resources.md)).
- **Images.** The only image pull secret core attaches to pods is the platform's registry secret; a spec can not add one[^k8s-framework].

# Metadata

`metadata.labels` is a free list of strings and `metadata.description` free text: core imposes no label scheme. Use them to describe objects; core does not act on them.

[^primer]: Core MCP primer
[^keys]: Name patterns
[^entities]: Entity classes (name constraints)
[^k8s-builder]: Kubernetes names and volumes
[^secret-service]: Secret service
[^secret-schema]: Secret spec schema
[^secret-api]: Secret API
[^providers]: Providers design
[^core-design]: Core design
[^auth]: Authentication and identity
[^entity-controller]: Entity API (forced update)
[^k8s-framework]: Kubernetes framework (security context, registry secret)
[^k8s-config]: Kubernetes framework default configuration
[^schemas]: Core JSON schemas
