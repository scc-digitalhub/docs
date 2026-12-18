---
type: cli-reference
title: CLI Object Operations
description: How `dhcli` creates, gets, lists, updates and deletes objects of the core model from YAML or JSON files and flags, reads their extra data (relationships, metrics, files, labels), describes kinds with `dhcli schema`, and handles secrets, triggers and extensions.
tags: [how-to, reference, cli, dhcli, create, get, list, update, delete, schema, secret]
sources:
  - id: cli-create-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/create/create.go
    title: dhcli create command
  - id: cli-create
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/create/create.go
    title: dhcli create handler
  - id: cli-input
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/input/input.go
    title: dhcli input files
  - id: cli-get-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/get/get.go
    title: dhcli get command
  - id: cli-get
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/get/get.go
    title: dhcli get handler
  - id: cli-get-extra
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/get/extra.go
    title: dhcli get extra data
  - id: cli-list-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/list/list.go
    title: dhcli list command
  - id: cli-list
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/list/list.go
    title: dhcli list handler
  - id: cli-update-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/update/update.go
    title: dhcli update command
  - id: cli-update
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/update/update.go
    title: dhcli update handler
  - id: cli-delete-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/delete/delete.go
    title: dhcli delete command
  - id: cli-delete
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/delete/delete.go
    title: dhcli delete handler
  - id: cli-schema
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/schema/schema.go
    title: dhcli schema handler
  - id: cli-secret
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/entities/secret/secret.go
    title: dhcli secret entity
  - id: cli-secret-create
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/entities/secret/create.go
    title: dhcli secret create
  - id: cli-secret-update-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/update/secret.go
    title: dhcli update secret command
  - id: cli-extension-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/create/extension.go
    title: dhcli create extension command
  - id: cli-sdk-entity
    resource: https://github.com/scc-digitalhub/digitalhub-cli-sdk/blob/f9186a6cdab0cfe204b45ed1eedf80bafbd2aa62/sdk/services/entity/entity.go
    title: CLI SDK (v0.7.0) entity service
  - id: core-base-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseEntityController.java
    title: Core entity endpoints (search, update, delete)
  - id: core-entity-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/services/BaseEntityServiceImpl.java
    title: Core entity update (spec kept unless forced)
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Delete and finalize, Files and ownership)
  - id: core-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/controllers/v1/base/SchemaController.java
    title: Core schema endpoints
  - id: core-secret-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/secret/secret.json
    title: Core JSON schema secret/secret.json
  - id: core-trigger-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-trigger/src/main/java/it/smartcommunitylabdhub/triggers/controllers/TriggerContextController.java
    title: Core trigger create (RUN on create)
  - id: core-python-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/python.json
    title: Core JSON schema function/python.json
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
---

The commands on objects are `dhcli <verb> <entity>`; project-scoped ones take `-p <project>` or `PROJECT_NAME`, and every one takes `-o json` or `-o yaml` for the object as core returns it ([CLI Overview](overview.md)). The shape of an object (`kind`, `name`, `metadata`, `spec`, `status`) and the rules on versions, updates and states are on [Entities Overview](../entities/overview.md); the fields of each kind are on the entity and runtime pages, and in `dhcli schema`.

# Files and flags

`create` and `update` read a YAML or JSON file (`-f`) holding one object.[^cli-input]

- The file is sent as it is. The CLI does not read local files named in it: code goes inline in `spec.source.base64`, base64 encoded on one line, or the files are uploaded first and referenced by path ([CLI Files and Services](storage-and-services.md)).[^primer]
- On `create`, flags override the file: `-n` (name), `-k` (kind), `-p` (project), `--description` and `--labels` (into `metadata`). `-r, --reset-id` drops the `id` of the file so that core assigns one. A `user` field is dropped.[^cli-create]
- A name and a kind are required, from the file or the flags. When neither gives a kind, `create artifact`, `dataitem`, `model`, `project` and `secret` use the kind of the same name; the other entities fail.[^cli-create]

Encode a Python file for `spec.source.base64` on Linux or macOS:

```bash
base64 < main.py | tr -d '\n'
```

# Create

```bash
dhcli create project my-project
dhcli create function -p my-project -f prepare-data.yaml
dhcli create dataitem -p my-project -n sales -k table --path s3://datalake/raw/sales.parquet
dhcli create function -p my-project -f exported.yaml -r     # a file from get -o yaml
```

