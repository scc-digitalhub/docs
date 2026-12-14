---
render_macros: true
---

# Serve a TVM Model

Choose a `profile` for the machine that will run your model. If the profile
includes a TVM target, `function.run("serve", profile="my-profile")` is enough.
Otherwise, also set `target_architecture` to the preset used for Compile.
To deploy a particular compilation, pass its key in `so_model_path`.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| action | str | ✓ | Action to execute. Must be `serve`. |
| [volumes](../../../configuration/kubernetes.md#volumes) | list[dict] | | List of volumes. |
| [resources](../../../configuration/kubernetes.md#resources) | dict | | Resource values with optional `cpu`, `mem`, `gpu`, and `disk` keys. |
| [envs](../../../configuration/kubernetes.md#secrets-and-envs) | list[dict] | | Environment variables. |
| [secrets](../../../configuration/kubernetes.md#secrets-and-envs) | list[str] | | List of secret names. |
| [profile](../../../configuration/kubernetes.md#profile) | str | | Scheduling profile. Its Serve template can supply the target preset. |
| target_architecture | str | | Concrete target preset for automatic selection. |
| so_model_path | str | | Versioned `store://.../model/tvm-so/<name>:<id>` key from the chosen Compile Run's `status.outputs.compiled_so`. |
| served_name | str | | Model name in `/v2/models/<name>`; defaults to the Function name. |
| image | str | | Go image by default; set the Rust image to use Rust for this Run. |
| replicas | int | | Number of pods, at least one; default `1`. |
| workers | int | | Parallel model copies per pod, at least one; default `1`. |
| [service_type](../../../configuration/kubernetes.md#service-port-and-type) | str | | `ClusterIP` (default), `NodePort` or `LoadBalancer`. |
| service_name | str | | Extra Kubernetes service name, `<function>-<service_name>`; distinct from `served_name`. |

Serving options belong to the Run. Reusable Tasks contain only common infrastructure
settings, for example:

```python
task = function.new_task(action="serve", resources={"cpu": "2", "mem": "2Gi"})
```

Once Serve starts, check `run.spec.so_model_path` on the refreshed Run.
The `model` field in the preview identifies the source file.

For a CUDA library, choose a compatible GPU profile and request a GPU with
`resources={"gpu": "1"}` if the profile does not already provide one.
CORE selects the CUDA serving image from the compiled Model.
See the [CUDA guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#serve-on-a-gpu-node).

Send prediction inputs to the running service's REST or gRPC endpoint.
See [input validation](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#input-validation)
for supported tensor types and shapes.

## Example

```python
run = function.run(
    action="serve",
    so_model_path="store://my-project/model/tvm-so/my-model:<compiled-model-id>",
    served_name="my-model",
    replicas=1,
    wait=True,
)
```

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
