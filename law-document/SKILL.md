---
name: law-document
description: Write formal standalone documents (proposals, reports, briefing docs, white papers) in a clean law school style. Markdown by default, Word on request. Not for memos or emails.
license: CC-BY-4.0
compatibility: "Word output requires python-docx"
metadata:
  author: "Penn Carey Law AI Project"
---

# Law Document Skill

Produces professional law school documents: proposals, reports, briefing docs, and similar materials.

**Markdown is the default.** Make a Word file only when the user, or the skill that sent you here, asks for one. The Letterhead, Document Formatting Spec, File Production and Post-Generation Validation sections apply only to Word files; skip them for Markdown.

---

## Agent Dependencies

For a document going to the whole faculty, a high-stakes or published one, or when the user asks, this skill dispatches sub-agents for pre-delivery checks. For anything else, do the checks yourself. The document still gets produced where an agent isn't available.

- `factual-reviewer` — lists the factual claims; it checks nothing.
- `fact-verifier` — live web/source verification of specific claims.
- `voice-style-checker` — voice, style, and AI-tell scan.

Each requires the agent on the current runtime: `~/.claude/agents/<name>/<name>.md` (Claude Code) or `~/.codex/agents/<name>.toml` (Codex).

---

## Environment

Resolve files relative to this skill's directory: `~/.claude/skills/law-document/` in Claude Code and, via the `~/.codex/skills/` symlink, in Codex; `/mnt/skills/user/law-document/` on claude.ai. Output to `~/Downloads/` (or a user-specified path) locally, `/mnt/user-data/outputs/` on claude.ai.

## Before Drafting

1. For a Word file, read the **docx skill** if available, for rendering, checking and editing existing files. New files are built with python-docx (see File Production), not the docx-js route that skill describes
2. Identify the **document type** (see patterns below) and clarify with the user if needed
3. Confirm: audience, purpose, approximate length

---

## Letterhead (Word files, optional)

No logo ships with this skill. If the user wants one, ask for the image file, or use `assets/logo.png` in this skill's folder if they have saved one there. Center it above the title, about 2.9 inches wide. Set the width only, so python-docx keeps the proportions:

```python
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

p = document.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(10)
p.add_run().add_picture(LOGO_PATH, width=Inches(2.875))
```

With no logo, start with the title block. Never use another institution's logo, and never invent one.

---

## Document Formatting Spec

**Read `references/formatting-spec.md`** for the full spec: margins, Cambria body, heading hierarchy, spacing, and the python-docx construction details.

## Tone and Voice

Follow the user's own instructions on voice if there are any, and ask for a sample of their writing if voice matters. Where a sample and a rule here conflict, the sample wins. Phrases to avoid are in `references/voice-checks.md`.

Documents layer on these additional conventions:

- More formal than emails but never bureaucratic — authoritative, well-organized institutional writing
- For committee-authored documents: "The [committee] recommends," "The [committee] proposes"
- Uses "I" or institutional voice consistently throughout — doesn't switch
- **Keeps to the subject.** Cut anything about the document itself: how it was made, what an earlier version got wrong, that you're being plain. Cut the short verdict line that opens or closes a paragraph
- **Doesn't overclaim for others or for the author.** What another group will do or think is a guess, so write it as one. Never add a promise, a view, a limit or a next step the author didn't give you
- Organized with the most important information first (not buried in conclusions)
- Bullet lists always introduced by a full sentence
- No heading styles that feel like PowerPoint slides
- **Brevity scales with audience knowledge.** When the reader knows the institution, strip explanatory detail. Don't describe what they already know. A donor who sits on the board doesn't need to be told what the school's centers do.
- **AI-researched facts must be verified.** When content originates from web scraping or AI research agents, every factual claim (names, dates, program names, affiliations, statistics) must be verified before inclusion. AI-generated research frequently invents plausible-sounding details.

## Document Type Patterns

### Proposal (most common)
1. **Purpose / Recommendation** — one paragraph stating what is proposed and by whom
2. **Background / Context** — brief (1-3 paragraphs); what led to this proposal
3. **The Proposal** — substantive section; may use numbered or bulleted items for specific changes
4. **Rationale** — why each element of the proposal makes sense; can be integrated into #3
5. **Implementation / Next Steps** — what happens if approved; who does what. Leave it out if the author hasn't said

