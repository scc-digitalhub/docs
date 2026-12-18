---
render_macros: true
---

# Artifact

The `artifact` kind represents a generic artifact stored as a file in an artifact store. Use it when you need to upload, download, or register files without additional kind-specific behavior.

The destination `path` and original `src_path` are documented with the creation functions. Use a [supported local or remote path](../../../configuration/paths.md#scheme-specific-paths) for the artifact destination.

## Create

### Log

??? example "log_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.log_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.log_artifact"></a>

        Create an artifact entity and upload a local source.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `source` | `SourcesOrListOfSources` | Local artifact source path or paths. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `drop_existing` | `bool` | Whether to remove an existing entity with the same name. | `False` |
        | `path` | `str` | Destination path. If omitted, it is generated. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `src_path` | `str` | Original source path stored in the artifact specification. | `None` |
        | `**kwargs` | `dict` | Additional artifact specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Artifact` | Created artifact entity with uploaded files. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.log_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.log_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Upload a local artifact file:

        ```python
        import digitalhub as dh

        artifact = dh.log_artifact(
            project="my-project",
            name="training-report",
            source="./outputs/training-report.json",
            src_path="outputs/training-report.json",
            labels=["training", "report"],
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.log_artifact -->

### Register

??? example "register_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.register_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.register_artifact"></a>

        Register an artifact entity for an existing source.

        **Parameters:**

        | Name | Type | Description | Default |
        | --- | --- | --- | --- |
        | `project` | `str` | Project name. | *required* |
        | `source` | `SourcesOrListOfSources` | Path or URI of the existing artifact. | *required* |
        | `name` | `str` | Entity name. If omitted, it is inferred from ``source``. | `None` |
        | `uuid` | `str` | Entity identifier. | `None` |
        | `version` | `str` | Entity version. | `None` |
        | `description` | `str` | Human-readable entity description. | `None` |
        | `labels` | `list[str]` | Entity labels. | `None` |
        | `embedded` | `bool` | Whether to embed the entity specification in the project specification. | `False` |
        | `extensions` | `list[dict]` | Entity extensions. | `None` |
        | `src_path` | `str` | Original source path stored in the artifact specification. | `None` |
        | `**kwargs` | `dict` | Additional artifact specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Artifact` | Registered artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.register_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.register_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Register an artifact that already exists in remote storage:

        ```python
        import digitalhub as dh

        artifact = dh.register_artifact(
            project="my-project",
            name="registered-training-report",
            source="s3://my-bucket/reports/training-report.json",
            src_path="outputs/training-report.json",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.register_artifact -->

### New

??? example "new_artifact"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_artifact"></a>

        Create a new artifact entity in the backend.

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
        | `Artifact` | Created artifact entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_artifact -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_artifact -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create an artifact entity that points to an existing path:

        ```python
        import digitalhub as dh

        artifact = dh.new_artifact(
            project="my-project",
            name="my-artifact",
            kind="artifact",
            path="s3://my-bucket/my-artifact",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_artifact -->

## Methods

The `artifact` kind does not add instance methods. See [Use an artifact](../use.md) for the common methods.

{{ page_navigation(("Create", "../create.md")) }}
