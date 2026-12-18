---
render_macros: true
---

# Use an MLflow Build Run

After the build completes, retrieve the image produced by the run and use it to deploy the model.

```python
image = build_run.image
```

??? example "image"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.run._base.entity.BuildRunMixin.image -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### image { #digitalhub.entities.run._base.entity.BuildRunMixin.image .sdk-toc-entry }

    Get the image built by the run.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str | None` | The image, or None until the build publishes it. |

    <!-- END GENERATED: sdk-member digitalhub.entities.run._base.entity.BuildRunMixin.image -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
