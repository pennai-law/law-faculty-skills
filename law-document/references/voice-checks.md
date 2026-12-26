# Voice and AI-tell checks

Extracted from `law-document/SKILL.md` to keep the skill body small; this file loads only when read.

## AI Writing Tell Check

Before delivering any document, scan the full text for these common AI writing patterns. They signal machine-generated prose and undermine credibility. Fix every instance found.

**Filler phrases to cut or replace:**
- "a wide range of" — replace with "many," "diverse," or just drop it
- "a variety of" — same treatment
- "it is important to note that" / "it is worth noting that" — banned; cut entirely
- "taken together" — AI transition; just start with the conclusion
- "reflecting the breadth of" — wordy; say it directly
- "in a structured way" / "in a meaningful way" / "in a comprehensive manner" — filler; cut
- "the larger point is" — throat-clearing; lead with the point

**Overused words to vary or cut:**
- "several" — AI defaults to "several" when it doesn't know the count. If it appears more than once in a document, vary with "some," "a few," "a number of," or give the actual number
- "curated" — AI favorite; usually unnecessary
- "robust" — be specific about what makes something strong
- "landscape" (for a field or topic) — name the field
- "nuanced" — AI filler; say what the nuance actually is
- "multifaceted" — cut; describe the actual facets instead
- "leveraging" / "utilizing" — use "using"
- "facilitate" — use "help" or "run"
- "stakeholders" — name the actual people
- "ensure" — usually filler; cut it unless it's the exact term

**Structural tells:**
- Identical sentence patterns repeated across consecutive paragraphs or bullets (e.g., every bullet starting with "This program..." or every paragraph opening with "The...")
- Trailing summary lists that restate what was just said ("spanning X, Y, Z, and W")
- Overwrought framing where plain language would do ("spans every stage of the J.D. program" vs. "from all three class years")
- Excessive parallel structure in prose (fine in bullet lists, robotic in paragraphs)

**Em-dashes and semicolons:**
- Both are normal in good prose. Keep them when they clarify a relationship, interruption, or qualification. Revise only mechanical repetition, ornamental punctuation, or a sentence made harder to follow; do not apply a numerical limit.

This check applies to all output — documents, memos, emails, and any prose produced on the user's behalf.

**Automated review:** Only for a document going to the whole faculty, a high-stakes or published one, or when the user asks. Otherwise check every name, date, number and citation against its source yourself, and read the draft against the lists above. After writing the document file:
1. If the `factual-reviewer` agent is available, spawn it and pass it the file path. It only extracts claims; it checks nothing.
2. If the `fact-verifier` agent is available, spawn it with the high- and medium-risk claims from that list, the file path, and any source files. Correct contradicted claims; flag unverifiable ones for the user.
3. If the `voice-style-checker` agent is available, spawn it and pass it the file path. Fix what it flags by restating the point rather than patching the flagged phrase, then check that the fix added or dropped no fact, name, number, date or quote.
When you run this review, complete all three steps before delivering.

---
