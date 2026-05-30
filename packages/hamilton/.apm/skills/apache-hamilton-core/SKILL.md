---
name: apache-hamilton-core
description: Use when designing, implementing, or reviewing Apache Hamilton DAG nodes and dataflow modules.
---

# Apache Hamilton Core

## When To Use

Use this skill for Apache Hamilton dataflow code and DAG design.

## When Not To Use

Do not turn ordinary procedural code into a DAG unless the dataflow benefits from explicit dependency modeling.

## Rules

1. Model nodes as regular Python functions.
2. Use each function name as its produced node and parameters as dependencies.
3. Prefer explicit typed inputs and outputs.
4. Keep nodes small, testable, and free of hidden global state.
5. Keep I/O at clear boundaries.
6. Split giant god nodes into meaningful transformations.

## Verification

Test node functions directly, validate representative DAG execution, and report the commands run.

