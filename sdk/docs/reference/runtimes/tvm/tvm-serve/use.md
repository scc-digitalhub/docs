---
render_macros: true
---

# Use a TVM Serving Run

Refresh the Run and inspect its status until the service is ready.

```python
run.refresh()
print(run.spec.so_model_path)
print(run.status)
```

`run.status.service` describes the Kubernetes service. `run.status.inference_v2`
contains `model`, `baseUrl`, `inferenceUrl`, `modelMetadataUrl`, `modelReadinessUrl`,
`readinessUrl` and `livenessUrl`. The model name is `served_name`, otherwise the
Function name. Read metadata before constructing an inference tensor.

Use the metadata datatype and a concrete shape consistent with its rank and static
dimensions. Send exactly the number of values implied by that shape.
The Go and Rust runtimes reject incompatible tensors with HTTP `400` or gRPC
`INVALID_ARGUMENT`, while preserving positional input matching when names do not
all match. Older images may behave differently; see the
[input validation guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#input-validation)
for image versions, numeric limits and gRPC encoding rules.

The default service URL is internal to Kubernetes. Use `dhcli port-forward` to
call REST from your computer; a browser cannot resolve a cluster-only hostname
by itself. See the [inference tutorial](https://scc-digitalhub.github.io/docs/0.16.1/tutorials/tvm/test/).

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
