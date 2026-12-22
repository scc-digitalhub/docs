---
type: cli-reference
title: CLI Overview
description: 'The DigitalHub CLI (`dhcli`), a terminal client of core: command form, entities, global flags and environment variables, the map from core operations to commands, and the rules for running it non-interactively; read it before any other CLI page.'
tags: [overview, reference, cli, dhcli, commands, flags]
sources:
  - id: cli-root
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/dhcli.go
    title: dhcli root command and global flags
  - id: cli-entities
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/entities.go
    title: dhcli commands on entities
  - id: cli-schema
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/schema.go
    title: dhcli schema command
  - id: cli-viper
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/utils/viper.go
    title: dhcli configuration loading
  - id: cli-environment
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/environment/environment.go
    title: dhcli environment and project resolution
  - id: cli-output
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/output/output.go
    title: dhcli output formats
  - id: cli-input
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/input/input.go
    title: dhcli input files and confirmation
  - id: cli-sdk-errors
    resource: https://github.com/scc-digitalhub/digitalhub-cli-sdk/blob/f9186a6cdab0cfe204b45ed1eedf80bafbd2aa62/sdk/core/errors.go
    title: CLI SDK (v0.7.0) errors from core
  - id: core-lifecycle-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseLifecycleEntityController.java
    title: Core actions endpoint (perform)
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-22T17:40:00Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
---

`dhcli` is a terminal client of core: it performs operations on the core model (create, get, list, update, delete, perform an action, and the logs, metrics, relationships and files of an object) from a shell. What the operations mean is on the core pages ([Entities Overview](../entities/overview.md), [Platform Architecture](../management/architecture.md)); the CLI pages say how `dhcli` performs them.

These pages describe the CLI from its first release after 0.16.1 (source commit `742d11c`). The CLI is released on its own cycle, separate from core's. Commands on entities read `dhcli <verb> <entity>`; run `dhcli <verb> --help` on the binary at hand to see its entities and flags.[^cli-entities]

# Command form

- **Commands on entities** are `dhcli <verb> <entity> [id]`, for example `dhcli get run <id>`, `dhcli create function -f fn.yaml`. Each entity also accepts its plural (`dhcli list runs`). An unknown entity is an error that lists the valid ones.[^cli-root]
- **Entities**: `project`, `function`, `workflow`, `task`, `run`, `artifact`, `dataitem`, `model`, `secret`, `trigger`, `containerimage`, `extension`. Which of them are versioned is on [Entities Overview](../entities/overview.md).
- **Other commands**: environments and login (`register`, `login`, `refresh`, `use`, `remove`, `list-env`, `config`, `credentials`, `init`), runs (`run`, `stop`, `resume`, `log`, `services`, `port-forward`, `proxy`), files (`upload`, `download`), `metrics`, `events` and `schema`.

# Global flags

| Flag | Effect |
| :--- | :--- |
| `-e, --env <name>` | Use this registered environment instead of the current one. A name that is not registered falls back to the `[DEFAULT]` section of the configuration file. |
| `-v, --verbose` | Print the steps of the command. |
| `--debug` | Log each HTTP request: method, path and response status, without credentials. |
| `--trace` | Log full HTTP requests and responses, credentials included. Never share its output. |
| `--version` | Print the version of a release build. |
| `-h, --help` | Print the help of any command. |

Common flags of commands, with the same meaning everywhere they appear:[^cli-entities]

| Flag | Meaning |
| :--- | :--- |
| `-p, --project <project>` | The project; defaults to `PROJECT_NAME`. Without both: `project is required: use -p or set PROJECT_NAME`.[^cli-environment] |
| `-o, --out <format>` | `short` (default, for people), `json` or `yaml` (the object as core returns it).[^cli-output] |
| `-n, --name <name>` | Select by name instead of id: for versioned entities, the latest version. |
| `-k, --kind`, `-s, --state` | Filters of `list` and `services`. |
| `-f, --file <path>` | A YAML or JSON file holding one object.[^cli-input] |

`-f` and `-p` are not the same everywhere: `-f` is `--follow` in `log` and `metrics`, `--function` in `port-forward` and `proxy`, `--force` in `register`; `-p` is `--provider` in `config` and `credentials`.

# Environment variables

| Variable | Effect |
| :--- | :--- |
| `PROJECT_NAME` | The project when `-p` is not given. |
| `DH_CONFIG` | Path of the configuration file; see [CLI Environments and Authentication](auth-and-env.md). |
| `DHCORE_ENDPOINT`, `DHCORE_ACCESS_TOKEN`, … | Any key of the configuration file, upper case, overrides the file. Without a configuration file and with `DHCORE_ENDPOINT` set, the CLI reads the endpoint's configuration and writes the file.[^cli-viper] |
| `DHCORE_PERSONAL_ACCESS_TOKEN`, `DHCORE_PAT` | A personal access token for `dhcli login`. |
| `DHCORE_USER`, `DHCORE_PASSWORD` | Username and password for `dhcli login` on a core with basic authentication. |
| `RUN_ID` | The run the CLI works inside: `upload` records the run as the producer of what it creates. |

# Operations and commands

