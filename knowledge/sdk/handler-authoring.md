---
type: sdk
title: Python Handlers
description: How to write the handler of a `python` function — the arguments the runtime passes (`project`, `run`, `context`, `event`, run inputs and parameters), what happens to return values, init functions and serve handlers; read it before writing code for `python+job` or `python+serve` runs.
tags: [how-to, sdk, python, handler, inputs, parameters, outputs, init, serve]
sources:
  - id: core-function-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/function/python.json
    title: Schema of the python function spec
  - id: core-source-code
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/model/PythonSourceCode.java
    title: Python source code (init_function)
  - id: core-run-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/specs/PythonRunSpec.java
    title: Python run spec (inputs, parameters, init_parameters)
  - id: core-runner-helper
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/runners/PythonRunnerHelper.java
    title: Python runner helper (source files)
  - id: core-python-runner
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/java/it/smartcommunitylabdhub/runtime/python/build/PythonBaseRunner.java
    title: Python runtime runner (images, requirements, environment)
  - id: core-python-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python.yml
    title: Python runtime images and dependencies
  - id: core-job-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python/docker/_job_handler.py
    title: Core wrapper of job handlers
  - id: core-serve-handler
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-python/src/main/resources/runtime-python/docker/_serve_handler.py
    title: Core wrapper of serve handlers
  - id: primer
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/modules/mcp/src/main/resources/mcp/instructions.md
    title: MCP primer
  - id: sdk-context
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/context/context.py
    title: SDK run context
  - id: runtime-python
    resource: https://pypi.org/project/digitalhub-runtime-python/0.16.0/
    title: digitalhub-runtime-python 0.16.0 (utils/inputs.py, utils/outputs.py, utils/utils.py, utils/configuration.py)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

# Where the handler comes from

A function of kind `python` names its code in `spec.source`[^core-function-spec][^core-source-code]:

- `base64`: the code, base64 encoded on one line; `lang: python`;
- `handler`: the function to call, `<name>` or `<module>:<name>`. A bare name is looked up in `main.py`, the file
  core writes the code to, or in the file named by `source` when that is a path without a
  scheme[^core-runner-helper][^runtime-python];
- `source`: alternatively, a URI with a scheme, which core fetches into the run[^core-runner-helper];
- `init_function`: optional, a function of the same file run once before the handler (see below).

`python_version` (`PYTHON3_10` to `PYTHON3_14`) and `source` are required; `requirements`, `image` and `base_image`
are optional. Core wraps the handler in its own entrypoint, a Nuclio processor, which imports the code, calls it,
and records the result on the run[^core-job-handler][^core-serve-handler]. The wrapper itself uses
`digitalhub-runtime-python`, which is always in the run: the default images contain it, and with `image` or
`base_image` core installs it with the other requirements[^core-python-runner][^core-python-config].

# Job handlers

A `python+job` run calls the handler once. The runtime matches the handler's parameter names against the
run[^core-job-handler][^runtime-python]:

| Parameter name | What the handler receives |
| :--- | :--- |
| a key of `spec.inputs` | The entity the input's key points to: a `Dataitem`, `Artifact` or `Model` object. |
| a key of `spec.parameters` | The value as written in the run spec (string, number, boolean, list, object). |
| `project` | The `Project` object of the run's project. |
| `run` | The `Run` object of the run itself. |
| `context` | The Nuclio context; core's wrapper sets `context.project`, `context.run` and `context.logger` is the processor's logger. |
| `event` | The Nuclio event that started the call. |

The handler declares only the names it uses. A name present in both `spec.inputs` and `spec.parameters` gets the
input.

`spec.inputs` values are store keys (`store://<project>/<entity>/<kind>/<name>:<id>`, or without `:<id>` for the
latest version); `spec.parameters` values are plain values[^core-run-spec][^primer]. A store key put in
`spec.parameters` arrives as a string, not as an entity.

```python
def process_customers(project, run, raw_data, min_spend: float = 100.0):
    # raw_data: from spec.inputs, a table dataitem; min_spend: from spec.parameters
    df = raw_data.as_df()
    kept = df[df["total_spend"] >= min_spend]

    project.log_table(name="high-value-customers", data=kept)
    run.log_metric("rows_retained", len(kept), single_value=True)
```

