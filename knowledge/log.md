# Knowledge base update log

## 2026-12-22

* **Update**: [CLI Files and Services](cli/storage-and-services.md) documents `port-forward --tcp`, raw TCP forwarding through the proxy's tunnels, and SSH through `--tcp --stdio` as `ProxyCommand`, available from `dhcli` 0.16.2 (sources pinned to the CLI tag `0.16.2-beta3`).

## 2026-12-18

* **Update**: The knowledge base became a bundle in the Open Knowledge Format (OKF v0.2). Every page carries `type`, `title` and `description`; every `index.md` is a generated listing.
* **Creation**: The content of the folder index pages moved into [Entities Overview](entities/overview.md), [Choosing a Runtime](runtimes/choosing-a-runtime.md), [Platform Architecture](management/architecture.md), [CLI Overview](cli/overview.md) and [Python SDK Overview](sdk/overview.md).
* **Update**: Every page aligned with core 0.16.1 (commit `844b663`) and, for the CLI pages, the CLI source (commit `742d11c`): pages outside the [CLI reference](cli/index.md) name core operations instead of client commands, and each page lists its sources.
* **Deprecation**: [KubeAI Serve Runtime](runtimes/kubeai.md) and [HuggingFace Serve Runtime](runtimes/huggingfaceserve.md), both scheduled for removal and replaced by the [vLLM Serve Runtime](runtimes/vllmserve.md); [KFP Runtime](runtimes/kfp.md), replaced by the [Hera Runtime](runtimes/hera.md); [Python SDK Fallback for CLI Gaps](sdk/sdk-fallback.md), whose operations are on the entity pages.
