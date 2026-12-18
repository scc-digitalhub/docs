def define_env(env):
    def render_overview_cards(cards):
        card_markdown = "\n\n".join(
            f'- [**{title}**]({link}){{ .card-link }}\n\n'
            f'    ---\n\n    {description}'
            for title, link, description in cards
        )
        return f"""<div class="grid cards entity-overview-cards" markdown>

{card_markdown}

</div>"""

    @env.macro
    def entity_overview_cards(entity):
        """Render standard Create, Manage, and Use cards for an entity."""
        singular, plural = entity, f"{entity}s"
        return render_overview_cards([
            ("Create", "./create.md", f"Create a new {singular}."),
            ("Manage", "./manage.md", f"Read, update, or delete {plural}."),
            ("Use", "./use.md", f"Work with {singular} objects."),
        ])

    @env.macro
    def overview_cards(cards):
        """Render overview cards from title, link, and description entries."""
        return render_overview_cards(cards)

    def render_runtime_list_cards(cards):
        card_markdown = "\n\n".join(
            f'- [**{name}**]({link}){{ .list-card-link }}\n\n    {description}'
            for name, link, description in cards
        )
        return f"""<div class="list-cards" markdown>

{card_markdown}

</div>"""

    @env.macro
    def runtime_prerequisites(
        python_package,
        installation_path="../../../how-to/installation.md",
    ):
        """Render the Python requirement and installation instructions for a runtime."""
        install_section = python_package.removeprefix("digitalhub-runtime-")
        return f"""## Prerequisites

- Python >= 3.10, < 3.15.
- Install `{python_package}` using the [installation instructions]({installation_path}#{install_section})."""

    @env.macro
    def runtime_installation(package, local_description=None, div=None):
        """Render package installation instructions with an optional local extra."""
        anchor = f'<div id="{div}"></div>\n\n' if div else ""
        uv_local = (
            f'\n\n        **Local installation:** {local_description}\n\n'
            f'        ```bash\n        uv pip install "{package}[local]"\n        ```'
            if local_description
            else ""
        )
        pip_local = (
            f'\n\n        **Local installation:** {local_description}\n\n'
            f'        ```bash\n        python -m pip install "{package}[local]"\n        ```'
            if local_description
            else ""
        )
        return f"""{anchor}??? note "{package}"

    === "uv"

        ```bash
        uv pip install {package}
        ```{uv_local}

    === "pip"

        ```bash
        python -m pip install {package}
        ```{pip_local}"""

    @env.macro
    def runtime_actions(actions):
        """Render action cards from name, link, and description entries."""
        return f"""## Actions

{render_runtime_list_cards(actions)}"""

    @env.macro
    def runtime_examples(description):
        """Render the examples card for a runtime."""
        return f"""## Examples

{render_runtime_list_cards([("Examples", "examples.md", description)])}"""

    @env.macro
    def page_navigation(left=None, right=None):
        """Render optional left and right page navigation buttons."""
        links = []
        if left is not None:
            label, link = left
            links.append(f"[{label}]({link}){{ .md-button }}")
        if right is not None:
            label, link = right
            links.append(f"[{label}]({link}){{ .md-button }}")

        if not links:
            return ""

        link_markdown = "\n\n".join(links)
        return f"""<div class="runtime-page-navigation" markdown>

{link_markdown}

</div>"""

    @env.macro
    def kind_cards(kinds):
        """Render cards linking to kind-specific documentation."""
        card_markdown = "\n\n".join(
            f'- [**{name}**]({link}){{ .list-card-link }} - {description} - `{kind}`'
            for name, link, description, kind in kinds
        )
        return f"""<div class="list-cards" markdown>

{card_markdown}

</div>"""

    @env.macro
    def framework_card(title, link, description, use_cases):
        use_case_markdown = "\n".join(f"- {use_case}" for use_case in use_cases)
        return f"""<div class=\"framework-card\" markdown>

<div class=\"framework-details\" markdown>

- ## [{title}]({link}){{ .framework-title-link }}

<div markdown>

**Description**

{description}

</div>

<div markdown>

**Use cases**

{use_case_markdown}

</div>

</div>

</div>"""
