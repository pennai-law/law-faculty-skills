# CLAUDE.md

Guidance for AI coding tools working in this repository.

## What this is

A public collection of AI assistant skills for law faculty **at any school**, from the Penn Carey Law AI Project. Owner: Polk Wagner.

- **Skills:** each top-level folder with a `SKILL.md`.
- **Agents:** `agents/<name>/<name>.md`, checks that the exam and class-prep skills run when the user has installed them.

**This repository is the source.** Edit the files here. Nothing is copied in from anyone's personal setup, and nobody's personal copy is updated from here. (Until 2026-12-26, six skills were generated from the maintainer's own copies.)

## Rules

- **Any school.** No school's name, logo, course number or house style built in. Use placeholders such as `[Your Law School]`, or ask the user.
- **Scope:** what a law teacher would use for teaching and course work. `law-document` and `tufte-visuals` are here because the others rely on them.
- **Nothing private.** Invent every example. No real students, colleagues, course records or exam answers, and no paths on someone's own computer. This applies to commit messages and planning notes too.
- **Several tools.** Follow the [agentskills specification](https://github.com/agentskills/agentskills). Keep asset paths relative to the skill folder, and don't assume Claude-only tools.
- **Agents are optional.** Write "if the `X` agent is available, spawn it", and say what to do otherwise.
- **Every tested issue traces to the assigned readings.** All the teaching skills share this rule.
- Exams are always Word files. Other output is Markdown unless the user asks for Word.

## Before a pull request

```bash
pip install pyyaml python-docx
python3 scripts/check.py
```

Then try the skill you changed on a small invented example, and say in the pull request what you ran. Changes reach `main` through pull requests.

## Notes

- `law-mcq-generator/gen_docx.py` builds the exam and keys; `validate_mcq.py` checks them. Both need python-docx.
- `docx-comment-summary` uses only the standard library.
- `materials-md` wraps [materials-converter](https://github.com/pennai-law/materials-converter), installed with pip.
- Descriptions in `SKILL.md` decide when a skill loads. Keep them under 200 characters, or claude.ai rejects the upload.
