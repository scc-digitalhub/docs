# How Runs Execute

Code that works in a notebook does not always work as a run. This page explains what happens when the platform executes a function, and what that means for the code you write. The concepts of function, action and run are introduced in [Core Concepts](../concepts.md#operations-functions-and-runs).

## Function and run: what goes where

The platform splits an execution in two:

- the **function** describes the implementation: the code, its entry point (`handler`), its dependencies, the Python version or the image;
- the **run** describes one execution: the inputs, the parameters, and the environment (resources, volumes, environment variables, secrets).

```python
import digitalhub as dh

project = dh.get_or_create_project("my-project")

func = project.new_function(              # the implementation
    name="train",
    kind="python",
    python_version="PYTHON3_12",
    code_src="src/train.py",
    handler="train",
    requirements=["scikit-learn==1.5.2", "pandas==2.2.3"],
)

run = func.run(                           # one execution
    action="job",
    inputs={"data": dataset.key},         # assets, by key
    parameters={"n_estimators": 200},     # plain values
    resources={"cpu": "2", "mem": "4Gi"},
    wait=True,
)
```

The same function can be run many times with different inputs, parameters and resources, and every run records exactly which version of the function it executed.

## What happens when a run executes

A run executed by the platform goes through these steps:

1. **Build the run.** The platform merges the function, the task and the run into a complete, immutable definition of the execution. From now on the run's spec cannot change. *(state `BUILT`)*
2. **Define the workload.** The runtime turns the definition into Kubernetes resources: a container image, a pod with the requested resources, volumes, environment variables and secrets. *(state `READY`)*
3. **Schedule.** The cluster waits until a node has the requested resources free, then starts the pod. *(state `PENDING`)*
4. **Initialize.** An init container prepares the working directory: it fetches the code (inline, from git, from an archive) and writes the configuration. For Python functions, the requirements are installed when the container starts, unless the image already contains them.
5. **Execute.** The runtime calls your handler, passing the inputs, already resolved to entities, and the parameters. *(state `RUNNING`)*
6. **Collect.** Return values become results and outputs; logs and metrics are recorded; the state and any error message are written in the run's status.
7. **Clean up.** When the run is `COMPLETED` or in `ERROR`, the platform removes its Kubernetes resources: the pod, its local disk, its volumes.

The run itself stays in the catalog, with its spec, status, logs, metrics and relationships.

When you call `func.run(...)` from the SDK, the platform performs steps 1 and 2 immediately; with `wait=True` the call returns when the run has ended.

## Every run starts from scratch

A run does not execute in your workspace: it gets a new, empty environment every time, built only from what the function and the run declare. The consequences are the most common source of surprises:

| In your notebook | In a run |
| :--- | :--- |
| Packages you installed with `pip install` are available. | Only the function's `requirements` (and what the image contains) are installed. A missing one fails with `ModuleNotFoundError`. |
| Files you downloaded or wrote are on disk. | The disk starts empty, except for the code. Files the code expects to find must come as inputs, or be downloaded by the code. |
| Variables from earlier cells are in memory. | Nothing is in memory: the handler receives only its inputs and parameters. |
| Your workspace's home folder is there. | The home folder is not mounted: runs cannot see it. |
| Files you write stay. | Everything written to the local disk is deleted at the end of the run. |
| The platform credentials are configured. | The platform credentials are also configured, for the run's owner: the SDK, S3 and the database work without extra setup. |

So, for a run to work:

- **declare every dependency** in `requirements`, with pinned versions;
- **pass data as inputs** by key, instead of reading local files;
- **save results** to the catalog (return them, or log them) or to the project's storage, never only to the local disk;
- **set resources**: the default allocation (a fraction of a CPU and a few hundred MB of memory) is meant for small tasks. See [Kubernetes Resources](kubernetes-resources.md).

## Dependencies and images

For Python functions, `requirements` are installed with pip every time a run starts. For heavy dependencies, this makes every run slow to start, and a temporary failure of the package index fails the run.

Run the **`build`** action once to build a container image with the code and its requirements:

```python
func.run(action="build", wait=True)
# optional: system packages, as shell commands run as root
func.run(action="build", instructions=["apt-get update && apt-get install -y libgl1"], wait=True)
```

When the build completes, the platform records the image in the function version, and later runs of that version start from it. Changing the code or the requirements creates a new function version, which needs its own build.

You can also start from your own image, with `base_image` (a Python image to extend) or `image` (a complete image), or package everything yourself with the [Container runtime](../runtimes/container.md).

## Inputs, parameters and outputs

The handler receives arguments by name:

| Handler argument | Comes from |
| :--- | :--- |
| a name in `inputs` | the asset with that key, as an SDK object: `Dataitem`, `Artifact` or `Model` |
| a name in `parameters` | the value as written in the run |
| `project` | the run's project |
| `run` | the run itself, for example to log metrics |

```python
def train(project, run, data, n_estimators: int = 100):
    df = data.as_df()                                    # input: a table data item
    model = fit(df, n_estimators)
    run.log_metric("accuracy", score(model, df), single_value=True)
    project.log_model(name="classifier", source="model.pkl")   # output: a new model version
```

- **Inputs** must be keys, such as `dataset.key`. A key passed in `parameters` arrives as a plain string, and the platform does not record that the run used it.
- **Outputs**: assets the handler logs with `project.log_*`, or returns, are linked to the run as `produced_by`. A returned DataFrame becomes a `table` data item; a returned number or string becomes a **result**; other objects are pickled as artifacts. Use the `@handler(outputs=[...])` decorator to name them.

After the run, read them with `run.outputs()` and `run.results()`.

Passing data this way is what builds the [lineage](../concepts.md#lineage) of your assets. Data the code downloads or writes by itself works, but is invisible to the catalog.

## Local and remote execution

Python jobs can also run in your current environment, without the cluster:

```python
run = func.run(action="job", local_execution=True)
```

The SDK executes the handler in your notebook's own Python process. The run is still recorded in the catalog, with its inputs, outputs and status, but it uses the workspace's packages, files and resources. This is ideal to debug quickly, but it hides the problems listed above: a function that works locally may still miss a dependency or a file when executed remotely.

Develop locally, then always test the remote execution (`local_execution=False`, the default) before relying on the function in a workflow or a trigger. The remote execution gives **dev/prod parity**: the same image and the same declarative setup every time.

## Jobs and services

- A **job** (`action="job"`) executes the handler once and ends `COMPLETED` or `ERROR`.
- A **service** (`action="serve"`) starts a server that calls the handler at each request, and stays `RUNNING` until you stop it. Its inputs are not passed to the handler: load what it needs in an `init` function. Stop services you no longer use: they hold their resources as long as they run. See [Services](services.md).

## Is my run reproducible?

A run is fully described: you can always see what it executed. Whether executing it again gives the same result depends on what it used:

| Reproducible | Not reproducible |
| :--- | :--- |
| a function version (its code is fixed) | |
| inputs with a version id (`...:9d24...`) | inputs without a version id: they resolve to the latest version |
| versioned data items | database tables and external URLs, whose content changes |
| pinned requirements, or a built image | unpinned requirements, which may install newer packages |
| parameters, including random seeds | randomness without a seed |

## Next

- [Monitor and Troubleshoot Runs](observability.md): logs, metrics and the most common failures.
- [Kubernetes Resources](kubernetes-resources.md): resources, profiles, volumes, environment variables and secrets.
- [Source code](code-source.md): code from files, git repositories and archives.
