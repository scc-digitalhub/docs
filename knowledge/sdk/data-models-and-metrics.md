---
type: sdk
title: Data, Models and Metrics
description: How Python code reads dataitems, artifacts and models with the SDK (`as_df`, `download`, `as_file`), logs new ones (`log_table`, `log_dataitem`, `log_artifact`, `log_model`, `log_sklearn`, `log_mlflow`, `log_huggingface`) or registers existing files, and logs metrics on runs and models.
tags: [how-to, sdk, python, dataitem, artifact, model, as_df, log_table, log_model, metrics]
sources:
  - id: sdk-project
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/project/_base/entity.py
    title: SDK Project methods (get, log, register)
  - id: sdk-material
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_mixin/material/mixin.py
    title: SDK download, as_file and upload of dataitems, artifacts and models
  - id: sdk-table
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/dataitem/table/entity.py
    title: SDK table dataitem (as_df, query, write_df)
  - id: sdk-log-table
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/dataitem/table/crud.py
    title: SDK log_table
  - id: sdk-log-dataitem
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/dataitem/dataitem/crud.py
    title: SDK log_dataitem
  - id: sdk-local-source
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/utils/file_utils.py
    title: SDK check of local sources
  - id: sdk-paths
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_commons/utils.py
    title: SDK paths of logged entities
  - id: sdk-kinds
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_commons/enums.py
    title: SDK entity kinds
  - id: sdk-metrics
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_mixin/metrics/mixin.py
    title: SDK log_metric and log_metrics
  - id: sdk-metric-values
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/entities/_commons/metrics.py
    title: SDK metric values
  - id: sdk-context
    resource: https://github.com/scc-digitalhub/digitalhub-sdk/blob/3570e1e44692b6d4034a4dff32845e7b80035153/digitalhub/context/context.py
    title: SDK run context
  - id: core-files
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design ("Files and ownership")
  - id: core-metrics
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/metrics.md
    title: Entity metrics
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
---

Inside a run, the handler receives its inputs as entity objects and the `project` of the run (see
[Python Handlers](handler-authoring.md)). In a notebook, get the same objects from the project:
`project.get_dataitem(<name or key>)`, `project.get_artifact(…)`, `project.get_model(…)`, or `dh.get_model(<key>)`; a
name without a version id gives the latest version[^sdk-project].

# Reading

Dataitems, artifacts and models have the same file methods[^sdk-material]:

| Method | What it does |
| :--- | :--- |
| `download(destination=None, overwrite=False)` | Downloads the files of `spec.path` to `destination` (by default a folder of the project context) and returns the local path: the file itself when there is one, otherwise the folder. |
| `as_file()` | Downloads the files to a temporary folder and returns the local path. |
| `files` | The information on the entity's files (property). |

Dataitems of kind `table` can also be read as a DataFrame[^sdk-table]:

| Method | What it does |
| :--- | :--- |
| `as_df(file_format=None, engine="pandas", **kwargs)` | Reads `spec.path` (CSV or Parquet; the format comes from the extension unless `file_format` says otherwise) as a pandas or (`engine="polars"`) polars DataFrame; `kwargs` go to the reader. |
| `query(sql)` | For a table on a `sql://` path: the next `as_df()` runs this query instead of reading the whole table. |
| `write_df(df, extension=None, **kwargs)` | Writes a DataFrame to `spec.path` (Parquet or CSV, or the table of a `sql://` path). |

`as_df` belongs to `table` dataitems only; for other kinds, download the files.

```python
def prepare(raw_table, raw_file):
    df = raw_table.as_df()                                  # kind table
    local = raw_file.download(destination="/tmp/input")     # any kind
```

# Logging new data, artifacts and models

The `log_*` methods of the project create an entity and upload local files to it. The source must be a local path, or
a list of local files[^sdk-local-source]. When `path` is not given, the SDK puts the files in the entity's own folder,
`<store>/<project>/<type>/<name>/<id>/`, the layout core manages[^sdk-paths][^core-files]; the entity ends `READY`
when the upload succeeds, `ERROR` when it fails[^sdk-material]. A `name`
already used creates a new version of that entity[^sdk-project].

