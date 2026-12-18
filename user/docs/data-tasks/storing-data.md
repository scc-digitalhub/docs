# Storing Data

Every project needs somewhere to keep its data: inputs, intermediate results, features, outputs. The platform offers three ways to persist datasets, each with different guarantees. This page explains how they differ, and how to choose.

The ideas behind it (assets, catalog, versions, lineage) are introduced in [Core Concepts](../concepts.md).

## Three ways to keep data

| | Versioned data items | Database tables | Bare files |
| :--- | :--- | :--- | :--- |
| **Content in** | datalake (S3) | database (PostgreSQL) | datalake (S3) |
| **Registered in the catalog** | yes | yes | no |
| **Versions** | one per write | one, content changes in place | none |
| **Metadata, schema** | yes | yes | file details only |
| **Lineage** | yes | for the object, not the content | no |
| **Usable as run input, trigger target** | yes | yes | no |
| **Typical use** | input data, prepared datasets, splits, features, analysis results | working datasets, application data, embeddings, collections | configurations, parameters, custom logs, accessory files |

## Versioned data items: immutable snapshots

When a dataset can be *materialized*, that is written out as a whole, store it as a **data item** (or an artifact, for files that are not data). The content is written to the project's folder in the datalake, and the catalog records it with its metadata, its schema and the run that produced it.

```python
import digitalhub as dh

project = dh.get_or_create_project("my-project")

# from a DataFrame: written as Parquet
di = project.log_table(name="customers", data=df)

# from a local file (CSV, Parquet, JSON, XLSX, TXT)
di = project.log_table(name="customers", source="customers.csv")

# any other data, or plain files
project.log_dataitem(name="images", source="images/")
project.log_artifact(name="report", source="report.pdf")
```

Each call with the same name creates a **new version**: the previous ones stay, unchanged, under their own `id`. This is what gives you:

- **provenance**: each version records who created it, when, and from which run and inputs;
- **reproducibility**: a run that read version `:9d24...` can be executed again on exactly the same data;
- **point-in-time recovery**: any earlier version can be read back.

Read a version back with:

```python
di = project.get_dataitem("customers")          # latest version
df = di.as_df()                                 # tables only
path = di.download()                            # any kind: local copy of the files
```

!!! warning "Treat stored data as read-only"
    The platform does not lock the content of a data item: its files can be uploaded again in place. Doing so silently breaks the guarantees above, because runs that used the old content now point to different data. To change a dataset, **log a new version**, written again as a whole.

Files of uploaded assets live under `<project>/<entity>/<name>/<id>/` in the datalake. The platform owns these folders and deletes them with their version. Do not add, move or remove files there by hand: use the [File Browser](files.md) only to look at them.

## Database tables: mutable data

Some data changes all the time: operational data, a growing collection, the backing store of an application, a table of embeddings. Rewriting a whole new version at every change would be wasteful. For these, use the **database**: every project can create tables in the platform's PostgreSQL database, which supports relational data, documents, vectors, time-series and geospatial data.

Register the table as a data item of kind `table`, with a `sql://` path, then write to it:

```python
import digitalhub as dh

project = dh.get_or_create_project("my-project")
db = dh.get_credentials_and_config()["DB_DATABASE"]

di = project.register_table(name="measures", source=f"sql://{db}/measures")

di.write_df(df)                          # create or replace the table
di.write_df(df2, if_exists="append")     # add rows: keyword arguments go to pandas
df_all = di.as_df()                      # read the current content
```

The path is `sql://<database>/<schema>/<table>`, or `sql://<database>/<table>` for the `public` schema.

The data item keeps **a single version**: its metadata, owner, audit information and lineage stay consistent, but the content is live and not tracked. A run that read the table yesterday may see different rows today.

When you need a fixed point, for example to train a model on the data as it is now, take a **snapshot** into a versioned data item:

```python
project.log_table(name="measures-snapshot", data=di.as_df())
```

Inside runs and workspaces the database credentials are already in the environment: any PostgreSQL client or library can connect, besides the SDK.

## Bare files

When files are accessories to the process (configuration files, parameters, custom logs, intermediate dumps) they do not need to be in the catalog. Write them directly to the project's folder in the datalake:

- from the console, with the [File Browser](files.md): upload, download, preview, share with a temporary link;
- from code, with any S3 client: inside runs and workspaces the S3 endpoint and credentials are already in the environment;
- from your own computer, by exporting the credentials with the [CLI](../cli/commands.md#credentials) (`dhcli config` and `dhcli credentials`), then using the AWS CLI, boto3 or any S3 tool.

Bare files are part of the project and are deleted with it, but they have **no versions, no metadata and no lineage**, and cannot be passed to runs as inputs or watched by triggers. If a file starts to matter, register it as an artifact or data item.

## Data that stays outside

Data can stay where it is and still be registered in the catalog by pointing to it:

```python
project.register_table(name="traffic-2023", source="https://example.org/open-data/traffic-2023.csv")
project.register_artifact(name="corpus", source="s3://other-bucket/corpus/")
```

This is useful for large datasets and shared sources: you get the catalog's metadata and lineage without copying the content. The platform never deletes external content. It does not control it either: if the source changes, the data item changes with it. Log a copy when you need a reproducible snapshot.

## Where *not* to keep data

These places look like storage, but are not kept:

| Place | What happens to it |
| :--- | :--- |
| The local disk of a run | Deleted when the run ends. |
| `/shared` and volumes requested by a run | Deleted with the run's resources. See [Kubernetes Resources](../tasks/kubernetes-resources.md#volumes). |
| Your workspace's home folder | Kept while the workspace exists, but private to the workspace: runs cannot read it, and other project members cannot see it. |

Anything a run must keep, or share with another run, goes to the catalog or to the project's storage. See [How Runs Execute](../tasks/run-execution.md).

## Choosing

- Data that should be **fixed, traceable and reusable** as input: a versioned **data item** (`table` for tabular data). For files that are not data, an **artifact**. For trained models, a **model** (see [ML Models](../ml-tasks/models.md)).
- Data that **changes continuously**, or is written by an application: a **database table** registered as a data item.
- Large or **external** data you do not want to copy: **register** it by path.
- **Accessory** files nobody needs to trace: **bare files** in the project's storage.
