# Build, compile and serve the model

Follow steps 1–5 to serve YOLO on an AMD64 CPU. To try the GPU example directly,
jump to [XiNet on Jetson Orin](#xinet-on-jetson-orin).

In the console, open your Function and select the action. In **Task**, choose
the execution profile and resources. In **Run**, set the options for this
execution. With `dhcli`, save the YAML files in your current folder.

Wait for Build and Compile to reach `COMPLETED` before starting the next step.
Serve stays `RUNNING` while the service is available.

## 1. Upload the model

=== "Console"

    Open **Models** and click `CREATE`. Choose the kind `onnx`, enter the name `yolo` and upload `yolov8n.onnx` at the bottom of the form.

=== "CLI"

    ```sh
    dhcli upload model -p tvm-test -n yolo -f yolov8n.onnx
    dhcli list models -p tvm-test
    ```

The runtime recognizes the format by itself: from the kind `onnx` of the Model, or from the `.onnx` extension of the file uploaded with the CLI (a Model of the generic kind `model`).

## 2. Create the function

=== "Console"

    Open **Functions**, click `CREATE`, choose the kind `tvm` and enter the name `yolo-function`. In the specification:

    | Field | Value |
    | --- | --- |
    | `model` | the key of the `yolo` Model, shown in its detail page, e.g. `store://tvm-test/model/onnx/yolo:<id>` |
    | `format` | `auto` |

=== "CLI"

    Create `yolo-function.yaml`:

    ```yaml
    kind: tvm
    name: yolo-function
    spec:
      model: store://tvm-test/model/model/yolo
      format: auto
    ```

    A key without `:<id>` refers to the latest version of the Model. `dhcli upload` creates a Model of kind `model`, hence `model/model` in the key.

    ```sh
    dhcli create function -p tvm-test -f yolo-function.yaml
    ```

## 3. Build: ONNX to Relax IR

`build` converts the model into Relax IR. YOLOv8n needs no conversion option: we only give the Job enough resources. If the imported outputs lack shapes, the build automatically retries with onnxsim; see [Outputs without a shape](../../../runtimes/tvm/#outputs-without-a-shape).

=== "Console"

    Open the function, select the **build** tab and click `CREATE`. In the first step:

    | Field | Value |
    | --- | --- |
    | `resources` | CPU `4`, memory `8Gi` |

    Leave the other fields empty and complete the form.

=== "CLI"

    Create `build.yaml`:

    ```yaml
    spec:
      resources:
        cpu: "4"
        mem: 8Gi
    ```

    ```sh
    dhcli run tvm+build -p tvm-test -n yolo-function -f build.yaml
    dhcli list runs -p tvm-test
    dhcli log <run-id> -p tvm-test
    ```

When Build reaches `COMPLETED`, open **Status → outputs → ir_module**.
This key points to `yolo-function-ir`. Build also saves it in `function.spec.ir_model`.
If you see `ir_model` in a later Build preview, it is the previous result. Leave it alone.

!!! note "Leave `target_opset` empty"

    Set `target_opset` only if the model really needs an opset conversion: ONNX cannot convert every operator to every version, and the build fails with `No Adapter From Version ...`. All the build options are described in the [runtime reference](../../../runtimes/tvm/#build-options).

## 4. Compile for the cluster (AMD64)

`compile` turns the IR into `model.so` for a target architecture. First we compile for AMD64 (Intel/AMD 64-bit), to serve the model on the cluster.

The model destination is not the compiler node: the toolkit can compile this AMD64
model on AMD64 or ARM64. Only `amd64_native` requires an AMD64 compile node.
The profile menu comes from CORE's `runtime-tvm.yaml`; administrators can add profiles
without changing the SDK. Advanced runs can instead set a standard LLVM `target`
object and compiler options, as described in the [target guide](../../../runtimes/tvm/#configurable-profiles).

=== "Console"

    Select the **compile** tab of the function and click `CREATE`. Set `resources` in the
    **Task** step, then `target_architecture`, `tag` and **Advanced compilation** in the **Run** step:

    | Field | Value | Why |
    | --- | --- | --- |
    | `target_architecture`{: style="white-space: nowrap" } | `amd64` | requires x86-64-v2 (`amd64_v3` requires x86-64-v3, including AVX2 and FMA) |
    | `tag` | `amd64` | names the Model `yolo-function-amd64` |
    | `optimization.opt_level` | `3` | TVM pass optimization level; separate from MetaSchedule tuning |
    | `resources` | CPU `4`, memory `8Gi` | compiling needs memory |

=== "CLI"

    Create `compile-amd64.yaml`:

    ```yaml
    spec:
      target_architecture: amd64
      tag: amd64
      optimization:
        opt_level: 3
      resources:
        cpu: "4"
        mem: 8Gi
    ```

    ```sh
    dhcli run tvm+compile -p tvm-test -n yolo-function -f compile-amd64.yaml
    dhcli list runs -p tvm-test
    ```

When the run is **COMPLETED**, the Model `yolo-function-amd64`, of kind `tvm-so`,
contains `model.so` and `metadata.json`. Its versioned key is in that Run's
`status.outputs.compiled_so`. CORE records it in `function.status.compiled_models`.
To reuse this exact version later, copy the full `store://` key.
If the compile node can execute the target, `metadata.json` contains its synthetic
CPU benchmark. Otherwise `benchmark.skipped` explains why it was not run. These
are compile-node measurements, not timings on an ARM device or over HTTP.

## 5. Serve

Choose a profile for an AMD64 node. If the profile already specifies the
`amd64` target, leave the two model selection fields empty. Otherwise set
`target_architecture` to `amd64`. To use a particular Compile, paste its
`status.outputs.compiled_so` key into `so_model_path`.

=== "Console"

    Select the **serve** tab of the function and click `CREATE`:

    | Field | Value | Why |
    | --- | --- | --- |
    | `profile` | your AMD64 profile | selects the serving node |
    | `target_architecture` | `amd64` if the profile only selects a node | selects a compatible compilation |
    | `resources` | CPU `4`, memory `2Gi` | starting point; one worker uses the same four threads as compilation |

=== "CLI"

    Save the automatic selection settings in `serve.yaml`.

    ```yaml
    spec:
      profile: my-amd64-profile
      target_architecture: amd64
      resources:
        cpu: "4"
        mem: 2Gi
    ```

    ```sh
    dhcli run tvm+serve -p tvm-test -n yolo-function -f serve.yaml
    dhcli services -p tvm-test
    ```

    Replace `my-amd64-profile` with the name configured on your cluster.

In the console, open the Serve Run and check **Spec → so_model_path**. This is the compiled Model version. The `model` field in the preview identifies the source file.

When the service is **RUNNING**, `dhcli services` shows it:

```
NAME          ID                                 FUNCTION        KIND            SERVICE                                                         STATE
cloudy-lynx   7398740f73b14fdd957f10c2e54c8ed2   yolo-function   tvm+serve:run   s-tvmserve-7398740f73b14fdd957f10c2e54c8ed2.dev-platform:8080   RUNNING
```

The model is served with the name of the function, `yolo-function`. The execution profile places the service on the AMD64 node. The next part shows how to [test it](test.md).

## 6. Compile for ARM devices (optional)

The same IR can be compiled for ARM devices, such as a Raspberry Pi. The Job runs on a toolkit-capable AMD64 or ARM64 node, selected through `profile`.
The target architecture chooses the generated code; it does not move the Job to that device. Check the device first:

```sh
uname -m          # kernel: aarch64 or armv7l
getconf LONG_BIT  # userspace bitness; ARM32 also needs ARMv7, hard-float and NEON
```

=== "arm64 (64-bit OS)"

    **Console**: in the **compile** tab click `CREATE` and enter:

    | Field | Value |
    | --- | --- |
    | `target_architecture`{: style="white-space: nowrap" } | `arm64` (or `arm64_pi5` for a Raspberry Pi 5) |
    | `tag` | `arm64` |
    | `optimization.cross_cc` | leave empty: the right compiler is chosen automatically |
    | `optimization.opt_level` | `3` |
    | `resources` | CPU `4`, memory `8Gi` |

    **CLI**: create `compile-arm64.yaml` and start the run:

    ```yaml
    spec:
      target_architecture: arm64
      tag: arm64
      optimization:
        opt_level: 3
      resources:
        cpu: "4"
        mem: 8Gi
    ```

    ```sh
    dhcli run tvm+compile -p tvm-test -n yolo-function -f compile-arm64.yaml
    ```

    Result: the Model `yolo-function-arm64`.

=== "arm32 (ARMv7-compatible 32-bit OS)"

    **Console**: in the **compile** tab click `CREATE` and enter:

    | Field | Value |
    | --- | --- |
    | `target_architecture`{: style="white-space: nowrap" } | `arm32` |
    | `tag` | `arm32` |
    | `optimization.cross_cc` | leave empty: the right compiler is chosen automatically |
    | `optimization.opt_level` | `3` |
    | `resources` | CPU `4`, memory `8Gi` |

    **CLI**: create `compile-arm32.yaml` and start the run:

    ```yaml
    spec:
      target_architecture: arm32
      tag: arm32
      optimization:
        opt_level: 3
      resources:
        cpu: "4"
        mem: 8Gi
    ```

    ```sh
    dhcli run tvm+compile -p tvm-test -n yolo-function -f compile-arm32.yaml
    ```

    Result: the Model `yolo-function-arm32`.

    This model runs with the ARMv7 Go or Rust runtime image on a device with a compatible
    32-bit OS, hard-float ABI and NEON. Serving through CORE on an ARM32 cluster node also
    requires an ARMv7-compatible init image; the default init image is AMD64/ARM64 only.

!!! note "Choose the Compile output to serve"

    Use a profile with the appropriate serving target or specify a concrete `target_architecture` for a placement-only profile. To pin the AMD64 or ARM build explicitly, use its versioned `so_model_path` and select a compatible node.

The ARM64 and ARM32 Models can run on compatible devices, as shown in [Test the model](test.md#run-the-model-on-a-raspberry-pi). They can also be served by the platform on matching cluster nodes, provided the runtime and init images both support the node architecture.

## 7. Compile and serve on a CUDA GPU (optional)

Reuse the YOLO IR from step 3 or follow the independent XiNet example below.
The execution profile chooses the machine. The target describes the CPU
and GPU that will run the library. Look for **Target profile** in Compile
and **Serving target** in Serve. Both fields use `target_architecture` in YAML.

### XiNet on Jetson Orin

The example uses an ONNX model called `xinet` and a TVM Function called
`xinet-orin` in project `tvm-test`. [Upload the model](#1-upload-the-model)
and [create the Function](#2-create-the-function) with those names. Choose
your uploaded Model as `model`, set `format` to `onnx` and leave `ir_model` empty.

We used the `raspberrypi5` profile for Build and `jetson-orin` for the GPU
steps. Replace these **profile names** with the ones available on your
cluster. Keep **`jetson_orin_cuda`** as the target for Orin. It selects an
ARM64 host and NVIDIA `sm_87`. The memory requests below worked for XiNet.
Larger models may need more memory.

The YAML files show the settings for `dhcli run`. In the console, enter
`profile` and `resources` in **Task** and the remaining fields in **Run**.
We include the image tags so you can reproduce the configuration. Leave
`image` blank to use the platform defaults.

**1. Build on a CPU**

Save as `build-xinet.yaml`. Any supported CPU node can perform this step.

```yaml
spec:
  profile: raspberrypi5
  resources:
    cpu: "1"
    mem: 3072Mi
  image: ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0
```

```sh
dhcli run tvm+build -p tvm-test -n xinet-orin -f build-xinet.yaml
```

Wait for `COMPLETED`. The Build Run's `status.outputs.ir_module` now
identifies the IR that Compile will use.

**2. Compile and measure on Orin**

Save as `compile-orin.yaml`. Request one GPU so TVM can time ten inferences
on the device. Leave tuning off for this first measurement.

```yaml
spec:
  profile: jetson-orin
  resources:
    cpu: "2"
    mem: 3072Mi
    gpu: "1"
  image: ghcr.io/scc-digitalhub/tvm-toolkit:0.16.3-tvm0.26.0-cuda13.2.1
  target_architecture: jetson_orin_cuda
  tag: orin
  optimization:
    benchmark_runs: 10
    exec_mode: bytecode
    opt_level: 3
  tuning:
    tuning_mode: "off"
```

```sh
dhcli run tvm+compile -p tvm-test -n xinet-orin -f compile-orin.yaml
```

We supplied the Build output as `ir_model_path` in our first run. The example
omits it to reuse the current IR automatically. To reproduce a particular
Build, set `spec.ir_model_path` to that Build's full `status.outputs.ir_module` key.

Wait for `COMPLETED`. Check the Compile logs for `cuda:0` and benchmark
timings. Copy `status.outputs.compiled_so` if you want to compare it with
the library selected in the next step.

**3. Serve on Orin**

Save as `serve-orin.yaml`. Start with one replica and one worker. Each worker
loads a copy of the model into memory.

```yaml
spec:
  profile: jetson-orin
  resources:
    cpu: "2"
    mem: 3072Mi
    gpu: "1"
  image: ghcr.io/scc-digitalhub/tvm-runtime-go-cuda:0.16.3-tvm0.26.0-cuda13.2.1
  target_architecture: jetson_orin_cuda
  served_name: xinet-orin
  service_type: ClusterIP
  replicas: 1
  workers: 1
```

```sh
dhcli run tvm+serve -p tvm-test -n xinet-orin -f serve-orin.yaml
```

When Serve reaches `RUNNING`, open **Run → Spec → so_model_path**.
For a first deployment it should match the Compile output you just copied.
To serve a specific version, add that key as `spec.so_model_path`.
[Check the service and send a request](test.md#check-xinet-on-jetson-orin).

### Other NVIDIA GPUs

Choose the GPU architecture and the host CPU for your device. For example,
an NVIDIA A40 on an AMD64 host uses the following Compile settings.

```yaml
spec:
  target:
    kind: cuda
    arch: sm_86
    host: {kind: llvm, mtriple: x86_64-linux-gnu}
  optimization: {benchmark_runs: 0}
```

To compile offline, use a CPU node with the
[CUDA toolkit and offline configuration](../../../runtimes/tvm/#compile-without-a-gpu).
With the benchmark disabled and tuning off, Compile generates the library
without measuring it on a GPU.

For Serve, select a compatible GPU profile and request one GPU. If your
installation has a matching target preset, use it for automatic selection.
Otherwise set `so_model_path` to this Compile Run's `status.outputs.compiled_so`.
See the [CUDA guide](../../../runtimes/tvm/#cuda-fp32-optional) for driver
requirements and tuning on a device.
