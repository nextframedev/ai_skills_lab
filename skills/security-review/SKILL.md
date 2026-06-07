---
name: security-review
description: Use when reviewing code or workflow changes for common security risks and when the output should stay structured around severity, uncertainty, and recommended next actions.
---

# Security Review

## When to use

- reviewing a code change for common application security risks
- checking an AI workflow or tool path for obvious trust-boundary issues
- producing a small, structured review with severity and follow-up guidance

## When not to use

- certifying a system as secure
- replacing a full manual security assessment
- inventing exploit proof where the evidence is unclear

## Workflow

1. Identify the change surface and likely trust boundaries.
2. Check for the most relevant risk patterns first.
3. Separate confirmed findings from suspicion or missing evidence.
4. Return a concise review with severity and next actions.

## Constraints

- Do not overclaim certainty.
- Prefer concrete evidence over generic warnings.
- Mark uncertain risks as follow-up questions, not confirmed defects.

## Resources

- For common checks: `references/review-checklist.md`
- For output shape: `assets/finding-template.md`
