---
description: Python implementation rules for readable, testable project code.
applyTo: "**/*.py"
---

# Python Rules

- Follow the repository's supported Python version and tooling.
- Add type hints at public boundaries and where they clarify non-obvious values.
- Keep modules cohesive, avoid hidden global state, and make side effects explicit.
- Use the configured formatter, linter, and test runner without unrelated rewrites.

