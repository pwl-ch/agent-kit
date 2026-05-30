---
name: debugging-loop
description: Use when diagnosing a defect, regression, failing test, or unclear runtime error.
---

# Debugging Loop

## When To Use

Use this skill for reproducible failures, regressions, and error-driven investigation.

## When Not To Use

Do not invent a debugging exercise for a straightforward feature with no observed failure.

## Rules

1. Reproduce the issue before changing code.
2. Reduce it to the smallest failing case you can verify.
3. Read the full error and inspect relevant recent changes.
4. Form one hypothesis and make one targeted change at a time.
5. Run focused checks before broad checks.

## Verification

Report the exact reproduction and verification commands. State clearly when a check could not be run.

