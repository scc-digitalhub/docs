# Define and use Kubernetes Resources

When it come to execution of AI tasks, either batch jobs or model serving, it is important to be able to allocate an appropriate set of resources, such as memory, GPU, disk etc.

For this purpose, the platform relies on Kubernetes functionalities and resource definitions. More specifically, the run configuration may have specific requirements for:

- volumes, created for the run or shared within the project
- HW resources in terms of CPU and memory requests and limits, numbers of GPUs
- Additional secrets and environment variables to be associated with the execution

## How to define resource requirements
In the platform, kubernetes resource requirements may be defined in two ways: 

* by users at run time, by requesting resources to be allocated for a given run,
* by administrators at deployment time, by configuring defaults and limits along with pre-configured templates and profiles


### Request resources at runtime
The platform lets users require additional k8s resource to be allocated to a given function's run, either via Core UI or via SDK. Please note that it is possible to describe only some properties, leaving the rest blank without constraints. All the defaults are managed by the platform in accordance with the underlying Kubernetes deployment.

In the Core UI, resource requirements can be assigned when creating a run:

![Core UI run resource assignment](../images/console/run-configure-resource.png)

To define requirements for single runs, developers need to include in the run specification the resource definition, in accordance with the schema.

For example, to request for a certain amount of compute resources, the spec must contain the detailed definition as follows:

```yaml
resources:
  cpu: "8"
  mem: 32Gi
  gpu: "1"
  disk: 10Gi
```

To configure resources from a Jupyter workspace using the SDK, you can use a run definition like the following:

```python
run = func.run(
    action="job",
    fs_group="8877",
    args=[...],
    resources={"mem": "32Gi", "cpu": "6"},
    volumes=[{
        "volume_type": "persistent_volume_claim",
        "name": "volume-deforestation",
        "mount_path": "/app/files",
        "spec": {
             "size": "350Gi"
        }
    }]
)
```

In order to provide such definitions, users can leverage the SDK or the Core UI to programmatically or interactively define their request.
Please see the [Kubernetes Resources](https://scc-digitalhub.github.io/sdk-docs/runtimes/kubernetes-resources/) section of the documentation for more information.

Without any `resources`, a run gets the platform's default request, `100m` CPU and `256Mi` memory in the default configuration: enough for a small script, not for loading a dataset or a model. Size your runs explicitly.


### Resource templates and profiles

It is possible to rely on a set of preconfigured HW profiles defined during the platform deployment. 
The profile allow for abstracting the platform users from the underlying complexity. Each profile corresponds to a specific resource configuration that defines a combination of requirements. For example, the profile may define a specific type of GPU, memory, and CPUs to be used. In this case it is sufficient to specify the corresponding profile name in the run execution configuration to allocate the corresponding resources.

To list the profiles defined on your platform, open the *Profiles* page from the console's home menu, or read `/.well-known/k8s-profiles` on the core endpoint. A profile can set:

- CPU, memory and GPU requests and limits;
- node selectors, tolerations, affinity, runtime class and priority class, for example to target a GPU type;
- volumes and labels;
- default values for the run spec.

To specify a profile from a Jupyter workspace using the SDK, you can define the run as follows:

```python
train_run = func.run(
    action="job",
    inputs={"input1": value},
    profile="1xa100",  # selected hardware profile
    volumes=[{
        "volume_type": "persistent_volume_claim",
        "name": "train-volume",
        "mount_path": "/local-data",
        "spec": {
            "size": "10Gi"
        }
    }]
)
```

The mechanism of profiles is described in the administration section of the documentation and is managed by the platform admins. Please see [Resource templates](https://scc-digitalhub.github.io/docs/admin/) section of the documentation for more information.

!!! warning "A profile wins over `resources`"
    When a run names a profile, the profile's CPU, memory and GPU requests and limits **replace** those written in `resources`. To get more memory than a profile gives, pick a larger profile instead of adding `resources`.

    Without `profile`, the platform applies its `default` profile when the administrators define one. A profile name that does not exist fails the run with `Template <profile> not found`.

Node selectors, tolerations and affinity cannot be set on a run directly: they come from profiles.

## Available resources

The section lists all the resources available to users for runs. 

### Volumes

Users can ask for volumes to be mounted on the container being launched by the task. Each volume is declared with a `volume_type`, a `name`, a `mount_path` on the container and a `spec`.

The most common case is a disk for the run: declare the volume type as `persistent_volume_claim`, a name (e.g., `my-pvc`), the mount path and the size to reserve. The platform creates the claim for the run and **deletes it together with the run's resources**, when the run completes or fails: despite the name, the volume does not outlive the run. Use it as working disk space, and save anything you need to keep to the project's storage (see [Storing Data](../data-tasks/storing-data.md)).

```yaml
volumes:
        - volume_type: "persistent_volume_claim",
          name: "my-pvc",
          mount_path: "/data",
          spec: 
            size: "10Gi",
            
```

To configure a volume from a Jupyter workspace using the SDK:

```python
run = func.run(
  action="job",
  volumes=[{
    "volume_type": "persistent_volume_claim",
    "name": "my-pvc",
    "mount_path": "/data",
    "spec": {
      "size": "10Gi"
    }
  }]
)
```

The supported volume types are:

| `volume_type` | What the platform does | `spec` keys |
| :--- | :--- | :--- |
| `persistent_volume_claim` | creates a claim for the run (`ReadWriteOnce`), deleted with the run's resources | `size` (default `2Gi`), `storage_class` |
| `ephemeral` | creates a volume removed with the run's pod | `size`, `storageClass` |
| `empty_dir` | mounts an empty folder, removed with the pod | `sizeLimit` (default `128Mi`) |
| `shared_volume` | mounts an existing claim of the project, labelled `dhcore/project=<project>` by the administrators | `claimName` (default: the volume name) |

Every volume also accepts `spec.subPath`, the folder of the volume to mount. Config maps and Kubernetes secrets cannot be mounted as volumes.

Note: the platform can be configured to block the usage of pre-existing volumes for security reasons. A `shared_volume` whose claim does not exist, or belongs to another project, fails the run.

### Hardware Resources

Users can request a specific amount of hardware resources (cpu, memory, gpu) for a given run by declaring them  via the `resources` spec parameter.

Supported resources are:

- **CPU**
- **RAM memory**
- **GPU**
- **Disk**

Each value is a string made of an integer and an optional unit, such as `"500m"`, `"2"` or `"4Gi"`. Fractions are rejected: write `"500m"`, not `"0.5"`.

The values are *requests*: the platform reserves them for the run and derives the limits. The memory limit is the request times a small tolerance (`1.1` by default): a process that goes past it is killed by Kubernetes (`OOMKilled`). If a profile is set, its values replace these.

#### CPU
To request a specific amount of CPU for the run, declare the resource type as `cpu` and specify requested value.

```yaml
resources:
  cpu: "10"
```

To configure CPU resources from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    resources={"cpu": "10"}
)
```



#### RAM memory

To request a specific amount of RAM memory for the run, declare the resource type as `mem` and specify requested value.

```yaml
resources:
  mem: 32Gi
```

To configure RAM memory from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    resources={"mem": "32Gi"}
)
```

#### GPU

To request GPU resources, specify the resource type `gpu` and set the requested value.

```yaml
resources:
  gpu: "1"    
```

To configure GPU resources from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    resources={"gpu": "1"}
)
```

#### Disk

To request disk resources for the run, specify the resource type `disk` and set the requested value.

The disk is not added to the container's root filesystem: the platform creates a temporary volume of that size and mounts it at **`/shared`**. Write large temporary files there; the volume is removed with the run.

```yaml
resources:
  disk: 10Gi
