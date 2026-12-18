---
type: entity
title: Trigger Entity
description: Triggers, which create runs on a schedule (scheduler) or when objects of the project change state (lifecycle) - the trigger spec and how it names the task and function or workflow to run, the run template, starting and stopping a trigger, and how fired runs are created.
tags: [reference, how-to, trigger, scheduler, lifecycle, automation]
sources:
  - id: triggers-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/triggers-design.md
    title: Triggers design
  - id: trigger-base-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-trigger/src/main/java/it/smartcommunitylabdhub/triggers/specs/TriggerBaseSpec.java
    title: Trigger base spec
  - id: trigger-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-trigger/src/main/java/it/smartcommunitylabdhub/triggers/service/TriggerEntityServiceImpl.java
    title: Trigger create checks
  - id: trigger-lifecycle-manager
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/trigger-base/src/main/java/it/smartcommunitylabdhub/triggers/lifecycle/TriggerLifecycleManager.java
    title: Run creation on FIRE
  - id: trigger-states
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/modules/trigger-base/src/main/java/it/smartcommunitylabdhub/triggers/lifecycle
    title: Trigger states and actions
  - id: scheduler-actuator
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/triggers/trigger-scheduler/src/main/java/it/smartcommunitylabdhub/trigger/scheduler/SchedulerActuator.java
    title: Scheduler actuator (schedule forms)
  - id: scheduler-job
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/triggers/trigger-scheduler/src/main/java/it/smartcommunitylabdhub/trigger/scheduler/quartz/SchedulerJob.java
    title: Scheduler fire details
  - id: lifecycle-actuator
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/triggers/trigger-lifecycle/src/main/java/it/smartcommunitylabdhub/trigger/lifecycle/LifecycleActuator.java
    title: Lifecycle actuator (key matching)
  - id: lifecycle-listener
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/triggers/trigger-lifecycle/src/main/java/it/smartcommunitylabdhub/trigger/lifecycle/LifecycleTriggerListener.java
    title: Lifecycle fire details
  - id: template-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-templates/src/main/java/it/smartcommunitylabdhub/templates/mustache/MustacheTemplateProcessor.java
    title: Template processing (Mustache)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A trigger is a producer of runs: when an event it watches happens, core creates a run of a task from the trigger's template. The kind of a trigger is the kind of event it watches:[^triggers-design]

- `scheduler`: a schedule (`spec.schedule`);
- `lifecycle`: state changes of the objects matching a key (`spec.key`, `spec.states`).

Triggers are not versioned. Their key is `store://<project>/trigger/<kind>/<name>:<id>`.

# What a trigger runs

Every trigger spec names what to run, as a run spec does:[^trigger-base-spec][^trigger-service]

- `spec.task`: the task kind, for example `python+job`;
- `spec.function` or `spec.workflow`: the version to run, as `<kind>://<project>/<name>:<id>`, in the trigger's own project (one of the two is required);
- `spec.template`: the spec of the runs to create (inputs, parameters, resources, secrets…), required.

A trigger targets a task kind of a function or workflow; it is not a child of it.[^triggers-design]

# Starting and stopping

| State | Actions available |
| :--- | :--- |
| `CREATED` | `RUN` |
| `RUNNING` | `STOP` |
| `STOPPED` | `RUN` |
| `ERROR` | `RUN` |

A new trigger is `CREATED` and watches nothing: perform `RUN` to start it. `STOP` stops watching. A failure while starting or stopping moves the trigger to `ERROR`, from which `RUN` starts it again. Deleting a trigger stops it and removes it at once: there is no `DELETING`.[^triggers-design][^trigger-states]

# How a fire creates a run

On every event matching a `RUNNING` trigger, core, on behalf of the trigger's owner:[^triggers-design][^trigger-lifecycle-manager]

