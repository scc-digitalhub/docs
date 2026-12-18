---
render_macros: true
---

# Use an artifact

The common `Artifact` object methods apply across artifact kinds. They let you persist or refresh an entity and handle its files.

## Persist and refresh

These methods interact with the entity in the backend or locally.

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.artifact._base.entity.Artifact.update .sdk-toc-entry }

    Update the entity in the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.artifact._base.entity.Artifact.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.artifact._base.entity.Artifact.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.refresh -->

## File I/O

Use these methods to handle artifact files.

??? example "as_file"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.as_file -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### as_file { #digitalhub.entities.artifact._base.entity.Artifact.as_file .sdk-toc-entry }

    Temporarily download the entity's files.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Generator[str, None, None]` | Context manager yielding the local path of the downloaded files. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.as_file -->

??? example "download"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.download -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### download { #digitalhub.entities.artifact._base.entity.Artifact.download .sdk-toc-entry }

    Download the entity's files to a local destination.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `destination` | `str` | Local destination directory. If omitted, use the project context directory for this entity type. | `None` |
    | `overwrite` | `bool` | Whether to overwrite existing files. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Destination path returned by the store. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.download -->

??? example "upload"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.upload -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### upload { #digitalhub.entities.artifact._base.entity.Artifact.upload .sdk-toc-entry }

    Upload local files to the entity's storage path.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `source` | `SourcesOrListOfSources` | Local file or files to upload. | *required* |
    | `keep_dir_structure` | `bool` | Whether to preserve the source directory structure. | `False` |

    **Raises:**

    | Type | Description |
    | --- | --- |
    | `EntityErrorFileNotFound` | If a source file does not exist. |
    | `EntityError` | If the upload fails for another supported storage or filesystem error. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.upload -->

??? example "files"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.files -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### files { #digitalhub.entities.artifact._base.entity.Artifact.files .sdk-toc-entry }

    Return file objects associated with the entity.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `list[MaterialFile]` | Objects built from the files API or the entity status. |

    <!-- END GENERATED: sdk-member digitalhub.entities.artifact._base.entity.Artifact.files -->

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
