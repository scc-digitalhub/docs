---
render_macros: true
---

# Use a secret

The common `Secret` methods let you persist or refresh a secret entity and manage its sensitive value through the configured provider.

## Persist and refresh

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.secret._base.entity.Secret.update .sdk-toc-entry }

    Update the entity in the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.secret._base.entity.Secret.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.secret._base.entity.Secret.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.refresh -->

## Manage secret values

Secret values are separate from the entity metadata.

??? example "set_secret_value"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.set_secret_value -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### set_secret_value { #digitalhub.entities.secret._base.entity.Secret.set_secret_value .sdk-toc-entry }

    Update the secret value with a new one.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `value` | `str` | Value of the secret. | *required* |

    <!-- END GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.set_secret_value -->

??? example "read_secret_value"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.read_secret_value -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### read_secret_value { #digitalhub.entities.secret._base.entity.Secret.read_secret_value .sdk-toc-entry }

    Read the secret value from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Value of the secret. |

    <!-- END GENERATED: sdk-member digitalhub.entities.secret._base.entity.Secret.read_secret_value -->

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
