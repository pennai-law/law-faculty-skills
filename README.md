# AI Skills for Law Faculty

Skills for AI assistants that help law faculty at any school write exams, build class problems, and prepare for class. From the [Penn Carey Law AI Project](https://pennai.law).

Every skill follows the **[agentskills specification](https://github.com/agentskills/agentskills)**, a cross-tool format for AI assistant skills, so the same files work in [Claude Code](https://claude.ai/code), [Gemini CLI](https://github.com/google-gemini/gemini-cli), [ChatGPT](https://chatgpt.com) (including ChatGPT EDU), and any other tool that reads the format. Install the ones you want.

## What is a skill?

A skill is a folder with a **SKILL.md** file: a markdown document whose header tells the assistant what the skill does and when to use it, followed by the instructions it follows.

```
law-mcq-generator/
  SKILL.md          ← skill definition (header + instructions)
  assets/           ← templates, logos (optional)
  scripts/          ← helper scripts (optional)
```

You don't need special commands. Ask in plain language and the assistant picks the skill:

- *"Generate 20 multiple choice questions covering chapters 3-5"* → law-mcq-generator
- *"Draft an issue-spotter for my Evidence final"* → law-essay-generator
- *"Create a class problem for session 12"* → law-class-problems
- *"Review my slides for Tuesday's class"* → lecture-slide-reviewer
- *"Prep class 8"* → law-class-prep

## The skills

**Exams**

| Skill | What it does | Extra dependencies |
|---|---|---|
| **law-mcq-generator** | Multiple-choice questions for any law course: fact-pattern clusters, checked distractors, and an answer key | python-docx |
| **law-essay-generator** | Essay exam questions (issue spotters and fact patterns) with a rubric and model answer | python-docx |

**Class preparation**

| Skill | What it does | Extra dependencies |
|---|---|---|
| **law-class-problems** | Create or revise in-class problems and hypotheticals tied to a session's readings | None |
| **law-class-prep** | Full prep for one session: slide-to-reading alignment, problem review, and a lecture guide | python-docx |
| **lecture-slide-reviewer** | Check lecture slides against the assigned readings for coverage, gaps, and pacing | None |
| **materials-md** | Convert PDF, DOCX, PPTX, or HTML course materials to clean markdown an AI tool can read | [materials-converter](https://github.com/pennai-law/materials-converter) (`docling`) |

**Supporting skills**

| Skill | What it does | Extra dependencies |
|---|---|---|
| **law-document** | Structure and formatting for law school documents, with your own logo if you want one. The exam and class-prep skills use it for their .docx output. | python-docx |
| **tufte-visuals** | Guidance for honest, readable charts, tables, and diagrams. law-document points to it. | None |
| **docx-comment-summary** | Pull every reviewer comment out of one or more Word files into a markdown report | None (stdlib only) |

Each skill's SKILL.md is the full reference for what it does.

## Sub-agents

The exam and class-prep skills hand quality checks to sub-agents that run in parallel. They live under `agents/`. Install them into `~/.claude/agents/` (or your tool's agents folder) for the full set of checks.

| Used by | Agents |
|---|---|
| **law-mcq-generator** | adversarial-balance-validator, construct-alignment-tracer, double-read-pass, emphasis-map-builder, mcq-structural-reviewer |
| **law-essay-generator** | adversarial-balance-validator, construct-alignment-tracer, double-read-pass, emphasis-map-builder |
| **lecture-slide-reviewer**, **law-class-prep** | slide-reading-alignment |
| **law-class-problems** | adversarial-balance-validator |

The skills run without their agents, because every agent call is written as "if the agent is available, use it," but the results are noticeably weaker. A few skills also mention optional agents that aren't in this collection (`voice-style-checker`, `factual-reviewer`, `fact-verifier`); those steps are skipped. On tools without sub-agents (Gemini CLI, ChatGPT), the skills run the checks inline where they can.

Copy all agents at once:
```bash
cp -r agents/* ~/.claude/agents/
```

## Prerequisites

1. **An AI assistant** that reads the [agentskills format](https://github.com/agentskills/agentskills): [Claude Code](https://claude.ai/code), [Gemini CLI](https://github.com/google-gemini/gemini-cli), or [ChatGPT](https://chatgpt.com) (including ChatGPT EDU).

2. **Python 3**, for the skills that produce .docx files:
   ```bash
   pip install python-docx
   ```

3. **Pandoc**, for some document conversions:
   ```bash
   brew install pandoc    # macOS
   ```

## Installation

### Claude Code

**Easiest: ask Claude to install it.** Start a Claude Code session and say:

```
Install the law-mcq-generator skill from
https://github.com/pennai-law/law-faculty-skills into ~/.claude/skills/
```

Claude fetches the skill folder and puts it in place. Skills load immediately, with no restart. Run `/skills` to confirm it's listed.

**Or install it yourself.** Skills live in `~/.claude/skills/`, one folder each:

```bash
git clone https://github.com/pennai-law/law-faculty-skills.git
mkdir -p ~/.claude/skills
cp -r law-faculty-skills/law-mcq-generator ~/.claude/skills/
```

Swap `law-mcq-generator` for the skill you want, or repeat the last line for several.

### Gemini CLI

Same steps, different folder. Gemini reads user skills from `~/.gemini/skills/`:

```bash
git clone https://github.com/pennai-law/law-faculty-skills.git
mkdir -p ~/.gemini/skills
cp -r law-faculty-skills/law-mcq-generator ~/.gemini/skills/
```

### ChatGPT (including ChatGPT EDU)

ChatGPT supports [Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) on Business, Enterprise, and EDU plans.

**Option 1: upload as a ChatGPT Skill (recommended)**

1. Download the SKILL.md file for the skill you want from this repository
2. In ChatGPT, open your **Skills** page
3. Click **New skill** → **Upload from your computer**
4. Upload the SKILL.md file

The skill appears in your list and can be shared with colleagues in your workspace.

**Option 2: use it as a Custom GPT**

If Skills aren't enabled in your workspace:

1. Open the SKILL.md file and copy everything below the `---` header block
2. Create a Custom GPT and paste it into the **Instructions** field

**What works well:** law-class-problems, lecture-slide-reviewer, and the exam generators (law-mcq-generator, law-essay-generator) when you want plain-text output.

**Limitations:** the .docx output relies on Python scripts and file access that ChatGPT handles differently. You'll get the content, but maybe not the exact formatting.

### Other tools

Copy skill folders to wherever your tool reads agentskills.

## Customization

### Your name and title
The exam generators use placeholder text in their course presets. Open the SKILL.md of the installed skill and replace:
- `[Your Name]` with your name
- `[Your Law School]` with your school's name

### Course presets
The exam generators (law-mcq-generator, law-essay-generator) ship with an IP course preset. To add your course, open the skill's SKILL.md, find the "Course Presets" table, and add a column with your course name, casebook, and doctrinal areas.

### Document formatting
law-document uses Cambria 12pt and no logo. To add yours, save it as `law-document/assets/logo.png` in the installed skill. To change the fonts or spacing, edit `law-document/references/formatting-spec.md`.

## Contributing

Suggestions and fixes are welcome from any school. Open an issue or a pull request, and run `python3 scripts/check.py` first. Keep examples invented: no real students, colleagues, or course records.

## License

[CC BY 4.0](LICENSE). Use and adapt these skills with attribution to the Penn Carey Law AI Project.

## Questions?

Contact Polk Wagner (pwagner@law.upenn.edu) for help getting started, or see [pennai.law](https://pennai.law).
