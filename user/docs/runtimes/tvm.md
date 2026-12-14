# TVM Runtime

The **TVM runtime** compiles a trained model into native code with [Apache TVM](https://tvm.apache.org/) and serves it through the [Open Inference v2](https://github.com/kserve/open-inference-protocol) protocol, over REST and gRPC.

Use an **ONNX** or **TFLite** model with the Linux CPU pipeline described here, or
the optional [CUDA FP32 pipeline](#cuda-fp32-optional). CPU images and defaults
remain independent of NVIDIA libraries. The toolkit compiles the model; a matching
Go or Rust runtime serves it. Compilation alone does not guarantee faster inference:
measure the result on the intended device and use MetaSchedule when needed.

![TVM runtime pipeline](../images/runtimes/tvm-pipeline.svg)

The runtime has three actions, run one after the other:

| Action | What it does | Runs as | Result |
| --- | --- | --- | --- |
| `build` | Converts the source model into Relax IR, the intermediate representation of TVM | Kubernetes Job | Model `<function>-ir`, kind `tvm-ir` |
| `compile` | Compiles the Relax IR into a native library, `model.so`, for a target architecture | Kubernetes Job | Model `<function>-<tag>`, kind `tvm-so` |
| `serve` | Deploys the compiled model as an Open Inference v2 service | Kubernetes Deployment and Service | Inference service |

## From a model to a prediction

| Step | What to do | Details |
| --- | --- | --- |
| 1. Upload the model | Create a Model of kind `onnx` or `tflite` and upload the file | [Source Models](#source-models) |
| 2. Create the function | Create a function of kind `tvm` that points to the Model | [Function](#function) |
| 3. Build | Run the `build` action | [Build action](#build-action) |
| 4. Compile | Run the `compile` action for your target | [Compile action](#compile-action), [examples](#compile-examples) |
| 5. Serve | Choose a compatible node and target, or provide a specific `so_model_path` | [Serve action](#serve-action) |
| 6. Test | Send a request to the service | [Test the service](#test-the-service) |

The [YOLO tutorial](../../tutorials/tvm/intro/) covers the console and CLI.
For a GPU example, see [XiNet on Jetson Orin](../../tutorials/tvm/deploy/#xinet-on-jetson-orin).

### What should I choose on my first Run?

For this example, upload an ONNX model and create a TVM Function for it.
Use the same Function for all three steps. Leave `image` empty to use the
images configured by your administrator.

1. **Build.** Keep the defaults and wait for `COMPLETED`. Build converts the model into TVM's intermediate representation (IR). If the error recommends reordering ONNX nodes, retry with [`sort_onnx`](#when-to-use-topological-sorting) enabled.
2. **Compile.** For an x86-64 CPU, set `target_architecture` to `amd64`. Leave `ir_model_path` empty and tuning off. Wait for `COMPLETED`.
3. **Serve.** In **Task**, select a profile for an x86-64 node. In **Run**, select `amd64` if the profile does not already supply that target. Leave `so_model_path` empty. When the Run is `RUNNING`, [send a test request](#test-the-service).

### Which model does each step use?

In the console, start with **Source Model** (`model`) on the Function.
This is your ONNX or TFLite file. If `model` appears in the Serve summary,
it still refers to that file. The service loads the compiled library.

| Step | Field in the console | What to do | Where to check the result |
| --- | --- | --- | --- |
| Build | **Current IR model** (`ir_model`) on the Function | Leave it empty when creating the Function. If you see it in a later Build summary, it shows the previous result. | A successful Build saves the same key in the Run's `status.outputs.ir_module` and the Function's `spec.ir_model`. |
| Compile | **IR model to compile** (`ir_model_path`) | Leave it empty to compile the Function's current IR. | The Run's `spec.ir_model_path` shows the IR used. Its `status.outputs.compiled_so` identifies the new library. |
| Serve | **Compiled Model** (`so_model_path`) | Leave it empty to select a library for the current IR and target. | Open the running Serve Run and check **Spec → so_model_path** for the selected version. |

To use a **specific version**, copy the entire `store://` key, including the final version ID.

- To compile an earlier Build, copy its `status.outputs.ir_module` into the Compile Run's `ir_model_path`.
- To serve a particular Compile, copy its `status.outputs.compiled_so` into the Serve Run's `so_model_path`. Choose a node that can run that library.

For older Runs, `model_path` is read as `ir_model_path` on Compile and
as `so_model_path` on Serve. New requests should use the phase-specific name.

### When should I try tuning?

Start with a working prediction. If you want faster inference, **tuning** lets the compiler try several ways to run a calculation and measure how long each takes. The **tuning database** stores those measurements inside the compiled Model.

| What you want to do | What to enter in the Compile Run | What you get |
| --- | --- | --- |
| Compile normally | Set `tuning_mode` to `off`. Leave **Tuning Database Source** empty. | A model you can serve and use as a baseline for timing. |
| Create your first database | Set `tuning_mode` to `tune`. Leave **Tuning Database Source** empty. Enter a positive `tuning_trials` budget. | A model you can serve immediately, with the measurements saved alongside it. |
| Use those measurements again | Set `tuning_mode` to `apply`. In **Tuning Database Source**, paste the full `compiled_so` value from the **tuned** Compile Run. Keep the same IR and target. | A new compiled Model using the saved measurements. No new trials are needed. |
| Try more candidates | Set `tuning_mode` to `tune`, paste the tuned Model's key into **Tuning Database Source**, and enter a new trial budget. | A new Model with the results of the continued search. |

For a small CPU example with one tunable calculation, we used `tuning_trials: 16` and `max_trials_per_task: 8`. These mean “try up to 16 candidates overall and up to 8 for any one calculation.” A larger model can need a larger budget to cover all its calculations. See [Tune once](#tune-once) for a larger example and [Reuse a tuning](#reuse-a-tuning) for the compatibility checks.

## How it works

You can build once and compile for several devices. For example, compile the
same IR for an AMD64 server and a Jetson Orin. Both results belong to the same
Function version.

Open **Function → Status → compiled_models**. Each key is a **Compile Run ID**.
Its record contains the input IR (`ir_model`), the compiled Model key
(`compiled_so`), the target and the request time (`requested_at`).
CORE also reads older records that store the target as JSON text.

For automatic selection, CORE checks the current IR and the serving target.
Among successful, compatible compilations whose Models are still `READY`,
it chooses the one **requested most recently**. A later Compile leaves an
already running service on its original version.

If you run Build again, compile the new IR for each device you want to use.
You can still select a previous library explicitly with `so_model_path`.

### What happens if I delete a compilation?

| Action | Effect |
| --- | --- |
| Stop a Serve Run | The service stops. You can reuse the compiled Model. |
| Delete a Compile Run | CORE removes that Run's entry from `compiled_models`. The published Model stays in the project. You can still select it by its `store://` key. |
| Delete one `tvm-so` Model version | CORE removes the matching entry when it can link the Model to the producing Compile Run and Function. The Run retains the original output key in its history. |

To delete a single Model version, leave **Delete all versions** unchecked.
Other compilations and the Function's IR remain available. Older Models may
lack the `produced_by` link. Their entries can remain until you delete the
corresponding Compile Runs. Automatic selection skips unavailable Models.

### Task settings and run options

| Where | What belongs there |
| --- | --- |
| Function `spec` | Source `model`, `format`, generated `ir_model` reference |
| Task `spec` | Function reference, `profile`, `resources`, `envs`, `secrets`, `volumes` |
| Build Run `spec` | Toolkit `image` and conversion options |
| Compile Run `spec` | `ir_model_path`, target selection, `tag`, `image`, `optimization`, `tuning` |
| Serve Run `spec` | Serving target preset or optional versioned `so_model_path`, name, image, workers, replicas and service options |

A Run can override common Task settings. TVM options are specific to each Run;
previous Runs and old Tasks do not supply their values. In the console, common
settings are in **Task**, TVM options in **Run**. A compile Run looks like this:

```yaml
kind: tvm+compile:run
spec:
  task: tvm+compile://my-project/<task-id>
  target_architecture: amd64
  tag: amd64
  optimization:
    opt_level: 3
    benchmark_runs: 10
  tuning:
    tuning_mode: "off"
  resources: {cpu: "4", mem: 8Gi}
```

With the REST API, create the Task first and use its key in `spec.task`. The run
kinds are `tvm+build:run`, `tvm+compile:run` and `tvm+serve:run`. With the SDK, pass
these options to `function.run(...)`. With `dhcli run`, pass the `spec` in a YAML file.
For scheduled/lifecycle runs, use the trigger's `spec.template`.

Flat compile parameters are also accepted. If a field is supplied both flat and
inside a group, the grouped value wins; saved specs use the grouped form.

## Source Models

Upload the model as a Model of kind `onnx` or `tflite`. The fields only describe the model and are all optional: the `build` action reads the real signature from the file.

| Kind | Fields |
| --- | --- |
| `onnx` | `inputs`, `outputs`, `parameters`, `opset` (the operator set version used at export) |
| `tflite` | `inputs`, `outputs`, `parameters` |

Each tensor in `inputs` and `outputs` has `name`, `dtype` and `shape`; quantized tensors also have `scale`, `zero_point` and `quantized_dimension`.

A Model of the generic kind `model` also works, for example one uploaded with `dhcli upload`: its format is then taken from the file extension.

---

## Function

A function of kind `tvm` describes the model to compile and serve.

| Field | Required | What to enter |
| --- | --- | --- |
| `model` | yes | The key of the source Model (`store://<project>/model/<kind>/<name>:<id>`, or without `:<id>` for the latest version), or an `s3://` or `https://` path. |
| `format` | no | `auto` (default), `onnx` or `tflite`. `auto` uses the kind of the Model, otherwise the file extension. |
| `ir_model` | no | Leave it empty: `build` fills it. |

```yaml
kind: tvm
name: yolo-function
spec:
  model: store://my-project/model/onnx/yolo
  format: auto
```

!!! note "When to set the format"

    `auto` works with a Model of kind `onnx` or `tflite`, and with any path ending with `.onnx` or `.tflite`. If a generic Model points to a folder or to a file without extension, set `format` to `onnx` or `tflite`.

---

## Build action

The `build` action runs a Job that converts the source model into Relax IR and saves it as the Model `<function>-ir`, of kind `tvm-ir`.

=== "ONNX"

    1. Load the ONNX model. If `sort_onnx` is enabled, sort its dependencies with the standard `onnx-ir` topological pass, preserving the original file.
    2. Optionally convert it to another operator set version (`target_opset`).
    3. Optionally simplify the graph with onnxsim (`simplify`).
    4. Run the ONNX shape inference.
    5. Validate and convert the graph into Relax IR, preserving each input data type.
    6. If some outputs of the IR have no shape, simplify the graph with onnxsim and convert it again (see [Outputs without a shape](#outputs-without-a-shape)).
    7. Save the IR and metadata, then publish the Model.

=== "TFLite"

    1. Load the TFLite model.
    2. Convert it into Relax IR. Full-integer quantized models are supported; dynamic-range quantized models are not.
    3. Save the IR with its `metadata.json` and publish the Model.

### Build options

All fields are optional: for most models the defaults are enough. The conversion options apply to **ONNX** models only.

| Field | Default | What it does |
| --- | --- | --- |
| `sort_onnx` | `false` | Orders nodes by their dependencies before conversion. Validation remains enabled when sorting is off. |
| `simplify` | `false` | Turn on to simplify the ONNX graph before conversion. Leave off on the first attempt. Build also retries with simplification if the converted outputs have no shape. |
| `target_opset`{: style="white-space: nowrap" } | empty | An opset is the version of the ONNX operators. Enter a version such as `17` only if you need to convert to that version. Conversion can fail if ONNX has no converter for an operator. |
| `opset_override`{: style="white-space: nowrap" } | model opset | Leave empty to trust the file. Set a version only when you know which operator version the importer should assume. To actually convert the operators, use `target_opset`. |
| `strict_shape_inference`{: style="white-space: nowrap" } | `false` | Turn on to check tensor dimensions more strictly during conversion. If this check fails, Build logs the reason and continues with the graph it already has. |
| `data_prop` | `false` | Turn on when ONNX needs a known constant value to work out a tensor dimension. Leave off when the dimensions are already known. |
| `keep_params_in_input`{: style="white-space: nowrap" } | `false` | Leave off to keep the usual IR layout. Turn on if you need the trained weights in a separate `params.bin` between Build and Compile. Compile embeds them in the final model. |
| `sanitize_input_names`{: style="white-space: nowrap" } | `true` | Leave on to convert unusual input names into valid identifiers. Read the resulting names from model metadata when constructing an inference request. |
| `image` | toolkit image | Leave empty to use the configured builder. To test a different compatible toolkit, paste its full container image name and tag. |

### When to use topological sorting

An ONNX node can consume a graph input, an initializer or a value produced by
an earlier node. For example, if `Conv` produces `features` and `Relu` reads
`features`, the file must list `Conv` first. Use the Build Run option
`sort_onnx` when the dependency is valid but the nodes are listed out of order.

| What you see | What to do |
| --- | --- |
| The exported model already passes ONNX validation. | Keep the default `sort_onnx: false`. |
| Build recommends sorting, as can happen with an export such as the tested `yolo26n-cls.onnx`. | Retry Build with `sort_onnx: true` using the same source file. |
| A graph-editing script appended a producer after an existing consumer, including inside a subgraph. | Enable sorting if every input still has a valid source and the dependencies are acyclic. |
| A node reads a value that does not exist, or two nodes depend on each other. | Fix the export or the graph-editing script. Reordering cannot supply a missing value or resolve a cycle. |

With the SDK, run the Build on the existing TVM Function:

```python
built = function.run("build", sort_onnx=True, wait=True)
```

Build orders the graph in memory, including subgraphs, and validates it again
after transformations. The original ONNX file is preserved. Use the resulting
IR for Compile on CPU or CUDA. Topological sorting requires no GPU or tuning
database and can be used with any MetaSchedule mode.

Unknown dimensions are stored as `-1`, while explicit zero dimensions stay zero.
Unsupported tensor types fail explicitly. The separate upstream Relax dynamic
reshape defect has not been established for all ONNX models.

### Outputs without a shape

TVM 0.26 converts some shape arithmetic into slices whose size is known only at run time, for example the box decoding at the end of YOLOv8. The outputs of the IR then have no shape, and `compile` cannot generate code for them.

The build handles this by itself: when `simplify` is `false` and some outputs have no shape, it simplifies the graph with onnxsim, which computes those values in advance, and converts it again. Nothing has to be set:

- the log of the build shows `some outputs have no shape: simplifying the graph with onnxsim and converting again`;
- `metadata.json` of the IR Model has `"simplify": true` and `"simplified_automatically": true`.

If onnxsim cannot simplify the graph, the build keeps the first conversion and warns that the outputs `still have no shape`: `compile` will then fail, see [Troubleshooting](#troubleshooting).

### Build output

| File | Content |
| --- | --- |
| `model.relax.json`{: style="white-space: nowrap" } | The Relax IR, read by `compile`. |
| `model.relax.ir`{: style="white-space: nowrap" } | An optional readable IR dump for debugging; compilation uses the JSON file. |
| `metadata.json`{: style="white-space: nowrap" } | Input and output tensors, source format and conversion settings. |
| `params.bin`{: style="white-space: nowrap" } | The weights, only with `keep_params_in_input: true`. |

---

## Compile action

The `compile` action runs a Job that compiles the Relax IR into `model.so` for a target architecture and saves it as the Model `<function>-<tag>` (`<function>-so` by default), of kind `tvm-so`, linked to the IR Model it comes from.

<a id="target-cpu-profiles"></a>

### Target profiles

The console displays **Target profile**; its API key remains `target_architecture`.
Profiles describe the generated code, independently of node scheduling.
For CPU profiles, the architecture comes first, followed by an optional CPU feature
level or board profile. `amd64` means Intel/AMD 64-bit,
`arm64` means ARM 64-bit (AArch64), and our `arm32` profile requires ARMv7 hard-float
with NEON. Armv7/Armv8/Armv9 are architecture generations, not synonyms for bitness.

| `target_architecture`{: style="white-space: nowrap" } | Where the model runs | Typical devices |
| --- | --- | --- |
| `auto` (default) | The architecture of the cluster node that runs the Job, with generic code | Nodes of the cluster |
| `amd64` | Intel/AMD 64-bit CPUs with the full x86-64-v2 feature set | Compatible servers, PCs and cluster nodes |
| `amd64_v3` | Intel/AMD 64-bit CPUs with the full x86-64-v3 feature set, including AVX2 and FMA | Compatible recent servers and PCs |
| `amd64_native` | CPU features matching the node that runs the Job | Nodes compatible with the compile node |
| `arm64` | 64-bit ARM (aarch64) | Raspberry Pi 3, 4, 5 with a 64-bit OS, NVIDIA Jetson, ARM servers |
| `arm64_pi5` | Raspberry Pi 5 (Cortex-A76, 4 cores) | Raspberry Pi 5 with a 64-bit OS |
| `arm32` | ARMv7-compatible 32-bit ARM with the hard-float ABI and NEON (armhf) | Raspberry Pi 2, 3, 4 with a 32-bit OS |
| `jetson_orin_cuda` | CUDA `sm_87` with an ARM64 Linux GNU host | Jetson Orin; requires the optional CUDA toolkit and runtime |

A more specific profile can improve performance, but requires compatible CPU features.
The model, OS and runtime must also agree on bitness and ABI. `auto` does not enable
native CPU optimization; `arm64_pi5` is not portable to Pi 3/4. `arm64` also runs on
a compatible Jetson CPU without using its GPU. The CUDA profile is a separate
compilation target. CORE selects the CUDA toolkit for that target. The Run profile controls placement.

Legacy API values remain accepted: `cpu`/`llvm` → `auto`, `x86` → `amd64`,
`x86_v3` → `amd64_v3`, `x86_native` → `amd64_native`, `armv7l` → `arm32`.
Aliases are resolved from the configuration; stored run values are not rewritten.
The console shows the canonical profile names.
LLVM triples, compiler names and container platforms keep their standard names.

!!! note "Runtime images and CORE's init image"

    Go and Rust CPU runtime image builds cover AMD64, ARM64 and ARMv7. ARM32 compilation
    and inference remain supported. CORE's default init image covers only AMD64 and
    ARM64, so serving on an ARM32 cluster node also requires an ARMv7-compatible init
    image to download the model. Standalone serving with a mounted model does not use it.

The compiler host and the model destination are independent:

| Toolkit host | Model destinations included in the image |
| --- | --- |
| AMD64 | AMD64, ARM64, ARM32 (ARMv7 hard-float) |
| ARM64 | AMD64, ARM64, ARM32 (ARMv7 hard-float) |

Only `amd64_native` requires an AMD64 compile node. `auto` generates generic code
for the compile node. Use the existing run profile to select a compatible toolkit
node; there is no ARM32 toolkit image.

### Configurable profiles

Platform administrators configure profiles in CORE's `runtime-tvm.yaml`. Each entry
separates its display name (`label`), standard TVM options as a JSON string (`target`)
and C++ linker settings (`linker`). The compiler and console use the same catalogue;
neither Java nor the SDK contains a fixed target enumeration.

Mount an override file, set
`SPRING_CONFIG_ADDITIONAL_LOCATION=file:/etc/digitalhub/runtime-tvm.yaml` and restart
CORE. Spring Boot loads the external file alongside the usual application settings.
Omitted profiles and fields retain their bundled defaults:

```yaml
runtime:
  tvm:
    targets:
      arm64_pi4:
        label: Raspberry Pi 4 - ARM 64-bit (Cortex-A72)
        target: >-
          {"kind": "llvm", "mtriple": "aarch64-linux-gnu", "mcpu": "cortex-a72",
           "mattr": ["+neon"], "num-cores": 4}
        linker:
          command: aarch64-linux-gnu-g++
          options: []
```

The new profile is selected as `target_architecture: arm64_pi4`. YAML's `>-` stores
the following JSON as a string. `mtriple` identifies the architecture/OS/ABI, `mcpu`
selects the CPU, `mattr` lists instruction features and `num-cores` sets the target
core count used for scheduling. The shared YAML reader loads this complete string,
so JSON lists, numbers and nested options retain their types when passed to TVM.

`linker.command` is the C++ compiler used to link `model.so`; `linker.options` is a
list of separate arguments, such as `["--sysroot=/opt/sysroots/arm64"]`. Use `aliases` for alternative names.
Select compatible compiler and serving nodes with each Run's `profile`. For `amd64_native`,
choose an AMD64 compiler with CPU features supported by the serving node.

`optimization.target_num_cores` overrides the Job CPU request; either one overrides
`target.num-cores`. If neither is set, the value in the target remains, including
with `mcpu: native`; native detection supplies a core count only when it is absent.
Use an explicit core count when tuning for a device with different resources.
For CUDA, these CPU settings apply to the nested LLVM `host`, not to GPU limits.

Run options keep their names: `optimization.cross_cc` overrides `linker.command`,
and `optimization.cross_cc_options` overrides `linker.options`.
For compiler arguments, choose **Profile defaults** to inherit the YAML configuration,
or **Custom arguments** to replace it. An explicit empty list clears those defaults.

Lists replace lower-priority lists; `aliases: []` or `linker.options: []` clears them.
Supplying `target` replaces its whole definition rather than inheriting potentially
incompatible CPU features.
When migrating older override files:

- Replace `RUNTIME_TVM_CONFIG` with `SPRING_CONFIG_ADDITIONAL_LOCATION` and unset
  the old variable. The dedicated TVM configuration path is no longer read.
- Replace each `target` YAML mapping with a JSON string as shown above.
- Move profile-level `cross-cc` to `linker.command`.
- Move profile-level `cross-cc-options` to `linker.options`.

This format applies only to the administrator's catalogue: an explicit Run `target`
remains an object, and `optimization.cross_cc` / `optimization.cross_cc_options`
remain Run options. SDK requests and model metadata are unchanged.
Invalid target JSON or unknown configuration-file properties under `runtime.tvm`
prevent CORE from starting. As in standard Spring Boot binding, unknown environment
variables and JVM system properties are ignored. External files follow standard
configuration precedence and profile rules. A configured file must exist unless its
location starts with `optional:`.

### Explicit target for one run

For an advanced, one-off configuration, omit `target_architecture` or leave it at
`auto`, then provide a standard TVM target of kind `llvm` or `cuda`. For example,
this LLVM target generates ARM64 CPU code:

```yaml
target:
  kind: llvm
  mtriple: aarch64-linux-gnu
  mcpu: cortex-a72
optimization:
  cross_cc: aarch64-linux-gnu-g++
  cross_cc_options: []
```

Leave `target_architecture` at `auto` when supplying an explicit target. The Run `profile` still selects the node. An explicit target
does not inherit a preset's linker settings. `cross_cc_options` passes
arguments separately; for example `["--sysroot=/opt/sysroots/arm64"]` uses target
libraries at that path **inside the compile container**.

The compiler links a small LLVM object before processing the model, so a missing
or incompatible toolchain fails early. Another CPU family may require a custom
`image` with its LLVM backend, compiler and target libraries. Configuring its name
does not add a runtime image. CUDA additionally needs a CUDA-enabled toolkit and
runtime; see [CUDA FP32](#cuda-fp32-optional).

### Compile options

All fields are optional. These fields are directly inside the Run `spec`:

| Field | Type | Default | Purpose |
| --- | --- | --- | --- |
| `ir_model_path` | string | Function `ir_model` | Leave empty for the latest IR recorded on this Function version. To compile a specific Build, copy its `status.outputs.ir_module` key here. |
| `target_architecture` | string | `auto` | Choose where the model will run, e.g. `amd64` for a compatible x86-64 CPU or `arm64` for a 64-bit ARM CPU. Use `auto` when the compile node is the intended architecture. |
| `target` | object | unset | Leave empty when a preset covers your device. For a custom GPU, use the explicit CUDA example below and supply the GPU architecture and Linux host that will load the library. |
| `tag` | string | `so` | Enter a short suffix to recognize the output later. For a Function named `yolo`, entering `arm64` produces a Model named `yolo-arm64`. |
| `image` | string | Toolkit image | Leave empty for automatic toolkit selection. Enter a full image name and tag only to use a specific compatible compiler. |

The following fields go inside `optimization` (**Advanced compilation**):

| Field | Type | Default | Purpose |
| --- | --- | --- | --- |
| `target_num_cores` | integer ≥ 1 | Job CPU request, rounded up | Enter a number such as `4` to optimize for four CPU cores. This also applies to the host CPU of a CUDA target. Keep the same value when reusing tuning results. |
| `opt_level` | integer 0–3 | `3` | Keep `3` for ordinary compilation. Try a lower value when diagnosing whether a compiler optimization changes the result. |
| `exec_mode` | string | `bytecode` | Keep `bytecode` initially. To compare the two ways TVM runs the graph, build a second version with `compiled` and time both on the same device. Both compile the operators. |
| `cross_cc` | string | Preset linker, otherwise native compiler | Leave empty to use the compiler selected by the preset. Override it only if the Job must use a particular linker, e.g. `aarch64-linux-gnu-g++` for a 64-bit ARM Linux library. |
| `cross_cc_options` | list of strings | Preset arguments, normally `[]` | Enter extra linker arguments as a list, one argument per item. Leave unset to inherit the preset. Enter `[]` to clear its arguments. |
| `relax_pipeline` | string | `default` | Keep `default`. If your toolkit provides a named sequence of graph transformations, enter its installed name here. |
| `tir_pipeline` | string | `default` | Keep `default`. If your toolkit provides a named sequence of low-level code transformations, enter its installed name here. |
| `system_lib` | boolean | `false` | Builds a self-registering TVM module for static linking. Leave this off for the standard Go/Rust serving workflow. Enabling it skips the compile-time benchmark. |
| `params_path` | string | IR `params.bin` | Leave empty to use the weights saved by Build. Override only if the Job can read another compatible weights file at the path you enter. |
| `benchmark_runs` | integer ≥ 0 | `10` | Enter how many complete predictions Compile should time on compatible hardware. Keep `10` for a first measurement or enter `0` to skip timing, e.g. for offline CUDA compilation. |

These optimization settings still apply when MetaSchedule is off. Tuning fields
belong to the separate [tuning group](#tuning-options).

### Compile examples

In the console, choose **compile → CREATE** and set the target in the Run step.
With the CLI, save this as `compile.yaml`:

```yaml
spec:
  target_architecture: amd64
  tag: amd64
  optimization:
    opt_level: 3
  resources: {cpu: "4", mem: 8Gi}
```

```sh
dhcli run tvm+compile -p my-project -n yolo-function -f compile.yaml
```

Change `target_architecture` and `tag` to `arm64` or `arm32` to compile the same IR
for those devices. The preset supplies the linker. For a specific IR version, add
`ir_model_path: store://my-project/model/tvm-ir/yolo-function-ir:<id>` to the Run.

Each successful Compile records its Model key in `status.outputs.compiled_so`.
Select `amd64` or the corresponding ARM target in Serve to let CORE choose
the matching library. To deploy a particular compilation, copy its versioned
`tvm-so` key into `so_model_path`. You can keep both compilations and
continue using an existing service.

### Compile output

| File | Content |
| --- | --- |
| `model.so` | The compiled model. |
| `metadata.json`{: style="white-space: nowrap" } | The IR metadata plus how the library was built: `target`, optional `target_requested`, `target_triple`, `tvm_version`, `tvm_git_commit`, `opt_level`, `exec_mode`, `relax_pipeline`, `tir_pipeline`, `tag`, and the `benchmark` and `meta_schedule` sections when present. |
| `tuning/` | The tuning database, only for tuned models. |

The metadata fields describe different stages:

| Field | Meaning |
| --- | --- |
| `target` | Effective TVM target used to compile, including the nested LLVM host for CUDA. |
| `target_requested` | Original target passed to the compiler, saved when different from `target`; useful for diagnosing `auto` or `mcpu: native`. Not a Run option. |
| `target_triple` | Host architecture, OS and ABI, e.g. `aarch64-linux-gnu`; for CUDA this comes from `target.host.mtriple`. CORE uses it to select a serving architecture. |

The Run's `target` is an input object; the Model's `target` is the resolved target
serialized as a string. The Go/Rust runtime consumes the Model metadata, not the
preset name or CORE's YAML file.

`toolchain` records the compiler executable, its argument list and the compiler
host triple. These identify how the library was linked; they do not change where
the compiled model can run.

## CUDA FP32 (optional)

CUDA uses separate toolkit and Go/Rust runtime images for Linux AMD64 or ARM64.
The existing CPU images, including ARM32, remain usable without NVIDIA libraries.
The initial GPU scope is **FP32**. FP16/BFLOAT16 serving inputs and outputs are unsupported;
internal mixed precision operations require separate GPU accuracy and kernel checks. A CPU model runs on a
compatible Jetson ARM64 CPU; using its GPU requires compiling a CUDA model and
selecting a CUDA runtime image.

The intended Jetson deployment baseline is **JetPack 7.2**, L4T **39.2**, CUDA
**13.2.1** and Ubuntu **24.04**, as listed in NVIDIA's
[JetPack 7.2 release information](https://developer.nvidia.com/embedded/jetpack/downloads/archive-7.2).
Verify the installed vendor stack and container compatibility on the device.
For the current ARM64 base, the host also requires **NVIDIA Container Toolkit 1.19.1
or newer**. Check `nvidia-ctk --version`: the JetPack version does not establish this.
Version 1.19.0 fails in the compatibility hook before the container entrypoint;
[NVIDIA fixed the parser in 1.19.1](https://github.com/NVIDIA/nvidia-container-toolkit/releases/tag/v1.19.1).
Update the host toolkit; disabling image requirements does not fix the parser.

Before starting a GPU container, record the actual Jetson stack on the node:

```sh
uname -m
cat /etc/nv_tegra_release
nvidia-ctk --version
```

These commands only inspect the host. Inside the selected CUDA toolkit container,
with the node's real GPU access enabled, check that `tvm.cuda(0).exist` is true
before compiling for measurements or running inference. An absent device is an
unavailable hardware test, not a successful CUDA check. Keep driver stubs out of
this container's loader path. Use the existing node profile when running through
CORE; no additional node selector is needed.

For NVIDIA A40 on AMD64, for example, use `target.arch: sm_86` and
`target.host.mtriple: x86_64-linux-gnu`. Use the GPU architecture and host triple
of the serving device when compiling for a different destination.
Check numerical accuracy and performance on the actual device.

### Compile without a GPU

The CUDA toolkit can compile on AMD64 for either AMD64 or ARM64 hosts without a
GPU. Use `tuning_mode: "off"`, or `apply` with a compatible existing database.
The `jetson_orin_cuda` preset supplies this standard TVM target and the
`aarch64-linux-gnu-g++` linker:

```json
{"kind":"cuda","arch":"sm_87","host":{"kind":"llvm","mtriple":"aarch64-linux-gnu"}}
```

The nested `host` describes the CPU part of `model.so`; the CUDA `arch` describes
the GPU. For AMD64 NVIDIA, provide an explicit target with
`host.mtriple: x86_64-linux-gnu` and the actual GPU's `sm_...` architecture. The toolkit selects the linker for the host.
Use `optimization.cross_cc` to override it. Keep `target_architecture` at `auto` when providing `target`.
There is no separate top-level `target_host` or serving device option.

For example, save this as `compile-orin-cuda.yaml`:

```yaml
spec:
  target_architecture: jetson_orin_cuda
  tag: orin-cuda
  profile: amd64-compiler # Replace with your configured AMD64 node profile.
  resources: {cpu: "4", mem: 8Gi}
  optimization:
    benchmark_runs: 0
  tuning:
    tuning_mode: "off"
```

```sh
dhcli run tvm+compile -p my-project -n yolo-function -f compile-orin-cuda.yaml
```

The default CUDA toolkit is published as
`ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0-cuda13.2.1`.
When the compile Job runs on AMD64, the node pulls the AMD64 toolkit even when
the target is Orin. A serving Pod on Orin pulls the ARM64 CUDA runtime.
For local development, build a `local/...` image from the component repository
and load it on the node that will run it. For example, from the toolkit repository:

```sh
docker build -f tvm-toolkit/Dockerfile.cuda \
  --build-arg TVM_CUDA_BUILD_JOBS=2 \
  -t local/tvm-toolkit:0.26.0-cuda13.2.1-amd64 tvm-toolkit
```

The toolkit includes CUDA compilation tools and a CUDA-enabled TVM runtime. A
driver stub is available only for isolated compilation/checks without a GPU;
CORE enables it for CUDA compilation with zero benchmark runs and off/apply tuning.
Standalone offline compilers can append the toolkit's stub directory to their loader path.
The toolkit's `check_cuda.py --require-no-gpu` checks generated libraries for both
host architectures; it does not run CUDA kernels on hardware.

### Serve on a GPU node

Use the existing `profile`, `resources.gpu`, `image` and `envs` settings. The
platform's configured profile selects a suitable GPU node and NVIDIA device access;
CORE selects the compiler image from the target and the serving image from the selected compiled Model. An explicit `image` overrides the corresponding default. For example:

```yaml
spec:
  so_model_path: store://my-project/model/tvm-so/yolo-function-orin-cuda:<id>
  profile: your-jetson-gpu-profile
  workers: 1
  resources: {cpu: "4", mem: 2Gi, gpu: "1"}
```

Replace the profile and versioned Model key with your deployment values.
For automatic selection, the profile or Serve Run supplies the CUDA preset for this node. An explicit `so_model_path` selects that version. A CUDA-capable Go or
Rust runtime derives its backend from artifact metadata, uses visible CUDA device
`0` and a CPU host, and fails clearly when the required backend/device is absent.
There is no CPU fallback for a CUDA artifact. NVIDIA driver/device access must be
provided by the host's container runtime. For standalone Docker, use the matching
CUDA image and model with the host's supported GPU options, for example `--gpus all`
on a configured AMD64 NVIDIA host. Runtime images do not need `nvcc` or driver stubs.

Start with one worker: every worker loads its own model and uses GPU memory. REST
and gRPC requests remain unchanged. Serving copies inputs and outputs and waits
for GPU completion before returning a response.

### How do I know the GPU is doing the work?

1. **Compile.** Run on a GPU node with one GPU and `optimization.benchmark_runs: 10`. In the main container logs, look for `cuda:0` and benchmark timings. A `skipped` result gives the reason the benchmark could not run.
2. **Serve.** In the Go container logs, look for `TVM runtime ready` with `backend` set to `cuda`. [Send an inference request](#test-the-service) and check the response against a known result.
3. **Check utilization.** Open **Compute Resources** during repeated requests. The GPU chart requires a metrics provider. An empty chart means the utilization is unknown.

The Compile benchmark measures inference with inputs on the GPU (`input_resident`)
and with the input copy included (`input_transfer_inclusive`). Both timings
exclude HTTP requests and response processing. See the
[Orin walkthrough](../../tutorials/tvm/deploy/#xinet-on-jetson-orin) for all three Runs.

### Tune and measure on hardware

`tune` needs an available compatible GPU locally, or an existing GPU device
registered with the TVM RPC tracker. The base Orin preset intentionally omits
hardware limits. On the actual measurement device, query them with the matching
CUDA-enabled TVM build:

```python
import tvm

device = tvm.cuda(0)
if not device.exist:
    raise RuntimeError("No CUDA device is available; hardware measurement was not run")
detected = tvm.target.Target.from_device(device)
for name in ("arch", "max_shared_memory_per_block", "max_threads_per_block", "thread_warp_size"):
    print(name, detected.attrs[name])
```

Supply these actual GPU limits in an explicit CUDA `target`, alongside its nested
LLVM host. Do not infer them from CPU requests or invent defaults. Local tuning
checks the GPU and limits; RPC tuning requires the supplied device profile.
`tuning_workers` defaults to `1` for CUDA and controls parallel candidate builds;
GPU measurements remain sequential, including RPC. Increasing builder workers
does not measure several candidates at once on one GPU. CPU cache flushing is
rejected for active CUDA tuning. `off` and `apply` do not require GPU measurements.
For `apply`, retain the tuned Model's exact effective target, including its GPU
limits and LLVM host settings; a base preset without those limits is not equivalent.

CUDA compile benchmarks synchronize work and report `input_resident` (inputs
already on the GPU, measured with the CUDA time evaluator) separately from
`input_transfer_inclusive` (host-to-device inputs plus inference, synchronized wall
time). Both exclude output transfer, HTTP, preprocessing and model loading.
Client end-to-end latency includes those additional costs; it is a separate
measurement. Without a usable local GPU/host combination, `benchmark.skipped`
explains why no timing was produced. Do not report compilation success as a GPU
inference or performance result.

---

## Model Optimization

If Build reports an ONNX node ordering problem, see [When to use topological sorting](#when-to-use-topological-sorting). MetaSchedule operates later, during Compile, on the IR produced by Build.

Untuned CPU code can be slower than ONNX Runtime. **MetaSchedule** measures candidate
schedules on the target hardware and applies the best valid records it finds.
The result depends on the model, hardware, thread count and search budget; compare
measured inference times before assuming an improvement.

| Mode | Active settings | Result |
| --- | --- | --- |
| `off` (default) | No tuning fields | Ordinary compilation; other tuning values are retained but ignored before validation. |
| `tune` | Database/coverage, search and measurement settings | Measures candidates and saves the database in the compiled Model's `tuning/` folder. |
| `apply` | `tuning_model_path`, `tuning_ops`, `allow_partial_tuning` | Uses a selected database without running a search. |

The form hides inactive fields and supplies typed defaults when tuning is enabled.
The total `tuning_trials` budget remains your choice. A later Run never discovers a
database automatically: set `tuning_model_path` to reuse or continue one.

### Tune once

For the first run, leave **Tuning Database Source** (`tuning_model_path`) empty.
Choose `tune` and set a positive `tuning_trials` budget. The compile creates the database.
Tune on hardware compatible with the serving device. The example below is for CPU;
CUDA also requires the [hardware profile and GPU access](#tune-and-measure-on-hardware).
Set resources in **Task**, then
the target, **Advanced compilation** and **MetaSchedule tuning** in **Run**:

```yaml
spec:
  target_architecture: amd64_native
  tag: tuned
  resources:
    cpu: '4'
    mem: 8Gi
  optimization:
    target_num_cores: 4
  tuning:
    tuning_mode: tune
    tuning_trials: 8000
    max_trials_per_task: 256
```

Result: the Model `<function>-tuned`, whose `tuning/` folder holds the database. Its key, shown in the detail page of the Model, is what the next compiles need, for example `store://my-project/model/tvm-so/yolo-function-tuned:<id>`.

### Reuse a tuning

Set `tuning_mode: apply` and the versioned key of the tuned Model. Keep the same
effective target and core count:

```yaml
spec:
  target_architecture: amd64_native
  tag: fast
  optimization:
    target_num_cores: 4
  tuning:
    tuning_mode: apply
    tuning_model_path: store://my-project/model/tvm-so/yolo-function-tuned:<id>
```

The Job downloads and validates that Model's `tuning/` folder, then applies its records without new measurements. The `meta_schedule` section of the new `metadata.json` shows `"mode": "apply"` and `"database_reused": true`. The new Model has its own copy of `tuning/`, so it can be reused in turn.

A tuning can be reused only when these match:

| Must match | Why it matters |
| --- | --- |
| TVM version and commit | Use a toolkit containing the same Apache TVM version and commit, e.g. `tvm-toolkit:0.16.3-tvm0.26.0`. |
| Target | Same effective target, including CPU features, CUDA architecture/limits and LLVM host settings where applicable, and `target_num_cores`. When `target_num_cores` is empty it comes from `resources.cpu`: changing the CPUs of the run makes the database incompatible. With `amd64_native` the CPU model of the node counts too. |
| IR | Matching source/IR identity; changing the model or conversion can invalidate the database. |
| Coverage | All selected tunable functions need valid records unless `allow_partial_tuning` is `true`. Unselected operations keep default schedules. |

When something does not match, the run stops in **ERROR** with `incompatible MetaSchedule database` and the list of differences, or with `does not cover every selected function`.

### Continue a tuning

To add more measurements to an existing database, run `compile` with `tuning_mode: tune`, the key of the tuned Model in `tuning_model_path` and a `tuning_trials` budget for the search. The search restarts from the variants already measured.

### Tuning options

All these fields go inside `tuning`. Counts are integers; timeouts are seconds.

| Field | Default | What it does |
| --- | --- | --- |
| `tuning_mode` | `off` | `off`, `tune` (search the fastest code) or `apply` (reuse an earlier search). |
| `tuning_trials` | empty | Total number of variants to measure. **Required** with `tune`. |
| `max_trials_per_task`{: style="white-space: nowrap" } | `16` | Maximum variants per extracted tuning task (which can contain fused operators). |
| `tuning_trials_per_iter`{: style="white-space: nowrap" } | `64` | Variants measured for each task in one round. |
| `tuning_ops` | all | List of task-name filters, e.g. `[conv2d]`; applies to both `tune` and `apply`. |
| `tuning_model_path`{: style="white-space: nowrap" } | empty | An earlier compiled Model: `tune` continues its search, `apply` uses it. **Required** with `apply`. |
| `tuning_workers` | CPU: `resources.cpu`; CUDA: `1` | Parallel candidate builds. CPU RPC also uses this connection limit; CUDA measurements stay sequential. |
| `tuning_seed` | `0` | Random seed, for repeatable searches. |
| `tuning_number` | `3` | Runs averaged in one measurement. |
| `tuning_repeat` | `1` | Measurements taken for each variant. |
| `tuning_min_repeat_ms`{: style="white-space: nowrap" } | `100` | Minimum length of one measurement, in milliseconds. |
| `tuning_alloc_repeat`{: style="white-space: nowrap" } | `1` | Input buffers rotated between measurements, to reduce cache effects. |
| `tuning_enable_cpu_cache_flush`{: style="white-space: nowrap" } | `false` | Flushes CPU caches before each CPU measurement; rejected for active CUDA tuning. |
| `tuning_builder_timeout_sec`{: style="white-space: nowrap" } | `30` | Time limit to compile one variant. |
| `tuning_runner_timeout_sec`{: style="white-space: nowrap" } | `30` | Local runner timeout; ignored with RPC, which uses its session timeout. |
| `allow_partial_tuning`{: style="white-space: nowrap" } | `false` | Allows incomplete optimization for intentional partial searches; it still requires usable records. |

Failed candidates are counted in `tuning/errors.json`, which also records the first
error returned by TVM. The Job log shows that cause directly. On a busy node, set
larger builder/runner timeouts explicitly. Compilation stops before publication
when the database has no valid records.

For your first search, set the total budget and keep the measurement defaults. Change one group at a time:

- **Choose what to search.** Use `tasks.json` from a previous tuning run to find task names. For example, set `tuning_ops: [conv2d]` only if the names contain that text. Use `max_trials_per_task` to cap time spent on one task and `tuning_trials_per_iter` to change the batch size per round. Keep `allow_partial_tuning` off if every selected task must have a successful measurement.
- **Repeat a comparison.** Keep `tuning_seed` the same across runs. If timings fluctuate, try `tuning_repeat: 3` to take three measurements per candidate. `tuning_number` controls executions within each measurement and `tuning_min_repeat_ms` sets its minimum duration. Larger values take longer.
- **Control memory and parallel work.** Keep `tuning_alloc_repeat: 1` initially. Increase it to rotate through more input buffers. Enable `tuning_enable_cpu_cache_flush` only for a CPU experiment measuring cold-cache performance. Increase `tuning_workers` only when the builder has spare CPU and memory.
- **Handle a timeout.** If the log says a candidate timed out while building, increase `tuning_builder_timeout_sec`. If it timed out while running locally, increase `tuning_runner_timeout_sec`. For a remote device, change `rpc_session_timeout_sec` instead.

### Tuning on a device

For a target that cannot execute on the compile node, register a compatible device
with a TVM RPC tracker and use `tuning_runner: rpc`. The device needs the matching
TVM runtime and libraries. Alternatively, use `apply` with a compatible database.
These fields also belong inside `tuning`:

| Field | Default | What it does |
| --- | --- | --- |
| `tuning_runner` | `local` | `local` measures in the compile Job, `rpc` on a device registered with the tracker. |
| `rpc_tracker_host`{: style="white-space: nowrap" } | empty | Host of the TVM RPC tracker. **Required** with `rpc`. |
| `rpc_tracker_port`{: style="white-space: nowrap" } | empty | Port of the TVM RPC tracker. **Required** with `rpc`. |
| `rpc_tracker_key`{: style="white-space: nowrap" } | empty | Key the device is registered with. **Required** with `rpc`. |
| `rpc_session_timeout_sec`{: style="white-space: nowrap" } | `60` | Time limit of one RPC session. |

Local tuning ignores RPC fields. CORE rejects missing tuning budgets/databases,
`tuning_workers` above the Job CPU allocation, and local target cores above that
allocation. The compile Job checks the actual
host architecture, ABI and CPU instructions detectable by LLVM before local
measurements; this is not an exhaustive CPU compatibility certification. ARM targets can
be tuned locally on compatible ARM nodes; using `cross_cc` is not itself a reason
to reject local tuning or skip a benchmark. Otherwise use RPC or apply a matching
database. RPC receives candidates linked with the same compiler/options as the
final model.

### Budget and measurements

- The first-round budget is `selected tasks × min(tuning_trials_per_iter, max_trials_per_task)`.
  The log reports it. The default cap of 16 trials per task is small; increase it
  together with the total budget for a wider search.
- Use the same target and threads per worker when tuning, benchmarking and serving.
- For CPU, `benchmark_runs` measures TVM in a subprocess on the **compile host**: synthetic
  inputs are allocated first, up to five warm-ups run, then the configured number
  of VM calls are timed. Metadata records `mean_ms`, `p50_ms`, `p90_ms`, `min_ms`,
  thread count and sample count. It excludes image preparation, HTTP and model loading.
- An incompatible host, unsupported CPU instructions or a failed benchmark can
  produce `benchmark.skipped`; that is not an inference result on the target device.
  This built-in benchmark does not compare against ONNX Runtime.
- CUDA has [separate synchronized resident and transfer-inclusive timings](#tune-and-measure-on-hardware).

## Serve action

The `serve` action deploys the compiled Model. An init container downloads `model.so` and `metadata.json` into the pod; the serve image loads them and exposes the model on port `8080` (REST) and `9000` (gRPC).

### Serve options

Choose a profile for the device. If the profile supplies a TVM target,
leave `target_architecture` empty. Otherwise, select the same target you
used for Compile. Leave `so_model_path` empty for
[automatic selection](#how-it-works), or enter a compiled Model key to
deploy that exact version.

| Field | Default | What it does |
| --- | --- | --- |
| `target_architecture` | Execution profile | Concrete target preset for automatic selection. |
| `so_model_path`{: style="white-space: nowrap" } | Automatic selection | Versioned `store://.../model/tvm-so/<name>:<id>` key from the chosen Compile Run's `status.outputs.compiled_so`. |
| `served_name`{: style="white-space: nowrap" } | function name | Name of the model in the API, `/v2/models/<served_name>`. Letters, digits, `.`, `_` and `-`, starting and ending with a letter or digit. |
| `replicas` | `1` | Start with `1`. Enter `2` to run two service pods when enough resources are available. |
| `workers` | `1` | Start with `1`. Try `2` if requests queue up and one pod has enough CPU and memory for two copies of the model. |
| `service_type`{: style="white-space: nowrap" } | `ClusterIP` | Keep `ClusterIP` for clients inside the cluster. Choose `NodePort` for access through a node port or `LoadBalancer` if your cluster provides external load balancers. |
| `service_name`{: style="white-space: nowrap" } | empty | Leave empty for normal use. To request an extra service name, enter a short suffix such as `demo`. For Function `yolo`, the extra name is `yolo-demo`. |
| `image` | platform serve image (Go by default) | Custom serve image for this run, overriding `RUNTIME_TVM_SERVE`. See [Serving runtimes](#serving-runtimes). |

```yaml
spec:
  so_model_path: store://my-project/model/tvm-so/yolo-function-amd64:<compiled-model-id>
  workers: 1
  resources:
    cpu: "2"
    mem: 2Gi
```

When the Run requests CPUs, CORE derives the thread count from CPUs divided by workers (at least one thread). To choose the number yourself, add `TVM_NUM_THREADS` to `envs`.

Size `workers` and the pod's CPU/memory allocation for the expected concurrency.
With the current Go image, a request waiting for a free Nuclio worker
returns HTTP `503` / gRPC `RESOURCE_EXHAUSTED` when worker allocation times out.
The older Go `0.26.0-r2` image can return HTTP `500` for this condition.
This capacity limit is separate from tensor validation and native execution errors.

When the Run is **RUNNING**, `status.service` reports the platform address.
`status.inference_v2` contains `baseUrl`, `model`, `inferenceUrl`, `modelMetadataUrl`,
`modelReadinessUrl`, `readinessUrl` and `livenessUrl` for the console client.
`served_name` defaults to the Function name; `service_name` does not rename the model.
Use REST port `8080`, not gRPC port `9000`.

The selected `so_model_path` is saved in the Run. When copying a Run, keep that key to
serve the same Model, or replace it with the output of another successful Compile.
Omit the key to select again for the current IR and target.

### Where the service runs

A profile determines where the service runs. Choose a node that can run
the compiled library, even when you set `so_model_path` yourself.

For example, on Jetson Orin, choose the profile for your Orin node and
request a GPU. If that profile only selects the node, set
`target_architecture` to `jetson_orin_cuda`. If the compiled Model predates
the Function's compilation history, supply its full key in `so_model_path`.

An administrator can set the target in the profile. For an AMD64 node,
keep the placement settings in the first YAML document of the Kubernetes
profile template and add this second document.

```yaml
---
kind: tvm+serve:run
spec:
  target_architecture: amd64
```

| Compiled for | Nodes of the service |
| --- | --- |
| `amd64`, `amd64_v3`, `amd64_native`, `auto` on an AMD64 node | `amd64` |
| `arm64`, `arm64_pi5`, `auto` on an ARM64 node | `arm64` |
| `arm32` | `arm` (ARMv7, hard-float, NEON) |
| `jetson_orin_cuda` | `arm64`, with compatible NVIDIA GPU/driver access and a CUDA runtime image |

The Go and Rust CPU images support all three CPU architectures. CUDA images support AMD64 and ARM64. Each node downloads its own image variant. An ARM64 model can be served inside the platform when the cluster
has ARM64 nodes, for example a Raspberry Pi running a 64-bit OS and joined to the cluster.
ARM32 nodes also need an ARMv7-compatible init image: CORE's default init image covers
only AMD64 and ARM64. Matching the architecture does not replace CPU-feature and ABI
compatibility checks; for example, an `arm64_pi5` model needs a compatible Cortex-A76 CPU.

A profile that selects unavailable resources can leave a pod pending. A pod on an
incompatible architecture can start and fail during model loading.

### Endpoints

| What | REST | gRPC |
| --- | --- | --- |
| Server live | `GET /v2/health/live` | `ServerLive` |
| Server ready | `GET /v2/health/ready` | `ServerReady` |
| Server metadata | `GET /v2` | `ServerMetadata` |
| Model ready | `GET /v2/models/<name>/ready` | `ModelReady` |
| Model metadata | `GET /v2/models/<name>` | `ModelMetadata` |
| Inference | `POST /v2/models/<name>/infer` | `ModelInfer` |

The gRPC API is the `inference.GRPCInferenceService` of the [KServe v2 protocol](https://github.com/kserve/open-inference-protocol).

Read `/v2/models/<name>` first, then send exactly the advertised input names,
datatypes, shapes and number of values. For a model exposing `x: FP32 [1,4]`, this
is a complete inference request (it is **not** a YOLO input):

```json
{
  "inputs": [
    {"name": "x", "datatype": "FP32", "shape": [1, 4], "data": [1.0, 2.0, 3.0, 4.0]}
  ]
}
```

The response lists output tensors with their name, datatype, shape and data.
For quantized `INT8`/`UINT8` tensors, REST metadata includes `parameters.scale`,
`parameters.zero_point` and, when present, `parameters.quantized_dimension`.
Recover real values with `real = (quantized - zero_point) * scale`; per-axis values
apply along `quantized_dimension` (zero when omitted).

Health success is HTTP `200`; clients should not require a JSON body, which differs
between the Go and Rust servers. A metadata request is a convenient check through
the CORE proxy.

Rules for the requests:

- `data` holds the values in row-major order, flat or nested.
- Inputs are matched by name when every input has a name that matches the model; otherwise by position.
- Supported data types: `FP32`, `FP64`, `INT8`, `INT16`, `INT32`, `INT64`, `UINT8`, `UINT16`, `UINT32`, `UINT64`. `FP16` is not supported.

### Input validation

!!! note "Runtime image versions"

    The Go and Rust `0.16.3-tvm0.26.0` images include the checks below. Older Go
    `0.26.0-r2` and Rust `0.26.0-r1` images do not include these fixes. Select the
    desired version with the serve Run's `image` field or configure the platform
    default. Existing compatible models can be reused when the Apache TVM version
    and commit are unchanged.

Both runtimes validate requests against the loaded model before executing TVM:

- Supply one tensor per model input, with the advertised datatype, rank and static
  dimensions. Matching the total number of values alone is insufficient: `[1, 4]`
  and `[2, 2]` are different shapes.
- Negative dimensions in **model metadata** allow dynamic sizes. Request dimensions
  must be nonnegative and the number of values must equal their product. A scalar
  has shape `[]` and one value. A dynamic signature still depends on the shapes
  supported by the compiled model.
- Numeric values must be finite and fit their datatype. Integer values must be
  integral: `1.0` and `1e1` are accepted, while `1.5` and out-of-range values are
  rejected. Use integer JSON literals to retain full `INT64`/`UINT64` precision.
- gRPC accepts typed `contents` or little-endian `raw_input_contents`. Do not combine
  them in one request. Raw encoding requires exactly one buffer per input, with the
  expected datatype and byte count.

Input names retain the positional fallback described above; an unknown tensor name
alone does not make a request invalid. The served **model name** must match for
inference and metadata requests, including over gRPC.

| Result | REST | gRPC | What to check |
| --- | --- | --- | --- |
| Invalid input | `400` | `INVALID_ARGUMENT` | Datatype, shape, values and payload encoding against model metadata. |
| Unknown model | `404` | `NOT_FOUND` | The Run's `served_name`, otherwise the Function name; supply it explicitly to gRPC. |
| TVM execution failure | `500` | Go: `UNKNOWN`; Rust: `INTERNAL` | Server logs for the native error. Rust returns a generic message to the client. |

---

## Test the service

The default `ClusterIP` service is internal to the cluster. There are three ways to
test it; NodePort/LoadBalancer access depends on the platform network configuration.

=== "From your computer"

    The [CLI](../components/cli.md) (version 0.15 or later) opens an authenticated port-forward to the service. It carries REST requests only.

    ```sh
    dhcli login
    dhcli services -p my-project
    dhcli port-forward -p my-project -f yolo-function -l 18080
    ```

    In another terminal:

    ```sh
    curl http://localhost:18080/v2/models/yolo-function
    ```

=== "Locally with Docker"

    Download the compiled Model and run the same serve image on your computer. REST and gRPC both work.

    ```sh
    dhcli download model -p my-project -n yolo-function-amd64 -d ./yolo-model

    docker run --rm -p 8080:8080 -p 9000:9000 \
      -v "$PWD/yolo-model:/shared/model" \
      -e TVM_MODEL_NAME=yolo-function \
      ghcr.io/scc-digitalhub/tvm-runtime-go:0.16.3-tvm0.26.0
    ```

    In another terminal:

    ```sh
    curl http://localhost:8080/v2/models/yolo-function
    ```

    The model must be compiled for the architecture of your computer (`amd64` or `auto` on a compatible Intel/AMD 64-bit PC).

=== "On an ARM device"

    Use a device with Docker and either a 64-bit ARM OS or an ARMv7 hard-float 32-bit OS with NEON. Download the matching Model and start the image there. For a 64-bit OS:

    ```sh
    dhcli download model -p my-project -n yolo-function-arm64 -d ./yolo-model

    docker run --rm -p 8080:8080 -p 9000:9000 \
      -v "$PWD/yolo-model:/shared/model" \
      -e TVM_MODEL_NAME=yolo-function \
      ghcr.io/scc-digitalhub/tvm-runtime-go:0.16.3-tvm0.26.0
    ```

    For a 32-bit OS, download `yolo-function-arm32` instead. For a 64-bit OS, use `arm64` (or `arm64_pi5` on Pi 5). Docker picks the image variant of the device automatically. This standalone example does not use CORE's init image.

The [tutorial](../../tutorials/tvm/test/) includes a standalone Python client for a
real picture. It does not depend on private or locally ignored test scripts.

## Common run options

Every action accepts the standard options of the platform: `resources`, `envs`, `secrets`, `volumes` and `profile` (see [Kubernetes resources](../tasks/kubernetes-resources.md)). Starting values for small models (adjust to the model and available resources):

Choose the **profile** from the list provided by your installation. It determines where the Job or service can run. Choose **resources** for that action: for example, request more memory if Kubernetes reports `OOMKilled`, or more `resources.disk` if the working volume fills up. For a GPU Run, choose a profile that can reach the intended GPU and request the GPU as described in the CUDA section.

Leave **envs**, **secrets** and **volumes** empty for a routine TVM Run unless your installation requires them. Use **envs** for a setting the container must read, **secrets** for credentials supplied by the platform and **volumes** for extra files that must appear inside the container.

| Action | CPU | Memory | Notes |
| --- | --- | --- | --- |
| `build` | 2–4 | 4–8 Gi | Grows with the model size. |
| `compile` | 4 | 8 Gi | Starting point for small models; tuning and larger models can need more memory. |
| `serve` | 1–4 | 1–2 Gi | The CPUs are split among the `workers`. |

`resources.disk` sets the working volume size (default `4Gi`). `profile` chooses
platform scheduling/resources, not the model target. Choose compatible compiler and serving nodes for each Run.
`inputs` records consumed entity keys; it does not contain inference tensor data.

---

## Inside the Jobs

The `build` and `compile` Jobs run the `tvm-toolkit` image, which contains only the tools: Apache TVM, LLVM, the native/cross compilers and the ONNX and TFLite importers. The scripts that do the work are part of the runtime: the platform mounts them into each Job, so a new version of the platform updates them without a new image.

| Script | Role |
| --- | --- |
| `entrypoint.sh` | Prepares the working folders and starts the script of the action. |
| `build_onnx.py`, `build_tflite.py` | Convert the source model into Relax IR (`build`). |
| `compile_model.py` | Compiles the IR into `model.so` (`compile`). |
| `tuning.py`, `benchmark.py` | MetaSchedule tuning and the timing of the library, used by `compile_model.py`. |
| `publish.py` | Uploads the result as a Model of kind `tvm-ir` or `tvm-so` and records it in the run. |
| `common.py` | Helpers shared by the other scripts. |

The platform chooses the script from the action and the source format, and passes
the Run's options as environment variables (`TVM_TARGET`, `TVM_OPT_LEVEL`, ...).
Build records the published IR key in the Function's `ir_model`. Compile records
its compiled Model key in the Run's `status.outputs.compiled_so` and in `function.status.compiled_models`.

Publication uses direct HTTP calls to CORE, without installing or calling the
DigitalHub SDK. It follows the same Model lifecycle: `CREATED` → `UPLOADING` →
`READY`. The publisher registers the Model, uploads its artifacts through signed
storage URLs, records file information and marks the Model ready before recording
its key in the Run outputs. Large files use multipart uploads. Up to 100 file
entries are stored in `status.files`; larger collections use CORE's file index.
Upload failures mark the Model `ERROR`.

A `READY` Model is distinct from a `COMPLETED` build or compile Run. Wait for the
Run to complete successfully before starting the next action. Output registration
and Build's Function reference update retry transient failures up to three attempts; if
either cannot be confirmed, the Run fails and the registered Model remains
recoverable from the log and, when recorded, `run.status.outputs`.

The publisher patches the individual Run output and checks the Model key in CORE's
response. CORE keeps the current Run state and merges the output with any existing
outputs. Storage uploads use signed URLs. The publisher sends the `DHCORE_*`
credentials only to CORE.

---

## Serving runtimes

The `serve` action supports Go and Rust images. They read the same model folder, expose the same endpoints on the same ports and accept the same requests. Go is the platform default; use the `image` field to choose another serve image for a single run:

```yaml
spec:
  image: ghcr.io/scc-digitalhub/tvm-runtime-rust:0.16.3-tvm0.26.0
```

Each CPU serving tag below includes `linux/amd64`, `linux/arm64` and
`linux/arm/v7`. Each CUDA serving tag includes `linux/amd64` and `linux/arm64`.
Use the common tag to let the node pull its own variant. See [CUDA FP32](#cuda-fp32-optional).

| | Go (default) | Rust |
| --- | --- | --- |
| Image | `ghcr.io/scc-digitalhub/tvm-runtime-go:0.16.3-tvm0.26.0` | `ghcr.io/scc-digitalhub/tvm-runtime-rust:0.16.3-tvm0.26.0` |
| Server | Nuclio processor with a native `tvm` runtime | Standalone `tvm-serve` server |
| How it calls TVM | Go, through cgo and the TVM C API | Rust, through the TVM C API |
| Parallel requests | One Nuclio worker per `workers`, each with its own model copy | One thread per `workers`, each with its own model copy |
| Maximum REST request | 512 MiB | 1 GiB |
| Maximum gRPC message | 512 MiB | 512 MiB |
| Maximum output tensors | 64 | No equivalent fixed limit |
| Extra response field | — | `parameters.inference_time_ms` |
| Platforms | `linux/amd64`, `linux/arm64`, `linux/arm/v7` | `linux/amd64`, `linux/arm64`, `linux/arm/v7` |

Neither image contains Python. Each serves one Model, without automatic request
batching. Clients handle preprocessing and output decoding. Both use these environment variables:

| Variable | Default | Description |
| --- | --- | --- |
| `TVM_MODEL_DIR`{: style="white-space: nowrap" } | `/shared/model` | Folder with `model.so` and `metadata.json`. Set by the platform. |
| `TVM_MODEL_NAME`{: style="white-space: nowrap" } | `model` | Model name in the API. Set from `served_name`, otherwise the Function name. |
| `TVM_SERVE_WORKERS`{: style="white-space: nowrap" } | `1` | Parallel workers. Set by the platform from `workers`. |
| `TVM_NUM_THREADS`{: style="white-space: nowrap" } | every core | Threads used by TVM for each worker. Set by the platform from `resources.cpu / workers`, unless `envs` sets it. |
| `TVM_SERVE_PORT`{: style="white-space: nowrap" } | `8080` | REST port. |
| `TVM_SERVE_GRPC_PORT`{: style="white-space: nowrap" } | `9000` | gRPC port. |

At startup, both runtimes refuse a model, with a clear error, when it was compiled
with another TVM release or for another host CPU architecture, or when it uses an
unsupported data type. A CPU build rejects CUDA artifacts; a CUDA build additionally
requires its CUDA backend, driver and visible device.

!!! note "Use compatible Apache TVM builds"

    The serve images check that `model.so` was built with their own Apache TVM
    version and commit. Rebuild the IR and compiled models when either changes.
    An image tag can also identify a packaging revision: for example,
    `0.26.0-r1` can still contain Apache TVM `0.26.0`. Changing that revision alone
    does not require recompiling models, but verify the existing models with the
    new image before deployment. CPU, ABI and data-type requirements still apply.

---

## Models produced

The `build` and `compile` actions publish Models named `<function>-ir` (kind `tvm-ir`) and `<function>-<tag>` (kind `tvm-so`). The framework is `tvm`, the algorithm `tvm-relax-ir` or `tvm-compiled-so`, and the specification contains:

| Field | Description |
| --- | --- |
| `entry` | Function of the model to call, usually `main`. |
| `inputs`, `outputs` | Tensors, with `name`, `dtype`, `shape` and, when quantized, `scale`, `zero_point` and `quantized_dimension`. |
| `source_format`, `keep_params_in_input`, `sanitize_input_names` | How the IR was built (`tvm-ir`). |
| `target`, `opt_level`, `manifest` | How the library was compiled, and its full `metadata.json` (`tvm-so`). |

---

## Platform configuration

The defaults below match CORE `0.16.1-beta8`. Administrators can override them
for their installation. In `0.16.3-tvm0.26.0`, `0.16.3` identifies the image release
and `0.26.0` identifies Apache TVM. The Python SDK has its own version.

Administrators choose the images with these environment variables of the Core:

| Variable | Default | Description |
| --- | --- | --- |
| `SPRING_CONFIG_ADDITIONAL_LOCATION` | no additional file | Additional Spring Boot configuration location, e.g. `file:/etc/digitalhub/runtime-tvm.yaml`; restart CORE after changing it. |
| `RUNTIME_TVM_BUILDER_ONNX`{: style="white-space: nowrap" } | `ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0` | Image of `build` for ONNX models. |
| `RUNTIME_TVM_BUILDER_TFLITE`{: style="white-space: nowrap" } | `ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0` | Image of `build` for TFLite models. |
| `RUNTIME_TVM_COMPILER`{: style="white-space: nowrap" } | `ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0` | Image of `compile`. |
| `RUNTIME_TVM_SERVE`{: style="white-space: nowrap" } | `ghcr.io/scc-digitalhub/tvm-runtime-go:0.16.3-tvm0.26.0` | Default image of `serve`, overridden by the run's `image` field. |
| `RUNTIME_TVM_COMPILER_CUDA` | `ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0-cuda13.2.1` | Compiler image for CUDA targets. |
| `RUNTIME_TVM_SERVE_CUDA` | `ghcr.io/scc-digitalhub/tvm-runtime-go-cuda:0.16.3-tvm0.26.0-cuda13.2.1` | Serving image for compiled CUDA models. |
| `RUNTIME_TVM_HOME_DIR`{: style="white-space: nowrap" } | `/shared` | Working folder inside the pods. |
| `RUNTIME_TVM_VOLUME_SIZE`{: style="white-space: nowrap" } | `4Gi` | Default size of the working volume. |
| `RUNTIME_TVM_USER_ID`, `RUNTIME_TVM_GROUP_ID` | platform user and group | User and group the pods run as. |

For Rust on CPU, set `RUNTIME_TVM_SERVE` to `ghcr.io/scc-digitalhub/tvm-runtime-rust:0.16.3-tvm0.26.0`. For CUDA, set `RUNTIME_TVM_SERVE_CUDA` to `ghcr.io/scc-digitalhub/tvm-runtime-rust:0.16.3-tvm0.26.0-cuda13.2.1`. A Run can still select a different image with `image`.

CORE uses Apache TVM 0.26.0 images. Configure the CPU defaults with
`RUNTIME_TVM_COMPILER` and `RUNTIME_TVM_SERVE`, and the CUDA defaults with
`RUNTIME_TVM_COMPILER_CUDA` and `RUNTIME_TVM_SERVE_CUDA`. A Run can override its image.
Choose a published image compatible with both the TVM build and the target host.

---

## Troubleshooting

| Problem | Cause and solution |
| --- | --- |
| The compile Job is killed (`OOMKilled`, exit code 137) | Inspect the pod termination reason. For `OOMKilled`, increase memory or reduce tuning workers; CPU allocation alone does not fix it. |
| Build error `No Adapter From Version <n> for <operator>` | `target_opset` asks for a conversion ONNX cannot do: leave `target_opset` empty, or choose a version supported by all the operators. |
| Build error `cannot detect the TVM source format` | The Model is of kind `model` and its path has no `.onnx` or `.tflite` extension: use a Model of kind `onnx` or `tflite`, or set `format` in the function. |
| Compile error `CodeGenVM cannot handle this intrinsic now` | The IR has outputs without a shape and onnxsim could not fix them: the build log shows `still have no shape`. Build with `simplify: true` to see the onnxsim error, or export the model again with fixed shapes. See [Outputs without a shape](#outputs-without-a-shape). |
| `model.relax.json not found` | Check the Run's explicit `ir_model_path` and the IR Model files; clear the override to use `function.spec.ir_model`. |
| `tvm+compile needs an IR model`{: style="white-space: nowrap" } | Run `build` first, or set `ir_model_path` to an IR Model. |
| `No completed compilation`{: style="white-space: nowrap" } | Set `so_model_path` to the versioned `tvm-so` key in the chosen Compile Run's `status.outputs.compiled_so`. |
| Build reports `not topologically sorted` | Retry with `sort_onnx: true` when the error recommends it. This fixes node order, not missing inputs or cycles. |
| The compile run goes to **ERROR** at once, with a message about tuning | The tuning options do not fit together, for example `tune` without `tuning_trials`: see [Tuning options](#tuning-options). |
| The compile or serve run stays **PENDING** | Check the Run profile, requested resources and pod events. A profile that selects an incompatible host can also cause model loading to fail. See [Where the service runs](#where-the-service-runs). |
| The serve pod restarts right after starting | Check the pod log for the loader error. Verify that the runtime and model use the same TVM release, that the target matches the node and that the input and output types are supported. |
| CUDA backend/device is unavailable | Select a CUDA-enabled image and provide real NVIDIA driver/device access. A CPU image cannot execute CUDA artifacts. Driver stubs are only for isolated offline compilation. |
| CUDA tuning reports missing limits | Query `Target.from_device` on the measurement GPU and supply its actual limits in an explicit target; the Orin compile preset intentionally omits them. |
| `404` on `/v2/models/<name>` | The name is not the `served_name` of the run (by default, the function name). |
| Inference returns `400` / `INVALID_ARGUMENT` | Compare the request datatype, full shape, value count and numeric ranges with model metadata. For gRPC, use typed or raw contents, never both. See [Input validation](#input-validation) for the runtime versions concerned. |
| The endpoint cannot be reached from your computer | The default service is internal: use `dhcli port-forward`, or a platform-approved external route. |

---

## Source code

Each component has a README with more details:

| Component | What it contains |
| --- | --- |
| [runtime-tvm](https://github.com/scc-digitalhub/digitalhub-core/tree/main/runtimes/runtime-tvm) | The runtime in the Core: actions, options and the scripts run by the Jobs. |
| [digitalhub-tvm-toolkit](https://github.com/scc-digitalhub/digitalhub-tvm-toolkit) | The image of `build` and `compile`: Apache TVM, LLVM, ARM compilers, ONNX and TFLite importers. |
| [Go serve runtime](https://github.com/scc-digitalhub/digitalhub-serverless/blob/serverless-tvm/pkg/processor/runtime/tvm/README.md) | The default serve image, in `digitalhub-serverless`. |
| [digitalhub-tvm-rust](https://github.com/scc-digitalhub/digitalhub-tvm-rust) | The Rust serve image. |

## Management with SDK

Check the [SDK TVM runtime documentation](https://scc-digitalhub.github.io/docs/0.16.1/sdk/reference/runtimes/tvm/overview/) for more information.

## See Also

- [Tutorial: compile and serve an ONNX model with TVM](../../tutorials/tvm/intro/)
- [Serving Machine Learning Models](../ml-tasks/serving-ml-models.md)
- [Invoke, use, and expose services](../tasks/services.md)
- [CLI](../components/cli.md)
