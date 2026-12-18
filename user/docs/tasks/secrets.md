# Manage Secrets

Working with different operations may imply the usage of a sensitive values, such as external API credentials, storage credentials, etc.

In order to avoid embedding the credentials in the code of functions, the platform supports an explicit management of credentials as secrets. This operation exploits the underlying secret management subsystem, such as Kubernetes Secret Manager.

Besides the secrets managed natively by the platform to integrate e.g., default storage credentials, it is possible to define custom secrets at the level of a single project. The project secrets are managed as any other project-related entities, such as functions, dataitems, etc.

At the level of the project the secrets are represented as key-value pairs. The management of secrets is delegated to a secret provider, and currently only Kubernetes Secret Manager is supported. Each project has its own Kubernetes secret, where all the key-value pairs are stored.

To create a new secret value it is possible to use the Core UI console or directly via API, e.g., using the SDK.

## Secrets or environment variables?

Both reach your code as environment variables, but they are stored differently:

- **Environment variables** (`envs` of a run) are written in clear text in the run's spec: anyone who can read the run, and the administrators, can see them. Use them for plain configuration.
- **Secrets** are stored apart, in the project's secret store. The run only names them; the value is added to the run's container when it starts. Use them for passwords, tokens and API keys.

The platform's own credentials (core, S3 storage, database) are already present in every run and in every workspace, for the identity of the run's owner: you do not need a secret for them.

## Using secrets in a run

List the names of the secrets in the `secrets` field of the run:

```python
run = func.run(action="job", secrets=["HF_TOKEN", "EXTERNAL_DB_PASSWORD"])
```

When the run starts, each secret becomes an environment variable of the container, named after the secret's key, and the code reads it as usual:

```python
import os
token = os.environ["HF_TOKEN"]
```

Name secrets with letters, digits and underscores, as valid environment variable names (`HF_TOKEN`, not `hf-token`). Avoid the names of the platform's variables (for example those starting with `DHCORE_`, `AWS_` or `DB_`): when they clash, the platform value wins.

## Creating and Managing Secrets via UI

Core console can be used to manage project secrets. To create a new one, it is necessary to provide a secret key and a value to be stored.

![Create project secret](../images/console/secrets-create.png)

The entries may be then deleted and updated, as well as their metadata.

## Managing Secrets via SDK

Secrets can be created and managed as *entities* with the SDK CRUD methods. Check the [SDK Secrets documentation](https://scc-digitalhub.github.io/sdk-docs/objects/secret/entity/) for more information.
