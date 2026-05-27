---
name: personal-knowledge-compass
description: Build a personal knowledge compass from a user's local files, projects, notes, conversations, and stated goals. Use when Codex needs to safely inventory knowledge assets, explain what AI can help with, create a long-term AI collaboration plan, organize outputs into Feishu/Lark docs or a knowledge base, generate an evidence-based user profile, include an optional MBTI-style social persona, or produce shareable/self-media-friendly personal growth reports. Do not use for psychological diagnosis, hiring decisions, medical/legal/financial advice, or unrestricted exfiltration of private files.
---

# Personal Knowledge Compass

## Overview

Use this skill to convert scattered personal materials into a useful and shareable life/work map: knowledge assets, AI collaboration opportunities, a staged action plan, a knowledge-base structure, and an optional MBTI-style social profile.

Keep the workflow practical. The serious layer must be evidence-based and privacy-aware; the social layer can be MBTI-inspired and shareable, but must be labeled as a reflection aid rather than a diagnosis.

## When To Load References

- Load `references/assessment-logic.md` when generating MBTI-style analysis, career/personality analysis, scoring, or user profiles.
- Load `references/share-templates.md` when the user asks for social sharing, viral growth, self-media publishing, cards, public reports, or GitHub examples.
- Use `scripts/inventory_files.py` for a safe metadata-only file inventory before reading file contents.

## Workflow

### 1. Set Scope And Safety

Start with a narrow, explicit scope:

- Which roots to scan: home folder, a project folder, documents, downloads, cloud-sync folders, or a provided path.
- Which outputs to produce: capability map, collaboration plan, Feishu knowledge base, user profile, MBTI card, public share report.
- Which privacy level to use: local-only draft, private knowledge base, anonymized public report, or shareable card.

Default safety rules:

- Inventory file metadata first; do not read all file contents by default.
- Never publish secrets, tokens, private chats, IDs, credentials, raw personal files, or private client data.
- Mark sensitive candidates and ask before opening or uploading them.
- When uncertain, produce a local Markdown draft instead of writing to a remote system.

### 2. Inventory Knowledge Assets

Run the metadata inventory script when local files are part of the task:

```bash
python scripts/inventory_files.py <root> --format markdown --max-files 5000
```

Use the inventory to identify:

- Active projects and codebases.
- Learning materials, PDFs, screenshots, recordings, and notes.
- Documents worth turning into knowledge-base pages.
- Repeated workflows suitable for skills, agents, or automation.
- Sensitive or noisy folders to exclude.

If more detail is needed, sample only the most relevant files and explain why those files were selected.

### 3. Generate The AI Capability Map

Translate the inventory and user context into a clear list of what Codex can help with:

- Project delivery: coding, debugging, review, deployment, docs, testing.
- Learning: roadmaps, concept explanations, exercises, visual notes.
- Knowledge management: summarization, tagging, Feishu/Lark doc or wiki organization.
- Research: source-backed briefs, product analysis, competitor scans.
- Content: scripts, posts, long-form notes, share cards, presentation outlines.
- Operations: recurring reports, checklists, reminders, local automation candidates.

Prioritize items by impact, repeatability, confidence, and privacy risk.

### 4. Create The Long-Term Collaboration Plan

Produce a plan with concrete horizons:

- First 24 hours: quick wins and setup checks.
- 7 days: organize the most valuable assets and one active project.
- 30 days: build a stable knowledge-base structure and weekly review loop.
- 90 days: turn learning/projects into visible portfolio or work outcomes.
- Ongoing: recurring reviews, skill updates, automation candidates, and knowledge-base maintenance.

Each item needs an owner, input, output, and stop condition.

### 5. Curate Into A Knowledge Base

If Feishu/Lark is available, use the existing Lark/Feishu skills or tools rather than reimplementing them:

- Use `feishu-knowledge-curation` when available for source inventory, doc/wiki structure, publication, and verification.
- Use `lark-doc` for documents, `lark-wiki` for knowledge-base nodes, `lark-drive` for files, `lark-minutes` for meeting/audio artifacts, and `lark-sheets` for tables.

Publishing sequence:

1. Draft the structure locally or in a temporary doc.
2. Write or patch the target document/wiki node.
3. Re-fetch or inspect the document map.
4. Report the destination, sources used, and verification result.

### 6. Build The Personal Profile

Use evidence first:

- What the user repeatedly works on.
- What files/projects show.
- What the user says they want.
- What outputs they keep asking for.
- What constraints, habits, or patterns appear across sessions.

Then add the social layer:

- MBTI-style tendency, based on self-report or a mini questionnaire.
- AI collaboration style.
- Strengths and growth edges.
- Career direction and learning strategy.
- Shareable identity tags and one-line description.

Never present MBTI as a fixed truth. Use language such as "tends to", "signals suggest", "if this resonates", or "self-reported type".

### 7. Make It Shareable

For self-media or GitHub sharing, produce two versions:

- Private report: detailed, source-aware, includes local paths and personal context.
- Public/share version: anonymized, short, memorable, no private paths, no secrets, no sensitive details.

Good share outputs:

- "My AI Knowledge Compass" one-page report.
- MBTI-style personal AI collaboration card.
- 30-day growth mission.
- Knowledge-base structure screenshot or outline.
- Before/after story: scattered files -> personal operating system.

## Output Contract

For a complete run, deliver:

- Scope scanned and privacy level used.
- Knowledge asset summary.
- What Codex can help with.
- Long-term collaboration plan.
- Knowledge-base structure or publication result.
- Evidence-based user profile.
- Optional MBTI/social persona and share card.
- Risks, skipped sources, and next actions.

## Quality Bar

The result is good when it is easy to understand, safe to share, grounded in evidence, useful within 24 hours, and structured enough that another user can repeat the same workflow without knowing this user's private context.
