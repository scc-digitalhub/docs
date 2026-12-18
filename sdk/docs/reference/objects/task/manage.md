---
render_macros: true
---

# Manage tasks

Tasks are unversioned and belong to a project. Use these methods to retrieve, import, load, update, or delete tasks.

## Read

??? example "get_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_task"></a>

        Get an unversioned task entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity ID or entity key in the format ``store://<project>/<entity_type>/<kind>/<uuid>``. | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity ID. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Task` | Retrieved task entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Get a task by ID and project:

        ```python
        import digitalhub as dh

        task = dh.get_task("my-task-id", project="my-project")
        ```

        Get a task by key:

        ```python
        task = dh.get_task("store://my-project/task/python+job/my-task-id")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_task -->

??? example "list_tasks"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_tasks -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_tasks"></a>

        List task entities in a project.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `q` | `str` | Query string used to filter entities. | `None` |
        | `name` | `str` | Entity name used to filter results. | `None` |
        | `kind` | `str` | Entity kind used to filter results. | `None` |
        | `user` | `str` | User who created the entity. | `None` |
        | `state` | `str` | Entity state used to filter results. | `None` |
        | `created` | `str` | Creation date filter. | `None` |
        | `updated` | `str` | Update date filter. | `None` |
        | `function` | `str` | Function reference used to filter results. | `None` |
        | `workflow` | `str` | Workflow reference used to filter results. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Task]` | Task entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_tasks -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_tasks -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List tasks in a project:

        ```python
        import digitalhub as dh

        tasks = dh.list_tasks(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_tasks -->

??? example "import_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_task"></a>

        Import a task entity from a YAML file or entity key.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the entity descriptor. Provide either ``file`` or ``key``. | `None` |
        | `key` | `str` | Entity key in the format ``store://<project>/<entity_type>/<kind>/<uuid>``. Provide either ``file`` or ``key``. | `None` |
        | `reset_id` | `bool` | Whether to generate a new entity identifier instead of preserving the identifier from the imported entity. | `False` |
        | `context` | `str` | Project name used for context resolution. If omitted, the project from the entity descriptor is used. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Task` | Imported task entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a task from a YAML file:

        ```python
        import digitalhub as dh

        task = dh.import_task("my-task.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_task -->

??? example "load_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.load_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.load_task"></a>

        Load a task entity from a YAML file.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the entity descriptor. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Task` | Loaded task entity. An existing entity is updated when it can be identified; otherwise, a new entity is created. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.load_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.load_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Load a task from a YAML file:

        ```python
        import digitalhub as dh

        task = dh.load_task("my-task.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.load_task -->

## Update

Update a task after changing its mutable metadata. Its specification is immutable where required by the backend.

??? example "update_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_task"></a>

        Update a task entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Task` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Task` | Updated task entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a task description:

        ```python
        import digitalhub as dh

        task = dh.get_task("my-task-id", project="my-project")
        task.set_description("Updated task")
        task = dh.update_task(task)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_task -->

## Delete

Delete a task from the backend.

??? example "delete_task"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_task"></a>

        Delete an unversioned task entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity ID or entity key in the format ``store://<project>/<entity_type>/<kind>/<uuid>``. | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity ID. | `None` |
        | `entity_id` | `str` | Identifier of the entity to delete. If omitted, ``identifier`` is used. | `None` |
        | `cascade` | `bool` | Whether to request cascade deletion from the backend. | `True` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `dict` | Response data from the backend. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_task -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_task -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete a task by ID and project:

        ```python
        import digitalhub as dh

        dh.delete_task("my-task-id", project="my-project")
        ```

        Delete a task by key:

        ```python
        dh.delete_task("store://my-project/task/python+job/my-task-id")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_task -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
