---
type: cli-reference
title: CLI Files and Services
description: How `dhcli` uploads files into artifacts, dataitems and models (the `upload` action and the `UPLOADING` state), downloads them, lists the services of serving runs, and reaches a service from the local machine with `port-forward` or `proxy`.
tags: [how-to, cli, dhcli, upload, download, files, services, port-forward, proxy]
sources:
  - id: cli-upload-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/upload/upload.go
    title: dhcli upload command
  - id: cli-upload
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/upload/upload.go
    title: dhcli upload handler
  - id: cli-artifact-upload
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/entities/artifact/upload.go
    title: dhcli artifact upload
  - id: cli-download-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/download/download.go
    title: dhcli download command
  - id: cli-download
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/download/download.go
    title: dhcli download handler
  - id: cli-sdk-files
    resource: https://github.com/scc-digitalhub/digitalhub-cli-sdk/blob/f9186a6cdab0cfe204b45ed1eedf80bafbd2aa62/sdk/services/files/files.go
    title: CLI SDK (v0.7.0) file paths
  - id: cli-services-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/services.go
    title: dhcli services command
  - id: cli-services
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/entities/run/services.go
    title: dhcli services handler
  - id: cli-serve
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/entities/run/serve.go
    title: dhcli serving run selection
  - id: cli-portforward-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/portforward/portforward.go
    title: dhcli port-forward command
  - id: cli-portforward
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/portforward/portforward.go
    title: dhcli port-forward handler
  - id: cli-proxy-cmd
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/pkg/cmd/proxy/proxy.go
    title: dhcli proxy command
  - id: cli-proxy
    resource: https://github.com/scc-digitalhub/digitalhub-cli/blob/742d11c69ecb9a45ce0628f1001609310bd1d0c6/handlers/proxy/proxy.go
    title: dhcli proxy handler
  - id: core-design
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/docs/core-design.md
    title: Core design (Files and ownership)
  - id: core-artifact-spec
    resource: https://github.com/scc-digitalhub/digitalhub-core/blob/844b663c4c558bd6224a4ece606a64371604f17c/entities/entity-artifact/src/main/java/it/smartcommunitylabdhub/artifacts/specs/ArtifactBaseSpec.java
    title: Core artifact base spec (path optional)
generated: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
verified: { by: claude-code/claude-opus-5-5, at: 2026-12-18T13:31:58Z }
---

Files of artifacts, dataitems and models live in the project's store, at the object's `spec.path`; core assigns that path when files are uploaded ([Artifact Entity](../entities/artifact.md), [Dataitem Entity](../entities/dataitem.md), [Model Entity](../entities/model.md)).[^core-design] `dhcli` transfers the files itself, with the S3 credentials of the environment ([CLI Environments and Authentication](auth-and-env.md)).

# Upload

```bash
dhcli upload artifact -p my-project -n raw-sales -f ./data/sales.csv     # a new artifact, or a new version
dhcli upload dataitem -p my-project -n sales -k table -f ./sales.parquet
dhcli upload model -p my-project <model-id> -f ./checkpoint/             # into an existing model
dhcli upload artifact -p my-project <artifact-id> -f ./more/ --add       # add files to a READY artifact
```

`dhcli upload artifact`, `dhcli upload dataitem` and `dhcli upload model` take `-f` (a local file or folder, required) and either an id or `-n <name>`.[^cli-upload-cmd] Step by step:[^cli-upload]

1. With `-n`, the CLI creates the object with that name and the kind of `-k` (default `artifact`, `dataitem` or `model`), and no path: a new object, or a new version of that name. With an id, it gets the object.
2. If the object is not `UPLOADING` yet, the CLI performs the `upload` action: core moves the object to `UPLOADING` and assigns `spec.path`, the object's own folder in the project store, or validates the path it has.[^core-design]
3. The CLI writes the files to `spec.path`. Only `s3://` paths can be uploaded to; a folder needs a folder path (ending with `/`).
4. The CLI sets the object `READY` with the list of files in `status.files` (up to 100 files), or `ERROR` with the cause in `status.message` when the transfer fails or is interrupted.

