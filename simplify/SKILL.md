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
Give the user a plain-language verdict and scorecard **in chat** every time.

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

## Assess

1. Read project rules and establish the [run record](references/record.md).
   Map entry points, workflows, dependencies, sources of truth, external
   contracts and fragile boundaries. Record the original revision and actual
   working state, including existing failures. No live writes.
2. Load [project benchmarks](references/benchmarks.md) even on a fresh run.
   Follow [measurement and investigation](references/measurement.md).
   [Preserve the original baseline](references/benchmarks.md#preserve-the-starting-point)
   and measure this run's starting state **before** proposing fixes. Check existing goals
   and derive evidence-based stretch goals for uncovered components.
   Distinguish them from binding acceptance criteria. If the goals hold,
   [verify the stopping point](references/benchmarks.md#recheck-and-finish)
   before proposing more work.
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
5. Use [Council](../council/SKILL.md) for targeted challenges. For broad
   work request architecture and correctness challenges, including the
   protection strategy. Apply Council's reviewer selection for the actual
   driver. Discovery generates alternatives. It cannot satisfy required
   design or code reviews. For narrow tasks scale to risk. Decide yourself.
   In assessment mode finish with the [chat report](references/record.md#chat-report).
   If no work is warranted, explain that finding instead of inventing a plan.

Pre-existing bugs are follow-up work, even under Full Send. Fix them only
when separately requested, after the behavior-preserving comparison, with
their own regression tests and distinct changes. Regressions introduced
by this run must be resolved before completing the affected work.

## Execute only with authority

Follow [protection and implementation](references/implementation.md).
State the priorities, stretch goals and binding requirements before edits.
Proceed without waiting for routine confirmation. Protect existing behavior.
Start with the largest material opportunity. Implement small reversible
waves, verify and record each, then reassess the changed system. Reuse the
same plan and reviews across execution skills. No separate preliminary rollout.

After each checkpoint update the [scorecard](references/record.md#scorecard)
against the original goals. Follow the largest remaining material gap across
the requested workflows. If the current design falls short, [test a different
design](references/implementation.md#test-a-different-design) before moving
on. [Check noisy results and slowdowns](references/measurement.md#compare-performance)
before crediting a gain or accepting the affected changes.

Take the next safe, authorized step that could materially advance the goal
in this run, including obtaining missing evidence. Do not defer that work
to a suggested follow-up or ask for another invocation.
Use the [retry and rollback rules](references/implementation.md#when-proof-stalls)
when proof stalls. Continue independent work even if one path is blocked.

[Compare with prior passes](references/benchmarks.md#learn-from-each-pass)
and apply the [stopping check](references/implementation.md#decide-whether-to-stop)
to every objective, including automatic goals. Require independent challenge
of the decision to stop. Never weaken a guarantee to hit a number. Finish the
[chat report](references/record.md#chat-report) and apply the selected delivery boundary.
