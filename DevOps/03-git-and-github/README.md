# Git and GitHub

[Back to DevOps](../README.md) · [Offline shell example](git_and_github.sh)

## In plain language

Git records changes as a local history of snapshots, allowing a developer to compare, branch, merge, and recover work. A branch is a movable name for a line of commits, not a separate copy of the entire project. GitHub hosts Git repositories and adds collaboration features such as pull requests, code review, permissions, issue tracking, and automation.

## How it works and where it helps

Files move through a working tree, an index or staging area, and a commit. Commits have parents, so history forms a graph. Branches let work proceed in parallel; merging combines histories and may require resolving overlapping edits. A remote is a named reference to another repository, but local Git commands do not require one. Review and pull requests add discussion and quality checks before changes are integrated.

This workflow helps teams understand why a change happened and coordinate work without editing the same shared files directly. Git is also useful for personal projects, but frequent small commits and readable messages matter more than a rigid branch naming convention.

## Trade-offs and failure modes

Branches make parallel work easier but long-lived divergence increases merge cost. Force-pushing can discard shared history; committing generated output, credentials, or large binaries can create costly cleanup. A merge conflict means Git needs a human decision, not that it can safely choose either version. A green check does not guarantee a reviewed or correct change. Local inspection is safe, while push, pull, and hosted review require a configured remote and may communicate externally.

## Practice

1. Inspect a local repository's working-tree status and identify staged, unstaged, and untracked changes.
2. Sketch two branches that change different files, then explain how their changes can be integrated.
3. Describe how you would recover a mistaken local edit without overwriting someone else's shared work.
4. Review the adjacent script and identify which operations are read-only and which collaboration commands it deliberately avoids.

## Offline example

The [shell example](git_and_github.sh) inspects local Git metadata when available and prints safe next-step concepts. It never fetches, pushes, changes branches, or contacts a hosted Git service.
