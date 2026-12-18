---
render_macros: true
---

# Use a Hera Build Run

The build run returns the generated Argo Workflows YAML, encoded as base64, under the `workflow` result.

```python
workflow_yaml_base64 = run.result("workflow")
```

??? example "result"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.result -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### result { #digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.result .sdk-toc-entry }

    Get a result by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `result_name` | `str` | Name of the result. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Any` | The result, or None. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.result -->
??? example "results"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.results -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### results { #digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.results .sdk-toc-entry }

    Get the results.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict` | The results, by name. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_hera.entities.run._base.entity.RunHeraRun.results -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
