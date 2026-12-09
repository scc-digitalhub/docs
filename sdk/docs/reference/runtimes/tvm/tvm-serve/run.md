---
render_macros: true
---

# Serve a TVM Model

With a target-aware profile, call `function.run("serve", profile="my-profile")`. For a placement-only profile, also set a concrete `target_architecture`. To pin a particular version, pass `so_model_path`.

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

The Run keeps its selected version as `so_model_path`. Older Models can be selected explicitly by key.
`profile` must select a node compatible with the Model's architecture and CPU.
For a CUDA artifact, CORE selects the configured CUDA runtime image. Provide the
existing `resources={"gpu": "1"}`/GPU profile settings. The backend comes from Model
metadata; there is no new device option and no CPU fallback. See the
[CUDA guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#serve-on-a-gpu-node).

These parameters configure the service; inference tensors are sent directly to its
REST or gRPC endpoint. Request validation is implemented by the Go/Rust serving
image and does not require new SDK parameters. Go `0.26.0-r3` and Rust `0.26.0-r2`
include these checks. Set `image` to the desired version if the platform default
still uses an older runtime. See the
[input validation guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#input-validation).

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
