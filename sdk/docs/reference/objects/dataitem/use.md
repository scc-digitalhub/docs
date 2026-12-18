---
render_macros: true
---

# Use a dataitem

The common `Dataitem` object methods apply across dataitem kinds. They let you persist or refresh an entity and handle its files.

## Persist and refresh

These methods interact with the entity in the backend or locally.

??? example "update"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.update -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### update { #digitalhub.entities.dataitem._base.entity.Dataitem.update .sdk-toc-entry }

    Update the entity in the backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity updated. |

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.update -->

??? example "export"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.export -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### export { #digitalhub.entities.dataitem._base.entity.Dataitem.export .sdk-toc-entry }

    Export object as a YAML file in the context folder.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `str` | Exported filepath. |

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.export -->

??? example "refresh"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.refresh -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### refresh { #digitalhub.entities.dataitem._base.entity.Dataitem.refresh .sdk-toc-entry }

    Refresh object from backend.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity` | Entity refreshed. |

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.refresh -->

## File I/O

Use these methods to handle dataitem files.

??? example "as_file"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.as_file -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### as_file { #digitalhub.entities.dataitem._base.entity.Dataitem.as_file .sdk-toc-entry }

    Temporarily download the entity's files.

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `Generator[str, None, None]` | Context manager yielding the local path of the downloaded files. |

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.as_file -->

??? example "download"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.download -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### download { #digitalhub.entities.dataitem._base.entity.Dataitem.download .sdk-toc-entry }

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

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.download -->

??? example "upload"

    <!-- BEGIN GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.upload -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### upload { #digitalhub.entities.dataitem._base.entity.Dataitem.upload .sdk-toc-entry }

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

    <!-- END GENERATED: sdk-member digitalhub.entities.dataitem._base.entity.Dataitem.upload -->

## Kind-specific methods

The `table` and `croissant` kinds add methods for working with their data. See the [dataitem kind references](./create.md#choose-a-dataitem-kind).

{{ page_navigation(("Manage", "manage.md"), ("Entity", "entity.md")) }}
