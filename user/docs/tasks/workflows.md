# Manage Workflows

Workflows allow for organizing the single operations in advanced management pipelines, to perform a series operation of data processing, ML model training and serving, etc. Workflows represent long-running procedures defined as Directed Acyclic Graphs (DAGs) where each node is a step: a run of a function of the project, executed by the platform.

The workflow runtime is based on [Hera](../runtimes/hera.md): pipelines are written in Python and executed by Argo Workflows. The Kubeflow Pipelines runtime (`kfp`) is deprecated: write new pipelines with Hera.

Like functions, workflows are versioned entities, managed via console UI or via Python SDK.

## How a workflow works

A workflow does not contain the logic of its steps: it **composes functions** that already exist in the project. Each function is developed and tested on its own, then the workflow says in which order to run them, and how the output of one step becomes the input of the next.

Running a workflow takes two actions, each a run:

1. **`build`** executes the pipeline code and compiles it into an Argo Workflows definition, stored in the workflow version. Build once per version: changing the code creates a new version, which needs its own build.
2. **`pipeline`** executes the compiled definition, with the values of the workflow's parameters. Run it as often as needed.

## Writing a pipeline

The pipeline code is a Python function, without arguments, that returns a Hera `Workflow`. Inside a `DAG`, the `step` helper adds a step that runs a function of the project:

```python
from hera.workflows import DAG, Parameter, Workflow
from digitalhub_runtime_hera.dsl import step


def pipeline():
    with Workflow(entrypoint="dag", arguments=Parameter(name="url")) as w:
        with DAG(name="dag"):
            download = step(
                template={"action": "job", "parameters": {"url": "{{workflow.parameters.url}}"}},
                function="download-data",
                outputs=["dataset"],
            )
            spire = step(
                template={"action": "job", "inputs": {"di": "{{inputs.parameters.di}}"}},
                function="process-spire",
                inputs={"di": download.get_parameter("dataset")},
            )
            measures = step(
                template={"action": "job", "inputs": {"di": "{{inputs.parameters.di}}"}},
                function="process-measures",
                inputs={"di": download.get_parameter("dataset")},
            )
            download >> [spire, measures]
    return w
```

The arguments of `step` are:

| Argument | Meaning |
| :--- | :--- |
| `function` | The name of the function to run. `function_id` optionally pins one version. |
| `template` | The run of the step: the `action` (required: `job`, `serve`, ... as the function allows) and run values such as `inputs`, `parameters`, `resources`, `secrets`. |
| `outputs` | The names of the outputs of the step's run that later steps can use. |
| `inputs` | Inputs of the step, taken from the outputs of other steps with `get_parameter("<output>")`. |
| `name` | Optional name of the step. |

Inside `template`, two kinds of placeholders are replaced when the step runs:

- `{{workflow.parameters.<name>}}`: a parameter of the workflow, given when the `pipeline` run starts;
- `{{inputs.parameters.<name>}}`: an input of the step, coming from another step.

Chain steps with `>>`: `a >> b` runs `b` after `a`, and `a >> [b, c]` runs `b` and `c` in parallel once `a` has completed.

## Passing data between steps

Steps do **not** pass data to each other directly: each step is a separate run, in its own container, which is deleted when it ends. What flows between steps is the **key** of an asset in the catalog. In the example above:

1. `download-data` produces a data item and declares it as its output `dataset`. For a Python function, this is the value its handler returns, named with the `@handler` decorator:

    ```python
    from digitalhub_runtime_python import handler

    @handler(outputs=["dataset"])
    def download(project, url: str):
        df = read_and_clean(url)
        return df          # stored as a table data item: its key is the output "dataset"
    ```

2. `outputs=["dataset"]` makes that output available to the workflow; `download.get_parameter("dataset")` passes its key to the next steps as their input `di`.
3. `process-spire` and `process-measures` receive the key in their run's `inputs`, so their handlers get the data item as an object, ready to read with `di.as_df()`.

