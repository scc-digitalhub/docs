---
type: cli-reference
title: CLI Environments and Authentication
description: How `dhcli` finds its configuration file, registers and selects core environments, logs in (browser, personal access token, password), renews tokens, prints configuration and credentials, and prepares a workspace with `dhcli init`; read it to set up the CLI or when a command fails to reach or authenticate to core.
tags: [how-to, cli, dhcli, register, login, pat, refresh, config, credentials, init, dhcore.ini]
sources:
  - id: cli-common
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/utils/common.go
    title: dhcli configuration file path and endpoint check
  - id: cli-viper
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/utils/viper.go
    title: dhcli configuration loading
  - id: cli-envupdate
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/utils/envupdate.go
    title: dhcli configuration refresh
  - id: cli-register
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/register/register.go
    title: dhcli register
  - id: cli-use
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/use/use.go
    title: dhcli use
  - id: cli-remove
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/remove/remove.go
    title: dhcli remove
  - id: cli-listenv
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/listenv/listenv.go
    title: dhcli list-env
  - id: cli-login-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/login.go
    title: dhcli login command
  - id: cli-login
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/login/login.go
    title: dhcli login handler
  - id: cli-credentials-check
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/utils/credentials.go
    title: dhcli token renewal
  - id: cli-refresh
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/refresh/refresh.go
    title: dhcli refresh
  - id: cli-entries
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/environment/entries.go
    title: dhcli config and credentials entries
  - id: cli-environment
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/environment/environment.go
    title: dhcli environment loading
  - id: cli-init-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/init.go
    title: dhcli init command
  - id: cli-init
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/init/init.go
    title: dhcli init steps
  - id: cli-init-venv
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/init/venv.go
    title: dhcli init venv step
  - id: cli-init-env
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/init/env.go
    title: dhcli init .env step
  - id: cli-init-agents
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/init/agents.go
    title: dhcli init agent step
  - id: cli-templates
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/templates/templates.go
    title: dhcli agent templates
  - id: cli-init-local
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/init/local.go
    title: dhcli init local configuration step
  - id: cli-sdk-client
    resource: https://github.com/scc-digitalhub/digitalhub-cli-sdk/blob/f9186a6cdab0cfe204b45ed1eedf80bafbd2aa62/sdk/core/client.go
    title: CLI SDK (v0.7.0) core client
  - id: core-auth
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/auth.md
    title: Core authentication
  - id: core-providers
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/providers.md
    title: Core providers (configurations and credentials)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
---

`dhcli` keeps each core it talks to as an **environment**: a section of an INI file with the core's public configuration and, after login, the user's tokens and credentials. For the command form and the global flags see [CLI Overview](overview.md).

# Configuration file

The file is `.dhcore.ini`, found in this order:[^cli-common]

1. the path in `DH_CONFIG`;
2. `.dhcore.ini` in the current directory, when it exists;
3. `.dhcore.ini` in the home directory.

- The `[DEFAULT]` section holds `current_environment`; every other section is an environment.
- An environment holds what core publishes at `/.well-known/configuration` (endpoints, buckets, API level, `dhcore_version`, …), the OpenID configuration as `oauth2_*` keys, and after login the tokens and credentials.[^cli-register]
- Every key can be overridden by an environment variable with the same name in upper case (`DHCORE_ENDPOINT`, `DHCORE_ACCESS_TOKEN`).[^cli-viper]
- Without a file, the CLI uses the environment variables; when `DHCORE_ENDPOINT` is set it reads that core's configuration and writes the file.[^cli-viper]
- The CLI reads the configuration from core again when the stored one is more than one hour old, or when keys it needs are missing.[^cli-envupdate]
- Commands on entities refuse a core whose API level is below 10.[^cli-environment]

# Environments

```bash
dhcli register https://core.example.com            # named by core (dhcore_name)
dhcli register -e prod https://core.example.com    # named prod
dhcli list-env                                     # current and registered environments
dhcli use prod                                     # make prod the current environment
dhcli remove dev                                   # delete the section
dhcli get project my-project -e dev                # one command on another environment
```

