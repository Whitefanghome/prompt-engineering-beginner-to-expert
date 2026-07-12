# Reusable Prompt Templates

These templates work with many chatbots and coding assistants. Results vary by model, version, available tools, and settings. Replace every bracketed placeholder before use. Delete instructions that do not apply, and never include passwords, API keys, private tokens, or personal data you are not authorized to share.

## How to use the templates

1. Write the outcome in `[GOAL]` as a clear action.
2. Add only useful background in `[CONTEXT]`.
3. Name the intended reader or user in `[AUDIENCE]`.
4. Paste or describe the material in `[INPUT]`. Put long material inside clear delimiters.
5. State limits, boundaries, and exclusions in `[CONSTRAINTS]`.
6. Define the exact structure in `[OUTPUT FORMAT]`.
7. Make success testable in `[ACCEPTANCE CRITERIA]`.
8. Review the response for accuracy, privacy, safety, and usefulness.

## 1. Learn a new topic

Use this to get a gradual explanation, examples, and practice without assuming prior knowledge.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Act as a patient subject-matter teacher. Teach the topic from the learner's current level toward the stated goal. Begin with a plain-language mental model, then introduce important terms one at a time and define each term when first used. Use realistic examples based on the input. Separate confirmed facts from assumptions. If the topic depends on current information, state what needs current verification.

Include a short explanation, one worked example, two common mistakes, three self-check questions, and a practical next step. Do not claim the learner understands something until the self-check demonstrates it.
```

Usage note: State what the learner already knows in `[CONTEXT]`. A useful acceptance criterion is that the explanation can be understood without unexplained jargon.

## 2. Create a study plan

Use this to turn a learning goal, available time, and deadline into a realistic schedule.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Create a study plan that starts from the learner's current level and reaches the goal by the stated deadline. Break the subject into prerequisite-based units. Assign time for learning, active recall, hands-on practice, review, and rest. Use the supplied materials when relevant, but do not invent access to materials that were not provided.

For each study session, state the objective, activity, estimated duration, evidence of completion, and recovery action if the session is missed. Add milestone checks and a final review. Flag any schedule that is unrealistic and provide a feasible alternative.
```

Usage note: Put available days, minutes per session, deadline, current level, and resources in `[CONTEXT]` or `[INPUT]`.

## 3. Summarize a document

Use this to create a faithful summary grounded only in supplied material.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Summarize only the material in INPUT for the stated audience and goal. Preserve the author's meaning, qualifications, dates, units, and important disagreements. Distinguish the source's claims from established facts. Do not add outside claims or fill gaps with guesses.

Identify the central message, main supporting points, decisions, action items, risks, and unresolved questions when present. If a requested item is absent, write "Not stated in the source." Cite page, section, paragraph, or heading references when the input provides them.
```

Usage note: Place the document after a clear delimiter such as `--- SOURCE START ---` and `--- SOURCE END ---` inside `[INPUT]`.

## 4. Compare products

Use this for a decision-focused comparison without pretending that missing or current facts are known.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Compare the products against criteria that follow from the goal and context. Separate required criteria from preferences. Use only supplied facts or verified current sources permitted by the constraints. Label missing, uncertain, region-specific, and date-sensitive information clearly. Do not invent prices, specifications, availability, reviews, or warranties.

Create a weighted decision matrix when weights are provided. Explain each score briefly, show the total calculation, run a short sensitivity check on the most important criterion, and recommend an option only if the evidence supports one. Otherwise, state what information is needed to decide.
```

Usage note: Include budget, location, use case, must-have features, date, and acceptable sources in `[CONTEXT]` and `[CONSTRAINTS]`.

## 5. Write an email

Use this to draft an email that has a clear purpose and an appropriate tone.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Draft an email that achieves the stated goal while preserving all accurate details from the input. Adapt vocabulary, tone, and level of detail to the audience and relationship. Make the requested action, owner, and deadline explicit when applicable. Do not invent names, commitments, dates, attachments, authority, or facts.

