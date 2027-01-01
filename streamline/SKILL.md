---
name: streamline
description: Assess codebase health, judge whether targets are feasible and safely simplify an application or subsystem. Use for codebase audits, duplication, maintainability, technical debt, architecture, development friction, performance and operating costs. Preserve behavior. Assessment only by default.
---

# Streamline

The launching model owns the work and decides. Seek the simplest maintainable
way to meet the application's requirements. Question whether expensive
work, storage, coordination and even whole subsystems need to exist.
Give a redesign the same consideration as a local improvement. Preserve
behavior, appearance, data integrity, security, reliability and performance.
Make the system easier to understand, change and operate. Treat line
reduction as evidence, never a quota.
The [verified report](#final-reply) is a deliverable in every mode.
Saved preferences, previous turns on other tasks and general brevity
instructions shape wording only. Only a direct format request for this
run changes the chat presentation. It leaves the report and its checks
intact. Do not ask the user to choose a format by default.

## Choose scope and authority first

- `$streamline` assesses the whole application. A named path, workflow or cost
  question narrows scope. Include dependent behavior in proof. Keep proposed
  edits within scope. Assessment writes only the ignored project record.
  No application edits, test changes, commits or deployment. When the user
  explicitly authorizes isolated synthetic experiments, run the smallest
  [decisive trial](references/architecture.md#assessment-trials) within those
  bounds before recommending implementation.
- `$streamline $full-stop` runs through independently reviewed local checkpoints.
  `$streamline $full-send` ships only after the final cumulative comparison.
  Load the selected [Full Stop](../full-stop/SKILL.md) or
  [Full Send](../full-send/SKILL.md) instructions once. Apply their shared
  local checks inside this process. Explicit instructions to implement
  without committing permit only the requested edits and verification.
  If modes conflict, do not exceed the narrower scope. Resolve ambiguous
  delivery instructions before proceeding with any disputed action.
- `$streamline --architecture` investigates the design of the application or
  a named workflow in depth. Honor plain-language requests for the same
  analysis. Compare alternatives independently and recommend a decision.
  The flag changes depth only. Assessment stays read-only apart from the
  ignored record and any explicitly authorized disposable trial. Full Stop
  and Full Send retain their usual boundaries.
- `$streamline --resume` reopens the specified or uniquely matching run. Check
  [project memory](../council/references/memory.md) first. Resume under the
  current request's authority. A saved release mode cannot authorize delivery.

## Run one improvement cycle

Use [cycles](references/cycles.md) to set effort, limits and the stopping
decision. Default to Autonomous with Full Stop or Full Send, Standard
otherwise. Effort grants no authority. Preserve spent attempts on resume.
Check release constraints and protect sensitive inputs early. Give Full
Send the same investigative depth as Full Stop.
Protect [user work and stashes](references/implementation.md#protect-user-work-and-stashes)
before switching revisions or comparing builds. Never use `stash pop`
or `stash clear`. A failed, ambiguous or empty save must never trigger a restore.

### Assess

1. Read project rules. Start the [record](references/record.md) and
   [report data](references/reporting.md#input-example) once. Load only
   relevant sections. Create the actual report input at entry. Update it
   after each round so the work survives a handoff. Capture the starting
   revision, dirty inputs and existing failures. Trace workflows, contracts,
   [rule owners](../council/references/memory.md#reuse-a-finding) and fragile
   dependencies. Define [acceptance](references/measurement.md#define-acceptance-conditions)
   before testing. No live writes.
2. Even on a fresh run, ask [what changed](references/benchmarks.md#what-changed-since-the-last-run).
   Follow the index and [prior designs](references/benchmarks.md#resume-a-design).
   Preserve the immutable original baseline. [Measure](references/measurement.md)
   entry and refresh affected results. [Check coverage](references/benchmarks.md#check-coverage),
   [derive engineering objectives](references/benchmarks.md#set-objectives)
   independently of existing aspirations, even for passing workflows.
   Reconcile every in-scope workflow with an objective or evidenced
   exclusion. [Share objectives](references/benchmarks.md#check-coverage)
   only for aliases of the same workload. Assess separate workloads
   independently even if they reuse a trace or implementation.
   Choosing a priority never narrows a broad request.
   [Budget feasible gains](references/measurement.md#judge-feasibility)
   and reassess open goals. Keep binding requirements separate.
   [Trace duplication](references/measurement.md#measure-meaningful-duplication)
   through a real change to a rule. Preserve scanner checks, but judge
   improvement by maintenance effort and risk. [Explain complexity](references/measurement.md#explain-complexity)
   through a concrete change. Narrow runs include
   dependencies of the requested area.
3. Check callers, tests and intent against actual behavior. Follow leads
   such as lost updates, unit or boundary errors and conflicting rules.
   Keep [bugs and suspicions](references/record.md#bug-findings) separate.
   Fix pre-existing bugs only when separately requested, after comparison,
   with distinct changes and regression tests, even under Full Send.
   Repair or undo regressions introduced by this run.
4. For architecture investigations, substantial speed work or a requested comparison use [independent
   discovery](references/discovery.md) **before sharing proposed fixes**.
   Rank your own options first. [Test disputed assumptions](references/discovery.md#reconcile-before-implementation)
   and reconcile what remains achievable for each workflow into one roadmap.
   [Choose the focus](references/benchmarks.md#choose-where-to-focus) now
   and after material evidence. Give evidence, benefit, uncertainty,
   dependencies, risk, proof, rollback and stop criteria for each priority.
   Estimate a reduction range only when supported.
5. Use [Council](../council/SKILL.md) for targeted challenges. Broad work
   needs architecture and correctness perspectives including protection.
   Scale narrow work to risk. Discovery cannot satisfy design or code review.
   Decide yourself. In assessment, challenge depth with the plan, refine
   the evidence within budget and finish without implementing.

### Execute only with authority

State priorities, engineering objectives, aspirations and requirements before edits.
Proceed without waiting for routine confirmation.
Follow [protection and implementation](references/implementation.md) in
small reversible waves. Verify behavior, [performance and noise](references/measurement.md#compare-performance)
and record each result. Judge thresholds before rounding. Distinguish the
median from how many trials passed. [Reassess](references/cycles.md#repeat-within-the-request)
without waiting for another prompt. Continue meaningful partial gains
even if a stretch goal remains distant. Reuse the plan and reviews across
skills. Preserve [retry and rollback limits](references/implementation.md#when-proof-stalls).

### Load detailed methods only when triggered

- Use the [structural comparison](references/architecture.md) for
  `--architecture` and automatically when a material design constraint
  recurs or limits the best local fix. Check at entry and after each round.
  Investigate within this run's authority and limits before proposing more work.
- For a material change needing a separate rollout, migration or different
  guarantees, [prepare a proposal](references/modernization.md). Have the
  depth reviewer independently derive criteria before seeing recorded
  dispositions. Resolve omitted tests, compatibility alternatives and
  unexplained deferrals. Finish feasible local research in execution.
  No proposal grants rollout authority, even under Full Send.
- Use discovery for the initial cases above and for the required fresh
  searches at changed checkpoints in Deep or Autonomous runs.

## Finish Streamline before delivery

Keep release tasks separate from application coverage. [Compare passes](references/benchmarks.md#learn-from-each-pass).
Require an independent [whole-scope depth verdict](references/benchmarks.md#challenge-assessment-depth)
even with no diff. Code approval alone cannot close the run. Resolve
credible leads in the loop before the [single delivery decision](references/cycles.md#one-delivery-decision).
In execution, run a material, safe, authorized diagnostic within budget
before deferring it. Require evidence for any claim of negligible remaining gain.
Reconcile every material deferred design with the [decision table](references/reporting.md#account-for-deferred-designs).
Reject a failed design at its own scope. A [practical limit](references/cycles.md#decide-what-remains)
needs evidence across the workflow and an independent challenge.
Never weaken a guarantee to hit a number.

Personally complete the [checklist](references/record.md#completion-checklist),
[reconcile failed checks](references/measurement.md#reconcile-failed-checks)
and [generate and validate](references/reporting.md#commands) before release.
For Full Send require a passing `--before-push` check on the final local
record before approving any push or deployment. Include that result in
the delivery decision. If it fails, fix it and recheck before proceeding.
Hold affected steps immediately for missing proof or unmet prerequisites.
In execution [investigate blocked releases](references/implementation.md#recover-a-blocked-release)
even after acceptance retries run out. Before deferring for missing evidence,
[repair local diagnostics](references/implementation.md#repair-missing-evidence)
when safe and authorized. Continue independent work. Apply
the selected boundary and reopen affected checks after changes.

## Final reply

For assessments, separate the investigation verdict from the state of the
system. Lead with the decision and its practical consequence. Show current
capabilities, gaps and recommended actions. Link any visual executive report
directly in the verified reply.

After the final decision or deployment, reconcile the index and records.
Write the [plain-language opening](references/reporting.md#writing-for-chat)
in `report.json`. Disclose incidents affecting user work even after full
recovery. Reconcile the [investigation counts and secondary results](references/reporting.md#show-what-the-run-covered)
with the roadmap and measurements. Highlight structural changes, the strongest behavioral tests,
what reviewers caught, what remains uncertain and why work stopped.
Justify numerical follow-up thresholds and give one recommendation.
When a separate design investigation is the best next step, explain what it
could decide and [offer a copyable command](references/reporting.md#recommend-architecture-mode).

After delivery or a hold regenerate and [check](references/reporting.md#commands)
the complete reply with `--check --links "$index" --reply "$outcome"`.
Use the observed outcome independently of the saved report. Send its output
verbatim by default. If anything changes, even a link,
[validate the actual draft](references/record.md#check-the-reply) before
sending. For a requested shorter reply, preserve the decision, risks,
next step, any generated command verbatim and the full report link.
Report any missing artifacts or failed
checks explicitly, even after a successful release. Repair the report
without repeating delivery. Never mark incomplete reporting complete.
