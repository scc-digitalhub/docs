---
render_macros: true
---

# Create a TVM Function for Serving

The serve action uses the same `tvm` Function as the [build action](../tvm-build/create.md).
The Function holds the source model and the IR reference produced by Build.
Each successful Compile adds its versioned Model key, IR and target to `function.status.compiled_models`. Serve can select from these entries or use an explicit `so_model_path`.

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
