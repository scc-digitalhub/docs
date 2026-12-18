---
render_macros: true
---

# Use an OpenInference Service

Invoke the deployed endpoint with a request body that matches the function's input tensor schema.

```python
payload = {
    "inputs": [
        {
            "name": "input-0",
            "shape": [-1],
            "datatype": "BYTES",
            "data": ["hello world"],
        }
    ]
}
response = run.invoke(json=payload)
```

The response follows the output tensor schema declared by the function.

??? example "invoke"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_python.entities.run.python_serve.entity.RunPythonRunServe.invoke -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### invoke { #digitalhub_runtime_python.entities.run.python_serve.entity.RunPythonRunServe.invoke .sdk-toc-entry }

    Call the service of the run.

    The service is called directly when it answers, for example from
    inside the cluster; otherwise through the proxy in front of the
    cluster, configured with ``DHCORE_PROXY``, with the credentials of
    the SDK. The first call finds out which, and the run remembers it.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `method` | `str | None` | HTTP method. Defaults to POST when ``data`` or ``json`` is given, otherwise to GET. | `None` |
    | `path` | `str | None` | Path on the service, for example ``/v2/models/model/infer``. Defaults to the root of the service. | `None` |
    | `**kwargs` | `dict` | Keyword arguments of ``requests.request()``. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Response` | Response of the service. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_python.entities.run.python_serve.entity.RunPythonRunServe.invoke -->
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