1. processes `spec.template` as a Mustache template with the details of the event;[^template-processor]
2. builds the run spec from the processed template plus the trigger's `task` and `function` (or `workflow`);
3. takes as run kind the one run kind declared for the task kind; if there is not exactly one, the fire fails;
4. records `PRODUCEDBY` the trigger in the run's relationships (a `lifecycle` fire adds `CONSUMES` the observed object), and the fire in the run's `status.trigger`;
5. creates the run as `BUILT`, then performs `RUN`.

A failed run creation is logged: the trigger keeps running and fires again on the next event. The runs appear with the other runs of the project.

# Scheduler triggers

`spec.schedule` takes one of these forms:[^scheduler-actuator]

- five cron fields (minute, hour, day of month, month, day of week): core adds a seconds field of `0`, and a `*` day of week becomes `?`;
- six Quartz cron fields, starting with seconds; seconds may not be `*`;
- `@hourly`, `@daily`, `@weekly` or `@monthly`: fixed intervals of 1, 24, 168 or 720 hours, the first one hour after the trigger starts. `@yearly` passes the schema but is refused when the trigger starts.

A cron schedule fires at the earliest one minute after the trigger starts. The details of a scheduler fire are `schedule` and `timestamp`.[^scheduler-job]

# Lifecycle triggers

`spec.key` is a key of the trigger's project, complete or cut short: `store://<project>/<entity>/<kind>/<name>:<id>`, where any missing part matches anything (`store://my-project/dataitem/table` matches every version of every table). `spec.states` lists the states that fire: `CREATED`, `READY`, `UPLOADING`, `ERROR`, `DELETED`.[^lifecycle-actuator]

The details of a lifecycle fire are `key`, `state`, `timestamp` and `input`, the object that changed.[^lifecycle-listener] The template can use them, for example to pass the new object to the run.

# Examples

A scheduler trigger running the `python+job` task of `daily-etl` every day at 02:00:

```yaml
kind: scheduler
name: nightly-etl
project: my-project
spec:
  schedule: "0 2 * * *"
  task: python+job
  function: python://my-project/daily-etl:<id>
  template:
    parameters:
      batch_window: 24h
```

A lifecycle trigger running a job on every table that becomes `READY`, with the table as input:

```yaml
kind: lifecycle
name: on-new-table
project: my-project
spec:
  key: store://my-project/dataitem/table
  states:
    - READY
  task: python+job
  function: python://my-project/validate-table:<id>
  template:
    inputs:
      table: "{{input.key}}"
```

[^triggers-design]: Triggers design
[^trigger-base-spec]: Trigger base spec
[^trigger-service]: Trigger create checks
[^trigger-lifecycle-manager]: Run creation on FIRE
[^trigger-states]: Trigger states and actions
[^scheduler-actuator]: Scheduler actuator (schedule forms)
[^scheduler-job]: Scheduler fire details
[^lifecycle-actuator]: Lifecycle actuator (key matching)
[^lifecycle-listener]: Lifecycle fire details
[^template-processor]: Template processing (Mustache)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `lifecycle`

Schema: `schemas/specs/trigger/lifecycle.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.function` | string |  | Static reference to function |
| `spec.key` | string | **yes** | minLength 1; pattern `store://([^/]+)/(.+)` |
| `spec.states` | array<enum: `CREATED`, `DELETED`, `ERROR`, `READY`, `UPLOADING`> |  |  |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.template` | map<string, serializable> | **yes** |  |
| `spec.workflow` | string |  | Static reference to workflow |

## Kind `scheduler`

Schema: `schemas/specs/trigger/scheduler.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.function` | string |  | Static reference to function |
| `spec.schedule` | string | **yes** | Schedule definition as crontab; minLength 1; pattern `((((\d+,)+\d+|(\d+(\/|-|#)\d+)|\d+L?|\*(\/\d+)?|L(-\d+)?|\?|[A-Z]{3}(-[A-Z]{3})?) ?){5,7})|(@(yearly|monthly|weekly|daily|hourly))` |
| `spec.task` | string | **yes** | minLength 1 |
| `spec.template` | map<string, serializable> | **yes** |  |
| `spec.workflow` | string |  | Static reference to workflow |

<!-- END GENERATED: spec-reference -->
