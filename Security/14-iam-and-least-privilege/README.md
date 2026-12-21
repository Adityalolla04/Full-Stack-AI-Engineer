# IAM and Least Privilege

[Back to Security](../README.md) | [Adjacent local example: iam_and_least_privilege.py](iam_and_least_privilege.py)

## Explanation

Identity and Access Management defines who or what can perform which action on which resource. Least privilege grants only the permissions required for the current task and duration. Authorization should be enforced where the resource is accessed, not inferred from a user interface or a role label alone.

## Threat model

A legitimate or compromised identity may attempt an action outside its intended authority. Assets include tenant data, administrative operations, production systems, and the ability to delegate or create further access.

## Defensive approach

Model permissions explicitly, deny by default, check the subject, action, resource, and ownership context on each operation, and separate duties for especially sensitive changes. Prefer short-lived workload identities and review grants periodically. The adjacent example uses a tiny local role-to-action matrix with unknown roles denied.

## Trade-offs

Fine-grained permissions improve containment but can be difficult to reason about and maintain. Broad roles are simpler but accumulate excess access. Emergency access and human workflows need a controlled break-glass path rather than permanent administrator grants.

## Failure modes

Checking permissions only in the UI, trusting caller-supplied role names, or forgetting resource ownership checks can expose data. Wildcard grants and stale identities expand blast radius. A policy can be correct in isolation but bypassed by another service or background job.

## Safe practice steps

1. Run the role checks and add a local test for each allow and deny decision.
2. For an owned application, build a subject-action-resource matrix and include tenant boundaries and service identities.
3. Review high-impact permissions with an owner and remove unneeded grants rather than expanding access to make tests pass.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
