---
description: Rules for adding and updating project dependencies deliberately.
applyTo: "**"
---

# Dependency Management

- Inspect the existing manifest and lockfile before changing dependencies.
- Prefer the standard library or dependencies already present when they fit the need.
- Use the repository's package manager and avoid unrelated lockfile churn.
- State why a new dependency is needed and verify the narrowest relevant install or test path.

