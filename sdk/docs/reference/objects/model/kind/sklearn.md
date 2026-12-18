---
render_macros: true
---

# Scikit-learn

The `sklearn` kind stores a scikit-learn model. Kind-specific fields are documented with the creation functions.

## Create

### Log

??? example "log_sklearn"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.log_sklearn -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub_runtime_modelserve.entities.model.sklearn.crud.log_sklearn"></a>

        Create and upload a scikit-learn model entity.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `source` | `SourcesOrListOfSources` | Local model source path or paths. | *required* |
        | `drop_existing` | `bool` | Whether to drop existing entity with the same name. | `False` |
        | `path` | `str` | Destination path. If omitted, it is generated. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `framework` | `str` | Model framework. | `None` |
        | `algorithm` | `str` | Model algorithm. | `None` |
        | `parameters` | `dict` | Model parameters. | `None` |
        | `**kwargs` | `dict` | Additional model specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Created scikit-learn model entity with uploaded files. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.log_sklearn -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.log_sklearn -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Log a scikit-learn model from a local artifact file:

        ```python
        import digitalhub as dh

        model = dh.log_sklearn(
            project="my-project",
            name="churn-classifier",
            source="./models/churn-classifier.joblib",
            algorithm="RandomForestClassifier",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.log_sklearn -->

### Register

??? example "register_sklearn"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.register_sklearn -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub_runtime_modelserve.entities.model.sklearn.crud.register_sklearn"></a>

        Register a scikit-learn model entity for an existing source.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `source` | `SourcesOrListOfSources` | Path or URI of the existing model. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `extensions` | `list[dict]` | Entity extensions. | `None` |
        | `framework` | `str` | Model framework. | `None` |
        | `algorithm` | `str` | Model algorithm. | `None` |
        | `parameters` | `dict` | Model parameters. | `None` |
        | `**kwargs` | `dict` | Additional model specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Registered scikit-learn model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.register_sklearn -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.register_sklearn -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Register a scikit-learn model that already exists in remote storage:

        ```python
        import digitalhub as dh

        model = dh.register_sklearn(
            project="my-project",
            name="registered-churn-classifier",
            source="s3://my-bucket/models/churn-classifier.joblib",
            algorithm="RandomForestClassifier",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.sklearn.crud.register_sklearn -->

### New

??? example "new_model"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc digitalhub.entities.new_model -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_model"></a>

        Create a new model entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. | *required* |
        | `kind` | `str` | Entity kind. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `path` | `str` | Entity path on the local file system or remote storage. It is also the destination path for uploads. | `None` |
        | `extensions` | `list[dict]` | Entity extensions. | `None` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Created model entity. |

        <!-- END GENERATED: sdk-doc digitalhub.entities.new_model -->

    === "Creation example"

        ```python
        import digitalhub as dh

        model = dh.new_model(
            project="my-project",
            name="churn-classifier",
            kind="sklearn",
            path="s3://my-bucket/models/churn-classifier.joblib",
            algorithm="RandomForestClassifier",
        )
        ```

## Retrieve and manage

Use the shared [Model management reference](../manage.md) to retrieve, update, or delete a scikit-learn Model.

## Related runtime

See the [ModelServe runtime](../../../runtimes/modelserve/overview.md) and its [scikit-learn serving action](../../../runtimes/modelserve/sklearnserve-serve/action.md).
