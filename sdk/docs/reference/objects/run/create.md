---
render_macros: true
---

# Create a run

Runs are normally created by calling `run()` on a Function or Workflow. Use `new_run()` for direct run creation; the `kind` and specification parameters depend on the runtime.

??? example "new_run"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_run"></a>

        Create a new run entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `kind` | `str` | Entity kind. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `name` | `str` | Entity name. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `task` | `str` | Task reference associated with the run. | `None` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Run` | Created run entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_run -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create a run directly:

        ```python
        import digitalhub as dh

        run = dh.new_run(
            project="my-project",
            kind="python+run",
            task="task-string",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_run -->

{{ page_navigation(("Entity", "entity.md"), ("Manage", "manage.md")) }}
