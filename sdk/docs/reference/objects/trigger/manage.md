---
render_macros: true
---

# Manage triggers

The CRUD methods read, update, and delete triggers. For creation, see [Create a trigger](./create.md) and the examples in each trigger kind.

## Read

Use the read methods to retrieve triggers from the backend or load them from a YAML descriptor.

??? example "get_trigger"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_trigger"></a>

        Get a trigger entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Entity identifier. If omitted, the latest version is returned. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Trigger` | Retrieved trigger entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_trigger -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Get the latest trigger by name and project:

        ```python
        import digitalhub as dh

        trigger = dh.get_trigger("daily-run", project="my-project")
        ```

        Get a specific trigger version by key:

        ```python
        trigger = dh.get_trigger(
            "store://my-project/trigger/scheduler/daily-run:123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_trigger -->

??? example "list_triggers"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_triggers -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_triggers"></a>

        List trigger entities in a project.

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
        | `versions` | `str` | Version filter. Defaults to the latest version. | `None` |
        | `task` | `str` | Task reference used to filter results. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Trigger]` | Trigger entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_triggers -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_triggers -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List triggers in a project:

        ```python
        import digitalhub as dh

        triggers = dh.list_triggers(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_triggers -->

??? example "import_trigger"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_trigger"></a>

        Import a trigger entity from a YAML file or entity key.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the entity descriptor. Provide either ``file`` or ``key``. | `None` |
        | `key` | `str` | Entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). Provide either ``file`` or ``key``. | `None` |
        | `reset_id` | `bool` | Whether to generate a new entity identifier instead of preserving the identifier from the imported entity. | `False` |
        | `context` | `str` | Project name used for context resolution. If omitted, the project from the entity descriptor is used. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Trigger` | Imported trigger entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_trigger -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a trigger from a YAML file:

        ```python
        import digitalhub as dh

        trigger = dh.import_trigger("my-trigger.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_trigger -->

## Update

Update a trigger after changing its mutable metadata.

??? example "update_trigger"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_trigger"></a>

        Update a trigger entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Trigger` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Trigger` | Updated trigger entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_trigger -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a trigger description:

        ```python
        import digitalhub as dh

        trigger = dh.get_trigger("daily-run", project="my-project")
        trigger.set_description("Updated trigger")
        trigger = dh.update_trigger(trigger)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_trigger -->

## Delete

Delete one trigger version or all versions of a trigger.

??? example "delete_trigger"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_trigger"></a>

        Delete a trigger entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Identifier of the version to delete. Required when ``identifier`` does not contain the version identifier. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `dict` | Response data from the backend. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_trigger -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_trigger -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete one trigger version by key:

        ```python
        import digitalhub as dh

        dh.delete_trigger(
            "store://my-project/trigger/scheduler/daily-run:123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        Delete one trigger version by name and project:

        ```python
        dh.delete_trigger(
            "daily-run",
            project="my-project",
            entity_id="123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_trigger -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
