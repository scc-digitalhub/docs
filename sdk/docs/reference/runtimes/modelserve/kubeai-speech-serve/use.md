---
render_macros: true
---

# Use a KubeAI Speech Run

The service is executed remotely. Call `run.refresh()` and inspect `run.status` to check its progress. When ready, the status includes the service details. Use the service's documented request path and payload when calling `invoke()`.

```python
run.refresh()
run.status

# Set request_path and payload for your deployed model.
response = run.invoke(path=request_path, json=payload)
```

??? example "invoke"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.ServeRunMixin.invoke -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### invoke { #digitalhub.entities.run._base.entity.ServeRunMixin.invoke .sdk-toc-entry }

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

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.ServeRunMixin.invoke -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
