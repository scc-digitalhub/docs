---
render_macros: true
---

# Create a function

Choose the runtime that matches the function you want to create. Its guide covers runtime-specific prerequisites, function parameters, execution, and examples.

## Choose a function kind

{{ kind_cards([
    ("Python", "../../runtimes/python/overview.md", "Create functions with the Python runtime", "python"),
    ("Container", "../../runtimes/container/overview.md", "Run functions packaged in a container image", "container"),
    ("Model serving", "../../runtimes/modelserve/overview.md", "Serve trained models through a model serving runtime", "modelserve"),
    ("DBT", "../../runtimes/dbt/overview.md", "Create a DBT Function and run SQL transformations", "dbt"),
    ("Federated learning", "../../runtimes/flower/overview.md", "Build federated learning functions with Flower", "flower"),
    ("Guardrail", "../../runtimes/guardrail/overview.md", "Define guardrail functions with the Python runtime", "guardrail"),
    ("OpenInference", "../../runtimes/openinference/overview.md", "Use OpenInference with the Python runtime", "openinference"),
    ("TVM", "../../runtimes/tvm/overview.md", "Create TVM models and services with the TVM runtime", "tvm"),
    ("Hydra", "../../runtimes/hydra/overview.md", "Create Hydra Python functions with the Hydra runtime", "hydra"),
]) }}

## New function

Use `new_function()` to create and save a function.

??? example "new_function"

    === "Function documentation"

        <!-- BEGIN GENERATED: sdk-doc-no-examples digitalhub.entities.new_function -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        <a id="digitalhub.entities.new_function"></a>

        Create a new function entity in the backend.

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
        | `**kwargs` | `dict` | Additional entity specification parameters. | `{}` |

        **Returns:**

        | Type | Description |
        | --- | --- |
        | `Function` | Created function entity. |

        <!-- END GENERATED: sdk-doc-no-examples digitalhub.entities.new_function -->

    === "Example"

        <!-- BEGIN GENERATED: sdk-examples digitalhub.entities.new_function -->
        <!-- Do not edit: generated from digitalhub 0.16.1 by scripts/generate_sdk_reference.py -->

        **Examples:**

        Create a Python function:

        ```python
        import digitalhub as dh

        function = dh.new_function(
            project="my-project",
            name="my-function",
            kind="python",
            code_src="function.py",
            handler="function-handler",
        )
        ```

        <!-- END GENERATED: sdk-examples digitalhub.entities.new_function -->

{{ page_navigation(("Entity", "entity.md"), ("Manage", "manage.md")) }}
