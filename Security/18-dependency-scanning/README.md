# Dependency Scanning

[Back to Security](../README.md) | [Adjacent local example: dependency_scanning.py](dependency_scanning.py)

## Explanation

Dependency scanning identifies direct and transitive software components so teams can assess known vulnerabilities, maintenance health, and license obligations. A scanner compares an inventory with data sources; it does not prove that a dependency is safe or that every issue is exploitable in a particular application.

## Threat model

A vulnerable, compromised, abandoned, or unexpectedly changed package may introduce code or behavior into a build. Assets include source, build pipelines, deployed services, and users who rely on software integrity.

## Defensive approach

Maintain lockfiles and a software bill of materials, review transitive dependencies, pin reproducible versions, verify integrity where supported, and monitor trusted advisory sources. Triage findings by affected version, reachability, impact, and available fixes; update through review and tests.

## Trade-offs

Automated scans are fast but can produce false positives, duplicate findings, and noisy alerts. Pinning improves reproducibility but does not freeze risk away; updates require compatibility work. Advisory databases and package metadata may lag or disagree.

## Failure modes

Scanning only direct dependencies misses transitive packages, while an old lockfile can describe a build that is no longer deployed. A clean report does not cover private, vendored, or unrecognized components. Automatically upgrading everything without testing can introduce outages or supply-chain changes.

## Safe practice steps

1. Run the local example to see a synthetic missing-pin finding; it does not access a registry or claim a real vulnerability.
2. Generate an inventory for a project you own and check that build artifacts match its lockfile.
3. Prioritize remediation with maintainers, test upgrades, record accepted risk, and protect the process that publishes dependency updates.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
