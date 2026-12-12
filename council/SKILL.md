---
name: council
description: Get targeted independent criticism of a plan, architecture, or consequential decision. The launching model investigates and decides. Use review for changes already implemented.
---

# Council

Stay in the launching thread. The launching model (prefer Astra 6.3 when
starting a new thread) owns the investigation, plan and final decision.
Never replace the driver or delegate the whole problem. Council only advises.
It grants no authority to change code, commit or deploy.

## Form your own position

Read the relevant code and project rules. Trace a real case, measure the
dominant work, and record the evidence **before** designing the fix. If
nothing can be measured yet, distinguish assumptions from facts and specify
what would falsify them. Use the caller's existing measurements and plan.
Write your conclusion, smallest viable alternative, risks and proof strategy.

## Ask only questions that could change the decision

Use these briefs with the selection rules below. Model names here assume
an OpenAI driver. Adapt them to the actual driver and explicit preferences.

- For architecture, ask Opus to find a simpler design, a false premise,
  unnecessary machinery or a missed dependency. Ask what to leave alone.
- For correctness, ask Fable for a concrete counterexample, broken invariant,
  hidden caller, rollout problem or gap in the proof.
- On broad or consequential designs use both in parallel when available.
  Give one reviewer just the original problem, constraints and raw evidence
  when anchoring could hide a better design. On narrow questions pick one.
  Skip routine internal consultation. Honor explicit requests for advice.
- Use [reviewer selection and transport](references/reviewers.md). Supply the
  repo path, user goal, scope, relevant rules, measurements and exact question.
  Request file and line evidence, severity, and a way to test each claim.
  No votes, mandatory consensus, reviewer chains or repeated planning rounds.

## Decide and record

Check each material claim yourself. Reproduce disputed facts. Accept, modify
or decline on evidence, including dissent and why. Revise the plan yourself.
A substantiated flaw needs resolution even if everyone else missed it.
Only seek a further opinion when new evidence could change a material decision.
Reuse the decision for the same plan across skills.

Return a short recommendation in plain language, the evidence, key tradeoffs,
what was ruled out, and any decision only the user can make. Save substantial
work in the caller's [project record](references/memory.md). For prior lessons
see [historical notes](references/history.md).
