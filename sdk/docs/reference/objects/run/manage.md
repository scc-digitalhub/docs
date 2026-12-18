---
render_macros: true
---

# Manage runs

Use these methods to retrieve, import, update, or delete runs.

## Read

Retrieve runs from the backend or import them from a YAML descriptor.

??? example "get_run"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_run"></a>

        Get an unversioned run entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity ID or entity key in the format ``store://<project>/<entity_type>/<kind>/<uuid>``. | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity ID. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Run` | Retrieved run entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_run -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Get a run by ID and project:

        ```python
        import digitalhub as dh

        run = dh.get_run("my-run-id", project="my-project")
        ```

        Get a run by key:

        ```python
        run = dh.get_run("store://my-project/run/python+run/my-run-id")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_run -->

??? example "list_runs"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_runs -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_runs"></a>

        List run entities in a project.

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
        | `task` | `str` | Task reference used to filter results. | `None` |
        | `action` | `str` | Action name used to filter results. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Run]` | Run entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_runs -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_runs -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List runs in a project:

        ```python
        import digitalhub as dh

        runs = dh.list_runs(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_runs -->

??? example "import_run"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_run"></a>

        Import a run entity from a YAML file or entity key.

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
        | `Run` | Imported run entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_run -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a run from a YAML file:

        ```python
        import digitalhub as dh

        run = dh.import_run("my-run.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_run -->

## Update

Update a run after changing its mutable metadata.

??? example "update_run"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_run"></a>

        Update a run entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Run` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Run` | Updated run entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_run -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a run description:

        ```python
        import digitalhub as dh

        run = dh.get_run("my-run-id", project="my-project")
        run.set_description("Updated run")
        run = dh.update_run(run)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_run -->

## Delete

Delete a run from the backend.

??? example "delete_run"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_run"></a>

        Delete an unversioned run entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity ID or entity key in the format ``store://<project>/<entity_type>/<kind>/<uuid>``. | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity ID. | `None` |
        | `entity_id` | `str` | Identifier of the entity to delete. If omitted, ``identifier`` is used. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `dict` | Response data from the backend. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_run -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_run -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete a run by ID and project:

        ```python
        import digitalhub as dh

        dh.delete_run("my-run-id", project="my-project")
        ```

        Delete a run by key:

        ```python
        dh.delete_run("store://my-project/run/python+run/my-run-id")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_run -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
