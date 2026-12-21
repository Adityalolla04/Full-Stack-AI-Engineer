# CI/CD Pipelines

[Back to DevOps](../README.md) · [Offline Python example](ci_cd_pipelines.py)

## In plain language

Continuous integration (CI) regularly combines changes and runs automated checks so defects are found early. Continuous delivery (CD) keeps a verified change ready for release; continuous deployment goes further and automatically releases qualifying changes to users. These terms describe practices and outcomes, not a requirement to use a particular service.

## How it works and where it helps

A pipeline models stages such as checkout, validation, tests, packaging, security review, and release approval. A later stage should depend on explicit success from the earlier stages. A build artifact should be identifiable and promoted between environments rather than rebuilt from different inputs at every step. Good feedback tells a contributor what failed and how to reproduce it.

Automation is valuable when checks are repeatable and provide useful signal. It can reduce manual handoffs and make release history auditable. A pipeline cannot compensate for weak tests, unclear ownership, or a release process that has no rollback plan.

## Trade-offs and failure modes

Slow pipelines delay feedback; flaky tests make teams ignore failures. Secret values can leak through logs or build output if access and redaction are careless. A pipeline that tests one artifact but deploys another gives false confidence. Overly broad permissions allow a compromised job to affect unrelated systems. Manual approvals add control but can become bottlenecks when their purpose is unclear.

## Practice

1. Arrange validation, tests, packaging, and release review into a sequence with explicit gates.
2. Decide which checks should run on every change and which are appropriate for a release candidate.
3. Simulate a failed test in the neighboring program and explain which later stages should be blocked.
4. Identify one measure for pipeline usefulness besides total execution time.

## Offline example

The [Python simulation](ci_cd_pipelines.py) runs named stages against in-memory results and demonstrates a failed quality gate. It writes no build artifact, requires no service, and has no deployment step.
