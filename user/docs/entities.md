# Entities

This page lists every type of object (entity) the platform manages, with its kinds, versioning and lifecycle. The ideas behind them (projects, keys, versions, states, lineage) are explained in [Core Concepts](concepts.md).

| Entity | Versioned | What it is | Manage it |
| :--- | :---: | :--- | :--- |
| [Project](#projects) | no | The container of every other object, and the root of its files. | [Projects](tasks/projects.md) |
| [Artifact](#artifacts) | yes | Any file or folder. | [Data and Transformations](data-tasks/data.md) |
| [Data item](#data-items) | yes | Data: files or database tables. | [Data and Transformations](data-tasks/data.md) |
| [Model](#models) | yes | A trained ML or AI model. | [ML Models](ml-tasks/models.md) |
| [Function](#functions-and-runtimes) | yes | Something to execute, of a runtime kind. | [Functions](tasks/functions.md) |
| [Workflow](#workflows) | yes | A pipeline of function runs. | [Workflows](tasks/workflows.md) |
| [Run](#runs-and-tasks) | no | One execution of a function or workflow. | [Functions](tasks/functions.md#runs) |
| [Trigger](#triggers) | no | Starts runs on a schedule or on events. | [Triggers](tasks/triggers.md) |
| [Secret](#secrets) | no | A named sensitive value of a project. | [Secrets](tasks/secrets.md) |
| [Container image](#container-images) | yes | A container image built by the platform. | console |

Every object follows the same structure (`kind`, `name`, `project`, `metadata`, `spec`, `status`) and has a unique key, `store://<project>/<entity>/<kind>/<name>:<id>`: see [The shape of an object](concepts.md#the-shape-of-an-object) and [Keys](concepts.md#keys).

## Projects

A *project* scopes an AI application or a scenario. It contains the code (functions and workflows), the assets (artifacts, data items, models), the executions (runs), the automations (triggers) and the configuration (secrets) of the application, and it is the root folder of their files in the datalake.

The project is also the space of collaboration: the users it is shared with work on the same objects, runs, secrets and files.

The key of a project is `store://<project>`. Projects are not versioned; deleting a project deletes everything it contains.

## Assets

Assets are content (files in the datalake, or tables in the database) registered in the catalog with metadata. All asset entities are versioned and share the same lifecycle:

| State | Meaning |
| :--- | :--- |
| `CREATED` | The object is registered; its content is not confirmed yet. |
| `UPLOADING` | Files are being written. |
| `READY` | The content is in place and the asset can be used. |
| `ERROR` | The upload or registration failed: see `status.message`. |

An asset is either **uploaded** (its files are written into the project's own folder, `<project>/<entity>/<name>/<id>/`, which the platform owns and deletes with the version) or **registered** from an existing location (`s3://`, `https://`, `sql://`), which the platform only points to and never deletes.

Which asset to use, and where to store it, is covered in [Storing Data](data-tasks/storing-data.md).

### Artifacts

An *artifact* is a file or folder of any type: archives, configurations, reports, plots, binaries, pickled objects. Its only kind is `artifact`. It is the most generic asset: use it when the content has no more specific meaning for the platform.

### Data items

A *data item* is data meant to be read as data. Its kinds are:

- `table`: tabular data, either files (CSV, Parquet) or a table in the database (`sql://` path). A table can carry a schema, and can be read directly as a DataFrame with the SDK;
- `dataitem`: data of any other format;
- `croissant`: a dataset described with the [Croissant](https://docs.mlcommons.org/croissant/) metadata format.

Data items registered in the datalake are meant to be immutable snapshots: to change the data, log a new version. Tables in the database can instead change in place while keeping a single version. See [Storing Data](data-tasks/storing-data.md).

### Models

A *model* represents a trained ML or AI model: its files, plus the framework and algorithm used, the hyperparameters, and the metrics recorded during training or evaluation. Metrics let you compare versions and pick the best one: see [Metrics](ml-tasks/metrics.md).

The generic kind `model` accepts any format. Specific kinds (`sklearn`, `mlflow`, `huggingface`, `onnx`, `tflite`, and the TVM kinds) carry framework-specific metadata, and some of them can be served without writing code by the model serving runtimes. See [ML Models](ml-tasks/models.md) and [Serving Machine Learning Models](ml-tasks/serving-ml-models.md).

## Functions and runtimes

A *function* is the definition of something the platform executes: a data transformation, a training job, a validation, an inference service, an LLM. Its spec holds the code or the model to use, the entry point, the dependencies and other configuration. Changing the spec creates a new version, so every execution can be traced back to the exact code it ran.

The kind of a function selects its **runtime**: the component that turns the function's definition into an actual execution (a Kubernetes job, a service, an image build). The runtime also decides which **actions** the function offers, such as `job`, `serve` or `build`. Examples of runtimes are Python, Container, DBT, the model serving runtimes and the LLM serving runtimes: see the [Runtimes reference](runtimes/overview.md).

Runtimes are the main extension point of the platform: new runtimes add new kinds of functions without changing the way they are defined and executed.

## Runs and tasks

A *run* is one execution of an action on a function (or a workflow). Its spec holds the inputs (asset keys), the parameters and the environment (resources, volumes, environment variables, secrets); its status holds the state, the results, the outputs and, for services, the address. Runs are not versioned: each is a record of one execution, kept with its logs and metrics after it ends.

A *task* pairs a function with an action, for example `python+job`, and holds the defaults for its runs. The platform creates tasks when you run a function: you work with functions and runs.

Functions and runs can represent very different scenarios:

- jobs that prepare and transform data;
- ML model training and validation experiments;
- data analysis producing reports and evidence;
- a model exposed as an inference service (API);
- a Retrieval Augmented Generation (RAG) application;
- a monitoring application that checks data and predictions for drift and triggers a new training;
- a Federated Learning algorithm across distributed nodes.

What happens during a run is explained in [How Runs Execute](tasks/run-execution.md).

## Workflows

A *workflow* organizes runs in a pipeline: a Directed Acyclic Graph (DAG) where each node is a run of a function, and the outputs of one step feed the inputs of the next. Workflows are versioned like functions, and each execution is a run, whose steps are runs of their own linked to it.

The workflow kind is `hera`, written in Python with [Hera](runtimes/hera.md) and executed by Argo Workflows. See [Workflows](tasks/workflows.md).

## Triggers

A *trigger* starts a run of a given function task automatically:

- `scheduler`: on a cron-like schedule;
- `lifecycle`: when an object matching a key reaches a state, for example when a new table becomes `READY`.

A trigger holds a template of the run to create, which can use values from the event. See [Triggers](tasks/triggers.md).

## Secrets

A *secret* is a named sensitive value of a project (a password, a token, an API key). The object only names the secret; its value is stored apart, in the project's secret store. Runs that list a secret receive it as an environment variable. See [Secrets](tasks/secrets.md).

## Container images

A *container image* records an image built by the platform, for example by the `build` action of a Python function. Later runs of the function use the built image instead of installing their dependencies at every start.

## Services

A service is not a separate entity: it is a run of a **serve** action, which stays up and answers requests. Services expose some function as an API: a model inference, a support functionality like embeddings or ranking, an LLM. They are often the entry points of AI applications.

Each serve run creates a Kubernetes service with a dedicated address, reachable from inside the platform. The protocol depends on the runtime:

- the LLM serving runtimes, such as [vLLM](runtimes/llmserve.md), expose an OpenAI-compatible HTTP API;
- the [Python](runtimes/python.md) serverless runtime exposes an arbitrary Python function as an HTTP endpoint;
- the [MLflow](runtimes/mlflowserve.md) and [Scikit-learn](runtimes/sklearnserve.md) serving runtimes expose models through the [Open Inference v2](https://kserve.github.io/website/docs/concepts/architecture/data-plane/v2-protocol) protocol, over HTTP and gRPC;
- the [container](runtimes/container.md) runtime exposes a container image as a custom HTTP endpoint.

Through the console, the SDK and the CLI you can test a service by sending requests to it. See [Services](tasks/services.md).

## Extensions

*Extensions* attach extra, structured information or functionality to objects:

- data validation and profiling results on data items;
- validation and profiling results on models;
- observability, monitoring and guardrails on service runs, such as the Envoy gateway integration for metrics and tracing.

Extensions can be added when an object is created or by a later run. For example, a [trigger](tasks/triggers.md) can start a validation function every time a new version of a data item is created, and the validation report is attached to that data item. See the [Extensions reference](extensions/overview.md).