Reading and logging data is described in [Data, Models and Metrics](data-models-and-metrics.md).

## Return values

Without a decorator, each value the handler returns becomes an output named `output_0`, `output_1`, …: a tuple or a
list returns several values, anything else is one value. By type[^runtime-python]:

- `str`, `int`, `float`, `bool`, `bytes`: stored in the run's `status.results`;
- a `Dataitem`, `Artifact` or `Model` object: saved with a `produced_by` relationship to the run, its key stored in
  `status.outputs`;
- a pandas or polars DataFrame: logged as a `table` dataitem named after the output;
- anything else, a `dict` included: pickled and logged as an `artifact` named after the output.

Entities the handler logs itself with `project.log_*` are also listed in `status.outputs`, by name, and get the
`produced_by` relationship to the run[^sdk-context][^runtime-python].

To name the returned values, decorate the handler with `@handler` from `digitalhub_runtime_python`: `outputs` lists
the names in the order of the returned values, and the same rules apply[^core-job-handler][^runtime-python].

```python
from digitalhub_runtime_python import handler

@handler(outputs=["cleaned", "row_count"])
def clean(raw_data):
    df = raw_data.as_df().dropna()
    return df, len(df)   # "cleaned": a table dataitem; "row_count": a result
```

# Init functions

`spec.source.init_function` names a function that the processor runs once, when it starts, before the handler is
called. It must have a `context` parameter; its other parameters come from the run's `spec.init_parameters`, which
must match them exactly: an unknown name, or a missing parameter without a default, fails the
run[^core-job-handler][^runtime-python]. `context.project` and `context.run` are already set. Keep what the handler
needs as attributes of `context`.

Init functions work for `python+job` and `python+serve` runs. They matter most for services, to load a model once
instead of at every request.

# Serve handlers

A `python+serve` run starts a service that calls the handler at every HTTP request. The handler receives only the
reserved arguments, `context`, `event`, `project` and `run`: the run's `spec.inputs` and `spec.parameters` are not
passed to it[^core-serve-handler][^runtime-python]. Load what it needs in the init function, from
`spec.init_parameters`. The value the handler returns is the response.

`event.body` holds the request body, decoded from JSON when the request's content type is `application/json`;
`event.headers` holds the headers (Nuclio).

```python
import joblib

def init(context, model_key: str):
    import digitalhub as dh
    model = dh.get_model(model_key)
    path = model.download(destination="/tmp/model")   # one file: the path of that file
    context.clf = joblib.load(path)

def predict(context, event):
    features = event.body["features"]
    return {"prediction": context.clf.predict([features]).tolist()}
```

# Examples

A function with the serve handler above, and a run of it. `spec.source.base64` holds the file's content; the run's
`spec.function` refers to one version of the function as `python://<project>/<name>:<id>`[^primer].

```yaml
kind: python
name: iris-api
spec:
  python_version: PYTHON3_12
  requirements: ["scikit-learn", "joblib"]
  source:
    lang: python
    handler: predict
    init_function: init
    base64: <base64 of the code>
```

```yaml
kind: python+serve:run
spec:
  task: python+serve
  function: python://<project>/iris-api:<id>
  init_parameters:
    model_key: store://<project>/model/sklearn/iris-clf
```

Create the run, then perform the actions its state allows: see [Python Runtime](../runtimes/python.md) and
[Run Entity](../entities/run.md).

[^core-function-spec]: Schema of the python function spec
[^core-source-code]: Python source code (init_function)
[^core-runner-helper]: Python runner helper (source files)
[^runtime-python]: digitalhub-runtime-python 0.16.0 (utils/inputs.py, utils/outputs.py, utils/utils.py, utils/configuration.py)
[^core-job-handler]: Core wrapper of job handlers
[^core-serve-handler]: Core wrapper of serve handlers
[^core-python-runner]: Python runtime runner (images, requirements, environment)
[^core-python-config]: Python runtime images and dependencies
[^core-run-spec]: Python run spec (inputs, parameters, init_parameters)
[^primer]: MCP primer
[^sdk-context]: SDK run context