Since every intermediate result goes through the catalog, each one is versioned, can be inspected after the pipeline ends, and is linked to the runs that produced and consumed it in the [lineage](../concepts.md#lineage). A step that writes files only to its local disk passes nothing to the next steps: see [How Runs Execute](run-execution.md#inputs-parameters-and-outputs).

## Running a workflow

```python
import digitalhub as dh

project = dh.get_or_create_project("my-project")

workflow = project.new_workflow(
    name="etl-pipeline",
    kind="hera",
    code_src="pipeline.py",
    handler="pipeline",
)

workflow.run(action="build", wait=True)
run = workflow.run(action="pipeline", parameters={"url": "https://example.org/data.csv"}, wait=True)
```

The functions used by the steps must exist in the project before the pipeline runs. Test each of them alone, as a remote run, before composing them: a step fails exactly as its function would.

## Step runs

The `pipeline` run is the run of the whole workflow; each step starts a run of its function, related to the pipeline run as one of its steps. Step runs are ordinary runs: they have their own logs, metrics, inputs and outputs, and are listed with the other runs.

- When a pipeline fails, open the step run that failed and read its status and logs: see [Monitor and Troubleshoot Runs](observability.md).
- Stopping or failing the pipeline run stops its running steps and fails the ones not started yet. Deleting it deletes its step runs.
- The progress of a pipeline run can be followed in the console, with the DAG viewer of the workflow (see below).

## Management via UI

Workflows can be created and managed as *entities* from the console. You can access them from the dashboard or the left menu. You can:

- `create` a new workflow
- `expand` a workflow to see its 5 latest versions
- `show` the details of a workflow
- `edit` a workflow
- `delete` a workflow
- `filter` workflows by name and kind

![Workflow list](../images/console/workflow-list.png)

We will now see how to [create](#create), [read](#read), [update](#update) and [delete](#delete) workflows using the UI, similarly to what is done with the SDK.

### Create

Click `CREATE` and a two-step form will be shown:

![Workflow form](../images/console/workflow-form.png)

Mandatory fields are:

- **`Name`**: name and identifier of the workflow
- **`Kind`**: kind of workflow

Metadata fields are optional and may be updated later.

- **`Description`**: a human-readable description
- **`Labels`**: list of labels
- **`Name`**: name of the workflow
- **`Audit`**: who created and last updated the workflow, and when (filled in by the platform)
- **`Embedded`**: whether the workflow is listed in full inside the project's definition, or only by its reference and base metadata
- **`Openmetadata`**: whether to publish the workflow's metadata to OpenMetadata, when the platform integrates it
- **`Relationships`**: links to other objects, such as the run that produced it (see [Lineage](../concepts.md#lineage))
- **`Versioning`**: a version label for this version of the workflow

In case of a `hera` workflow, the source code and handler fields are required as well.

### Read

Click `SHOW` to view a workflow's details.

![Workflow read](../images/console/workflow-read.png)

On the right side, all versions of the resource are listed, with the current one highlighted. By clicking a different version, values displayed will change accordingly.

The `INSPECTOR` button will show a dialog containing the resource in JSON format.

![Workflow inspector](../images/console/workflow-inspector.png)

The `EXPORT` button will download the resource's information as a yaml file.

In case of ``hera`` workflows, the executions of the workflow instances can be monitored with the corresponding DAG viewer.

![Workflow run](../images/pipeline.png)

### Update

You can update a workflow by clicking `EDIT`. Greyed-out fields may not be updated.

### Delete

You can delete a workflow from either its detail page or the list of workflows, by clicking `DELETE`.

## Management via SDK

Workflows can be created and managed as *entities* with the SDK CRUD methods.
Check the [SDK Workflows documentation](https://scc-digitalhub.github.io/sdk-docs/objects/workflow/entity/) for more information.
