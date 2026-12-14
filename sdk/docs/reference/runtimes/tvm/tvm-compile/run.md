---
render_macros: true
---

# Compile a TVM Model

Call `function.run(action="compile", ...)` with the target settings. The Run uses
`function.spec.ir_model` unless you set `ir_model_path` explicitly.

## Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| action | str | ✓ | Action to execute. Must be `compile`. |
| [volumes](../../../configuration/kubernetes.md#volumes) | list[dict] | | List of volumes. |
| [resources](../../../configuration/kubernetes.md#resources) | dict | | Resource values with optional `cpu`, `mem`, `gpu`, and `disk` keys. |
| [envs](../../../configuration/kubernetes.md#secrets-and-envs) | list[dict] | | Environment variables. |
| [secrets](../../../configuration/kubernetes.md#secrets-and-envs) | list[str] | | List of secret names. |
| [profile](../../../configuration/kubernetes.md#profile) | str | | Scheduling/resource profile; does not select the model target. |
| ir_model_path | str | | Leave empty to use `function.spec.ir_model`. To choose another Build, paste its `status.outputs.ir_module` key. |
| target_architecture | str | | Profile from CORE's YAML catalogue; default `auto`. See [target architectures](action.md#target-architecture). |
| target | dict | | Explicit standard LLVM or CUDA target object; omit `target_architecture` or set it to `auto`. CUDA requires `arch` and a nested LLVM `host` with an explicit Linux GNU triple. |
| optimization | dict | | Compiler settings described below. |
| tuning | dict | | MetaSchedule settings described below; mode defaults to `off`. |
| tag | str | | Model suffix `<function>-<tag>`; default `so`. |
| image | str | | Toolkit image override for this Run. |
| inputs | dict[str, str] | | Consumed entity keys for lineage, not inference tensor values. |

TVM options belong to the Run. Reusable Tasks contain only common infrastructure
settings, for example:

```python
task = function.new_task(action="compile", resources={"cpu": "4", "mem": "8Gi"})
```

## Example

```python
run = function.run(
    action="compile",
    target_architecture="amd64",
    optimization={"opt_level": 3},
    wait=True,
)
```

To compile the output of one particular Build, use
`function.compile_from(build_run, target_architecture="amd64", wait=True)`.
The helper reads the IR key from that completed Run. The saved Compile
Run's `spec.ir_model_path` shows the IR that was used.

## Optimization settings

These fields go inside `optimization`. Flat keyword arguments are also accepted;
explicit grouped values take precedence.

| Field | Default | Meaning |
| --- | --- | --- |
| `target_num_cores` | Job CPU request, rounded up | CPU cores used to optimize the target; applies to CUDA's LLVM host. This field wins over the CPU request; both override preset `num-cores`. |
| `opt_level` | `3` | TVM optimization level, 0–3. |
| `cross_cc` | profile default | C++ compiler linking `model.so`. |
| `cross_cc_options` | profile defaults | Separate compiler arguments; e.g. `["--sysroot=/opt/sysroots/arm64"]`. An explicit `[]` clears profile arguments. |
| `exec_mode` | `bytecode` | Relax VM `bytecode` or `compiled` graph execution. |
| `relax_pipeline`, `tir_pipeline` | `default` | Standard TVM pipeline names. |
| `benchmark_runs` | `10` | Timed inferences on a compatible compile host; `0` disables them. |
| `system_lib` | `false` | Builds a self-registering TVM module for static linking and skips the compile-time benchmark. Leave this off for standard Go/Rust serving. |
| `params_path` | IR `params.bin` | Optional weights path inside the compile container. |

## Tuning settings

Use `tuning={"tuning_mode": "off"}` to compile without tuning. Inactive values are
preserved but not applied. `apply` needs `tuning_model_path`; `tune` needs a positive
`tuning_trials` budget. Databases must match the model, effective target and TVM build.

```python
run = function.run(
    "compile",
    target_architecture="amd64_native",
    optimization={"target_num_cores": 4},
    resources={"cpu": "4", "mem": "8Gi"},
    tuning={"tuning_mode": "tune", "tuning_trials": 8000, "tuning_runner": "local"},
    wait=True,
)
```

All tuning fields use the same names/defaults as the
[complete CORE tuning reference](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#tuning-options):

| Purpose | Fields |
| --- | --- |
| Search and coverage | `tuning_mode`, `tuning_model_path`, `tuning_trials`, `max_trials_per_task`, `tuning_trials_per_iter`, `tuning_ops`, `allow_partial_tuning` |
| Measurements | `tuning_runner`, `tuning_workers`, `tuning_seed`, `tuning_number`, `tuning_repeat`, `tuning_min_repeat_ms`, `tuning_alloc_repeat`, `tuning_enable_cpu_cache_flush` |
| Timeouts | `tuning_builder_timeout_sec`, `tuning_runner_timeout_sec` |
| RPC | `rpc_tracker_host`, `rpc_tracker_port`, `rpc_tracker_key`, `rpc_session_timeout_sec` |

RPC fields are active only for `tuning_mode="tune"` with `tuning_runner="rpc"`.
That mode ignores `tuning_runner_timeout_sec` and uses `rpc_session_timeout_sec`.
`apply` uses only the database/filter/coverage settings; `off` ignores all tuning fields.

Local tuning checks the actual compile host, not the presence of `cross_cc`.
For an incompatible target, measure on an RPC device or apply an existing database.

## Explicit target

```python
run = function.run(
    "compile",
    target={"kind": "llvm", "mtriple": "aarch64-linux-gnu", "mcpu": "cortex-a72"},
    optimization={"cross_cc": "aarch64-linux-gnu-g++"},
    wait=True,
)
```

The target uses standard TVM keys. Do not combine it with a non-auto
`target_architecture`; it does not inherit preset linker settings. The separate
`profile` still chooses platform scheduling and resources.
The compiled metadata records the resolved
`target` and, when different, `target_requested`. The latter is not a Run option. The selected `image` must contain the matching
LLVM backend, compiler and libraries. Adding a target does not add a serving image.

For CUDA, use the standard nested host form, for example
`{"kind": "cuda", "arch": "sm_87", "host": {"kind": "llvm", "mtriple": "aarch64-linux-gnu"}}`.
The base `jetson_orin_cuda` preset can compile offline with a CUDA toolkit in `off`
mode. `apply` also works offline, retaining the tuned Model's exact target, including
GPU limits and host settings. Active tuning needs actual GPU limits from `Target.from_device`
and local GPU access or the existing RPC runner. CUDA builder workers default to
one; device measurements remain sequential. See the
[CUDA guide](https://scc-digitalhub.github.io/docs/0.16.1/runtimes/tvm/#cuda-fp32-optional)
for automatic CUDA image selection, offline compilation and synchronized timing.

{{ page_navigation(("Create", "create.md"), ("Use", "use.md")) }}
