#!/usr/bin/env bash
set -eu

if command -v git >/dev/null 2>&1 && git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
    printf 'Local repository: '
    git rev-parse --show-toplevel
    printf '\nRead-only working-tree status:\n'
    git status --short --branch
else
    printf 'This directory is not inside a Git working tree, or Git is unavailable.\n'
fi

printf '\nA local commit records history; a remote push is a separate network operation.\n'
printf 'This example intentionally does not fetch, pull, push, or change repository state.\n'
