---
type: sdk
title: Workflow Pipeline DSLs
description: How to write the Python source of a `hera` workflow with the `step` helper of `digitalhub_runtime_hera.dsl`, and what core does with the source of `hera` and `kfp` workflows when they are built and run.
tags: [how-to, sdk, workflow, hera, kfp, argo, pipeline, dsl]
sources:
  - id: core-hera-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/workflow/hera.json
    title: Schema of the hera workflow spec
  - id: core-kfp-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/schemas/specs/workflow/kfp.json
    title: Schema of the kfp workflow spec
  - id: core-hera-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/resources/runtime-hera.yml
    title: Hera runtime image
  - id: core-kfp-config
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kfp/src/main/resources/runtime-kfp.yml
    title: KFP runtime image
  - id: core-hera-build
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/runners/HeraBuildRunner.java
    title: Hera build runner
  - id: core-hera-runtime
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/HeraRuntime.java
    title: Hera runtime (stores the built workflow)
  - id: core-hera-pipeline
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-hera/src/main/java/it/smartcommunitylabdhub/runtime/hera/runners/HeraPipelineRunner.java
    title: Hera pipeline runner
  - id: core-kfp-build
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kfp/src/main/java/it/smartcommunitylabdhub/runtime/kfp/runners/KFPBuildRunner.java
    title: KFP build runner
  - id: core-kfp-pipeline
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/runtimes/runtime-kfp/src/main/java/it/smartcommunitylabdhub/runtime/kfp/runners/KFPPipelineRunner.java
    title: KFP pipeline runner
  - id: sdk-docs-hera
    resource: https://github.com/scc-digitalhub/docs/blob/88adb6491bbb2578055755a50901aa141576ecc8/sdk/docs/reference/runtimes/hera/define-pipeline.md
    title: SDK documentation, "Define a Hera Pipeline"
  - id: tutorial-pipeline
    resource: https://github.com/scc-digitalhub/digitalhub-tutorials/blob/60d6f9b31c8b56269f8c6b32013eb19331a2a303/s3-scikit-learn/src/pipeline.py
    title: Tutorial pipeline (scikit-learn)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:11:48Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T14:24:02Z }
---

A workflow of kind `hera` or `kfp` runs several functions of its project as the steps of one pipeline. Its code, a
Python source, is in `spec.source` (`lang: python`, `handler`, and `base64` or a `source` URI), with optional
`image` and `tag`[^core-hera-spec][^core-kfp-spec]. This page covers the source; creating and running the workflow
is described in [Workflow Entity](../entities/workflow.md), [Hera Runtime](../runtimes/hera.md) and
[KFP Runtime](../runtimes/kfp.md).

# What core does with the source

- **Build.** A run of task kind `hera+build` executes the source in core's wrapper image for Hera
  (`ghcr.io/scc-digitalhub/digitalhub-sdk-wrapper-hera/wrapper-hera:latest` by default, `RUNTIME_HERA_IMAGE`), with
  `PROJECT_NAME`, `RUN_ID` and `DHCORE_WORKFLOW_IMAGE` (the same image) in its environment[^core-hera-config][^core-hera-build].
  The handler produces an Argo Workflows definition, which core stores on the workflow[^core-hera-runtime].
- **Pipeline.** A run of task kind `hera+pipeline` submits the stored definition to Argo Workflows, with the run's
  `spec.parameters` as the workflow parameters. It fails if the workflow has not been built[^core-hera-pipeline].
- **KFP** (deprecated: write new pipelines with Hera) follows the same pattern with `kfp+build` (image
  `ghcr.io/scc-digitalhub/digitalhub-sdk-wrapper-kfp/wrapper-kfp:latest`, `RUNTIME_KFP_IMAGE`) and `kfp+pipeline`.
  The compiled pipeline also runs on Argo Workflows; a `kfp+pipeline` run passes both its `spec.parameters` and its
  `spec.inputs` as workflow parameters[^core-kfp-config][^core-kfp-build][^core-kfp-pipeline].

Each step of the pipeline starts a run of a function of the project, so the functions must exist before the
pipeline runs.

# Hera pipelines

The handler is a function with no arguments that returns a Hera `Workflow`; workflow parameters are declared on the
`Workflow` itself[^sdk-docs-hera]. Inside a `DAG` (or `Steps`) context, `step` from `digitalhub_runtime_hera.dsl`
adds a step that runs a function of the project[^sdk-docs-hera][^tutorial-pipeline]:

| Argument | Meaning |
| :--- | :--- |
| `template` | The values for the step's run: `action` (required: `job`, `build`, `serve`, … as the function's kind allows), and run spec values such as `inputs` and `parameters`. |
| `function` | The name of the function to run. |
| `function_id` | Optional: the id of one version of the function. |
| `name` | Optional: the step's name. |
| `inputs` | Step inputs: names mapped to the outputs of other steps (`other.get_parameter("<output>")`). |
| `outputs` | The names of the outputs of the step's run that later steps can use. |

Inside `template`, refer to a step input and to a workflow parameter with Argo's expressions:

```text
{{inputs.parameters.<name>}}
{{workflow.parameters.<name>}}
```

Chain steps with `>>` (`a >> [b, c]` for parallel branches). Other keyword arguments go to the container template of
the step.

# Examples

A pipeline with a workflow parameter, a step that produces a dataset, and two steps that consume it[^sdk-docs-hera]:

```python
from hera.workflows import DAG, Parameter, Workflow
from digitalhub_runtime_hera.dsl import step


def pipeline():
    with Workflow(entrypoint="dag", arguments=Parameter(name="url")) as w:
        with DAG(name="dag"):
            a = step(
                template={"action": "job", "inputs": {"url": "{{workflow.parameters.url}}"}},
                function="download-data",
                outputs=["dataset"],
            )
            b = step(
                template={"action": "job", "inputs": {"di": "{{inputs.parameters.di}}"}},
                function="process-spire",
                inputs={"di": a.get_parameter("dataset")},
            )
            c = step(
                template={"action": "job", "inputs": {"di": "{{inputs.parameters.di}}"}},
                function="process-measures",
                inputs={"di": a.get_parameter("dataset")},
            )
            a >> [b, c]
    return w
```

Here `url` is a parameter of the `hera+pipeline` run (`spec.parameters.url`), and `dataset` is an output of the run of
`download-data`: see [Python Handlers](handler-authoring.md) for how a handler names its outputs.

A workflow of this source, with the file's content base64 encoded:

```yaml
kind: hera
name: etl-pipeline
spec:
  source:
    lang: python
    handler: pipeline
    base64: <base64 of the code>
```

[^core-hera-spec]: Schema of the hera workflow spec
[^core-kfp-spec]: Schema of the kfp workflow spec
[^core-hera-config]: Hera runtime image
[^core-hera-build]: Hera build runner
[^core-hera-runtime]: Hera runtime (stores the built workflow)
[^core-hera-pipeline]: Hera pipeline runner
[^core-kfp-config]: KFP runtime image
[^core-kfp-build]: KFP build runner
[^core-kfp-pipeline]: KFP pipeline runner
[^sdk-docs-hera]: SDK documentation, "Define a Hera Pipeline"
[^tutorial-pipeline]: Tutorial pipeline (scikit-learn)
