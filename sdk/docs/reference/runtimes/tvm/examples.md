---
render_macros: true
---

# Examples

```python
import digitalhub as dh

project = dh.get_or_create_project("my-project")
model = project.log_onnx(name="mobilenet", source="mobilenet.onnx")

function = project.new_function(
    name="mobilenet",
    kind="tvm",
    model=model.key,
    format="onnx",
)

build = function.run(
    action="build",
    wait=True,
)

compile_run = function.run(
    action="compile",
    target_architecture="auto",
    optimization={"opt_level": 3},
    tuning={"tuning_mode": "off"},
    resources={"cpu": "4", "mem": "8Gi"},
    wait=True,
)

serve = function.run(
    action="serve",
    so_model_path=compile_run.status.to_dict()["outputs"]["compiled_so"],
    served_name="mobilenet",
    replicas=1,
    resources={"cpu": "4", "mem": "2Gi"},
    wait=True,
)
```

Build saves the IR reference in the Function's `ir_model`. Each Compile Run keeps
its own compiled Model key in `status.outputs.compiled_so`. The example pins that key using `so_model_path`. For automatic selection, use a profile that supplies the serving target. Compiling another target does not
change the Model selected for this service.
TVM options belong to the Run; Task settings cover resources, profiles and volumes.

## Explicit CPU target

Profile names come from CORE's `runtime-tvm.yaml`. Instead of selecting a profile,
an advanced run can provide the target directly:

```python
compile_run = function.run(
    "compile",
    target={"kind": "llvm", "mtriple": "aarch64-linux-gnu", "mcpu": "cortex-a72"},
    optimization={"cross_cc": "aarch64-linux-gnu-g++"},
    wait=True,
)
```

Set the optional `profile` to choose a platform node, independently of this target.
The compiler must exist in the selected compile image. See the
[compile reference](tvm-compile/run.md) for tuning and toolchain options.

## Tutorials

Find additional examples in the [tutorial repository](https://github.com/scc-digitalhub/digitalhub-tutorials) of the DSLab GitHub organization.

## Compile offline and serve on a CUDA device

This example targets an NVIDIA A40 on AMD64. Replace `arch` and `mtriple` with the
destination GPU architecture and host triple. Select compiler and serving profiles
from your project. The toolkit selects the host linker when cross-compiling.

```python
target = {
    "kind": "cuda",
    "arch": "sm_86",
    "host": {"kind": "llvm", "mtriple": "x86_64-linux-gnu"},
}
built = function.run("build", sort_onnx=True, wait=True)
compiled = function.compile_from(
    built, target=target, profile="cpu",
    optimization={"benchmark_runs": 0}, wait=True,
)
service = function.serve_from(compiled, profile="your-gpu-profile", resources={"gpu": "1"})
```

The two helpers pass the versioned IR and compiled model keys from the completed Runs.

{{ page_navigation(("Overview", "overview.md")) }}
