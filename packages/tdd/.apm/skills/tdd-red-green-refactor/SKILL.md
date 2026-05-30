---
name: tdd-red-green-refactor
description: Use when implementing behavior through a focused test-first red-green-refactor loop.
---

# TDD Red Green Refactor

## When To Use

Use this skill when behavior can be expressed as an automated test before implementation.

## When Not To Use

Do not force a new test harness into a repository that has none without discussing the tradeoff.

## Rules

1. Write the smallest failing test first.
2. Run it and confirm it fails for the expected reason.
3. Implement only enough code to make the test pass.
4. Refactor only after the suite is green.
5. Never claim tests passed unless you ran them.

## Verification

Report the red and green commands and run the relevant broader suite after the focused test passes.

