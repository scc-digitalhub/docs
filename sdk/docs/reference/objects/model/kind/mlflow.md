---
render_macros: true
---

# MLflow

The `mlflow` kind stores an MLflow model together with its flavor, configuration, input datasets, and signature metadata. Kind-specific fields are documented with the creation functions.

## Create

### Log

??? example "log_mlflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.log_mlflow -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub_runtime_modelserve.entities.model.mlflow.crud.log_mlflow"></a>

        Create and upload an MLflow model entity.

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
        | `flavor` | `str` | MLflow model flavor. | `None` |
        | `model_config` | `dict` | MLflow model configuration. | `None` |
        | `input_datasets` | `list[Dataset]` | Datasets used as model inputs. Each dataset can include ``name``, ``digest``, ``profile``, ``dataset_schema``, ``source``, and ``source_type``. | `None` |
        | `signature` | `Signature` | MLflow model signature with ``inputs``, ``outputs``, and ``params``. | `None` |
        | `**kwargs` | `dict` | Additional model specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Created MLflow model entity with uploaded files. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.log_mlflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.log_mlflow -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Log an MLflow model from a local MLflow artifact directory:

        ```python
        import digitalhub as dh

        model = dh.log_mlflow(
            project="my-project",
            name="fraud-detector",
            source="./mlruns/0/abc123/artifacts/model",
            flavor="sklearn",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.log_mlflow -->

### Register

??? example "register_mlflow"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.register_mlflow -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub_runtime_modelserve.entities.model.mlflow.crud.register_mlflow"></a>

        Register an MLflow model entity for an existing source.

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
        | `flavor` | `str` | MLflow model flavor. | `None` |
        | `model_config` | `dict` | MLflow model configuration. | `None` |
        | `input_datasets` | `list[Dataset]` | Datasets used as model inputs. Each dataset can include ``name``, ``digest``, ``profile``, ``dataset_schema``, ``source``, and ``source_type``. | `None` |
        | `signature` | `Signature` | MLflow model signature with ``inputs``, ``outputs``, and ``params``. | `None` |
        | `**kwargs` | `dict` | Additional model specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Model` | Registered MLflow model entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.register_mlflow -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.register_mlflow -->
        <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Register an MLflow model that already exists in remote storage:

        ```python
        import digitalhub as dh

        model = dh.register_mlflow(
            project="my-project",
            name="registered-fraud-detector",
            source="s3://my-bucket/models/fraud-detector",
            flavor="sklearn",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub_runtime_modelserve.entities.model.mlflow.crud.register_mlflow -->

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
            name="fraud-detector",
            kind="mlflow",
            path="s3://my-bucket/models/fraud-detector",
            flavor="sklearn",
        )
        ```

## Retrieve and manage

Use the shared [Model management reference](../manage.md) to retrieve, update, or delete an MLflow Model.

## Related runtime

See the [ModelServe runtime](../../../runtimes/modelserve/overview.md) and its [MLflow serving action](../../../runtimes/modelserve/mlflowserve-serve/action.md).
