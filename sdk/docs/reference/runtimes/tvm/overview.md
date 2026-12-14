---
render_macros: true
---

# TVM runtime

Use Apache TVM to convert ONNX or TFLite models to Relax IR, compile them for a target architecture, and deploy the compiled `model.so` as a service.

{{ runtime_prerequisites("digitalhub-runtime-tvm") }}

The examples use `digitalhub-runtime-tvm` **0.16.2** with `digitalhub` **0.16.1**.
The TVM package adds `compile_from` and `serve_from` and lets you omit
`so_model_path` when CORE can choose the library. To update an existing
Python environment on the 0.16 release line, run the following command.

```sh
python -m pip install --upgrade "digitalhub-runtime-tvm==0.16.2"
```

In Jupyter, use `%pip install --upgrade digitalhub-runtime-tvm==0.16.2`
in the notebook and restart the kernel. These versions refer to the Python
packages. CORE manages the toolkit and serving images separately.

## How the three actions fit together

1. **Build** converts the source model into TVM's intermediate representation (IR). CORE saves the key in `function.spec.ir_model`.
2. **Compile** turns the IR into a library for one target. The Compile Run returns its key in `status.outputs.compiled_so`. CORE records each compilation in `function.status.compiled_models`.
3. **Serve** selects a compatible library for the current IR and target. To pick an exact version, supply `so_model_path` or call `function.serve_from(compile_run, ...)`.

See the [Python examples](examples.md) for automatic selection and for reusing a specific Run.

| Spec | Responsibility |
| --- | --- |
| Function | Source `model`, `format`; generated `ir_model` reference |
| Task | Function reference and common resources, profiles, environment, secrets and volumes |
| Run | Per-execution TVM options; compile groups them under `optimization` and `tuning` |

Use `profile` to choose where to run. Use `target_architecture` to choose
what to compile for. On Serve, a profile can also provide the target.
Otherwise, set the same target preset you used for Compile.

CPU remains the default without NVIDIA dependencies. Optional CUDA FP32 uses
separate toolkit/runtime images, the existing GPU resources and a target with a
nested LLVM host. See the authoritative
[CUDA guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#cuda-fp32-optional)
for offline compilation, real-device tuning and hardware validation limits.

TVM actions run on Kubernetes through CORE. Running a compiled model directly in
a local Go/Rust container is distinct from an SDK `local_execution` implementation.

{{ runtime_actions([
    ("Build", "tvm-build/action.md", "Convert an ONNX or TFLite model to Relax IR."),
    ("Compile", "tvm-compile/action.md", "Compile a Relax IR model to `model.so` for a target architecture."),
    ("Serve", "tvm-serve/action.md", "Deploy a compiled TVM model as a service."),
]) }}

{{ runtime_examples("Create, build, compile and serve a TVM model.") }}
