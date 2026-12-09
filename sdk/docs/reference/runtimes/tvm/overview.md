---
render_macros: true
---

# TVM runtime

Use Apache TVM to convert ONNX or TFLite models to Relax IR, compile them for a target architecture, and deploy the compiled `model.so` as a service.

{{ runtime_prerequisites("digitalhub-runtime-tvm") }}

Run the actions in order: **Build → Compile → Serve**. Configure the Function with
the source model and format. Build saves its IR reference in `function.ir_model`.
Each Compile Run returns its own Model key in `status.outputs.compiled_so`.
The callback also registers that version on the Function. Serve uses the target from its profile or Run, or uses `so_model_path` to pin a specific Model.

| Spec | Responsibility |
| --- | --- |
| Function | Source `model`, `format`; generated `ir_model` reference |
| Task | Function reference and common resources, profiles, environment, secrets and volumes |
| Run | Per-execution TVM options; compile groups them under `optimization` and `tuning` |

Common Task settings can be overridden for one Run. TVM options from previous Runs
or old Tasks are not defaults for new Runs.
Compile profiles come from CORE's `runtime-tvm.yaml`; advanced runs can provide
a standard LLVM or CUDA target instead. The separate `profile` chooses where a Job or
service executes; it does not choose the generated Model's target.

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
