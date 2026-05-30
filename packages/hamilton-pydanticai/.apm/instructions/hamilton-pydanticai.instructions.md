---
description: Composition guidance for Apache Hamilton pipelines that call focused PydanticAI agents.
applyTo: "**/*.py"
---

# Hamilton And PydanticAI Rules

- Use Hamilton nodes for deterministic dataflow and explicit dependencies.
- Keep PydanticAI calls behind small typed boundaries.
- Validate agent outputs before downstream nodes consume them.
- Test deterministic nodes without requiring model calls.

