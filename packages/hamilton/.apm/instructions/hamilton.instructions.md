---
description: Apache Hamilton rules for explicit, testable Python dataflows.
applyTo: "**/*.py"
---

# Apache Hamilton Rules

- Model dataflow nodes as small regular Python functions.
- Treat function names as produced nodes and parameters as dependencies.
- Keep I/O at explicit boundaries and avoid hidden global state.
- Prefer typed inputs and outputs and test node functions directly.

