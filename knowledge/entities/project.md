---
type: entity
title: Project Entity
description: The project, container of every other object and root of its files - naming rules, key, files store configuration, states and what deleting a project removes.
tags: [reference, project, files, delete]
sources:
  - id: project-dto
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-project/src/main/java/it/smartcommunitylabdhub/projects/Project.java
    title: Project object (name rules, key)
  - id: keys
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/commons/src/main/java/it/smartcommunitylabdhub/commons/Keys.java
    title: Name patterns and lengths
  - id: project-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-project/src/main/java/it/smartcommunitylabdhub/projects/lifecycle/ProjectFsmFactoryBuilder.java
    title: Project states
  - id: path-resolver
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/projects/service/ProjectAwarePathResolver.java
    title: Project base path
  - id: files-service
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-files/src/main/java/it/smartcommunitylabdhub/files/service/FilesService.java
    title: Default files store
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Files and ownership, Delete and finalize)
  - id: schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/project/project.json
    title: Project spec schema
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A project holds every other object: functions, workflows, tasks, runs, artifacts, dataitems, models, secrets, triggers and container images each belong to one project. It is also the root of their files.

# Name and key

- The name of a project is made of lowercase letters, digits and hyphens (`^[a-z0-9-]+$`), from 2 to 38 characters.[^project-dto][^keys]
- Its key is `store://<project>`.[^project-dto]
- Every object of the project names it in its `project` field.

# Files

All files of a project live under its base path, `<store>/<project>/`. The store is `spec.config.default_files_store` when the project sets it, otherwise the default store of the platform.[^path-resolver][^files-service] The project name is appended by core: set the store only (`s3://datalake`), not a path that already ends with the project name.

Under the base path, each version of an artifact, dataitem or model owns the folder `<entity>/<name>/<id>/`; anything else is raw project files.[^core-design]

# States

A project is `CREATED`, `READY` or `ERROR`, and passes through `DELETING` to `DELETED` when deleted. No state change is offered to callers as an action.[^project-fsm]

# Delete

Deleting a project deletes every object in it, one by one, then the project's shared content: its files (the whole base path), its secrets, labels and shares. The project is removed only when no child is left; a child that fails to delete moves the project to `ERROR`, and a child still being deleted (a run waiting for Kubernetes) makes the delete continue later.[^core-design]

# Examples

```yaml
kind: project
name: fraud-detection
metadata:
  description: "End-to-end fraud detection pipeline"
  labels:
    - finance
spec:
  config:
    default_files_store: "s3://datalake"
```

[^project-dto]: Project object (name rules, key)
[^keys]: Name patterns and lengths
[^project-fsm]: Project states
[^path-resolver]: Project base path
[^files-service]: Default files store
[^core-design]: Core design (Files and ownership, Delete and finalize)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `project`

Schema: `schemas/specs/project/project.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.artifacts` | array<object (Artifact)> |  |  |
| `spec.config` | object (ProjectConfig) |  |  |
| `spec.config.default_files_store` | string |  |  |
| `spec.dataitems` | array<object (DataItem)> |  |  |
| `spec.functions` | array<object (Function)> |  |  |
| `spec.models` | array<object (Model)> |  |  |
| `spec.source` | string |  |  |
| `spec.workflows` | array<object (Workflow)> |  |  |

<!-- END GENERATED: spec-reference -->
