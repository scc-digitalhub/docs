---
render_macros: true
---

# Manage workflows

The methods below retrieve, import, update, or delete workflows. They can be called directly from the SDK or through a `Project` object. When using a `Project` object, omit the `project` parameter and pass the other parameters as keyword arguments.

## Read

Use the read methods to retrieve workflows from the backend or import them from a YAML descriptor.

??? example "get_workflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_workflow"></a>

        Get a workflow entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Entity identifier. If omitted, the latest version is returned. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Workflow` | Retrieved workflow entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_workflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Get the latest workflow by name and project:

        ```python
        import digitalhub as dh

        workflow = dh.get_workflow("my-workflow", project="my-project")
        ```

        Get a specific workflow version by key:

        ```python
        workflow = dh.get_workflow(
            "store://my-project/workflow/hera/my-workflow:123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_workflow -->

??? example "get_workflow_versions"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_workflow_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_workflow_versions"></a>

        Get all versions of a workflow entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Workflow]` | All versions of the workflow entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_workflow_versions -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_workflow_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Get all workflow versions by name and project:

        ```python
        import digitalhub as dh

        workflows = dh.get_workflow_versions("my-workflow", project="my-project")
        ```

        Get all workflow versions by key:

        ```python
        workflows = dh.get_workflow_versions(
            "store://my-project/workflow/hera/my-workflow:123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_workflow_versions -->

??? example "list_workflows"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_workflows -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_workflows"></a>

        List workflow entities in a project.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `q` | `str` | Query string used to filter entities. | `None` |
        | `name` | `str` | Entity name used to filter results. | `None` |
        | `kind` | `str` | Entity kind used to filter results. | `None` |
        | `labels` | `list[str]` | Labels used to filter results. | `None` |
        | `user` | `str` | User who created the entity. | `None` |
        | `state` | `str` | Entity state used to filter results. | `None` |
        | `created` | `str` | Creation date filter. | `None` |
        | `updated` | `str` | Update date filter. | `None` |
        | `versions` | `str` | Version filter. Defaults to the latest version. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Workflow]` | Workflow entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_workflows -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_workflows -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List workflows in a project:

        ```python
        import digitalhub as dh

        workflows = dh.list_workflows(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_workflows -->

??? example "import_workflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_workflow"></a>

        Import a workflow entity from a YAML file or entity key.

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
        | `Workflow` | Imported workflow entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_workflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a workflow from a YAML file:

        ```python
        import digitalhub as dh

        workflow = dh.import_workflow("my-workflow.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_workflow -->

## Update

Update a workflow after changing its mutable metadata.

??? example "update_workflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_workflow"></a>

        Update a workflow entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Workflow` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Workflow` | Updated workflow entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_workflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a workflow description:

        ```python
        import digitalhub as dh

        workflow = dh.get_workflow("my-workflow", project="my-project")
        workflow.set_description("Updated workflow")
        workflow = dh.update_workflow(workflow)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_workflow -->

## Delete

Delete one workflow version or all versions of a workflow.

??? example "delete_workflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_workflow"></a>

        Delete one or more versions of a workflow entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). Use an entity name when ``delete_all_versions`` is True. | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Identifier of the version to delete. Required when ``delete_all_versions`` is False and ``identifier`` does not contain the version identifier. | `None` |
        | `delete_all_versions` | `bool` | Whether to delete all versions of the named entity. When False, only one version is deleted. | `False` |
        | `cascade` | `bool` | Whether to request cascade deletion from the backend. | `True` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `dict` | Response data from the backend. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_workflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_workflow -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete one workflow version by key:

        ```python
        import digitalhub as dh

        dh.delete_workflow(
            "store://my-project/workflow/hera/my-workflow:123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        Delete one workflow version by name and project:

        ```python
        dh.delete_workflow(
            "my-workflow",
            project="my-project",
            entity_id="123e4567-e89b-42d3-a456-426614174000",
        )
        ```

        Delete all workflow versions by name and project:

        ```python
        dh.delete_workflow(
            "my-workflow",
            project="my-project",
            delete_all_versions=True,
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_workflow -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
