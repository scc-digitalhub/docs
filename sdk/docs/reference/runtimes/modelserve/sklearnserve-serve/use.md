---
render_macros: true
---

# Use a Scikit-learn Serving Run

The service is executed remotely. Call `run.refresh()` and inspect `run.status` to check its progress. When ready, the status includes the service details.

By default, `invoke()` sends requests to the MLServer V2 inference endpoint at `http://<service_url>/v2/models/{model_name}/infer`. The default model name is `"model"`; pass `model_name` if the endpoint uses a different name. To call another endpoint on the service, pass its relative `path`.

```python
run.refresh()
run.status

response = run.invoke(
    model_name="my-model",
    json={"inputs": [...]}
)
```

??? example "invoke"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_modelserve.entities.run.modelserve_run.entity.RunModelserveV2Run.invoke -->
    <!-- Do not edit: generated from digitalhub-runtime-modelserve 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### invoke { #digitalhub_runtime_modelserve.entities.run.modelserve_run.entity.RunModelserveV2Run.invoke .sdk-toc-entry }

    Call the service of the run, by default at the V2 inference endpoint
    of the model (``/v2/models/{model_name}/infer``).

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `method` | `str | None` | HTTP method. Defaults to POST when ``data`` or ``json`` is given, otherwise to GET. | `None` |
    | `path` | `str | None` | Path on the service. Overrides the default path. | `None` |
    | `model_name` | `str | None` | Model of the default path. Defaults to ``model``. | `None` |
    | `**kwargs` | `dict` | Keyword arguments of ``requests.request()``. | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Response` | Response of the service. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_modelserve.entities.run.modelserve_run.entity.RunModelserveV2Run.invoke -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
