---
type: cli-reference
title: CLI Runs
description: How `dhcli` creates runs of functions and workflows (`dhcli run`, `dhcli create run`), what core does on create, and how to follow a run - state, logs per container, logged and resource metrics, relationships, events - then stop, resume or delete it, and start or stop triggers.
tags: [how-to, cli, dhcli, run, log, metrics, stop, resume, trigger, events]
sources:
  - id: cli-run-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/pkg/cmd/run/run.go
    title: dhcli run command
  - id: cli-run
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/handlers/run/run.go
    title: dhcli run handler
  - id: cli-stop
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/handlers/stop/stop.go
    title: dhcli stop handler
  - id: cli-resume
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/handlers/resume/resume.go
    title: dhcli resume handler
  - id: cli-log-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/pkg/cmd/log/log.go
    title: dhcli log command
  - id: cli-log
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/handlers/log/log.go
    title: dhcli log handler
  - id: cli-metrics-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/pkg/cmd/metrics/metrics.go
    title: dhcli metrics command
  - id: cli-metrics
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/handlers/metrics/metrics.go
    title: dhcli metrics handler
  - id: cli-run-list
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/entities/run/list.go
    title: dhcli run list
  - id: cli-events-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/8646fe6bc1494172f64ba80ffe25b3201abe22ff/pkg/cmd/events/events.go
    title: dhcli events command
  - id: cli-sdk-lifecycle
    resource: https://github.com/scc-digitalhub/digitalhub-cli-sdk/blob/f9186a6cdab0cfe204b45ed1eedf80bafbd2aa62/sdk/services/lifecycle/lifecycle.go
    title: CLI SDK (v0.7.0) actions
  - id: core-run-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: Core run create (BUILD and RUN on create)
  - id: core-run-base-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/specs/RunBaseSpec.java
    title: Core run base spec (local_execution defaults to false)
  - id: core-lifecycle-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/entity-base/src/main/java/it/smartcommunitylabdhub/core/controllers/BaseLifecycleEntityController.java
    title: Core actions endpoint (perform)
  - id: core-run-additional
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/controllers/v1/context/RunContextAdditionalController.java
    title: Core run logs and resource metrics endpoints
  - id: core-k8s-job
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/frameworks/framework-k8s/src/main/java/it/smartcommunitylabdhub/framework/k8s/infrastructure/k8s/K8sJobFramework.java
    title: Core Kubernetes job framework (init container)
  - id: core-metrics
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/metrics.md
    title: Core entity metrics
  - id: core-triggers-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/triggers-design.md
    title: Core triggers design
  - id: core-trigger-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-trigger/src/main/java/it/smartcommunitylabdhub/triggers/controllers/TriggerContextController.java
    title: Core trigger create (RUN on create)
  - id: core-python-job-run-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/run/python+job:run.json
    title: Core JSON schema run/python+job:run.json
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
---

A run is one execution of a task of a function or workflow. What runs are, their states and their actions are on [Run Entity](../entities/run.md); the run kinds and fields of each runtime are on its page, listed in [Choosing a Runtime](../runtimes/choosing-a-runtime.md). This page says how `dhcli` performs these operations.

# Creating a run

## dhcli run

```bash
dhcli run function -p my-project -n prepare-data -t python+job -f run.yaml   # latest version by name
dhcli run function -p my-project <function-id> -t python+job                  # one version
dhcli run python+job -p my-project -n prepare-data -f run.yaml                # the same as run function -t python+job
dhcli run workflow -p my-project -n my-pipeline -t hera+pipeline
```

`dhcli run function` and `dhcli run workflow` create a run of a task of a function or workflow; `dhcli run <task>` with `-n, --fn-name` or `-i, --fn-id` is `dhcli run function -t <task>`.[^cli-run-cmd] The CLI:[^cli-run]

1. gets the function or workflow: the given id, or the latest version of `-n`;
2. reads from the file `-f`, if any, only `name`, `metadata`, `spec` and `extensions`;
3. sets `spec.task` to the task kind, `spec.function` (or `spec.workflow`) to `<kind>://<project>/<name>:<id>` of that version, the project, and the kind of the run: the task kind followed by `:run` (`python+job:run`);
4. creates the run, and prints `run <name> (<id>): created for <task> of <name>, state <state>`, or the run with `-o json`.

- `-t` is the task kind (`python+job`) or only its action (`job`), which the CLI prefixes with the function's kind. Give the full task kind: the task kinds of a function kind are listed by `dhcli schema task --of function:<kind>`, the run kinds of a task kind by `dhcli schema run --of task:<task kind>` ([CLI Object Operations](crud-and-yaml-anatomy.md)).
- The CLI performs no action. Core finds or creates the task, and, because the run is created through core's REST API with `spec.local_execution` absent or `false`, performs `BUILD` then `RUN` on create: the run is already started when the command returns.[^core-run-controller][^core-run-base-spec][^primer]

## dhcli create run

`dhcli create run -p my-project -f run.yaml` creates a run from a whole manifest: `kind`, `spec.task` and `spec.function` or `spec.workflow` come from the file ([Run Entity](../entities/run.md)). Core starts it on create in the same way. With `spec.local_execution: true` core leaves the run `CREATED`, and no `dhcli` command performs `BUILD` or `RUN` on it.[^core-run-controller]

# Run files

The spec fields of a run come from its run kind: inputs (store keys), parameters, resources, environment variables, secrets (names of project secrets, never values).[^core-python-job-run-schema][^primer] For `dhcli run`, only `spec` (and `name`, `metadata`, `extensions`) is read. Extensions in the file are created with the run, so they are there when core starts it: an extension that core reads when the run reaches `RUNNING` (such as `envoygw`, [Guardrail runtime](../runtimes/guardrail.md)) must come with the run, not later.[^cli-run]

