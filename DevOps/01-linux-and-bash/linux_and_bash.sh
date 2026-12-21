#!/usr/bin/env bash
set -eu

printf 'Current directory: %s\n' "$PWD"
printf 'Script process ID: %s\n' "$$"
printf 'Shell: %s\n' "${BASH_VERSION:-not Bash}"

if test -d .; then
    printf 'Directory check succeeded (exit status 0).\n'
fi

printf 'A command can report success or failure separately from its printed output.\n'
