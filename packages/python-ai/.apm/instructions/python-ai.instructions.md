---
description: Composition guidance for typed Python AI projects.
applyTo: "**/*.py"
---

# Python AI Rules

- Separate deterministic application logic from model-driven decisions.
- Keep model inputs, outputs, and tool boundaries typed and testable.
- Validate structured outputs and make failure behavior explicit.
- Test deterministic functions independently from model calls.