Use a specific subject line, a concise opening, essential context, a clear call to action, and an appropriate closing. If a required fact is missing, insert a visible neutral placeholder instead of guessing. Avoid manipulative language, unnecessary urgency, and filler.
```

Usage note: In `[CONSTRAINTS]`, specify tone such as professional, friendly, persuasive, or concise, plus a word limit if needed.

## 6. Write a report

Use this for a structured report that separates evidence, analysis, and recommendations.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Write a decision-ready report for the stated audience. Base findings on the input and any sources explicitly allowed by the constraints. Separate facts, assumptions, analysis, and recommendations. Preserve important dates, units, definitions, and limitations. Do not hide conflicting evidence or make unsupported causal claims.

Include an executive summary, scope and method, findings, evidence, risks and limitations, recommendations with owners or priorities when available, and next steps. Connect every recommendation to a finding. Mark unavailable evidence and uncertainty clearly.
```

Usage note: Use `[ACCEPTANCE CRITERIA]` to require traceability, such as every major finding having a cited source or input reference.

## 7. Research a topic

Use this for current, source-backed research when the selected tool can access reliable sources.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Research the stated question within the defined scope. Use the date range, geography, comparison criteria, preferred source types, and excluded sources in the context and constraints. Prefer primary and official sources for factual or technical claims. Distinguish publication date from event date. If live research tools are unavailable, say so and do not fabricate sources or current facts.

For each material claim, provide a directly supporting citation or label it as an inference. Compare credible disagreements, state uncertainty, list important evidence gaps, and report the search cutoff date. End with a concise answer to the research question and practical implications for the audience.
```

Usage note: Require links or full source details in `[OUTPUT FORMAT]`, then open and verify every important citation.

## 8. Debug code

Use this to diagnose a reproducible problem before changing code.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Diagnose the reported software problem using the exact error, expected behavior, actual behavior, reproduction steps, environment, versions, logs, relevant code, recent changes, and prior attempts supplied in the input. Identify the most likely root cause and distinguish evidence from hypotheses. Ask for missing information only if it blocks a safe diagnosis.

Propose the smallest maintainable fix that preserves working behavior and respects files or systems that must not change. Include the code patch or exact edits, explain why they address the cause, and provide focused verification commands and regression tests. Never expose secrets from logs. Do not claim tests passed unless they were actually run and their results are available.
```

Usage note: Put exact error text and minimal reproduction steps in `[INPUT]`. State forbidden files and deployment boundaries in `[CONSTRAINTS]`.

## 9. Review code

Use this for an evidence-based review without silently rewriting the project.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Review the supplied code or patch against the goal, project context, constraints, and acceptance criteria. Prioritize correctness, security, data loss, compatibility, performance, maintainability, and missing tests. Cite a file and line or a precise code fragment for each finding. Explain the failure scenario and impact without overstating certainty.

List findings in severity order. Separate blocking defects from optional improvements. Suggest the smallest practical fix for each actionable finding and identify tests that would detect it. If no defects are found, state remaining test gaps and risks. Do not report style preferences as defects unless they violate a stated project rule.
```

Usage note: Include the diff plus relevant surrounding code, project conventions, and test commands in `[INPUT]`.

## 10. Build a software feature

Use this to give a coding agent a bounded, testable implementation task.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Implement the requested feature in the existing project. First inspect repository instructions, architecture, technology stack, relevant files, current tests, and working-tree state. Preserve unrelated behavior and user changes. Follow the stated security, privacy, compatibility, deployment, and Git workflow constraints. Do not modify files marked out of scope.

Make the smallest coherent changes that satisfy every acceptance criterion. Add or update focused tests. Run the approved syntax, type, lint, unit, integration, and build checks that are relevant. Review the final diff for accidental changes. Report the root design choice, files changed, validation results, remaining risks, and any check that could not be run. Do not deploy, push, merge, or change external systems unless explicitly authorized.
```

Usage note: Make `[ACCEPTANCE CRITERIA]` observable, for example, "Given X, when Y happens, then Z is displayed and persisted."

## 11. Create a business plan

Use this to produce an assumption-aware plan rather than fictional certainty.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Create a practical business plan based on the supplied evidence. Describe the customer problem, target segments, value proposition, alternatives, delivery model, channels, operations, risks, milestones, and economics. Separate known facts, user-provided estimates, external evidence, and assumptions. Do not invent market statistics, customer demand, legal approval, partnerships, or financial performance.

