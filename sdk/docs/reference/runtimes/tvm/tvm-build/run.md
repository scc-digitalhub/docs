---
render_macros: true
---

# Build a TVM Model

Call `function.run(action="build", ...)` to convert the source model to Relax IR.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| action | str | ✓ | Action to execute. Must be `build`. |
| [volumes](../../../configuration/kubernetes.md#volumes) | list[dict] | | List of volumes. |
| [resources](../../../configuration/kubernetes.md#resources) | dict | | Resource values with optional `cpu`, `mem`, `gpu`, and `disk` keys. |
| [envs](../../../configuration/kubernetes.md#secrets-and-envs) | list[dict] | | Environment variables. |
| [secrets](../../../configuration/kubernetes.md#secrets-and-envs) | list[str] | | List of secret names. |
| [profile](../../../configuration/kubernetes.md#profile) | str | | Scheduling/resource profile; does not select the model target. |
| image | str | | Optional toolkit image override. |
| sort_onnx | bool | | Enable this if Build reports nodes in the wrong order. The default is `False`. Validation always runs. |
| simplify | bool | | Set to `True` to simplify the graph. The default is `False`. Build also retries with simplification if outputs lack shapes. |
| target_opset | int | | Convert to this ONNX opset. |
| opset_override | int | | Importer opset override, without converting the model. |
| strict_shape_inference | bool | | Set to `True` for strict shape inference. The default is `False`. |
| data_prop | bool | | Set to `True` to propagate constants during shape inference. The default is `False`. |
| keep_params_in_input | bool | | Set to `True` to save weights in `params.bin` for Compile to embed. The default is `False`. |
| sanitize_input_names | bool | | Sanitize model input names; default `true`. |
| inputs | dict[str, str] | | Consumed entity keys for lineage, not inference tensor values. |

Set `model` and `format` on the Function. The conversion options above apply
to ONNX. Leave `ir_model` empty when you create the Function. After Build
succeeds, the Run's `status.outputs.ir_module` and the Function's
`spec.ir_model` point to the same IR version.

`sort_onnx` is independent of `simplify`. If sorting alone fixes a rejected graph,
the build error recommends `sort_onnx=True`. Retry with that option; the source
ONNX file remains unchanged and the build publishes the resulting IR, not another
ONNX Model. Missing inputs and cycles require fixing the source model.

Reusable Tasks contain only common infrastructure settings, for example:

```python
task = function.new_task(action="build", resources={"cpu": "2", "mem": "4Gi"})
```

## Example

```python
run = function.run(
    action="build",
    simplify=True,
    resources={"cpu": "2", "mem": "4Gi"},
    wait=True,
)
```

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
