---
name: release-notes
description: Use when creating release notes from commits, issues, or changelog context and when the output must follow local release format and risk language.
---

# Release Notes

## When to use

- preparing release notes from commit and issue context
- grouping shipped changes by reader-facing impact
- calling out risky or incomplete changes clearly

## When not to use

- writing marketing copy
- drafting a long technical design note
- inferring shipped work from vague discussion alone

## Workflow

1. Gather release context from commits, issues, and changelog notes.
2. Group changes by reader-facing impact rather than internal implementation order.
3. Flag risky, partial, or rollout-sensitive changes clearly.
4. Draft the final output using the release template.

## Constraints

- Do not invent shipped features.
- Do not claim a fix is complete if the source material says rollout is partial.
- Prefer concise user-facing wording over internal jargon.

## Resources

- For context collection: `scripts/collect_release_context.py`
- For wording and grouping rules: `references/style-rules.md`
- For output shape: `assets/release-template.md`
