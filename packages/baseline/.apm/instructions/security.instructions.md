---
description: Baseline safeguards for secrets, input handling, and destructive changes.
applyTo: "**"
---

# Security Rules

- Never hardcode or log secrets, tokens, credentials, or private user data.
- Validate external input at trust boundaries and use parameterized database queries.
- Avoid interpolating untrusted values into shell commands.
- Call out destructive migrations, irreversible operations, and data-loss risks before execution.

