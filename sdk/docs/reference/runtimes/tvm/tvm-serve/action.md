---
render_macros: true
---

# TVM Serve

Use the `serve` action to deploy a compiled TVM `model.so` as a service on Kubernetes.

## What the action does

Select a profile with a serving target or set the Run's `target_architecture`. CORE resolves the compiled Model for the current IR and target. To deploy a particular version, pass its key in `so_model_path`. Configure the served name, replicas and workers on the Run.

{{ overview_cards([
    ("Create", "create.md", "Use the TVM Function created for the build action."),
    ("Run", "run.md", "Deploy a compiled model and configure the service."),
    ("Use", "use.md", "Check readiness and inspect the service endpoint."),
]) }}

{{ page_navigation(("Overview", "../overview.md")) }}