| Method | Kind | Source |
| :--- | :--- | :--- |
| `log_table(name, data=df)` | `table` | A pandas or polars DataFrame, written as Parquet; `name` is required. |
| `log_table(source=<file>)` | `table` | A local CSV, Parquet, JSON, XLSX or TXT file. |
| `log_table(name, sql=<query>)` | `table` | A SQL query; `name` is required. |
| `log_dataitem(source, name=None)` | `dataitem` | Local files of any format. |
| `log_croissant(source, name=None)` | `croissant` | A Croissant dataset. |
| `log_artifact(source, name=None)` | `artifact` | Local files: reports, plots, archives. |
| `log_model(source, name=None, framework=None, algorithm=None, parameters=None)` | `model` | Model files of any framework. |
| `log_sklearn(source, name=None, framework=None, algorithm=None, parameters=None)` | `sklearn` | A scikit-learn model file. |
| `log_mlflow(source, name=None, …, flavor=None, model_config=None, input_datasets=None, signature=None)` | `mlflow` | A local MLflow model folder. |
| `log_huggingface(source, name=None, …, base_model=None, model_id=None, model_revision=None)` | `huggingface` | A local Hugging Face model folder. |

These sources and the parameters shown are from the SDK; `log_onnx`, `log_tflite`, `log_tvm_ir` and `log_tvm_so` log
the other model kinds[^sdk-project][^sdk-kinds][^sdk-log-table]. `log_dataitem` always creates kind `dataitem`: a
`kind` argument is ignored with a warning, so log tables with `log_table`[^sdk-log-dataitem]. Every method also
accepts `path`, `version`, `description`, `labels` and `drop_existing`.

When the code runs inside a run, every entity it logs gets a `produced_by` relationship to that run[^sdk-context].

```python
def train(project, train_data, n_estimators: int = 100):
    import joblib
    from sklearn.ensemble import RandomForestClassifier

    df = train_data.as_df()
    clf = RandomForestClassifier(n_estimators=n_estimators).fit(df.drop(columns="y"), df["y"])
    joblib.dump(clf, "model.joblib")

    model = project.log_sklearn(
        source="model.joblib",
        name="fraud-rf",
        algorithm="RandomForestClassifier",
        parameters={"n_estimators": n_estimators},
    )
    model.log_metrics({"accuracy": float(clf.score(df.drop(columns="y"), df["y"]))})
```

## Registering existing files

Files already in a store (`s3://`, `https://`, `sql://`, …) are registered, not uploaded: `register_table`,
`register_dataitem`, `register_croissant`, `register_artifact`, `register_model`, `register_sklearn`,
`register_mlflow`, `register_huggingface` and the other `register_*` methods take the existing path as
`source`[^sdk-project]. This is the same as creating the entity with that `spec.path`.

```python
project.register_table(source="s3://datalake/raw/customers.parquet", name="customers")
```

# Metrics

Runs and models hold metrics: named series of numbers, stored by core per entity[^core-metrics].

| Method | What it does |
| :--- | :--- |
| `log_metric(key, value, overwrite=False, single_value=False)` | Appends `value` (a number or a list of numbers) to the series `key`; `overwrite=True` replaces it; `single_value=True` stores one number instead of a list. |
| `log_metrics(metrics, overwrite=False)` | The same for a dictionary of metrics. |
| `metrics` | The metrics of the entity (property). |

Both `Run` and `Model` objects have them[^sdk-metrics]: `run.log_metric(…)` in a handler, `model.log_metrics(…)` on
the model returned by a `log_*` method. Values are `int`, `float` or lists of them[^sdk-metric-values]; convert NumPy
values with `float()` or `int()`.

These are the metrics the code logs. The CPU and memory usage of a run is a separate concept, resource
metrics[^core-metrics]. Read logged metrics as the metrics of the run or model: see [Run Entity](../entities/run.md)
and [Model Entity](../entities/model.md).

[^sdk-project]: SDK Project methods (get, log, register)
[^sdk-material]: SDK download, as_file and upload of dataitems, artifacts and models
[^sdk-table]: SDK table dataitem (as_df, query, write_df)
[^sdk-local-source]: SDK check of local sources
[^sdk-paths]: SDK paths of logged entities
[^core-files]: Core design ("Files and ownership")
[^sdk-kinds]: SDK entity kinds
[^sdk-log-table]: SDK log_table
[^sdk-log-dataitem]: SDK log_dataitem
[^sdk-context]: SDK run context
[^core-metrics]: Entity metrics
[^sdk-metrics]: SDK log_metric and log_metrics
[^sdk-metric-values]: SDK metric values
