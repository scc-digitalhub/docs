# Python SDK

* [Python SDK Overview](overview.md) - What the DigitalHub Python SDK (`digitalhub`) is for, its packages and the version that works with core 0.16.1, and what the environment of a run gives to code that uses it; read it before writing Python code for runs or notebooks.
* [Data, Models and Metrics](data-models-and-metrics.md) - How Python code reads dataitems, artifacts and models with the SDK (`as_df`, `download`, `as_file`), logs new ones (`log_table`, `log_dataitem`, `log_artifact`, `log_model`, `log_sklearn`, `log_mlflow`, `log_huggingface`) or registers existing files, and logs metrics on runs and models.
* [Notebook SDK Reference](interactive-sdk-reference.md) - Compact reference of `import digitalhub as dh` for notebooks and scripts — configuration, projects, entities, running functions and workflows, reading runs, and YAML export and import.
* [Python Handlers](handler-authoring.md) - How to write the handler of a `python` function — the arguments the runtime passes (`project`, `run`, `context`, `event`, run inputs and parameters), what happens to return values, init functions and serve handlers; read it before writing code for `python+job` or `python+serve` runs.
* [Workflow Pipeline DSLs](workflow-pipelines-dsl.md) - How to write the Python source of a `hera` workflow with the `step` helper of `digitalhub_runtime_hera.dsl`, and what core does with the source of `hera` and `kfp` workflows when they are built and run.

# Deprecated

* [Python SDK Fallback for CLI Gaps](sdk-fallback.md) - Deprecated page; running workflows, creating secrets and creating triggers are core operations, described on the workflow, secret and trigger entity pages.
