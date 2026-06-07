# AI Skills Lab

`ai_skills_lab` is a small companion pack for *AI Skills for Builders*.
The public project lives at `github.com/nextframedev/ai_skills_lab`.

It is not a production skill marketplace, and it is not a full application.
It is a compact, inspectable example library that makes a few things visible:

1. what a narrow `SKILL.md` looks like
2. how scripts, references, and assets can support a skill
3. how different skills should stay distinct from each other
4. how example tasks can be used to validate or review a skill

## Layout

```text
ai_skills_lab/
├── README.md
├── skills/
│   ├── release-notes/
│   ├── support-triage/
│   ├── security-review/
│   └── book-formatter/
└── sample_tasks/
    ├── README.md
    ├── book_formatter_request.md
    ├── release_notes_request.md
    ├── security_review_request.md
    └── support_triage_request.md
```

## Included Skills

### `release-notes`

Turns commit and issue context into structured release notes that follow local
style and risk language.

### `support-triage`

Classifies support issues, applies triage boundaries, and points to escalation
policy without pretending to replace support judgment.

### `security-review`

Reviews code or workflow changes against a small security checklist and keeps
severity, uncertainty, and follow-up boundaries visible.

### `book-formatter`

Applies predictable formatting rules to manuscript drafts and supports
repeatable document cleanup without pretending to replace final editorial
judgment.

## How To Use This Pack

The companion book uses these folders as reference examples for:

1. metadata and trigger descriptions
2. progressive disclosure
3. hidden environment assumptions
4. skill combinations
5. validation and maintenance review

The `sample_tasks/` folder contains example requests for demos, review, and
skill validation.

The files are intentionally small. They are there to be read, compared, and
extended rather than treated as a ready-to-publish skill library.

## License

MIT

## Books by the Authors

<p align="center">
  <a href="https://www.amazon.com/stores/Quiet-Line-Press/author/B0GR1QS773/allbooks">
    <img src="assets/books-qr.png" alt="QR code to our books on Amazon" width="200">
  </a>
  <br>
  <em>Scan to check out our books on Amazon</em>
</p>
