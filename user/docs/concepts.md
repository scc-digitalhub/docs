# Core Concepts

This page explains the ideas the whole platform is built on. Read it before the task pages: most questions about "why does it work like this?" are answered here.

The platform rests on five ideas:

1. **Projects are containers.** Every object, file, execution and secret lives inside a project.
2. **Assets are data plus metadata.** Files and datasets are registered in a *catalog*, which describes them, versions them and tracks where they come from.
3. **Assets are stored in repositories.** The content sits in the S3 datalake or in the PostgreSQL database; the catalog points to it.
4. **Operations are defined, then executed.** A *function* describes something to execute; each execution is a *run*.
5. **Automation composes operations.** *Workflows* chain runs into pipelines; *triggers* start runs on a schedule or on events.

## Core: catalog and orchestrator

**Core** is the central service of the platform. It has two roles:

- **Catalog**: it stores the description (metadata) of every object of every project, with versions, states, ownership, audit information and the relationships between objects.
- **Orchestrator**: it executes functions as runs on Kubernetes, gives each run its environment (resources, credentials, storage access, secrets), tracks it, and runs the automations.

Every client talks to core: the [console](components/dh_console.md) (web UI), the [Python SDK](https://scc-digitalhub.github.io/sdk-docs), the [CLI](cli/usage.md), AI agents through [MCP](tasks/mcp.md), and any application through the REST API with a [personal access token](tasks/pat.md). What you do in one client is visible in all the others: they are views on the same catalog.

Inside a [workspace](tasks/workspaces.md) or a run, the clients are already configured: the endpoint and your credentials are in the environment. From your own computer, use the [CLI](cli/usage.md) to log in and to export the configuration and credentials.

## Projects

A **project** is the base unit of work: a container for everything related to one scenario or application. It acts as:

- the **root of the catalog**: functions, workflows, runs, artifacts, data items, models, secrets and triggers each belong to one project;
- the **root of the files**: all files of the project live under one base path of the datalake, `<store>/<project>/`;
- the **space for operations**: runs execute in the context of their project, and what they produce is registered there.

A project is also the space of collaboration. Members of a project share its objects, files, secrets and runs. A project is private to its owner until it is [shared](tasks/projects.md#share).

Deleting a project deletes everything in it: every object, its files, its secrets.

Project names are made of lowercase letters, digits and hyphens, from 2 to 38 characters.

## Assets: data plus metadata

A research or AI project relies on assets: datasets, files, models, results, code. The platform manages each asset as two parts:

- the **content**: files in the datalake, or a table in the database;
- the **metadata**: a record in the catalog that describes the content and points to it.

Why not just use files? Because a bare file only has a name. A catalog entry adds what you need to find, trust and reuse it: who created it and when, a description and labels, a version history, a schema, the run that produced it and the data it was produced from. Assets in the catalog can be passed to runs by key, used by triggers, served as models, and shared with others with their context.

Bare files are still allowed: see [Storing Data](data-tasks/storing-data.md) for when to use which.

### Kinds of assets

| Entity | What it is |
| :--- | :--- |
| **Artifact** | Any file or folder: archives, configurations, reports, plots, binaries. |
| **Data item** | Data meant to be read as data: a table, a collection, a dataset. Tables can be read directly as DataFrames. |
| **Model** | A trained ML or AI model, with framework, algorithm, parameters and metrics. |

A data item and a model are artifacts with more meaning: the platform knows how to read a table, and how to serve a model. Functions and workflows are assets too: their code and configuration are versioned in the catalog like any other asset. See [Entities](entities.md) for the full list.

### The shape of an object

Every object in the catalog has the same structure, whatever client creates it:

```yaml
kind: table                  # the kind, within the entity type
name: customers              # the name; all versions share it
project: my-project          # the project it belongs to
metadata:                    # describes the object; editable
  description: "Customer records, cleaned"
  labels: [sales]
spec:                        # what the object is; fixed for a version
  path: s3://datalake/my-project/dataitem/customers/9d24.../data.parquet
status:                      # what happened to it; written by the platform
  state: READY
```

- **`kind`** selects the type within an entity: a data item can be a `table` or a generic `dataitem`; a function can be `python`, `container`, `mlflowserve`...
- **`metadata`** holds the description, the labels and the sections the platform fills in: audit (who created and updated it, when), versioning, relationships.
- **`spec`** is the definition: for an asset, where its content is; for a function, its code and configuration; for a run, its inputs, parameters and resources.
- **`status`** records the state and what the platform observed: files information, run results, service addresses, error messages.

The platform also adds an `id`, a `key`, the owner (`user`) and `extensions`.

### Keys

Every object has a unique **key**, which is how objects refer to each other:

```text
store://<project>/<entity>/<kind>/<name>:<id>    one specific version
store://<project>/<entity>/<kind>/<name>         the latest version
```

For example `store://analytics/dataitem/table/customers:9d249ef7762349e2a532e883ac4c378e`.

Keys are what you pass as **inputs** to a run, what a trigger watches, and what a serving function loads. Every object carries its own key: read it from the object (`dataitem.key` in the SDK, the *key* field in the console) instead of building it by hand.

Use a key **with** the `:<id>` part when you need a specific version, for example to make a run reproducible. A key without it always resolves to the latest version, which may change between two runs.

### Versions

Functions, workflows, artifacts, data items and models are **versioned**. All versions share the same name; each has its own `id`.

- **The spec of a version never changes.** To change the content or the definition, create the object again with the same name: the platform adds a new version. Logging a data item twice with the same name gives two versions.
- **Editing changes the metadata only.** In the console, `EDIT` updates the description, labels and other metadata; greyed-out fields belong to the spec and cannot change.
- **The latest version is the most recent one**, not necessarily a usable one: check that its state is `READY`.
- **Listing shows the latest version of each name.** Expand a row in the console, or ask the SDK for all versions, to see the others.
- **Deleting by name deletes every version.** To remove only one version, delete it by its `id`.

Projects, runs, secrets and triggers are not versioned.

### States

Objects with a lifecycle carry a **state** in `status.state`. The state changes only through actions, never by editing it:

- assets (artifacts, data items, models) are `CREATED`, then `UPLOADING` while their files are written, then `READY`, or `ERROR` if something failed;
- runs go through `CREATED`, `BUILT`, `READY`, `PENDING`, `RUNNING`, then end in `COMPLETED` or `ERROR` (services stay `RUNNING` until stopped). See [Monitor and Troubleshoot Runs](tasks/observability.md#run-states);
- triggers are `CREATED`, `RUNNING` (active), `STOPPED` or `ERROR`.

Some states are **transient**: the platform leaves them on its own (a run in `PENDING` or `RUNNING`, an object being deleted). Wait and read the object again.

An object in `ERROR` was created and then failed: read `status.message` to know why.

### Metadata

Every object gets metadata the platform tracks by itself: owner, creation and update times and authors, versions, and for assets the details of their files (path, size, content type, hash).

Each kind adds its own: a schema for tables, framework and algorithm for models, the service address for running services, metrics for runs and models.

Metadata can also carry **assertions** about the content, such as a data validation report or a profile of the data distribution. These are attached as [extensions](#extensions).

### Lineage

The catalog records **relationships** between objects, which together form the **lineage** of an asset:

| Relationship | Meaning |
| :--- | :--- |
| `consumes` | a run used an object as input |
| `produced_by` | an object was created by a run |
| `run_of` | a run executes a function or workflow |
| `step_of` | a run is a step of a workflow run |

You do not write these by hand: the platform records them when a run receives inputs by key and when its code returns or logs new objects. In the console, open an artifact, a data item, a model or a run and look at its **Lineage** tab to follow the chain from raw data to model.

Lineage only works for what the platform sees. A file downloaded from inside the code, or written to the datalake without registering it, is invisible to the catalog. Pass inputs as keys and log outputs as entities: see [How Runs Execute](tasks/run-execution.md#inputs-parameters-and-outputs).

### Extensions

**Extensions** attach extra, structured information to an object, beyond its spec and status. Typical uses are data validation reports and profiles on data items, evaluation results on models, and observability or guardrails on services. See the [Extensions reference](extensions/overview.md).

## Repositories

The catalog holds descriptions; the content lives in **repositories**:

- the **datalake** (S3 object storage) holds files: artifacts, data items, models, and any other file of the project. It is the place for data that should be kept as immutable snapshots;
- the **database** (PostgreSQL, with extensions for geospatial, time-series and vector data) holds tables that change over time.

Content can also stay outside the platform: an asset can point to an `https://` URL or to another S3 bucket. The platform then registers it without owning it.

The [Storing Data](data-tasks/storing-data.md) page explains which repository to use and when.

## Operations: functions and runs

The platform separates **what** to execute from **each execution** of it.

A **function** is the definition of something executable: a unit of code that performs one task. Its spec holds the code (inline, a file, a git repository, an archive), the entry point (`handler`), the dependencies, and the **kind**, which selects the **runtime** that knows how to execute it: `python`, `container`, `dbt`, `mlflowserve`, `vllmserve-text`... Functions are versioned: changing the code creates a new version.

A **run** is one execution of a function. Its spec holds everything bound to that execution:

- **inputs**: keys of assets to read;
- **parameters**: plain values;
- **environment**: resources (CPU, memory, GPU, disk), volumes, environment variables, secrets.

Each run is fully described, tracked and kept: which version of the code, with which inputs and parameters, in which environment, with which logs, metrics, results and outputs. This is what makes executions observable, comparable and reproducible.

Functions follow a functional, stateless design: they receive inputs and parameters, and produce outputs. The platform turns them into runnable workloads and wires their inputs, credentials and resources.

### Actions and tasks

A runtime offers one or more **actions** on its functions. The most common are:

- `job`: execute the code once, as a batch job, until it completes;
- `serve`: start a service that stays up and answers requests;
- `build`: build a container image with the code and its dependencies, to start later runs faster;
- `pipeline` (workflows): execute a workflow.

The pairing of a function with an action is a **task**, such as `python+job`. The platform creates tasks for you when you run a function; the run's kind names its task, as in `python+job:run`. In the console, each action is a tab of the function page, where its runs are listed and created.

In short: you define a **function**, choose an **action**, and every execution is a **run**.

### Jobs, services and workflows

- A **job** runs to completion and ends `COMPLETED` or `ERROR`. Its resources are then released.
- A **service** runs until stopped, and exposes an address inside the platform. See [Services](tasks/services.md).
- A **workflow** run executes a pipeline of steps, each one a run of its own. See [Workflows](tasks/workflows.md).

### The execution model: personal, shared, ephemeral

Runs execute on a shared Kubernetes cluster. Three rules follow, and explain most surprises:

- **Personal**: every run belongs to a user and a project. It reads and writes data with its owner's credentials, and only within its project.
- **Shared**: compute nodes are pools of resources. The cluster decides where a run executes. Requests reserve resources for the run, quotas protect the shared pool, and limits stop a misbehaving run from harming others.
- **Ephemeral**: every run starts from a clean environment and is cleaned up when it ends. Its local disk, installed packages and temporary files are gone. Only what it saved to the catalog or the repositories remains, together with its logs, metrics and status.

[How Runs Execute](tasks/run-execution.md) explains what this means for your code.

## Automation

- **Workflows** compose functions into a pipeline, a directed acyclic graph where the outputs of one step become the inputs of the next. See [Workflows](tasks/workflows.md).
- **Triggers** start a run of a function automatically, on a schedule or when an object changes state, for example every time a new table is `READY`. See [Triggers](tasks/triggers.md).

Both produce ordinary runs, tracked like any other.

## Where to go next

- [Entities](entities.md): every type of object, its kinds and states.
- [Storing Data](data-tasks/storing-data.md): where to keep your data.
- [How Runs Execute](tasks/run-execution.md): what happens when a function runs.
- [Monitor and Troubleshoot Runs](tasks/observability.md): logs, metrics and common failures.
- [FAQ](faq.md): answers to the most frequent questions.
