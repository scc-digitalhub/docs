---
render_macros: true
---

# Use a model

The common `Model` object methods apply across model kinds. They let you persist or refresh an entity, handle its files, and log metrics.

## Persist and refresh

These methods interact with the entity in the backend or locally.

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.model._base.entity.Model.update .sdk-toc-entry }

    Update the entity in the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.model._base.entity.Model.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.model._base.entity.Model.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.refresh -->

## File I/O

Use these methods to handle model files.

??? example "as_file"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.as_file -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### as_file { #digitalhub.entities.model._base.entity.Model.as_file .sdk-toc-entry }

    Temporarily download the entity's files.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Generator[str, None, None]` | Context manager yielding the local path of the downloaded files. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.as_file -->

??? example "download"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.download -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### download { #digitalhub.entities.model._base.entity.Model.download .sdk-toc-entry }

    Download the entity's files to a local destination.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `destination` | `str` | Local destination directory. If omitted, use the project context directory for this entity type. | `None` |
    | `overwrite` | `bool` | Whether to overwrite existing files. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Destination path returned by the store. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.download -->

??? example "upload"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.upload -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### upload { #digitalhub.entities.model._base.entity.Model.upload .sdk-toc-entry }

    Upload local files to the entity's storage path.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `source` | `SourcesOrListOfSources` | Local file or files to upload. | *required* |
    | `keep_dir_structure` | `bool` | Whether to preserve the source directory structure. | `False` |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityErrorFileNotFound` | If a source file does not exist. |
    | `EntityError` | If the upload fails for another supported storage or filesystem error. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.upload -->

??? example "files"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.files -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### files { #digitalhub.entities.model._base.entity.Model.files .sdk-toc-entry }

    Return file objects associated with the entity.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `list[MaterialFile]` | Objects built from the files API or the entity status. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.files -->

## Metrics

The common `Model` object can record one or more metrics and exposes them through its `metrics` property.

??? example "metrics"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.metrics -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### metrics { #digitalhub.entities.model._base.entity.Model.metrics .sdk-toc-entry }

    Get metrics from entity status.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict[str, MetricType]` | Metrics dictionary. |

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.metrics -->

??? example "log_metric"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.log_metric -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### log_metric { #digitalhub.entities.model._base.entity.Model.log_metric .sdk-toc-entry }

    Log metric into entity status.
    A metric is named by a key and value (single number or list of numbers).
    The metric by default is put in a list or appended to an existing list.
    If single_value is True, the value will be a single number.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `key` | `str` | Key of the metric. | *required* |
    | `value` | `MetricType` | Value of the metric. | *required* |
    | `overwrite` | `bool` | If True, overwrite existing metric. | `False` |
    | `single_value` | `bool` | If True, value is a single value. | `False` |

    **Examples:**

    Log a new value in a list

    ```pycon
    >>> entity.log_metric("loss", 0.002)
    ```

    Append a new value in a list

    ```pycon
    >>> entity.log_metric("loss", 0.0019)
    ```

    Log a list of values and append them to existing metric:

    ```pycon
    >>> entity.log_metric(
    ...     "loss",
    ...     [
    ...         0.0018,
    ...         0.0015,
    ...     ],
    ... )
    ```

    Log a single value (not represented as list):

    ```pycon
    >>> entity.log_metric(
    ...     "accuracy",
    ...     0.9,
    ...     single_value=True,
    ... )
    ```

    Log a list of values and overwrite existing metric:

    ```pycon
    >>> entity.log_metric(
    ...     "accuracy",
    ...     [0.8, 0.9],
    ...     overwrite=True,
    ... )
    ```

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.log_metric -->

??? example "log_metrics"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.log_metrics -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### log_metrics { #digitalhub.entities.model._base.entity.Model.log_metrics .sdk-toc-entry }

    Log metrics into entity status. If a metric is a list, it will be logged as a list.
    Otherwise, it will be logged as a single value.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `metrics` | `dict[str, MetricType]` | Dict of metrics to log. | *required* |
    | `overwrite` | `bool` | If True, overwrite existing metrics. | `False` |

    **Examples:**

    Log multiple metrics at once

    ```pycon
    >>> entity.log_metrics(
    ...     {
    ...         "loss": 0.002,
    ...         "accuracy": 0.95,
    ...     }
    ... )
    ```

    Log metrics with lists and single values

    ```pycon
    >>> entity.log_metrics(
    ...     {
    ...         "loss": [
    ...             0.1,
    ...             0.05,
    ...         ],
    ...         "epoch": 10,
    ...     }
    ... )
    ```

    Append to existing metrics (default behavior)

    ```pycon
    >>> entity.log_metrics(
    ...     {
    ...         "loss": 0.001,
    ...         "accuracy": 0.96,
    ...     }
    ... )  # Appends to existing
    ```

    Overwrite existing metrics

    ```pycon
    >>> entity.log_metrics(
    ...     {
    ...         "loss": 0.0005,
    ...         "accuracy": 0.98,
    ...     },
    ...     overwrite=True,
    ... )
    ```

    ???+ see-also "See Also"

        log_metric

    <!-- END GENERATED: sdk-member digitalhub.entities.model._base.entity.Model.log_metrics -->

## Kind-specific APIs and runtime workflows

Runtime-specific model classes only define their constructors and kind-specific data; they do not add instance methods beyond the common `Model` interface documented above. Kind-specific `log_*()` and `register_*()` APIs are functions, not `Model` methods; see the [kind pages](create.md).

Serving is a separate runtime workflow that uses a runtime `Function`, not a `Model` method. See the [ModelServe runtime](../../runtimes/modelserve/overview.md) or the [TVM runtime](../../runtimes/tvm/overview.md).

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
