# FAQ

Answers to the questions users ask most often. Each answer links to the page with the details.

## Runs

### My code works in the notebook but fails as a run. Why?

A run does not execute in your workspace: it starts from an empty environment, with only the code and the `requirements` the function declares. Packages you installed in the notebook, files you downloaded, and variables in memory are not there. See [Every run starts from scratch](tasks/run-execution.md#every-run-starts-from-scratch).

### My run finished, but the files it wrote are gone. Where are they?

The local disk of a run, including `/shared` and any volume it requested, is deleted when the run ends. Return or log the results as assets (`project.log_table`, `project.log_artifact`, `project.log_model`...), or write them to the project's storage. See [Storing Data](data-tasks/storing-data.md).

### What is the difference between a function, an action, a task and a run?

A **function** is the definition (code, dependencies, runtime). An **action** is what you do with it: `job`, `serve`, `build`... A **task** pairs the two (`python+job`); the platform creates it for you. A **run** is one execution. See [Actions and tasks](concepts.md#actions-and-tasks).

### What does `local_execution=True` do?

It runs the handler in your notebook's Python process instead of on the cluster, still recording the run in the catalog. It is handy for debugging, but uses your workspace's packages and files, so it can hide problems the remote run will have. See [Local and remote execution](tasks/run-execution.md#local-and-remote-execution).

### My run is stuck in `PENDING`.

The cluster has no node with the CPU, memory or GPU you requested free at the moment, or the image is still being pulled. Read the Kubernetes events on the run page. See [Monitor and Troubleshoot Runs](tasks/observability.md).

### My run was killed with `OOMKilled`.

It used more memory than its limit. Raise `resources.mem`, or choose a larger profile. Without `resources`, a run gets a small default allocation. See [Kubernetes Resources](tasks/kubernetes-resources.md).

### I set both a profile and `resources`, but the run did not get my resources.

When a profile is set, its CPU, memory and GPU values replace those in `resources`. Pick a profile that fits, or set `resources` without a profile. See [Resource templates and profiles](tasks/kubernetes-resources.md#resource-templates-and-profiles).

### Where is the disk space I requested with `disk`?

It is mounted at `/shared`, not added to the root filesystem. It is deleted with the run. See [Disk](tasks/kubernetes-resources.md#disk).

### Is a `persistent_volume_claim` kept between runs?

No. The platform creates it for the run and deletes it with the run's resources. To share data between runs, store it as an asset or in the project's storage; for a volume shared by several runs, ask your administrators for a `shared_volume`. See [Volumes](tasks/kubernetes-resources.md#volumes).

### The logs of my run are empty.

Python buffers its output when it is not writing to a terminal. Add `PYTHONUNBUFFERED=1` to the run's environment variables. See [Logs](tasks/observability.md#logs).

### My run is in `ERROR`. Can I restart it?

No: a run is a record of one execution. Fix the cause, then create a new run. See [A checklist for a failed run](tasks/observability.md#a-checklist-for-a-failed-run).

### Every run takes minutes to start.

Its requirements are installed at each start. Run the `build` action once: later runs start from an image that already contains them. See [Dependencies and images](tasks/run-execution.md#dependencies-and-images).

## Data and the catalog

### Should I use a data item, an artifact, a database table or plain files?

Data you want to version and trace: a **data item** (`table` for tabular data). Other files that matter: an **artifact**. Data that changes all the time: a **database table** registered as a data item. Accessory files: **bare files** in the project's storage. See [Storing Data](data-tasks/storing-data.md).

### I edited a data item in the console, but its content did not change.

Editing changes the metadata only (description, labels). To change the content, log the data again with the same name: it becomes a new version. See [Versions](concepts.md#versions).

### How do I update a dataset without creating a new version every time?

Store it in the database: register a `table` data item with a `sql://` path, then write to it. The data item keeps one version while the content changes. See [Database tables](data-tasks/storing-data.md#database-tables-mutable-data).

### Why can't I use the latest version of my data item?

The latest version is the most recently created one, which may still be `CREATED` or `UPLOADING`, or in `ERROR`. Only `READY` versions are usable. See [States](concepts.md#states).

### What is the `store://...` key, and when do I need it?

It is the unique address of an object in the catalog. Pass keys as **inputs** of runs, so the platform resolves them and records the lineage. Add the `:<id>` part to pin a specific version. See [Keys](concepts.md#keys).

### Where can I see where a dataset or model comes from?

In the **Lineage** tab of the artifact, data item, model or run, in the console. Lineage is recorded when runs receive their inputs as keys and log their outputs. See [Lineage](concepts.md#lineage).

### Does deleting a data item delete its files?

Files uploaded into the project's own folder are deleted with the version. Data registered from an external location (`https://`, another bucket) is never deleted. See [Entities](entities.md#assets).

### Can I move or rename files in the File Browser?

Do not touch the folders of catalog assets (`<entity>/<name>/<id>/`): the catalog would point to missing files. Elsewhere in the project's storage, you are free. See [Browse Files](data-tasks/files.md).

## Access and credentials

### How do I access the S3 storage or the database from my code?

Inside workspaces and runs, the endpoints and credentials are already in the environment: the SDK and standard clients (boto3, any PostgreSQL client) work without setup. From your computer, export them with the CLI (`dhcli config`, `dhcli credentials`). See [CLI commands](cli/commands.md).

### How do I give my code a password or an API token?

Store it as a project [secret](tasks/secrets.md) and list it in the run's `secrets`: the code reads it as an environment variable. Do not put it in `envs`, which are visible in clear text.

### How do I use the platform from my own computer?

Install the [CLI](cli/installation.md), register the platform and log in. The CLI can export configuration and credentials for scripts, and prepare a local environment for the SDK. See [CLI Usage](cli/usage.md).

### How does an external application call the platform's API?

With a [personal access token](tasks/pat.md).

### Can I call my service from outside the platform?

Not directly: service addresses are reachable only from inside the platform (workspaces, other runs, the console). From your computer, use `dhcli port-forward` or `dhcli proxy`. To publish a service, an API gateway is needed. See [Services](tasks/services.md).

## Projects and workspaces

### Who can see my project and its data?

A project is visible to its owner and to the users it is [shared](tasks/projects.md#share) with. Files in its storage are private to the project's members, unless you create a temporary [share link](data-tasks/files.md#file-sharing).

### What is kept when my workspace restarts?

Your home folder, which is on a disk of its own for as long as the workspace exists. Everything outside it, including packages installed in system folders, is reset at each start. The home folder is not visible to runs. See [Workspaces](tasks/workspaces.md).

### How do I run a function every day, or every time new data arrives?

With a [trigger](tasks/triggers.md): a `scheduler` trigger for a schedule, a `lifecycle` trigger to react to an asset reaching a state, such as a new table becoming `READY`.
