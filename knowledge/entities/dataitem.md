---
type: entity
title: Dataitem Entity
description: Dataitems, versioned data of kind dataitem, table or croissant - registering data by path (s3, https, sql), the table schema, uploading files through the UPLOADING state, states and actions, and using dataitems in runs.
tags: [reference, how-to, dataitem, table, data, files]
sources:
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: Core MCP primer for agents
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Files and ownership)
  - id: dataitem-fsm
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-dataitem/src/main/java/it/smartcommunitylabdhub/dataitems/lifecycle/DataItemFsmFactoryBuilder.java
    title: Dataitem states and actions
  - id: dataitem-specs
    resource: https://github.com/scc-digitalhub/digitalhub-core/tree/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-dataitem/src/main/java/it/smartcommunitylabdhub/dataitems/specs
    title: Dataitem specs (dataitem, table, croissant; table schema)
  - id: path-processor
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/application/src/main/java/it/smartcommunitylabdhub/core/files/BaseFilesPathProcessor.java
    title: Path assigned on UPLOADING
  - id: files-controller
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/component-files/src/main/java/it/smartcommunitylabdhub/files/controllers/BaseEntityFilesController.java
    title: Files of an object (download, upload, info)
  - id: changelog
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/CHANGELOG.md
    title: Core changelog (croissant ml dataitem)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:13:50Z }
---

A dataitem is data tracked by core: files of a dataset, or a database table. Dataitems are versioned; the key of a version is `store://<project>/dataitem/<kind>/<name>:<id>`.

# Kinds

| Kind | What it is | Spec |
| :--- | :--- | :--- |
| `dataitem` | Data of any format. | `path` |
| `table` | Tabular data (files or a database table), with an optional column schema. | `path`, `schema` |
| `croissant` | A dataset described with Croissant, a metadata format for ML datasets.[^changelog] | `path` |

`spec.path` is where the data is.[^dataitem-specs] Data is registered by path: `s3://…` and `https://…` for files, `sql://…` for database tables. Files are never sent inside the object.[^primer]

## Table schema

A `table` can describe its columns in `spec.schema.fields`. Each field has a `name` and a `type`, and optionally `title`, `description`, `format`, `example` and `constraints`. The types are `string`, `number`, `integer`, `boolean`, `object`, `array`, `date`, `time`, `datetime`, `year`, `yearmonth`, `duration`, `geopoint`, `geojson` and `any`.[^dataitem-specs]

# Registering existing data

When the data already exists, create the dataitem with its location in `spec.path`, then perform `READY`.[^primer][^dataitem-fsm] Data outside the project's own folders is never owned: deleting the dataitem leaves it in place.[^core-design]

# Uploading new files

1. Create the dataitem, of the kind it should have. `spec.path` may be left out.
2. Perform `UPLOAD`: the dataitem moves to `UPLOADING`. Core sets an empty `spec.path` to the dataitem's own folder, `<store>/<project>/dataitem/<name>/<id>/`, or checks the path given: inside the dataitem folders it must be a folder of the same name (any version), inside the folder of another entity it is refused, and anywhere else it is accepted but not owned. An invalid path moves the dataitem to `ERROR`.[^core-design][^path-processor]
3. Write the files to `spec.path`: directly with storage credentials, or through upload links, which core issues only while the object is `UPLOADING` and only inside its folder.[^core-design][^files-controller]
4. Perform `READY` when the files are in place, with the updated files info, or `ERROR` if the upload failed.[^core-design][^dataitem-fsm]

To add or replace files later, perform `UPLOAD` again on a `READY` dataitem. The content changes in place, and `UPLOADING` is not a lock.[^core-design]

Moving local files to the store is the job of a client: see [Storage and Services](../cli/storage-and-services.md) for the CLI.

# States and actions

| State | Actions available |
| :--- | :--- |
| `CREATED` | `UPLOAD`, `READY`, `ERROR` |
| `UPLOADING` | `READY`, `ERROR` |
| `READY` | `UPLOAD`, `READY`, `ERROR` |
| `ERROR` | `UPLOAD`, `READY`, `ERROR` |

Deleting passes through `DELETING` to `DELETED`.[^dataitem-fsm] Get the files of a dataitem for download links and files info.[^files-controller]

# Using a dataitem in a run

A run that consumes a dataitem names its key in `spec.inputs`, for run kinds that have inputs (for example `python+job:run`, `dbt+transform:run`):[^primer]

```yaml
spec:
  inputs:
    dataset: store://my-project/dataitem/table/transactions-clean:<id>
```

How code inside the run reads and writes dataitems is covered in [Handler Authoring](../sdk/handler-authoring.md) and [Data, Models and Metrics](../sdk/data-models-and-metrics.md).

# Delete

Deleting a version removes its own folder, `<store>/<project>/dataitem/<name>/<id>/`, once no other version of the same name still uses it. Data outside the project's folders is never removed.[^core-design]

# Examples

```yaml
kind: table
name: transactions-clean
project: my-project
metadata:
  description: "Cleaned transaction records"
  labels:
    - silver
spec:
  path: s3://datalake/my-project/curated/transactions-clean.parquet
  schema:
    fields:
      - name: transaction_id
        type: string
      - name: amount
        type: number
      - name: is_fraud
        type: integer
```

[^primer]: Core MCP primer for agents
[^core-design]: Core design (Files and ownership)
[^dataitem-fsm]: Dataitem states and actions
[^dataitem-specs]: Dataitem specs (dataitem, table, croissant; table schema)
[^path-processor]: Path assigned on UPLOADING
[^files-controller]: Files of an object (download, upload, info)
[^changelog]: Core changelog (croissant ml dataitem)

<!-- BEGIN GENERATED: spec-reference -->
<!-- Do not edit: regenerate with scripts/generate_agent_knowledge.py -->

# Schema

## Kind `croissant`

Schema: `schemas/specs/dataitem/croissant.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `dataitem`

Schema: `schemas/specs/dataitem/dataitem.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |

## Kind `table`

Schema: `schemas/specs/dataitem/table.json`

| Field | Type | Required | Notes |
| :--- | :--- | :---: | :--- |
| `spec.path` | string | **yes** | URI pointing to the content; minLength 1 |
| `spec.schema` | object (TableSchema) |  |  |
| `spec.schema.fields` | array<object (Field)> |  |  |

<!-- END GENERATED: spec-reference -->
