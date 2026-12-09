---
render_macros: true
---

# Use a KubeAI Speech Run

The service is executed remotely. Call `run.refresh()` and inspect `run.status` to check its progress. When ready, the status includes the service details. Use the service's documented request path and payload when calling `invoke()`.

```python
run.refresh()
run.status

# Set request_path and payload for your deployed model.
response = run.invoke(path=request_path, json=payload)
```

{{ member_doc("invoke", "digitalhub.entities.run._base.entity.ServeRunMixin") }}

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
