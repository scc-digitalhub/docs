---
render_macros: true
---

# Examples

## Build once and serve on a CPU

Start with a file called `mobilenet.onnx` and a configured SDK connection.
Use [the TVM package from the prerequisites](overview.md#prerequisites).
Replace `my-amd64-profile` with a profile for an x86-64 CPU node in your project.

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

build = function.run("build", wait=True)
compile_run = function.run(
    "compile",
    target_architecture="amd64",
    resources={"cpu": "4", "mem": "8Gi"},
    wait=True,
)
serve = function.run(
    "serve",
    profile="my-amd64-profile",
    target_architecture="amd64",
    resources={"cpu": "4", "mem": "2Gi"},
    wait=True,
)
print(serve.spec.so_model_path)
```

Compile uses the IR that Build saved on the Function. Serve selects a
compatible library for that IR and target. The last line prints the version
chosen for this service.

## Choose the exact Build and Compile results

In a script that starts several Runs, you may need to deploy the result of a
particular Run. Use these calls **in place of** the Compile and Serve calls above.
Both helpers expect a `COMPLETED` Run.

```python
compile_run = function.compile_from(
    build,
    target_architecture="amd64",
    resources={"cpu": "4", "mem": "8Gi"},
    wait=True,
)
serve = function.serve_from(
    compile_run,
    profile="my-amd64-profile",
    resources={"cpu": "4", "mem": "2Gi"},
    wait=True,
)
```

| Helper | Key read from the completed Run | Field set on the new Run |
| --- | --- | --- |
| `compile_from(build, ...)` | `status.outputs.ir_module` | `ir_model_path` |
| `serve_from(compile_run, ...)` | `status.outputs.compiled_so` | `so_model_path` |

To see the two keys in a notebook, run these lines after Compile finishes.

```python
print(build.status.to_dict()["outputs"]["ir_module"])
print(compile_run.status.to_dict()["outputs"]["compiled_so"])
```

If you have only the versioned `store://` key, pass it directly to
`function.run("compile", ir_model_path=...)` or
`function.run("serve", so_model_path=...)`. An existing service keeps its
selected version when you compile again.

## Explicit CPU target

The `target` below describes an ARM64 CPU. The `profile` option controls
where the compiler runs. Select a compiler image that provides the linker
for the target.

```python
compile_run = function.run(
    "compile",
    target={"kind": "llvm", "mtriple": "aarch64-linux-gnu", "mcpu": "cortex-a72"},
    optimization={"cross_cc": "aarch64-linux-gnu-g++"},
    wait=True,
)
```

See the [Compile reference](tvm-compile/run.md) for tuning and toolchain options.

## Compile and serve on Jetson Orin

Start with the completed `build` from the CPU example. Replace `jetson-orin`
with your GPU profile name. The `jetson_orin_cuda` target selects an ARM64
host with an NVIDIA `sm_87` GPU. Request one GPU for the benchmark and one
for the service. Run these steps in sequence.

```python
resources = {"cpu": "2", "mem": "3072Mi", "gpu": "1"}
compiled = function.compile_from(
    build,
    profile="jetson-orin",
    resources=resources,
    target_architecture="jetson_orin_cuda",
    tag="orin",
    optimization={"benchmark_runs": 10},
    wait=True,
)
service = function.serve_from(
    compiled,
    profile="jetson-orin",
    resources=resources,
    workers=1,
    wait=True,
)
print(service.spec.so_model_path)
```

See [XiNet on Jetson Orin](https://scc-digitalhub.github.io/docs/0.16.1/tutorials/tvm/deploy/#xinet-on-jetson-orin)
for the console and CLI steps, including automatic model selection.

## Compile offline and serve on another CUDA device

This example targets an NVIDIA A40 on AMD64. Use a compiler profile with a
CUDA toolkit configured for [offline compilation](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#compile-without-a-gpu).
Replace both profile names with the ones available on your cluster.
Setting `benchmark_runs` to zero skips measurement on the compiler node.

```python
target = {
    "kind": "cuda",
    "arch": "sm_86",
    "host": {"kind": "llvm", "mtriple": "x86_64-linux-gnu"},
}
compiled = function.compile_from(
    build,
    target=target,
    profile="my-compiler-profile",
    optimization={"benchmark_runs": 0},
    wait=True,
)
service = function.serve_from(
    compiled,
    profile="my-a40-profile",
    resources={"gpu": "1"},
    wait=True,
)
```

Find more examples in the [tutorial repository](https://github.com/scc-digitalhub/digitalhub-tutorials).

{{ page_navigation(("Overview", "overview.md")) }}
