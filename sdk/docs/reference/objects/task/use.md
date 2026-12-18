---
render_macros: true
---

# Use a task

The `Task` object provides CRUD methods and methods for managing its runs.

## Persist and refresh

??? example "save"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.save -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### save { #digitalhub.entities.task._base.entity.Task.save .sdk-toc-entry }

    Save the entity into the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity saved. |

    <!-- END GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.save -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.task._base.entity.Task.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.task._base.entity.Task.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.refresh -->

## Manage runs

??? example "run"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.run -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### run { #digitalhub.entities.task._base.entity.Task.run .sdk-toc-entry }

    Run task.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `run_kind` | `str` | Kind the object. | *required* |
    | `**kwargs` | `dict` | Keyword arguments. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Run` | Run object. |

    <!-- END GENERATED: sdk-member digitalhub.entities.task._base.entity.Task.run -->

Use the [Run management functions](../run/manage.md) to retrieve or delete a Run.

## Task kinds

Task kinds are provided by runtimes. See the [runtime documentation](../../runtimes/index.md) for the corresponding runtime behavior.

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
