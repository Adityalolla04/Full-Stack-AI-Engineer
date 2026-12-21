# Ansible

[Back to DevOps](../README.md) · [Offline Ansible playbook](ansible_local.yaml)

## In plain language

Ansible automates configuration and operational tasks by running named tasks against inventory hosts. A playbook describes which hosts are targeted, what tasks are performed, and in what order. Modules provide structured operations so the intent is clearer than an opaque sequence of shell commands.

## How it works and where it helps

Inventory groups hosts, plays select a target group, and tasks invoke modules. Many modules are designed to be idempotent: running them again should leave an already-correct system unchanged. Variables allow reusable intent with environment-specific values. Ansible can configure a single local machine or coordinate work across many remote systems.

It is a good fit for repeatable configuration, installation, and routine operations. It is not a substitute for a full infrastructure lifecycle plan, and tasks that modify systems still need review, access control, and rollback thinking.

## Trade-offs and failure modes

A play aimed at the wrong inventory can affect unintended machines. Non-idempotent shell commands may repeat destructive effects on each run. Missing privilege controls, overly broad host patterns, and unclear variable precedence make outcomes difficult to predict. A play can partially succeed, leaving hosts in different states; handlers and failure strategies must reflect the service's recovery needs.

## Practice

1. Explain the relationship between inventory, play, host selection, and task.
2. Identify why the neighboring playbook is restricted to localhost and contains no changing task.
3. Describe how you would test a configuration change before applying it to a fleet.
4. Propose a condition that would cause an automation run to stop safely rather than continue.

## Offline example

The [playbook](ansible_local.yaml) runs only against the implicit localhost and uses read-only debug and assertion tasks. It does not connect to remote hosts, install packages, or change files.
