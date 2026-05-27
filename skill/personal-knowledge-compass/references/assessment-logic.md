# Assessment Logic

Use this reference when creating personal analysis, MBTI-style social personas, career analysis, or scoring.

## Evidence Model

Classify each conclusion by evidence level:

- High confidence: repeated across multiple sources or sessions, supported by concrete projects/files/outputs.
- Medium confidence: supported by one strong source or repeated user statements.
- Low confidence: inferred from weak signals, one-off behavior, or incomplete material.
- User-supplied: explicitly provided by the user, but not independently verified.

Prefer evidence-backed conclusions over personality labels. Include a short evidence note for important claims.

## Asset Scoring

Score each candidate knowledge asset from 0 to 3:

- Impact: how much it helps the user's current goals.
- Repeatability: whether it supports recurring work.
- Readiness: whether the source is organized enough to process now.
- Privacy risk: 0 means low risk, 3 means high risk.

Prioritize high impact + high repeatability + low/managed privacy risk.

## Capability Map Scoring

For each thing Codex can help with, assign:

- Value: 1 to 5.
- Confidence: high, medium, or low.
- Effort: quick, medium, or heavy.
- Best form: one-off task, skill, subagent, automation, knowledge-base page, or project.

Act on high-value, high-confidence, low-to-medium effort items first.

## MBTI-Style Layer

MBTI is useful as a social language and sharing format. Do not use it as a diagnostic, hiring, medical, or deterministic career tool.

Allowed inputs:

- Self-reported MBTI type.
- A short questionnaire.
- Behavior signals from work patterns, explicitly marked as weak evidence.

If using a questionnaire, ask or infer answers to these 16 lightweight items. Score each pair by majority; ties become "balanced".

### E/I: energy orientation

1. Does the user recharge by exploring alone or by talking through ideas with others?
2. Does the user prefer deep solo building or fast group feedback?
3. Does the user produce more value from private reflection or public conversation?
4. Does the user initiate broad outreach or concentrate on a small trusted circle?

### S/N: information style

1. Does the user ask for concrete steps or big-picture meaning?
2. Does the user prefer examples from real files/projects or abstract frameworks?
3. Does the user focus on current facts or future possibilities?
4. Does the user enjoy connecting distant domains into one model?

### T/F: decision style

1. Does the user emphasize logic, systems, and correctness?
2. Does the user emphasize resonance, identity, and human motivation?
3. Does the user ask for objective tradeoffs or emotional/social impact?
4. Does the user prefer blunt analysis or relationship-aware framing?

### J/P: execution style

1. Does the user ask for plans, structures, and checklists?
2. Does the user frequently branch into new ideas and experiments?
3. Does the user prefer closure and stable systems or open exploration?
4. Does the user seek repeatable workflows or flexible improvisation?

Output MBTI as a tendency:

`Likely INTJ-ish / ENFP-ish / balanced N-T-J signals`, with confidence and caveats.

## Career And Work Profile

Assess the user across these dimensions:

- Builder: turns ideas into projects, tools, demos, or systems.
- Researcher: collects sources, asks why, compares options.
- Operator: wants repeatable workflows, checklists, and automation.
- Communicator: wants explainable outputs, documents, presentations, sharing.
- Learner: asks for foundations, analogies, exercises, and progressive paths.
- Connector: links technical work to business, society, people, and distribution.

For each dimension, provide:

- Strength signal.
- Evidence.
- Risk if overused.
- Best AI collaboration mode.

## Profile Output Shape

Use this structure:

1. One-line identity.
2. Evidence-backed strengths.
3. Current bottlenecks.
4. MBTI-style tendency.
5. Best learning mode.
6. Best AI collaboration mode.
7. Career/project direction.
8. 30-day action plan.
9. Shareable tags.

## Guardrails

- Do not claim to know private psychology from files.
- Do not label the user with disorders or clinical traits.
- Do not make deterministic claims such as "you must become X".
- Separate public share copy from private evidence.
- Redact or generalize private file names in shareable outputs.
