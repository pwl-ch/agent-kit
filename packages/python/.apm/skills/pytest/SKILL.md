---
name: pytest
description: Use when writing, debugging, or reviewing Python tests executed with pytest.
---

# Pytest

## When To Use

Use this skill when the repository uses pytest for Python verification.

## When Not To Use

Do not replace an existing test framework merely to use pytest.

## Rules

1. Keep tests deterministic and focused on observable behavior.
2. Use fixtures for shared setup, but avoid opaque fixture chains.
3. Parametrize meaningful input variants instead of duplicating tests.
4. Assert failure behavior as well as the happy path when it matters.

## Verification

Run the narrowest changed test first, then the relevant suite. Include the exact pytest commands in the report.

