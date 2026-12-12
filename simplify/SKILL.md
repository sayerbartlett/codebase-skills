---
name: simplify
description: Assess or safely reduce application complexity, duplication, runtime cost and waste while preserving behavior. Use for a codebase or subsystem audit, architecture simplification or operational efficiency investigation. Assessment only by default.
---

# Simplify

The launching model owns the work and decides. Seek the simplest maintainable
implementation of the same application. Separate inherent requirements from
complexity accumulated during development. Preserve behavior, appearance,
data integrity, security, reliability and performance. Improve understanding,
maintenance and operating costs. Treat line reduction as evidence, never a quota.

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
2. Follow [measurement and investigation](references/measurement.md).
   Establish a baseline **before** proposing fixes. Use the same scope and
   measurement methods throughout.
3. Look for likely bugs as you trace each workflow. Compare what callers,
   tests and documented rules expect with what actually happens. Check for
   lost updates, wrong units or boundaries, ignored errors and contradictory
   branches. Follow concrete leads within scope. Record [bug findings](references/record.md)
   separately from simplifications. A surprising result alone is a lead.
4. Develop your own ranked roadmap. For each change give evidence, expected
   benefit, dependencies, risks, proof, rollback and a reason to stop.
   Include what to retain and why. Distinguish hypotheses from demonstrated
   savings. Set a realistic reduction range only when evidence supports one.
5. Use [Council](../council/SKILL.md) for targeted challenges. For broad
   work request architecture and correctness challenges, including the
   protection strategy. Apply Council's reviewer selection for the actual
   driver. For narrow tasks scale to risk. Decide yourself.
   In assessment mode return the baseline, prioritized plan, bug findings
   and gaps here.

Pre-existing bugs are follow-up work, even under Full Send. Fix them only
when separately requested, after the behavior-preserving comparison, with
their own regression tests and distinct changes. Regressions introduced
by this run must be resolved before completing the affected work.

## Execute only with authority

Follow [protection and implementation](references/implementation.md).
Protect existing behavior before edits. Implement small reversible waves,
verify and record each, then reassess the changed system. Reuse the same
plan and reviews across execution skills. No separate preliminary rollout.

Stop when no remaining material simplification offers a demonstrated benefit
worth its cost and risk, after independently challenging that conclusion for
substantial runs. Never chase a percentage. If blocked, distinguish incomplete
work from diminishing returns. Finish the [report](references/record.md) and
apply the selected delivery boundary.
