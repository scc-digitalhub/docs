# Monitor and Troubleshoot Runs

A run executes in an isolated container on the cluster: you cannot watch it as you watch a notebook. To make up for this, the platform instruments every execution and keeps what it observes with the run:

- the **state** of the run and the **message** of any error;
- the **logs** of each container;
- the **metrics** your code logs, and the **resources** (CPU, memory, GPU) the run consumed;
- the **Kubernetes details**: pods, events, conditions;
- the **inputs, outputs and results**, and the lineage of the run.

All of this stays with the run after it ends, even though its containers are removed. How a run executes is explained in [How Runs Execute](run-execution.md).

## Where to look

| | Console | Python SDK | CLI |
| :--- | :--- | :--- | :--- |
| State and error message | run page | `run.refresh()`, then `run.status.state`, `run.status.message` | `dhcli get` |
| Logs | run page, logs tab | `run.logs()` | `dhcli log -p <project> [-f] <run-id>` |
| Logged metrics | run page, metrics tab (when there are any) | `run.metrics` | |
| Resource usage | run page, Kubernetes tab; runs list | | `dhcli metrics -p <project> run <run-id>` |
| Kubernetes details | run page, Kubernetes tab | `run.status.k8s` | |
| Inputs, outputs, results | run page | `run.inputs()`, `run.outputs()`, `run.results()` | |
| Lineage | run page, lineage tab | | |

In the console, open *Runs* from the left menu, or the runs of an action from the function's page. Running services are also listed under *Services*.

## Run states

| State | Meaning |
| :--- | :--- |
| `CREATED` | The run exists; it has not been started. |
| `BUILT` | Its definition is complete and sealed. |
| `READY` | The workload has been sent to Kubernetes. |
| `PENDING` | Waiting for the cluster: for free resources, for the image to be pulled, for the init container to finish. |
| `RUNNING` | The code is executing. A service stays here until it is stopped. |
| `COMPLETED` | A job or build ended successfully. |
| `STOPPED` | The run was stopped. |
| `ERROR` | Something failed: see `status.message`. |

`READY`, `PENDING` and `RUNNING` are transient: the platform moves the run on its own. A run that stays `PENDING` for long is usually waiting for resources the cluster cannot provide (see below).

A run in `ERROR` cannot be restarted. Fix the cause, then create a new run, for example with a new function version or more resources.

## Logs

Logs collect the standard output and error of the run's containers:

- the **init container** prepares the run: fetches the code, writes the configuration. Read it when the code could not be fetched (a wrong git URL, missing credentials);
- the **main container** runs your code: the Python traceback, or the error of a server, is there.

The CLI shows the main container by default (`-c` selects another one). Follow a running job with `dhcli log -f`.

!!! tip "Empty logs?"
    Python buffers its output when it is not writing to a terminal, so prints may appear late or not at all. Add the environment variable `PYTHONUNBUFFERED=1` to the run: `envs=[{"name": "PYTHONUNBUFFERED", "value": "1"}]`.

## Metrics

Two different things are called metrics:

- **Logged metrics** are values your code records, such as loss, accuracy or rows processed, with `run.log_metric(...)` (or `model.log_metrics(...)` for models). They are stored with the run, and the console lets you compare them across runs. See [Metrics](../ml-tasks/metrics.md).
- **Resource metrics** are measured by the platform: the CPU, memory and GPU the run's containers actually consumed. Compare them with what you requested, to size the next runs: requesting much more than a run uses keeps resources away from others, requesting less gets the run slowed down or killed.

## Kubernetes details

For problems below your code (scheduling, image pulls, volumes, crashes) the run's status keeps the low-level information from Kubernetes: the pods and their containers, the events, and the conditions. In the console it is on the run page; in the SDK read `run.status.k8s`.

The events say why a pod is not starting: `FailedScheduling` with `Insufficient memory` or `Insufficient nvidia.com/gpu`, image pull errors, volume problems.

## Container images

Every run executes in a container image: the default image of the runtime, an image built by the `build` action, or the one set in the function. The image is part of the run's environment, outside of your code: when a run behaves differently from your workspace, check which image it used and what it contains. Images built by the platform are listed in the console, under *Container images*.

If the platform's image registry is reachable from your network, you can pull the image and run it locally to reproduce a problem.

## Common failures

| Symptom | Cause | What to do |
| :--- | :--- | :--- |
| `ModuleNotFoundError` | A package installed in your workspace is not in the function's `requirements`. | Add it to `requirements`, or [build an image](run-execution.md#dependencies-and-images). |
| `Init failed: Error installing requirements` | A requirement could not be installed when the container started. | Check the package names and versions; read the log for the pip error. |
| `FileNotFoundError` | The code reads a file that exists only in your workspace. | Pass it as an input, or [store it](../data-tasks/storing-data.md) and read it from there. |
| Container error `OOMKilled` | The run went past its memory limit. | Raise `resources.mem`, or pick a larger profile. With a profile set, `resources` is ignored. |
| Stuck in `PENDING` | No node has the requested CPU, memory or GPU free, or the GPU type does not exist. | Read the Kubernetes events; request less, use another profile, or wait for resources. |
| `Template <profile> not found` | The profile name does not exist on this platform. | Check the available [profiles](kubernetes-resources.md#resource-templates-and-profiles). |
| Image pull errors | The image does not exist, or the cluster cannot pull it. | Check the image name, or build it again. |
| A service keeps restarting | The server fails at startup. | Read the main container's log, especially the `init` function. |
| Output files are missing | The code wrote them to the local disk, which is deleted when the run ends. | Return or log them as assets, or write them to the project's storage. |
| Validation error on `resources` | A value such as `"0.5"`. | Use integers with units: `"500m"`, `"2Gi"`. |
| Git source cannot be cloned | Missing or wrong credentials. | Add `GIT_TOKEN` as a secret of the run: see [Source code](code-source.md#credentials). |

## A checklist for a failed run

1. Read the **state and message** of the run.
2. Read the **logs** of the main container, then of the init container.
3. Look at the **Kubernetes events** if the run never reached `RUNNING`.
4. Check the **inputs**: do they exist, and are they `READY`? The latest version of an asset is not necessarily usable.
5. Compare **resource usage** with what you requested.
6. If the code works with `local_execution=True` but not remotely, compare the two environments: see [Every run starts from scratch](run-execution.md#every-run-starts-from-scratch).
