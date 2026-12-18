---
render_macros: true
---

# Use a Guardrail Service

Check the service URL and run status through the returned `Run` entity. Guardrail request/response processing follows Envoy ExtProc; refer to the [Guardrail handler definition](../handler.md) for processing phases and response behavior.

```python
service_url = run.status.service["url"]
```

??? example "output"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.output -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### output { #digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.output .sdk-toc-entry }

    Get a run output by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `output_name` | `str` | Name of the output. | *required* |
    | `as_key` | `bool` | If True, return the key of the output. | `False` |
    | `as_dict` | `bool` | If True, return the output as a dictionary. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity | dict | str | None` | Output entity, its dictionary or its key; None if the run has no output with that name. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.output -->
??? example "outputs"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.outputs -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### outputs { #digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.outputs .sdk-toc-entry }

    Get the run outputs, by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `as_key` | `bool` | If True, return the keys of the outputs. | `False` |
    | `as_dict` | `bool` | If True, return outputs as dictionaries. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict` | Output entities, their dictionaries or their keys. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.outputs -->
??? example "result"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.result -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### result { #digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.result .sdk-toc-entry }

    Get a result by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `result_name` | `str` | Name of the result. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Any` | The result, or None. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.result -->
??? example "results"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.results -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### results { #digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.results .sdk-toc-entry }

    Get the results.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict` | The results, by name. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_python.entities.run._base.entity.RunBaseRun.results -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