- `create project` takes the name as argument (or `-n`, or the file) and no `-p`.[^cli-create-cmd]
- `create artifact`, `dataitem` and `model` take `--path` for `spec.path`, to register data already in a store. Without a path core assigns one when files are uploaded.[^cli-create-cmd][^core-design]
- With `--ready` they send `status.state: READY`: core creates the object `CREATED` and moves it to `READY` in the same call, or refuses the move. Without it a registered object stays `CREATED`.[^cli-create-cmd][^core-entity-service]
- **A new version** of a versioned entity is a `create` with the same name: core keeps the previous versions, and the new one becomes the latest. To create a new version from a file written by `get`, pass `-r`.[^primer]
- The short output is `<entity> <name> (<id>): created, state <state>`.[^cli-create]
- `create run` and `create trigger` create objects that core starts: see [CLI Runs](execution-and-runs.md) and Triggers below. `create task` exists, but core finds or creates tasks itself: do not create them.[^primer]

# Get

```bash
dhcli get function -p my-project -n prepare-data -o yaml     # the latest version
dhcli get function -p my-project <id> -o json                # one version
dhcli get project my-project
dhcli get run -p my-project <run-id> --relationships
```

- Versioned entities take an id or `-n <name>` for the latest version; `project` takes its name; `run`, `task`, `trigger` and `extension` take an id; `secret` takes a name or an id.[^cli-get-cmd][^cli-get]
- One flag prints an extra datum of the object instead of the object:[^cli-get-extra]

| Flag | Entities | Prints |
| :--- | :--- | :--- |
| `--relationships` | all but `task`, `secret`, `extension` | the relationships, with their type, source and destination |
| `--metrics` | `run`, `model` | the metrics logged on it |
| `--resource-metrics` | `run` | the resources it uses, as `dhcli metrics run` |
| `--extensions` | `project`, `function`, `workflow`, `run`, `artifact`, `dataitem`, `model`, `containerimage` | its extensions |
| `--files-info` | `artifact`, `dataitem`, `model`, `extension` | the info of its files: path, size, content type, last modified |
| `--labels` | all but `task`, `secret`, `extension` | `metadata.labels`, one per line |

# List

```bash
dhcli list function -p my-project -o json                  # the latest version of each name
dhcli list function -p my-project -n prepare-data          # every version of a name
dhcli list run -p my-project -k python+job:run -s RUNNING
dhcli list run -p my-project --function python://my-project/prepare-data
```

- For versioned entities, `list` returns the latest version of each name; `-n` returns every version of that name. For the others `-n` filters by name.[^cli-list-cmd][^cli-sdk-entity]
- `-k` (kind) and `-s` (state) filter on core; kinds with `+` and `:` work as they are.
- `list run` also filters by `--function` or `--workflow` (the executable reference: without `:<id>` every version), `--task` (task key) and `--action` (`build`, `job`, `serve`, …); `list trigger` by `--task`, `--function`, `--workflow`.
- The CLI reads every page and sorts by last update, oldest first: in `-o json` the most recently updated object is the last element.[^cli-list]

# Update

```bash
dhcli get model -p my-project <id> -o yaml > model.yaml
# edit metadata (description, labels)
dhcli update model -p my-project <id> -f model.yaml
```

- `update` replaces the object with the whole object of the file (`-f`, required). An `id` in the file must be the one given.[^cli-update-cmd][^cli-update]
- Core keeps the current spec: changes to `spec` in the file are ignored. Update changes metadata, status and extensions only; a new spec is a new version (`create` with the same name).[^core-entity-service][^primer]
- `--force` makes core replace the spec too. Core allows it only to the owner of the object or an admin, and a forced change can break what depends on the spec, such as files at `spec.path`.[^core-base-controller][^core-design]
- Do not edit `status.state` to change a state: perform the actions ([CLI Runs](execution-and-runs.md)). `--ready` at create is the one exception.

# Delete

```bash
dhcli delete artifact -p my-project <id> -y          # one version
dhcli delete function -p my-project -n old-fn -y     # every version of a name
dhcli delete project my-project -y                   # the project and everything in it
```

- `delete` asks for confirmation unless `-y, --yes`: confirm with the user first.[^cli-delete]
- An id deletes that object (one version); `-n <name>` deletes every version of a versioned entity.[^cli-delete-cmd]
- There is no cascade flag: every delete removes what the object owns (children, files, logs, metrics), and deleting a project removes everything in it.[^core-design]
- Core deletes in the background, in state `DELETING`. The command waits until the object is gone and fails if it ends in `ERROR` (`deleting <name> (<id>) failed: <message>; delete it again to retry`). `--timeout <duration>` limits the wait, `--wait=false` returns once the deletion has started; in both cases core goes on.[^cli-delete-cmd][^cli-delete]

# Kinds: dhcli schema

`dhcli schema` reads the schemas core declares: the kinds of an entity, and the fields and parents of a kind.[^cli-schema][^core-schema]

