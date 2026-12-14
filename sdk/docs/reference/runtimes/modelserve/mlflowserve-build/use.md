---
render_macros: true
---

# Use an MLflow Build Run

After the build completes, retrieve the image produced by the run and use it to deploy the model.

```python
image = build_run.image
```

{{ member_doc("image", "digitalhub.entities.run._base.entity.BuildRunMixin") }}

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
