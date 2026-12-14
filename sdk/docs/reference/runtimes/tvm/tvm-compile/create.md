---
render_macros: true
---

# Create a TVM Function for Compilation

The compile action uses the same `tvm` Function as the [build action](../tvm-build/create.md).
Build saves the current IR on the Function. Leave `ir_model_path` empty to
compile that IR. The Compile Run returns the versioned library key in
`status.outputs.compiled_so`. CORE also adds the key and target to the
Function's `status.compiled_models`.

```python
import digitalhub as dh

function = dh.new_function(
    project="my-project",
    name="my-tvm-model",
    kind="tvm",
    model="s3://my-bucket/models/model.onnx",
    format="onnx",
)
```

{{ page_navigation(("Action", "action.md"), ("Run", "run.md")) }}
