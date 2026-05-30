---
name: python-project
description: Use when changing Python application code, packaging, tooling, or project structure.
---

# Python Project

## When To Use

Use this skill for Python implementation and project maintenance.

## When Not To Use

Do not introduce new Python tooling when the repository already has an established equivalent.

## Rules

1. Inspect `pyproject.toml`, lockfiles, and existing commands before editing.
2. Match the supported Python version and local conventions.
3. Keep I/O and side effects at clear boundaries.
4. Add type hints where they improve contracts and maintainability.

## Verification

Run the repository's focused formatter, linter, type checker, and tests as applicable. Report commands actually run.