| Core operation | `dhcli` command | Page |
| :--- | :--- | :--- |
| Create an object | `dhcli create <entity> -f <file>` | [CRUD](crud-and-yaml-anatomy.md) |
| Create a new version | `dhcli create <entity> -f <file>` with the same name | [CRUD](crud-and-yaml-anatomy.md) |
| Get an object | `dhcli get <entity> <id>`, or `-n <name>` for the latest version | [CRUD](crud-and-yaml-anatomy.md) |
| List objects | `dhcli list <entity>` | [CRUD](crud-and-yaml-anatomy.md) |
| Update metadata and status | `dhcli update <entity> <id> -f <file>` | [CRUD](crud-and-yaml-anatomy.md) |
| Delete | `dhcli delete <entity> <id>`, or `-n <name>` for every version | [CRUD](crud-and-yaml-anatomy.md) |
| Describe a kind: its schema and parents | `dhcli schema <entity> [<kind>]`, `--of <entity>:<kind>` | [CRUD](crud-and-yaml-anatomy.md) |
| Create a run of a function or workflow | `dhcli run function` / `dhcli run workflow` with `-t <task>`, or `dhcli create run -f <file>` | [Runs](execution-and-runs.md) |
| Perform `STOP`, `RESUME` on a run | `dhcli stop <id>`, `dhcli resume <id>` | [Runs](execution-and-runs.md) |
| Perform `RUN`, `STOP` on a trigger | `dhcli run trigger <id>`, `dhcli stop trigger <id>` | [Runs](execution-and-runs.md) |
| Logs of a run | `dhcli log <id>` | [Runs](execution-and-runs.md) |
| Metrics logged on a run or model | `dhcli get run <id> --metrics`, `dhcli get model <id> --metrics` | [Runs](execution-and-runs.md) |
| Resource metrics (CPU, memory) | `dhcli metrics run <id>`, `dhcli metrics project`, `dhcli metrics` | [Runs](execution-and-runs.md) |
| Relationships | `dhcli get <entity> <id> --relationships` | [CRUD](crud-and-yaml-anatomy.md) |
| Changes of objects as core notifies them | `dhcli events <entity> [<id>]` | [Runs](execution-and-runs.md) |
| Perform `UPLOAD` and transfer files | `dhcli upload <entity>`: `artifact`, `dataitem` or `model` | [Files and services](storage-and-services.md) |
| Download the files of an object | `dhcli download <entity>`: `artifact`, `dataitem` or `model` | [Files and services](storage-and-services.md) |
| Store or read a secret value | `dhcli create secret`, `dhcli update secret` with `--from-file`; `dhcli get secret --show-value` | [CRUD](crud-and-yaml-anatomy.md) |
| Reach the service of a run | `dhcli services`, `dhcli port-forward` (HTTP; raw TCP and SSH with `--tcp`), `dhcli proxy` | [Files and services](storage-and-services.md) |

**No command** performs any other action: there is no `dhcli` command to perform `BUILD` or `RUN` on an existing run (core performs both when it creates a run through the CLI, see [CLI Runs](execution-and-runs.md)), and none lists the actions of an object or a kind; `dhcli schema` gives schemas and parents, not actions. Core accepts only the actions the kind offers, in the states that allow them.[^core-lifecycle-controller]

`dhcli create task` exists, but tasks are not created by hand: core finds or creates the task when a run is created.[^primer]

# Running dhcli as an agent

- **Parse structured output.** Use `-o json` or `-o yaml`; the default `short` output is for people.
- **Errors.** A failed command exits with status 1 and prints the error. Errors from core read `core responded with <status> <text>: <message>`.[^cli-sdk-errors]
- **Prompts.** `delete` asks for confirmation on standard input unless `-y` is given: confirm with the user, then pass `-y`. Without an answer on standard input the command fails.[^cli-input] `login` without a token or password opens a browser and waits for Enter: use `--pat` or the variables above. `init --venv` asks before updating an existing venv: pass `--overwrite` to skip the question.
- **Commands that run until interrupted**: `log -f`, `metrics -f`, `events`, `port-forward` (with `--tcp --stdio`, until the session ends). Run them without `-f`, in the background, or not at all from a tool call that waits for the command to end. `proxy` waits for the browser to load its page.
- **Waiting**: `delete` waits until core has removed the object (state `DELETING` meanwhile); `--wait=false` returns once the deletion has started.
- **Secrets on screen**: the output of `credentials`, `get secret --show-value`, `--trace` and the `.env` written by `init` contain live credentials; do not print them in a conversation unless the user asks. `--value` puts a secret value in the shell history: prefer `--from-file` or `--value-stdin`.
- **States**: change states with the commands that perform actions, never by editing `status` in a file. Transient states are left by core on its own: get the object again after a wait.[^primer]

[^cli-root]: dhcli root command and global flags
[^cli-entities]: dhcli commands on entities
[^cli-viper]: dhcli configuration loading
[^cli-environment]: dhcli environment and project resolution
[^cli-output]: dhcli output formats
[^cli-input]: dhcli input files and confirmation
[^cli-sdk-errors]: CLI SDK (v0.7.0) errors from core
[^core-lifecycle-controller]: Core actions endpoint (perform)
[^primer]: Core MCP primer for agents