- A `READY` object takes files only with `--add`, into its folder; files that exist there are an error unless `--overwrite` is also given.[^cli-upload]
- For a kind whose spec needs more than a path, create the object from a file first (`dhcli create model -f model.yaml`, [CLI Object Operations](crud-and-yaml-anatomy.md)), then upload into its id. `spec.path` may be left out at create.[^core-artifact-spec][^core-design]
- When the environment variable `RUN_ID` names a run, an object created by `upload` records that run as its producer (`produced_by`).[^cli-artifact-upload]
- The short output is `<entity> <name> (<id>): uploaded <n> files to <path>, state READY`. Progress is shown on a terminal; `-v` keeps a line per file.[^cli-upload-cmd]
- Data that is already in a store is registered by path, without uploading: `dhcli create dataitem --path <path> --ready` ([CLI Object Operations](crud-and-yaml-anatomy.md)). Without `--ready` the object stays `CREATED`.

# Download

```bash
dhcli download artifact -p my-project -n raw-sales -d ./downloads
dhcli download model -p my-project <model-id>
```

- By id, or the latest version with `-n`. The CLI reads `spec.path`, which must be an `s3://`, `http://` or `https://` path.[^cli-download][^cli-sdk-files]
- `-d, --destination` is the local file or folder; by default a file lands in the current directory and a folder in a folder named as the last part of the path. Existing local files are an error unless `--overwrite`.[^cli-download-cmd][^cli-download]
- The output lists the local paths written.

# Services

Serving runs expose a service, whose address is in the run's `status.service` ([Run Entity](../entities/run.md), [Kubernetes Resources](../management/kubernetes-resources.md)).

```bash
dhcli services -p my-project                       # RUNNING serve runs, with their URL
dhcli services -p my-project -k vllmserve-text+serve:run -o json
```

`services` lists the runs whose action is `serve`, in state `RUNNING` unless `-s` gives another state, filtered by `-n` and `-k`; the short output shows name, id, function, kind, service URL (`status.service.url`), last update and state.[^cli-services-cmd][^cli-services]

# Reaching a service

Services are inside the cluster. `port-forward` and `proxy` reach them through the proxy configured for the environment, with the user's token; without one they fail with `the environment has no proxy configured`.[^cli-portforward][^cli-proxy] Both select the run in one of three ways, and print the run they picked:[^cli-serve]

- a run id;
- `-n <name>`: the latest `RUNNING` serve run with that name;
- `-f, --function <name>`: the latest `RUNNING` serve run of that function, any version.

## port-forward

```bash
dhcli port-forward -p my-project -f my-service -l 8000 &
curl http://localhost:8000/<path on the service>
```

- Listens on `127.0.0.1` at `-l, --local-port` (default: a free port) and prints `Port-forward listening on <address>`. `--address` listens elsewhere: then other hosts can use the service with your credentials.[^cli-portforward-cmd][^cli-portforward]
- Every request goes to the run's service at `status.service.url`, through the proxy, with the access token, renewed as it expires. The local root is the service root: no port of the service needs to be given.[^cli-portforward-cmd][^cli-portforward]
- It runs until interrupted (Ctrl+C): start it in the background.

## proxy

```bash
dhcli proxy -p my-project -f my-gradio-app
```

- Opens the browser on the service: the CLI serves once, on loopback, a page that authenticates the browser to the proxy, and the browser then talks to the service directly. No traffic goes through the CLI, so WebSockets, server-sent events and cookies work.[^cli-proxy-cmd]
- It needs a browser on the machine: use `port-forward` for programs.

[^cli-upload-cmd]: dhcli upload command
[^cli-upload]: dhcli upload handler
[^cli-artifact-upload]: dhcli artifact upload
[^cli-download-cmd]: dhcli download command
[^cli-download]: dhcli download handler
[^cli-sdk-files]: CLI SDK (v0.7.0) file paths
[^cli-services-cmd]: dhcli services command
[^cli-services]: dhcli services handler
[^cli-serve]: dhcli serving run selection
[^cli-portforward-cmd]: dhcli port-forward command
[^cli-portforward]: dhcli port-forward handler
[^cli-proxy-cmd]: dhcli proxy command
[^cli-proxy]: dhcli proxy handler
[^core-design]: Core design (Files and ownership)
[^core-artifact-spec]: Core artifact base spec (path optional)
