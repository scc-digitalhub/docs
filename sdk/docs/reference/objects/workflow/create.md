---
render_macros: true
---

# Create a workflow

Choose the runtime guide for instructions on creating, configuring, and executing that kind of workflow.

## Choose a workflow kind

{{ kind_cards([
    ("Hera", "../../runtimes/hera/overview.md", "Build workflows with Hera pipelines", "hera"),
]) }}

## Create a workflow

Use `new_workflow()` to create and save a workflow. See the [Hera runtime documentation](../../runtimes/hera/overview.md) for runtime-specific requirements.

??? example "new_workflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_workflow"></a>

        Create a new workflow entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. | *required* |
        | `kind` | `str` | Entity kind. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Workflow` | Created workflow entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_workflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create a Hera workflow:

        ```python
        import digitalhub as dh

        workflow = dh.new_workflow(
            project="my-project",
            name="my-workflow",
            kind="hera",
            code_src="pipeline.py",
            handler="pipeline-handler",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_workflow -->

{{ page_navigation(("Entity", "entity.md"), ("Manage", "manage.md")) }}