- `register` reads `/.well-known/configuration` and `/.well-known/openid-configuration` from the endpoint, writes the section, and makes it the current environment.[^cli-register]
- Registering an existing environment again refreshes its configuration and keeps its stored credentials. With another endpoint it fails unless `-f, --force` is given, and then the stored credentials are removed. `--overwrite` wipes the section before registering.[^cli-register]
- `use` and `remove` fail on a name that is not registered: `environment "<name>" does not exist: see dhcli list-env`.[^cli-use][^cli-remove]

# Login

`dhcli login` gets core tokens for the current environment (or `-e <env>`). The flags come first (`--pat`, then `--username`), then the variables (`DHCORE_PERSONAL_ACCESS_TOKEN` or `DHCORE_PAT`, then `DHCORE_USER` with `DHCORE_PASSWORD`), then the browser.[^cli-login-cmd]

| Method | How | Core grant |
| :--- | :--- | :--- |
| Personal access token | `--pat <token>`, `DHCORE_PERSONAL_ACCESS_TOKEN` or `DHCORE_PAT` | token exchange of the PAT |
| Username and password | `-u, --username <user>` with the password from `--password-stdin`, `DHCORE_PASSWORD` or a terminal prompt; or `DHCORE_USER` with `DHCORE_PASSWORD` | `password`, only on a core with basic authentication |
| Browser | none of the above | authorization code with PKCE |

```bash
export DHCORE_PERSONAL_ACCESS_TOKEN=<token>     # from a masked secret in CI
dhcli login
echo "$PASSWORD" | dhcli login -u admin --password-stdin
```

- The core grants are described in core's authentication design.[^core-auth] A password login fails with `password login is not enabled on this environment` when core does not offer the `password` grant.[^cli-login]
- The browser login prints the URL, waits for Enter, opens the browser and waits up to 180 seconds for it to come back: it needs a person at the terminal.[^cli-login]
- Every login stores in the environment the access token, its expiry, the refresh token when core issues one, and the credentials of the token response. The password is not written to the file.[^cli-login]
- Prefer the environment variables to `--pat` on the command line, which stays in the shell history.

# Tokens

- Before every command on entities, the CLI renews the access token with the refresh token when it expires within five minutes, or when core answers `401` to a check of the token.[^cli-credentials-check]
- `dhcli refresh` renews it explicitly.[^cli-refresh]
- Core's defaults: access tokens last 8 hours, refresh tokens 30 days and are single use, personal access tokens one year.[^core-auth]
- With no refresh token, log in again when the access token expires.

# Configuration and credentials

```bash
dhcli config -o json             # the environment's configuration, without credentials
dhcli credentials -o json        # tokens and credentials, renewed when needed
dhcli credentials -p s3          # only the S3 entries
```

- `config` prints the configuration entries of the environment; `credentials` prints the entries stored by the last login or renewal. The short output is `KEY=value`, one per line.[^cli-entries]
- `-p, --provider` filters the entries: `s3` (S3 and AWS keys), `db`, `oauth2` or `oidc`, or any other prefix such as `dhcore` or `trino`.[^cli-entries]
- The configuration comes from core's public `/.well-known/configuration`, which core also adds to every run, and from its OpenID configuration. The credentials come from core's token response; a run gets the credentials of its owner from core.[^core-providers]
- The output of `credentials` contains live secrets: do not print it in a conversation unless the user asks.

# Workspace: dhcli init

`dhcli init [path]` prepares the current directory. Without step flags it runs every step, in this order; with `--venv`, `--env-file`, `--agent` or `--config` it runs only those.[^cli-init-cmd][^cli-init]

