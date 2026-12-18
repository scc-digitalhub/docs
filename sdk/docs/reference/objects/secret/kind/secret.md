---
render_macros: true
---

# Secret

The `secret` kind stores a project-level sensitive value through the configured secret provider. Secret values are managed separately from entity metadata.

## Secret spec

| Parameter | Type | Description | Default |
| --- | --- | --- | --- |
| `path` | *str \| None* | Path to the secret. | `None` |
| `provider` | *str \| None* | Secret provider. | `None` |

## Create

### New

??? example "new_secret"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_secret -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_secret"></a>

        Create a new secret entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `secret_value` | `str` | Secret value. This parameter is required. | `None` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Secret` | Created secret entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_secret -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_secret -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create a secret:

        ```python
        import digitalhub as dh

        secret = dh.new_secret(
            project="my-project",
            name="my-secret",
            secret_value="my-secret-value",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_secret -->

## Methods

Secret values and common entity methods are documented in [Use a secret](../use.md).

[Back to secret kind selection](../create.md)
