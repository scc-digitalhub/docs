---
render_macros: true
---

# Use a workflow

The `Workflow` object can execute workflow pipelines and manage their related tasks and triggers.

## Persist and refresh

??? example "save"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.save -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### save { #digitalhub.entities.workflow._base.entity.Workflow.save .sdk-toc-entry }

    Save the entity into the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity saved. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.save -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.workflow._base.entity.Workflow.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.workflow._base.entity.Workflow.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.refresh -->

## Run

Use `run()` to execute a workflow. Its keyword arguments are passed to the run builder, including inputs, parameters, and runtime-specific options.

??? example "run"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.run -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### run { #digitalhub.entities.workflow._base.entity.Workflow.run .sdk-toc-entry }

    Create and execute a run for an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action to execute. | *required* |
    | `wait` | `bool` | Flag to wait for execution to finish. | `False` |
    | `log_info` | `bool` | Flag to log information while waiting. | `True` |
    | `extensions` | `list[dict] | None` | List of extensions to apply. | `None` |
    | `**kwargs` | `dict` | Keyword arguments passed to Run construction. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Run` | Executed run. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.run -->

## Manage tasks

The Workflow object exposes methods to create, retrieve, list, update, and delete its tasks.

??? example "new_task"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.new_task -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### new_task { #digitalhub.entities.workflow._base.entity.Workflow.new_task .sdk-toc-entry }

    Create and persist a task for an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action implemented by the task. | *required* |
    | `**kwargs` | `dict` | Task construction parameters. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Task` | Created task. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If a task already exists for the action or the action is not supported. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.new_task -->

??? example "get_task"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.get_task -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### get_task { #digitalhub.entities.workflow._base.entity.Workflow.get_task .sdk-toc-entry }

    Get the task associated with an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action implemented by the task. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Task` | Associated task. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If no task exists for the action or the action is not supported. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.get_task -->

??? example "list_tasks"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.list_tasks -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### list_tasks { #digitalhub.entities.workflow._base.entity.Workflow.list_tasks .sdk-toc-entry }

    List tasks associated with the executable.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `q` | `str` | Free-text query. | `None` |
    | `name` | `str` | Task name filter. | `None` |
    | `kind` | `str` | Task kind filter. | `None` |
    | `user` | `str` | Task owner filter. | `None` |
    | `state` | `str` | Task state filter. | `None` |
    | `created` | `str` | Creation date filter. | `None` |
    | `updated` | `str` | Update date filter. | `None` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `list[Task]` | Tasks matching the filters. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.list_tasks -->

??? example "import_tasks"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.import_tasks -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### import_tasks { #digitalhub.entities.workflow._base.entity.Workflow.import_tasks .sdk-toc-entry }

    Create serialized tasks for the executable, in its project and pointing to it.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `tasks` | `list[dict]` | Serialized tasks to import. | *required* |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.import_tasks -->

??? example "update_task"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.update_task -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update_task { #digitalhub.entities.workflow._base.entity.Workflow.update_task .sdk-toc-entry }

    Update the task associated with an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action implemented by the task. | *required* |
    | `**kwargs` | `dict` | Updated task construction parameters. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Task` | Updated task. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If no task exists for the action or the action is not supported. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.update_task -->

??? example "set_task"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.set_task -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### set_task { #digitalhub.entities.workflow._base.entity.Workflow.set_task .sdk-toc-entry }

    Create or replace the task associated with an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action implemented by the task. | *required* |
    | `**kwargs` | `dict` | Task construction parameters. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Task` | Created or replaced task. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If the action is not supported. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.set_task -->

??? example "delete_task"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.delete_task -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### delete_task { #digitalhub.entities.workflow._base.entity.Workflow.delete_task .sdk-toc-entry }

    Delete the task associated with an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Action implemented by the task. | *required* |
    | `cascade` | `bool` | Whether to delete dependent entities. | `True` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict` | Backend deletion response. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.delete_task -->

## Manage triggers

The Workflow object exposes methods to create, retrieve, and list its triggers.

??? example "trigger"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.trigger -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### trigger { #digitalhub.entities.workflow._base.entity.Workflow.trigger .sdk-toc-entry }

    Create and persist a trigger for an executable action.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `action` | `str` | Executable action invoked by the trigger. | *required* |
    | `kind` | `str` | Trigger kind. | *required* |
    | `name` | `str` | Trigger name. | *required* |
    | `template` | `dict` | Template of the runs the trigger creates. It is checked against the run spec of ``action``, like the parameters of ``run()``. | `None` |
    | `**kwargs` | `dict` | Trigger construction parameters. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Trigger` | Created trigger. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If the action is not supported or the template is not a dictionary. |
    | `TypeError` | If the template has parameters the run spec does not accept. |
    | `ValueError` | If a template value has the wrong type. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.trigger -->

??? example "get_trigger"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.get_trigger -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### get_trigger { #digitalhub.entities.workflow._base.entity.Workflow.get_trigger .sdk-toc-entry }

    Get a trigger belonging to the executable.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `identifier` | `str` | Trigger ID or key. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Trigger` | Matching trigger. |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityError` | If the trigger does not exist or belongs to another executable. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.get_trigger -->

??? example "list_triggers"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.list_triggers -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### list_triggers { #digitalhub.entities.workflow._base.entity.Workflow.list_triggers .sdk-toc-entry }

    List triggers associated with the executable.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `q` | `str` | Free-text query. | `None` |
    | `name` | `str` | Trigger name filter. | `None` |
    | `kind` | `str` | Trigger kind filter. | `None` |
    | `user` | `str` | Trigger owner filter. | `None` |
    | `created` | `str` | Creation date filter. | `None` |
    | `updated` | `str` | Update date filter. | `None` |
    | `versions` | `str` | Version selection filter. | `None` |
    | `task` | `str` | Task reference filter. | `None` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `list[Trigger]` | Triggers matching the filters. |

    <!-- END GENERATED: sdk-member digitalhub.entities.workflow._base.entity.Workflow.list_triggers -->

## Kind-specific methods

Methods specific to a workflow kind are documented in the reference documentation for the corresponding runtime.

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
