# Platform

* [Platform Architecture](architecture.md) - The parts of the DigitalHub platform (core, its clients, Kubernetes frameworks, storage providers) and how the objects of the core model relate; read it first to place any other page.
* [Governance and Security](governance-and-security.md) - The rules core enforces on names, secrets, credentials, access to projects and workloads; read it before naming objects, handling credentials or sharing a project.
* [Keys, Versions and Lifecycle](keys-and-lifecycle.md) - How core addresses objects (store keys, function and workflow references, source URIs), how versions work, which states and actions objects have, and the console routes of an object; read it before writing references or changing states.
* [Kubernetes Resources](kubernetes-resources.md) - The Kubernetes fields of task and run specs (resources, profile, volumes, envs, secrets, security context, replicas and service exposure) as core applies them; read it when sizing a run, mounting storage or exposing a service.
* [Troubleshooting](troubleshooting.md) - Runbook for runs in ERROR and operations core rejects, from a run's status, logs per container, metrics and relationships to the causes core reports for rejected specs, failed builds and failed pods.
