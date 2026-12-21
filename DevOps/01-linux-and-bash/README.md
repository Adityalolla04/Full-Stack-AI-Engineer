# Linux and Bash

[Back to DevOps](../README.md) · [Offline shell example](linux_and_bash.sh)

## In plain language

Linux supplies processes, files, users, permissions, and devices; Bash is one program that lets a person or script work with them. A shell command can read input, write output, return an exit status, and start other processes. Understanding those boundaries makes routine work safer and helps explain why scripts behave differently from interactive commands.

## How it works and where it helps

Paths identify files relative to the current directory or from the filesystem root. Standard input, output, and error let commands be composed with pipes or redirected to files. Permissions and ownership determine who can read, change, or execute a file. Environment variables pass process-specific configuration, while signals request that a process stop or change behavior. These fundamentals help with local development, server diagnosis, automation, and container troubleshooting.

Shell automation is efficient for short sequences of operating-system tasks, especially when the commands already exist on the target machine. It is less suitable for complex data transformations, portable application logic, or workflows that need extensive testing and structured error handling. Bash behavior also differs from other shells and from Windows command environments.

## Trade-offs and failure modes

Pipelines and compact commands can save time but hide which step failed. A script that ignores exit codes may report success after a required operation did nothing. Quoting mistakes can split paths containing spaces or expand wildcard characters unexpectedly. Broad permissions, running as an administrator without need, and redirecting output over important files can turn a small typo into data loss. Interactive shell state can also conceal missing environment setup in automation.

## Practice

1. Trace how the current directory changes the meaning of a relative path, then identify the equivalent absolute path.
2. Compare standard output, standard error, and an exit status for a successful and a deliberately invalid read-only command.
3. Inspect the permissions on a file you own and explain which users may read, modify, or execute it.
4. Read the neighboring example, identify its local-only observations, and extend its printed explanation without adding destructive commands.

## Offline example

The [shell example](linux_and_bash.sh) prints safe process and path observations and demonstrates an exit status without changing files, installing packages, or contacting a network.
