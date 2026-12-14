# Compiled models with TVM: introduction

Start with a trained model. The [TVM runtime](../../../runtimes/tvm/) converts it, compiles it for your device and serves it over Open Inference v2. The main example uses **YOLOv8n**, an object detector exported to ONNX.

![TVM runtime pipeline](../images/tvm/tvm-pipeline.svg)

Choose the path that matches your hardware.

- **First deployment on a CPU.** [Build, compile and serve YOLO](deploy.md) on an AMD64 node. You can also compile the same IR for [ARM devices](deploy.md#6-compile-for-arm-devices-optional).
- **Jetson Orin.** To reproduce the GPU example, start with [XiNet on Jetson Orin](deploy.md#xinet-on-jetson-orin). It uses a CPU for Build and the Orin GPU for Compile measurements and Serve. You can also use your own ONNX model.
- **Another NVIDIA GPU.** See [how to choose a CUDA target](deploy.md#7-compile-and-serve-on-a-cuda-gpu-optional).

The [test page](test.md) shows how to reach a service and send a prediction
request. The image processing example is specific to YOLOv8n. Check your
model's input and output shapes before adapting the client.

## Names used in this scenario

| What | Name |
| --- | --- |
| Project | `tvm-test` |
| Source Model | `yolo` |
| Function | `yolo-function` |
| IR Model | `yolo-function-ir`, kind `tvm-ir` (created by `build`) |
| Compiled Models | `yolo-function-amd64`, `yolo-function-arm64`, `yolo-function-arm32`, kind `tvm-so` (created by `compile`) |

Use your own names if you prefer, and change the commands accordingly.

## Prerequisites

Use the console or the CLI for deployment. If you already have an ONNX file, you can skip the YOLO export.

- **A project** on the platform. To create it from the CLI: `dhcli create project -n tvm-test`.
- **The [CLI](../../../components/cli/)**, version 0.15 or later (it provides `port-forward`), registered on your platform and logged in:

    ```sh
    dhcli register https://core.my-digitalhub-instance.it
    dhcli login
    ```

- **Python 3** with `numpy` and `Pillow`, to test the model.
- **Docker**, only to run the model on your computer or on a device.
- **The ONNX model.** Export YOLOv8n with the Ultralytics package:

    ```sh
    pip install ultralytics
    yolo export model=yolov8n.pt format=onnx imgsz=640 batch=1 dynamic=False nms=False
    ```

    This normally creates `yolov8n.onnx` with input `images` `[1, 3, 640, 640]` and
    output `[1, 84, 8400]`. Check the exported signature: the test client assumes
    this detection layout and does its own non-maximum suppression.
