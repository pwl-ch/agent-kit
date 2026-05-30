---
name: dependency-management
description: Use when adding, removing, upgrading, or reviewing software dependencies.
---

# Dependency Management

## When To Use

Use this skill for manifest edits, package upgrades, and dependency review.

## When Not To Use

Do not alter dependencies for code that can reasonably use the standard library or an existing package.

## Rules

1. Inspect current dependencies and the repository package manager first.
2. Prefer built-in or already-installed libraries when they are suitable.
3. Explain the rationale for each new dependency.
4. Keep lockfile updates limited to the intended dependency change.
5. Check compatibility and security implications before upgrading.

## Verification

Run the package manager's focused validation command and inspect the lockfile diff for unrelated churn.

