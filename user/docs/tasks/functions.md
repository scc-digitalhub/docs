# Define and Execute Functions

**Functions** are the logical description of something that the platform may execute and track for you. A function may represent code to run as a job, an ML model inference to be used as batch procedure or as a service, a data validation, etc.

In the platform we perform **actions** over functions, such as job execution, deploy, container image build. The pairing of a function with an action is a **task** (for example `python+job`), which the platform creates for you. A single execution of an action is called **run**, and the platform keeps track of these runs, with metadata about function version, operation parameters, and runtime parameters for a single execution.

They are associated with a given **runtime**, which implements the actual execution and determines which actions are available. Examples are DBT, Container, Python, etc. Runtimes  are highly specialized components which can translate the representation of a given execution, as expressed in the run, into an actual execution operation performed via libraries, code, external tools etc.

Runtimes define the key point of extension of the platform: new runtimes may be added in order to implement the low-level logic of "translating" the high level operation definition into an executable run. For example, DBT runtime allows for defining the transformation as a task that, given the input table reference,
produces a dataset appyling the function defined as SQL code. The runtime in this case is responsible for converting the specification and the references to a dedicated Kubernetes Job that runs DBT transformation and stores the corresponding dataset.

The set of the supported runtimes is documented in [Runtimes Reference section](../runtimes/overview.md). Independently of the specific runtime implementation, the flow of actions
with respect to the function definition and execution is the following:

- define a new function providing its name, runtime, definition (e.g., source code), and configuration (e.g., dependencies). The function definition is saved by the project. Each change to the function spec creates a new function version so that the executions of different function versions are independently tracked.
- run an action of the function, providing the environment of the execution (e.g., the Kubernetes resources it needs), the parameters and the inputs (if any). This creates a new run, tracked by the platform.

See [How Runs Execute](run-execution.md) for what happens during a run and how to write code that works there, and [Monitor and Troubleshoot Runs](observability.md) to follow it.

The definition and execution of the functions may be performed either via UI or via Python SDK.

## Management via UI

### Functions

Functions can be created and managed as *entities* from the console. You can access them from the dashboard or the left menu. You can:

- `create` a new function
- `expand` a function to see its 5 latest versions
- `show` the details of a function
- `edit` a function
- `delete` a function
- `filter` functions by name and kind

![Function list](../images/console/function-list.png)

Here we analyze how to [create](#create), [read](#read), [update](#update) and [delete](#delete) functions using the UI, similarly to what can be done through the SDK.

#### Create

Functions can be created either from scratch or from a preconfigured template. Templates for common use cases, such as deploying LLMs or performing machine learning related tasks with Python, are available.

Click `CREATE` and a three-step form will be shown, the first step being the selection of either a template or a kind:

![Function form](../images/console/function-form.png)

Mandatory fields are:

- **`Name`**: name and identifier of the function
- **`Kind`**: kind of function

Metadata fields are optional and may be updated later.

- **`Description`**: a human-readable description
- **`Labels`**: list of labels
- **`Name`**: name of the function
- **`Audit`**: who created and last updated the function, and when (filled in by the platform)
- **`Embedded`**: whether the function is listed in full inside the project's definition, or only by its reference and base metadata
- **`Openmetadata`**: whether to publish the function's metadata to OpenMetadata, when the platform integrates it
- **`Relationships`**: links to other objects, such as the run that produced it (see [Lineage](../concepts.md#lineage))
- **`Versioning`**: a version label for this version of the function

Spec fields are specified in the third step and will change depending on the function's kind.

#### Read

Click `SHOW` to view a function's details.

![Function read](../images/console/function-read.png)

Tabs next to `SPEC` will change depending on the function's `kind`. Some of them allow you to create runs, but we will see this in a [later section](#runs).

On the right side, all versions of the resource are listed, with the current one highlighted. By clicking a different version, values displayed will change accordingly.

The `INSPECTOR` button will show a dialog containing the resource in JSON format.

![Function inspector](../images/console/function-inspector.png)

The `EXPORT` button will download the resource's information as a yaml file.

#### Update

You can update a function by clicking `EDIT`. Greyed-out fields may not be updated.

#### Delete

You can delete a function from either its detail page or the list of functions, by clicking `DELETE`.

### Runs

#### Create

A run represents the execution of a task through a function. As such, the starting point to create a run is the function it is based on. Select one of the functions you created. You will notice multiple tabs at the top: some of the `kind`-specific tabs correspond to a task that can be executed.

![Function build under RUNS tab](../images/console/function-build-tab.png)

Click `CREATE` to create a new run. You will start a 3-steps process to create a run.

The **first** step will ask for parameters that depend on the function's `kind` and the task you are creating the run for, but will generally also ask if you wish to configure resources to allocate, environment variables, secrets, volumes and node modules.

The **second** step will ask, if applicable, to specify inputs, outputs and parameters.

The **third** step will simply present a recap.

![Run create](../images/console/run-create.png)

#### View and manage

By going through a function's tabs, you can access the corresponding runs, but you may also access all runs from the *Runs* section in the left menu (also available as *Jobs and runs* in the dashboard).

![Run list](../images/console/run-list.png)

Click on a run to view its details, such as its specifications, inputs, outputs, logs and metrics.

![Run overview](../images/console/run-overview.png)

## Management via SDK

Functions can be created and managed as *entities* with the SDK CRUD methods.
Check the [SDK Functions documentation](https://scc-digitalhub.github.io/sdk-docs/objects/function/entity/) for more information.
