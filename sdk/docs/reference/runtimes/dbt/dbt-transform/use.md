---
render_macros: true
---

# Use a DBT Run

Once `function.run()` returns, use the Run object to access an individual output or the complete set of outputs.

??? example "output"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.output -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### output { #digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.output .sdk-toc-entry }

    Get a run output by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `output_name` | `str` | Name of the output. | *required* |
    | `as_key` | `bool` | If True, return the key of the output. | `False` |
    | `as_dict` | `bool` | If True, return the output as a dictionary. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `ContextEntity | dict | str | None` | Output entity, its dictionary or its key; None if the run has no output with that name. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.output -->
??? example "outputs"

    <!-- BEGIN GENERATED: sdk-member digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.outputs -->
    <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

    ###### outputs { #digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.outputs .sdk-toc-entry }

    Get the run outputs, by name.

    **Parameters:**

    | Name | Type | Description | Default |
    | --- | --- | --- | --- |
    | `as_key` | `bool` | If True, return the keys of the outputs. | `False` |
    | `as_dict` | `bool` | If True, return outputs as dictionaries. | `False` |

    **Returns:**

    | Type | Description |
    | --- | --- |
    | `dict` | Output entities, their dictionaries or their keys. |

    <!-- END GENERATED: sdk-member digitalhub_runtime_dbt.entities.run.transform.entity.RunDbtRun.outputs -->

{{ page_navigation(("Run", "run.md"), ("Action", "action.md")) }}
