---
render_macros: true
---

# Dataitem

The `dataitem` kind stores a generic dataset in an addressable repository. Use it when you need to manage data without the additional behavior of a specialized kind.

When creating a dataitem with `new_dataitem()`, provide a `path` to its data. For source-based creation, `log_dataitem()` uses `path` as the destination and generates it when omitted. Paths can use the supported [local or remote schemes](../../../configuration/paths.md#scheme-specific-paths).

## Create

### Log

??? example "log_dataitem"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.log_dataitem -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.log_dataitem"></a>

        Create and upload a dataitem entity.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `source` | `SourcesOrListOfSources` | Local dataitem source path or paths. | *required* |
        | `drop_existing` | `bool` | Whether to drop existing entity with the same name. | `False` |
        | `path` | `str` | Destination path. If omitted, it is generated. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `**kwargs` | `dict` | Additional dataitem specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Dataitem` | Created dataitem entity with uploaded files. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.log_dataitem -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.log_dataitem -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Upload a local dataitem:

        ```python
        import digitalhub as dh

        dataitem = dh.log_dataitem(
            project="my-project",
            name="raw-events",
            source="./data/events.jsonl",
            labels=["raw", "events"],
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.log_dataitem -->

### Register

??? example "register_dataitem"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.register_dataitem -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.register_dataitem"></a>

        Register a dataitem entity for an existing source.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `source` | `SourcesOrListOfSources` | Path or URI of the existing dataitem. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `extensions` | `list[dict]` | Entity extensions. | `None` |
        | `**kwargs` | `dict` | Additional dataitem specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Dataitem` | Registered dataitem entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.register_dataitem -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.register_dataitem -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Register a dataitem that already exists in remote storage:

        ```python
        import digitalhub as dh

        dataitem = dh.register_dataitem(
            project="my-project",
            name="registered-events",
            source="s3://my-bucket/data/events.jsonl",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.register_dataitem -->

### New

??? example "new_dataitem"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc digitalhub.entities.new_dataitem -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_dataitem"></a>

        Create a new dataitem entity in the backend.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `name` | `str` | Entity name. | *required* |
        | `kind` | `str` | Entity kind. | *required* |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `path` | `str` | Entity path on the local file system or remote storage. It is also the destination path for uploads. | `None` |
        | `extensions` | `list[dict]` | Entity extensions. | `None` |
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Dataitem` | Created dataitem entity. |

        <!-- END GENERATED: sdk-doc digitalhub.entities.new_dataitem -->

    === "Creation example"

        ```python
        import digitalhub as dh

        dataitem = dh.new_dataitem(
            project="my-project",
            name="raw-events",
            kind="dataitem",
            path="s3://my-bucket/data/events.jsonl",
        )
        ```

## Methods

The generic `dataitem` kind adds no instance methods. See [Use a dataitem](../use.md) for the common methods.

{{ page_navigation(("Create", "../create.md")) }}
