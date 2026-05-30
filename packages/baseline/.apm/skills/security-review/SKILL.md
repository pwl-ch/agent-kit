---
name: security-review
description: Use when reviewing code that handles external input, secrets, data access, shell execution, or destructive operations.
---

# Security Review

## When To Use

Use this skill for security-sensitive code paths and review requests.

## When Not To Use

Do not claim a full security audit when only a narrow code path was inspected.

## Rules

1. Never log secrets or add hardcoded credentials.
2. Validate untrusted input at the boundary.
3. Use parameterized queries for database access.
4. Avoid unsafe shell construction and command interpolation.
5. Flag destructive migrations, irreversible actions, and data-loss risks.

## Verification

Trace untrusted inputs to their sinks, inspect failure paths, and report residual risks and checks run.

