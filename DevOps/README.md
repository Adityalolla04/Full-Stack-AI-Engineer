# DevOps

DevOps brings software development and operations together so teams can deliver changes reliably, observe how systems behave, and recover when reality differs from a plan. The work spans local development, source control, infrastructure, deployment, traffic management, monitoring, and security. These are related practices, not a single tool or job title.

This track contains 20 concepts in a learning sequence. Each topic README explains the idea, its uses and trade-offs, common failure modes, and a set of practice steps. The adjacent concept-named artifact is a small, offline teaching example in the format most relevant to that subject. Examples use simulated data or local-only configuration: they contain no credentials, do not deploy infrastructure, and do not call cloud services. Read configuration examples before deciding whether to apply them; the Kubernetes and deployment-related files are study material, not instructions to deploy.

## Concept index

1. [Linux and Bash](01-linux-and-bash/README.md) — files, processes, streams, and repeatable command-line work.
2. [Networking Basics](02-networking-basics/README.md) — addresses, DNS, ports, routing, and the path of a request.
3. [Git and GitHub](03-git-and-github/README.md) — local history, collaboration, review, and safe change flow.
4. [Docker](04-docker/README.md) — images, containers, isolation, and reproducible packaging.
5. [Docker Compose](05-docker-compose/README.md) — describing a related set of local containers and their connections.
6. [Kubernetes](06-kubernetes/README.md) — desired state, workloads, services, and reconciliation.
7. [Helm](07-helm/README.md) — packaging and configuring reusable Kubernetes applications.
8. [CI/CD Pipelines](08-ci-cd-pipelines/README.md) — automated checks and controlled delivery stages.
9. [GitHub Actions](09-github-actions/README.md) — workflow automation using a repository-native workflow format.
10. [AWS Cloud](10-aws-cloud/README.md) — cloud regions, availability, managed services, and responsibility boundaries.
11. [Terraform](11-terraform/README.md) — declarative infrastructure plans and state.
12. [Ansible](12-ansible/README.md) — repeatable configuration management and task orchestration.
13. [Nginx Reverse Proxy](13-nginx-reverse-proxy/README.md) — routing HTTP requests to local upstream services.
14. [Load Balancers](14-load-balancers/README.md) — distributing requests and removing unhealthy destinations.
15. [Prometheus](15-prometheus/README.md) — collecting and querying time-series measurements.
16. [Grafana](16-grafana/README.md) — visualizing metrics and communicating system health.
17. [ELK Logging](17-elk-logging/README.md) — collecting, shaping, searching, and retaining event records.
18. [Blue-Green Deploys](18-blue-green-deploys/README.md) — switching traffic between two release environments.
19. [Auto Scaling](19-auto-scaling/README.md) — adjusting capacity in response to measured demand.
20. [Secrets Management](20-secrets-management/README.md) — limiting, distributing, and rotating sensitive values.

## When these practices help

The ideas in this track are useful when a team needs repeatable environments, safe collaboration, dependable releases, clear operational signals, or a plan for handling failures. For example, a small service may use source control and a local container for consistency, automated tests to catch regressions, metrics and logs to diagnose behavior, and a carefully reviewed deployment process to reduce release risk. The right level of automation depends on service impact, team size, operating constraints, and the cost of failure; adopting every tool in the index is not the goal.

## Trade-offs and recurring failure patterns

Automation makes good practices repeatable, but it can also amplify a mistake quickly. More orchestration and configuration can improve consistency while increasing the amount of state and tooling that must be understood. Cloud services and managed platforms can reduce undifferentiated maintenance while introducing provider, policy, and cost dependencies. Monitoring can provide earlier warning but still miss a failure if signals are incomplete or alerts are unactionable.

Common patterns to watch for include deploying an artifact different from the one that passed checks, treating a healthy process as proof of a healthy service, scaling a symptom that is caused by a shared bottleneck, and assuming that a rollback can reverse data changes. Build recovery, least privilege, useful alerts, and clear ownership into the design rather than adding them only after an incident.

## A practical way to study

Follow the sequence the first time through: command-line and network foundations make version control and containers easier to reason about; orchestration and automation then build on those foundations; observability, release strategies, capacity, and secrets complete the operational view. The order is a learning aid, not a requirement that every project adopt all 20 tools.

For each topic, explain the core idea in your own words, identify one situation where it helps and one where it adds needless complexity, then work through the practice steps. Trace how a change moves from source to a running service, identify the signal that would reveal a failure, and describe how you would recover without losing data. Inspect the linked artifact and run only examples that are explicitly safe in your environment. Revisit the concept after a day, a week, and a month, adding a concrete operational failure or trade-off you can now recognize.

## Safety and scope

The files in this track are intentionally small and self-contained. Python examples model behavior in memory; shell examples only inspect local state or print explanations; infrastructure and monitoring examples point only to local or placeholder resources. They are not production templates. Before adapting any real configuration, review its permissions, network exposure, persistence, observability, and rollback plan. Do not put credentials in source control or treat a successful local example as proof that a live system is safe.
