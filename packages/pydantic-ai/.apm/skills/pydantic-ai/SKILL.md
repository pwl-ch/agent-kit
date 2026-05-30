---
name: pydantic-ai
description: Use when implementing or reviewing typed agents, tools, and structured outputs with PydanticAI.
---

# PydanticAI

## When To Use

Use this skill for PydanticAI agents, tools, prompts, and output models.

## When Not To Use

Do not encode deterministic application logic as agent prompt instructions.

## Rules

1. Keep agents small, focused, and typed.
2. Use Pydantic models for structured outputs and validate model responses.
3. Separate tool implementation from agent behavior.
4. Keep prompts close to agent code or relevant package instructions.
5. Implement deterministic pipelines as ordinary code.

## Verification

Test tool functions independently, exercise structured-output validation, and cover invalid model output handling.

