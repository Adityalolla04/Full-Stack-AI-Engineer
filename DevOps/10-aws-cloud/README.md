# AWS Cloud

[Back to DevOps](../README.md) · [Offline Python example](aws_cloud.py)

## In plain language

AWS provides on-demand computing, storage, networking, databases, identity, and other managed services. A region is a geographic area containing multiple availability zones; zones are designed as separate failure domains. Customers choose among services and are responsible for configuring access, resilience, data handling, and cost within the shared-responsibility model.

## How it works and where it helps

Cloud resources are created within an account and region, subject to identity policies, quotas, and network boundaries. Managed services can reduce operational work, while compute and storage services offer more control at the cost of more responsibility. Designing across zones can reduce some infrastructure failure risks, but an application must still replicate state and handle partial failures.

Cloud services help when elastic capacity, managed operations, geographic reach, or integration with existing AWS systems is valuable. They are not automatically cheaper or more reliable than a simpler local or hosted option. Cloud choices should follow workload needs and governance constraints.

## Trade-offs and failure modes

Overly permissive identity policies and publicly reachable resources create security exposure. Misconfigured regions, quotas, and dependencies can cause outages; unbounded logging or data transfer can create unexpected bills. Availability zones do not protect against every account-level, application-level, or regional failure. Teams also need a data recovery plan, not just redundant compute.

## Practice

1. Sketch a small service across two failure zones and mark where its state is stored.
2. Explain the difference between selecting a managed service and operating the underlying software yourself.
3. List the policy, cost, and data-residency questions to answer before choosing a region.
4. Run the adjacent simulation and change the scenario to remove one zone; observe what it can and cannot conclude.

## Offline example

The [Python simulation](aws_cloud.py) represents generic zones and workload placement with in-memory data. It imports no AWS SDK, reads no credentials, creates no resources, and makes no cloud calls.