```

To configure disk resources from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    resources={"disk": "10Gi"}
)
```


### Secrets

Users can request a secret injection into the run being launched by passing the name of a [project secret](secrets.md) inside the `secrets` field. Each secret reaches the code as an **environment variable**, named after the secret's key.
Secrets must be stored via the platform: externally defined secrets (for example in k8s) are not accessible to users for security reasons.

```yaml
secrets:
  - my-secret-key
```

To configure secrets from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    secrets=["CDSETOOL_ESA_USER", "CDSETOOL_ESA_PASSWORD"],
    ..
)
```

### Envs

Users can inject environment variables into the container being launched by passing definition of variables as key/value inside the `envs` field. Values must be non-empty strings: quote numbers and booleans (`value: "4"`).

Environment variables are stored in clear text in the run's spec, visible to anyone who can read the run and to the administrators. Never put passwords or tokens in `envs`: use [secrets](#secrets).

The platform already sets its own variables in every run: the endpoints and credentials for core, the S3 storage and the database (for the run's owner), `PROJECT_NAME` and `RUN_ID` in most runtimes. You do not need to pass them.

```yaml
envs:
  - name: ENV1
    value: VALU123123
  - name: ENV2
    value: VALU123123  
```

To configure environment variables from a Jupyter workspace using the SDK:

```python
run = func.run(
    action="job",
    envs=[
      {"name": "HF_HOME", "value": "/local-data/huggingface"},
      {"name": "TRANSFORMERS_CACHE", "value": "/local-data/huggingface"}
    ],
    ...
)
```

### FS group

To properly map volumes mounted for runs, users can specify the group id used for mount operations. This step is required when the USER used to run the process does not match the default.
Define the `fs_group` field by specifying the group id as integer.

```yaml
fs_group: 1000
```

To configure fs_group from a Jupyter workspace using the SDK:

```python
run = func.run(
  action="job",
  fs_group='8877',
)
```


### Run as user

The process run inside the container is owned by the USER defined in the container manifest. For security reasons, the platform does not allow containers to be run as root.
User can ask for a different, specific user id to be used, by defining the `run_as_user` field.
It accepts an integer value.

```yaml
run_as_user: 1000
```

To configure run_as_user from a Jupyter workspace using the SDK:

```python
run = func.run(
  action="job",
  run_as_user=1000
)
```


### Run as group

The process run inside the container is owned by the GROUP defined in the container manifest. For security reasons, the platform does not allow containers to be run as root.
User can ask for a different, specific group id to be used, by defining the `run_as_group` field. 
It accepts an integer value.

```yaml
run_as_group: 1000
```

To configure run_as_group from a Jupyter workspace using the SDK:

```python
run = func.run(
  action="job",
  run_as_group=1000
)
```

