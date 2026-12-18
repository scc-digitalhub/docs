---
render_macros: true
---

# Use a project

The `Project` object is the working context for project state, related entities, and project-level operations.

## Persist and refresh

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.project._base.entity.Project.update .sdk-toc-entry }

    Update entity into backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Project` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.project._base.entity.Project.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.
    If the objects are not embedded, the objects are exported as a YAML file.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.project._base.entity.Project.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Project` | Project object. |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.refresh -->

## Manage related entities

The `Project` object exposes project-bound shortcuts for the entities it contains, so the project name is inferred from the object. See [Entities](../index.md) for the available entity types.

```python
artifact = project.get_artifact("my-artifact")
model = project.log_model(source="models/my-model", name="my-model")
functions = project.list_functions()
```

Entity collections are also available through the `artifacts`, `dataitems`, `models`, `functions`, and `workflows` properties.

## Run project operations

Use these methods to execute workflows, search project entities, and manage access.

??? example "share"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.share -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### share { #digitalhub.entities.project._base.entity.Project.share .sdk-toc-entry }

    Share project.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `user` | `str` | User to share project with. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `None` |  |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.share -->

??? example "unshare"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.unshare -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### unshare { #digitalhub.entities.project._base.entity.Project.unshare .sdk-toc-entry }

    Unshare project.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `user` | `str` | User to unshare project with. | *required* |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `None` |  |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.unshare -->

??? example "search_entity"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.search_entity -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### search_entity { #digitalhub.entities.project._base.entity.Project.search_entity .sdk-toc-entry }

    Search objects from backend.

    ???+ see-also "See also"

        digitalhub.search_entity

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.search_entity -->

??? example "run"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.run -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### run { #digitalhub.entities.project._base.entity.Project.run .sdk-toc-entry }

    Run workflow project.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `workflow` | `str` | Workflow name. | `None` |
    | `**kwargs` | `dict` | Keyword arguments passed to workflow.run(). | `{}` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Run` | Run instance. |

    <!-- END GENERATED: sdk-member digitalhub.entities.project._base.entity.Project.run -->

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
