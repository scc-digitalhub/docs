# Use the MCP Server

DigitalHub Core includes a [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server. Any MCP-capable AI assistant, such as **Claude Code**, **GitHub Copilot in VS Code**, or **Cursor**, can connect to it and work with your projects directly: discover the available function and run kinds, read their schemas, create functions and runs, follow their state, and read logs, metrics, and lineage.

The MCP server runs inside Core. No local installation is needed: the client connects to the Core endpoint over HTTP with your token, and every call runs with your permissions, exactly as if you were using the REST API.

!!! info "MCP server or agent workspace?"
    The MCP server and the agent workspace created by `dhcli init --agent` (see [Working with Agents](agents.md)) are complementary. The MCP server gives an assistant direct, structured access to the platform with nothing to install. The agent workspace adds local, procedural skills and the CLI, which the MCP server does not replace: for example, **uploading and downloading files** to and from the platform store goes through `dhcli`. See [MCP Server and `dhcli`](#mcp-server-and-dhcli).

---

## How It Works

- **Endpoint**: `https://<your-core-endpoint>/mcp`. The server uses the MCP *streamable HTTP* transport in stateless mode: every request is authenticated and evaluated on its own, and there is no session to keep alive.
- **Self-describing**: the server sends its usage instructions to the client when it connects, and the `describe` tool returns the entities, kinds, spec schemas, actions, and states of *this* deployment. An assistant does not need prior knowledge of the platform: it asks the server.
- **Same rules as the API**: objects are created, validated, and executed exactly as through the REST API and the console. The MCP server adds no permissions of its own.
- **Generic tools**: a small, fixed set of tools (`list`, `get`, `describe`, `create`, `update`, `delete`, `perform`) works on every entity type, instead of one tool per entity or runtime. New runtimes installed on Core show up automatically through `describe`.

---

## Prerequisites and Authentication

The MCP endpoint accepts the same tokens as the API, sent as a bearer token in the `Authorization` header:

- **[Personal Access Token](pat.md) (recommended)**: long-lived and revocable from the console, so it works well in a client configuration file.
- **Core access token**: the short-lived token obtained by logging in (for example with `dhcli login`). It expires, so the client configuration must be updated whenever it does.

Basic authentication is not accepted on `/mcp`. A request without a valid token is refused with `403 Forbidden`.

You can only access projects you own or that are shared with you. To limit a token to a single project, create a PAT restricted to that project (scope `project:<name>`): the MCP server then rejects calls on every other project with a `forbidden` error.

!!! warning "Treat the token as a password"
    The client configuration contains your token, and an assistant using it can create, change, run, and delete objects in every project the token can reach. Prefer a dedicated PAT for each client, restricted to one project when possible, keep configuration files with tokens out of version control, and revoke the PAT when you no longer need it.

---

## Connect a Client

Replace `https://core.digitalhub.example.com` with your Core endpoint and `<your-personal-access-token>` with your token.

### Claude Code

```sh
claude mcp add --transport http digitalhub https://core.digitalhub.example.com/mcp \
  --header "Authorization: Bearer <your-personal-access-token>"
```

Add `--scope project` to save the server in the project's `.mcp.json` instead of your user configuration. Run `/mcp` inside Claude Code to check the connection.

### JSON configuration (Claude Code, Cursor and others)

Many clients read a JSON file with an `mcpServers` object: for example `.mcp.json` in the project for Claude Code, or `~/.cursor/mcp.json` for Cursor.

```json
{
  "mcpServers": {
    "digitalhub": {
      "type": "http",
      "url": "https://core.digitalhub.example.com/mcp",
      "headers": {
        "Authorization": "Bearer <your-personal-access-token>"
      }
    }
  }
}
```

### VS Code (GitHub Copilot)

Create `.vscode/mcp.json` in the workspace. The `inputs` section makes VS Code prompt for the token instead of storing it in the file:

```json
{
  "inputs": [
    {
      "type": "promptString",
      "id": "digitalhub-token",
      "description": "DigitalHub personal access token",
      "password": true
    }
  ],
  "servers": {
    "digitalhub": {
      "type": "http",
      "url": "https://core.digitalhub.example.com/mcp",
      "headers": {
        "Authorization": "Bearer ${input:digitalhub-token}"
      }
    }
  }
}
```

### Check the connection

To check the endpoint and token without a client, send an MCP `initialize` request with `curl`:

```sh
curl -s https://core.digitalhub.example.com/mcp \
  -H "Authorization: Bearer <your-personal-access-token>" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"check","version":"0"}}}'
```

The response contains `serverInfo` with the Core version and the server's `instructions`. A `403` means the token is missing, invalid, or expired.

---

## Tools Reference

| Tool          | Changes data | Purpose                                                                                                                     |
| :------------ | :----------- | :-------------------------------------------------------------------------------------------------------------------------- |
| `describe`    | No           | Entities; for an entity, its kinds, list filters, and views; for an entity and kind, the spec schema, related kinds, actions, and states. |
| `list`        | No           | Objects of an entity in a project, newest first, as summaries or whole objects, with paging.                                |
| `get`         | No           | One whole object, or a read-only *view* of it (logs, metrics, files, relationships, ...).                                   |
| `create`      | Yes          | A new object, or a new version of a versioned object. Creating a run also builds and starts it.                             |
| `update`      | Yes          | Patch the metadata, status, or extensions of an object. The spec never changes.                                             |
| `delete`      | Yes          | Delete one object by id, with what it owns.                                                                                 |
| `perform`     | Yes          | Execute an action on an object, such as stopping a run: the only way to change its state.                                   |
| `docs_search` | No           | Search the platform documentation of this Core version.                                                                     |
| `docs_get`    | No           | Read a documentation page or section.                                                                                       |

Every tool carries the standard MCP annotations (`readOnlyHint`, `destructiveHint`, `idempotentHint`), so clients can ask for confirmation before tools that change data. `delete` and `perform` are marked destructive.

!!! note "Documentation tools"
    `docs_search` and `docs_get` are available only when the Core build includes the platform documentation, which is the default for released versions. The bundled documentation is the [knowledge base](https://github.com/scc-digitalhub/docs/tree/main/knowledge) of the same Core version, so it always matches the deployment.

### `describe`

| Argument | Description                                                    |
| :------- | :------------------------------------------------------------- |
| `entity` | Optional. An entity, such as `function` or `run`. Omit it to list the entities. |
| `kind`   | Optional, requires `entity`. A kind, such as `python`.         |

- `describe()` lists the entities, whether each is versioned, whether it has actions, and how many kinds it has.
- `describe(entity)` lists its kinds, the `filters` accepted by `list`, and the `views` accepted by `get`.
- `describe(entity, kind)` returns the spec JSON schema, `of` (the kinds this one belongs to), `children` (the kinds that belong to it, such as the run kinds of a function kind), the `actions` with the states they start from, and the `states`, each marked `transient` or not.

Assistants are instructed to call `describe` before `create` and `perform`.

### `list`

| Argument   | Description                                                                                         |
| :--------- | :-------------------------------------------------------------------------------------------------- |
| `entity`   | Required. The entity to list.                                                                       |
| `project`  | Required, except for `entity: project`.                                                             |
| `filters`  | Field values by name, as listed by `describe(entity)`, such as `kind`, `name`, `state`, `function`. |
| `versions` | Versioned entities: `latest` (default) or `all`.                                                    |
| `full`     | `true` for whole objects instead of summaries.                                                      |
| `limit`    | Page size: 25 by default (max 100); with `full`, 10 by default (max 20).                            |
| `cursor`   | The `next_cursor` of the previous page, with the same other arguments.                              |

The result has `items`, `total`, and, when there are more items, `next_cursor`. `list(entity=project)` returns every project visible to you; for projects you are not a member of, spec and status are left out.

### `get`

| Argument                 | Description                                                                          |
| :----------------------- | :----------------------------------------------------------------------------------- |
| `entity`                 | Required.                                                                            |
| `project`                | Required, except for `entity: project`.                                              |
| `id` \| `key` \| `name`  | Exactly one: see [Addressing objects](#addressing-objects).                          |
| `view`                   | Optional: a read-only view returned instead of the object.                           |
| `limit`, `cursor`        | `files` view only: page size (50 by default, max 200) and next page.                 |
| `tail`                   | `logs` view: last lines of each log (200 by default, max 2000). `metrics/<name>` view: last points (100 by default, max 1000). |

The views available for each entity are listed by `describe(entity)`:

| View               | Entities                                                        | Returns                                                                  |
| :----------------- | :-------------------------------------------------------------- | :----------------------------------------------------------------------- |
| `relationships`    | Most entities                                                   | Lineage: what the object was produced from and what it produced.         |
| `logs`             | `run`                                                           | The last lines of each log of the run, one per container.                |
| `metrics`          | `run`, `model`                                                  | The names of the logged metrics.                                         |
| `metrics/<name>`   | `run`, `model`                                                  | One metric series, truncated to its last `tail` points.                  |
| `resource_metrics` | `run`, `project`                                                | A summary of the compute resources used.                                 |
| `files`            | `function`, `workflow`, `artifact`, `dataitem`, `model`, `containerimage` | The listing of the files of the object (never their content). |
| `extensions`       | Most entities                                                   | The extensions attached to the object.                                   |

### `create`

| Argument   | Description                                                                                 |
| :--------- | :------------------------------------------------------------------------------------------ |
| `project`  | Required.                                                                                   |
| `entity`   | Required.                                                                                   |
| `kind`     | Required. One of the kinds listed by `describe(entity)`.                                    |
| `name`     | The object name. On versioned entities, an existing name creates a new version.             |
| `spec`     | The spec, following the schema from `describe(entity, kind)`.                               |
| `metadata` | Optional metadata, such as `description` or `labels`.                                       |

You become the owner of the created object. Creating a run also builds and starts it, as the console does; a build failure leaves the run in `ERROR` with the reason in `status.message`. Projects, tasks, and secrets cannot be created through MCP: projects and secrets are managed from the console, the API, or the CLI, and Core creates tasks together with their runs.

### `update`

| Argument     | Description                                                                         |
| :----------- | :---------------------------------------------------------------------------------- |
| `project`, `entity`, `id` | Required.                                                              |
| `metadata`   | A merge patch of the metadata: `null` removes a field.                              |
| `status`     | A merge patch of the status: `null` removes a field.                                |
| `extensions` | The full list of extensions, replacing the current one: `[]` removes them all.      |

The spec cannot be changed: to change it, create a new object, or a new version of a versioned object.

### `delete`

Arguments: `project`, `entity`, and `id`, all required. It deletes exactly one object (one version, for versioned entities) together with what it owns, such as files or runs. Deletion may continue after the call returns: in that case the result is the object in `DELETING` state.

### `perform`

| Argument                  | Description                                                                 |
| :------------------------ | :-------------------------------------------------------------------------- |
| `project`, `entity`, `id` | Required.                                                                   |
| `action`                  | Required. One of the actions listed by `describe(entity, kind)`, such as `STOP`. |
| `input`                   | Optional input, for actions that take one.                                  |

If the action is not allowed in the object's current state, nothing happens and the error lists the actions that are allowed. If the action starts and then fails, the object is returned in `ERROR` state.

### `docs_search` and `docs_get`

- `docs_search(query, type?, limit?)` returns the documentation sections that best match a plain-language query (5 by default, max 20), each with a section `id` and a snippet.
- `docs_get()` lists the pages by type; `docs_get(id)` returns a page (`runtimes/vllmserve`) or a single section (`runtimes/vllmserve#gpu-or-cpu`) as Markdown.

---

## Working with Objects

### Entities

| Entity           | Versioned | Through MCP                                                   |
| :--------------- | :-------- | :------------------------------------------------------------ |
| `project`        | No        | Read only.                                                    |
| `function`       | Yes       | Full access.                                                  |
| `workflow`       | Yes       | Full access.                                                  |
| `run`            | No        | Full access. Created runs are built and started.              |
| `task`           | No        | Read and delete. Core creates tasks with their runs.          |
| `trigger`        | No        | Full access.                                                  |
| `artifact`       | Yes       | Full access. Files are registered by path, not uploaded.      |
| `dataitem`       | Yes       | Full access. Files are registered by path, not uploaded.      |
| `model`          | Yes       | Full access. Files are registered by path, not uploaded.      |
| `containerimage` | Yes       | Full access.                                                  |
| `secret`         | No        | Read only, names and metadata only: secret values are never returned. |

### Addressing objects

An object is addressed by exactly one of:

- **`id`**: the object id, which for versioned entities is one specific version.
- **`key`**: `store://<project>/<entity>/<kind>/<name>:<id>` is that version; without `:<id>` it is the latest version.
- **`name`**: the latest version, for versioned entities only.

The *latest* version is the most recently created one, which is not necessarily `READY`: check `status.state`.

### Running a function

The flow an assistant follows to run a function:

1. `describe(function, <kind>)`: the run kinds of the function kind are listed in `children`, for example `python+job:run` for a `python` function.
2. `describe(run, <run kind>)`: the run spec schema, the task kind in `of`, and the actions and states.
3. `create(entity=run, kind=<run kind>, spec=...)`, with `spec.function` set to `<kind>://<project>/<name>:<id>` (not the `store://` key) and `spec.task` set to the task kind. Core finds or creates the task, builds the run, and starts it.
4. Poll with `get` while the state is transient (`describe` marks the transient states).
5. Inspect the outcome: `get(view=relationships)` for what the run produced, `view=metrics` for logged metrics, and on `ERROR` read `status.message`, then `view=logs`.

Code is passed inline: `spec.source.base64` holds the Base64-encoded source on one line, next to `lang` and `handler`. Secret values are never written in specs: runs reference project secrets by name in `spec.secrets`.

### Errors and limits

When a call is refused, the result is marked `isError` and nothing has been written:

```json
{ "error": "invalid_argument", "message": "entity project is read-only", "retryable": false }
```

`error` is one of `not_found`, `invalid_argument`, `invalid_spec`, `invalid_transition`, `duplicate`, `forbidden`, `busy` (retryable), or `internal` (with a `correlation_id` for administrators). Errors may carry `details`, such as the invalid fields, and a `hint` on how to fix the call.

An object in `ERROR` state is different: something was written and then failed. The assistant should work from that object instead of creating it again.

To keep responses within the context of an assistant, each response is capped at about 64 KB. `list` stops early and returns a `next_cursor`. `get` leaves out the largest status fields and names them in `truncated`; spec and metadata are always returned whole. Logs and metrics are limited by `tail`.

---

## MCP Server and `dhcli`

| Task                                                      | MCP server | `dhcli`  |
| :-------------------------------------------------------- | :--------: | :------: |
| Discover kinds, schemas, actions, and states              | Yes        | No       |
| Create, inspect, and delete functions, runs, and other entities | Yes  | Yes      |
| Register data by path (`s3://`, `https://`, `sql://`)     | Yes        | Yes      |
| Upload or download files                                  | No         | Yes      |
| Create projects and secrets                               | No         | Yes      |
| Follow logs and metrics live                              | No (polling) | Yes    |
| Port-forward or proxy to a service                        | No         | Yes      |

An assistant can use both: the MCP server for discovery and entity management, and `dhcli` for files and local operations. To set up a workspace with the CLI and the DigitalHub agent skills, see [Working with Agents](agents.md).

---

## Example

With the MCP server connected, ask the assistant:

```text
In project 'iris-ml-project', create a python function that trains a
Scikit-Learn RandomForest classifier on the dataitem 'iris', run it as a job,
and tell me the accuracy it logged.
```

The assistant calls `describe` to learn the `python` function and `python+job:run` schemas, creates the function with the code inline, creates the run, polls it until it completes, and reads the metrics with `get(view=metrics)`.
