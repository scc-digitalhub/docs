---
render_macros: true
---

# Manage a model

The CRUD methods are used to read, update, and delete models. They can be called through the SDK or through the `Project` object. When managing models from a project, omit the `project` parameter and pass every other parameter as a keyword argument. For model creation functions, see the [Create a model guide](./create.md).

## Read

Use the read methods to retrieve models from the backend or load them from a YAML descriptor.

??? example "get_model"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_model"></a>

        Get a model entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |
        | `entity_id` | `str` | Entity identifier. If omitted, the latest version is returned. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Retrieved model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_model -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Retrieve the latest version by name and project, or by entity key:

        ```python
        import digitalhub as dh

        model = dh.get_model("image-classifier", "my-project")
        model = dh.get_model("store://my-project/model/model/image-classifier:123e4567-e89b-42d3-a456-426614174000")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_model -->

??? example "get_model_versions"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.get_model_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.get_model_versions"></a>

        Get all versions of a model entity from the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `identifier` | `str` | Entity name or entity key (``store://<project>/<entity_type>/<kind>/<(name>:)<uuid>``). | *required* |
        | `project` | `str` | Project name. Required when ``identifier`` is an entity name. | `None` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `list[Model]` | All versions of the model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.get_model_versions -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.get_model_versions -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Retrieve all versions by name and project, or by entity key:

        ```python
        import digitalhub as dh

        models = dh.get_model_versions("image-classifier", "my-project")
        models = dh.get_model_versions("store://my-project/model/model/image-classifier:123e4567-e89b-42d3-a456-426614174000")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.get_model_versions -->

??? example "list_models"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.list_models -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.list_models"></a>

        List model entities in a project.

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
        | `list[Model]` | Model entities matching the filters. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.list_models -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.list_models -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        List models in a project:

        ```python
        import digitalhub as dh

        models = dh.list_models(project="my-project")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.list_models -->

??? example "import_model"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.import_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.import_model"></a>

        Import a model entity from a YAML file or entity key.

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
        | `Model` | Imported model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.import_model -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.import_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Import a model from a YAML file or entity key:

        ```python
        import digitalhub as dh

        model = dh.import_model(file="my-model.yaml")
        model = dh.import_model(key="store://my-project/model/model/image-classifier:123e4567-e89b-42d3-a456-426614174000")
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.import_model -->

## Update

Update a model after changing its mutable metadata.

??? example "update_model"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.update_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.update_model"></a>

        Update a model entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `entity` | `Model` | Entity to update. The entity specification is immutable. | *required* |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Updated model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.update_model -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.update_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Update a model after changing its mutable metadata:

        ```python
        import digitalhub as dh

        model = dh.get_model("image-classifier", "my-project")
        model.set_description("Updated model")
        model = dh.update_model(model)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.update_model -->

## Delete

Delete one model version or all versions of a model.

??? example "delete_model"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.delete_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.delete_model"></a>

        Delete one or more versions of a model entity from the backend.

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

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.delete_model -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.delete_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Delete a version by key, or delete all versions by name and project:

        ```python
        import digitalhub as dh

        dh.delete_model("store://my-project/model/model/image-classifier:123e4567-e89b-42d3-a456-426614174000")
        dh.delete_model("image-classifier", "my-project", delete_all_versions=True)
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.delete_model -->

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
