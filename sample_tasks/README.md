# Sample Tasks

The files in this folder are example requests for the skills in
`ai_skills_lab`.

They are not part of the runtime behavior of a skill. They are lightweight
fixtures for:

1. demonstrating what a realistic request looks like
2. checking whether a skill should trigger
3. comparing matching and non-matching task shapes
4. validating skills during review or maintenance

Each file is meant to be small and easy to inspect. They can be used as:

1. teaching examples for *AI Skills for Builders*
2. manual test inputs when reviewing a skill
3. starting points for writing new validation cases

Current files:

1. `release_notes_request.md`
2. `support_triage_request.md`
3. `security_review_request.md`
4. `book_formatter_request.md`

If the skill library grows later, add new sample tasks only when they clarify a
real trigger case or validation boundary.
