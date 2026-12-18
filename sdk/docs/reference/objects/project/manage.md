---
render_macros: true
---

# Manage projects

The methods below retrieve, import, update, or delete projects. For project creation, see [Create a project](./create.md).

## Read

Use the read methods to retrieve projects from the backend or load them from a YAML descriptor.

??? example "get_project"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_project"></a>

        Get a project entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `name` | `str` | Project name. | *required* |
        | `setup_kwargs` | `dict` | Keyword arguments passed to ``setup_project``. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Project` | Retrieved project entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_project -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Retrieve a project by name:

        ```python
        import digitalhub as dh

        project = dh.get_project("my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_project -->

??? example "import_project"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_project"></a>

        Import a project entity from a YAML file.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the project descriptor. | *required* |
        | `setup_kwargs` | `dict` | Keyword arguments passed to ``setup_project``. | `None` |
        | `reset_id` | `bool` | Whether to generate a new entity identifier instead of preserving the identifier from the imported project. | `False` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Project` | Imported project entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_project -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a project from a YAML descriptor:

        ```python
        import digitalhub as dh

        project = dh.import_project("my-project.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_project -->

??? example "load_project"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.load_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.load_project"></a>

        Load a project entity from a YAML file.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the project descriptor. | *required* |
        | `setup_kwargs` | `dict` | Keyword arguments passed to ``setup_project``. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Project` | Loaded project entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.load_project -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.load_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Load a project descriptor from a YAML file:

        ```python
        import digitalhub as dh

        project = dh.load_project("my-project.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.load_project -->

## Update

Update a project after changing its mutable metadata.

??? example "update_project"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_project"></a>

        Update a project entity.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Project` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Project` | Updated project entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_project -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a project after changing its mutable metadata:

        ```python
        import digitalhub as dh

        project = dh.get_project("my-project")
        project.set_description("Updated project")
        project = dh.update_project(project)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_project -->

## Delete

Delete a project from the backend.

??? example "delete_project"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_project"></a>

        Delete a project entity.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `name` | `str` | Project name. | *required* |
        | `cascade` | `bool` | Whether to request cascade deletion from the backend. | `True` |
        | `clean_context` | `bool` | Whether to delete the project's local context. | `True` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `dict` | Response data from the backend. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_project -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_project -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete a project:

        ```python
        import digitalhub as dh

        dh.delete_project("my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_project -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
