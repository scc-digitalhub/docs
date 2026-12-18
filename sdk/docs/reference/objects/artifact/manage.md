---
render_macros: true
---

# Manage an artifact

The CRUD methods are used to read, update, and delete artifacts. They can be called through the SDK or through the `Project` object. When managing artifacts from a project, omit the `project` parameter and pass every other parameter as a keyword argument. For artifact creation functions, see the [Create an artifact guide](./create.md).

## Read

Use the read methods to retrieve artifacts from the backend or load them from a YAML descriptor.

??? example "get_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_artifact"></a>

        Get an artifact entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Entity identifier. If omitted, the latest version is returned. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Artifact` | Retrieved artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Retrieve the latest version by name and project, or by entity key:

        ```python
        import digitalhub as dh

        artifact = dh.get_artifact("my-artifact", "my-project")
        artifact = dh.get_artifact("store://my-project/artifact/artifact/my-artifact:123e4567-e89b-42d3-a456-426614174000")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_artifact -->

??? example "get_artifact_versions"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_artifact_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_artifact_versions"></a>

        Get all versions of an artifact entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Artifact]` | All versions of the artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_artifact_versions -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_artifact_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Retrieve all versions by name and project, or by entity key:

        ```python
        import digitalhub as dh

        artifacts = dh.get_artifact_versions("my-artifact", "my-project")
        artifacts = dh.get_artifact_versions(
            "store://my-project/artifact/artifact/my-artifact:123e4567-e89b-42d3-a456-426614174000"
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_artifact_versions -->

??? example "list_artifacts"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_artifacts -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_artifacts"></a>

        List artifact entities in a project.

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
        | `list[Artifact]` | Artifact entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_artifacts -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_artifacts -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List artifacts in a project:

        ```python
        import digitalhub as dh

        artifacts = dh.list_artifacts(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_artifacts -->

??? example "import_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_artifact"></a>

        Import an artifact entity from a YAML file or entity key.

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
        | `Artifact` | Imported artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import an artifact from a YAML file or entity key:

        ```python
        import digitalhub as dh

        artifact = dh.import_artifact(file="my-artifact.yaml")
        artifact = dh.import_artifact(
            key="store://my-project/artifact/artifact/my-artifact:123e4567-e89b-42d3-a456-426614174000"
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_artifact -->

??? example "load_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.load_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.load_artifact"></a>

        Load an artifact entity from a YAML file.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `file` | `str` | Path to a YAML file containing the entity descriptor. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Artifact` | Loaded artifact entity. An existing entity is updated when it can be identified; otherwise, a new entity is created. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.load_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.load_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Load an artifact descriptor from a YAML file:

        ```python
        import digitalhub as dh

        artifact = dh.load_artifact("my-artifact.yaml")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.load_artifact -->

## Update

Update an artifact after changing its mutable metadata.

??? example "update_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_artifact"></a>

        Update an artifact entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Artifact` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Artifact` | Updated artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update an artifact after changing its mutable metadata:

        ```python
        import digitalhub as dh

        artifact = dh.get_artifact("my-artifact", "my-project")
        artifact.set_description("Updated artifact")
        artifact = dh.update_artifact(artifact)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_artifact -->

## Delete

Delete one artifact version or all versions of an artifact.

??? example "delete_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_artifact"></a>

        Delete one or more versions of an artifact entity from the backend.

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

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete a version by key, or delete all versions by name and project:

        ```python
        import digitalhub as dh

        dh.delete_artifact("store://my-project/artifact/artifact/my-artifact:123e4567-e89b-42d3-a456-426614174000")
        dh.delete_artifact("my-artifact", "my-project", delete_all_versions=True)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_artifact -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
