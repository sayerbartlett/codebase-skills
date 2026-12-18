---
name: simplify
description: Assess codebase health, judge whether targets are feasible and safely simplify an application or subsystem. Use for codebase audits, duplication, maintainability, technical debt, architecture, development friction, performance and operating costs. Preserve behavior. Assessment only by default.
---

# Simplify

The launching model owns the work and decides. Seek the simplest maintainable
way to meet the application's requirements. Question whether expensive
work, storage, coordination and even whole subsystems need to exist.
Give a redesign the same consideration as a local improvement. Preserve
behavior, appearance, data integrity, security, reliability and performance.
Make the system easier to understand, change and operate. Treat line
reduction as evidence, never a quota.
Use the [visual report](#final-reply) for the final answer in every mode,
including after deployment. Keep the user's requested format if specified.

## Choose scope and authority first

- `$simplify` assesses the whole application. A named path, workflow or cost
  question narrows scope. Include dependent behavior in proof. Keep proposed
  edits within scope. Assessment writes only the ignored project record.
  No application edits, test changes, commits or deployment.
- `$simplify $full-stop` runs through independently reviewed local checkpoints.
  `$simplify $full-send` ships only after the final cumulative comparison.
  Load the selected [Full Stop](../full-stop/SKILL.md) or
  [Full Send](../full-send/SKILL.md) instructions once. Apply their shared
  local checks inside this process. Explicit instructions to implement
  without committing permit only the requested edits and verification.
  If modes conflict, do not exceed the narrower scope. Resolve ambiguous
  delivery instructions before proceeding with any disputed action.
- `$simplify --resume` reopens the specified or uniquely matching run. Check
  [project memory](../council/references/memory.md) first. Resume under the
  current request's authority. A saved release mode cannot authorize delivery.

## Choose effort separately from authority

Use the [improvement cycle](references/cycles.md) for every run. Default to
Autonomous with Full Stop or Full Send, Standard otherwise. Honor Standard,
Deep or Autonomous requests and resource limits. Effort grants no additional
access, edits or release permissions. Preserve earlier attempts on resume.

## Assess

1. Read project rules and establish the [run record](references/record.md).
   Maintain [structured report data](references/reporting.md) as you work.
   Map entry points, workflows, dependencies, sources of truth, external
   contracts and fragile boundaries. Record the original revision and actual
   working state, including existing failures. Before testing, [define
   acceptance conditions](references/measurement.md#define-acceptance-conditions).
   No live writes.
2. Load [project benchmarks](references/benchmarks.md) even on a fresh run.
   [Resume promising designs](references/benchmarks.md#resume-a-design) from
   the last supported result, even in a new thread.
   Start every broad assessment with **What changed since the last run?**
   [Compare the current project with prior evidence](references/benchmarks.md#what-changed-since-the-last-run).
   On narrow runs limit this to the requested area and its dependencies.
   [Measure](references/measurement.md) the entry state and refresh affected
   benchmarks before ranking fixes. Preserve the original baseline.
   [Check coverage](references/benchmarks.md#check-coverage) against the
   current application. Set goals for uncovered areas and [reassess every
   open goal](references/benchmarks.md#reassess-open-goals), including on
   repeat runs. Track [progress per goal](references/benchmarks.md#track-progress)
   separately for binding requirements and stretch goals. Explain
   [complexity](references/measurement.md#explain-complexity) through
   real maintenance decisions. On broad runs [choose where to focus](references/benchmarks.md#choose-where-to-focus)
   from current evidence and previous returns before selecting experiments.
   [Judge feasibility](references/measurement.md#judge-feasibility) and
   budget the work needed for each outcome. Keep measures consistent.
   For a substantial speed investigation or explicit model comparison,
   use [independent discovery](references/discovery.md)
   **before sharing any proposed fixes**. For routine cleanup skip that step.
3. Look for likely bugs as you trace each workflow. Compare what callers,
   tests and documented rules expect with what actually happens. Check for
   lost updates, wrong units or boundaries, ignored errors and contradictory
   branches. Follow concrete leads within scope. Record [bug findings](references/record.md)
   separately from simplifications. A surprising result alone is a lead.
4. Rank your own options independently. Where discovery ran, check the
   competing plans and combine the strongest supported ideas into one
   roadmap. For each change give evidence, expected benefit, dependencies,
   risks, proof, rollback and a reason to stop.
   Rank structural gains in their own right. One owner for a rule, fewer
   places to edit or fewer ways for a retry to go wrong can justify work
   even with no speed, billing or line savings. Separate quick wins, deeper
   work and complexity worth keeping. Label estimates and uncertainties.
   Set a realistic reduction range only when evidence supports one.
   For material improvements requiring a separate rollout, migration or
   change in guarantees outside scope, prepare a [modernization proposal](references/modernization.md).
   Proposals grant no authority to execute those steps, even with Full Send.
5. Use [Council](../council/SKILL.md) for targeted challenges. For broad
   work request architecture and correctness challenges, including the
   protection strategy. Apply Council's reviewer selection for the actual
   driver. Discovery generates alternatives. It cannot satisfy required
   design or code reviews. For narrow tasks scale to risk. Decide yourself.
   In assessment mode include a [depth check](references/benchmarks.md#challenge-assessment-depth)
   in the plan challenge, complete the applicable [checklist](references/record.md#completion-checklist)
   and [reassess](references/cycles.md#repeat-within-the-request) within the
   assessment budget before the [chat report](references/record.md#chat-report).
   If no work is warranted, explain that finding instead of inventing a plan.

Pre-existing bugs are follow-up work, even under Full Send. Fix them only
when separately requested, after the behavior-preserving comparison, with
their own regression tests and distinct changes. Regressions introduced
by this run must be resolved before completing the affected work.

## Execute only with authority

Follow [protection and implementation](references/implementation.md).
State the priorities, stretch goals and binding requirements before edits.
Proceed without waiting for routine confirmation. Protect existing behavior.
Start with the largest material opportunity, including [architectural
work](references/benchmarks.md#choose-where-to-focus) from the first run.
When cleanup yields less and material gaps persist, test the leading
structural alternative before more minor cleanup. Implement small reversible
waves, verify and record each, then reassess the changed system. Reuse the
same plan and reviews across execution skills. No separate preliminary rollout.

Follow the [repeat loop](references/cycles.md#repeat-within-the-request).
Each verified improvement triggers reassessment. Check [performance and
noise](references/measurement.md#compare-performance), seek fresh independent
leads, and [test different designs](references/implementation.md#test-a-different-design)
on material gaps. Pursue the next safe authorized opportunity in this run.
Pursue meaningful partial gains even when a stretch goal remains distant.
Before deferring a design, [resolve the remaining tests](references/modernization.md#finish-local-research).
Approval for a later rollout is separate from authorized local research.
Preserve the [retry and rollback rules](references/implementation.md#when-proof-stalls).
A ticket never substitutes for a safe, actionable in-scope investigation.
Continue independent work when one path is blocked.

## Finish Simplify before delivery

Check release constraints and protect sensitive inputs early. Keep pending
commits, packaging fixes and release checks separate from application
coverage. With Full Send, apply the same depth of investigation as Full Stop.
Continue independent work while any release question is pending.

[Compare with prior passes](references/benchmarks.md#learn-from-each-pass).
For each material miss [challenge the strongest remaining design](references/implementation.md#decide-whether-to-stop).
Have the independent depth reviewer [inventory the criteria](references/modernization.md#audit-research-coverage)
from the source material before comparing them with the recorded checks.
Resolve omitted tests, compatibility alternatives and unexplained diagnostic
deferrals before accepting a stop.
A failed experiment closes only the options its evidence rules out.
Require a separate independent [depth verdict](references/benchmarks.md#challenge-assessment-depth)
on the **whole requested scope**, including untouched areas, and the
[stopping decision](references/implementation.md#decide-whether-to-stop).
Code approval alone leaves this check open. Return credible leads to the
loop. Apply the [single delivery decision](references/cycles.md#one-delivery-decision)
after reassessment. Hold unfinished work when a limit interrupts the run.
Never weaken a guarantee to hit a number. [Validate and preview the report](references/reporting.md#commands)
before release. Personally complete the [checklist](references/record.md#completion-checklist)
and [reconcile failed checks](references/measurement.md#reconcile-failed-checks)
before allowing any delivery step. Hold the affected step immediately
for any unmet or unproven prerequisite. In execution, [investigate the
blocker](references/implementation.md#recover-a-blocked-release) before
ending the run. Exhausted acceptance retries still allow bounded diagnosis.
Apply the selected delivery boundary and reopen affected checks if release
work changes the solution.

## Final reply

After the last review, approval or deployment, reopen the run scorecard,
benchmark index, findings and stopping decision. [Reconcile the current
table and latest verified run](references/benchmarks.md#keep-one-project-record)
with the evidence. Update `report.json`, [generate and check](references/reporting.md#commands)
the chat summary, detailed report and any proposals with the bundled script.
Return the **[chat summary](references/record.md#chat-report)** with working
links to the full report and proposals, including after delivery. Unless
the user requests a different format, reproduce the generated summary
directly. Copy the generated scorecard and health tables verbatim,
including every status label, warning and qualifier. Adapt link destinations
outside the tables for the host. Lead with [this run’s actual contribution](references/reporting.md#attribute-progress).
Separate prototype results from retained gains and routine maintenance
from substantive rounds. Preserve the activity line, round discoveries,
before-and-after results and every **Why** cell. Keep all material
warnings, including [shared timing notes](references/reporting.md#attribute-progress).
Explain why work stopped even when rounds remain. Close with one
[evidence-based recommendation](references/reporting.md#what-id-do-next)
before the links. No further action is a valid outcome.
[Check the actual reply](references/record.md#check-the-reply) against the completed checklist.
Correct omissions in the input and regenerate.