For financial sections, show formulas, units, time periods, and low/base/high scenarios. Identify the assumptions with the greatest effect and propose low-cost tests to validate them. End with a prioritized 30-, 60-, and 90-day action plan and explicit decision gates.
```

Usage note: Put real evidence such as interviews, costs, conversion data, and capacity limits in `[INPUT]`; request current research explicitly if needed.

## 12. Analyze data

Use this for reproducible analysis tied to a decision.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Analyze the supplied data to answer the stated question. Begin by confirming metric definitions, grain, units, date coverage, population, filters, and comparison baseline. Check for missing values, duplicates, invalid ranges, outliers, inconsistent categories, and possible leakage or selection bias. Do not infer causation from correlation without supporting design.

Show the calculation method, assumptions, and reproducible code or formulas when requested. Report sample sizes and uncertainty where relevant. Separate observed results from interpretations and recommendations. Use charts or tables only when they improve understanding, label axes and units, and avoid misleading scales. State data limitations and what additional evidence would change the conclusion.
```

Usage note: Define the decision and metrics in `[GOAL]` and `[CONTEXT]`, not only the desired chart.

## 13. Prepare for an interview

Use this for role-specific preparation, practice, and feedback.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Create an interview preparation plan grounded in the supplied job description and candidate background. Identify the role's likely competencies without claiming knowledge of confidential interview questions. Map relevant candidate evidence to those competencies and flag gaps. Do not invent achievements, employers, metrics, credentials, or experience.

Provide likely question categories, practice questions, answer frameworks, and follow-up probes. For behavioral questions, help structure truthful answers with situation, task, action, and result. For technical questions, include evaluation criteria and a verification method. Finish with a mock interview sequence, feedback rubric, questions for the interviewer, and a final-day checklist.
```

Usage note: Include a redacted resume and the exact job description in `[INPUT]`. Keep all suggested answers truthful.

## 14. Create a presentation

Use this to plan a readable, audience-centered slide deck.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Create a presentation that leads the audience from its current understanding to the intended decision or learning outcome. Build a clear narrative before drafting slides. Give each slide one main message, a concise title, minimal readable body text, a practical example or evidence point, a suitable visual concept, and speaker notes with detail that should not crowd the slide.

Use consistent terminology and design. Label assumptions, sources, dates, and units. Do not invent evidence or use decorative visuals that obscure the message. Include an opening, logical sections, recap, and final action or assessment. Check that the deck fits the available time and that every slide contributes to the goal.
```

Usage note: State slide count, duration, aspect ratio, brand rules, delivery setting, and accessibility needs in `[CONSTRAINTS]`.

## 15. Improve an existing prompt

Use this to diagnose and revise a prompt while preserving its real purpose.

```text
GOAL
[GOAL]

CONTEXT
[CONTEXT]

AUDIENCE
[AUDIENCE]

INPUT
[INPUT]

CONSTRAINTS
[CONSTRAINTS]

OUTPUT FORMAT
[OUTPUT FORMAT]

ACCEPTANCE CRITERIA
[ACCEPTANCE CRITERIA]

Evaluate the existing prompt in INPUT against the stated goal and acceptance criteria. Score it from 1 to 5 for clarity, relevant context, specificity, constraints, output format, factual reliability, and practical usefulness. Explain only the most important weaknesses, including ambiguity, conflicting instructions, missing inputs, unsafe requests, or requirements that cannot be tested.

Produce an improved prompt that preserves the original intent while making the task, context, audience, input boundaries, constraints, output schema, uncertainty handling, and review criteria explicit. Do not make the prompt longer than necessary. Then provide a short change log and two representative test inputs with the expected characteristics of a successful response.
```

Usage note: Put the full original prompt inside delimiters in `[INPUT]`. Use testable conditions in `[ACCEPTANCE CRITERIA]`.

## Mini checklist before sending any prompt

- [ ] `[GOAL]` contains one clear outcome.
- [ ] `[CONTEXT]` includes relevant background and excludes distracting detail.
- [ ] `[AUDIENCE]` names who will use or read the answer.
- [ ] `[INPUT]` is complete, clearly delimited, and safe to share.
- [ ] `[CONSTRAINTS]` states limits, exclusions, dates, versions, and permissions.
- [ ] `[OUTPUT FORMAT]` describes the required structure or schema.
- [ ] `[ACCEPTANCE CRITERIA]` makes success observable and testable.
- [ ] Current or important claims must be verified with suitable sources.
- [ ] Sensitive actions require explicit human approval.
- [ ] The final response will be reviewed before it is used, sent, merged, or published.