### Report or Briefing Doc
1. **Summary** — 2-4 sentence overview of findings/conclusions up front
2. **Background** — context needed to understand the report
3. **Findings / Analysis** — organized by section with bold headings
4. **Recommendations or Conclusions**
5. **Appendices** if needed (data, supporting materials)

### White Paper / Policy Document
1. **Executive Summary** (1-2 paragraphs)
2. **Issue / Problem Statement**
3. **Analysis** (organized sections)
4. **Recommendations**
5. **Conclusion**

---

## File Production (Word)

**Always use python-docx to generate .docx files.** Write a Python script that builds
the document programmatically. Do NOT write markdown and convert with Pandoc — Pandoc
produces corrupted OOXML with duplicate style IDs, misnamed image files, and malformed
relationships that cause Word to refuse to open the file.

1. **Add the letterhead** if the user wants one (see Letterhead above)
2. Build the title block appropriate to document type
3. Apply Cambria 12pt throughout — headings are bold same-size, not larger
4. Real Word list bullets (`style="List Bullet"`) for unordered lists; Arabic numerals for ordered lists
5. Add footer with page numbers on multi-page documents
6. Save to `~/Downloads/` (CLI) or `/mnt/user-data/outputs/` (web)
7. **Run the Post-Generation Validation** step (see below) before delivering
8. Filename convention:
   `[DocType]_[Topic]_[YYYY-MM].docx`, for example `Proposal_StudentProjects_2025-11.docx`. If the user keeps numbered versions (`-v1.md`), give the Word file the same number as its source.

---

## Voice checks before delivering

**Read `references/voice-checks.md`** for the AI-writing-tell pass.

## Post-Generation Validation (Required)

After generating any .docx file, run the bundled validator. It catches the
structural issues (duplicate style IDs, images named after relationship IDs)
that stop Word from opening the file, and repairs the first kind in place.

```bash
python3 <this-skill-dir>/scripts/validate_docx.py path/to/output.docx
```

Read its output: `VALID:` means done; a `REPAIRED` line means the file was
corrupted and has been patched; a non-zero exit means the file could not be
read as a .docx at all.

If validation reports any repairs, that means the generation method produced a
corrupted file. **Switch to python-docx and regenerate** — do not rely on the
repair as the primary fix. The repair is a safety net, not a substitute for
correct generation.

---

## AI use disclosure

Match the disclosure to what AI did, using the highest level that applies:

- **Cleanup only** (spelling, grammar, formatting): none.
- **Assisted** (the author wrote it; AI edited, outlined or found sources): end with the label "AI-assisted · author-reviewed".
- **Drafted** (AI wrote the first draft or major passages, or did analysis the piece relies on): end with a short **AI Use Disclosure** section: "I used [AI tools] to [specific contributions]. [What was reviewed or verified.] I am responsible for the final material."
- **Generated media** (images, voice, video): the same section, plus a credit beside the item.

"Author-reviewed" is for finished work the author has read. Use "author-verified" only when the author says they also checked the facts and sources, and "pending author review" if a draft goes to someone else first. A recipient's or publisher's own AI rule controls. Ask before adding or omitting a disclosure on recommendation, tenure or personnel documents.

## Quick Checklist Before Delivering

Word files only:

- [ ] Logo, if used, is the user's own, centered, and in proportion
- [ ] Cambria 12pt throughout — no other fonts
- [ ] Title block present and appropriate to document type
- [ ] Section headings: bold, 12pt, `w:before="200" w:after="80"`
- [ ] Body paragraphs: `w:line="276" w:after="160"`
- [ ] Real Word list bullets (`style="List Bullet"`, runs set to Cambria 12pt); lists introduced by full sentences
- [ ] Tables: `prevent_table_split()` called on every table (no page breaks mid-table)
- [ ] Footer present on multi-page documents (centered, Cambria 10pt italic, "Page x of y.")

Every document:

- [ ] Every name, date, number and citation checked against its source
- [ ] Tone is direct and active, with no filler
- [ ] AI writing tell check passed (see section above)
- [ ] AI use disclosure matches what AI did
- [ ] Ends on the recommendation or on next steps the author gave; otherwise it just stops, with no recap and nothing invented
- [ ] Saved and presented to user
