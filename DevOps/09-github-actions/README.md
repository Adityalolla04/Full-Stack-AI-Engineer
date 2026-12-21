# GitHub Actions

[Back to DevOps](../README.md) · [Offline workflow example](github_actions_workflow.yaml)

## In plain language

GitHub Actions automates repository workflows using YAML definitions. A workflow responds to configured events, assigns work to jobs, and runs ordered steps on a runner. Jobs can share outputs or run independently, subject to declared dependencies.

## How it works and where it helps

Triggers decide when a workflow is eligible to run. Jobs define runner requirements, and steps invoke actions or shell commands. Workflow permissions govern access to repository resources; secrets can be exposed only to the jobs that require them. A self-hosted runner executes on infrastructure controlled by its operator, which can be useful for local networks or constrained environments but makes runner security the operator's responsibility.

Actions helps standardize checks, release review, and repository maintenance. It is not simply a script file: workflow triggers, runner trust, permissions, and third-party action versions all affect behavior.

## Trade-offs and failure modes

Unpinned third-party actions can change unexpectedly, and a compromised action can expose tokens available to the job. A self-hosted runner may retain state between jobs or expose local files if not isolated. Broad token permissions and untrusted pull-request inputs are especially risky. YAML indentation or event-filter mistakes can silently prevent a workflow from running as intended.

## Practice

1. Trace the trigger, job, runner, permission boundary, and command in the example.
2. Explain why a self-hosted runner is not automatically safer than a hosted runner.
3. Decide what minimum repository permission a read-only validation job should need.
4. Inspect the file without dispatching it; describe which parts would have to be reviewed before enabling it in a real repository.

## Offline example

The [workflow file](github_actions_workflow.yaml) demonstrates a manually triggered, self-hosted job that prints a status message only. It is static study material; do not dispatch it or install a runner. Reading and parsing the file contacts no service.
