---
type: entity
title: Secret Entity
description: Project secrets - how a secret is created and its value stored apart from the object, where values live (Kubernetes provider), how runs get them as environment variables through spec.secrets, and the platform credentials every run already has.
tags: [reference, how-to, secret, credentials, security]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: secret-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-secret/src/main/java/it/smartcommunitylabdhub/secrets/SecretServiceImpl.java
    title: Secret service (create, update, delete, values)
  - id: secret-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/controllers/v1/context/SecretContextController.java
    title: Secret API of a project (objects and values)
  - id: k8s-provider
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/kubernetes/K8sSecretsProvider.java
    title: Kubernetes secrets provider
  - id: secret-dto
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/models/secret/Secret.java
    title: Secret object (name pattern)
  - id: mcp-secrets
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/java/it/smartcommunitylabdhub/mcp/entities/SecretServiceEntity.java
    title: MCP access to secrets (metadata only)
  - id: k8s-framework
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sBaseFramework.java
    title: Run secret and environment of a workload
  - id: providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Providers design (credentials and configurations)
  - id: schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/secret/secret.json
    title: Secret spec schema
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A secret is a named value of a project (an API key, a password, a token) that runs receive as an environment variable. The secret object holds no value: it says where the value is kept. Secrets are not versioned and have no states; their only kind is `secret`.[^secret-service]

**Never write secret values in specs** (`spec.envs`, code, parameters): name the secrets in `spec.secrets`.[^primer]

# Creating a secret

A secret is created in two steps, both core operations of the project's secrets:

1. **Create the secret object**, of kind `secret`, with `spec.path: secret://<key>` and `spec.provider: kubernetes`. The name is unique in the project and follows `^[a-zA-Z0-9._+-]+$`.[^secret-service][^secret-dto][^schema]
2. **Store its value** with the secret values operation of the project, a map from secret name to value (`PUT /api/v1/-/<project>/secrets/data` with `{"<name>": "<value>"}`). Every name must be an existing secret.[^secret-controller][^secret-service]

Give the secret the same name as the key in its path (`name: HF_TOKEN`, `path: secret://HF_TOKEN`): runs select secrets by name, but name the environment variable after the key.

Core's MCP tools read secret objects only: they never create secrets nor read or write values.[^mcp-secrets] Use a client that offers the secrets operations, such as the console.

# Where values live

With the `kubernetes` provider, the values of all the secrets of a project are kept in one Kubernetes Secret, `proj-secrets-<project>`, one entry per key.[^secret-service][^k8s-provider] Users with a role in the project can read values through the secret values operation.[^secret-controller]

- The spec of a secret cannot be changed: an update keeps it and changes only the other fields.
- Deleting a secret also removes its value from the provider.
- Deleting a project removes its secrets.[^secret-service]

# Using secrets in a run

List the secret names in `spec.secrets` of the run (or of its task):

```yaml
spec:
  secrets:
    - HF_TOKEN
    - EXTERNAL_DB_PASSWORD
```

When the run starts, core reads the values of the named secrets and passes them to the workload as environment variables, named after the key of each secret's `spec.path`.[^secret-service][^k8s-framework]

# Platform credentials

Every run already has the platform configuration and credentials in its environment (S3, database, `DHCORE_*`), for the identity of the run's owner: no secret is needed for them.[^primer][^providers] When a secret has the same variable name as one of these, the platform value wins: name secrets so that they do not clash.[^k8s-framework]

# Examples

```yaml
kind: secret
name: HF_TOKEN
project: my-project
spec:
  path: secret://HF_TOKEN
  provider: kubernetes
```

[^primer]: Core MCP primer for agents
[^secret-service]: Secret service (create, update, delete, values)
[^secret-controller]: Secret API of a project (objects and values)
[^k8s-provider]: Kubernetes secrets provider
[^secret-dto]: Secret object (name pattern)
[^mcp-secrets]: MCP access to secrets (metadata only)
[^k8s-framework]: Run secret and environment of a workload
[^providers]: Providers design (credentials and configurations)
[^schema]: Secret spec schema

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `secret`

Schema: `schemas/specs/secret/secret.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; pattern `secret://([\w-]+)` |
| `spec.provider` | enum: `kubernetes` | **yes** | Secret provider; default `"kubernetes"` |

<!-- END GENERATED: spec-reference -->
