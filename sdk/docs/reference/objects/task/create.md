---
render_macros: true
---

# Create a task

Tasks are normally created automatically when a Function or Workflow runs. Use `new_task()` for direct task creation. The `kind` combines an executable kind and an action, such as `python+job`. See the [runtime documentation](../../runtimes/index.md) for runtime-specific configuration.

??? example "new_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_task"></a>

        Create a new task entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `kind` | `str` | Entity kind. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `name` | `str` | Entity name. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `function` | `str` | Function reference associated with the task. | `None` |
        | `workflow` | `str` | Workflow reference associated with the task. | `None` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Task` | Created task entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create a task for a function:

        ```python
        import digitalhub as dh

        task = dh.new_task(
            project="my-project",
            kind="python+job",
            function="python://my-project/my-function:latest",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_task -->

{{ page_navigation(("Entity", "entity.md"), ("Manage", "manage.md")) }}