```yaml
spec:
  inputs:
    raw_data: store://my-project/dataitem/table/sales:<dataitem-id>
  parameters:
    max_depth: 6
  envs:
    - name: PYTHONUNBUFFERED
      value: "1"
  secrets:
    - EXTERNAL_API_TOKEN
  resources:
    cpu: "2"
    mem: 4Gi
```

# Following a run

```bash
dhcli get run -p my-project <run-id> -o json                    # status.state, status.message
dhcli list run -p my-project --function python://my-project/prepare-data -o json
dhcli list run -p my-project -s RUNNING
dhcli get run -p my-project <run-id> --relationships            # what it consumed and produced
```

- The state is `status.state`; its meaning and the transient states are on [Run Entity](../entities/run.md). While a state is transient, get the run again: wait 5 seconds before the first check and double the wait up to 60 seconds.[^primer]
- The short output of `list run` shows name, id, kind, function or workflow, last update and state.[^cli-run-list]
- `dhcli events run <run-id> -p my-project` prints every change of the run as core notifies it, until interrupted: run it in the background, if at all.[^cli-events-cmd]
- On `ERROR`, read `status.message`, then the logs ([Troubleshooting](../management/troubleshooting.md)).

# Logs

```bash
dhcli log -p my-project <run-id>                       # the first log; stderr lists the containers
dhcli log -p my-project <run-id> -c <container>        # the log of one container
```

- Core keeps one log per container of the run. Without `-c` the CLI prints the first log core returns and, when there are several, writes on stderr `<n> containers: <names>; printing <name>, use -c to choose`.[^cli-log][^core-run-additional]
- The init container (`init-container-<run-id>` in core's Kubernetes frameworks) prepares the run; the code's output is in the other containers.[^core-k8s-job][^primer]
- `run <id> has no logs yet` means core has collected none; `has no log for container "<name>"` lists the containers that have one. Empty Python logs usually mean buffered output: set `PYTHONUNBUFFERED=1` in `spec.envs`.[^cli-log][^primer]
- `-f, --follow` prints new output every `--interval` (default 5s) until interrupted: do not use it from a tool call that waits for the command to end.[^cli-log-cmd]

# Metrics

Two different things:[^core-metrics]

| What | Command | Core |
| :--- | :--- | :--- |
| Metrics logged on the run (`loss`, `accuracy`) | `dhcli get run <run-id> -p my-project --metrics` | `GET .../runs/<id>/metrics` |
| Resources the run uses (CPU, memory) | `dhcli metrics run <run-id> -p my-project` | `GET .../runs/<id>/resource_metrics` |

- `dhcli get model <id> --metrics` prints the metrics logged on a model.
- `dhcli metrics project [<name>]` and `dhcli metrics` print the resources of a project and of the whole instance.[^cli-metrics-cmd]
- `-f, --follow` redraws every `--interval` (default 15s) until interrupted.[^cli-metrics]

# Stop, resume, delete

```bash
dhcli stop -p my-project <run-id>        # perform STOP
dhcli resume -p my-project <run-id>      # perform RESUME
dhcli delete run -p my-project <run-id> -y
```

- `stop` and `resume` perform `STOP` and `RESUME` on the run through core's actions endpoint (`POST .../runs/<id>/stop`).[^cli-stop][^cli-resume][^cli-sdk-lifecycle] Core refuses an action the run kind does not offer, or one its state does not allow; `RESUME` exists only for run kinds that support it ([Run Entity](../entities/run.md)).[^core-lifecycle-controller]
- `delete run` waits while core removes the run's Kubernetes resources, logs and metrics ([CLI Object Operations](crud-and-yaml-anatomy.md)).

# Triggers

```bash
dhcli run trigger -p my-project <trigger-id>       # perform RUN: start watching
dhcli stop trigger -p my-project <trigger-id>      # perform STOP
```

Both take the trigger's id: triggers are not versioned, and have no latest version by name. A started trigger creates runs on its events; core starts a trigger when it is created.[^core-triggers-design][^core-trigger-controller] Triggers are on [Trigger Entity](../entities/trigger.md); creating one is on [CLI Object Operations](crud-and-yaml-anatomy.md).

[^cli-run-cmd]: dhcli run command
[^cli-run]: dhcli run handler
[^cli-stop]: dhcli stop handler
[^cli-resume]: dhcli resume handler
[^cli-log-cmd]: dhcli log command
[^cli-log]: dhcli log handler
[^cli-metrics-cmd]: dhcli metrics command
[^cli-metrics]: dhcli metrics handler
[^cli-run-list]: dhcli run list
[^cli-events-cmd]: dhcli events command
[^cli-sdk-lifecycle]: CLI SDK (v0.7.0) actions
[^core-run-controller]: Core run create (BUILD and RUN on create)
[^core-run-base-spec]: Core run base spec (local_execution defaults to false)
[^core-lifecycle-controller]: Core actions endpoint (perform)
[^core-run-additional]: Core run logs and resource metrics endpoints
[^core-k8s-job]: Core Kubernetes job framework (init container)
[^core-metrics]: Core entity metrics
[^core-triggers-design]: Core triggers design
[^core-trigger-controller]: Core trigger create (RUN on create)
[^core-python-job-run-schema]: Core JSON schema run/python+job:run.json
[^primer]: Core MCP primer for agents
