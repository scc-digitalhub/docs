---
render_macros: true
---

# Use a TVM Compile Run

Compilation publishes a Model containing `model.so` and `metadata.json`.
Serve resolves a compatible compilation of the current IR using the serving target. To pin one build, pass its `status.outputs.compiled_so` to Serve as shown below.

```python
compile_run = function.run(
    action="compile",
    target_architecture="auto",
    wait=True,
)

serve_run = function.run(
    action="serve",
    so_model_path=compile_run.status.to_dict()["outputs"]["compiled_so"],
    served_name="my-model",
    wait=True,
)
```

To serve another compiled Model, use its versioned key in `so_model_path`, for example
`store://my-project/model/tvm-so/model-so:version`. A new Compile does not change
an existing Serve Run.

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
