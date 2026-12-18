---
render_macros: true
---

# Use a trigger

The common `Trigger` methods let you persist or refresh a trigger entity and stop its execution.

## Persist and refresh

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.trigger._base.entity.Trigger.update .sdk-toc-entry }

    Update the entity in the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.trigger._base.entity.Trigger.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.trigger._base.entity.Trigger.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.refresh -->

## Control a trigger

??? example "stop"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.stop -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### stop { #digitalhub.entities.trigger._base.entity.Trigger.stop .sdk-toc-entry }

    Stop trigger.

    <!-- END GENERATED: sdk-member digitalhub.entities.trigger._base.entity.Trigger.stop -->

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
