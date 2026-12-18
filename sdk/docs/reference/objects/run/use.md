---
render_macros: true
---

# Use a run

The `Run` object provides methods to inspect and control an execution.

## Persist and refresh

??? example "save"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.save -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### save { #digitalhub.entities.run._base.entity.Run.save .sdk-toc-entry }

    Save the entity into the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity saved. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.save -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.run._base.entity.Run.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.run._base.entity.Run.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.refresh -->

## Control execution

??? example "run"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.run -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### run { #digitalhub.entities.run._base.entity.Run.run .sdk-toc-entry }

    Run run.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Run` | Run object. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.run -->

??? example "wait"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.wait -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### wait { #digitalhub.entities.run._base.entity.Run.wait .sdk-toc-entry }

    Wait for run to finish.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `log_info` | `bool` | If True, log information. | `True` |
    | `timeout` | `float | None` | Maximum time to wait in seconds. If None, wait indefinitely. | `None` |
    | `poll_interval` | `float` | Time to wait between status checks in seconds. | `5.0` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Run` | Run object. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.wait -->

??? example "stop"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.stop -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### stop { #digitalhub.entities.run._base.entity.Run.stop .sdk-toc-entry }

    Stop run.

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.stop -->

??? example "resume"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.resume -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### resume { #digitalhub.entities.run._base.entity.Run.resume .sdk-toc-entry }

    Resume run.

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.resume -->

## Inspect logs and metrics

??? example "logs"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.logs -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### logs { #digitalhub.entities.run._base.entity.Run.logs .sdk-toc-entry }

    Get run logs. If no logs are present, an empty list is returned.
    In case of local execution, logs are printed to console.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `list[Log] | list[str | None]` | List of run logs. If `as_entity` is True, returns a list of `Log` objects, otherwise returns a list of log texts. A log without content has ``None`` as text. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.logs -->

??? example "log_metric"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.log_metric -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### log_metric { #digitalhub.entities.run._base.entity.Run.log_metric .sdk-toc-entry }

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

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.log_metric -->

??? example "log_metrics"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.log_metrics -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### log_metrics { #digitalhub.entities.run._base.entity.Run.log_metrics .sdk-toc-entry }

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

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.Run.log_metrics -->

## Kind-specific methods

Run kinds are provided by runtimes. See the [runtime documentation](../../runtimes/index.md) for the corresponding runtime behavior.

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