| Step | Flag | What it does |
| :--- | :--- | :--- |
| Python environment | `--venv` | Creates a venv at `path` (default `.venv`) with `python3` 3.9 or later, using `uv` when installed, and installs `digitalhub[full]`, `digitalhub-runtime-python`, `digitalhub-runtime-container` and `digitalhub-runtime-modelserve` in the `major.minor` series of the core's `dhcore_version`; `--pre` allows pre-releases.[^cli-init-venv] |
| `.env` | `--env-file` | Writes the configuration and the credentials, renewed when needed, to `./.env` with owner-only permissions, keys in upper case.[^cli-init-env] |
| Agent files | `--agent` | Installs `AGENTS.md`, `CLAUDE.md` and `.agents/skills/` in the current directory, with knowledge links to `https://raw.githubusercontent.com/scc-digitalhub/docs/<branch>`. The branch comes from the core's `dhcore_version`: the first of its patch version (`0.16.1`) and the lower patches whose `knowledge/llms.txt` exists, otherwise `<major>.<minor>`, without checking.[^cli-init-agents] |
| Local configuration | `--config` | Writes the current environment, alone, to `./.dhcore.ini` with owner-only permissions.[^cli-init-local] |

- `-e <env>` or `--environment <env>` selects the environment.
- `.gitignore` is created or updated for the files written, unless `--skip-gitignore`.[^cli-init]
- **Existing files.** An existing venv is reused after a confirmation on standard input; `--overwrite` skips the question and upgrades the packages in place.[^cli-init-venv] An existing `.env` or `.dhcore.ini` is an error unless `--overwrite` is given: `.env` is then merged (its other variables are kept, exported ones replaced), `.dhcore.ini` replaced.[^cli-init-env][^cli-init-local]
- **Agent templates** come from the `main` branch of the CLI repository, or from the templates built into the CLI when they cannot be fetched; the command prints which. Differing existing files are an error unless `--overwrite` is given; the built-in templates never replace existing files.[^cli-templates][^cli-init-agents]
- A path argument is accepted only with the venv step, and `--pre` only with it.[^cli-init]
- Run it non-interactively with explicit flags, for example `dhcli init --agent` or `dhcli init --venv --overwrite`: a bare `dhcli init` also writes credentials to `.env` and `.dhcore.ini`. Keep both files out of version control.

# Troubleshooting

| Message | Cause and remedy |
| :--- | :--- |
| `no Core endpoint for environment "<env>": run 'dhcli register <endpoint>', or set DHCORE_ENDPOINT` | No environment, or `-e` names one that is not registered (the CLI then falls back to `[DEFAULT]`). Check `dhcli list-env`, then `dhcli use <env>` or `dhcli register`.[^cli-common][^cli-viper] |
| `session expired and no refresh token available – please log in again` | The access token expired and cannot be renewed: `dhcli login`.[^cli-credentials-check] |
| `token refresh failed (<status>) – please log in again` | The refresh token was refused (expired or already used): `dhcli login`.[^cli-credentials-check] |
| `token endpoint answered <status>: <body>` | Core refused the PAT or the password at login: check the token or the credentials.[^cli-login] |
| `authentication failed: invalid username or password` | The stored username and password are wrong.[^cli-credentials-check] |
| `core responded with 401 Unauthorized` | Core refused the token on the call: `dhcli login`. |
| `core: <method> <url>: ... connection refused` or `... no such host` | Wrong endpoint or core unreachable: check `dhcli config` and `dhcli list-env`.[^cli-sdk-client] |
| `API level <n> is not supported: dhcli requires at least 10` | The core is older than this CLI supports.[^cli-environment] |

[^cli-common]: dhcli configuration file path and endpoint check
[^cli-viper]: dhcli configuration loading
[^cli-envupdate]: dhcli configuration refresh
[^cli-register]: dhcli register
[^cli-use]: dhcli use
[^cli-remove]: dhcli remove
[^cli-login-cmd]: dhcli login command
[^cli-login]: dhcli login handler
[^cli-credentials-check]: dhcli token renewal
[^cli-refresh]: dhcli refresh
[^cli-entries]: dhcli config and credentials entries
[^cli-environment]: dhcli environment loading
[^cli-init-cmd]: dhcli init command
[^cli-init]: dhcli init steps
[^cli-init-venv]: dhcli init venv step
[^cli-init-env]: dhcli init .env step
[^cli-init-agents]: dhcli init agent step
[^cli-templates]: dhcli agent templates
[^cli-init-local]: dhcli init local configuration step
[^cli-sdk-client]: CLI SDK (v0.7.0) core client
[^core-auth]: Core authentication
[^core-providers]: Core providers (configurations and credentials)