```bash
dhcli schema function                          # the function kinds
dhcli schema task --of function:python         # the task kinds of the function kind python
dhcli schema run --of task:python+job          # the run kinds of the task kind python+job
dhcli schema run python+job:run                # fields and parents of a run kind
dhcli schema function python -o json           # the JSON Schema itself
```

- `--of <entity>:<kind>` keeps the kinds that declare that parent.[^core-schema]
- The output of a kind names its parents (for a run kind, its task kind and function kind) and the prefix of its fields (`spec`, `metadata` or `status`), then one row per field: type, required, default, allowed values.[^cli-schema]
- It does not list the actions of a kind; see [CLI Overview](overview.md).

# Secrets

A secret is a named object of the project; its value is stored apart, by core's secret provider.[^cli-secret][^core-secret-schema] See [Secret Entity](../entities/secret.md).

```bash
dhcli create secret db-password -p my-project --from-file ./password.txt
echo "$TOKEN" | dhcli create secret api-token -p my-project --value-stdin
echo "$TOKEN" | dhcli update secret api-token -p my-project --value-stdin
dhcli get secret db-password -p my-project --show-value
dhcli delete secret db-password -p my-project -y
```

- A secret name has only letters, digits, `_` and `-`: `create secret` refuses any other name, because core accepts nothing else in `secret://<name>`.[^cli-secret-create][^core-secret-schema]
- `create secret` sets `spec.path` to `secret://<name>` and `spec.provider` to `kubernetes` when absent; another path is refused. If storing the value fails, the secret is removed.[^cli-secret-create]
- The value comes from `--from-file` (the file as it is), `--value-stdin` (without the trailing newline) or `--value` (visible in the shell history).[^cli-secret-update-cmd]
- `get`, `update` and `delete` take the name or the id. `get` prints the value only with `--show-value` (field `value` in JSON and YAML). `update -f` changes only the metadata: core keeps the spec.[^cli-secret][^cli-secret-update-cmd]
- Runs name secrets in `spec.secrets`; never put values in specs.

# Triggers

```bash
dhcli create trigger -p my-project -f nightly.yaml
dhcli list trigger -p my-project -o json
```

The file is the whole trigger: its kind (`scheduler`, `lifecycle`) and spec are on [Trigger Entity](../entities/trigger.md). Core starts a trigger when it is created (`RUN`): get it again to see its state.[^core-trigger-controller] Stop and start it with `dhcli stop trigger` and `dhcli run trigger` ([CLI Runs](execution-and-runs.md)). Triggers are not versioned: `get`, `delete`, `run` and `stop trigger` take an id, and `list trigger -n` filters by name.

# Extensions

Extensions are created and listed through the project or object they extend, and read, updated and deleted by id:[^cli-extension-cmd]

```bash
dhcli list extension project my-project
dhcli create extension dataitem <dataitem-id> -p my-project -f extension.yaml
dhcli get extension <extension-id> -p my-project
```

# Examples

A `python` function with inline code, created with `dhcli create function -p my-project -f prepare-data.yaml`:[^core-python-schema]

```yaml
kind: python
name: prepare-data
metadata:
  description: Clean the raw sales data
  labels: [etl]
spec:
  python_version: PYTHON3_12
  source:
    lang: python
    handler: main
    base64: <output of base64 < main.py | tr -d '\n'>
```

[^cli-create-cmd]: dhcli create command
[^cli-create]: dhcli create handler
[^cli-input]: dhcli input files
[^cli-get-cmd]: dhcli get command
[^cli-get]: dhcli get handler
[^cli-get-extra]: dhcli get extra data
[^cli-list-cmd]: dhcli list command
[^cli-list]: dhcli list handler
[^cli-update-cmd]: dhcli update command
[^cli-update]: dhcli update handler
[^cli-delete-cmd]: dhcli delete command
[^cli-delete]: dhcli delete handler
[^cli-schema]: dhcli schema handler
[^cli-secret]: dhcli secret entity
[^cli-secret-create]: dhcli secret create
[^cli-secret-update-cmd]: dhcli update secret command
[^cli-extension-cmd]: dhcli create extension command
[^cli-sdk-entity]: CLI SDK (v0.7.0) entity service
[^core-base-controller]: Core entity endpoints (search, update, delete)
[^core-entity-service]: Core entity update (spec kept unless forced)
[^core-design]: Core design (Delete and finalize, Files and ownership)
[^core-schema]: Core schema endpoints
[^core-secret-schema]: Core JSON schema secret/secret.json
[^core-trigger-controller]: Core trigger create (RUN on create)
[^core-python-schema]: Core JSON schema function/python.json
[^primer]: Core MCP primer for agents
