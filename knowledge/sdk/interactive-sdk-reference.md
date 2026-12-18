---
type: sdk
title: Notebook SDK Reference
description: Compact reference of `import digitalhub as dh` for notebooks and scripts — configuration, projects, entities, running functions and workflows, reading runs, and YAML export and import.
tags: [reference, sdk, python, notebook, project, function, workflow, run]
sources:
  - id: sdk-api
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/__init__.py
    title: SDK top-level functions
  - id: sdk-project-crud
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/project/crud.py
    title: SDK project functions
  - id: sdk-project
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/project/_base/entity.py
    title: SDK Project methods
  - id: sdk-function
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/function/_base/entity.py
    title: SDK Function.run
  - id: sdk-workflow
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/workflow/_base/entity.py
    title: SDK Workflow.run
  - id: sdk-run
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/run/_base/entity.py
    title: SDK Run methods
  - id: sdk-export
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_processors/context/crud.py
    title: SDK export of entities
  - id: sdk-import
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_processors/context/executable.py
    title: SDK import of functions and workflows
  - id: sdk-client-config
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/stores/client/common/config.py
    title: SDK client configuration
  - id: core-run-create
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-run/src/main/java/it/smartcommunitylabdhub/runs/controllers/RunContextController.java
    title: Core run creation (BUILD and RUN of a new run)
  - id: core-run-schema
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/run/python+job:run.json
    title: Schema of python+job runs
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: MCP primer
  - id: runtime-python
    resource: https://pypi.org/project/digitalhub-runtime-python/0.16.0/
    title: digitalhub-runtime-python 0.16.0 (python function and run classes)
  - id: sdk-docs-hera
    resource: https://github.com/scc-digitalhub/docs/blob/88adb6491bbb2578055755a50901aa141576ecc8/sdk/docs/reference/runtimes/hera/hera-pipeline/create.md
    title: SDK documentation, "Create a Hera Workflow"
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

For what the SDK is, its packages and its configuration, see [Python SDK Overview](overview.md). The objects these
functions create and read are those of the core model: see [the entity pages](../entities/overview.md).

# Configuration

The SDK reads core's endpoint and the credentials from environment variables or from `~/.dhcore.ini` (another path
in `DH_CONFIG`), which can hold several profiles[^sdk-client-config]:

```python
import digitalhub as dh

dh.get_current_profile()
dh.set_current_profile("<profile>")
dh.refresh_token()
```

# Projects

```python
project = dh.get_or_create_project("fraud-detection")   # get it, or create it if missing
project = dh.get_project("fraud-detection")
projects = dh.list_projects()
dh.delete_project("fraud-detection")                    # cascade=True by default: deletes its entities too
```

`get_or_create_project` also accepts `description`, `labels`, `config`, `context` (the local folder of the
project) and `extensions`, used when it creates the project[^sdk-project-crud].

# Entities

Every entity type has the same family of functions, at the top level (`dh.get_function(…)`, with `project=` when
the identifier is a name) and as methods of the project (`project.get_function(…)`)[^sdk-api][^sdk-project]:

| Function | What it does |
| :--- | :--- |
| `new_<type>(name, kind, …)` | Creates an entity (a secret takes `name` and `secret_value`, no kind). For versioned types, a name already used creates a new version. |
| `get_<type>(identifier, entity_id=None)` | Gets an entity by name or key; without an id, the latest version. |
| `get_<type>_versions(identifier)` | Lists the versions of a versioned entity. |
| `list_<type>s(…)` | Lists the entities of the project. |
| `update_<type>(entity)` | Sends an entity object to core as an update: metadata and extensions change, the spec never does (a new spec is a new version, made with `new_<type>`)[^primer]. |
| `delete_<type>(identifier, …)` | Deletes an entity. |
| `import_<type>(file=…)` | Creates an entity from a YAML file (see below). |
| `load_<type>(file)` | Like `import_<type>`, but updates the entity when it already exists. |

The types are `function`, `workflow`, `run`, `artifact`, `dataitem`, `model`, `secret`, `trigger` and
`containerimage`; `task` functions exist too, but tasks are found or created for a run, not by hand[^primer].
Reading and logging dataitems, artifacts and models is in
[Data, Models and Metrics](data-models-and-metrics.md).

# Running functions

`project.new_function` takes the spec of the kind as keyword arguments; for kind `python` the runtime package
reads the code from a local file (`code_src`) and stores it in `spec.source`[^runtime-python]:

```python
fn = project.new_function(
    name="train-rf",
    kind="python",
    python_version="PYTHON3_12",
    code_src="src/train.py",
    handler="train",
    requirements=["scikit-learn", "joblib"],
)
```

`fn.run(action, wait=False, log_info=True, extensions=None, **kwargs)` creates a run of the function for the action
(`job`, `serve`, `build`, … as the kind allows) and returns it; `kwargs` are the values of the run's
spec[^sdk-function]. Core builds and runs a new run as soon as it is created, unless it is a local
execution[^core-run-create]. With `wait=True` the call returns when the run is `COMPLETED`, `ERROR` or
`STOPPED`[^sdk-run]; for `serve` runs of the python runtime it returns once the service is deployed[^runtime-python].

```python
run = fn.run(
    action="job",
    inputs={"train_data": dataset.key},          # store keys
    parameters={"n_estimators": 200},            # plain values
    resources={"cpu": "1", "mem": "2Gi"},
    wait=True,
)
```

`resources` takes `cpu`, `mem`, `gpu` and `disk` as strings[^core-run-schema]. For `python` jobs,
`local_execution=True` runs the handler in the notebook's own Python process instead of the
cluster[^runtime-python][^core-run-schema].

## Reading a run

| Method | What it gives |
| :--- | :--- |
| `run.refresh()` | Reloads the run; then read `run.status.state`. |
| `run.wait()` | Polls until the run ends (see above). |
| `run.logs()` | The logs of the run. |
| `run.metrics`, `run.log_metric(…)` | The metrics of the run. |
| `run.stop()`, `run.resume()` | Perform `STOP` or `RESUME` on the run. |
| `run.outputs()`, `run.output(name)` | Python runs: the entities in `status.outputs`. |
| `run.results()`, `run.result(name)` | Python runs: the values in `status.results`. |
| `run.invoke(method="POST", url=None, **kwargs)` | Python `serve` runs: an HTTP request to the service (`json=…`, `data=…` as in `requests`). |

The first five are SDK methods of every run[^sdk-run]; the last three come with
`digitalhub-runtime-python`[^runtime-python].

```python
serve_run = api_fn.run(action="serve", init_parameters={"model_key": model.key}, wait=True)
response = serve_run.invoke(json={"features": [120.5, 0, 1, 4]})
print(response.json())
```

# Running workflows

A workflow runs the same way, `wf.run(action, wait=False, …)`, always on the cluster[^sdk-workflow]. For kind `hera`,
build it, then run the pipeline with values for its workflow parameters[^sdk-docs-hera]:

```python
wf = project.new_workflow(name="etl-pipeline", kind="hera", code_src="src/pipeline.py", handler="pipeline")
wf.run(action="build", wait=True)
wf.run(action="pipeline", parameters={"url": "https://example.org/data.csv"}, wait=True)
```

Writing the pipeline source is described in [Workflow Pipeline DSLs](workflow-pipelines-dsl.md).

# Export and import

`entity.export()` writes the entity as a YAML file in the project's context folder and returns the file's path;
`project.export()` writes the project[^sdk-export]. `import_function(file=…)` (and the other `import_*`) creates
the entity described by a YAML file, and fails if it already exists; `reset_id=True` gives it a new
id[^sdk-import][^sdk-project].

```python
path = fn.export()                       # <context>/functions-<id>.yaml
copy = project.import_function(file=path)   # on the project, reset_id defaults to True
```

[^sdk-client-config]: SDK client configuration
[^sdk-project-crud]: SDK project functions
[^sdk-api]: SDK top-level functions
[^sdk-project]: SDK Project methods
[^runtime-python]: digitalhub-runtime-python 0.16.0 (python function and run classes)
[^sdk-function]: SDK Function.run
[^core-run-create]: Core run creation (BUILD and RUN of a new run)
[^sdk-run]: SDK Run methods
[^core-run-schema]: Schema of python+job runs
[^sdk-workflow]: SDK Workflow.run
[^sdk-docs-hera]: SDK documentation, "Create a Hera Workflow"
[^sdk-export]: SDK export of entities
[^sdk-import]: SDK import of functions and workflows
[^primer]: MCP primer
